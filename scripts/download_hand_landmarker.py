"""Download and checksum the MediaPipe Hand Landmarker model into models/."""

from __future__ import annotations

import hashlib
import shutil
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = PROJECT_ROOT / "models"
MODEL_PATH = MODEL_DIR / "hand_landmarker.task"
TEMP_PATH = MODEL_DIR / "hand_landmarker.task.download"
MODEL_URL = (
    "https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full/"
    "resolve/main/hand_landmarker.task"
)
EXPECTED_SHA256 = "fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as model_file:
        for chunk in iter(lambda: model_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    if MODEL_PATH.is_file() and sha256_file(MODEL_PATH) == EXPECTED_SHA256:
        print(f"Modelo ya descargado y verificado: {MODEL_PATH}")
        return 0

    request = urllib.request.Request(
        MODEL_URL,
        headers={"User-Agent": "traductor-lsa/0.1.0 model-setup"},
    )
    print("Descargando el modelo oficial de MediaPipe Hand Landmarker...")
    try:
        with urllib.request.urlopen(request, timeout=60) as response, TEMP_PATH.open("wb") as target:
            shutil.copyfileobj(response, target)
        actual_sha256 = sha256_file(TEMP_PATH)
        if actual_sha256 != EXPECTED_SHA256:
            TEMP_PATH.unlink(missing_ok=True)
            raise RuntimeError(
                "El SHA-256 descargado no coincide; no usaré el archivo. "
                f"Esperado {EXPECTED_SHA256}, recibido {actual_sha256}."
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
