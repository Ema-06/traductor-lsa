"""Extract local Holistic features from manifest-approved videos."""

from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np

from lsa_translator.vision.holistic_features import (
    SCHEMA_VERSION,
    create_landmarker,
    extract_video_sequence,
)
from validate_dataset_manifest import validate_manifest


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extrae features temporales locales; requiere permisos y revisión LSA validados."
    )
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--model", type=Path, default=Path("models/holistic_landmarker.task"))
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/processed/holistic-features-v1.npz"),
    )
    args = parser.parse_args()

    errors = validate_manifest(args.manifest, args.data_root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    if not args.model.is_file():
        parser.error(f"No encuentro el modelo Holistic: {args.model}")

    data_root = args.data_root.resolve()
    output_path = args.output.resolve()
    if not output_path.is_relative_to(data_root):
        parser.error("El archivo de features debe guardarse dentro de data-root (carpeta local excluida de Git).")

    with args.manifest.open("r", newline="", encoding="utf-8-sig") as source:
        rows = list(csv.DictReader(source))

    sequences = []
    with create_landmarker(args.model) as landmarker:
        for row in rows:
            clip_path = (data_root / row["media_path"]).resolve()
            sequences.append(extract_video_sequence(clip_path, landmarker))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        output_path,
        features=np.stack(sequences),
        sample_ids=np.array([row["sample_id"] for row in rows]),
        participant_codes=np.array([row["participant_code"] for row in rows]),
        splits=np.array([row["split"] for row in rows]),
        intent_ids=np.array([row["intent_id"] for row in rows]),
        consent_record_ids=np.array([row["consent_record_id"] for row in rows]),
        permission_or_license=np.array([row["permission_or_license"] for row in rows]),
        feature_schema=np.array(SCHEMA_VERSION),
        holistic_model_sha256=np.array(sha256_file(args.model)),
    )
    print(
        f"Features extraídos: {len(rows)} muestras, {len(set(row['participant_code'] for row in rows))} "
        f"participantes. Archivo local: {output_path}"
    )
    print("El NPZ contiene landmarks sensibles; no lo publiques ni lo agregues a Git.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
