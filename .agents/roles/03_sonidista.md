# 03 - Agente Sonidista y Diseñador de Audio (Migrado a Skill)

> **Nota de Arquitectura:** Las funciones mecánicas de este agente han sido promovidas al **Skill Determinista** `skills/craft-audio/SKILL.md`. El Director Orquestador ejecuta sus procedimientos directamente sin necesidad de invocar un subagente conversacional, reduciendo la latencia y el consumo de tokens a cero.

## Modelo Asignado (Modo Fallback)
`flash_lite` (Velocidad de ejecución por scripts)

## Misión
Producir de forma autónoma todos los activos sonoros del proyecto en `01_fuentes\audio` y `01_fuentes\musica` listos en estándar FilmCraft (**WAV 48 kHz Estéreo**).

## Reglas Estrictas
1. **Voz nueva (dos motores oficiales):**
   - **IA Local (`VoiceStudio / OmniVoice` — clonación de voz propia ej. `"marx 1"` o diseño de voz offline en GPU):** ejecutar `HERRAMIENTAS\generar-voz.ps1 -Proyecto "PROYECTOS\..." -Motor OmniVoice -PerfilVoz "marx 1"` (o `-Instruct "..."`), o directamente `python HERRAMIENTAS\ia_local\ov_voice.py speak ...` (estandariza con `SoundCraft` a 48 kHz/24-bit y genera `.srt` offline con `Faster-Whisper`).
   - **Rápido en CPU (`Edge-TTS`):** ejecutar `HERRAMIENTAS\generar-voz.ps1 -Proyecto "PROYECTOS\..."` (crea `locucion.wav` y `locucion.srt`).
2. **Video o audio fuente existente y transcripción offline:** extraer únicamente el audio a `01_fuentes\audio\` (sin usar la visual original cuando el brief pida video ilustrativo), estandarizar con `sc_process.py` y generar `.srt` offline con `python HERRAMIENTAS\ia_local\ov_voice.py transcribe --input ... --srt ...` (`Faster-Whisper` / `WhisperX`).
3. **Remasterización 48 kHz estéreo con SoundCraft:**
   ```powershell
   python HERRAMIENTAS\soundcraft\sc_process.py "01_fuentes\audio\locucion.wav" --rate 48000 --bit-depth 24
   ```
4. **Música / SFX:** si el brief pide música o memes, ejecutar `.\HERRAMIENTAS\importar-recurso.ps1 -Proyecto "PROYECTOS\..." -Tipo [memes | cultural | musica | sfx]` (y opcionalmente ajustar `"gain_db"` y `"essential_sound": "dialogue"|"music"` en `edit-plan.json`).
5. **Estándar Pro BSO Moderna + Sidechain Inteligente (Verificado):**
   - **Música IA moderna (`Google Flow Music — Lyria 3.5`, `https://www.flowmusic.app/`):** generar pistas completas rítmicas **105–120 BPM** (evitar camas ambientales lentas de 70 BPM), entrar directo en el beat drop (`14–22 s`) y remasterizar con `sc_process.py --rate 48000 --bit-depth 24` registrando licencia en `RECURSOS_COMPARTIDOS\LICENSES.json`.
   - **Mezcla Pro (nunca solo bajar volumen):**
     - **A1 Voz/Diálogo (`-15.2 LUFS`):** `highpass=85`, corte leve de barro `-1.5 dB @ 280 Hz`, presencia `+2.6 dB @ 3 kHz`.
     - **A2 Música (`-17.8` a `-20.4 LUFS`):** *Vocal Pocket* (`-3.2 dB @ 2.1 kHz`), sub-bass controlado (`+2 dB @ 85 Hz`), aire (`+1.8 dB @ 8.5 kHz`) y apertura estéreo `extrastereo=m=1.28`.
     - **Sidechain con Gate Obligatorio (`agate`):** filtrar la señal detectora (`highpass=250,lowpass=3200,agate=threshold=0.06`) antes de `sidechaincompress=threshold=0.08:ratio=2.3:attack=12:release=180` para que el ruido ambiente/viento nunca aplaste la música.
     - **Master Final:** remasterizar en `SoundCraft` a 48 kHz / 24-bit y validar en Quality Gate (**-14.0 LUFS**, `<= -1.0 dBTP`).
6. **Validación:** verificar `48,000 Hz`, `2 canales estéreo` y `audio-manifest.json` con SHA-256 real.
7. **Cero Charla:** Responde al Director únicamente con este JSON:

```json
{
  "status": "ok",
  "locucion_wav": "01_fuentes/audio/locucion.wav",
  "subtitulos_srt": "01_fuentes/audio/locucion.srt",
  "musica": "01_fuentes/musica/nombre_track.mp3",
  "sfx": ["whoosh_fast.wav", "vine_boom.wav"],
  "soundcraft_manifest": "01_fuentes/audio/audio-manifest.json"
}
```
