"""Experimental temporal features from consented clips using Holistic Landmarker.

This representation is an engineering baseline, not a linguistic definition of LSA.
"""

from __future__ import annotations

from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np

SCHEMA_VERSION = "holistic-upperbody-faceblendshapes-hands-v1"
SEQUENCE_LENGTH = 32
POSE_INDICES = (0, 11, 12, 13, 14, 15, 16, 23, 24)
FACE_FEATURES = 52
FRAME_FEATURES = FACE_FEATURES + 1 + len(POSE_INDICES) * 5 + 1 + 2 * (21 * 3 + 1)


def result_to_vector(result) -> np.ndarray:
    """Convert synchronized Holistic output into a fixed-length numeric vector."""
    vector = np.zeros(FRAME_FEATURES, dtype=np.float32)
    offset = 0

    blendshapes = getattr(result, "face_blendshapes", None) or []
    if blendshapes:
        categories = blendshapes[0].categories
        scores = [category.score for category in categories[:FACE_FEATURES]]
        vector[:len(scores)] = scores
        vector[FACE_FEATURES] = 1.0
    offset += FACE_FEATURES + 1

    pose = getattr(result, "pose_landmarks", None) or []
    if pose:
        left, right = pose[11], pose[12]
        center_x = (left.x + right.x) / 2.0
        center_y = (left.y + right.y) / 2.0
        scale = max(((left.x - right.x) ** 2 + (left.y - right.y) ** 2) ** 0.5, 0.05)
        for index in POSE_INDICES:
            landmark = pose[index]
            visibility = getattr(landmark, "visibility", 0.0) or 0.0
            presence = getattr(landmark, "presence", 0.0) or 0.0
            vector[offset:offset + 5] = (
                (landmark.x - center_x) / scale,
                (landmark.y - center_y) / scale,
                landmark.z / scale,
                visibility,
                presence,
            )
            offset += 5
        vector[offset] = 1.0
        offset += 1
    else:
        offset += len(POSE_INDICES) * 5 + 1
        center_x, center_y, scale = 0.5, 0.5, 0.25

    for hand_name in ("left_hand_landmarks", "right_hand_landmarks"):
        hand = getattr(result, hand_name, None) or []
        if hand:
            for landmark in hand:
                vector[offset:offset + 3] = (
                    (landmark.x - center_x) / scale,
                    (landmark.y - center_y) / scale,
                    landmark.z / scale,
                )
                offset += 3
            vector[offset] = 1.0
            offset += 1
        else:
            offset += 21 * 3 + 1

    if offset != FRAME_FEATURES:
        raise RuntimeError("El esquema de features Holistic quedó desalineado.")
    return vector


def extract_video_sequence(
    video_path: Path,
    landmarker,
    sequence_length: int = SEQUENCE_LENGTH,
) -> np.ndarray:
    """Extract a uniform fixed-length sequence without writing video or landmarks."""
    if sequence_length < 2:
        raise ValueError("sequence_length debe ser al menos 2.")
    capture = cv2.VideoCapture(str(video_path))
    if not capture.isOpened():
        capture.release()
        raise RuntimeError(f"No pude abrir el video {video_path.name}.")

    fps = capture.get(cv2.CAP_PROP_FPS)
    frame_interval_ms = 1000.0 / fps if fps and fps > 0 else 33.333
    frame_vectors: list[np.ndarray] = []
    last_timestamp = -1
    frame_index = 0
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            timestamp = max(round(frame_index * frame_interval_ms), last_timestamp + 1)
            last_timestamp = timestamp
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = landmarker.detect_for_video(
                mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), timestamp
            )
            frame_vectors.append(result_to_vector(result))
            frame_index += 1
    finally:
        capture.release()

    if not frame_vectors:
        raise RuntimeError(f"El video {video_path.name} no contiene cuadros legibles.")

    sampled_indices = np.linspace(0, len(frame_vectors) - 1, sequence_length).round().astype(int)
    return np.stack([frame_vectors[index] for index in sampled_indices])


def create_landmarker(model_path: Path):
    """Create one video-mode holistic task for reuse across clips."""
    options = mp.tasks.vision.HolisticLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=str(model_path)),
        running_mode=mp.tasks.vision.RunningMode.VIDEO,
        min_face_detection_confidence=0.5,
        min_pose_detection_confidence=0.5,
        output_face_blendshapes=True,
    )
    return mp.tasks.vision.HolisticLandmarker.create_from_options(options)
