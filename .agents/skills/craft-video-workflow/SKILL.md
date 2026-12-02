---
name: craft-video-workflow
description: Mandatory end-to-end production workflow for ANY video request across all workspaces using the native ArtCraft Suite (FilmCraft, EffectCraft, VectorCraft, AniCraft, DesignCraft, DeckCraft, FigCraft, PhotoCraft, LightCraft, SoundCraft, PdfCraft) and EditorVideo Quality Gate. Activate whenever the user asks to create, edit, illustrate, caption, assemble, or fix a video, Reel, TikTok, Short, or explainer.
---

# Flujo Maestro de Producción de Video (Suite ArtCraft + FilmCraft)

Este flujo es **obligatorio** cada vez que el usuario pida crear, editar, ilustrar, subtitular o rehacer un video — **sin importar en qué carpeta o workspace esté abierto Antigravity** (por ejemplo `C:\Users\marx_\Downloads`).

> [!CAUTION]
> **PROHIBICIÓN ABSOLUTA DE ATAJOS FALSOS:**
> **NUNCA** reemplaces la edición de los programas Craft generando un `.mp4` final directamente con scripts sueltos de Python (`PIL`/`Pillow`, `MoviePy`, `OpenCV` o `ffmpeg` dibujando texto/placas sobre canvas).
> Todo video debe producirse con los programas reales de **ArtCraft** y quedar **100% editable en un proyecto nativo `.fcproj` de FilmCraft**, validado por Quality Gate.

---

## 0. Enrutamiento Cross-Workspace (si el prompt llega desde fuera de `EditorVideo`)

Repositorio maestro:
`C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo`

1. Crea (con `.\HERRAMIENTAS\nuevo-proyecto.ps1` o manualmente respetando la estructura) un proyecto en:
   `EditorVideo\PROYECTOS\AAAA-MM-DD_<slug>\` con `00_brief\`, `01_fuentes\{video,audio,musica,graficos}\`, `02_filmcraft\`, `03_exports\`, `04_previews\`, `05_logs\`.
2. Copia/ingesta cualquier archivo entregado por el usuario (video fuente, audio, logo, imagen, PDF) dentro de `01_fuentes\` para no depender de rutas volátiles externas.
3. Si el usuario pidió el video desde otra carpeta (ej. `Downloads`), al finalizar deja el resultado canonizado en `EditorVideo\PROYECTOS\...\02_filmcraft\` y `03_exports\`, y opcionalmente entrega copia limpia del `.fcproj` / `.mp4` en la carpeta origen si el usuario trabaja allí.

---

## Fase 1 — Brief, Análisis de Fuentes y Guion (`guionista-filmcraft`)

1. Si el usuario entrega un `.pdf` (expediente, guion, documento), extrae su texto y páginas primero con **`PdfCraft`** (`python HERRAMIENTAS\pdfcraft\pf_extract.py "<doc.pdf>" --out-dir "01_fuentes\graficos\pdf"` o `pdfcraft` MCP).
2. Si el usuario entrega un video fuente y dice *"usa el audio, no uses su visual"* (adaptación ilustrativa / minimalista / redes sociales):
   - No coloques el video original en `V1`.
   - Extrae únicamente el audio a `01_fuentes\audio\` y genera transcripción exacta con marcas de tiempo (`.srt`).
3. Redacta `00_brief\brief.md` con formato (`vertical_1080`, `horizontal_1080`, `cuadrado_1080`, `cine_1080_24`), paleta exacta (ej. colores del logo del usuario), tipografía (`Bebas Neue`, `Anton`, `Montserrat`, `Inter`), safe zones verticales (`15%` sup, `22%` inf, `15%` der) y tabla de beats minuto/segundo.

---

## Fase 2 — Producción de Audio e Insumos Craft en Paralelo

### A. Audio (`craft-audio` / `sonidista-filmcraft`)
1. Voz nueva: `.\HERRAMIENTAS\generar-voz.ps1 -Proyecto "<ruta>" -NombreSalida "locucion"`.
2. Audio existente o stems: procesa siempre con **`SoundCraft CLI`** (`python HERRAMIENTAS\soundcraft\sc_process.py`) o `soundcraft` MCP a **48,000 Hz estéreo (2 canales)**.
3. Música/SFX compartidos: importa con `.\HERRAMIENTAS\importar-recurso.ps1` respetando `RECURSOS_COMPARTIDOS\LICENSES.json`.

### B. Activos Visuales Ilustrativos y Motion (`craft-suite-design` / `disenador-filmcraft`)
Usa el programa Craft adecuado (mediante sus wrappers deterministas con manifiesto SHA-256 en `01_fuentes\graficos\` y/o MCP):
- **`VectorCraft`** (`HERRAMIENTAS\vectorcraft\vc_render.py` / MCP): logos transparentes limpios, íconos vectoriales, diagramas minimalistas, placas SVG/PNG RGBA (`vector-manifest.json`).
- **`AniCraft`** (`HERRAMIENTAS\anicraft\ac_render.py` / MCP): íconos y escenas vectoriales 2D animadas por keyframes a GIF/PNG/secuencia (`anim-manifest.json`).
- **`EffectCraft`** (`HERRAMIENTAS\effectcraft\ec_render.py` / MCP): motion graphics y lower thirds en **ProRes 4444 RGBA (`.mov`)** (`render-manifest.json`).
- **`DeckCraft` / `DesignCraft` / `FigCraft`** (`HERRAMIENTAS\craft_cards\card_render.py` / MCP): tarjetas editoriales, comparativas, slides con `--transparent` y UI cards (`card-manifest.json`).
- **`LightCraft` / `PhotoCraft`** (`HERRAMIENTAS\lightcraft\lc_develop.py` / MCP): gradación de color no destructiva (`lightcraft-manifest.json`) o recorte de imágenes de referencia.
- **`Remotion`** (`HERRAMIENTAS\remotion\rem_render.py`): subtítulos kinéticos o infografías React ProRes 4444 RGBA cuando se requiera animación tipográfica por palabra.

---

## Fase 3 — Edición y Montaje Nativo en FilmCraft (`montajista-filmcraft`)

El proyecto **DEBE** quedar armado como `.fcproj` real en `02_filmcraft\<slug>_vNN.fcproj` usando uno de estos dos caminos (o ambos combinados):

### Camino A — Montaje Determinista de Clips y Capas Nativas (`montar-proyecto.py` v1.2)
Ideal tanto para montajes multimedia como para videos ilustrativos reproducibles:
1. Redacta `00_brief\edit-plan.json` (`schema_version: "1.2.0"`, validado contra `HERRAMIENTAS\esquema-edit-plan.schema.json`). Ahora soporta nativamente:
   - Clips multimedia e **imágenes estáticas** (`.png`/`.jpg`/`.webp` con `"duration"`/`"out"` y `"motion": {"position","scale","rotation","opacity"}`).
   - **`"type": "color_matte"`** en `V1..Vn` (`file.newColorMatte`).
   - **`"type": "essential_graphics"`** con `"shapes"` y `"texts"` (`graphics.newShape`, `graphics.newText`, `graphics.set`).
   - Ajustes por clip de audio: `"gain_db"` y `"essential_sound"` (`"dialogue"|"music"|"sfx"|"ambience"`).
   - **`"captions"`** (`.srt` importado y estilizado en `C1`) y **`"markers"`** de capítulo.
2. Ejecuta:
   ```powershell
   python .\HERRAMIENTAS\montar-proyecto.py --project "PROYECTOS\AAAA-MM-DD_slug"
   ```
   Esto crea `.fcproj`, construye cada pista, verifica la timeline contra el plan, exporta desde FilmCraft, normaliza a EBU R128 y emite `edit-manifest.json`.

### Camino B — Edición Nativa en Vivo vía Bridge `:8765` (El Flujo Ilustrativo Editables por Capas)
Ideal para videos **minimalistas, ilustrativos, explicativos o de redes sociales con subtítulos llamativos**, para que el usuario abra FilmCraft y vea cada fondo, forma, título, logo, marcador y subtítulo **100% editable de forma nativa**:
1. Inicia o conecta FilmCraft GUI fuera del job object de shell:
   - Usa `.\HERRAMIENTAS\abrir-filmcraft.ps1 -Proyecto "<ruta>" -NonInteractive` (que ejecuta `Win32_Process Create` con `filmcraft.exe --control 8765`), o lanza `filmcraft.exe --control 8765` vía `Invoke-CimMethod Win32_Process Create`.
2. Opera sobre `filmcraft` MCP (`command_batch` / `command_run` con puente `127.0.0.1:8765`):
   - Configura secuencia (`vertical_1080` 1080x1920 @ 30fps, 48kHz, pistas V1..V3, A1..A2).
   - **`V1` (Fondos / Visual base):** `Color Matte` nativos con los colores de marca, imágenes de `VectorCraft`/`DesignCraft`, o clips base/secuencias de `AniCraft`.
   - **`V2` (Gráficos Esenciales editables / Overlays):** crea tarjetas y títulos nativos con `graphics.newShape` + `graphics.newText` + `graphics.set` (y/o overlays ProRes RGBA de `EffectCraft`/`Remotion`). Mantén todo dentro de safe zones.
   - **`V3` (Marca):** coloca el logo transparente (`01_fuentes/...`) con propiedades nativas de `Motion` (`Posición`, `Escala`).
   - **`A1` / `A2`:** audio principal 48 kHz estéreo (locución o audio extraído) y música con ducking.
   - **`C1` (Subtítulos nativos llamativos):** importa `.srt` con `captions.import` y estiliza fuente, negrita, tamaño alto impacto, contorno/caja de contraste y posición dentro de safe zone con `captions.setStyle`.
   - **Marcadores:** añade hitos de capítulo con `markers.add`.
3. Inspecciona visualmente fotogramas reales antes de exportar usando `render_preview` (MCP) o `filmcraft-cli render --seconds S --out frame.png` y captura `ui_screenshot` si editas en GUI.
4. Guarda explícitamente con `file.save` (`02_filmcraft\<slug>_v01.fcproj`) y exporta el video directamente desde FilmCraft (`file.exportMedia` o `filmcraft-cli --project ... export ...`).

---

## Fase 4 — Quality Gate, Remediación EBU R128 y Empaque

1. Si el audio exportado por FilmCraft está fuera de rango EBU R128, normaliza **únicamente el stream de audio** (conservando intacto el stream de video renderizado por FilmCraft) con:
   ```powershell
   python .\HERRAMIENTAS\remediar-audio.py "<export_filmcraft.mp4>" --out "<master.mp4>"
   ```
2. Ejecuta auditoría técnica estricta:
   ```powershell
   python .\HERRAMIENTAS\auditar-calidad.py "<master.mp4>" --expected-duration <seg>
   ```
   - Exige sonoridad integrada entre **-16.0 y -13.0 LUFS**, True Peak `<= -1.0 dBTP` y **48,000 Hz estéreo**.
3. Genera collage visual QA `04_previews\collage_qc.png` con `crear-collage-qa.py`.
4. Genera portada/miniatura de alto CTR con `PhotoCraft CLI`:
   ```powershell
   python .\HERRAMIENTAS\photocraft\pc_thumbnail.py --project "PROYECTOS\..." --title "TITULO" --aspect 9:16
   ```
5. Ejecuta verificación/auditoría final del pipeline (`ejecutar-pipeline.ps1 -PermitirTimelineExistente` si se editó vía Modo B) y confirma `run.json` con rutas relativas.

---

## Fase 5 — Revisiones Quirúrgicas (`cirujano-filmcraft`)

Ante cualquier corrección del usuario (cambiar color de una placa, mover subtítulos `C1`, corregir una palabra en `graphics.newText`, recortar un silencio):
- Sube versión (`_v02.fcproj`, `_v02_master.mp4`).
- Modifica **únicamente** la pista/clip pedido sin recrear el proyecto completo ni alterar audio si el cambio es solo visual.

---

## Fase 6 — Estándar Viral Vertical (`Fórmula Viral v2`) y Maratones
Para micro-novelas, Reels, TikTok y Shorts dirigidos a tráfico frío:
- **Cold-Open (`0:00–0:03`):** arrancar directamente en el momento de mayor tensión del episodio + **Titular Gancho Superior** nativo en `V3` (`essential_graphics`, `position: [540, 175]`, barra dorada `#FACC15`, fondo `#100A0AE0`, duración `3.1–3.8 s`, sin solapar rostros ni sombreros).
- **Sin relleno artificial:** cero placas PowerPoint, cero pausa de Moraleja final y cero SFX artificiales de transición.
- **Subtítulos `C1`:** `Montserrat Bold 40`, `#FFFFFFFF`, sin caja, `outline: 4.5` negro, `margin: 0.16`, sincronizados a RMS vocal.
- **Versión Película / Maratón:** al unir varios capítulos, incluir 1 solo Cold-Open al segundo `0.0` de cada parte y omitir los Cold-Opens internos para flujo cinematográfico continuo.
- **Publicación:** entregar copy con pregunta polémica real + primer comentario fijado + texto para grupos locales (evitar `"Comenta CAP X"`).

---

## Fase 7 — Estudio de 3 Carpetas y Aprendizaje por Referencias (`ESTUDIO_3_CARPETAS/`)
Cuando el usuario trabaje con el modo simple de 3 carpetas o entregue referencias (videos, textos, PDFs o imágenes):
1. **Estructura de las 3 carpetas:**
   - `ESTUDIO_3_CARPETAS\01_VIDEOS_ENTRADA\` — Clips crudos del usuario **y** carpeta donde se guarda copia de todos los fragmentos generados por IA (**Google Flow**, **Google Flow Music**, **OmniVoice**) dentro de `01_VIDEOS_ENTRADA\<slug>\`.
   - `ESTUDIO_3_CARPETAS\02_VIDEOS_REFERENCIA\` — Referencias mixtas: videos de ejemplo (`.mp4`/`.mov`), textos/guiones/notas (`.txt`/`.md`/`.srt`), documentos `.pdf` (extraídos con `PdfCraft`) e imágenes de estilo/personajes (`.png`/`.jpg`).
   - `ESTUDIO_3_CARPETAS\03_VIDEOS_GENERADOS\` — Carpeta final donde se entrega copia lista del `.mp4`, `.fcproj` editable, portada `.jpg` y copy de publicación.
2. **Ingesta y análisis automático antes de guionar o editar:**
   ```powershell
   .\HERRAMIENTAS\nuevo-proyecto.ps1 -Nombre "<slug>" -Formato vertical_1080 -UsarBandeja
   # O directamente sobre la carpeta de referencias:
   python .\HERRAMIENTAS\analizar-referencia.py --input "ESTUDIO_3_CARPETAS\02_VIDEOS_REFERENCIA" --out-dir "PROYECTOS\AAAA-MM-DD_<slug>\00_brief\referencia" --transcribir
   ```
3. **Inspección obligatoria:** leer `guia_estilo_referencia.md` (incluye textos, extractos PDF, paleta HEX y métricas de cortes) y abrir `collage_referencia_*.png` / imágenes de referencia con `read_file` para replicar el estilo, historia, ritmo y estética en FilmCraft/ArtCraft.
4. **Entrega:** guardar los fragmentos IA en `01_VIDEOS_ENTRADA\<slug>\` (respaldados en `01_fuentes\`) y, tras aprobar el Quality Gate, copiar el `.mp4` master, el `.fcproj` y la portada a `ESTUDIO_3_CARPETAS\03_VIDEOS_GENERADOS\`.
