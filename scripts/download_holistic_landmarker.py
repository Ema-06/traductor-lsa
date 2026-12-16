"""Download and checksum MediaPipe Holistic Landmarker for the desktop demo."""

from __future__ import annotations

import hashlib
import shutil
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = PROJECT_ROOT / "models"
MODEL_PATH = MODEL_DIR / "holistic_landmarker.task"
TEMP_PATH = MODEL_DIR / "holistic_landmarker.task.download"
MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/holistic_landmarker/"
    "holistic_landmarker/float16/1/holistic_landmarker.task"
)
EXPECTED_SHA256 = "e2dab61191e2dcd0a15f943d8e3ed1dce13c82dfa597b9dd39f562975a50c3f8"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as model_file:
        for chunk in iter(lambda: model_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    if MODEL_PATH.is_file() and sha256_file(MODEL_PATH) == EXPECTED_SHA256:
        print(f"Modelo Holistic descargado y verificado: {MODEL_PATH}")
        return 0

    request = urllib.request.Request(
        MODEL_URL, headers={"User-Agent": "traductor-lsa/0.1.0 model-setup"}
    )
    print("Descargando MediaPipe Holistic Landmarker (rostro, pose y manos)...")
    try:
        with urllib.request.urlopen(request, timeout=120) as response, TEMP_PATH.open("wb") as target:
            shutil.copyfileobj(response, target)
        actual = sha256_file(TEMP_PATH)
        if actual != EXPECTED_SHA256:
            raise RuntimeError(
                "El SHA-256 no coincide; se descarta el archivo. "
                f"Esperado {EXPECTED_SHA256}, recibido {actual}."
            )
        TEMP_PATH.replace(MODEL_PATH)
    except Exception:
        TEMP_PATH.unlink(missing_ok=True)
        raise

    print(f"Modelo descargado y verificado: {MODEL_PATH}")
    print(f"SHA-256: {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
