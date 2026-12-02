# Mapa de Herramientas (`HERRAMIENTAS/`)

Todas las utilidades de producción están organizadas en 4 categorías:

## 1. Core del Pipeline (Raíz de `HERRAMIENTAS/`)
Scripts principales invocados por agentes, skills y pruebas automatizadas:
- `setup-entorno.ps1` — Detecta las 11 apps ArtCraft + IA local (`VoiceStudio / OmniVoice`), genera `config.local.json`, `mcp_config.json` y sincroniza el plugin/agentes globales (`-SincronizarGlobal`).
- `nuevo-proyecto.ps1` — Crea la estructura aislada en `PROYECTOS\AAAA-MM-DD_<slug>\` (incluye `01_fuentes\referencias\` y parámetro opcional `-Referencia "<ruta>"` que copia y analiza referencias automáticamente).
- `analizar-referencia.py` — Estudia referencias dentro del proyecto (`--project "PROYECTOS\..."`): videos (`ffprobe` + cortes `scdet` + `ebur128` + paleta HEX + collage 3x3 + `--transcribir`), textos `.txt`/`.md`/`.srt`, `.pdf` (`PdfCraft`) e imágenes, generando `00_brief\referencia\perfil_referencia.json` y `guia_estilo_referencia.md`.
- `generar-voz.ps1` — Locución neural + `.srt` con **`-Motor OmniVoice`** (IA local en GPU, ej. `-PerfilVoz "marx 1"`) o **`-Motor EdgeTTS`** (rápido en CPU).
- `importar-recurso.ps1` — Importa recursos con licencia desde `RECURSOS_COMPARTIDOS\`.
- `recortar-silencios.ps1` — Recorte automático de silencios (`auto-editor`).
- `abrir-filmcraft.ps1` — Lanza FilmCraft GUI fuera del job object con Bridge `:8765`.
- `montar-proyecto.py` — Montador determinista (`edit-plan.json` v1.0–v1.2 → `.fcproj` → master).
- `ejecutar-pipeline.ps1` — Orquestador completo + Quality Gate + `run.json`.
- `remediar-audio.py` — Remasterización de audio EBU R128 (`--out <master.mp4>`, sin reencodar video).
- `auditar-calidad.py` — Quality Gate estricto (`[-16.0, -13.0] LUFS`, `<= -1.0 dBTP`, 48 kHz estéreo).
- `crear-collage-qa.py` — Genera cuadrícula visual 2x2 (`collage_qc.png`) para auditoría.
- `resumir-timeline.ps1` — Inspección compacta de `.fcproj` sin saturar contexto.
- `test-pipeline-suite.ps1` — Suite hermética de pruebas automatizadas.
- `craft_common.py` / `esquema-edit-plan.schema.json` — Utilidades comunes y contrato JSON.

## 2. Motores Modulares ArtCraft & Remotion
- `anicraft/ac_render.py` — Animaciones 2D por keyframes (`AniCraft`).
- `craft_cards/card_render.py` — Slides y tarjetas (`DesignCraft`, `DeckCraft`, `FigCraft`).
- `effectcraft/ec_render.py` — Motion graphics ProRes 4444 RGBA (`EffectCraft`).
- `lightcraft/lc_develop.py` — Colorimetría no destructiva (`LightCraft`).
- `pdfcraft/pf_extract.py` — Extracción verificada de briefs/expedientes PDF (`PdfCraft`).
- `photocraft/pc_thumbnail.py` — Miniaturas y portadas de alto CTR (`PhotoCraft`).
- `remotion/rem_render.py` — Subtítulos kinéticos e infografías React RGBA (`Remotion 4.x`).
- `soundcraft/sc_process.py` — Remasterización y estandarización 48 kHz/24-bit (`SoundCraft`).
- `vectorcraft/vc_render.py` — Ilustración vectorial y SVG (`VectorCraft`).

## 3. IA Local (`HERRAMIENTAS/ia_local/`)
- `ia_local/ov_voice.py` — CLI portable para **`VoiceStudio / OmniVoice`** (`status`, `speak` con clonación/diseño de voz + `SoundCraft` 48 kHz + `.srt`, y `transcribe` offline con `Faster-Whisper`).
- `ia_local/transcriptor_app/` — App de escritorio (`app.py`, CustomTkinter) y Web (`web_app.py`, Gradio `:7860`) para extraer `.m4a` y transcribir videos a `.txt` + `.srt`.

## 4. Utilidades Auxiliares y Archivo
- `generadores_recursos/` — Scripts generadores de activos base (`generar_musica.py`, `generar_sfx.py`, `generar_culturales.py`, `generar_graficos.py`, `generar_memes.py`, `generar_pack_visual.py`).
- `mantenimiento/` — Scripts de diagnóstico y reparación del entorno (`reparar-plugin-telemetria.*`).
- `archivo_proyectos/` — Scripts puntuales históricos de proyectos ya cerrados (referencia).
