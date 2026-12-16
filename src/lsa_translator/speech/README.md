# Voz local

`local_tts.py` usa pyttsx3/SAPI5 para leer texto escrito, sin red, solo cuando la interfaz llama `speak_confirmed_text` tras la acción explícita de la persona usuaria. Se instala con `python -m pip install -e ".[speech]"`.

La voz e idioma disponibles dependen de las voces instaladas en el sistema. Este módulo no recibe predicciones automáticamente y no evalúa si el texto representa correctamente una seña.
