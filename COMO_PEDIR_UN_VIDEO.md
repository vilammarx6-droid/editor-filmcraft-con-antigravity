# Cómo Pedir un Video al Equipo de Agentes

Esta guía te muestra cómo encargar un video al equipo de agentes con un solo mensaje y dejar que el sistema trabaje en paralelo.

---

## Opción 0: Trabajar con Referencias (Video, Texto, PDF o Imágenes) Dentro de Cada Proyecto

Cada proyecto vive aislado en su propia carpeta `PROYECTOS\AAAA-MM-DD_<nombre>\` (nunca se mezclan proyectos) con sus 3 zonas claras:
1. **`01_fuentes\video\`** *(y `audio\`, `musica\`)* — Clips crudos tuyos o fragmentos generados por IA (**Google Flow**, **Flow Music**, **OmniVoice**).
2. **`01_fuentes\referencias\`** — Pon aquí tus referencias de **ese** proyecto: videos ejemplo (`.mp4`), textos/guiones (`.txt`/`.md`), documentos `.pdf` o imágenes de estilo (`.png`/`.jpg`).
3. **`03_exports\`** *(+ `.fcproj` editable en `02_filmcraft\`)* — Aquí queda tu video final terminado, portada `.jpg` y copy.

Solo pásame la ruta de tus referencias (o déjalas en `01_fuentes\referencias\`) y dime:
```text
Director, crea el proyecto "Mi Novela" tomando esta referencia [ruta de video/texto/PDF], aprende su estilo con analizar-referencia.py, genera/edita el video en FilmCraft y déjalo en 03_exports.
```

---

## Opción 1: Pedido Rápido con 1 Solo Prompt (Recomendado)

Pega un mensaje similar a este en el chat de Antigravity:

```text
Director, crea un nuevo video con los siguientes datos:
- Nombre: "Danza Chumbivilcana"
- Formato: vertical_720 (TikTok / Reels)
- Duración objetivo: 45 segundos
- Estilo: Dinámico, cultural andino con toques modernos
- Fuentes: Usa la voz 'es-PE-AlexNeural', música de RECURSOS_COMPARTIDOS/01_musica
  y efectos de sonido de wakawaqra y huaylía de RECURSOS_COMPARTIDOS/02_efectos_sonido/cultural_cusco_chumbivilcas/
- Contenido: Explica qué es el toque de Wakawaqra en Santo Tomás y por qué acompaña al Takanakuy.

Ejecuta el flujo completo con tu equipo de agentes (Guionista -> Sonidista y Diseñador en paralelo -> Montajista -> Auditor QA).
```

---

## Opción 2: Flujo Paso a Paso por Fases

Si prefieres supervisar cada etapa antes de que el Montajista arme el timeline en FilmCraft:

### Fase 1: Creación del Proyecto y Brief
```powershell
.\HERRAMIENTAS\nuevo-proyecto.ps1 -Nombre "Mi Nuevo Video" -Formato vertical_720
```
Pídele al Director:
> *"Lee `PROYECTOS\AAAA-MM-DD_mi-nuevo-video\00_brief\brief.md`. Lanza al Guionista para estructurar el gancho, el guion y la tabla de escenas por segundos. No edites aún, muéstrame el plan."*

### Fase 2: Producción de Activos en Paralelo
Una vez aprobado el guion:
> *"Lanza en paralelo al Sonidista (para generar la voz WAV 48kHz con Edge-TTS y los subtítulos .srt) y al Diseñador Visual (para preparar los gráficos, viñetas y overlays)."*

### Fase 3: Contrato de Montaje Nativo (`edit-plan.json` v1.2) o Bridge en Vivo `:8765`
Crea `00_brief/edit-plan.json` (soporta video/imágenes estáticas con `motion`, `color_matte`, `essential_graphics`, audio 48 kHz con `gain_db`/`essential_sound`, `captions` C1 y `markers`). Luego ejecuta el montador determinista:
```powershell
python .\HERRAMIENTAS\montar-proyecto.py --project "PROYECTOS\AAAA-MM-DD_mi-nuevo-video"
```
El montador crea el `.fcproj` nativo en FilmCraft, construye todas las capas editables, verifica la timeline y exporta el master. Si necesitas editar interactivamente o inspeccionar en la GUI (por ejemplo videos ilustrativos por capas con Bridge MCP), abre FilmCraft con:
```powershell
.\HERRAMIENTAS\abrir-filmcraft.ps1 -Proyecto "PROYECTOS\AAAA-MM-DD_mi-nuevo-video"
```
También funciona desde **cualquier carpeta o workspace** (por ejemplo `Downloads`) gracias al plugin global **`craft-video-studio`**: el equipo ingerirá tu video, audio, logo o PDF hacia `EditorVideo\PROYECTOS\AAAA-MM-DD_slug\`, usará los motores reales Craft (`VectorCraft`, `AniCraft`, `EffectCraft`, `DeckCraft`/`DesignCraft`/`FigCraft`, `LightCraft`, `PdfCraft`, `SoundCraft`, `PhotoCraft`, `Remotion`) y dejará el `.fcproj` y el `.mp4` validados.

### Fase 4: Auditoría QA y Quality Gate
Ejecuta:
```powershell
powershell -ExecutionPolicy Bypass -File .\HERRAMIENTAS\ejecutar-pipeline.ps1 -Proyecto "PROYECTOS\AAAA-MM-DD_mi-nuevo-video"
```
El pipeline genera el collage 2x2, valida EBU R128, estéreo 48 kHz, duración y resolución, y firma `run.json` con rutas relativas y todos los artefactos.

---

## Consejos para Obtener los Mejores Resultados

1. **Especifica siempre el formato:** Indica si es `vertical_1080` (Reels/Shorts alta calidad), `vertical_720` (rápido/ligero) o `horizontal_1080` (YouTube).
2. **Aprovecha los recursos compartidos:** Menciona si quieres música lofi, memes virales (*Pedro*, *Toca Toca*, *Coffin Dance*), instrumentos andinos (*Wakawaqra*, *Pututu*) o marcos de cámara estilo `REC`.
3. **Todo montaje nace de Craft / FilmCraft:** El pipeline canónico es headless con `montar-proyecto.py` (v1.2) y wrappers (`vc_render.py`, `ac_render.py`, `card_render.py`, `ec_render.py`, `lc_develop.py`, `pf_extract.py`, `sc_process.py`, `pc_thumbnail.py`); el puente MCP (`127.0.0.1:8765`) complementa la edición nativa en vivo dentro de FilmCraft. Nunca se generan videos finales "falsos" fuera de Craft.
