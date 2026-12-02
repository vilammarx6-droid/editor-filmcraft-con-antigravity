# Estudio de 3 Carpetas — Flujo Rápido con IA y Referencias (Video, Texto, PDF o Imágenes)

Este espacio simplifica la producción de cualquier video o novela IA a **3 carpetas claras**:

```text
ESTUDIO_3_CARPETAS/
├── 01_VIDEOS_ENTRADA/       # 1. Clips crudos tuyos O fragmentos generados por IA (Google Flow, Flow Music, OmniVoice)
├── 02_VIDEOS_REFERENCIA/    # 2. Referencias para que el equipo aprenda: videos (.mp4), textos/guiones (.txt/.md), PDFs (.pdf) o imágenes (.png/.jpg)
└── 03_VIDEOS_GENERADOS/     # 3. Videos finales terminados listos para publicar (.mp4 + .fcproj editable + portada .jpg)
```

## Cómo funciona según lo que pidas

### A. Si ya tienes clips crudos
1. Pon tus clips en `01_VIDEOS_ENTRADA\`.
2. Pon tus referencias (video ejemplo, notas de estilo en `.txt`/`.md`, guion, PDF o paleta en imagen) en `02_VIDEOS_REFERENCIA\`.
3. Pide en Antigravity: *"Usa `ESTUDIO_3_CARPETAS`, aprende las referencias de `02_VIDEOS_REFERENCIA`, edita `01_VIDEOS_ENTRADA` en FilmCraft y deja el final en `03_VIDEOS_GENERADOS`."*

### B. Si pides generar una novela o video completo con IA desde cero (o desde un texto)
1. *(Opcional)* Pon en `02_VIDEOS_REFERENCIA\` tu texto/historia/guion (`.txt`, `.md`, `.pdf`), imágenes de estilo/personajes (`.png`/`.jpg`) y/o un video ejemplo del ritmo de edición que quieres.
2. El equipo analiza primero `02_VIDEOS_REFERENCIA\` con `python HERRAMIENTAS\analizar-referencia.py` (extrae texto, PDF vía `PdfCraft`, ritmo de cortes `scdet`, paleta HEX y hoja visual 3x3).
3. Redacta guion y prompts, genera los fragmentos de video en **Google Flow (`Omni 1.2 Flash`)**, la música en **Google Flow Music (`Lyria 3.5`)** y/o voces locales en **OmniVoice**, y guarda copia de todos los fragmentos crudos en **`01_VIDEOS_ENTRADA\<nombre_proyecto>\`** (además de `PROYECTOS\...\01_fuentes\`).
4. Monta y edita todo de forma nativa en **FilmCraft (`ArtCraft Suite`)**, valida el Quality Gate (`-16 a -13 LUFS`, `<= -1.0 dBTP`) y entrega el master final + `.fcproj` + portada + copy en **`03_VIDEOS_GENERADOS\`**.
