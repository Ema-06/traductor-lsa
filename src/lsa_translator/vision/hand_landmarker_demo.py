"""Show webcam frames with MediaPipe hand landmarks. This is not LSA recognition."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import cv2
import mediapipe as mp

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_MODEL_PATH = PROJECT_ROOT / "models" / "hand_landmarker.task"
WINDOW_TITLE = "Traductor LSA | demo de landmarks"

# Hand skeleton edges from the 21-point MediaPipe Hand Landmarker topology.
HAND_CONNECTIONS = (
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17),
)


def _open_camera(camera_index: int) -> cv2.VideoCapture:
    """Open a Windows camera, preferring DirectShow and falling back to MSMF."""
    for backend in (cv2.CAP_DSHOW, cv2.CAP_MSMF):
        camera = cv2.VideoCapture(camera_index, backend)
        if camera.isOpened():
            camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            return camera
        camera.release()
    raise RuntimeError(
        f"No pude abrir la cámara {camera_index}. Cerrá otras apps que la usen y "
        "revisá el permiso de cámara de Windows. Podés indicar otro índice con --camera-index."
    )


def _draw_landmarks(frame, result) -> list[tuple[str, int, int]]:
    """Draw hand skeletons and return their labels and wrist coordinates."""
    height, width = frame.shape[:2]
    hands = result.hand_landmarks
    handedness = result.handedness

    labels = []
    for hand_index, hand in enumerate(hands):
        points = [
            (int(landmark.x * width), int(landmark.y * height))
            for landmark in hand
        ]

        for start, end in HAND_CONNECTIONS:
            cv2.line(frame, points[start], points[end], (60, 220, 100), 2, cv2.LINE_AA)

        for point in points:
            cv2.circle(frame, point, 4, (40, 90, 255), -1, cv2.LINE_AA)

        side = "mano"
        if hand_index < len(handedness) and handedness[hand_index]:
            side = handedness[hand_index][0].category_name
        wrist_x, wrist_y = points[0]
        labels.append((side, wrist_x, wrist_y))

    return labels


def run_demo(camera_index: int, model_path: Path) -> None:
    if not model_path.is_file():
        raise FileNotFoundError(
            f"No encuentro el modelo: {model_path}\n"
            "Descargalo con: python scripts/download_hand_landmarker.py"
        )

    camera = _open_camera(camera_index)
    options = mp.tasks.vision.HandLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=str(model_path)),
        running_mode=mp.tasks.vision.RunningMode.VIDEO,
        num_hands=2,
        min_hand_detection_confidence=0.5,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5,
    )

    frame_count = 0
    fps = 0.0
    fps_started = time.perf_counter()
    last_timestamp_ms = -1

    try:
        with mp.tasks.vision.HandLandmarker.create_from_options(options) as landmarker:
            cv2.namedWindow(WINDOW_TITLE, cv2.WINDOW_NORMAL)
            while True:
                ok, frame = camera.read()
                if not ok:
                    raise RuntimeError("La webcam dejó de entregar fotogramas.")

                timestamp_ms = time.monotonic_ns() // 1_000_000
                timestamp_ms = max(timestamp_ms, last_timestamp_ms + 1)
                last_timestamp_ms = timestamp_ms

                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
                result = landmarker.detect_for_video(mp_image, timestamp_ms)
                hand_labels = _draw_landmarks(frame, result)
                hand_count = len(hand_labels)

                frame_count += 1
                now = time.perf_counter()
                elapsed = now - fps_started
                if elapsed >= 1.0:
                    fps = frame_count / elapsed
                    frame_count = 0
                    fps_started = now

                # Mirror the camera image for a natural preview, then draw all
                # text on top so labels remain readable instead of mirrored.
                preview = cv2.flip(frame, 1)
                preview_height, preview_width = preview.shape[:2]
                for side, wrist_x, wrist_y in hand_labels:
                    preview_x = preview_width - 1 - wrist_x
                    label_x = min(max(preview_x + 8, 5), preview_width - 80)
                    cv2.putText(
                        preview,
                        side,
                        (label_x, max(wrist_y - 8, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.55,
                        (255, 255, 255),
                        2,
                        cv2.LINE_AA,
                    )

                status = f"Manos detectadas: {hand_count}/2 | {fps:.1f} FPS"
                cv2.putText(
                    preview,
                    status,
                    (12, 28),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.65,
                    (255, 255, 255),
                    2,
                    cv2.LINE_AA,
                )
                cv2.putText(
                    preview,
                    "Demo de landmarks, no traduce LSA | Q o ESC para salir",
                    (12, preview_height - 14),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (255, 255, 255),
                    1,
                    cv2.LINE_AA,
                )

                # The unmirrored frame still goes to MediaPipe, preserving
                # handedness while the preview behaves like a mirror.
                cv2.imshow(WINDOW_TITLE, preview)
                key = cv2.waitKey(1) & 0xFF
                if key in (ord("q"), 27):
                    break
    finally:
        camera.release()
        cv2.destroyAllWindows()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Vista previa local de landmarks de las manos; no reconoce vocabulario LSA."
    )
    parser.add_argument("--camera-index", type=int, default=0, help="Índice de webcam (por defecto: 0).")
    parser.add_argument(
        "--model",
        type=Path,
        default=DEFAULT_MODEL_PATH,
        help=f"Ruta del archivo .task (por defecto: {DEFAULT_MODEL_PATH}).",
    )
    args = parser.parse_args()

    try:
        run_demo(args.camera_index, args.model)
    except (FileNotFoundError, RuntimeError) as error:
        parser.exit(status=1, message=f"Error: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
