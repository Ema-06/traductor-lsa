"""Validate consent, signer review, paths, and participant splits in a CSV manifest."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

SELECTED_INTENTS = {
    "greeting.hello",
    "clarification.i_did_not_understand",
    "clarification.repeat_please",
}
REQUIRED_COLUMNS = {
    "sample_id",
    "participant_code",
    "session_code",
    "split",
    "intent_id",
    "media_path",
    "consent_record_id",
    "consent_scope",
    "permission_or_license",
    "lsa_review_status",
}
ALLOWED_SPLITS = {"train", "validation", "test"}
ALLOWED_SCOPES = {"internal_training", "evaluation_only"}


def validate_manifest(manifest_path: Path, data_root: Path) -> list[str]:
    errors: list[str] = []
    try:
        manifest = manifest_path.open("r", newline="", encoding="utf-8-sig")
    except OSError as error:
        return [f"No pude leer el manifiesto: {error}"]

    root = data_root.resolve()
    samples: set[str] = set()
    participants_by_split: dict[str, str] = {}
    label_counts: Counter[str] = Counter()
    split_label_counts: Counter[tuple[str, str]] = Counter()
    participant_count: set[str] = set()

    with manifest:
        reader = csv.DictReader(manifest)
        columns = set(reader.fieldnames or ())
        missing = REQUIRED_COLUMNS - columns
        if missing:
            return ["Faltan columnas obligatorias: " + ", ".join(sorted(missing))]

        for line_number, row in enumerate(reader, start=2):
            label = f"fila {line_number}"
            values = {key: (row.get(key) or "").strip() for key in REQUIRED_COLUMNS}
            empty = [key for key, value in values.items() if not value]
            if empty:
                errors.append(f"{label}: campos vacíos: {', '.join(sorted(empty))}")
                continue

            sample_id = values["sample_id"]
            participant = values["participant_code"]
            split = values["split"]
            intent_id = values["intent_id"]

            if sample_id in samples:
                errors.append(f"{label}: sample_id duplicado.")
            samples.add(sample_id)

            if split not in ALLOWED_SPLITS:
                errors.append(f"{label}: split debe ser train, validation o test.")
            previous_split = participants_by_split.setdefault(participant, split)
            if previous_split != split:
                errors.append(f"{label}: una persona aparece en más de un split.")

            if intent_id not in SELECTED_INTENTS:
                errors.append(f"{label}: intent_id no pertenece a las tres prioridades actuales.")
            label_counts[intent_id] += 1
            split_label_counts[(split, intent_id)] += 1
            participant_count.add(participant)

            scope = values["consent_scope"]
            if scope not in ALLOWED_SCOPES:
                errors.append(f"{label}: consent_scope no es un alcance permitido.")
            elif split == "train" and scope != "internal_training":
                errors.append(f"{label}: el split train requiere alcance internal_training.")
            if values["lsa_review_status"] != "validado":
                errors.append(f"{label}: la etiqueta/formulación LSA todavía no está validada.")
            permission_ref = values["permission_or_license"].lower()
            if not permission_ref.startswith(("license:", "permission-record:")):
                errors.append(
                    f"{label}: permission_or_license debe referenciar license:... "
                    "o permission-record:... confirmado."
                )

            relative_path = Path(values["media_path"])
            if relative_path.is_absolute() or ".." in relative_path.parts:
                errors.append(f"{label}: media_path debe ser una ruta relativa dentro de data_root.")
                continue
            resolved_path = (root / relative_path).resolve()
            if not resolved_path.is_relative_to(root):
                errors.append(f"{label}: media_path sale de data_root.")
            elif not resolved_path.is_file():
                errors.append(f"{label}: no existe el archivo asociado a media_path.")

    if not samples:
        errors.append("El manifiesto no contiene muestras.")
    missing_intents = SELECTED_INTENTS - set(label_counts)
    if missing_intents:
        errors.append("Faltan muestras para: " + ", ".join(sorted(missing_intents)))
    for split in sorted(ALLOWED_SPLITS):
        for intent_id in sorted(SELECTED_INTENTS):
            if split_label_counts[(split, intent_id)] == 0:
                errors.append(f"Faltan muestras para {intent_id} en el split {split}.")
    if not errors:
        print(
            f"Manifiesto válido: {len(samples)} muestras, {len(participant_count)} participantes. "
            "La separación por participante y los permisos declarados cumplen los controles básicos."
        )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Valida un manifiesto de datos LSA antes de iniciar entrenamiento."
    )
    parser.add_argument("manifest", type=Path, help="Ruta CSV del manifiesto.")
    parser.add_argument(
        "--data-root",
        type=Path,
        required=True,
        help="Raíz de datos local a la que deben pertenecer las rutas media_path.",
    )
    args = parser.parse_args()

    errors = validate_manifest(args.manifest, args.data_root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
