# Conversor de Video a Audio & Transcriptor AI Local (`transcriptor_app`)

Herramienta gráfica y web 100 % offline para extraer audio (`.m4a`) y transcribir videos/audios largos a texto con marcas de tiempo (`.txt`) y subtítulos (`.srt` listos para la pista `C1` de FilmCraft) usando **`faster-whisper`** en GPU NVIDIA o CPU.

## Modos de ejecución
1. **App de Escritorio (CustomTkinter):**
   ```powershell
   python HERRAMIENTAS\ia_local\transcriptor_app\app.py
   ```
2. **Interfaz Web Local (Gradio en `http://127.0.0.1:7860`):**
   ```powershell
   python HERRAMIENTAS\ia_local\transcriptor_app\web_app.py
   ```
3. **Modo CLI automatizado para agentes (sin interfaz):**
   ```powershell
   python HERRAMIENTAS\ia_local\ov_voice.py transcribe --input "video.mp4" --srt "subtitulos.srt" --txt "transcripcion.txt" --language es
   ```
