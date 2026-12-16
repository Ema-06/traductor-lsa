"""Small local desktop shell for camera/landmark inspection (no LSA inference)."""

from __future__ import annotations

import argparse
import base64
import queue
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import ttk


class DesktopDemo:
    def __init__(self, camera_index: int, model_path: Path) -> None:
        self.camera_index = camera_index
        self.model_path = model_path
        self.root = tk.Tk()
        self.root.title("Traductor LSA | prototipo local")
        self.root.geometry("900x680")
        self.root.minsize(720, 520)
        self.status = tk.StringVar(value="Cámara detenida")
        self.hand_status = tk.StringVar(value="Sin medición")
        self._events: queue.Queue[tuple[str, object]] = queue.Queue(maxsize=2)
        self._stop = threading.Event()
        self._worker: threading.Thread | None = None
        self._photo: tk.PhotoImage | None = None
        self._speech_worker: threading.Thread | None = None
        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.after(40, self._poll)

    def _build_ui(self) -> None:
        container = ttk.Frame(self.root, padding=16)
        container.pack(fill="both", expand=True)
        ttk.Label(container, text="Prototipo de visión local", font=("Segoe UI", 18, "bold")).pack(anchor="w")
        ttk.Label(
            container,
            text="Detecta landmarks de rostro, pose y manos. Todavía no reconoce ni traduce LSA.",
            wraplength=840,
        ).pack(anchor="w", pady=(4, 12))

        self.preview = ttk.Label(container, anchor="center", text="Iniciá la cámara para ver la vista previa")
        self.preview.pack(fill="both", expand=True)
        toolbar = ttk.Frame(container)
        toolbar.pack(fill="x", pady=(12, 4))
        ttk.Button(toolbar, text="Iniciar cámara", command=self.start).pack(side="left")
        ttk.Button(toolbar, text="Pausar cámara", command=self.pause).pack(side="left", padx=8)
        ttk.Label(toolbar, textvariable=self.hand_status).pack(side="right")
        ttk.Label(container, textvariable=self.status, foreground="#164e63").pack(anchor="w", pady=(8, 0))
        ttk.Label(container, text="Salida manual (no viene de una traducción LSA):").pack(anchor="w", pady=(14, 4))
        self.message = tk.Text(container, height=3, wrap="word")
        self.message.pack(fill="x")
        self.speech_button = ttk.Button(
            container,
            text="Confirmo: leer texto en voz alta",
            command=self.speak_manual_text,
        )
        self.speech_button.pack(anchor="e", pady=(6, 0))
        ttk.Label(
            container,
            text="El video se procesa en memoria y no se guarda. Al pausar o cerrar se libera la cámara.",
            wraplength=840,
        ).pack(anchor="w", pady=(4, 0))

    def _emit(self, event: tuple[str, object]) -> None:
        try:
            self._events.put_nowait(event)
        except queue.Full:
            try:
                self._events.get_nowait()
            except queue.Empty:
                pass
            try:
                self._events.put_nowait(event)
            except queue.Full:
                pass

    def start(self) -> None:
        if self._worker is not None and self._worker.is_alive():
            return
        self._stop.clear()
        self.status.set("Abriendo cámara…")
        self._worker = threading.Thread(target=self._camera_worker, daemon=True)
        self._worker.start()

    def pause(self) -> None:
        self._stop.set()
        self.status.set("Pausando y liberando cámara…")

    def _camera_worker(self) -> None:
        try:
            import cv2
            import mediapipe as mp

            if not self.model_path.is_file():
                raise FileNotFoundError(
                    f"Falta el modelo Holistic: {self.model_path}. "
                    "Descargalo con python scripts/download_holistic_landmarker.py"
                )
            options = mp.tasks.vision.HolisticLandmarkerOptions(
                base_options=mp.tasks.BaseOptions(model_asset_path=str(self.model_path)),
                running_mode=mp.tasks.vision.RunningMode.VIDEO,
                min_face_detection_confidence=0.5,
                min_pose_detection_confidence=0.5,
                output_face_blendshapes=True,
            )
            camera = None
            for backend in (cv2.CAP_DSHOW, cv2.CAP_MSMF):
                candidate = cv2.VideoCapture(self.camera_index, backend)
                if candidate.isOpened():
                    camera = candidate
                    break
                candidate.release()
            if camera is None:
                raise RuntimeError(f"No pude abrir la cámara {self.camera_index}.")
            camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            try:
                with mp.tasks.vision.HolisticLandmarker.create_from_options(options) as landmarker:
                    last_timestamp = -1
                    while not self._stop.is_set():
                        ok, frame = camera.read()
                        if not ok:
                            raise RuntimeError("La webcam dejó de entregar fotogramas.")
                        timestamp = max(time.monotonic_ns() // 1_000_000, last_timestamp + 1)
                        last_timestamp = timestamp
                        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                        result = landmarker.detect_for_video(
                            mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), timestamp
                        )
                        height, width = frame.shape[:2]
                        hands = [result.left_hand_landmarks, result.right_hand_landmarks]
                        hand_count = 0
                        for hand in hands:
                            if not hand:
                                continue
                            hand_count += 1
                            points = [(int(point.x * width), int(point.y * height)) for point in hand]
                            for start, end in ((0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8),
                                               (5,9),(9,10),(10,11),(11,12),(9,13),(13,14),(14,15),
                                               (15,16),(13,17),(17,18),(18,19),(19,20),(0,17)):
                                cv2.line(frame, points[start], points[end], (60, 220, 100), 2, cv2.LINE_AA)
                            for point in points:
                                cv2.circle(frame, point, 4, (40, 90, 255), -1, cv2.LINE_AA)
                        if result.pose_landmarks:
                            pose = result.pose_landmarks
                            pose_edges = ((11, 12), (11, 13), (13, 15), (12, 14), (14, 16),
                                          (11, 23), (12, 24), (23, 24))
                            pose_points = [(int(point.x * width), int(point.y * height)) for point in pose]
                            for start, end in pose_edges:
                                cv2.line(frame, pose_points[start], pose_points[end], (255, 180, 40), 2, cv2.LINE_AA)
                        face_present = bool(result.face_landmarks)
                        preview = cv2.flip(frame, 1)
                        ok, encoded = cv2.imencode(".png", preview)
                        if not ok:
                            continue
                        self._emit(("frame", (
                            base64.b64encode(encoded).decode("ascii"),
                            face_present,
                            bool(result.pose_landmarks),
                            hand_count,
                        )))
            finally:
                camera.release()
            self._emit(("stopped", None))
        except Exception as error:
            self._emit(("error", str(error)))

    def speak_manual_text(self) -> None:
        if self._speech_worker is not None and self._speech_worker.is_alive():
            return
        text = self.message.get("1.0", "end").strip()
        if not text:
            self.status.set("Escribí el texto que querés decir.")
            return
        self.speech_button.configure(state="disabled")
        self.status.set("Reproduciendo el texto que confirmaste…")
        self._speech_worker = threading.Thread(
            target=self._speech_task, args=(text,), daemon=True
        )
        self._speech_worker.start()

    def _speech_task(self, text: str) -> None:
        try:
            from lsa_translator.speech.local_tts import speak_confirmed_text

            speak_confirmed_text(text)
            self._emit(("speech_done", "Voz finalizada."))
        except Exception as error:
            self._emit(("speech_done", f"No se pudo reproducir: {error}"))

    def _poll(self) -> None:
        while True:
            try:
                kind, payload = self._events.get_nowait()
            except queue.Empty:
                break
            if kind == "frame":
                encoded, face_present, pose_present, hand_count = payload
                self._photo = tk.PhotoImage(data=encoded)
                self.preview.configure(image=self._photo, text="")
                self.hand_status.set(
                    f"Rostro: {'sí' if face_present else 'no'} · "
                    f"pose: {'sí' if pose_present else 'no'} · manos: {hand_count}/2"
                )
                self.status.set("Landmarks activos · modelo de reconocimiento LSA no disponible")
            elif kind == "stopped":
                self.status.set("Cámara detenida")
                self.hand_status.set("Sin medición")
                self.preview.configure(image="", text="Cámara detenida")
                self._photo = None
            elif kind == "error":
                self.status.set(f"No se pudo iniciar la demo: {payload}")
                self.hand_status.set("Sin medición")
            elif kind == "speech_done":
                self.status.set(str(payload))
                self.speech_button.configure(state="normal")
        self.root.after(40, self._poll)

    def close(self) -> None:
        self._stop.set()
        self.root.destroy()

    def run(self) -> None:
        self.root.mainloop()


def main() -> int:
    parser = argparse.ArgumentParser(description="Interfaz local de cámara y landmarks; no traduce LSA.")
    parser.add_argument("--camera-index", type=int, default=1)
    parser.add_argument(
        "--model",
        type=Path,
        default=Path(__file__).resolve().parents[3] / "models" / "holistic_landmarker.task",
    )
    args = parser.parse_args()
    DesktopDemo(args.camera_index, args.model).run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
