# Brief Maestro de Proyecto — *Donde gira el viento* (Temporada 1)

> **Brief oficial compatible con `EditorVideo` / `FilmCraft`** para la adaptación audiovisual vertical (`9:16`) de **`Novela Julian 1.pdf`** (*Donde gira el viento — Capítulo I: La chica de la cámara*), estructurada en **16 capítulos** (`129 clips` Google Flow `Omni 1.2 Flash`) con **duración neta real de `24:10` (`1,450 s`)** y doble entrega: **16 episodios virales** (Fórmula Viral v2) + **1 Película Continua / Maratón T1 (`24:13`)**.

---

## 1. Especificaciones Técnicas y Formato (`EditorVideo`)

| Campo | Especificación Verificada |
| :--- | :--- |
| **ID de Proyecto** | `2026-12-02_novela-julian-1` |
| **Título Oficial** | *Donde gira el viento* — Temporada 1: *La Chica de la Cámara* |
| **Fuente Literaria** | `01_fuentes/documentos/Novela Julian 1.pdf` (`17 páginas`, `5,898 palabras`, texto íntegro en `novela_julian_1_texto.txt`) |
| **Formato Master (`FilmCraft`)** | `vertical_1080` (`1080x1920` @ `30 fps`, aspecto `9:16`, audio `48,000 Hz` estéreo) |
| **Motor de Video IA** | **Google Flow (`Gemini Omni 1.2 Flash`)** en `360p` (`1 crédito/s`, `9:16` full-bleed, `<= 4 @refs`/toma), escalado limpio `1080x1920` Lanczos + `unsharp=5:5:0.45` + micro-grano `noise=alls=3:allf=t` |
| **Extensión Temporada 1** | **16 capítulos** · **129 clips** · **`1,450 s` (`24:10` netos reales)** sin contar Cold-Opens reciclados |
| **Versión Maratón Continua** | **`24:13` reales** (`1` solo Cold-Open inicial de `3.0 s` al `0:00` + 16 capítulos enlazados sin cortes repetidos) |
| **Estándar Viral** | **Fórmula Viral v2:** Cold-Open `0:00–0:03` (`0` créditos extra), Titular Gancho V3 (`3.1–3.8 s`, `Y=175`, barra `#FACC15` en `Y=115`, fondo `#100A0AE0`), subtítulos nativos `C1` (`Montserrat Bold 40`, `#FFFFFFFF`, outline `4.5`), **cero placas PowerPoint, cero moraleja final y cero SFX artificiales de transición** |
| **Audio Pro & Quality Gate** | BSO original **Google Flow Music (`Lyria 3.5`)** + remasterización **SoundCraft CLI (`48 kHz`)**, diálogos `A1` (`-15.2 LUFS`), música `A2` (`-17.8/-20.4 LUFS`, Vocal Pocket `-3.2 dB @ 2.1 kHz`, Mid/Side `extrastereo=m=1.28`, Sidechain con `agate=threshold=0.06` → `sidechaincompress`), Quality Gate final **`[-16.0, -13.0] LUFS`** y **True Peak `<= -1.0 dBTP`** |

---

## 2. Zonas Seguras de Celular (`vertical_1080`, `9:16`)

- **Margen superior seguro (`V3` Titular Gancho):** bloque centrado en `position: [540, 175]`, barra dorada `#FACC15` en `Y=115`, fondo `#100A0AE0`, máx. 2 líneas legibles sin sonido durante `3.1–3.8 s`.
- **Área útil segura para rostros y gestos:** `x: [80, 940]`, `y: [220, 1580]` (libre del `15 %` derecho reservado a botones de interacción de Reels/TikTok/Shorts).
- **Subtítulos nativos `C1`:** `Montserrat Bold 40`, `#FFFFFFFF`, `background: false`, `outline: 4.5`, `outlineColor: #000000FF`, `anchor: "bottom"`, `margin: 0.16`.

---

## 3. Paleta Visual Otoñal Costera y Elenco Congelado

- **Contraste cromático narrativo:** Capital gris-fría (`#3A414A` / `#7C8591`) frente al otoño costero de Valdeviento y Torre Albarada (cobre roble `#B85D2B`, ámbar atardecer `#E07A2E`, azul puerta Valdeviento `#2C5B7C`, piedra hueso `#D8CFC2`, acento dorado gancho `#FACC15`, base oscura `#100A0A`).
- **9 Personajes Canónicos (`@biblia`):** `@ref_julian` (Julián Vera, 22), `@ref_elisa` (Elisa, 21), `@ref_maite` (Maite, 19), `@ref_german` (Tío Germán, 58), `@ref_leonor` (Tía Leonor, 56), `@ref_amanda` (Amanda, 50), `@ref_padre` (Padre, 54), `@ref_madre` (Madre, 51), `@ref_empleado` (Empleado de Estación, 48).
- **12 Referencias de Locación (`8` espacios):** `@loc_facultad`, `@loc_casa_capital`, `@loc_tren_largo`, `@loc_anden_valdeviento`, `@loc_casa_tios_ext`, `@loc_casa_tios_int`, `@loc_tranvia_dia`, `@loc_tranvia_noche`, `@loc_torre_albarada_dia`, `@loc_torre_albarada_atardecer`, `@loc_estacion_albarada_tarde`, `@loc_estacion_albarada_noche`.

---

## Guion

Hay derrotas que no hacen ruido. Julián Vera perdió el concurso más importante de su carrera por un solo voto, y en su casa nadie se atrevió siquiera a mencionarlo. Atrapado en una ciudad gris como un tren detenido entre dos estaciones, acepta pasar el otoño en Valdeviento, un pueblo costero donde el viento siempre sopla hacia el mismo lado y promete llevarse lo que uno ya no necesita. En las ruinas de Torre Albarada conoce a Elisa, una estudiante de arquitectura con una cámara al cuello y la serenidad de las piedras viejas. Pero cuando llega el último tren de la tarde, Julián le cede el paso por caballerosidad y la multitud lo deja solo en el andén, viendo cómo ella se aleja riendo detrás del vidrio. Condenado a esperar el tren de refuerzo de la noche, se topa con Maite, un torbellino con gorro de lana y bota ortopédica que lo reta, lo hace volver a reír y lo rescata de la multitud jalándolo de la manga justo antes de que se cierren las puertas. Lo que Julián todavía no imagina, mientras se encienden las luces de Valdeviento frente a la ventanilla, es que perder aquel tren no fue un error: fue el giro exacto del viento para llevarlo directo hacia la hermana menor de la chica que acababa de perder.

---

## 4. Tabla Maestra de Tiempos — Temporada 1 (`16 Capítulos`, `129 Clips`, `24:10` Netos)

| Cap | Título | Acto | Clips | Desglose por Clip (s) | Duración Neta | Rango Maratón (Neto) | Guion Clip por Clip |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **01** | *Por Un Solo Voto* | I | 8 | `12+11+12+11+11+11+12+10` | **90 s** (`01:30`) | `00:00 – 01:30` | [`capitulos/CAP_01.md`](capitulos/CAP_01.md) |
| **02** | *La Mesa del Silencio* | I | 8 | `11+11+11+11+11+11+11+11` | **88 s** (`01:28`) | `01:30 – 02:58` | [`capitulos/CAP_02.md`](capitulos/CAP_02.md) |
| **03** | *La Casa Callada* | I | 8 | `11+12+11+11+12+11+12+10` | **90 s** (`01:30`) | `02:58 – 04:28` | [`capitulos/CAP_03.md`](capitulos/CAP_03.md) |
| **04** | *Donde el Viento Manda* | I | 8 | `11+11+12+11+12+11+11+11` | **90 s** (`01:30`) | `04:28 – 05:58` | [`capitulos/CAP_04.md`](capitulos/CAP_04.md) |
| **05** | *Lo Que el Viento Te Quita* | I | 8 | `11+11+11+11+11+11+11+11` | **88 s** (`01:28`) | `05:58 – 07:26` | [`capitulos/CAP_05.md`](capitulos/CAP_05.md) |
| **06** | *La Ruina Más Hermosa* | II | 8 | `11+11+12+11+11+11+12+11` | **90 s** (`01:30`) | `07:26 – 08:56` | [`capitulos/CAP_06.md`](capitulos/CAP_06.md) |
| **07** | *La Quietud en el Viento* | II | 8 | `12+11+11+11+11+11+12+11` | **90 s** (`01:30`) | `08:56 – 10:26` | [`capitulos/CAP_07.md`](capitulos/CAP_07.md) |
| **08** | *El Atardecer y el Andén* | II | 8 | `11+11+11+11+11+12+12+11` | **90 s** (`01:30`) | `10:26 – 11:56` | [`capitulos/CAP_08.md`](capitulos/CAP_08.md) |
| **09** | *La Piedra Dice la Verdad* | II | 8 | `11+12+12+12+11+11+12+11` | **92 s** (`01:32`) | `11:56 – 13:28` | [`capitulos/CAP_09.md`](capitulos/CAP_09.md) |
| **10** | *Tres Peldaños y un Tren* | II | 8 | `11+12+11+11+11+11+11+12` | **90 s** (`01:30`) | `13:28 – 14:58` | [`capitulos/CAP_10.md`](capitulos/CAP_10.md) |
| **11** | *La Despedida Tras el Vidrio* | II | 8 | `11+11+11+11+11+11+11+11` | **88 s** (`01:28`) | `14:58 – 16:26` | [`capitulos/CAP_11.md`](capitulos/CAP_11.md) |
| **12** | *El Que Mira Vendas Ajenas* | III | 8 | `11+11+11+12+11+11+11+12` | **90 s** (`01:30`) | `16:26 – 17:56` | [`capitulos/CAP_12.md`](capitulos/CAP_12.md) |
| **13** | *Gremio de Alto Riesgo* | III | 8 | `11+12+11+11+11+11+11+12` | **90 s** (`01:30`) | `17:56 – 19:26` | [`capitulos/CAP_13.md`](capitulos/CAP_13.md) |
| **14** | *Dos Casas en el Mismo Terreno* | III | 8 | `11+11+11+11+12+11+12+11` | **90 s** (`01:30`) | `19:26 – 20:56` | [`capitulos/CAP_14.md`](capitulos/CAP_14.md) |
| **15** | *Jurisprudencia de Andén* | III | 8 | `11+11+11+11+12+12+11+11` | **90 s** (`01:30`) | `20:56 – 22:26` | [`capitulos/CAP_15.md`](capitulos/CAP_15.md) |
| **16** | *El Tren Correcto* *(Gran Final T1)* | III | 9 | `12+11+11+12+12+12+12+11+11` | **104 s** (`01:44`) | `22:26 – 24:10` | [`capitulos/CAP_16.md`](capitulos/CAP_16.md) |
| **TOTAL** | **Temporada 1 Completa** | **3 Actos** | **129** | **Promedio `11.24 s`/clip** | **`1,450 s` (`24:10`)** | **`00:00 – 24:10`** | **16 archivos completos** |

- **Subtotales por Acto:** Acto I = `446 s` (`07:26`, `40 clips`) · Acto II = `540 s` (`09:00`, `48 clips`) · Acto III = `464 s` (`07:44`, `41 clips`).
- **Duración Maratón Continuo:** `24:13` (`3.0 s` de Cold-Open inicial único + `24:10` de trama original sin repeticiones).

---

## 5. Mapa Completo de Documentos del Proyecto (`00_brief/`)

- **Análisis Literario e Ingesta:** [`00_ANALISIS_NOVELA.md`](00_ANALISIS_NOVELA.md)
- **Arquitectura Narrativa y Guion Maestro T1:** [`01_ARQUITECTURA_Y_GUION_T1.md`](01_ARQUITECTURA_Y_GUION_T1.md)
- **Biblia de Personajes, Locaciones y `@refs` (`Omni 1.2`):** [`02_BIBLIA_PERSONAJES_Y_REFERENCIAS_OMNI12.md`](02_BIBLIA_PERSONAJES_Y_REFERENCIAS_OMNI12.md)
- **Guía de Producción (Google Flow + Audio Pro Lyria 3.5 / SoundCraft + FilmCraft):** [`03_GUIA_PRODUCCION_FLOW_AUDIO_FILMCRAFT.md`](03_GUIA_PRODUCCION_FLOW_AUDIO_FILMCRAFT.md)
- **Guiones Técnicos Clip por Clip (`129 clips`):**
  - **Acto I (`40 clips`, `446 s`):** [`CAP_01.md`](capitulos/CAP_01.md) · [`CAP_02.md`](capitulos/CAP_02.md) · [`CAP_03.md`](capitulos/CAP_03.md) · [`CAP_04.md`](capitulos/CAP_04.md) · [`CAP_05.md`](capitulos/CAP_05.md)
  - **Acto II (`48 clips`, `540 s`):** [`CAP_06.md`](capitulos/CAP_06.md) · [`CAP_07.md`](capitulos/CAP_07.md) · [`CAP_08.md`](capitulos/CAP_08.md) · [`CAP_09.md`](capitulos/CAP_09.md) · [`CAP_10.md`](capitulos/CAP_10.md) · [`CAP_11.md`](capitulos/CAP_11.md)
  - **Acto III (`41 clips`, `464 s`):** [`CAP_12.md`](capitulos/CAP_12.md) · [`CAP_13.md`](capitulos/CAP_13.md) · [`CAP_14.md`](capitulos/CAP_14.md) · [`CAP_15.md`](capitulos/CAP_15.md) · [`CAP_16.md`](capitulos/CAP_16.md)
- **Carpetas de Producción `EditorVideo`:**
  - `01_fuentes/documentos/` — `Novela Julian 1.pdf` y `novela_julian_1_texto.txt` (intactos)
  - `01_fuentes/video/cap01/` … `cap16/` — Clips generados en Google Flow (`360p`) y escalados (`1080x1920`)
  - `01_fuentes/musica/` — Temas instrumentales originales **Lyria 3.5** masterizados en `SoundCraft` (`48 kHz`)
  - `01_fuentes/audio/` — Subtítulos `.srt` (`C1`) y pistas limpias `48 kHz`
  - `02_filmcraft/` — Proyectos `.fcproj` versionados (`_v01`, `_v02`) y `edit-plan.json`
  - `03_exports/` — Masters finales (`1080x1920`, H.264, audio EBU R128 verificado) + Versión Maratón T1
  - `04_previews/` y `05_logs/` — Hojas de contacto, collages QA `2x2` y registros criptográficos `run.json`
