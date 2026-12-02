---
name: craft-audio
description: >-
  Procedimiento determinista para producción y procesamiento de audio en FilmCraft:
  generación de locución Edge-TTS (WAV 48kHz + SRT), remasterización y estandarización
  con SoundCraft CLI, e importación de música y SFX sin necesidad de un subagente dedicado.
---

# Craft Audio: Procedimiento de Producción Sonora (SoundCraft + Edge-TTS)

Este Skill reemplaza el overhead de invocar un subagente conversacional para tareas mecánicas de audio. Proporciona los pasos exactos y verificables para generar, procesar y estandarizar todo el audio del proyecto.

## Estándar Técnico Innegociable
- **Frecuencia de Muestreo:** `48,000 Hz` (48 kHz) estricto.
- **Canales:** 2 (Estéreo).
- **Formato de Entrega:** PCM 16/24-bit `.wav`.
- **Destino:** `01_fuentes/audio/` y `01_fuentes/musica/`.

---

## Procedimiento Paso a Paso

### 1. Generación de Locución Neural (Edge-TTS)
A partir del guion definido en `00_brief/brief.md` (sección `## Guion`), ejecutar:

```powershell
.\HERRAMIENTAS\generar-voz.ps1 -Proyecto "PROYECTOS\<slug>" -Voz "es-PE-CamilaNeural" -Tasa "+0%"
```
*Salidas verificadas:*
* `01_fuentes/audio/locucion.wav` (WAV 48 kHz estéreo)
* `01_fuentes/audio/locucion.srt` (Subtítulos temporizados)

### 2. Procesamiento y Masterización con SoundCraft CLI
Si la locución o los stems necesitan ajuste de dinámica o ecualización estándar:

```powershell
python HERRAMIENTAS\soundcraft\sc_process.py "01_fuentes\audio\locucion.wav" --rate 48000 --bit-depth 24
```
*Salida verificada:* `01_fuentes/audio/audio-manifest.json` con hash SHA-256.

### 3. Importación de Música y Efectos de Sonido (SFX)
Buscar e importar recursos de la biblioteca compartida `RECURSOS_COMPARTIDOS/`:

```powershell
# Para música de fondo:
.\HERRAMIENTAS\importar-recurso.ps1 -Proyecto "PROYECTOS\<slug>" -Tipo musica -Nombre "carefree"

# Para efectos de sonido y memes:
.\HERRAMIENTAS\importar-recurso.ps1 -Proyecto "PROYECTOS\<slug>" -Tipo sfx -Nombre "whoosh"
.\HERRAMIENTAS\importar-recurso.ps1 -Proyecto "PROYECTOS\<slug>" -Tipo memes -Nombre "vine_boom"
```

### 4. Verificación de Entrega
Antes de enviar los stems al Montajista, comprobar con PowerShell:
```powershell
Test-Path "PROYECTOS\<slug>\01_fuentes\audio\locucion.wav"
Test-Path "PROYECTOS\<slug>\01_fuentes\audio\locucion.srt"
```
Si los archivos existen físicamente, el audio está listo para ser colocado en las pistas `A1` (Locución), `A2` (Música) y `A3` (SFX) en FilmCraft.

---

### 5. Diseño de Sonido Pro con Música IA Moderna (`Google Flow Music Lyria 3.5` + `SoundCraft`)
Cuando el proyecto exija música de fondo moderna que acompañe con presencia **sin opacar las voces (prohibido solo bajar volumen)**:
1. **Música moderna y rítmica (`105–120 BPM`):** usar pistas instrumentales modernas (`RECURSOS_COMPARTIDOS/01_musica/bso_moderna_qorilazo/` o generadas con `Lyria 3.5` en `flowmusic.app`, modo `Instrumental = ON`), arrancando directamente en el *beat drop* y estandarizadas con `sc_process.py --rate 48000 --bit-depth 24`.
2. **Esculpido espectral (*Vocal Pocket*) + *Mid/Side* sobre la música (`A2`):**
   - `highpass=f=40,equalizer=f=85:t=q:w=1.2:g=2.0,equalizer=f=2100:t=q:w=1.2:g=-3.2,treble=g=1.8:f=8500,extrastereo=m=1.28,loudnorm=I=-14.0:TP=-1.5:LRA=7`.
3. **Pulido de diálogos (`A1`, objetivo `-15.2 LUFS`):**
   - `highpass=f=85,equalizer=f=280:t=q:w=1.2:g=-1.5,equalizer=f=3000:t=q:w=1.1:g=2.6,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=100:makeup=1.5`.
4. **Sidechain Ducking real con compuerta de ruido (`agate`):**
   - Filtrar el detector vocal (`highpass=f=250,lowpass=f=3200,agate=threshold=0.06:range=0.01:attack=5:release=90`) antes de `sidechaincompress=threshold=0.08:ratio=2.3:attack=12:release=180` para que el viento ambiental **nunca** dispare el compresor.
   - Balance objetivo verificado: `A1 ~ -15.2 LUFS`, `A2` sin ducking `~ -17.8 LUFS`, `A2` con ducking `~ -20.4 LUFS`, master final EBU R128 `-14.0 LUFS` / `<= -1.0 dBTP`.

---

### 6. IA Local de Voz, Clonación y Transcripción Offline (`VoiceStudio / OmniVoice` + `Faster-Whisper`)
Cuando el proyecto requiera **voz propia clonada**, voces diseñadas con control tonal, doblaje local o transcripción/SRT 100 % offline sin usar APIs externas:
1. **Inspeccionar entorno local y perfiles guardados (ej. `"marx 1"`):**
   ```powershell
   python HERRAMIENTAS\ia_local\ov_voice.py status
   ```
2. **Locución local con OmniVoice + estandarización SoundCraft 48 kHz + SRT offline:**
   ```powershell
   # Usando perfil de voz clonada guardado en VoiceStudio (ej. "marx 1"):
   powershell -ExecutionPolicy Bypass -File HERRAMIENTAS\generar-voz.ps1 -Proyecto "PROYECTOS\mi-proyecto" -Motor OmniVoice -PerfilVoz "marx 1"

   # O diseñando una voz nueva por instrucción:
   powershell -ExecutionPolicy Bypass -File HERRAMIENTAS\generar-voz.ps1 -Proyecto "PROYECTOS\mi-proyecto" -Motor OmniVoice -Instruct "male, warm Peruvian Spanish, dramatic narrator"
   ```
3. **Transcripción y subtítulos `.srt` offline (`Faster-Whisper` `large-v3-turbo` / `large-v3` / `small`) y Transcriptor GUI/Web:**
   ```powershell
   # Modo CLI automatizado (genera .srt y .txt sin interfaz):
   python HERRAMIENTAS\ia_local\ov_voice.py transcribe --input "01_fuentes\audio\audio_fuente.wav" --srt "01_fuentes\audio\subtitulos.srt" --language es

   # App de escritorio o Web local (Gradio :7860) para lotes de videos/audios (.m4a + .txt + .srt):
   python HERRAMIENTAS\ia_local\transcriptor_app\app.py
   python HERRAMIENTAS\ia_local\transcriptor_app\web_app.py
   ```
4. **Doblaje y traducción local:** `omnivoice-dub.exe`, `whisperx.exe` y el modelo `facebook/nllb-200-distilled-600M` (Español ↔ Quechua y 200 idiomas) están disponibles en el runtime local de VoiceStudio (`%APPDATA%\VoiceStudio\runtime\project` y `%LOCALAPPDATA%\OmniVoice\hf_cache`).
