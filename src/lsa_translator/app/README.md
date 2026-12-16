# Aplicación local

`desktop_demo.py` abre una ventana Tkinter, inicia/pausa la cámara y muestra landmarks de manos. Los frames permanecen en memoria; al pausar o cerrar se libera la cámara. La pantalla indica que el modelo LSA no está disponible y no inventa texto.

```powershell
python -m pip install -e ".[vision]"
python -m pip install -e ".[speech]"
python scripts/download_hand_landmarker.py
lsa-prototype --camera-index 1
```

Es una demo técnica: no reconoce señas ni traduce. Permite escribir texto manualmente y solo lo lee en voz alta al pulsar el botón de confirmación. Usa la voz local del sistema; la disponibilidad de voz en español depende de Windows.
