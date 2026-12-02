# 01 — Arquitectura Narrativa y Guion Maestro de Temporada 1: *Donde gira el viento*

> **Documento Maestro de Showrunner** — Temporada 1 completa (**16 capítulos** · **129 clips** · **`1,450 s` = `24:10` netos reales**) adaptando el 100 % de `Novela Julian 1.pdf` (*Donde gira el viento — Capítulo I: La chica de la cámara*, 17 páginas, 5,898 palabras).  
> **Motor de Generación IA:** Google Flow (`Gemini Omni 1.2 Flash`, `360p` = `1 crédito/s`, nativo vertical `9:16` full-bleed)  
> **Montaje y Masterización:** FilmCraft (`vertical_1080`, `1080x1920`, `30 fps`, Fórmula Viral v2) + SoundCraft / Lyria 3.5 (`48 kHz` estéreo, `-16` a `-13 LUFS`, True Peak `<= -1.0 dBTP`)

---

## 1. Identidad Creativa y Premisa de Temporada 1

- **Título oficial:** *Donde gira el viento* — Temporada 1: *La Chica de la Cámara*
- **Género y tono:** Drama romántico *coming-of-age* contemporáneo con comedia de ingenio (*witty banter*), poesía otoñal costera y un giro narrativo final de alto impacto emocional.
- **Idioma y dicción (Google Flow `Omni 1.2 Flash`):** Español hispanoamericano contemporáneo culto, ágil y natural (tuteo limpio: *boletos*, *bancas*, *pasantía*, *estrado*, *muchacho*), con un único rasgo dialectal marcado en el **Tío Germán** (voz grave, algo ronca, acento del sur arrastrando las erres).
- **Estándar narrativo (Fórmula Viral v2):**
  - **Arranque en tensión `0:00–0:03`:** cada capítulo individual abre con un **Cold-Open de `3.0 s`** reciclado del clímax del propio episodio (`0` créditos extra de IA) + **Titular Gancho Superior V3** (`3.4 s`, máx. 2 líneas legibles en silencio, `position: [540, 175]`, barra dorada `#FACC15` en `Y=115`, fondo `#100A0AE0`).
  - **Cero placas PowerPoint, cero cartelas de moraleja al cierre y cero SFX artificiales de transición** (`whoosh`/`pop`/`riser`/`boom`).
  - **Subtítulos nativos `C1`:** `Montserrat Bold 40`, `#FFFFFFFF`, `background: false`, `outline: 4.5`, `outlineColor: #000000FF`, `anchor: "bottom"`, `margin: 0.16`.
  - **Doble entrega nativa:** 16 capítulos verticales `9:16` para redes + **1 Película Continua / Maratón T1** (`24:10` netos + `3 s` de Cold-Open inicial único = **`24:13`** reales, eliminando todos los Cold-Opens internos repetidos).

### Logline de Temporada 1
Tras perder por un solo voto el Concurso Nacional de Argumentación Jurídica y ahogarse en el silencio decepcionado de su casa, **Julián Vera (22)** acepta pasar el otoño en el ventoso pueblo costero de **Valdeviento** junto a sus tíos **Germán** y **Leonor**. En una excursión a las ruinas medievales de **Torre Albarada**, queda cautivado por **Elisa (21)**, una reservada estudiante de arquitectura con una cámara profesional; pero tras perder el último tren de las 6:45 por cederle el paso en una marea de excursionistas, termina compartiendo el tren de refuerzo de las 8:15 con **Maite (19)**, una torbellino con bota ortopédica que lo rescata de la multitud —solo para descubrir, mientras se encienden las luces de Valdeviento, que el viento lo empujó directamente hacia la hermana menor de la chica que acababa de perder.

---

## 2. Elenco Canónico y Referencias Congeladas (`@biblia`)

> **REGLA INQUEBRANTABLE ANTI-CLONACIÓN (`Omni 1.2 Flash`):**
> - Máximo **`<= 4` `@refs` por clip** (`máx. 3 @ref_` de personajes + `1 @loc_` de locación).
> - **NUNCA mezclar `@ref_elisa` y `@ref_maite` en el mismo clip.**
> - Todo prompt inicia con `Full-bleed edge-to-edge native vertical 9:16..., NO borders, NO letterboxing, NO blurred bars top or bottom`, incluye `"Strictly N distinct person/people in frame"`, **CERO comillas en diálogos**, **CERO menciones de equipo de cámara o soporte**, y mantiene a **Maite** estrictamente como `19-year-old young adult woman`.

### 2.1 Personajes (`9 @ref_`)

| `@ref_id` | Nombre | Edad | Rol en T1 | Vestuario Canónico (Inmutable) | Voz / Acento (`Omni 1.2`) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `@ref_julian` | **Julián Vera** | 22 | Protagonista (5.º Derecho) | Abrigo otoñal azul marino oscuro abierto sobre suéter gris piedra y camisa blanca *(Cap 01: toga negra prestada)* | Español hispanoamericano neutro, culto e ironía seca |
| `@ref_elisa` | **Elisa** | 21 | Co-protagonista 1 (Arquitectura) | Abrigo largo color arena, bufanda gris hasta la barbilla, pelo oscuro recogido despeinado, cámara DSLR negra en correa al cuello | Español neutro, voz baja, pausada y cristalina |
| `@ref_maite` | **Maite** | 19 | Co-protagonista 2 (`19-year-old young adult woman`) | Gorro de lana azul petróleo/verde bosque, parka corta mostaza-ocre sobre suéter crema, venda blanca limpia en pierna derecha + bota ortopédica gris | Español neutro, brillante, rápida, teatral, carcajada franca |
| `@ref_german` | **Tío Germán** | 58 | Mentor afectuoso | Chaqueta de lana gruesa pardo-tweed marrón sobre camisa de franela cuadros oliva-crema, bigote gris espeso | Grave, algo ronca, **acento del sur arrastrando las erres** |
| `@ref_leonor` | **Tía Leonor** | 56 | Corazón emocional de Valdeviento | Abrigo/cárdigan verde salvia suave + pañuelo celeste y marfil en la cabeza en exteriores | Cálida, dulce, resolutiva, leve cadencia sureña |
| `@ref_amanda` | **Amanda** | 50 | Madre de Elisa y Maite | Abrigo largo granate/vino profundo, bufanda marfil, bolso de cuero marrón | Español neutro amable, humor maternal cómplice |
| `@ref_padre` | **Padre de Julián** | 54 | Tensión silenciosa (Capital) | Gafas rectangulares oscuras, suéter cerrado gris carbón sobre camisa celeste pálido | Español urbano seco y contenido |
| `@ref_madre` | **Madre de Julián** | 51 | Mediadora cauta (Capital) | Coleta baja pulcra, cárdigan gris malva apagado sobre blusa crema | Español urbano suave y conciliador |
| `@ref_empleado` | **Empleado de Estación** | 48 | Jefe de ventanilla Torre Albarada | Uniforme ferroviario azul pizarra desgastado + gorra ferroviaria oscura ladeada | Pausada, tono costeño local sin prisa |

### 2.2 Locaciones (`12 @loc_` / 8 Espacios)

| `@loc_id` | Espacio | Atmósfera y Variantes de Luz | Capítulos |
| :--- | :--- | :--- | :--- |
| `@loc_facultad` | Facultad y Auditorio de Derecho (Capital) | Interior solemne madera oscura y vitrina de resultados, luz fría diurna | Cap 01, Cap 02 |
| `@loc_casa_capital` | Casa Familiar de Julián (Capital) | Comedor nocturno contenido y cuarto frente a edificio gris y antena torcida | Cap 01, Cap 02, Cap 03 |
| `@loc_tren_largo` | Tren de Larga Distancia (Capital → Costa) | Vagón regional de ventanilla amplia: edificios → campos amarillos → niebla → mar gris | Cap 03, Cap 04 |
| `@loc_anden_valdeviento` | Andén de Valdeviento | Estación costera con árboles permanentemente inclinados por el viento, tarde gris-plata | Cap 04 |
| `@loc_casa_tios_ext` | Casa de los Tíos — Exterior (Valdeviento) | Calle empedrada alta, puertas azules, chimeneas humeantes, jardín con membrillo | Cap 04, Cap 05 |
| `@loc_casa_tios_int` | Casa de los Tíos — Interior (Valdeviento) | Comedor cálido de madera/sopa/chimenea + cuarto frente al mar con armario y pelota en plástico | Cap 03, Cap 04, Cap 05, Cap 06 |
| `@loc_tranvia_dia` | Tren Local Costero «El Tranvía» (Día) | Convoy encantador de dos vagones serpenteando junto a acantilados, mañana otoñal | Cap 06 |
| `@loc_tranvia_noche` | Tren Local Costero «El Tranvía» (Noche) | Interior cálido ámbar con 4 asientos enfrentados, ventanilla nocturna con luces de Valdeviento | Cap 11, Cap 15, Cap 16 |
| `@loc_torre_albarada_dia` | Sendero de Robles y Ruinas de Torre Albarada (Día) | Robles en cobre y amarillo, hojas en espiral, castillo color hueso, patio de armas y arco de capilla | Cap 06, Cap 07 |
| `@loc_torre_albarada_atardecer` | Muralla Norte de Torre Albarada (Atardecer) | Sol hundido en el mar entre nubes desgarradas, naranja violento como brasa sobre el acantilado | Cap 08 |
| `@loc_estacion_albarada_tarde` | Estación de Torre Albarada (Crepúsculo 18:15–18:55) | Andén techado, reloj antiguo, cartel de lata vibrando, 3 bancas despintadas bajo luz crepuscular | Cap 08, Cap 09, Cap 10, Cap 11 |
| `@loc_estacion_albarada_noche` | Estación de Torre Albarada (Noche 19:00–20:15) | Andén bajo faroles cálidos en anochecer azul profundo, ventanilla del empleado y 3 bancas | Cap 11, Cap 12, Cap 13, Cap 14, Cap 15 |

---

## 3. Índice Maestro de Capítulos y Suma Verificada de Duraciones

> **Verificación matemática oficial:**
> - **Acto I (Caps 01–05):** `40 clips` · `90 + 88 + 90 + 90 + 88` = **`446 s` (`07:26`)**
> - **Acto II (Caps 06–11):** `48 clips` · `90 + 90 + 90 + 92 + 90 + 88` = **`540 s` (`09:00`)**
> - **Acto III (Caps 12–16):** `41 clips` · `90 + 90 + 90 + 90 + 104` = **`464 s` (`07:44`)**
> - **TOTAL NETO ORIGINAL TEMPORADA 1 (sin Cold-Opens repetidos):** **`129 clips` · `1,450 segundos` = `24:10` min** (`+4 min 10 s` por encima del piso mínimo obligatorio de `20:00`).
> - **Película Continua / Maratón T1 (1 solo Cold-Open de `3 s` al `0:00`):** **`24:13` min reales**.

| Cap | Guion Detallado | Título Oficial | Acto | Págs. PDF | Clips | Desglose Exacto (s) | Duración Neta | Rango Acumulado (Neto) | Créditos Flow (`360p`) |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **01** | [`CAP_01.md`](capitulos/CAP_01.md) | *Por Un Solo Voto* | I | Pág. 1 | **8** | `12+11+12+11+11+11+12+10` | **90 s** (`01:30`) | `00:00 – 01:30` | `90 cr` |
| **02** | [`CAP_02.md`](capitulos/CAP_02.md) | *La Mesa del Silencio* | I | Pág. 2 | **8** | `11+11+11+11+11+11+11+11` | **88 s** (`01:28`) | `01:30 – 02:58` | `88 cr` |
| **03** | [`CAP_03.md`](capitulos/CAP_03.md) | *La Casa Callada* | I | Págs. 2–3 | **8** | `11+12+11+11+12+11+12+10` | **90 s** (`01:30`) | `02:58 – 04:28` | `90 cr` |
| **04** | [`CAP_04.md`](capitulos/CAP_04.md) | *Donde el Viento Manda* | I | Págs. 3–4 | **8** | `11+11+12+11+12+11+11+11` | **90 s** (`01:30`) | `04:28 – 05:58` | `90 cr` |
| **05** | [`CAP_05.md`](capitulos/CAP_05.md) | *Lo Que el Viento Te Quita* | I | Págs. 4–5 | **8** | `11+11+11+11+11+11+11+11` | **88 s** (`01:28`) | `05:58 – 07:26` | `88 cr` |
| **06** | [`CAP_06.md`](capitulos/CAP_06.md) | *La Ruina Más Hermosa* | II | Págs. 5–6 | **8** | `11+11+12+11+11+11+12+11` | **90 s** (`01:30`) | `07:26 – 08:56` | `90 cr` |
| **07** | [`CAP_07.md`](capitulos/CAP_07.md) | *La Quietud en el Viento* | II | Págs. 6–7 | **8** | `12+11+11+11+11+11+12+11` | **90 s** (`01:30`) | `08:56 – 10:26` | `90 cr` |
| **08** | [`CAP_08.md`](capitulos/CAP_08.md) | *El Atardecer y el Andén* | II | Págs. 7–8 | **8** | `11+11+11+11+11+12+12+11` | **90 s** (`01:30`) | `10:26 – 11:56` | `90 cr` |
| **09** | [`CAP_09.md`](capitulos/CAP_09.md) | *La Piedra Dice la Verdad* | II | Págs. 8–9 | **8** | `11+12+12+12+11+11+12+11` | **92 s** (`01:32`) | `11:56 – 13:28` | `92 cr` |
| **10** | [`CAP_10.md`](capitulos/CAP_10.md) | *Tres Peldaños y un Tren* | II | Págs. 10–11 | **8** | `11+12+11+11+11+11+11+12` | **90 s** (`01:30`) | `13:28 – 14:58` | `90 cr` |
| **11** | [`CAP_11.md`](capitulos/CAP_11.md) | *La Despedida Tras el Vidrio* | II | Pág. 11 | **8** | `11+11+11+11+11+11+11+11` | **88 s** (`01:28`) | `14:58 – 16:26` | `88 cr` |
| **12** | [`CAP_12.md`](capitulos/CAP_12.md) | *El Que Mira Vendas Ajenas* | III | Págs. 12–13 | **8** | `11+11+11+12+11+11+11+12` | **90 s** (`01:30`) | `16:26 – 17:56` | `90 cr` |
| **13** | [`CAP_13.md`](capitulos/CAP_13.md) | *Gremio de Alto Riesgo* | III | Págs. 13–14 | **8** | `11+12+11+11+11+11+11+12` | **90 s** (`01:30`) | `17:56 – 19:26` | `90 cr` |
| **14** | [`CAP_14.md`](capitulos/CAP_14.md) | *Dos Casas en el Mismo Terreno* | III | Págs. 14–15 | **8** | `11+11+11+11+12+11+12+11` | **90 s** (`01:30`) | `19:26 – 20:56` | `90 cr` |
| **15** | [`CAP_15.md`](capitulos/CAP_15.md) | *Jurisprudencia de Andén* | III | Págs. 15–16 | **8** | `11+11+11+11+12+12+11+11` | **90 s** (`01:30`) | `20:56 – 22:26` | `90 cr` |
| **16** | [`CAP_16.md`](capitulos/CAP_16.md) | *El Tren Correcto* *(Gran Final T1)* | III | Págs. 16–17 | **9** | `12+11+11+12+12+12+12+11+11` | **104 s** (`01:44`) | `22:26 – 24:10` | `104 cr` |
| **TOTAL** | **16 Archivos** | **Temporada 1 Completa** | **3 Actos** | **17/17 págs.** | **129** | **Promedio `11.24 s`/clip** | **`1,450 s` (`24:10`)** | **`00:00 – 24:10`** | **`1,450 cr`** |

---

## 4. Estructura Dramática por Actos y Mapa de Clímax

### ACTO I — *La Derrota Silenciosa y el Exilio hacia el Viento* (Caps 01–05 | `00:00 – 07:26` | `446 s`)
- **Función narrativa:** Establecer el contraste emocional y cromático entre el estancamiento gris de la Capital y el renacimiento sensorial de Valdeviento.
- **Clímax de Acto I:**
  - *Micro-clímax Cap 01 (`01:20–01:30`):* Julián abre la puerta de casa y descubre en la mirada inmóvil de su padre que ya sabe la derrota por un voto.
  - *Detonante Cap 03 (`04:18–04:28`):* Al oír que la casa de los tíos anda demasiado callada desde la ausencia de Tomás, Julián dice «Voy» y sube al tren.
  - *Revelación muda Cap 04 (`05:47–05:58`):* La pelota de fútbol desinflada envuelta en plástico en el armario del cuarto que mira al mar.
  - *Tesis temática Cap 05 (`06:45–07:26`):* Profecía de Germán (*«el viento de esta época se lleva lo que uno ya no necesita»*) e invitación sentencia hacia Torre Albarada.

### ACTO II — *Torre Albarada y la Chica de la Cámara* (Caps 06–11 | `07:26 – 16:26` | `540 s`)
- **Función narrativa:** Despertar la sensibilidad de Julián a través de la belleza otoñal y su encuentro sereno con **Elisa**, plantando la pista de la *escalera de tres peldaños* antes de arrancársela en el embarque.
- **Clímax de Acto II:**
  - *Aparición magnética Cap 06 (`08:45–08:56`):* En medio del viento que agita todo en el patio de armas, Elisa permanece completamente inmóvil con su cámara profesional junto al arco de la capilla.
  - *Punto de giro emocional Cap 09 (`12:20–13:28`):* La frase nuclear de Elisa (*«en otoño la piedra dice la verdad»*) y la confesión de que siempre se va primero de los lugares.
  - *Crisis romántico-cómica Cap 10 (`14:35–14:58`):* Julián cede el paso (*«Pasa tú primero»*) y la marea de excursionistas lo desplaza hasta cerrarle las puertas del tren en la nariz.
  - *Puente maestro Cap 11 (`16:15–16:26`):* Elisa se despide riendo tras el vidrio iluminado; horas después bajo los faroles nocturnos, Maite gira la cabeza y pesca a Julián mirándole la bota ortopédica.

### ACTO III — *La Chica de la Bota Ortopédica y el Giro del Viento* (Caps 12–16 | `16:26 – 24:10` | `464 s`)
- **Función narrativa:** Resucitar el ingenio litigante y el pulso vital de Julián mediante el duelo verbal con **Maite**, invertir el fracaso del embarque en un rescate memorable y detonar la gran revelación de las hermanas.
- **Clímax de Acto III y Gran Final de Temporada:**
  - *Despertar litigante Cap 12 (`17:44–17:56`):* Frente a la provocación (*«¿Eres político?»*), Julián devuelve el saque (*«Estudiante de derecho, que es peor. ¿Cómo fue el accidente?»*).
  - *Pista a plena luz Cap 13 (`19:14–19:26`):* Tras el chiste de «lesión laboral», Amanda revela que la venda fue por **una escalera de tres peldaños** —y Julián deja pasar el cosquilleo.
  - *Inversión heroico-cómica Cap 15 (`21:52–22:26`):* Julián hace de dique (*«No es caballerosidad: es jurisprudencia»*) y cuando la multitud vuelve a desplazarlo, Maite lo agarra de la manga del abrigo y lo rescata adentro del vagón (*«En esta familia no dejamos que los caballeros se extingan»*).
  - *Gran Revelación Final Cap 16 (`23:35–24:10`):* Mientras Amanda duerme en el vagón nocturno y se encienden las luces de Valdeviento, Maite revela que vinieron con su hermana mayor de Arquitectura —la de la cámara que se fue en el tren de las 6:45. Julián ata todos los cabos y sonríe sabiendo que perdió el tren correcto: *«¿Qué cara? Ninguna cara. Cuéntame más de tu hermana.»*

---

## 5. Guía de Continuidad Estricta Entre Capítulos (Enlaces de Corte Directo)

Para que los 16 capítulos funcionen tanto como piezas virales individuales (`9:16`) como **1 película continua de `24:13`**, cada transición de cierre → apertura respeta un puente visual, sonoro o cronológico exacto:

| Enlace | Cierre del Capítulo Anterior | Apertura del Capítulo Siguiente | Continuidad Técnica (Luz / Vestuario / Prop) |
| :--- | :--- | :--- | :--- |
| **Cap 01 → Cap 02** | Julián abre la puerta de casa y cruza mirada con su padre silencioso (`@loc_casa_capital`). | Mesa de la cena servida esa misma noche en el mismo comedor (`@loc_casa_capital`). | Luz interior nocturna contenida; Julián ya sin toga, con suéter gris piedra. |
| **Cap 02 → Cap 03** | Suena el teléfono en el cuarto gris; voz del Tío Germán: *«No te llamo para consolarte.»* | Julián responde de inmediato junto a la ventana gris mientras en corte paralelo Germán habla en Valdeviento. | Continuidad exacta de diálogo telefónico sin pausa. |
| **Cap 03 → Cap 04** | Julián dice *«Voy»* y sube al tren de larga distancia (`@loc_tren_largo`). | Julián con la frente apoyada en la ventanilla viendo aparecer campos, niebla y el primer mar gris (`@loc_tren_largo`). | Mismo abrigo azul marino y bolso de viaje; transición de luz de mañana a tarde costera. |
| **Cap 04 → Cap 05** | Julián abre el armario del cuarto al mar y descubre la pelota desinflada envuelta en plástico (`@loc_casa_tios_int`). | Esa misma noche en el comedor de madera, Tía Leonor sirve por tercera vez la sopa espesa (`@loc_casa_tios_int`). | Calidez de chimenea y golpe rítmico del viento en contraventanas. |
| **Cap 05 → Cap 06** | Desayuno tres días después: Germán decreta *«Hoy te muestro Torre Albarada.»* | Leonor responde *«La ruina más hermosa que vas a ver en tu vida»* y cortan directos al tren local «el tranvía» (`@loc_tranvia_dia`). | Vestuario exterior completo: abrigo azul marino, tweed marrón, verde salvia + pañuelo celeste. |
| **Cap 06 → Cap 07** | Julián se frena en el patio de armas al ver a Elisa inmóvil con la cámara junto al arco (`@loc_torre_albarada_dia`). | Plano cerrado de Elisa estudiando la torre y disparando una sola foto, seguido de la broma de Germán (`@loc_torre_albarada_dia`). | Misma luz otoñal cobriza y ráfagas de hojas; estricta separación de planos (`<= 4 @refs`). |
| **Cap 07 → Cap 08** | Leonor siente jaqueca; los tíos se adelantan al tren de las 5:00 y advierten sobre el último de las 6:45 (`@loc_torre_albarada_dia`). | Una hora después, Julián contempla el atardecer naranja violento desde la muralla norte (`@loc_torre_albarada_atardecer`). | Evolución natural de luz: tarde nublada → naranja violento → crepúsculo en estación. |
| **Cap 08 → Cap 09** | Elisa le ofrece compartir la banca: *«Puedes esperar aquí, si quieres.»* (`@loc_estacion_albarada_tarde`). | Julián se sienta dejando medio metro diplomático; el cartel de lata vibra en el silencio cómodo (`@loc_estacion_albarada_tarde`). | Continuidad en tiempo real; cámara DSLR sobre el regazo de Elisa. |
| **Cap 09 → Cap 10** | Reloj pasa de 6:45 a 6:50; Elisa confiesa: *«La historia de mi vida: irme primero de los lugares.»* | Julián responde de inmediato: *«La historia de la mía es llegar tarde a ellos... o tropezarme.»* | Continuidad exacta de diálogo en la banca del medio (`@loc_estacion_albarada_tarde`). |
| **Cap 10 → Cap 11** | Las puertas del tren de las 6:45 se cierran en la nariz de Julián tras la marea de excursionistas. | A través del vidrio iluminado del vagón en marcha, Elisa levanta la mano y se ríe (`@loc_estacion_albarada_tarde` → `@loc_estacion_albarada_noche`). | Transición de crepúsculo a noche azul bajo faroles; entrada de Amanda y Maite en banca extrema. |
| **Cap 11 → Cap 12** | Maite gira la cabeza y pesca a Julián mirándole la venda ortopédica (`@loc_estacion_albarada_noche`). | Julián aparta la vista ruborizado hacia el reloj antiguo mientras Maite sostiene la ceja levantada (`@loc_estacion_albarada_noche`). | Continuidad en tiempo real bajo faroles nocturnos cálidos. |
| **Cap 12 → Cap 13** | Julián devuelve el saque: *«¿Cómo fue el accidente? Porque esa venda tiene una historia.»* | Amanda suelta una risita y Maite adopta postura teatral de tribunal: *«Pateando hombres que hacen preguntas.»* | Continuidad en tiempo real; bota ortopédica gris y venda blanca siempre visibles. |
| **Cap 13 → Cap 14** | Amanda se presenta y revela: *«La venda fue una escalera. De tres peldaños.»* | Maite protesta teatralmente: *«¡Mamá! ¡Arruinas mi reputación de peleadora!»* | Continuidad en tiempo real; cosquilleo de memoria en Julián. |
| **Cap 14 → Cap 15** | 8:15 en punto: silbato del tren de refuerzo y aparición del segundo aluvión de excursionistas (`@loc_estacion_albarada_noche`). | Julián se planta como dique: *«Ustedes primero. Esta vez no es caballerosidad: es jurisprudencia.»* | Continuidad en tiempo real hacia las puertas de `@loc_tranvia_noche`. |
| **Cap 15 → Cap 16** | Maite rescata a Julián de la manga dentro del vagón: *«En esta familia no dejamos que los caballeros se extingan.»* | Julián se recompone el abrigo impresionado y caminan hacia los cuatro asientos enfrentados al fondo (`@loc_tranvia_noche`). | Continuidad en tiempo real; luz interior ámbar cálida hasta encenderse las luces de Valdeviento. |

---

## 6. Reglas de Consistencia y Sanitización Aplicadas en los 129 Clips

1. **Encuadre Full-Bleed:** Todos los prompts de los 129 clips inician con `Full-bleed edge-to-edge native vertical 9:16..., NO borders, NO letterboxing, NO blurred bars top or bottom`.
2. **Límite Anti-Clonación:** Ningún clip excede `4 @refs` (`máx. 3 @ref_` + `1 @loc_`). Todos declaran `Strictly N distinct person/people in frame`. `@ref_elisa` y `@ref_maite` jamás coinciden en el mismo clip.
3. **Cero Equipo Visible y Cero Comillas:** Cero apariciones de la palabra prohibida de soporte de cámara en toda la carpeta de preproducción; cero comillas tipográficas o rectas alrededor de diálogos dentro de los prompts.
4. **Sanitización Política y Temática:**
   - Maite descrita siempre como `19-year-old young adult woman` (cero *teen/schoolgirl/high school/minor*).
   - Ausencia de Tomás tratada con elegancia puramente simbólica (pelota desinflada en plástico, memoria afectuosa; cero lenguaje gráfico de accidente).
   - Chiste de «lesión laboral» y avalanchas de excursionistas redactados con tono cómico y visual amable (cero lenguaje de violencia, sangre o asalto).
   - Jaqueca de Leonor tratada con sobriedad cotidiana (dedos en la sien, gesto sereno).
   - Cámara de Elisa especificada siempre como prop fotográfico (`classic black DSLR photography camera hanging on a neck strap held naturally in her hands`).
