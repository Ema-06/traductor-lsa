"""Render a recognized intent only through an explicitly reviewed phrase catalog."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from lsa_translator.recognition.decoder import RecognitionDecision


@dataclass(frozen=True, slots=True)
class ReviewedPhrase:
    intent_id: str
    text: str
    review_record_id: str

    def __post_init__(self) -> None:
        if not self.intent_id.strip() or not self.text.strip():
            raise ValueError("La intención y el texto revisado son obligatorios.")
        if not self.review_record_id.strip():
            raise ValueError("La frase requiere una referencia de revisión.")


@dataclass(frozen=True, slots=True)
class TextCandidate:
    intent_id: str
    text: str
    review_record_id: str
    model_version: str
    score: float
    requires_user_confirmation: bool = True


class PhraseCatalog:
    """Lookup for phrases approved for display; it never speaks automatically."""

    def __init__(self, phrases: Iterable[ReviewedPhrase] = ()) -> None:
        self._phrases: dict[str, ReviewedPhrase] = {}
        for phrase in phrases:
            if phrase.intent_id in self._phrases:
                raise ValueError(f"Frase duplicada para {phrase.intent_id}.")
            self._phrases[phrase.intent_id] = phrase

    def render(self, decision: RecognitionDecision) -> TextCandidate | None:
        if not decision.accepted or decision.intent_id is None:
            return None
        phrase = self._phrases.get(decision.intent_id)
        if phrase is None:
            return None
        if decision.model_version is None or decision.top_score is None:
            return None
        return TextCandidate(
            intent_id=phrase.intent_id,
            text=phrase.text,
            review_record_id=phrase.review_record_id,
            model_version=decision.model_version,
            score=decision.top_score,
        )
