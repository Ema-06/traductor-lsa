# Aplicación local

`desktop_demo.py` abre una ventana Tkinter, inicia/pausa la cámara y muestra landmarks de pose y manos, además de detectar el rostro. Los frames y landmarks permanecen en memoria; al pausar o cerrar se libera la cámara. La pantalla indica que el modelo LSA no está disponible y no inventa texto.

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[vision,speech]"
.\.venv\Scripts\python.exe scripts\download_holistic_landmarker.py
.\.venv\Scripts\python.exe -m lsa_translator.app.desktop_demo --camera-index 1
```

Es una demo técnica: no reconoce señas ni traduce. Permite escribir texto manualmente y solo lo lee en voz alta al pulsar el botón de confirmación. Usa la voz local del sistema; la disponibilidad de voz en español depende de Windows.
