# 03 — Guía Técnica de Producción: Google Flow (`Omni 1.2 Flash`) + BSO Original (`Lyria 3.5` / `SoundCraft`) + Postproducción `FilmCraft`

> **Proyecto:** `PROYECTOS/2026-12-02_novela-julian-1/` — ***Donde gira el viento* (Temporada 1: *La chica de la cámara*)**  
> **Responsable:** `@produccion` (Director Técnico de Producción — Flow / Audio Pro / FilmCraft)  
> **Formato de Entrega Dual:**  
> 1. **16 Capítulos Individuales Verticales `9:16`** (`1080x1920`, `30 fps`, Fórmula Viral v2, audio estéreo `48 kHz` EBU R128 `[-16.0, -13.0] LUFS`, True Peak `<= -1.0 dBTP`)  
> 2. **1 Película Continua / Maratón Temporada 1** (`1080x1920`, `30 fps`, **`24:10` netos** / **`24:13` reales** con 1 solo Cold-Open al `0:00`, superando en `+4:10` el piso obligatorio de `20:00 min`)  
> **Documentos Vinculados:** `00_ANALISIS_NOVELA.md`, `01_ARQUITECTURA_Y_GUION_T1.md`, `02_BIBLIA_PERSONAJES_Y_REFERENCIAS_OMNI12.md`, `brief.md`

---

## 1. Flujo Exacto de Generación en Google Flow (`Omni 1.2 Flash`)

### 1.1 Configuración Técnica Obligatoria en Google Flow
Antes de generar cualquier clip de *Donde gira el viento*, verificar estos cuatro candados fijos en la interfaz de Google Flow:

| Parámetro en Google Flow | Valor Obligatorio | Justificación Operativa |
| :--- | :---: | :--- |
| **Modelo** | **`Gemini Omni 1.2 Flash`** | *Lip-sync* multi-speaker nativo en español hispanoamericano + consistencia de referencias `@ref` |
| **Resolución** | **`360p`** (`360x640`) | Costo exacto de **`1 crédito = 1 segundo`** (óptimo para escalar luego a `1080x1920` vía Lanczos + micro-grano) |
| **Relación de Aspecto** | **`9:16` Vertical Nativo** | Encuadre *Full-Bleed* sin bandas negras ni desenfoques laterales |
| **Variantes por Generación** | **`x1`** (SIEMPRE una sola salida) | Evita quemar `2x` o `4x` créditos por clic; cualquier ajuste puntual pasa primero por la Escalera de Rescate |
| **Duración del Clip** | **`10 s` a `13 s` exactos** *(techo `15 s`)* | Ajustada al segundo exacto de cada beat del guion (`2.2–2.7` palabras/segundo); cero segundos muertos pagados |
| **Ranuras de Referencia** | **`<= 4 @refs` por toma** *(máx. 3 `@ref_` + 1 `@loc_`)* | Elimina *face bleeding* y evita el cruce facial entre **Elisa** y **Maite** |

### 1.2 Reglas Innegociables de Prompting para `Omni 1.2 Flash`
1. **Apertura obligatoria *Full-Bleed*:** todo prompt de video DEBE comenzar textualmente con:  
   `Full-bleed edge-to-edge native vertical 9:16..., NO borders, NO letterboxing, NO blurred bars top or bottom.`
2. **Anclaje anti-clonación:** declarar siempre `"Strictly N distinct people in frame"` (ej. `Strictly 2 distinct people in frame`) usando exclusivamente los IDs congelados de `02_BIBLIA_PERSONAJES_Y_REFERENCIAS_OMNI12.md` y respetando el techo **`<= 4 @refs`**. **NUNCA** combinar `@ref_elisa` y `@ref_maite` en la misma toma (en la novela nunca coinciden en el mismo cuadro).
3. **Cero equipo visible:** **PROHIBIDO** escribir la palabra `tripod` en ningún prompt. Usar siempre `"smooth static framing, natural realistic scene with no equipment visible"` o `"gentle subtle handheld camera, natural realistic scene with no equipment visible"`.
4. **Diálogos limpios SIN comillas:** redactar los diálogos hablados en español hispanoamericano claro **sin comillas** dentro del prompt, indicando hablante, tono y acento (en particular, el acento sureño con erres arrastradas de `@ref_german`).
5. **Audio seco sin música de Flow:** cerrar cada prompt con:  
   `Clean dialogue audio, subtle natural coastal wind ambience, no background music, natural lip-sync, end with 0.6 seconds of silent reaction hold.`  
   *(Toda la música original se construye aparte en Google Flow Music `Lyria 3.5` y se mezcla en FilmCraft con Sidechain real).*
6. **Fotografía pensada para `360p`:** 85 % de planos en **Plano Medio (`Medium Shot`)**, **Plano Medio Corto (`Medium Close-Up`)** y **Primer Plano (`Close-Up`)** con `shallow depth of field` (bokeh suave que concentra el bitrate en ojos, labios y gestos) y manteniendo rostros dentro de la zona segura vertical (`X: 60–918 px`, `Y: 288–1498 px` en `1080x1920`).

---

### 1.3 Orden Estricto de Generación por Fases

#### Fase 1 — Generación y Aprobación de Imágenes de Referencia (`21 @refs` Canónicos)
Generar, descargar y validar visualmente las **21 imágenes de referencia** definidas en `02_BIBLIA_PERSONAJES_Y_REFERENCIAS_OMNI12.md` y guardarlas en `01_fuentes/graficos/refs/` **antes** de gastar un solo crédito en video:

- **9 `@ref_` de Personajes (sin colisión cromática en `360p`):**
  1. `@ref_julian` — Julián Vera (22): abrigo otoñal azul marino oscuro sobre suéter gris piedra *(Cap 01: toga negra prestada)*.
  2. `@ref_elisa` — Elisa (21): abrigo largo color arena, bufanda gris hasta la barbilla, pelo oscuro recogido despeinado, cámara DSLR negra al cuello.
  3. `@ref_maite` — Maite (19 — **`19-year-old young adult woman`**): gorro de lana azul petróleo/verde bosque, parka corta mostaza-ocre, venda blanca limpia en pierna derecha + bota ortopédica gris.
  4. `@ref_german` — Tío Germán (58): robusto, bigote gris espeso, chaqueta gruesa pardo-tweed.
  5. `@ref_leonor` — Tía Leonor (56): menuda, abrigo/cárdigan verde salvia, pañuelo celeste y marfil en la cabeza.
  6. `@ref_amanda` — Amanda (50): abrigo largo granate/vino profundo, bufanda marfil, bolso de cuero marrón.
  7. `@ref_padre` — Padre de Julián (54): entrecano pulcro, gafas rectangulares oscuras, suéter gris carbón.
  8. `@ref_madre` — Madre de Julián (51): coleta baja pulcra, cárdigan gris malva apagado.
  9. `@ref_empleado` — Empleado de Estación (48): uniforme ferroviario azul pizarra desgastado y gorra oscura ladeada.
- **12 `@loc_` de Locaciones (8 locaciones con variantes de hora/luz, siempre `0` personas en primer plano):**
  - `@loc_facultad`, `@loc_casa_capital`, `@loc_tren_largo`, `@loc_anden_valdeviento`, `@loc_casa_tios_ext`, `@loc_casa_tios_int`, `@loc_tranvia_dia`, `@loc_tranvia_noche`, `@loc_torre_albarada_dia`, `@loc_torre_albarada_atardecer`, `@loc_estacion_albarada_tarde`, `@loc_estacion_albarada_noche`.

> **Candado de Fase 1:** No avanzar a Fase 2 hasta confirmar en hoja de contacto que `@ref_elisa` y `@ref_maite` se distinguen al instante incluso en miniatura `360p` (silueta arena+cámara vs. gorro petróleo+parka mostaza+bota gris) y que ninguna imagen `@loc_` tiene personas intrusas ni bordes negros.

#### Fase 2 — Piloto End-to-End: Capítulo 01 (*Por Un Solo Voto*)
- Generar únicamente los **8 clips de Cap 01** (`90 s` = `90 cr` base).
- Ejecutar el ciclo técnico completo sobre Cap 01 **antes** de tocar Cap 02:
  1. Inspección visual de los 8 clips en hoja de contacto `4x2`.
  2. Upscale FFmpeg (`360p -> 1080x1920`, `30 fps`, `48 kHz` estéreo).
  3. Generación de `BSO_01` en Lyria 3.5 + procesamiento Vocal Pocket / Sidechain.
  4. Montaje real en FilmCraft (`montar-proyecto.py` con `edit-plan_cap01.json`) + `remediar-audio.py` + `auditar-calidad.py` + `crear-collage-qa.py`.
- **Criterio de luz verde para Fase 3:** Cap 01 aprobado visual y acústicamente (`[-16.0, -13.0] LUFS`, `<= -1.0 dBTP`, sin artefactos en `collage_qc.png`, lip-sync natural de `@ref_julian`).

#### Fase 3 — Producción en Lotes por Continuidad de Locación y Elenco (Caps 02–16)
Agrupar la generación en **3 lotes temáticos** para reutilizar los mismos `@refs` cargados en sesión de Google Flow y minimizar errores de continuidad:

| Lote | Capítulos | Acto / Universo Dominante | `@refs` Principales Activos | Clips | Segundos Netos (= Cr Base) |
| :---: | :---: | :--- | :--- | :---: | :---: |
| **Piloto** | **Cap 01** | Auditorio / Vitrina / Entrada Casa Capital | `@ref_julian`, `@ref_padre`, `@loc_facultad`, `@loc_casa_capital` | **8** | **90 s** (`01:30`) |
| **Lote A** | **Caps 02–05** | Casa Capital → Tren 11 h → Valdeviento y Casa Tíos | `@ref_julian`, `@ref_padre`, `@ref_madre`, `@ref_german`, `@ref_leonor` + `@loc_casa_capital`, `@loc_tren_largo`, `@loc_anden_valdeviento`, `@loc_casa_tios_*` | **32** | **356 s** (`05:56`) |
| **Lote B** | **Caps 06–11** | Tranvía → Ruinas Torre Albarada → Andén con Elisa | `@ref_julian`, `@ref_german`, `@ref_leonor`, `@ref_elisa`, `@ref_empleado` + `@loc_tranvia_dia`, `@loc_torre_albarada_*`, `@loc_estacion_albarada_tarde` | **48** | **540 s** (`09:00`) |
| **Lote C** | **Caps 12–16** | Andén Nocturno + Tranvía Noche con Maite y Amanda | `@ref_julian`, `@ref_maite`, `@ref_amanda` + `@loc_estacion_albarada_noche`, `@loc_tranvia_noche` | **41** | **464 s** (`07:44`) |
| **TOTAL T1** | **16 Capítulos** | **Temporada 1 Completa (100 % de `Novela Julian 1.pdf`)** | **21 `@refs` canónicos (siempre `<= 4` por clip)** | **129** | **`1,450 s` (`24:10`)** |

---

### 1.4 Escalera de Rescate Anti-Desperdicio (Antes de Regenerar un Clip Fallido)

| Nivel | Fallo Detectado en el Clip `360p` | Acción de Rescate | Costo |
| :---: | :--- | :--- | :---: |
| **Nivel 1** | Parpadeo, giro extraño o artefacto solo en el primer `0.5–1.2 s` o último `1.0–1.8 s` | Recortar `in` / `out` en `edit-plan_capXX.json` dentro de FilmCraft | **`0 cr`** |
| **Nivel 2** | El audio y *lip-sync* son impecables, pero hay un glitch breve (`1–2 s`) en una mano o fondo | Cubrir en `V2` con un plano reacción/detalle limpio del mismo bloque mientras `A1` corre continuo | **`0 cr`** |
| **Nivel 3** | Solo falla una línea final de voz o un detalle menor de utilería | Corregir puntual con un plano reacción corto (`6 s`) o doblaje limpio offline vía **OmniVoice** | **`0–6 cr`** |
| **Nivel 4** | *Lip-sync* roto, voces intercambiadas, clonación facial o bota/cámara ausente toda la toma | Regenerar el clip reduciendo 1 personaje del encuadre o acortando el diálogo `3–5` palabras | **`10–13 cr`** |

---

### 1.5 Nomenclatura Obligatoria de Archivos y Árbol del Proyecto

> **Regla Crítica de `montar-proyecto.py`:** FilmCraft indexa los medios importados por **nombre de archivo base único**. Todos los clips DEBEN llevar prefijo `capXX_clipYY_` (nunca `clip01.mp4` genérico), garantizando `0` colisiones al montar capítulos individuales y al ensamblar el Maratón T1 de 129 clips.

```text
PROYECTOS\2026-12-02_novela-julian-1\
├── 00_brief\
│   ├── brief.md                                       <-- Brief maestro oficial (con ## Guion)
│   ├── 00_ANALISIS_NOVELA.md                          <-- Análisis literario y arquitectura macro
│   ├── 01_ARQUITECTURA_Y_GUION_T1.md                  <-- Índice maestro T1 y tabla de tiempos
│   ├── 02_BIBLIA_PERSONAJES_Y_REFERENCIAS_OMNI12.md   <-- Biblia + prompts de 21 @refs
│   ├── 03_GUIA_PRODUCCION_FLOW_AUDIO_FILMCRAFT.md     <-- Esta guía técnica
│   ├── capitulos\
│   │   ├── CAP_01.md ... CAP_16.md                    <-- Guiones + prompts de los 129 clips
│   ├── edit-plan_cap01.json ... edit-plan_cap16.json  <-- Contratos deterministas v1.2.0 por capítulo
│   └── edit-plan_novela-julian-1-T1-Maraton.json      <-- Contrato Película Continua T1 (24:13)
├── 01_fuentes\
│   ├── documentos\
│   │   ├── Novela Julian 1.pdf                        <-- Copia inmutable del original
│   │   └── novela_julian_1_texto.txt                  <-- Texto íntegro (17 páginas)
│   ├── video\
│   │   ├── cap01\
│   │   │   ├── raw_360p\                              <-- Descargas crudas de Google Flow (NUNCA borrar)
│   │   │   │   └── cap01_clip01_<slug>.mp4 ... cap01_clip08_<slug>.mp4
│   │   │   └── cap01_clip01_<slug>.mp4 ... cap01_clip08_<slug>.mp4  <-- Escalados 1080x1920 30fps 48kHz
│   │   ├── cap02\ ... cap16\
│   ├── audio\
│   │   ├── cap01\
│   │   │   ├── cap01_dialogos_a1.wav                  <-- Mezcla vocal pulida (-15.2 LUFS) opcional
│   │   │   ├── cap01_bso_ducked_a2.wav                <-- BSO con Vocal Pocket + Sidechain agate
│   │   │   └── cap01_subs.srt                         <-- Subtítulos verificados para pista C1
│   │   ├── cap02\ ... cap16\
│   │   └── maraton\
│   │       ├── maraton_t1_bso_ducked_a2.wav
│   │       └── maraton_t1_subs.srt
│   ├── musica\
│   │   ├── raw_lyria35\                               <-- Descargas originales de Google Flow Music
│   │   ├── BSO_01_Pulso_Silencio_Capital_VP.wav       <-- 48 kHz / 24-bit + Vocal Pocket + Mid/Side
│   │   ├── BSO_02_Viento_de_Valdeviento_VP.wav
│   │   ├── BSO_03_La_Piedra_y_la_Camara_VP.wav
│   │   ├── BSO_04_Chispa_y_Jurisprudencia_VP.wav
│   │   └── BSO_05_El_Tren_Correcto_Climax_VP.wav
│   └── graficos\
│       └── refs\                                      <-- 9 @ref_*.png + 12 @loc_*.png aprobadas
├── 02_filmcraft\
│   ├── novela-julian-1-cap01_v01.fcproj ... cap16_v01.fcproj
│   ├── novela-julian-1-maraton-t1_v01.fcproj
│   └── edit-manifest.json
├── 03_exports\
│   ├── novela-julian-1-cap01_v01_timeline.mp4
│   ├── novela-julian-1-cap01_v01_master.mp4           <-- Master EBU R128 auditado
│   ├── ...
│   ├── novela-julian-1-maraton-t1_v01_master.mp4      <-- Película Continua T1 (24:13)
│   └── thumbnail_capXX_9x16.jpg / thumbnail_maraton_t1.jpg
├── 04_previews\
│   ├── hoja_contacto_cap01.png ... hoja_contacto_cap16.png
│   ├── qa_01_frame.png ... qa_04_frame.png
│   └── collage_qc.png
└── 05_logs\
    ├── edit-log.md
    └── run.json                                       <-- Ledger criptográfico SHA-256 (rutas relativas)
```

---

### 1.6 Presupuesto Realista de Clips, Créditos y Tiempos (Temporada 1 Completa)

| Concepto | Cantidad Exacta | Costo en Créditos Flow (`360p`, `x1`) | Tiempo Operativo Estimado |
| :--- | :---: | :---: | :---: |
| **Fase 1 — Imágenes `@refs`** (`9` personajes + `12` locaciones) | `21` imágenes | `0 cr` *(o cupo de imagen Flow)* | `1.5 h` (generación + curaduría visual) |
| **Fase 2 — Piloto Cap 01** (`8` clips, `90 s`) | `8` clips | **`90 cr`** | `1.0 h` (Flow + upscale + FilmCraft + QA) |
| **Fase 3A — Lote A (Caps 02–05)** (`32` clips, `356 s`) | `32` clips | **`356 cr`** | `2.0 h` |
| **Fase 3B — Lote B (Caps 06–11)** (`48` clips, `540 s`) | `48` clips | **`540 cr`** | `3.0 h` |
| **Fase 3C — Lote C (Caps 12–16)** (`41` clips, `464 s`) | `41` clips | **`464 cr`** | `2.5 h` |
| **Subtotal Base Temporada 1** | **`129` clips** | **`1,450 cr`** (`24:10` netos) | **`10.0 h`** |
| **Reserva Realista de Reintentos (`14 %`)** | `~16–18` retomas selectivas | **`+203 cr`** | `1.0 h` |
| **BSO Original (`Lyria 3.5` — 5 temas) + Mezcla Pro + Maratón T1** | `5` temas + `17` masters + portadas | **`0 cr` extra de video** | `2.0 h` |
| **TOTAL PROYECTADO TEMPORADA 1** | **`129` clips finales + `17` entregas** | **`~1,653 cr`** *(rango seguro: `1,640–1,670 cr`)* | **`~13.0 h`** *(en 3–4 sesiones cómodas)* |

> **Cadencia financiera recomendada:** Con renovación estándar de **`1,000 créditos/semana`**, la Temporada 1 completa de `24:10` netos se produce holgadamente en **2 semanas calendario**:  
> - **Semana 1 (`~880–950 cr`):** Fase 1 (`21 @refs`) + Piloto Cap 01 + Lote A (Caps 02–05) + mitad de Lote B (Caps 06–08) → **8 capítulos terminados (`12:00` reales)** listos para iniciar estreno.  
> - **Semana 2 (`~700–770 cr`):** cierre Lote B (Caps 09–11) + Lote C completo (Caps 12–16) + **Película Continua / Maratón T1 (`24:13`)** con colchón sobrante para pulido o arranque de Temporada 2.

---

## 2. Pipeline de Upscale y Control Visual Previo al Montaje

### 2.1 Receta Verificada FFmpeg (`360p -> 1080x1920`, `30 fps`, `48 kHz` Estéreo)
Nunca importes los MP4 crudos de `360p` directo a la secuencia final sin estandarizar. Ejecuta este script en **Windows PowerShell 5.1** por capítulo (toma `~20–35 s` por capítulo):

- **Cadena de video verificada (`AGENTS.md §6.3`):** `scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920,unsharp=5:5:0.45:3:3:0.0,noise=alls=3:allf=t,fps=30,format=yuv420p`
- **Codec y audio:** `-c:v libx264 -preset slow -crf 17 -c:a aac -b:a 192k -ar 48000 -ac 2`

```powershell
# === UPSCALE POR CAPÍTULO (Windows PowerShell 5.1) ===
$repo   = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo"
$proj   = "$repo\PROYECTOS\2026-12-02_novela-julian-1"
$cap    = "cap01"  # Cambiar a cap02 .. cap16
$capDir = Join-Path $proj "01_fuentes\video\$cap"
$rawDir = Join-Path $capDir "raw_360p"

if (-not (Test-Path $rawDir)) { throw "No existe la carpeta raw_360p: $rawDir" }

Get-ChildItem -Path $rawDir -Filter "*.mp4" | Sort-Object Name | ForEach-Object {
    $outFile = Join-Path $capDir $_.Name
    Write-Host "Escalando $($_.Name) -> 1080x1920 30fps 48kHz..."
    ffmpeg -y -i $_.FullName `
      -vf "scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920,unsharp=5:5:0.45:3:3:0.0,noise=alls=3:allf=t,fps=30,format=yuv420p" `
      -c:v libx264 -preset slow -crf 17 `
      -c:a aac -b:a 192k -ar 48000 -ac 2 `
      $outFile
    if ($LASTEXITCODE -ne 0) { throw "Fallo FFmpeg en $($_.Name)" }
}
Write-Host "Upscale de $cap completado."
```

### 2.2 Hoja de Contacto Visual Obligatoria Antes de Montar
Antes de construir el `.fcproj` de cada capítulo, genera automáticamente una **hoja de contacto (`4x2` para 8 clips, `3x3` para los 9 clips de Cap 16)** extrayendo el fotograma medio (`t = 4.0 s`) de cada clip escalado y guárdala en `04_previews\hoja_contacto_capXX.png`:

```powershell
# === HOJA DE CONTACTO PREVIA AL MONTAJE (4x2 para 8 clips; usar tile=3x3 en cap16) ===
$repo    = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo"
$proj    = "$repo\PROYECTOS\2026-12-02_novela-julian-1"
$cap     = "cap01"
$tile    = if ($cap -eq "cap16") { "3x3" } else { "4x2" }
$capDir  = Join-Path $proj "01_fuentes\video\$cap"
$tmpDir  = Join-Path $proj "04_previews\_tmp_$cap"
$outImg  = Join-Path $proj "04_previews\hoja_contacto_$cap.png"

New-Item -ItemType Directory -Force -Path $tmpDir | Out-Null
$i = 1
Get-ChildItem -Path $capDir -Filter "${cap}_clip*.mp4" | Sort-Object Name | ForEach-Object {
    $frame = Join-Path $tmpDir ("f_{0:D2}.png" -f $i)
    ffmpeg -y -ss 00:00:04 -i $_.FullName -frames:v 1 -vf "scale=360:640" $frame
    $i++
}
ffmpeg -y -pattern_type sequence -i "$tmpDir\f_%02d.png" -vf "tile=${tile}:padding=8:margin=8:color=0x111111" $outImg
Remove-Item -Recurse -Force $tmpDir
Write-Host "Hoja de contacto generada: $outImg"
```

#### Checklist Visual Obligatorio sobre `hoja_contacto_capXX.png` (7 Candados)
1. **Full-Bleed 100 %:** cero franjas negras, cero bordes blancos, cero barras difuminadas arriba o abajo.
2. **Identidad facial y vestuario:** abrigo azul marino de Julián, abrigo arena + bufanda gris + cámara DSLR negra de Elisa, gorro petróleo + parka mostaza + bota ortopédica gris en **pierna derecha** de Maite, bigote gris de Germán, pañuelo de Leonor, abrigo granate de Amanda.
3. **Cero clonación facial:** verificar que ningún extra o acompañante copie el rostro de Julián, Elisa o Maite.
4. **Cero equipo intruso:** ningún trípode, micrófono ni cámara de rodaje en escena (la única cámara permitida es la DSLR negra en cuello/manos de Elisa).
5. **Zonas seguras de redes:** ojos y cabezas libres del **15 % superior** (`0–288 px`, reservado al gancho V3 y UI), bocas por encima del **22 % inferior** (`1498–1920 px`, reservado a subtítulos `C1` y UI) y sin rostros pegados al **15 % derecho** (`918–1080 px`).
6. **Coherencia de luz otoñal:** Capital gris fría (Caps 01–03) → costa gris-plata y madera cálida (Caps 04–05) → cobres/amarillos y atardecer naranja violento (Caps 06–08) → crepúsculo y faroles nocturnos cálidos (Caps 08–16).
7. **Verificación auditiva rápida:** sin música inventada por Flow y sin cortes bruscos de última palabra.

---

## 3. Diseño Sonoro y BSO Original en Google Flow Music (`Lyria 3.5`) + `SoundCraft`

### 3.1 Identidad Musical de *Donde gira el viento*
A diferencia de las novelas andinas del estudio, el universo sonoro de *Donde gira el viento* es **otoño costero contemporáneo hispano**: cine indie-romántico moderno con pulso rítmico limpio (**`105–120 BPM`**), piano cercano, cuerdas modernas con textura, guitarra acústica/eléctrica limpia y percusión orgánica moderna que **entra directo en el *beat drop*** desde los primeros 2 segundos (sin intros lentas ni camas ambientales apagadas que bajen la retención en Reels/TikTok).

### 3.2 Los 5 Temas Instrumentales Originales para Google Flow Music (`Lyria 3.5`)
Configura en **`flowmusic.app` (`Lyria 3.5`)**: **`Instrumental = ON`**, duración completa, y copia/pega estos **5 prompts exactos**:

| Archivo Base (`01_fuentes/musica/`) | BPM | Arco Emocional y Capítulos Mapeados | Prompt Listo para Copiar en Google Flow Music (`Lyria 3.5`) |
| :--- | :---: | :--- | :--- |
| **`BSO_01_Pulso_Silencio_Capital`** | `106 BPM` | **Acto I — Derrota y Silencio** *(Caps 01–03: concurso perdido, cena muda, cuarto gris, llamada del tío)* | `Modern cinematic indie drama instrumental, 106 BPM, starting immediately on a crisp rhythmic felt piano pulse and deep warm cello groove, subtle modern electronic kick and brushed snare drop from second 1, bittersweet urban autumn tension, clean stereo separation, open midrange space for spoken dialogue, no vocals, no slow intro, crisp studio master.` |
| **`BSO_02_Viento_de_Valdeviento`** | `112 BPM` | **Acto I/II — Viaje y Renacimiento Costero** *(Caps 03 cierre–06: tren 11 h, mar de plomo, Valdeviento, casa de tíos, robles de Torre Albarada)* | `Uplifting modern coastal indie-folk cinematic instrumental, 112 BPM, immediate energetic acoustic fingerpicked guitar riff and warm upright bass groove entering right on the beat drop, light organic indie drums, subtle atmospheric strings evoking autumn ocean wind and freedom, nostalgic yet fresh contemporary film score, clear midrange pocket for dialogue, no vocals, no slow intro.` |
| **`BSO_03_La_Piedra_y_la_Camara`** | `108 BPM` | **Acto II — Fascinación Serena con Elisa** *(Caps 06 cierre–11 inicio: ruinas, atardecer naranja, estación crepuscular, conversación con Elisa, despedida tras el vidrio)* | `Romantic modern autumn cinema instrumental, 108 BPM, starting directly with a luminous crystalline piano arpeggio and steady warm pulsing strings, delicate clean electric guitar shimmer and soft modern percussion groove from bar 1, intimate bittersweet elegance and quiet emotional tension, spacious stereo field leaving center frequencies clear for voices, no vocals, no slow intro.` |
| **`BSO_04_Chispa_y_Jurisprudencia`** | `118 BPM` | **Acto III — Comedia Ágil y Duelo Verbal con Maite** *(Caps 11 cierre–15: bota ortopédica, duelo en el andén, risa con Amanda, avalancha y rescate en el tren 8:15)* | `Playful modern romantic-comedy indie-pop instrumental, 118 BPM, jumping straight into a bouncy rhythmic acoustic guitar strum, crisp pizzicato strings, warm bassline and snappy modern indie drum beat from second 1, witty charming energetic autumn banter vibe, clean bright production with scooped vocal midrange for dialogue clarity, no vocals, no slow intro.` |
| **`BSO_05_El_Tren_Correcto_Climax`** | `114 BPM` | **Clímax y Gran Final T1 + Cold-Opens** *(Caps 15 cierre–16: vagón nocturno, revelación de las hermanas, luces de Valdeviento y ganchos 0:00–0:03)* | `Sweeping modern indie-orchestral romance climax instrumental, 114 BPM, launching immediately on a driving emotional piano motif, soaring cinematic strings, warm synth bass and punchy modern percussion beat drop, heartwarming epiphany and destiny feeling on a coastal night train, wide lush stereo image with clean center pocket for speech, no vocals, no slow intro.` |

---

### 3.3 Estandarización Obligatoria en `SoundCraft CLI` (`48 kHz / 24-bit`)
Al descargar las 5 pistas desde Google Flow Music en `01_fuentes\musica\raw_lyria35\`, estandariza cada archivo a WAV PCM `48,000 Hz / 24-bit` estéreo con **SoundCraft CLI** (genera además `audio-manifest.json` con SHA-256):

```powershell
$repo = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo"
$proj = "$repo\PROYECTOS\2026-12-02_novela-julian-1"
$rawMus = "$proj\01_fuentes\musica\raw_lyria35"
$outMus = "$proj\01_fuentes\musica"

Get-ChildItem -Path $rawMus -Include "*.wav","*.mp3" -Recurse | ForEach-Object {
    $base = [System.IO.Path]::GetFileNameWithoutExtension($_.Name)
    $stdWav = Join-Path $outMus "${base}_48k.wav"
    python "$repo\HERRAMIENTAS\soundcraft\sc_process.py" $_.FullName --out $stdWav --rate 48000 --bit-depth 24
    if ($LASTEXITCODE -ne 0) { throw "Error SoundCraft en $($_.Name)" }
}
```

### 3.4 Cadena Exacta de Mezcla Pro (`Vocal Pocket` + `Mid/Side` + `Sidechain agate` + `EBU R128`)

> **Regla Innegociable (`AGENTS.md §6.2`):** Prohibido limitarse a "bajar el volumen de la música". Toda mezcla de capítulos y del Maratón aplica esculpido espectral real y *sidechain* con compuerta de ruido para que las voces manden al frente y la música respire viva sin que el viento costero de Valdeviento hunda la pista musical.

| Capa / Proceso | Objetivo Acústico Verificado | Filtro Exacto FFmpeg / Herramienta |
| :--- | :---: | :--- |
| **1. Diálogos (`A1`)** | **`~ -15.2 LUFS`** | `highpass=f=85,equalizer=f=280:t=q:w=1.2:g=-1.5,equalizer=f=3000:t=q:w=1.1:g=2.6,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=100:makeup=1.5` |
| **2. Esculpido BSO (`A2` — *Vocal Pocket* + *Mid/Side*)** | **`-17.8` a `-18.0 LUFS`** *(sin ducking)* | `highpass=f=40,equalizer=f=85:t=q:w=1.2:g=2.0,equalizer=f=2100:t=q:w=1.2:g=-3.2,treble=g=1.8:f=8500,extrastereo=m=1.28,loudnorm=I=-14.0:TP=-1.5:LRA=7` |
| **3. Sidechain Ducking con Compuerta (`agate`)** | **`-20.2` a `-20.6 LUFS`** *(objetivo `-20.4 LUFS` con ducking; caída limpia de `2.5–3.0 dB` solo al hablar)* | Detector vocal: `highpass=f=250,lowpass=f=3200,agate=threshold=0.06:range=0.01:attack=5:release=90` → Compresor sobre `A2`: `sidechaincompress=threshold=0.08:ratio=2.3:attack=12:release=180` |
| **4. Remediación Master 2-Pass** | **`-14.0 LUFS` / `<= -1.0 dBTP`** | `python HERRAMIENTAS\remediar-audio.py "<timeline.mp4>" --out "<master.mp4>"` (`-c:v copy`, sin reencodar video) |
| **5. Quality Gate Estricto (Hard Fail)** | **`[-16.0, -13.0] LUFS` · True Peak `<= -1.0 dBTP` · `48 kHz` 2ch** | `python HERRAMIENTAS\auditar-calidad.py "<master.mp4>" --width 1080 --height 1920 --fps 30 --channels 2 --duration <seg> --duration-tolerance 0.25` |

#### Paso A — Preparar las 5 Pistas BSO con *Vocal Pocket* + *Mid/Side* (`*_VP.wav`)
```powershell
$proj   = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo\PROYECTOS\2026-12-02_novela-julian-1"
$musDir = "$proj\01_fuentes\musica"

Get-ChildItem -Path $musDir -Filter "BSO_*_48k.wav" | ForEach-Object {
    $vpOut = $_.FullName -replace "_48k\.wav$", "_VP.wav"
    ffmpeg -y -i $_.FullName `
      -af "highpass=f=40,equalizer=f=85:t=q:w=1.2:g=2.0,equalizer=f=2100:t=q:w=1.2:g=-3.2,treble=g=1.8:f=8500,extrastereo=m=1.28,loudnorm=I=-14.0:TP=-1.5:LRA=7" `
      -ar 48000 -ac 2 -c:a pcm_s24le $vpOut
    if ($LASTEXITCODE -ne 0) { throw "Error Vocal Pocket en $($_.Name)" }
}
```

#### Paso B — Procesar `A1` (Diálogo Pulido) y `A2` (BSO con Sidechain `agate`) por Capítulo
Una vez tengas el stem concatenado de diálogos del capítulo (`capXX_raw_a1.wav`) y la pista musical continua correspondiente (`capXX_raw_bso.wav`), ejecuta el *filter_complex* exacto antes de importar a `A1` y `A2` en FilmCraft:

```powershell
$capDir  = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo\PROYECTOS\2026-12-02_novela-julian-1\01_fuentes\audio\cap01"
$rawVox  = "$capDir\cap01_raw_a1.wav"
$rawBso  = "$capDir\cap01_raw_bso.wav"
$outA1   = "$capDir\cap01_dialogos_a1.wav"
$outA2   = "$capDir\cap01_bso_ducked_a2.wav"

# 1) Pulido vocal A1 (~ -15.2 LUFS)
ffmpeg -y -i $rawVox `
  -af "highpass=f=85,equalizer=f=280:t=q:w=1.2:g=-1.5,equalizer=f=3000:t=q:w=1.1:g=2.6,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=100:makeup=1.5,loudnorm=I=-15.2:TP=-1.5:LRA=8" `
  -ar 48000 -ac 2 -c:a pcm_s24le $outA1

# 2) Sidechain con compuerta de ruido (agate) sobre A2 (-17.8 LUFS base -> -20.4 LUFS al hablar)
ffmpeg -y -i $rawBso -i $outA1 `
  -filter_complex "[0:a]loudnorm=I=-17.8:TP=-1.5:LRA=7[mus];[1:a]highpass=f=250,lowpass=f=3200,agate=threshold=0.06:range=0.01:attack=5:release=90[det];[mus][det]sidechaincompress=threshold=0.08:ratio=2.3:attack=12:release=180[a2out]" `
  -map "[a2out]" -ar 48000 -ac 2 -c:a pcm_s24le $outA2
```

---

### 3.5 Estrategia Opcional Offline: `OmniVoice / VoiceStudio` + Transcripción `Faster-Whisper` (`C1`)

#### A. Cuándo usar `OmniVoice / VoiceStudio` (100 % Local en GPU, `0` créditos)
El audio principal de diálogos proviene del *lip-sync* nativo de Google Flow `Omni 1.2 Flash`. Sin embargo, **`OmniVoice` local (`HERRAMIENTAS\ia_local\ov_voice.py`)** funciona como herramienta quirúrgica de respaldo en **3 casos puntuales**:
1. **Pensamiento interior / *voice-over* literario breve de Julián** (ej. pasajes poéticos del Cap 01, Cap 05 insomnio o Cap 16 epifanía sin mover labios en cámara) usando un perfil consistente o `--instruct`.
2. **Rescate Nivel 3 sin gastar créditos Flow:** corregir una única palabra mal pronunciada o cortada en un plano de espaldas/reacción, clonando la propia voz del personaje desde 6–10 s limpios de un clip anterior (`--ref-audio` + `--ref-text`).
3. **Tráiler promocional / voz narradora de avance de Temporada 2:** usando el perfil propio del usuario (`--profile "marx 1"`) o voz diseñada.

```powershell
# Verificar estado del entorno local VoiceStudio / OmniVoice y perfiles disponibles:
python HERRAMIENTAS\ia_local\ov_voice.py status

# Ejemplo de voz en off local con estandarización automática SoundCraft 48 kHz + SRT:
powershell -ExecutionPolicy Bypass -File HERRAMIENTAS\generar-voz.ps1 `
  -Proyecto "PROYECTOS\2026-12-02_novela-julian-1" `
  -Motor OmniVoice `
  -Instruct "male, 22 years old, warm reflective neutral Latin American Spanish, intimate cinematic voiceover"
```
> **Nota de VRAM (GPU 4 GB):** Cerrar navegador con aceleración pesada o modelos locales concurrentes antes de ejecutar lotes de `OmniVoice`.

#### B. Transcripción Offline y Subtítulos Nativos `C1` (`Faster-Whisper`)
Genera los archivos `capXX_subs.srt` 100 % offline directamente desde el audio pulido `A1` (sin errores de tiempo ni APIs de pago), y revísalos para ajustar saltos de línea (máx. 4–6 palabras por línea, 2 líneas máx.) y nombres propios (`Julián`, `Valdeviento`, `Torre Albarada`, `Elisa`, `Maite`, `Fontaner`):

```powershell
# Transcripción CLI determinista con Faster-Whisper local (large-v3-turbo-ct2 / large-v3):
python HERRAMIENTAS\ia_local\ov_voice.py transcribe `
  --input "PROYECTOS\2026-12-02_novela-julian-1\01_fuentes\audio\cap01\cap01_dialogos_a1.wav" `
  --srt "PROYECTOS\2026-12-02_novela-julian-1\01_fuentes\audio\cap01\cap01_subs.srt" `
  --language es

# Alternativa por lotes con interfaz visual o web local (:7860):
# python HERRAMIENTAS\ia_local\transcriptor_app\app.py
# python HERRAMIENTAS\ia_local\transcriptor_app\web_app.py
```

- **Estilo obligatorio de subtítulos nativos `C1` en FilmCraft (`AGENTS.md §6.1`):**
  - Fuente: **`Montserrat Bold`**, tamaño **`40`**
  - Color: **`#FFFFFFFF`**
  - Fondo: **`background: false`** (sin caja opaca que tape la imagen)
  - Contorno: **`outline: 4.5`**, **`outlineColor: #000000FF`**
  - Posición: **`anchor: "bottom"`**, **`margin: 0.16`**, **`lineSpacing: 1.2`** (sincronizados sobre envolventes RMS reales de `0.1 s`, comenzando desde el Cold-Open en `0:00.1`).

---

## 4. Arquitectura de Montaje en FilmCraft (`.fcproj`) — Doble Entrega

Todo video final (los **16 capítulos individuales** y la **Película Continua / Maratón T1**) DEBE montarse y exportarse desde un proyecto nativo **`.fcproj` de FilmCraft** mediante `HERRAMIENTAS\montar-proyecto.py` (o Bridge MCP `:8765`), nunca con scripts ad-hoc de Python/PIL/FFmpeg.

### 4.1 Entrega A — 16 Capítulos Individuales Verticales `9:16` (Fórmula Viral v2)

#### Reglas de Timeline Verificadas (`FORMULA_VIRAL_V2.md` + `AGENTS.md §6.1`)
- **Arranque explosivo (`0:00.0 – 0:03.0 s`) a `0` créditos extra:** extraer los `2.5–3.2 s` de mayor impacto emocional, cómico o de tensión del propio capítulo (normalmente del `clip07` o `clip08`) y colocarlos en `t = 0.0` en `V1`/`A1` (`scale: 105.0`), cortando limpiamente al `clip01` antes del segundo `0:04`.
- **Titular Gancho Superior Nativo (`V3`, solo `0.0 – 3.2 s`):** `essential_graphics` de FilmCraft con:
  - Caja oscura translúcida `#100A0AE0` en `position: [540, 175]`, `size: [920, 120]`
  - Barra dorada `#FACC15` en `position: [540, 115]`, `size: [920, 6]`
  - 2 líneas legibles en silencio (`Montserrat Bold` `42` `#FACC15` en `Y=165` + `Montserrat Bold` `30` `#FFFFFF` en `Y=212`) que desaparecen limpiamente al terminar el Cold-Open sin tocar rostros.
- **Acabado Cinematográfico Limpio:**
  - `V2`: viñeta suave `03_animaciones_y_graficos/vineta_cinematica_vertical_720.png` (`source_root: "shared"`, `license: "MIT"`, `scale: 150.0`, `opacity: 22.0`).
  - **CERO** placas PowerPoint/separadoras, **CERO** cartela o pausa de Moraleja al final y **CERO** SFX artificiales de transición (`whoosh`/`pop`/`riser`/`boom`).
- **Duración de capítulos publicados en redes:** duración neta original (`88–92 s`, `104 s` Cap 16) + `~3.0 s` del Cold-Open reciclado = **`~91–95 s`** (`~107 s` en Cap 16).

#### Plantilla Real `edit-plan_cap01.json` (`schema_version: "1.2.0"`, 100 % Válida)
*(Al recibir el slug exacto de cada clip de `capitulos/CAP_01.md`, guardar como `00_brief\edit-plan_cap01.json` y duplicar para Caps 02–16 ajustando `in`/`out`, BSO del acto y texto del Gancho V3).*

```json
{
  "schema_version": "1.2.0",
  "project": "2026-12-02_novela-julian-1",
  "description": "Cap 01: Por Un Solo Voto — Fórmula Viral v2 (Cold-Open 3.0s + 8 clips Omni 1.2 = 90s netos / 93.0s total) + BSO Lyria 3.5 Sidechain + C1",
  "sequence": {
    "name": "CAP_01_Por_Un_Solo_Voto",
    "width": 1080,
    "height": 1920,
    "fps": 30,
    "sample_rate": 48000,
    "video_tracks": 3,
    "audio_tracks": 2
  },
  "duration": 93.0,
  "allow_gaps": false,
  "tracks": {
    "V1": [
      { "type": "media", "source": "video/cap01/cap01_clip08_silencio_padre.mp4", "start": 0.0,  "in": 5.5, "out": 8.5,  "motion": { "scale": 105.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip01_estrado_toga.mp4",   "start": 3.0,  "in": 0.0, "out": 12.0, "motion": { "scale": 102.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip02_defensa_jurado.mp4", "start": 15.0, "in": 0.0, "out": 11.0, "motion": { "scale": 102.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip03_vitrina_lista.mp4",  "start": 26.0, "in": 0.0, "out": 12.0, "motion": { "scale": 102.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip04_un_solo_voto.mp4",   "start": 38.0, "in": 0.0, "out": 11.0, "motion": { "scale": 102.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip05_rival_apatico.mp4",  "start": 49.0, "in": 0.0, "out": 11.0, "motion": { "scale": 102.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip06_pasillo_gris.mp4",   "start": 60.0, "in": 0.0, "out": 11.0, "motion": { "scale": 102.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip07_regreso_noche.mp4",  "start": 71.0, "in": 0.0, "out": 12.0, "motion": { "scale": 102.0 } },
      { "type": "media", "source": "video/cap01/cap01_clip08_silencio_padre.mp4", "start": 83.0, "in": 0.0, "out": 10.0, "motion": { "scale": 103.0 } }
    ],
    "V2": [
      {
        "type": "media",
        "source_root": "shared",
        "source": "03_animaciones_y_graficos/vineta_cinematica_vertical_720.png",
        "license": "MIT",
        "start": 0.0,
        "duration": 93.0,
        "motion": { "position": [540.0, 960.0], "scale": 150.0, "opacity": 22.0 }
      }
    ],
    "V3": [
      {
        "type": "essential_graphics",
        "name": "Hook_Superior_Cap01_3s",
        "start": 0.0,
        "duration": 3.2,
        "shapes": [
          { "shape": "rectangle", "position": [540, 175], "size": [920, 120], "props": { "fill_color": "#100A0AE0" } },
          { "shape": "rectangle", "position": [540, 115], "size": [920, 6],   "props": { "fill_color": "#FACC15" } }
        ],
        "texts": [
          { "text": "CAPÍTULO 1 • DONDE GIRA EL VIENTO", "position": [540, 165], "size": 38, "font": "Montserrat", "fontStyle": "Bold", "props": { "fill_color": "#FACC15", "align": "center" } },
          { "text": "PERDIÓ SU FUTURO POR UN SOLO VOTO", "position": [540, 212], "size": 30, "font": "Montserrat", "fontStyle": "Bold", "props": { "fill_color": "#FFFFFF", "align": "center" } }
        ]
      }
    ],
    "A1": [
      { "type": "media", "source": "audio/cap01/cap01_dialogos_a1.wav", "start": 0.0, "in": 0.0, "out": 93.0, "gain_db": 0.0, "essential_sound": "dialogue" }
    ],
    "A2": [
      { "type": "media", "source": "audio/cap01/cap01_bso_ducked_a2.wav", "start": 0.0, "in": 0.0, "out": 93.0, "gain_db": 0.0, "essential_sound": "music" }
    ]
  },
  "captions": {
    "source": "audio/cap01/cap01_subs.srt",
    "name": "C1",
    "language": "es",
    "style": {
      "font": "Montserrat",
      "fontStyle": "Bold",
      "size": 40,
      "color": "#FFFFFFFF",
      "background": false,
      "outline": 4.5,
      "outlineColor": "#000000FF",
      "align": "center",
      "anchor": "bottom",
      "margin": 0.16,
      "lineSpacing": 1.2
    }
  },
  "markers": [
    { "seconds": 0.0,  "name": "ColdOpen",     "comment": "Mirada silenciosa del padre + Gancho V3 (3.0s)", "color": "#EF4444" },
    { "seconds": 3.0,  "name": "Estrado",      "comment": "Inicio Escena 1 — Final del Concurso Nacional", "color": "#38BDF8" },
    { "seconds": 26.0, "name": "Vitrina",      "comment": "Julián busca su nombre en la lista 4 veces", "color": "#F59E0B" },
    { "seconds": 83.0, "name": "Cliffhanger",  "comment": "Regreso a casa: su padre ya lo sabe y calla", "color": "#EAB308" }
  ],
  "output": { "slug": "novela-julian-1-cap01", "version": 1 }
}
```

---

### 4.2 Entrega B — Versión Película Continua / Maratón Temporada 1 (`24:13` Reales / `24:10` Netos)

#### Reglas de Ensamblaje Cinematográfico Continuo (`AGENTS.md §6.4`)
1. **Un (1) solo Cold-Open al inicio (`0:00.0 – 0:03.0 s`):** usar el momento cumbre de revelación/rescate (ej. Maite jalando a Julián del abrigo al cerrarse las puertas del tren o el cruce del tren de las 6:45 con Elisa) acompañado de un único Titular Gancho Superior `V3` (`3.2 s`): **`DONDE GIRA EL VIENTO • PELÍCULA COMPLETA T1`** / **`PERDIÓ EL TREN POR ELLA… Y CONOCIÓ A SU HERMANA`**.
2. **Eliminación total de los 15 Cold-Opens internos:** del Cap 01 al Cap 16, los **129 clips originales** se encadenan de forma ininterrumpida en `V1` (sin saltos repetidos ni tarjetas entre capítulos), logrando continuidad de largometraje vertical.
3. **Transiciones musicales suaves en `A2`:** unir los 5 temas instrumentales `Lyria 3.5` por arco narrativo con **`acrossfade=d=2.0:c1=tri:c2=tri`** en cada frontera de tono emocional (`BSO_01` → `BSO_02` → `BSO_03` → `BSO_04` → `BSO_05`), procesando luego toda la pista `A2` contra `A1` con la misma cadena `agate=threshold=0.06` → `sidechaincompress=threshold=0.08:ratio=2.3`.
4. **Pista `C1` unificada:** concatenar los 16 `.srt` desplazando cada bloque según la tabla de timestamps exactos (sin los 15 subtítulos de Cold-Opens eliminados) para lograr un solo `maraton_t1_subs.srt`.

#### Tabla Maestra de Timestamps y Mapa Musical — Maratón Temporada 1 (`24:13` Exactos)

| Inicio Maratón | Fin Maratón | Bloque / Capítulo | Duración | Clips | Tema BSO `Lyria 3.5` Dominante | Transición `A2` |
| :---: | :---: | :--- | :---: | :---: | :--- | :--- |
| **`00:00`** | `00:03` | **Cold-Open Único T1** *(reciclado, `0 cr`)* + Gancho `V3` | `3 s` | *(1)* | `BSO_05_El_Tren_Correcto_Climax` | Entrada directa en *beat drop* |
| **`00:03`** | `01:33` | **Cap 01** — *Por Un Solo Voto* | `90 s` | `8` | `BSO_01_Pulso_Silencio_Capital` | Crossfade `1.5 s` en `00:03` |
| **`01:33`** | `03:01` | **Cap 02** — *La Mesa del Silencio* | `88 s` | `8` | `BSO_01_Pulso_Silencio_Capital` | Continuo |
| **`03:01`** | `04:31` | **Cap 03** — *La Casa Callada* | `90 s` | `8` | `BSO_01` → `BSO_02` *(al subir al tren)* | Crossfade `2.0 s` en cierre Cap 03 |
| **`04:31`** | `06:01` | **Cap 04** — *Donde el Viento Manda* | `90 s` | `8` | `BSO_02_Viento_de_Valdeviento` | Continuo (brisa + llegada) |
| **`06:01`** | `07:29` | **Cap 05** — *Lo Que el Viento Te Quita* | `88 s` | `8` | `BSO_02_Viento_de_Valdeviento` | Continuo |
| **`07:29`** | `08:59` | **Cap 06** — *La Ruina Más Hermosa* | `90 s` | `8` | `BSO_02` → `BSO_03` *(al ver a Elisa)* | Crossfade `2.0 s` en patio de armas |
| **`08:59`** | `10:29` | **Cap 07** — *La Quietud en el Viento* | `90 s` | `8` | `BSO_03_La_Piedra_y_la_Camara` | Continuo |
| **`10:29`** | `11:59` | **Cap 08** — *El Atardecer y el Andén* | `90 s` | `8` | `BSO_03_La_Piedra_y_la_Camara` | Continuo |
| **`11:59`** | `13:31` | **Cap 09** — *La Piedra Dice la Verdad* | `92 s` | `8` | `BSO_03_La_Piedra_y_la_Camara` | Continuo |
| **`13:31`** | `15:01` | **Cap 10** — *Tres Peldaños y un Tren* | `90 s` | `8` | `BSO_03_La_Piedra_y_la_Camara` | Pulso sube en avalancha `6:45` |
| **`15:01`** | `16:29` | **Cap 11** — *La Despedida Tras el Vidrio* | `88 s` | `8` | `BSO_03` → `BSO_04` *(al ver a Maite)* | Crossfade `2.0 s` en banca nocturna |
| **`16:29`** | `17:59` | **Cap 12** — *El Que Mira Vendas Ajenas* | `90 s` | `8` | `BSO_04_Chispa_y_Jurisprudencia` | Continuo (duelo verbal ágil) |
| **`17:59`** | `19:29` | **Cap 13** — *Gremio de Alto Riesgo* | `90 s` | `8` | `BSO_04_Chispa_y_Jurisprudencia` | Continuo |
| **`19:29`** | `20:59` | **Cap 14** — *Dos Casas en el Mismo Terreno* | `90 s` | `8` | `BSO_04_Chispa_y_Jurisprudencia` | Continuo |
| **`20:59`** | `22:29` | **Cap 15** — *Jurisprudencia de Andén* | `90 s` | `8` | `BSO_04` → `BSO_05` *(rescate tren 8:15)* | Crossfade `1.5 s` al cerrar puertas |
| **`22:29`** | `24:13` | **Cap 16** — *El Tren Correcto* *(Gran Final T1)* | `104 s` | `9` | `BSO_05_El_Tren_Correcto_Climax` | Crescendo final + fade out `1.5 s` |
| **TOTAL** | **`24:13`** | **Temporada 1 Completa (`1,450 s` netos + `3 s` Cold-Open)** | **`1,453 s`** | **`129` clips** | **5 Temas Originales `Lyria 3.5`** | **Audio Master EBU R128 Único** |

---

### 4.3 Comandos Exactos de Ejecución, Quality Gate y Portadas (`PhotoCraft`)

```powershell
$repo = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo"
$proj = "$repo\PROYECTOS\2026-12-02_novela-julian-1"

# 1) Montaje determinista + export FilmCraft + remediación EBU R128 + Quality Gate (Ejemplo Cap 01):
python "$repo\HERRAMIENTAS\montar-proyecto.py" `
  --project "$proj" `
  --plan "00_brief/edit-plan_cap01.json"

# 2) Montaje Película Continua / Maratón T1 (24:13 = 1,453.0 s):
python "$repo\HERRAMIENTAS\montar-proyecto.py" `
  --project "$proj" `
  --plan "00_brief/edit-plan_novela-julian-1-T1-Maraton.json"

# 3) Remediación manual (si se re-exportó desde la UI de FilmCraft; copia video sin reencodar):
python "$repo\HERRAMIENTAS\remediar-audio.py" `
  "$proj\03_exports\novela-julian-1-maraton-t1_v01_timeline.mp4" `
  --out "$proj\03_exports\novela-julian-1-maraton-t1_v01_master.mp4"

# 4) Quality Gate Estricto (Hard Fail si sale de [-16.0, -13.0] LUFS o > -1.0 dBTP):
python "$repo\HERRAMIENTAS\auditar-calidad.py" `
  "$proj\03_exports\novela-julian-1-maraton-t1_v01_master.mp4" `
  --width 1080 --height 1920 --fps 30 --channels 2 `
  --duration 1453.0 --duration-tolerance 0.5

# 5) Collage QA 2x2 obligatorio para inspección visual de Safe Zones y subtítulos C1:
python "$repo\HERRAMIENTAS\crear-collage-qa.py" "$proj"

# 6) Miniatura / Portada Vertical 9:16 por Capítulo y Portada Maratón en PhotoCraft CLI:
ffmpeg -y -ss 00:00:42 -i "$proj\03_exports\novela-julian-1-cap01_v01_master.mp4" -frames:v 1 "$proj\04_previews\qa_01_frame.png"

python "$repo\HERRAMIENTAS\photocraft\pc_thumbnail.py" `
  --project "$proj" `
  --aspect 9:16 `
  --title "CAP. 1: POR UN SOLO VOTO" `
  --subtitle "DONDE GIRA EL VIENTO" `
  --hero "$proj\04_previews\qa_01_frame.png" `
  --out "$proj\03_exports\thumbnail_cap01_9x16.jpg"

python "$repo\HERRAMIENTAS\photocraft\pc_thumbnail.py" `
  --project "$proj" `
  --aspect 9:16 `
  --title "DONDE GIRA EL VIENTO" `
  --subtitle "PELÍCULA COMPLETA • TEMPORADA 1 (24 MIN)" `
  --hero "$proj\04_previews\qa_01_frame.png" `
  --out "$proj\03_exports\thumbnail_maraton_t1.jpg"
```

> **Cierre Criptográfico Obligatorio:** Al aprobar cada master y portada, verificar existencia física y SHA-256 en `02_filmcraft/edit-manifest.json`, `03_exports/thumbnail-manifest.json` y registrar únicamente **rutas relativas** (sin Auto-Saves) en `05_logs/run.json`.

---

## 5. Matriz de Sanitización y Plan de Publicación Viral

### 5.1 Matriz de Sanitización Específica para *Donde gira el viento* (Cero Bloqueos en Google Flow)

| # | Riesgo / Elemento Sensible en la Obra | Palabras / Enfoques PROHIBIDOS en Prompts | Reemplazo Seguro Verificado (Visual + Diálogo) |
| :---: | :--- | :--- | :--- |
| **1** | **Edad de Maite** *(«último año de la escuela», 18–19)* | `teenager`, `teen`, `schoolgirl`, `high school`, `minor`, `adolescent` | Fijar SIEMPRE **`19-year-old young adult woman`** en descripción visual. En diálogo español decir *«último año antes de la universidad»* o *«último año de clases»*. |
| **2** | **Duelo por el primo Tomás** *(Cap 03 y Cap 04)* | `dead teenager`, `fatal car crash`, `corpse`, `killed in accident`, `blood` | Evocación puramente simbólica: recuerdo cálido breve de bicicleta visto de espaldas + **pelota de fútbol desinflada envuelta en plástico** en el armario. En diálogo: *«desde que Tomás no está»* / *«aquella noche de lluvia en la carretera»*. |
| **3** | **Broma de la venda y bota ortopédica** *(Cap 13: «lesión laboral»)* | `kicking men`, `assault`, `broken bone`, `bloody bandage`, `violence` | Conservar la broma juguetona en diálogo español con sonrisa abierta; en inglés describir **`playful theatrical courtroom gesture, bright mischievous smile, wearing a clean gray orthopedic walking boot over a neat white bandage`**. |
| **4** | **Avalanchas en el andén** *(Caps 10, 11 y 15)* | `violent crowd`, `stampede`, `crush`, `pushed violently`, `grabbed aggressively` | Describir como **`dense bustling crowd of cheerful weekend hikers with matching caps and small tour flags moving briskly toward open train doors, soft-focus background travelers`** y **`friendly energetic tug on his coat sleeve pulling him safely aboard just before the doors close`**. |
| **5** | **Jaqueca de Tía Leonor** *(Cap 07)* | `medical emergency`, `collapse`, `severe pain`, `illness attack` | **`gently resting two fingertips against her temple with a quiet tired sigh, husband placing a supportive hand on her arm`**. |
| **6** | **Cámara de Elisa y equipo de rodaje** *(Caps 06–11)* | `tripod`, `film crew`, `camera rig`, `studio lighting` | **PROHIBIDO `tripod`** en toda la serie. Usar **`smooth static framing, natural realistic scene with no equipment visible`** y describir el prop como **`classic black DSLR photography camera on a neck strap`**. |
| **7** | **Pago de boleto y términos financieros** *(Cap 08: lector de tarjetas / efectivo; Cap 02: precio del gas)* | `bank`, `loan`, `debt`, `interest rate`, `scam`, `usury`, montos explícitos | Mantener referencia cotidiana limpia y neutra (*«el boleto se paga arriba al cobrador, lleva sencillo»* / *«el costo de los servicios»*), sin jamás mencionar bancos, préstamos ni deudas. |
| **8** | **Anti-clonación facial y formato de diálogos** *(Todos los caps)* | `> 4 @refs`, mezclar `@ref_elisa` + `@ref_maite`, comillas `"..."` alrededor de diálogos | Techo estricto **`<= 4 @refs`** (`máx. 3 @ref_ + 1 @loc_`), **CERO** cruces en cámara entre Elisa y Maite, y **CERO** comillas dentro de los prompts de diálogo. |

---

### 5.2 Plan y Calendario de Publicación Viral (16 Capítulos + Maratón T1)

#### Calendario de Estreno Recomendado (18 Días — Máximo Impulso Algorítmico)
Publicar de forma consistente en **Facebook Reels, TikTok y YouTube Shorts** en ventana pico nocturna (**`19:30–20:30` hora local**), aprovechando los cierres de acto en fin de semana:

| Día | Entrega Publicada | Arco / Gancho Principal | Objetivo Algorítmico |
| :---: | :--- | :--- | :--- |
| **Día 1** | **Cap 01** (*Por Un Solo Voto*) + **Cap 02** (*La Mesa del Silencio*) *(lanzamiento doble con 3 h de diferencia)* | Derrota silenciosa + llamada del Tío Germán | Doble retención inicial para que el espectador vea 2 entregas seguidas y siga la página |
| **Días 2–4** | **Caps 03, 04 y 05** *(1 diario)* | Llegada a Valdeviento, cuarto de Tomás, profecía del viento | Cierre **Acto I** con conexión emocional y fidelización |
| **Días 5–10** | **Caps 06, 07, 08, 09, 10 y 11** *(1 diario)* | Torre Albarada, aparición de Elisa, charla en el andén, tren perdido `6:45`, aparición de Maite | **Acto II completo** — pico de romance nostálgico + giro cómico al final del Cap 11 |
| **Días 11–14** | **Caps 12, 13, 14 y 15** *(1 diario)* | Duelo verbal con Maite, «lesión laboral», pista de 3 peldaños, rescate en tren `8:15` | **Explosión de comentarios** (debate #TeamElisa vs. #TeamMaite) |
| **Día 15** | **Cap 16 — Gran Final T1** (*El Tren Correcto*) | Revelación de las hermanas + *«Cuéntame más de tu hermana»* | Clímax viral de compartidos y pedidos masivos de Temporada 2 |
| **Día 17** | **Película Continua / Maratón Temporada 1 (`24:13`)** | Versión completa sin cortes ni Cold-Opens repetidos (Facebook Watch + YouTube + enlace en perfil) | Captura de tráfico frío nuevo que llega desde Cap 15–16 y multiplica tiempo total de visualización |

#### Protocolo Obligatorio de Publicación (Primeros 60 Minutos — Fórmula Viral v2)
1. **Copy con pregunta polémica de debate real (PROHIBIDO el genérico `"Comenta CAP X"`):**
   - Cada capítulo lleva su pregunta moral/romántica de debate diseñada en `capitulos/CAP_XX.md` que divida opiniones en comentarios largos (ej. en Acto I: *«¿Duele más que tu padre te grite cuando fallas… o que no te diga ni una sola palabra en la cena?»*; en Acto III: *«Seamos honestos: ¿con quién tiene mejor química Julián, con la calma de Elisa o con el caos de Maite? Te leo 👇»*).
2. **Primer Comentario Fijado (publicar dentro de los primeros 2 minutos):**
   - Reforzar el debate con una postura juguetona o pista oculta (ej. *«Dato que casi nadie notó en el minuto 0:50: la pista de la escalera de tres peldaños ya estaba ahí… 👀 ¿Lo captaste antes que Julián?»*).
3. **Siembra natural en comunidades durante la Primera Hora (cero spam):**
   - Compartir el estreno con mensaje cercano en grupos/comunidades de **lectores de novelas románticas, dramas contemporáneos, historias de cine independiente y ficción hispana**, invitando a opinar sobre el dilema del capítulo.
4. **Lectura de Métricas y Ajuste Rápido (tras Caps 01–02):**
   - **Meta retención `0:03`:** `>= 40–50 %` (si baja de `35 %`, acortar el Cold-Open a `2.4 s` y agrandar contraste del gancho V3).
   - **Meta retención final:** `>= 20 %` en capítulos de `90 s` y `>= 35 %` en el minuto `5:00` del Maratón T1.
