---
name: craft-suite-design
description: Catalog and decision guide for all 11 ArtCraft native creative apps (FilmCraft, EffectCraft, VectorCraft, AniCraft, DesignCraft, DeckCraft, FigCraft, PhotoCraft, LightCraft, SoundCraft, PdfCraft) with verified CLI and MCP patterns for video and asset production.
---

# Catálogo Operativo de la Suite ArtCraft (11 Programas Craft)

Usa este skill para elegir y operar el programa **Craft** exacto antes de crear cualquier asset visual, sonoro, documental o de línea de tiempo. Las rutas actualizadas de cada binario se leen siempre desde `EditorVideo\HERRAMIENTAS\config.local.json` o `HERRAMIENTAS\setup-entorno.ps1`.

---

## Matriz de Decisión Rápida

| Necesidad del Video | Programa Craft Principal | Modos Soportados | Salida hacia FilmCraft |
| :--- | :--- | :--- | :--- |
| **Montaje multitrack, Color Matte, Gráficos Esenciales, C1 Subtítulos, Export Master** | **FilmCraft** (`filmcraft-cli` / `filmcraft.exe`) | Bridge MCP (`--bridge 127.0.0.1:8765 mcp`) + Headless CLI (`inspect`, `run`, `export`, `render`) | `.fcproj` + `.mp4` nativo |
| **Motion Graphics, Lower Thirds y Overlays animados con transparencia** | **EffectCraft** (`ec_render.py` / MCP) | MCP (`mcp --autosave --automation-read-root ...`) + CLI (`exec`, `run`, `render --template`) | `.mov` ProRes 4444 **RGBA** + `render-manifest.json` |
| **Ilustración vectorial minimalista, SVG, íconos, diagramas y logos limpios** | **VectorCraft** (`vc_render.py` / MCP) | MCP (`mcp --headless`) + Wrapper `HERRAMIENTAS\vectorcraft\vc_render.py` (`--svg`/`--commands`) | `.svg` / `.png` RGBA + `vector-manifest.json` |
| **Animación 2D vectorial con keyframes, íconos móviles o personajes simples** | **AniCraft** (`ac_render.py` / MCP) | MCP (`mcp`) + Wrapper `HERRAMIENTAS\anicraft\ac_render.py` (`--format gif\|png\|seq`) | Secuencia PNG / `.gif` / `.png` + `anim-manifest.json` |
| **Páginas editoriales, carteles tipográficos, portadas y grillas** | **DesignCraft** (`card_render.py` / MCP) | MCP (`mcp --automation-read-root ...`) + Wrapper `HERRAMIENTAS\craft_cards\card_render.py --engine designcraft` | `.png` / `.pdf` + `card-manifest.json` |
| **Presentaciones animadas, slides informativos y comparativas** | **DeckCraft** (`card_render.py` / MCP) | MCP (`mcp --automation-read-root ...`) + Wrapper `HERRAMIENTAS\craft_cards\card_render.py --engine deckcraft --transparent` | `.png` RGBA / `.gif` + `card-manifest.json` |
| **Componentes UI, auto-layout, mockup de pantallas, cards de redes** | **FigCraft** (`card_render.py` / MCP) | MCP (`mcp --automation-read-root ...`) + Wrapper `HERRAMIENTAS\craft_cards\card_render.py --engine figcraft` | `.png` RGBA / `.svg` + `card-manifest.json` |
| **Miniaturas CTR, composición raster, recorte y optimización** | **PhotoCraft** (`pc_thumbnail.py` / MCP) | MCP (`mcp --automation-read-root ... --automation-write-root ...`) + `HERRAMIENTAS\photocraft\pc_thumbnail.py` | `thumbnail.jpg` + `thumbnail-manifest.json` |
| **Revelado RAW, colorimetría, exposición y gradación no destructiva** | **LightCraft** (`lc_develop.py` / MCP) | MCP (`mcp --compact`) + Wrapper `HERRAMIENTAS\lightcraft\lc_develop.py` (`--set KEY=VAL`) | `.jpg` / `.png` + `lightcraft-manifest.json` |
| **Limpieza de audio, resampling 48 kHz, dither 24-bit y mezcla DAW** | **SoundCraft** (`sc_process.py` / MCP) | MCP (`mcp --automation-read-root ...`) + `HERRAMIENTAS\soundcraft\sc_process.py` | `.wav` 48,000 Hz estéreo + `audio-manifest.json` |
| **Lectura, extracción, renderizado de páginas o auditoría de PDFs fuente** | **PdfCraft** (`pf_extract.py` / MCP) | MCP (`mcp --compact`) + Wrapper `HERRAMIENTAS\pdfcraft\pf_extract.py` (`--pages` `--dpi`) | `extracted_text.txt` / PNGs + `pdf-manifest.json` |

> Extra: **`artcraft-launcher.exe`** (en `craft_tools\craft-launcher\`) actúa como lanzador unificado de escritorio para todas las apps instaladas.

---

## Notas Técnicas Clave por Motor (Verificadas por CLI)

1. **FilmCraft (`filmcraft-cli.exe`):**
   - Headless MCP: `filmcraft-cli.exe mcp` (para inspección/edición sin ventana).
   - Live Bridge MCP (GUI visible en pantalla): lanzar GUI primero fuera del job object con `Invoke-CimMethod Win32_Process Create` ejecutando `filmcraft.exe --control 8765 --no-recover <fcproj>` (o usar `HERRAMIENTAS\abrir-filmcraft.ps1`), y conectar CLI/MCP con `--bridge 127.0.0.1:8765 mcp`.
   - Comandos clave para videos nativos editables: `graphics.newShape`, `graphics.newText`, `graphics.set`, `captions.import`, `captions.setStyle`, `markers.add`, `timeline.place`, `file.save`, `file.exportMedia`.
2. **VectorCraft (`vectorcraft-cli.exe` + `HERRAMIENTAS\vectorcraft\vc_render.py`):**
   - Wrapper determinista: `python HERRAMIENTAS\vectorcraft\vc_render.py --svg icono.svg --out 01_fuentes\graficos\icono.png --scale 2` (o `--commands script.json`). Emite `vector-manifest.json` con dimensiones y alfa verificados.
   - Soporta `vectorcraft-cli.exe mcp --headless --automation-read-root <DIR> --automation-write-root <DIR>` (acepta múltiples raíces) o `--connect 127.0.0.1:7979` si la GUI está abierta.
3. **AniCraft (`anicraft-cli.exe` + `HERRAMIENTAS\anicraft\ac_render.py`):**
   - Wrapper determinista: `python HERRAMIENTAS\anicraft\ac_render.py --in scene.anicraft --commands anim.json --format seq --out 01_fuentes\graficos\anim_seq --from 1 --to 30` (también `--format gif|png`). Emite `anim-manifest.json`.
   - Soporta `anicraft-cli.exe mcp` sin argumentos de raíz.
4. **EffectCraft (`effectcraft-cli.exe` + `HERRAMIENTAS\effectcraft\ec_render.py`):**
   - Usa `HERRAMIENTAS\effectcraft\ec_render.py <diseno.json>` para templates `.ectemplate` con verificación automática de canal alfa (`pix_fmt=yuva444p10le`) y SHA-256 (`render-manifest.json`).
   - También admite `run --commands <archivo.jsonl|->` y `script FILE.jsx`.
5. **DeckCraft / DesignCraft / FigCraft (`HERRAMIENTAS\craft_cards\card_render.py`):**
   - Wrapper unificado:
     - `python HERRAMIENTAS\craft_cards\card_render.py --engine deckcraft --cmd "..." --transparent --out 01_fuentes\graficos\card.png` (en `deckcraft-cli render`, `<OUT>` es argumento posicional final; el wrapper también convierte `--cmd` a `--cmd-file` para no perder comillas JSON en PowerShell).
     - `python HERRAMIENTAS\craft_cards\card_render.py --engine designcraft --out 01_fuentes\graficos\editorial.png`
     - `python HERRAMIENTAS\craft_cards\card_render.py --engine figcraft --script ui.json --out 01_fuentes\graficos\ui_card.png`
   - Todos emiten `card-manifest.json` verificado y admiten MCP.
6. **LightCraft (`HERRAMIENTAS\lightcraft\lc_develop.py`) y PdfCraft (`HERRAMIENTAS\pdfcraft\pf_extract.py`):**
   - `python HERRAMIENTAS\lightcraft\lc_develop.py foto.png --set light.exposure=0.25 --out 01_fuentes\graficos\foto_graded.png` -> `lightcraft-manifest.json`.
   - `python HERRAMIENTAS\pdfcraft\pf_extract.py brief.pdf --out-dir 01_fuentes\graficos\pdf --pages 1,2 --dpi 150` -> `extracted_text.txt` + PNGs + `pdf-manifest.json`.
   - Restricción MCP: `photocraft-cli mcp` admite solo un `--automation-write-root`; `pdfcraft-cli mcp` admite solo un `--automation-read-root` y un `--automation-write-root`.
7. **SoundCraft (`soundcraft-cli.exe` + `HERRAMIENTAS\soundcraft\sc_process.py`):**
   - Siempre usa `python HERRAMIENTAS\soundcraft\sc_process.py <entrada> --out <salida_48k.wav>` o `soundcraft-cli convert` para asegurar **48,000 Hz / 24-bit / estéreo**.
