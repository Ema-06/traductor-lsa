"""Loader for locally trained experimental landmark baselines."""

from __future__ import annotations

from pathlib import Path

import numpy as np

from lsa_translator.vision.holistic_features import FRAME_FEATURES, SCHEMA_VERSION

from .decoder import Hypothesis


class LandmarkBaseline:
    """Convert a fixed holistic sequence into calibrated class hypotheses."""

    def __init__(self, model_path: Path) -> None:
        try:
            import joblib
        except ImportError as error:
            raise RuntimeError('Instalá el extra local: pip install -e ".[training]"') from error
        if not model_path.is_file():
            raise FileNotFoundError(f"No existe el modelo: {model_path}")
        bundle = joblib.load(model_path)
        if not isinstance(bundle, dict) or not {"classifier", "metadata"} <= set(bundle):
            raise ValueError("El artefacto no contiene un bundle de baseline esperado.")
        metadata = bundle["metadata"]
        if metadata.get("feature_schema") != SCHEMA_VERSION:
            raise ValueError("El modelo fue entrenado con otro esquema de features.")
        if metadata.get("status") != "experimental_not_for_general_use":
            raise ValueError("Estado de modelo no reconocido; se rechaza el artefacto.")
        self._classifier = bundle["classifier"]
        self._metadata = metadata

    @property
    def metadata(self) -> dict:
        return dict(self._metadata)

    def hypotheses(
        self,
        sequence: np.ndarray,
        *,
        start_ms: int,
        end_ms: int,
    ) -> list[Hypothesis]:
        expected_shape = (
            int(self._metadata["sequence_length"]),
            FRAME_FEATURES,
        )
        values = np.asarray(sequence, dtype=np.float32)
        if values.shape != expected_shape:
            raise ValueError(f"Se esperaba una secuencia {expected_shape}, recibí {values.shape}.")
        if not np.isfinite(values).all():
            raise ValueError("La secuencia contiene valores no finitos.")
        probabilities = self._classifier.predict_proba(values.reshape(1, -1))[0]
        model_version = str(self._metadata["created_utc"])
        return [
            Hypothesis(
                intent_id=str(intent_id),
                score=float(probability),
                start_ms=start_ms,
                end_ms=end_ms,
                model_version=model_version,
            )
            for intent_id, probability in zip(self._classifier.classes_, probabilities, strict=True)
        ]
