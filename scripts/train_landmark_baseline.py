"""Train and calibrate an experimental isolated-intent baseline from NPZ features."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import sklearn
from sklearn.calibration import CalibratedClassifierCV
from sklearn.frozen import FrozenEstimator
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from lsa_translator.vision.holistic_features import FRAME_FEATURES, SCHEMA_VERSION, SEQUENCE_LENGTH

SELECTED_INTENTS = {
    "greeting.hello",
    "clarification.i_did_not_understand",
    "clarification.repeat_please",
}


def load_feature_archive(path: Path):
    with np.load(path, allow_pickle=False) as archive:
        required = {
            "features", "splits", "intent_ids", "participant_codes", "feature_schema",
            "holistic_model_sha256", "consent_record_ids", "permission_or_license",
        }
        missing = required - set(archive.files)
        if missing:
            raise ValueError("Faltan campos en el NPZ: " + ", ".join(sorted(missing)))
        schema = str(archive["feature_schema"].item())
        if schema != SCHEMA_VERSION:
            raise ValueError(f"Esquema incompatible: {schema} (se esperaba {SCHEMA_VERSION}).")
        features = archive["features"].astype(np.float32)
        labels = archive["intent_ids"].astype(str)
        splits = archive["splits"].astype(str)
        participant_codes = archive["participant_codes"].astype(str)
        consent_ids = archive["consent_record_ids"].astype(str)
        permission_refs = archive["permission_or_license"].astype(str)
        holistic_hash = str(archive["holistic_model_sha256"].item())
    if features.ndim != 3 or any(
        len(column) != len(features)
        for column in (labels, splits, participant_codes, consent_ids, permission_refs)
    ):
        raise ValueError("La forma del tensor de features no coincide con las etiquetas.")
    if features.shape[1:] != (SEQUENCE_LENGTH, FRAME_FEATURES):
        raise ValueError("La secuencia no coincide con la versión actual del extractor.")
    if not np.isfinite(features).all():
        raise ValueError("El NPZ contiene features no finitos.")
    if not consent_ids.astype(bool).all() or not permission_refs.astype(bool).all():
        raise ValueError("El NPZ tiene referencias de consentimiento o permiso vacías.")
    if not all(
        value.lower().startswith(("license:", "permission-record:"))
        for value in permission_refs
    ):
        raise ValueError("Hay referencias de permiso no verificables en el NPZ.")
    return features, labels, splits, participant_codes, holistic_hash


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Entrena un baseline experimental; no traduce conversación LSA."
    )
    parser.add_argument("features", type=Path, help="NPZ local producido por extract_landmarks_dataset.py")
    parser.add_argument("--output", type=Path, default=Path("models/experimental-baseline.joblib"))
    args = parser.parse_args()

    try:
        features, labels, splits, participants, holistic_hash = load_feature_archive(args.features)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    train_mask = splits == "train"
    validation_mask = splits == "validation"
    test_mask = splits == "test"
    if not train_mask.any() or not validation_mask.any() or not test_mask.any():
        parser.error("Se requieren muestras separadas en train, validation y test.")

    if not set(labels) <= SELECTED_INTENTS:
        parser.error("El NPZ contiene etiquetas fuera de las tres intenciones priorizadas.")
    if not set(splits) <= {"train", "validation", "test"}:
        parser.error("El NPZ contiene un nombre de split no admitido.")
    for participant in set(participants):
        if len(set(splits[participants == participant])) != 1:
            parser.error("Una persona aparece en más de un split; se cancela el entrenamiento.")

    train_labels = set(labels[train_mask])
    if train_labels != set(labels[validation_mask]) or train_labels != set(labels[test_mask]):
        parser.error("Cada split debe contener exactamente las clases de train.")

    flattened = features.reshape((len(features), -1))
    classifier = make_pipeline(
        StandardScaler(),
        SVC(C=1.0, kernel="rbf", class_weight="balanced", decision_function_shape="ovr"),
    )
    classifier.fit(flattened[train_mask], labels[train_mask])

    calibrated = CalibratedClassifierCV(
        estimator=FrozenEstimator(classifier), method="sigmoid"
    )
    calibrated.fit(flattened[validation_mask], labels[validation_mask])

    test_predictions = calibrated.predict(flattened[test_mask])
    report = classification_report(
        labels[test_mask], test_predictions, output_dict=True, zero_division=0
    )
    metadata = {
        "model_type": "experimental_svc_rbf_holistic",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "feature_schema": SCHEMA_VERSION,
        "sequence_length": int(features.shape[1]),
        "features_per_frame": int(features.shape[2]),
        "classes": sorted(train_labels),
        "samples_by_split": {
            split: int(np.count_nonzero(splits == split))
            for split in ("train", "validation", "test")
        },
        "probability_calibration": "sigmoid_on_validation_split",
        "feature_extractor_model_sha256": holistic_hash,
        "sklearn_version": sklearn.__version__,
        "participants_by_split": {
            split: int(len(set(participants[splits == split])))
            for split in ("train", "validation", "test")
        },
        "accuracy_test": float(accuracy_score(labels[test_mask], test_predictions)),
        "macro_f1_test": float(f1_score(labels[test_mask], test_predictions, average="macro")),
        "classification_report_test": report,
        "status": "experimental_not_for_general_use",
        "notice": "Isolated experimental classifier; not a validated LSA translator.",
    }

    output_path = args.output.resolve()
    if not output_path.is_relative_to(Path("models").resolve()):
        parser.error("El artefacto del modelo debe guardarse dentro de models/ (excluido de Git).")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"classifier": calibrated, "metadata": metadata}, output_path)

    report_path = output_path.with_suffix(".metrics.json")
    report_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"Baseline experimental guardado en {output_path}. "
        f"Test: accuracy={metadata['accuracy_test']:.3f}, macro-F1={metadata['macro_f1_test']:.3f}."
    )
    print(f"Informe: {report_path}")
    print("No conectar a voz ni presentar como traducción LSA sin revisión/evaluación independiente.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
