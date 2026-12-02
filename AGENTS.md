# Guía de Agentes y Espacio de Trabajo para FilmCraft (`EditorVideo`)

Este archivo es la instrucción principal para cualquier agente, subagente o script que trabaje dentro de este repositorio (o cuando sea invocado desde cualquier otro workspace vía el plugin global `craft-video-studio`).
Todo el trabajo de edición se organiza **por proyecto** y es operado mediante la **Arquitectura Híbrida Verificable**: orquestación cognitiva en Antigravity con subagentes especializados, contratos JSON estrictos y la **Suite Completa ArtCraft** (11 aplicaciones nativas con soporte CLI/MCP):
- **NLE, Audio & Motion Core:** **FilmCraft** (NLE y Gráficos Esenciales `.fcproj`), **EffectCraft** (Motion Graphics ProRes RGBA), **SoundCraft** (DAW 48 kHz) y **PhotoCraft** (Miniaturas y retoque).
- **Suite Extendida Creativa & Documental:** **VectorCraft** (ilustración vectorial/SVG/logos), **AniCraft** (animación 2D por keyframes/GIF/MP4/Lottie), **DesignCraft** (maquetación editorial), **DeckCraft** (slides, gráficos y tablas), **FigCraft** (tarjetas UI/componentes), **LightCraft** (colorimetría no destructiva) y **PdfCraft** (extracción/auditoría de briefs y expedientes PDF).

> **REGLA INQUEBRANTABLE:** **NUNCA** sustituyas la edición en los programas Craft generando un video final completo con scripts ad-hoc de Python/PIL/FFmpeg. Todo video debe editarse en los programas reales Craft (y montarse/exportarse desde un proyecto nativo `.fcproj` de **FilmCraft**).

---

## 1. Arquitectura Híbrida Verificable (Agentes Cognitivos + Skills Deterministas)

Para evitar alucinaciones, reportes prematuros y pérdidas de tiempo, el sistema separa las decisiones creativas y espaciales de la ejecución mecánica mediante **Skills On-Demand** y **Agentes Cognitivos Especializados** (adoptando principios de `agency-agents`):

```text
                      [01. DIRECTOR ORQUESTADOR] (Antigravity)
                                  │
                                  ▼
                    [02. EL GUIONISTA / STORYTELLER] (flash_lite)
             (Escribe 00_brief/brief.md con gancho visual y tabla de beats)
                                  │
              ┌───────────────────┴───────────────────┐
              │ Contratos y Pautas en Paralelo        │
              ▼                                       ▼
     [SKILL: CRAFT-AUDIO]                   [04. DISEÑADOR VISUAL / REMOTION]
     (SoundCraft CLI + Edge-TTS)            (VectorCraft + AniCraft + EffectCraft
     (WAV 48kHz + SRT sin subagente)         + DesignCraft/DeckCraft + Remotion 4.x)
              │                                       │
              └───────────────────┬───────────────────┘
                                  │ Ingesta y Montaje Nativo (.fcproj)
                                  ▼
                        [05. EL MONTAJISTA] (FilmCraft CLI / Bridge MCP)
                  (A: edit-plan.json -> montar-proyecto.py; y/o
                   B: Live Bridge :8765 con Color Matte V1, Gráficos Esenciales
                      graphics.newShape/newText en V2, Logo V3, Subtítulos C1 y markers)
                                  │
                                  ▼
                       [SKILL: CRAFT-THUMBNAILS]
                  (PhotoCraft CLI thumbnail.jpg + manifest)
                                  │
                                  ▼
                      [SKILL: CRAFT-QUALITY-GATE]
                  - Sonoridad EBU R128: [-16, -13] LUFS (Hard Fail)
                  - True Peak: <= -1.0 dBTP (Hard Fail si supera)
                  - Collage visual 2x2 determinista (Safe Zones)
                                  │
              ┌───────────────────┴───────────────────┐
              │ ¿El usuario pide ajustes puntuales?   │
              ▼                                       ▼
     [06. CIRUJANO DE REVISIONES]           [LIBRO MAYOR CRIPTOGRÁFICO]
     (Minimal Change Engineer)              (Registra SHA-256 en run.json)
     (Zero scope creep, parches a .fcproj)
```

### Definiciones en `.agents/` (ver `.agents/README.md`)

#### A. Manuales de Roles Cognitivos (`.agents/roles/`)
1. `.agents/roles/01_director.md` — Orquestación, supervisión de ciclo de vida, despacho de agentes y ejecución de skills.
2. `.agents/roles/02_guionista.md` — Narrativa audiovisual, Fórmula Viral v2, hooks en los primeros 3 segundos y tabla de beats (*Visual Storyteller* y *TikTok Strategist*).
3. `.agents/roles/03_sonidista.md` — Audio 48 kHz, IA Local `VoiceStudio / OmniVoice`, `Lyria 3.5` moderna y Sidechain gated (`agate`).
4. `.agents/roles/04_disenador_visual.md` — Identidad visual, tipografía Bebas/Anton, márgenes seguros y activos nativos con `VectorCraft`, `AniCraft`, `EffectCraft`, `DesignCraft`/`DeckCraft`, `LightCraft` y `Remotion` (*Brand Guardian*).
5. `.agents/roles/05_montajista.md` — Montaje real en FilmCraft mediante **Modo A** (`HERRAMIENTAS/montar-proyecto.py` + `edit-plan.json`) y/o **Modo B** (edición nativa en vivo vía Bridge `:8765`: `Color Matte`, `graphics.newShape`/`graphics.newText`, `captions.import`/`captions.setStyle` en `C1`, `markers.add`, `render_preview` y export directo).
6. `.agents/roles/06_auditor_qa.md` — Auditoría visual 2x2 y verificación de Quality Gate.
7. `.agents/roles/07_disenador_miniaturas.md` — Portadas y miniaturas de alto CTR en PhotoCraft CLI.
8. `.agents/roles/08_cirujano_revisiones.md` — Modificaciones quirúrgicas no destructivas sobre proyectos existentes (*Minimal Change Engineer*, cero *scope creep*).

#### B. Subagentes Persistentes (`.agents/agents/`) y Skills Deterministas (`.agents/skills/`)
- `.agents/agents/*/agent.md` — Definiciones persistentes sincronizadas globalmente a `~/.gemini/config/agents/` mediante `HERRAMIENTAS/setup-entorno.ps1 -SincronizarGlobal`.
- `.agents/skills/*/SKILL.md` — 6 skills on-demand sincronizados al plugin global `craft-video-studio`:
  1. `craft-video-workflow` — Orquestación punta a punta cross-workspace ("flujo Craft nativo" para videos ilustrativos, documentales o de redes sociales sin improvisar scripts PIL/FFmpeg).
  2. `craft-suite-design` — Matriz operativa de los 11 programas ArtCraft (`VectorCraft`, `AniCraft`, `EffectCraft`, `DesignCraft`, `DeckCraft`, `FigCraft`, `LightCraft`, `PdfCraft`, `PhotoCraft`, `SoundCraft`, `FilmCraft`).
  3. `craft-audio` — Generación de locución IA Local (`OmniVoice` + `transcriptor_app` / `Faster-Whisper`) o `Edge-TTS`, BSO moderna (`Lyria 3.5` + Sidechain gated) y remasterización en `SoundCraft CLI` 48 kHz.
  4. `craft-remotion` — Generación de subtítulos cinéticos palabra por palabra, infografías animadas y rótulos web con Remotion 4.x CLI (`rem_render.py`) en ProRes 4444 RGBA con canal alfa.
  5. `craft-thumbnails` — Renderizado determinista de miniaturas y portadas de alto CTR con PhotoCraft CLI y manifiesto SHA-256.
  6. `craft-quality-gate` — Calificación estricta EBU R128 (`auditar-calidad.py`), collage 2x2 (`crear-collage-qa.py`) y verificación de márgenes seguros.

---

## 2. Formatos Oficiales de Trabajo

| Clave | Uso principal | Resolución | Aspecto | FPS | Audio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`vertical_1080`** | Reels, TikTok, Shorts (alta calidad) | `1080x1920` | `9:16` | `30` | `48000 Hz` estéreo |
| **`vertical_720`** | Reels, TikTok, Shorts (ligero / rápido) | `720x1280` | `9:16` | `30` | `48000 Hz` estéreo |
| **`horizontal_1080`** | YouTube, clases, presentaciones Full HD | `1920x1080` | `16:9` | `30` | `48000 Hz` estéreo |
| **`horizontal_720`** | Borradores rápidos o videos ligeros | `1280x720` | `16:9` | `30` | `48000 Hz` estéreo |
| **`cuadrado_1080`** | Feed cuadrado | `1080x1080` | `1:1` | `30` | `48000 Hz` estéreo |
| **`cine_1080_24`** | Estilo documental / narrativo | `1920x1080` | `16:9` | `24` | `48000 Hz` estéreo |

---

## 3. Estructura de Carpetas del Espacio

```text
EditorVideo/
├── AGENTS.md                        # Este manual maestro
├── COMO_PEDIR_UN_VIDEO.md           # Guía rápida para el usuario
├── CREDITS.md                       # Atribuciones formales de licencias (CC-BY Kevin MacLeod, CC0)
├── .agents/                         # Prompts de agentes, plantillas y mcp_config.json
├── HERRAMIENTAS/                    # Scripts de automatización local y Quality Gate
│   ├── setup-entorno.ps1            # Descubrimiento dinámico de la suite ArtCraft y generador MCP
│   ├── test-pipeline-suite.ps1      # Suite de 11 pruebas herméticas (incluye Multi-Craft + edit-plan v1.2)
│   ├── ejecutar-pipeline.ps1        # Orquestador: edit-plan -> montaje -> export -> Quality Gate
│   ├── montar-proyecto.py           # Montador determinista: edit-plan.json -> .fcproj + master
│   ├── auditar-calidad.py           # Quality Gate EBU R128 + canales + duración
│   ├── remediar-audio.py            # Normalización y remasterización a -14 LUFS / -1 dBTP
│   ├── effectcraft/                 # Motor de Motion Graphics (EffectCraft CLI)
│   │   ├── ec_render.py             # Renderizador ProRes 4444 RGBA y emisor de manifiesto
│   │   ├── validar-render.ps1       # Suite de validación con 3 pruebas negativas
│   │   └── templates/               # Plantillas limpias compiladas (.ectemplate)
│   ├── remotion/                    # Motor de Gráficos Web y Subtítulos Dinámicos (Remotion 4.x)
│   │   ├── rem_render.py            # Renderizador ProRes 4444 RGBA / MP4 y emisor de manifiesto
│   │   ├── package.json             # Dependencias React + Remotion CLI
│   │   └── src/                     # Composiciones React (Subtítulos cinéticos, infografías, rótulos)
│   ├── abrir-filmcraft.ps1          # Inicia FilmCraft con puerto MCP (:8765) de forma segura
│   ├── nuevo-proyecto.ps1           # Crea estructura con plantilla y sección ## Guion
│   ├── generar-voz.ps1              # Crea voz neural Edge-TTS (WAV 48kHz + .srt)
│   ├── recortar-silencios.ps1       # Limpia silencios automáticamente con auto-editor
│   ├── importar-recurso.ps1         # Copia activos con filtro por nombre
│   ├── crear-collage-qa.py          # Une capturas en cuadrícula 2x2 determinista
│   └── resumir-timeline.ps1         # Resumen compacto de FilmCraft en disco o memoria
├── _PLANTILLA/                      # Plantilla base de proyecto (brief.md con sección ## Guion)
├── RECURSOS_COMPARTIDOS/            # Biblioteca libre lista para producción (98+ activos)
│   ├── LICENSES.json                # Manifiesto estructurado de derechos y fuentes
│   ├── 01_musica/                   # Pistas libres CC-BY Incompetech + memes_y_virales/
│   ├── 02_efectos_sonido/           # SFX de cine + cultural_cusco_chumbivilcas/ + memes_y_virales/
│   ├── 03_animaciones_y_graficos/   # Overlays, viñetas, marcos_y_camaras/, pantalla_verde/
│   └── 04_licencias_y_fuentes/      # Fuentes TTF (Bebas Neue, Anton, Montserrat, Inter)
└── PROYECTOS/                       # Un subdirectorio por cada video
    └── test-golden-10s/             # Proyecto Golden de prueba integral verificado
```

### Estructura Interna de Cada Proyecto (`PROYECTOS/AAAA-MM-DD_slug/`)
- `00_brief/brief.md` — Objetivo, formato, guion (sección obligatoria `## Guion`) y tabla de tiempos.
- `00_brief/edit-plan.json` — **Contrato de montaje obligatorio**: secuencia, duración, pistas y clips con `start`/`in`/`out`.
- `01_fuentes/` — `video/`, `audio/`, `musica/`, `graficos/` (NUNCA borrar originales).
- `02_filmcraft/` — Proyectos `.fcproj` reales y versionados (`slug_v01.fcproj`) + `edit-manifest.json`.
- `03_exports/` — Videos finales `.mp4` validados por el Quality Gate (`_timeline.mp4` y `_master.mp4`).
- `04_previews/` — Capturas de revisión (`qa_01_*` a `qa_04_*`) y `collage_qc.png`.
- `05_logs/` — Bitácora `edit-log.md` y registro criptográfico `run.json`.

---

## 4. Montaje Determinista desde `edit-plan.json`

El pipeline **ya no valida un timeline existente como si fuera una edición nueva**. El contrato de montaje es `00_brief/edit-plan.json` y el único ejecutor es `HERRAMIENTAS/montar-proyecto.py`.

```json
{
  "schema_version": "1.0.0",
  "project": "2026-10-26_mi-proyecto",
  "sequence": { "name": "Principal", "width": 720, "height": 1280, "fps": 30, "sample_rate": 48000, "video_tracks": 3, "audio_tracks": 2 },
  "duration": 30.0,
  "allow_gaps": false,
  "tracks": {
    "V1": [
      { "source": "video/escena_01.mp4", "start": 0.0, "in": 0.0, "out": 10.0 },
      { "source": "video/escena_02.mp4", "start": 10.0, "in": 0.0, "out": 20.0 }
    ],
    "V2": [
      { "source": "graficos/overlay_01.mov", "start": 1.0, "in": 0.0, "out": 3.0 }
    ],
    "A1": [
      { "source": "audio/locucion_master.wav", "start": 0.0, "in": 0.0, "out": 30.0 }
    ],
    "A2": [
      { "source": "musica/musica_48k.wav", "start": 0.0, "in": 0.0, "out": 30.0 }
    ]
  },
  "output": { "slug": "mi-proyecto" }
}
```

- Las rutas son **relativas a `01_fuentes/`**. Para la biblioteca compartida se usa `"source_root": "shared"` y una `"license"` obligatoria.
- `montar-proyecto.py` valida existencia, duración real, solapamientos, huecos de V1, nombres duplicados y pistas; crea el `.fcproj`, importa los medios, coloca los clips, verifica la timeline contra el plan, exporta desde FilmCraft, normaliza el audio y ejecuta el Quality Gate antes de firmar el manifiesto.
- Salidas versionadas: `02_filmcraft/<slug>_vNN.fcproj`, `03_exports/<slug>_vNN_timeline.mp4`, `03_exports/<slug>_vNN_master.mp4` y `02_filmcraft/edit-manifest_vNN.json` + `edit-manifest.json`.
- El manifiesto incluye SHA-256 del plan, timeline, master y materias primas. El `run.json` debe usar rutas relativas y registrar todos los clips/música/plan/manifiesto.
- El esquema de referencia está en `HERRAMIENTAS/esquema-edit-plan.schema.json`.

### Comandos

```powershell
# Montaje + export + normalización + Quality Gate interno
python .\HERRAMIENTAS\montar-proyecto.py --project "PROYECTOS\mi-proyecto"

# Solo montar y verificar la timeline (sin exportar)
python .\HERRAMIENTAS\montar-proyecto.py --project "PROYECTOS\mi-proyecto" --no-export

# Pipeline completo: exige edit-plan.json
powershell -ExecutionPolicy Bypass -File .\HERRAMIENTAS\ejecutar-pipeline.ps1 -Proyecto "PROYECTOS\mi-proyecto"

# Auditoría explícita de un proyecto ya montado, sin editar nada
powershell -ExecutionPolicy Bypass -File .\HERRAMIENTAS\ejecutar-pipeline.ps1 -Proyecto "PROYECTOS\mi-proyecto" -PermitirTimelineExistente
```

`-PermitirTimelineExistente` es **solo para auditar** un proyecto histórico; no autoriza a copiar un `.fcproj` ajeno.

---

## 5. Reglas de Oro de Rendimiento, Tokens y Calidad

1. **Cero Reportes Anticipados (Regla Anti-Alucinación):** Ningún agente puede reportar `"status": "ok"` o `"completado"` sin que el archivo físico exista en disco y su hash sea verificable.
2. **Contratos Formales de Diseño:** El Diseñador no genera renders ciegos; produce `diseno.json` validado contra `essential.templateInfo`. El motor `ec_render.py` produce el render y el `render-manifest.json` con SHA-256.
3. **Quality Gate Innegociable:** El audio DEBE cumplir EBU R128 con sonoridad integrada en `[-16.0, -13.0] LUFS` y True Peak $\le -1.0$ dBTP. Si supera estos umbrales, el pipeline falla con `exit 1`. También se valida que el audio sea estéreo 48 kHz y que la duración coincida con el plan.
4. **Líneas de Tiempo Multitrack Reales en FilmCraft:** Todo export debe originarse en un `.fcproj` real de FilmCraft (ensamblado por `montar-proyecto.py` desde `edit-plan.json` y/o editado en vivo vía Bridge `:8765` con Gráficos Esenciales, `Color Matte` y subtítulos `C1` nativos), guardado en disco y con pistas organizadas (`V1`, `V2`, `V3`, `A1`, `A2`, `C1`). No se aceptan timelines copiados de otro proyecto ni videos finales renderizados con scripts ad-hoc fuera de FilmCraft.
5. **Inspección Compacta:** Prohibido imprimir el JSON crudo de `inspect sequence` en el chat; usar siempre `HERRAMIENTAS\resumir-timeline.ps1 -ForzarDisco`.
6. **Seguridad No Destructiva:**
   - **Nunca borrar** archivos dentro de `01_fuentes/`.
   - **Nunca sobrescribir** un export anterior en `03_exports/` sin subir versión (`_v01`, `_v02`).
   - Guardar siempre el `.fcproj` antes de exportar.
   - `run.json` no debe contener rutas absolutas ni artefactos Auto-Save.

---

## 6. Estándares Verificados de Producción Viral, Audio Pro y Generación IA

Reglas operativas delimitadas y validadas en producción real (novelas verticales, Reels/Shorts/TikTok y maratones):

### 6.1 Fórmula Viral v2 (Retención `0:00–0:03` y Tráfico Frío)
- **Arranque en tensión en el segundo `0.0` (Cold-Open `2.5–3.7 s`):** extraer el momento de mayor conflicto visual y sonoro del propio episodio y colocarlo al inicio en `V1`/`A1`, cortando limpiamente a la Escena 1 antes del segundo `0:04` (rompe la caída crítica de retención en `0:03–0:05`, con `0` créditos extra de IA).
- **Titular Gancho Superior Nativo (`V3`, solo `3.1–3.8 s`):** `essential_graphics` de FilmCraft en zona segura superior (`position: [540, 175]`, barra dorada `#FACC15` en `Y=115`, fondo `#100A0AE0`, 2 líneas legibles en silencio) que desaparece limpio tras el Cold-Open sin tocar rostros ni sombreros.
- **Estilo Cinematográfico Limpio:** **cero** placas PowerPoint/separadoras, **cero** pausa o cartela de Moraleja al final y **cero** SFX artificiales de transición (`whoosh`/`pop`/`riser`/`boom`) que rompan la inmersión dramática.
- **Subtítulos Nativos `C1`:** `Montserrat Bold 40`, `#FFFFFFFF`, `background: false`, `outline: 4.5`, `outlineColor: #000000FF`, `anchor: "bottom"`, `margin: 0.16`, sincronizados sobre envolventes RMS reales de `0.1 s`.
- **Publicación Orientada a Debate Real:** cerrar siempre el copy y un **primer comentario fijado** con una pregunta polémica que divida opiniones (prohibido el simple `"Comenta CAP X"`), más texto natural para compartir en grupos locales durante la primera hora.

### 6.2 Ingeniería de Sonido Pro (`SoundCraft` + `Google Flow Music Lyria 3.5`)
- **Música Moderna y con Ritmo:** para redes verticales y novelas dinámicas priorizar pistas instrumentales modernas (`105–120 BPM`, ej. fusión andina/urbana/pop-drama generadas con **Google Flow Music — Lyria 3.5** y masterizadas en `SoundCraft CLI` a `48 kHz / 24-bit`) frente a camas lentas o apagadas; entrar directo en el *beat drop* (sin intros lentas).
- **Edición Real de Sonido (prohibido solo bajar volumen):**
  - **Diálogos (`A1`, objetivo `~ -15.2 LUFS`):** `highpass=f=85`, de-mud `-1.5 dB @ 280 Hz`, presencia vocal `+2.6 dB @ 3.0 kHz`, compresión vocal `2.6:1`.
  - **Música (`A2`, objetivo `-17.8` a `-18.0 LUFS` sin ducking -> `-20.2` a `-20.6 LUFS` con ducking):** pegada moderna `+2 dB @ 85 Hz`, hueco musical suave `-3.2 dB @ 2.1 kHz` (*Vocal Pocket*), brillo `+1.8 dB @ 8.5 kHz` y apertura espacial *Mid/Side* (`extrastereo=m=1.25..1.28`) dejando el centro libre para las voces.
  - **Sidechain Ducking con Compuerta de Ruido (`agate`):** el detector vocal DEBE filtrar `250–3200 Hz` y pasar por `agate=threshold=0.06` antes de `sidechaincompress` (`threshold=0.08:ratio=2.3:attack=12:release=180`) para que el viento ambiental **nunca** hunda la música, logrando una bajada musical limpia de `2.5–3.0 dB` solo al hablar.
  - **Remediación:** usar `python HERRAMIENTAS\remediar-audio.py "<in.mp4>" --out "<master.mp4>"` (`-c:v copy`, sin reencodar el video de FilmCraft).

### 6.3 Generación de Video IA con Google Flow (`Omni 1.2 Flash 360p 9:16`)
- **Encuadre Full-Bleed:** iniciar todo prompt con `Full-bleed edge-to-edge native vertical 9:16..., NO borders, NO letterboxing, NO blurred bars top or bottom`.
- **Anti-Clonación Facial:** usar máximo **`<= 4` referencias por toma** (3 personajes + 1 locación) indicando explícitamente `"Strictly N distinct people in frame"`.
- **Cero Equipo Visible:** prohibido escribir `"tripod"` en prompts; usar `"smooth static framing, natural realistic scene with no equipment visible"`.
- **Sanitización de Audio/Política:** evitar en diálogos hablados términos bancarios/financieros explícitos (`banco`, `préstamo`, `cuota`, `intereses`, `usura`, montos en soles) y gatillos de violencia/veneno/estafa; usar equivalentes narrativos naturales (`plazo`, `cláusula`, `trampa`, `forraje malogrado`).
- **Escalado Limpio:** `lanczos` a `1080x1920`, `unsharp=5:5:0.45`, micro-grano `noise=alls=3:allf=t`, `30 fps`, `48 kHz` estéreo, seguido de inspección visual obligatoria en hoja de contacto antes del montaje.

### 6.4 Versión Película Continua / Maratón en FilmCraft
- Al unir múltiples capítulos en partes largas (ej. `Parte 1: Caps 1–8` y `Parte 2: Caps 9–16`), conservar **1 solo Cold-Open** al segundo `0.0` de cada parte y **eliminar** todos los Cold-Opens internos para mantener continuidad cinematográfica ininterrumpida, con música unificada por arcos, crossfades suaves y tabla de marcas de tiempo por capítulo.

### 6.5 IA Local de Voz, Clonación, Doblaje, Transcripción y Traducción (`VoiceStudio / OmniVoice`)
El estudio cuenta con motor de **IA local en GPU** (`VoiceStudio` + `k2-fsa/OmniVoice`, `WhisperX`, `Faster-Whisper` y `NLLB-200`) listo para operar 100 % offline sin créditos externos:
- **Wrapper determinista portable:** `HERRAMIENTAS\ia_local\ov_voice.py` (resuelve automáticamente `%APPDATA%\VoiceStudio\runtime\project` y `%LOCALAPPDATA%\OmniVoice\hf_cache`, y se registra en `HERRAMIENTAS\config.local.json` vía `setup-entorno.ps1`).
- **Capacidades locales verificadas:**
  - **Clonación y Síntesis Neural de Voz (`k2-fsa/OmniVoice`):** usar perfiles locales guardados en `omnivoice.db` (ej. voz propia del usuario `--profile "marx 1"`), clonación *zero-shot* (`--ref-audio` + `--ref-text`) o diseño de voz por instrucción (`--instruct`).
  - **Integración directa en locución:** `HERRAMIENTAS\generar-voz.ps1 -Proyecto "PROYECTOS\..." -Motor OmniVoice -PerfilVoz "marx 1"` (o `-Instruct "..."`), con estandarización automática a **WAV 48 kHz / 24-bit estéreo** vía `SoundCraft` (`sc_process.py`) + generación de subtítulos `.srt` offline y manifiesto `SHA-256`.
  - **Doblaje y Lotes locales:** `omnivoice-dub.exe` y `omnivoice-infer-batch.exe` disponibles en el `.venv` de VoiceStudio.
  - **Transcripción y Subtítulos Offline (`WhisperX` / `Faster-Whisper`):** modelos `large-v3-turbo-ct2`, `large-v3`, `sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`, `small` y `base` disponibles en caché local mediante `python HERRAMIENTAS\ia_local\ov_voice.py transcribe --input <audio> --srt <out.srt>`.
  - **Transcriptor de Videos y Conversor GUI/Web (`HERRAMIENTAS\ia_local\transcriptor_app\`):** app de escritorio (`app.py`, CustomTkinter) e interfaz web local (`web_app.py`, Gradio `:7860`) para extraer audio `.m4a` y transcribir videos/audios por lotes a `.txt` + `.srt` (listos para pista `C1` de FilmCraft) usando `faster-whisper` en GPU/CPU.
  - **Traducción Offline 200 idiomas (`facebook/nllb-200-distilled-600M`):** disponible en `hf_cache` de OmniVoice (incluye Español ↔ Quechua).
  - **Servidor MCP nativo de VoiceStudio:** `backend/mcp_server.py` (`generate_speech`, `clone_voice`, `transcribe`, `list_voices`, `check_health`), configurable con `OMNIVOICE_MCP_OUTPUT_MODE=files`.
- **Criterio de selección de motor de voz:** usar **`OmniVoice` local** cuando el proyecto pida la voz propia clonada del usuario, voces cinematográficas diseñadas, privacidad total offline o doblaje; usar **`Edge-TTS`** cuando se priorice velocidad instantánea en CPU o borradores rápidos. En GPU de 4 GB VRAM, descargar/cerrar otros modelos pesados antes de sintetizar lotes largos.

### 6.6 Estudio de 3 Carpetas y Aprendizaje por Referencias (`ESTUDIO_3_CARPETAS/`)
Flujo rápido opcional para que el usuario trabaje solo con **3 carpetas** sin navegar directorios técnicos:
- `ESTUDIO_3_CARPETAS\01_VIDEOS_ENTRADA\` — Videos crudos del usuario **y/o** carpeta donde el agente guarda copia de todos los fragmentos generados por IA (**Google Flow**, **Google Flow Music**, **OmniVoice**) dentro de `01_VIDEOS_ENTRADA\<slug>\` cuando se produce desde cero.
- `ESTUDIO_3_CARPETAS\02_VIDEOS_REFERENCIA\` — Acepta **referencias mixtas**: videos de ejemplo (`.mp4`/`.mov`/`.mkv`/`.webm`), **textos/guiones/notas de estilo** (`.txt`/`.md`/`.srt`/`.json`), **documentos `.pdf`** (extraídos con `PdfCraft`) e **imágenes de estilo/personajes** (`.png`/`.jpg`/`.webp`).
- `ESTUDIO_3_CARPETAS\03_VIDEOS_GENERADOS\` — Carpeta de salida final donde el Director deposita copia lista para publicar (`.mp4` + `.fcproj` editable + portada `.jpg` + copy) tras pasar Quality Gate, manteniendo el proyecto completo versionado en `PROYECTOS\AAAA-MM-DD_<slug>\`.
- **Protocolo obligatorio al detectar referencias:**
  1. Ingestar vía `.\HERRAMIENTAS\nuevo-proyecto.ps1 -Nombre "<slug>" -Formato <fmt> -UsarBandeja` (o copiar a `01_fuentes\referencias\`).
  2. Ejecutar `python HERRAMIENTAS\analizar-referencia.py --input "<carpeta_ref>" --out-dir "<proyecto>\00_brief\referencia"` (agregar `--transcribir` para analizar también el gancho verbal y WPM offline de videos).
  3. Leer `00_brief\referencia\guia_estilo_referencia.md` e inspeccionar visualmente `collage_referencia_*.png` y cualquier imagen de referencia con `read_file` **antes** de redactar `brief.md` o `edit-plan.json`, replicando ese ritmo (ASL), tono/historia, encuadre, paleta, estilo de subtítulos y energía sonora en FilmCraft/ArtCraft (sin copiar contenido protegido ajeno).
