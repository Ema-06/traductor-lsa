"""Offline system speech, invoked only after an explicit user action."""

from __future__ import annotations

import os


def speak_confirmed_text(text: str) -> None:
    """Speak typed/confirmed text with the local operating-system voice."""
    message = text.strip()
    if not message:
        raise ValueError("Escribí un texto antes de reproducirlo.")
    try:
        import pyttsx3
    except ImportError as error:
        raise RuntimeError(
            'Falta el extra de voz local. Instalalo con: python -m pip install -e ".[speech]"'
        ) from error

    driver = "sapi5" if os.name == "nt" else None
    engine = pyttsx3.init(driverName=driver)
    try:
        engine.say(message)
        engine.runAndWait()
    finally:
        engine.stop()
