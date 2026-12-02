# Estudio de 3 Carpetas — Flujo Rápido con Aprendizaje de Referencia

Este espacio simplifica la producción de cualquier video a **3 carpetas claras**:

```text
ESTUDIO_3_CARPETAS/
├── 01_VIDEOS_ENTRADA/       # 1. Pon aquí los videos crudos o clips generados que quieres editar
├── 02_VIDEOS_REFERENCIA/    # 2. Pon aquí 1 o más videos ejemplo de CÓMO quieres que se edite y se vea el final
└── 03_VIDEOS_GENERADOS/     # 3. Aquí recibirás tus videos finales listos (.mp4 + .fcproj + portada)
```

## Cómo usarlo en 3 pasos
1. **(Opcional) Deja tus clips crudos** en `01_VIDEOS_ENTRADA\` (grabaciones, clips de Google Flow, audios, etc.). Si quieres que el sistema genere todo desde cero, déjala vacía.
2. **Deja 1 o varios videos de referencia** en `02_VIDEOS_REFERENCIA\` cuyo ritmo, subtítulos, encuadre, colores o estilo de edición quieras que el equipo aprenda.
3. **Pídelo en Antigravity:**
   > *"Usa `ESTUDIO_3_CARPETAS`: analiza la referencia de `02_VIDEOS_REFERENCIA`, edita los videos de `01_VIDEOS_ENTRADA` (o crea uno nuevo sobre [tema]) copiando ese estilo de edición y deja el resultado final en `03_VIDEOS_GENERADOS`."*

## Qué hace el equipo automáticamente
1. Ejecuta `python HERRAMIENTAS\analizar-referencia.py` sobre `02_VIDEOS_REFERENCIA\` para medir **ritmo de cortes (segundos por plano)**, **formato (`9:16`/`16:9`)**, **sonoridad LUFS**, **paleta de colores HEX**, **gancho inicial (`0–5 s`)** y generar una **hoja de contacto visual 3x3** (`collage_referencia_*.png`) + `guia_estilo_referencia.md`.
2. El Director, Guionista, Diseñador, Sonidista y Montajista aplican ese **estilo aprendido** usando los programas reales de la **Suite ArtCraft** (`FilmCraft`, `SoundCraft`, `PhotoCraft`, `EffectCraft`, `VectorCraft`, `Remotion`) y tu **IA local** (`OmniVoice` / `Faster-Whisper`).
3. Al pasar el Quality Gate (`-16 a -13 LUFS`, `<= -1.0 dBTP`), el proyecto queda versionado en `PROYECTOS\AAAA-MM-DD_<slug>\` **y** se deposita copia lista para publicar (`.mp4`, `.fcproj` editable y portada `.jpg`) en `03_VIDEOS_GENERADOS\`.
