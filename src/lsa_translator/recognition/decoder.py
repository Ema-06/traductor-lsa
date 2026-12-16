"""Conservative decoding contracts for a future signer-reviewed recognizer.

This module does not recognize LSA or convert scores into probabilities. It only
accepts scores already calibrated on a held-out validation set.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import StrEnum
from typing import Iterable


@dataclass(frozen=True, slots=True)
class Hypothesis:
    """One model label and its score for a temporal window."""

    intent_id: str
    score: float
    start_ms: int
    end_ms: int
    model_version: str

    def __post_init__(self) -> None:
        if not self.intent_id.strip():
            raise ValueError("intent_id no puede estar vacío.")
        if not math.isfinite(self.score) or not 0.0 <= self.score <= 1.0:
            raise ValueError("score debe ser finito y estar entre 0 y 1.")
        if self.start_ms < 0 or self.end_ms < self.start_ms:
            raise ValueError("La ventana temporal no es válida.")
        if not self.model_version.strip():
            raise ValueError("model_version no puede estar vacío.")


@dataclass(frozen=True, slots=True)
class ScorePolicy:
    """Thresholds chosen from a documented, signer-disjoint validation set."""

    min_score: float
    min_margin: float
    validation_reference: str

    def __post_init__(self) -> None:
        if not math.isfinite(self.min_score) or not 0.0 <= self.min_score <= 1.0:
            raise ValueError("min_score debe estar entre 0 y 1.")
        if not math.isfinite(self.min_margin) or not 0.0 <= self.min_margin <= 1.0:
            raise ValueError("min_margin debe estar entre 0 y 1.")
        if not self.validation_reference.strip():
            raise ValueError("La política requiere una referencia de validación.")


class AbstentionReason(StrEnum):
    MODEL_UNAVAILABLE = "modelo_no_disponible"
    NO_HYPOTHESES = "sin_hipotesis"
    BELOW_THRESHOLD = "debajo_del_umbral"
    AMBIGUOUS = "hipotesis_ambigua"


@dataclass(frozen=True, slots=True)
class RecognitionDecision:
    """A tentative intent, or an explicit reason to ask for clarification."""

    intent_id: str | None
    reason: AbstentionReason | None
    top_score: float | None = None
    margin: float | None = None
    model_version: str | None = None

    @property
    def accepted(self) -> bool:
        return self.intent_id is not None


class AbstainingDecoder:
    """Apply calibrated thresholds; abstain whenever model evidence is absent."""

    def __init__(self, policy: ScorePolicy | None = None) -> None:
        self._policy = policy

    def decode(self, hypotheses: Iterable[Hypothesis]) -> RecognitionDecision:
        if self._policy is None:
            return RecognitionDecision(
                intent_id=None, reason=AbstentionReason.MODEL_UNAVAILABLE
            )

        candidates = list(hypotheses)
        if not candidates:
            return RecognitionDecision(
                intent_id=None, reason=AbstentionReason.NO_HYPOTHESES
            )

        model_versions = {item.model_version for item in candidates}
        windows = {(item.start_ms, item.end_ms) for item in candidates}
        if len(model_versions) != 1 or len(windows) != 1:
            raise ValueError("Las hipótesis deben pertenecer al mismo modelo y ventana.")

        labels = [item.intent_id for item in candidates]
        if len(labels) != len(set(labels)):
            raise ValueError("Cada intent_id debe aparecer una sola vez por ventana.")

        ranked = sorted(candidates, key=lambda item: item.score, reverse=True)
        top = ranked[0]
        margin = top.score - ranked[1].score if len(ranked) > 1 else top.score
        common = {
            "top_score": top.score,
            "margin": margin,
            "model_version": top.model_version,
        }

        if top.score < self._policy.min_score:
            return RecognitionDecision(
                intent_id=None,
                reason=AbstentionReason.BELOW_THRESHOLD,
                **common,
            )
        if margin < self._policy.min_margin:
            return RecognitionDecision(
                intent_id=None,
                reason=AbstentionReason.AMBIGUOUS,
                **common,
            )
        return RecognitionDecision(intent_id=top.intent_id, reason=None, **common)
