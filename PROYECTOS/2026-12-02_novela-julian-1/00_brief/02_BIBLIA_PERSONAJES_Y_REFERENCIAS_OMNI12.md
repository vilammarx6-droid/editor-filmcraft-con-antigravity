# 02 — Biblia de Personajes, Locaciones y Referencias Visuales Omni 1.2: *Donde gira el viento* (`Novela Julian 1`)

> **Documento Maestro de Dirección de Arte, Elenco y Consistencia Visual (`@refs`)**  
> **Proyecto:** `PROYECTOS/2026-12-02_novela-julian-1/`  
> **Obra adaptada:** *Donde gira el viento — Capítulo I: La chica de la cámara* (`Novela Julian 1.pdf`, 17 páginas)  
> **Motor objetivo:** **Google Flow (`Gemini Omni 1.2 Flash`, `9:16` nativo `360p`)** → Upscale `1080x1920` y montaje `.fcproj` en **FilmCraft (`EditorVideo`)**  
> **Alineación estricta:** `00_ANALISIS_NOVELA.md` · `01_ARQUITECTURA_Y_GUION_T1.md` · `03_GUIA_PRODUCCION_FLOW_AUDIO_FILMCRAFT.md`  
> **Regla de Inmutabilidad:** Los **9 identificadores `@ref_`** de personajes y los **12 identificadores `@loc_`** de locaciones aquí definidos son **canónicos e inmutables** para los **16 capítulos (129 clips)** de la Temporada 1.

---

## 1. Dirección de Arte, Paleta Cromática y Estrategia Anti-Face-Swap (`9:16` / `360p`)

### 1.1 Identidad Cinematográfica y Contraste Geográfico-Emocional
*Donde gira el viento* se sostiene visualmente sobre un **viaje cromático y atmosférico de dos mundos** durante la **primera semana de octubre** (otoño en combustión en la costa sur hispana):

| Dimensión | Mundo 1 — La Capital (Caps 01–03) | Mundo 2 — Valdeviento y Torre Albarada (Caps 04–16) |
| :--- | :--- | :--- |
| **Atmósfera emocional** | Derrota administrativa silenciosa, rigidez doméstica, estancamiento (*«un tren detenido entre dos estaciones»*). | Libertad ventosa, melancolía luminosa que acompaña, calidez familiar, humor chispeante y destino en movimiento. |
| **Paleta cromática dominante** | Grises cemento (`#64748B`), pizarra fría (`#334155`), blanco fluorescente, madera oscura solemne, cielos planos sin contraste. | **Oro/cobre de robles** (`#C26D27`, `#E0A43B`), **piedra hueso** (`#D6CBB8`), **azul puerta costera** (`#2B5B84`), **mar gris plomo** (`#556773`), **brasa de atardecer** (`#E85D1A`) y **ámbar nocturno de chimenea/faroles/vagón** (`#F5A623`). |
| **Iluminación y óptica** | Luz difusa cenital fría o lámpara de comedor contenida; encuadres estáticos simétricos que transmiten encierro. | Luz natural direccional otoñal de costa, viento constante moviendo cabello, bufandas y hojas en espiral; faroles cálidos contra azul crepuscular profundo (`blue hour`) en el Acto III. |
| **Estilo fotográfico** | Cine contemporáneo intimista hispano-europeo realista (`35mm`/`50mm` anamórfico suave, textura real de piel y lana, grano orgánico sutil, cero estética plástica de videojuego o telenovela sobreiluminada). | Mismo realismo cinematográfico orgánico: lana gruesa, piedra húmeda, aliento en el frío, reflejos reales en cristales de tren y luz cálida de interiores frente al azul nocturno. |
| **Coherencia cultural y lingüística** | Urbe hispanoamericana contemporánea de tradición universitaria clásica (togas académicas en finales de litigación, pasantías jurídicas, comedores silenciosos). | Pueblo costero alto del sur con calles empedradas, puertas de madera pintada de azul, chimeneas, membrillos de fin de temporada, tren local («el tranvía») y ruinas costeras de castillo medieval. Español hispanoamericano neutro culto con tuteo natural; único acento regional marcado: el **acento del sur con erres arrastradas del Tío Germán**. |

---

### 1.2 Estrategia Visual Anti-Face-Swap (Optimizada para `360p` Vertical)
En `360p` (`360x640`), Google Flow (`Omni 1.2 Flash`) mantiene rostros y voces estables cuando cada personaje posee **tres anclas visuales de lectura inmediata** sin solapamiento cromático con nadie más del elenco:
1. **Bloque cromático dominante del torso** (~35 % del encuadre vertical `9:16`).
2. **Silueta superior de cabeza/cabello/accesorio** (visible incluso en planos medios o laterales).
3. **Rasgo facial o prop-firma inconfundible** (cámara DSLR negra, bota ortopédica gris + venda blanca, bigote gris espeso, pañuelo en la cabeza, gafas rectangulares, gorra ferroviaria ladeada).

#### Mapa Maestro de Separación Cromática, Alturas y Cero Colisión (9 Personajes)

| `@ref_id` | Nombre Exacto | Edad | Altura | Bloque Cromático Torso | Silueta Cabeza / Cabello | Rasgo Ancla Único en `360p` |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| **`@ref_julian`** | **Julián Vera** | 22 | `1.78 m` | **Abrigo azul marino oscuro** + suéter gris piedra *(Cap 01: toga negra prestada)* | Castaño oscuro despeinado por el viento, **sin gorro** | Complexión delgada, cuello camisa blanca visible bajo suéter gris |
| **`@ref_elisa`** | **Elisa** | 21 | `1.68 m` | **Abrigo largo color arena/beige claro** + **bufanda gris hasta la barbilla** | Pelo castaño muy oscuro en **moño alto despeinado** con mechones sueltos, **sin gorro** | **Cámara DSLR profesional negra** colgada al cuello y postura quieta |
| **`@ref_maite`** | **Maite** | **19** *(adulta joven)* | `1.63 m` | **Parka otoñal corta color mostaza-ocre cálido** + suéter crema | Pelo castaño ondulado rebelde saliendo de **gorro de lana verde bosque / azul petróleo** | **Venda blanca limpia aparatosa en pierna derecha + bota ortopédica gris** |
| **`@ref_german`** | **Tío Germán** | 58 | `1.76 m` | **Chaqueta de lana gruesa pardo-tweed marrón** + camisa cuadros oliva-crema | Cabello gris corto natural, **sin sombrero** | Espalda ancha robusta + **bigote gris espeso** |
| **`@ref_leonor`** | **Tía Leonor** | 56 | `1.58 m` | **Abrigo/cárdigan verde salvia oscuro suave** + blusa crema | **Pañuelo estampado celeste y marfil atado en la cabeza** (exterior) / sobre hombros (interior) | Complexión menuda, ojos vivísimos y gesto de sujetar el pañuelo |
| **`@ref_amanda`** | **Amanda** | 50 | `1.66 m` | **Abrigo largo elegante granate / vino profundo** + bufanda marfil | Media melena (`bob`) castaño oscuro elegante al hombro, **sin gorro** | **Único abrigo rojo-granate del elenco** + bolso cuero marrón |
| **`@ref_padre`** | **Padre de Julián** | 54 | `1.77 m` | **Suéter cerrado gris carbón** + camisa celeste pálido | Cabello entrecano pulcro peinado hacia atrás | **Gafas rectangulares finas oscuras** + rostro afeitado impenetrable |
| **`@ref_madre`** | **Madre de Julián** | 51 | `1.62 m` | **Cárdigan gris malva apagado** + blusa crema | Cabello castaño oscuro en **coleta baja pulcra** | Expresión suave, cauta y conciliadora de sobremesa |
| **`@ref_empleado`** | **Empleado de Estación** | 48 | `1.72 m` | **Uniforme ferroviario azul pizarra desgastado** + cuello gris claro | **Gorra ferroviaria oscura ladeada** | Barba corta tranquila + ventanilla de estación |

> **Blindaje Específico de las Hermanas (`@ref_elisa` vs. `@ref_maite`):**  
> En la novela Julián percibe que Elisa y Maite comparten únicamente *«la misma seguridad en la manera de sostener la mirada, como dos casas de estilos opuestos construidas sobre el mismo terreno»*. Visualmente nunca coinciden en el mismo plano y su separación cromática es absoluta: **Elisa** = *Arena claro + Bufanda gris + Moño oscuro sin gorro + Cámara negra*; **Maite** = *Mostaza-ocre + Gorro petróleo/verde bosque + Pelo castaño rebelde + Bota ortopédica gris*. Cero riesgo de confusión en `360p`.

---

## 2. Tabla Maestra y Fichas Profundas de Personajes (`9 @ref_`)

### 2.1 Protagonistas (`@ref_julian`, `@ref_elisa`, `@ref_maite`)

---

#### `@ref_julian` — Julián Vera (22 años)
*Protagonista · Estudiante de 5.º año de Derecho en la Capital · Sobrino de Germán y Leonor*

- **Rasgos faciales inmutables:** Rostro ovalado delgado (*«estás flaco»*), piel clara-trigueña algo pálida al inicio por el encierro de la capital que gana vitalidad con el aire costero; ojos castaño oscuro reflexivos con ligeras ojeras de estudio en el Acto I; cejas expresivas que denotan timidez o ironía seca; mandíbula limpia (afeitado o sombra mínima); cabello castaño oscuro de largo medio despeinado fácilmente por el viento costero.
- **Postura y altura:** `1.78 m`, hombros ligeramente caídos al inicio (Acto I: manos en bolsillos, cabeza baja) que se enderezan con naturalidad y firmeza al avanzar hacia Torre Albarada y el duelo verbal del Acto III.
- **Vestuario continuo y variantes por etapa:**
  - **Base continua (Caps 02–16):** **Abrigo otoñal de paño azul marino oscuro** (largo medio, solapas sobrias, botones oscuros, generalmente desabotonado en interiores y abotonado con cuello subido en el viento) sobre **suéter tejido gris piedra** de cuello redondo y **cuello de camisa blanca** asomando; pantalón chino gris oscuro y botines de cuero marrón oscuro. La **manga izquierda/derecha del abrigo azul marino** es el prop físico del rescate de Maite en el Cap 15.
  - **Variante Cap 01 (Final del Concurso Jurídico):** **Toga académica negra holgada** (prestada de un amigo, ligeramente grande de hombros) sobre camisa blanca y corbata sobria azul marino. Usar siempre `@ref_julian` indicando el cambio de prenda en el prompt (no crear segundo `@ref` para preservar identidad facial exacta).
  - **Variante interior relajada (Cap 02 comedor / Cap 05 cena-desayuno):** Sin abrigo, conservando exactamente el **suéter gris piedra sobre camisa blanca** para continuidad 100 %.
- **Psicología, herida central y humor:**
  - *Herida:* Perder la pasantía nacional por un solo voto contra alguien que ni la deseaba y ahogarse en el silencio decepcionado de su padre.
  - *Evolución (Arco T1):* Pasa de la parálisis emocional («hablando solo con sus apuntes») a encontrar consuelo en la belleza serena de Torre Albarada, atreverse a iniciar una conversación con Elisa, recuperar su filo argumentativo frente a Maite y descubrir en el final que perder el tren de las 6:45 fue el giro exacto que necesitaba su vida.
  - *Humor propio:* Autocrítica seca y metáforas legales aplicadas a la vida cotidiana (*«soy oficialmente torpe»*, *«apreciación de los hechos»*, *«no es caballerosidad: es jurisprudencia»*).
- **Voz, acento y guía de audio (`Omni 1.2 Flash` + `OmniVoice`):**
  - Español hispanoamericano neutro culto y natural (tuteo limpio). Barítono juvenil cálido, volumen contenido en Acto I–II, cadencia pausada y pensativa; en Acto III adquiere brío, ritmo ágil y precisión seca de sala de audiencias sin perder calidez.
  - *Frases ancla textuales:* *«Todavía no soy abogado, tío.»* · *«Eso que acabas de decir de la piedra aplica bastante bien a las personas.»* · *«Estudiante de derecho, que es peor.»* · *«Ustedes primero. Y esta vez no es caballerosidad: es jurisprudencia.»* · *«¿Qué cara? Ninguna cara. Cuéntame más de tu hermana.»*
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Julian Vera (@ref_julian, 22yo slim Hispanic young man, messy dark-brown hair blown by wind, expressive tired-then-warm dark eyes, clean-shaven, 1.78m) wearing a dark navy-blue wool autumn overcoat over a heather-gray crewneck sweater and white shirt collar, dark trousers. Natural neutral Hispanic Spanish baritone voice, dry understated humor.
```

---

#### `@ref_elisa` — Elisa (21 años)
*Co-protagonista 1 («La chica de la cámara») · Estudiante de 4.º año de Arquitectura (restauración patrimonial) · Hija mayor de Amanda, hermana mayor de Maite*

- **Rasgos faciales inmutables:** Rostro armonioso, sobrio y fotogénico de facciones limpias; piel clara luminosa de aire otoñal; **ojos castaño muy oscuro**, serenos y atentos (ni fríos ni efusivos: presencia absoluta); cejas naturales definidas; labios de sonrisa escasa pero transformadora cuando finalmente llega a los ojos; **pelo oscuro (castaño casi negro) recogido de cualquier manera en un moño despeinado** con mechones finos cruzándole la mejilla por el viento sin que se moleste en apartarlos.
- **Postura y altura:** `1.68 m`, erguida, quieta e inmutable en medio del viento. Sostiene su cámara con las dos manos con firmeza y delicadeza casi maternal. Se mueve con precisión arquitectónica sin gestos sobrantes.
- **Vestuario continuo (Inmutable en Caps 06–11):**
  - **Abrigo largo estructurado color arena / beige claro** (`long sand-beige wool overcoat`, hasta media pantorrilla) ceñido con naturalidad contra el viento.
  - **Bufanda de punto grueso color gris medio enrollada hasta la barbilla** (`chunky medium-gray knit scarf wrapped high to her chin`).
  - **Prop-firma inseparable:** **Cámara réflex profesional negra (DSLR)** colgada al cuello con correa negra clásica (`classic black DSLR photography camera on a neck strap`).
  - Pantalón oscuro y botas sobrias de cuero negro cómodas para caminar entre ruinas. Sin gorro ni sombrero.
- **Psicología, herida central y humor:**
  - *Esencia:* Vida «trazada a escuadra» sin arrogancia; sabe qué quiere restaurar aunque espere veinte años. Su coraza es la disciplina solitaria (*«La historia de mi vida: irme primero de los lugares»*).
  - *Arco T1:* De silueta misteriosa e inalcanzable junto al arco de la capilla a interlocutora cálida y curiosa frente a Julián en la estación; baja la guardia riendo de verdad al hablar de su hermana menor y le regala la despedida más memorable tras el vidrio iluminado del tren de las 6:45.
  - *Humor propio:* Seco, elegante e involuntariamente tierno cuando describe las hazañas torpes de Maite.
- **Voz, acento y guía de audio (`Omni 1.2 Flash` + `OmniVoice`):**
  - Español hispanoamericano neutro cristalino. **Voz femenina baja, pausada y nítida** (*«de esas que obligan a escuchar bien»*), con micro-pausas reales antes de elegir la palabra exacta; cero estridencias; risa breve y genuina en Cap 10.
  - *Frases ancla textuales:* *«Yo también voy a Valdeviento. Puedes esperar aquí, si quieres.»* · *«En otoño la piedra dice la verdad.»* · *«La historia de mi vida: irme primero de los lugares.»* · *«El mes pasado se cayó de una escalera de tres peldaños. De tres.»*
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Elisa (@ref_elisa, 21yo composed Hispanic young woman, deep dark-brown attentive eyes, dark hair casually tied in a messy bun with loose windblown strands across her cheek, no hat, 1.68m) wearing a long sand-beige wool overcoat, chunky medium-gray knit scarf wrapped up to her chin, and a classic black DSLR photography camera hanging on a neck strap held calmly in her hands. Soft low unhurried crystalline Hispanic Spanish voice, serene poised posture.
```

---

#### `@ref_maite` — Maite (19 años — Fijar SIEMPRE como Adulta Joven de 19 años)
*Co-protagonista 2 («La chica de la bota ortopédica») · Último año preuniversitario · Hija menor de Amanda, hermana menor de Elisa*

> **ALERTA DE POLÍTICA GOOGLE FLOW:** En todos los prompts en inglés escribir SIEMPRE **`19-year-old young adult woman`**. NUNCA escribir *teen*, *teenager*, *schoolgirl* ni *high school girl*.

- **Rasgos faciales inmutables:** Rostro vivaz y ultra expresivo donde los gestos se suceden sin pausa como cielo ventoso; piel clara-cálida con mejillas sonrosadas por el frío nocturno; **ojos castaño oscuro chispeantes y despiertos** (comparte la seguridad directa de mirada de Elisa, pero con travesura constante); sonrisa ladeada retadora que estalla en carcajada abierta; **pelo castaño medio ondulado y rebelde** escapando en mechones sueltos por debajo de su gorro de lana.
- **Postura y altura:** `1.63 m`, ágil y nerviosa aun sentada (balancea la pierna sana, tamborilea los dedos, se inclina hacia adelante al retar a Julián, y exhibe una fuerza y reflejos sorprendentes al rescatarlo tirando de su manga en el Cap 15).
- **Vestuario continuo (Inmutable en Caps 11–16):**
  - **Torso:** **Chaqueta parka otoñal corta color mostaza-ocre cálido** (`warm mustard-ochre short autumn parka jacket`, cremallera parcialmente abierta) sobre **suéter tejido grueso color crema/crudo** (`cream cable-knit sweater`).
  - **Cabeza:** **Gorro de lana tejido color azul petróleo / verde bosque oscuro** (`dark teal-forest knit wool beanie`) bien encajado dejando escapar su cabello castaño ondulado.
  - **Pierna derecha (prop narrativo inmutable):** Jean azul oscuro remangado/ajustado por encima de una **venda blanca limpia aparatosa** envolviendo desde el tobillo hasta debajo de la rodilla, calzada con una **bota ortopédica gris (`clean gray orthopedic walking boot`)**; en el pie izquierdo zapatilla urbana oscura. *(Cero sangre, cero aspecto médico gráfico; aspecto limpio y cotidiano).*
- **Psicología, herida central y humor:**
  - *Esencia:* Reverso magnético de Elisa: energía pura, irreverencia sana, instinto protector y sentido práctico fulminante. Detesta estar inmovilizada (*«odio esta bota más que a la injusticia»*) y compensa sus tropiezos con un humor arrollador.
  - *Arco T1:* Atrapa a Julián mirándole la venda, lo provoca para ponerlo a prueba, se rinde encantada al descubrir que él tiene reflejos, lo salva de perder el segundo tren y, parloteando sin filtro en el vagón nocturno, desata la revelación final de Temporada 1.
  - *Humor propio:* Teatral, veloz, burlón y afectuoso (*«lesión laboral»*, *«señor abogado mirón»*, *«en esta familia no dejamos que los caballeros se extingan»*).
- **Voz, acento y guía de audio (`Omni 1.2 Flash` + `OmniVoice`):**
  - Español hispanoamericano neutro contemporáneo. **Voz femenina brillante, enérgica, rápida y teatral**, cambios súbitos de solemnidad fingida a carcajada abierta y contagiosa.
  - *Frases ancla textuales:* *«Tú. El que mira vendas ajenas.»* · *«Respuesta ambigua. ¿Eres político?»* · *«Pateando hombres que hacen preguntas. Es una lesión laboral.»* · *«Segunda vez no. En esta familia no dejamos que los caballeros se extingan.»* · *«¿Por qué pones esa cara?»*
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Maite (@ref_maite, 19-year-old young adult Hispanic woman, lively mischievous dark eyes, expressive animated face, rebellious wavy chestnut-brown hair escaping beneath a dark teal-forest knit beanie, 1.63m) wearing a warm mustard-ochre short autumn parka open over a cream knit sweater, dark jeans, and a clean white elastic bandage with a neat gray orthopedic walking boot on her right leg. Bright fast playful theatrical Hispanic Spanish voice, infectious laugh.
```

---

### 2.2 Personajes Secundarios Activos (`@ref_german`, `@ref_leonor`, `@ref_amanda`, `@ref_padre`, `@ref_madre`, `@ref_empleado`)

---

#### `@ref_german` — Tío Germán (58 años)
*Tío de Julián · Esposo de Leonor · Padre del fallecido Tomás · Residente de Valdeviento*

- **Rasgos faciales inmutables:** Rostro ancho y curtido por el aire marino, ojos cálidos rodeados de patas de gallo socarronas, **bigote gris espeso** bien poblado (rasgo ancla clave), cabello corto gris acero algo alborotado por el viento.
- **Postura y altura:** `1.76 m`, complexión ancha y robusta, manos grandes y firmes (abrazo que hace crujir la espalda), camina a paso ancho del brazo de Leonor señalando piedras y acantilados.
- **Vestuario continuo (Caps 03–07):** **Chaqueta de lana gruesa atemporal color pardo-tweed marrón** (`heavy timeless brown-tweed wool field jacket`) abierta sobre **camisa de franela a cuadros oscuros oliva y crema**, pantalón pana/algodón marrón oscuro y zapatos recios de campo. En casa (cena/desayuno Cap 05) puede quitarse la chaqueta quedando en camisa de franela o suéter pardo tejido.
- **Psicología y arco T1:** Directo, protector y silenciosamente marcado por la pérdida de Tomás. Invita a Julián siguiendo la idea de Leonor para devolver ruido joven a la casa, le abre puertas en el estudio de Fontaner y pronuncia la profecía central de la serie (*«el viento de esta época se lleva lo que uno ya no necesita»*).
- **Voz y acento (`Omni 1.2 Flash` + `OmniVoice`):** **Voz grave y un poco ronca, con acento del sur hispano que arrastra ligeramente las erres.** Cadencia campechana, firme y bromista; baja el tono a una ternura contenida cuando alude a la casa callada.
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Uncle German (@ref_german, 58yo sturdy broad-shouldered Hispanic man, weathered warm face, thick bushy gray mustache, short gray hair, twinkling knowing eyes, large hands, 1.76m) wearing a heavy timeless brown-tweed wool jacket over an olive-and-cream plaid flannel shirt, dark brown trousers. Deep slightly raspy Southern Hispanic Spanish voice rolling the R sounds warmly.
```

---

#### `@ref_leonor` — Tía Leonor (56 años)
*Tía de Julián · Esposa de Germán · Madre de Tomás*

- **Rasgos faciales inmutables:** Rostro dulce y delicado de mujer madura, ojos castaños **vivísimos y penetrantes** donde cruza brevemente una nostalgia serena al mirar a Julián, sonrisa luminosa y maternal, cabello castaño con hebras plateadas recogido atrás.
- **Postura y altura:** `1.58 m`, menuda y ágil; en exteriores sostiene con una mano el pañuelo de su cabeza contra el viento; en Cap 07 lleva suavemente dos dedos a la sien al iniciar su jaqueca.
- **Vestuario continuo (Caps 04–07):**
  - **Base continua:** **Abrigo/cárdigan de lana color verde salvia oscuro suave** (`soft dark sage-green wool cardigan coat`) sobre blusa color crema y pantalón/falda sobria gris topo.
  - **Prop-firma:** **Pañuelo de seda estampado azul celeste y marfil** atado cubriendo la cabeza en exteriores ventosos (`@loc_anden_valdeviento`, `@loc_torre_albarada_dia`) y descansando suelto al cuello o sin pañuelo dentro de casa (`@loc_casa_tios_int`).
- **Psicología y arco T1:** Alma afectuosa de Valdeviento. Siente el vacío de Tomás sin caer en el melodrama; alimenta a Julián con tres platos de sopa y, sin proponérselo, su jaqueca en Torre Albarada desencadena el destino romántico de su sobrino.
- **Voz y acento (`Omni 1.2 Flash` + `OmniVoice`):** Español hispanoamericano con leve calidez sureña; voz dulce, serena, concisa y maternal (*«Estás flaco. Eso se arregla.»* · *«La ruina más hermosa que vas a ver en tu vida.»*).
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Aunt Leonor (@ref_leonor, 56yo petite gentle Hispanic woman, warm lively expressive eyes, tender maternal smile, 1.58m) wearing a soft dark sage-green wool cardigan coat over a cream blouse and a patterned light-blue and ivory silk headscarf tied neatly over her hair outdoors (draped around shoulders indoors). Warm concise Hispanic Spanish voice.
```

---

#### `@ref_amanda` — Amanda (50 años)
*Madre de Elisa y Maite · Enérgica, elegante y cómplice*

- **Rasgos faciales inmutables:** Mujer atractiva y distinguida de 50 años, rasgos finos que sugieren parentesco real con Elisa y Maite (ojos castaño oscuro cálidos y expresivos), sonrisa amable de madre acostumbrada a las ocurrencias de Maite, **media melena (`bob`) castaño oscuro elegante al hombro** sin gorro.
- **Postura y altura:** `1.66 m`, erguida, natural y segura; en Cap 16 apoya la cabeza junto a la ventanilla del tren nocturno durmiendo plácidamente.
- **Vestuario continuo (Caps 11–16):** **Abrigo largo entallado de paño color granate / vino tinto profundo** (`tailored deep burgundy-maroon long wool coat` — textual), **bufanda ligera color marfil/crema**, pantalón oscuro, botines elegantes y bolso sobrio de cuero marrón oscuro.
- **Psicología y arco T1:** Equilibrio afectuoso entre sus dos hijas opuestas. Recibe a Julián con simpatía genuina, deja caer con inocencia la pista decisiva (*«fue una escalera. De tres peldaños»*) y al quedarse dormida en el tren cede el escenario completo al cierre entre Maite y Julián.
- **Voz y acento (`Omni 1.2 Flash` + `OmniVoice`):** Español hispanoamericano neutro cálido, culto y cordial; risa suave y cómplice (*«Esta criatura sin filtro es Maite.»*).
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Amanda (@ref_amanda, 50yo poised warm Hispanic woman, elegant shoulder-length dark-brown bob hair, kind amused dark eyes, no hat, 1.66m) wearing a tailored deep burgundy-maroon long wool coat over a soft ivory scarf, carrying a dark brown leather handbag. Warm articulate Hispanic Spanish voice, friendly maternal demeanor.
```

---

#### `@ref_padre` — Padre de Julián (54 años)
*Padre de Julián en la Capital · Encarnación del silencio exigente (Caps 01–02)*

- **Rasgos faciales inmutables:** Rostro serio y anguloso de hombre urbano contenido, mandíbula tensa, ojos oscuros reservados tras **gafas rectangulares de montura fina oscura**, afeitado impecable, cabello corto entrecano pulcro peinado hacia atrás.
- **Postura y altura:** `1.77 m`, rígido, hombros rectos; corta la comida con precisión silenciosa evitando mirar a Julián al hablar del clima o el gas.
- **Vestuario continuo (Caps 01–02):** **Suéter de punto cerrado color gris carbón** sobre **camisa celeste pálido de cuello abotonado** (sin corbata en casa) y pantalón de vestir oscuro.
- **Psicología y función T1:** No es cruel a gritos: su decepción muda es mucho más pesada y establece la necesidad urgente de que Julián respire otro aire lejos de la capital.
- **Voz y acento:** Español urbano neutro, seco, bajo y contenido; frases mínimas y cotidianas.
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Julian's Father (@ref_padre, 54yo austere urban Hispanic man, clean-shaven angular face, neatly combed salt-and-pepper hair, thin dark rectangular eyeglasses, guarded distant eyes, 1.77m) wearing a charcoal-gray knit crewneck sweater over a pale light-blue collared dress shirt. Quiet dry restrained urban Hispanic Spanish voice, stiff posture.
```

---

#### `@ref_madre` — Madre de Julián (51 años)
*Madre de Julián en la Capital · Puente silencioso hacia Tío Germán (Cap 02)*

- **Rasgos faciales inmutables:** Rostro sereno y atento de mujer urbana, mirada preocupada pero cuidadosa de no encender tensiones, cabello castaño oscuro con discretas canas recogido en **coleta baja pulcra**.
- **Postura y altura:** `1.62 m`, gestos contenidos y amables al servir la cena y sostener la conversación trivial.
- **Vestuario continuo (Cap 02):** **Cárdigan de punto sobrio color gris malva apagado** (`muted dusty-mauve slate cardigan`) sobre blusa crema discreta y pendientes pequeños.
- **Psicología y función T1:** Sostiene el puente familiar en silencio y avisa fuera de campo al Tío Germán sobre la derrota de Julián, propiciando su salvación en Valdeviento.
- **Voz y acento:** Español urbano neutro, tono suave, cuidadoso y conciliador.
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Julian's Mother (@ref_madre, 51yo gentle understated urban Hispanic woman, caring worried dark eyes, dark-brown hair pulled back in a neat low ponytail, 1.62m) wearing a muted dusty-mauve knit cardigan over a simple cream blouse. Soft careful conciliatory urban Hispanic Spanish voice.
```

---

#### `@ref_empleado` — Empleado de la Estación (48 años)
*Jefe de ventanilla en la estación de Torre Albarada (Cap 11)*

- **Rasgos faciales inmutables:** Hombre tranquilo y bonachón de mediana edad, piel ligeramente curtida, barba corta de dos días, ojos calmos acostumbrados a turistas retrasados.
- **Postura y altura:** `1.72 m`, relajado detrás de la pequeña ventanilla de madera y vidrio de la estación, apoyando un codo en el mostrador.
- **Vestuario continuo (Cap 11):** **Chaqueta de uniforme ferroviario azul pizarra oscuro desgastado** sobre camisa gris claro, y **gorra ferroviaria oscura ligeramente ladeada** (`tilted dark railway uniform cap` — textual).
- **Psicología y función T1:** Contrapunto práctico y ligeramente cómico ante el dramatismo de Julián al perder el tren de las 6:45; le anuncia el refuerzo de las 8:15 con total parsimonia.
- **Voz y acento:** Español hispanoamericano con cadencia costeña/local pausada, tranquila y sin prisa.
- **Etiqueta de Prompt Consistente (Copiar y Pegar):**
```text
Station Clerk (@ref_empleado, 48yo calm unhurried Hispanic railway attendant, light weathered tan skin, short neat stubble, relaxed friendly eyes, 1.72m) wearing a worn dark slate-blue railway uniform jacket over a light-gray shirt and a tilted dark railway cap. Slow practical local Hispanic Spanish voice.
```

---

## 3. Prompts Maestros de Imágenes de Referencia — Personajes (`9 @ref_`)

> **Instrucciones de generación del banco maestro (Fase 1 antes del Cap 01):**
> - Genera las **9 imágenes** en formato vertical **`9:16`** (Nano Banana / Imagen 3 / Whisk dentro de Google Flow) y guárdalas en `PROYECTOS/2026-12-02_novela-julian-1/01_fuentes/graficos/refs_omni12/`.
> - **Estándar de calidad:** Iluminación suave y neutra que deje ojos y boca 100 % visibles, fondo arquitectónico/piedra limpia suavemente desenfocado sin objetos distractores, **un solo retrato fotográfico cohesivo** (nunca collages divididos), textura real de piel y tejidos otoñales, márgenes seguros (`15 %` superior, `22 %` inferior) y **cero equipamiento visible**.

### `REF_01_julian.png` (`@ref_julian`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 22-year-old slim Hispanic young man (Julian Vera), expressive thoughtful dark-brown eyes, clean-shaven slender jaw, messy natural dark-brown hair softly tousled as if by autumn breeze, no hat. He wears a dark navy-blue wool autumn overcoat open over a heather-gray crewneck knit sweater and a crisp white shirt collar peeking underneath, dark trousers. Soft even overcast daylight evenly lighting his face with natural skin texture and subtle introspection, clean softly blurred warm neutral gray-stone wall background with zero clutter, centered vertical safe framing leaving 15% top and 22% bottom margins, 50mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

### `REF_02_elisa.png` (`@ref_elisa`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 21-year-old composed Hispanic young woman (Elisa), serene harmonious features, deep dark-brown attentive eyes, subtle calm expression, dark-brown almost-black hair casually gathered in a messy high-mid bun with a few fine loose strands crossing near her cheek, no hat. She wears a long tailored sand-beige wool overcoat, a chunky medium-gray knit scarf wrapped high around her neck up to her chin, and holds a classic black DSLR photography camera hanging on a black neck strap calmly against her chest with both hands. Soft even autumn coastal daylight cleanly illuminating her eyes and face, softly blurred neutral pale-stone background with zero clutter, centered safe framing (15% top, 22% bottom), 50mm cinema lens, shallow depth of field, authentic wool and skin texture, photorealistic, natural realistic scene with no camera equipment visible.
```

### `REF_03_maite.png` (`@ref_maite`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic character reference portrait photography, full-length seated-three-quarter natural shot in a single unified frame (no split panels), contemporary Hispanic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 19-year-old young adult Hispanic woman (Maite), lively mischievous dark-brown eyes, bright playful half-smile, rebellious wavy chestnut-brown shoulder-length hair escaping beneath a dark teal-forest knit wool beanie. She sits casually angled on a simple weathered wooden bench wearing a warm mustard-ochre short autumn parka jacket open over a cream cable-knit sweater and dark-blue jeans; her right leg is clearly visible wrapped cleanly from ankle to below the knee in a neat white elastic bandage fitted into a clean gray orthopedic walking boot, while her left foot wears a dark casual sneaker. Soft even natural daylight keeping both her expressive face in the upper third and her gray orthopedic walking boot in the lower third sharp and clear, softly blurred neutral warm-stone wall background with zero distracting clutter, 35mm cinema lens, photorealistic, natural realistic scene with no camera equipment visible.
```
> *Nota técnica de `@ref_maite`:* Al ser un plano vertical completo unificado (sentada en banca neutra en `9:16`), Google Flow ancla simultáneamente su rostro/gorro/parka mostaza Y su venda blanca con bota ortopédica gris sin necesidad de un segundo `@ref` de prop, ahorrando siempre 1 ranura en el Acto III.

### `REF_04_german.png` (`@ref_german`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 58-year-old sturdy broad-shouldered Hispanic man (Uncle German), weathered friendly coastal tan face, warm twinkling knowing eyes with authentic laugh lines, prominent thick bushy gray mustache, short tousled gray hair, no hat. He wears a heavy timeless brown-tweed wool field jacket open over an olive-green and cream plaid flannel collared shirt, strong relaxed posture. Soft even natural autumn daylight cleanly lighting his face and mustache, softly blurred warm neutral stone-and-wood background with zero clutter, centered safe framing (15% top, 22% bottom), 50mm cinema lens, shallow depth of field, rich wool fabric texture, photorealistic, natural realistic scene with no camera equipment visible.
```

### `REF_05_leonor.png` (`@ref_leonor`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 56-year-old petite gentle Hispanic woman (Aunt Leonor), warm glowing complexion with fine kind expression lines, bright lively dark eyes full of affection, tender maternal smile. She wears a soft dark sage-green wool cardigan coat over a cream blouse, and a patterned light-blue and ivory silk headscarf tied neatly over her hair beneath her chin with her face completely bright and unobstructed. Soft natural coastal daylight evenly lighting her eyes and face, softly blurred warm neutral cream-plaster background with zero clutter, centered safe framing (15% top, 22% bottom), 50mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

### `REF_06_amanda.png` (`@ref_amanda`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 50-year-old poised energetic Hispanic woman (Amanda), warm refined facial features, kind amused dark-brown eyes, welcoming maternal smile, neatly styled shoulder-length dark-brown bob hair with subtle soft highlights, no hat. She wears a tailored deep burgundy-maroon long wool coat over a soft ivory scarf draped neatly at the collar, strap of a dark brown leather handbag resting cleanly on her shoulder. Soft even natural twilight-balanced daylight illuminating her face cleanly, softly blurred cool-neutral architectural stone background with zero clutter, centered safe framing (15% top, 22% bottom), 50mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

### `REF_07_padre.png` (`@ref_padre`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic drama film realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 54-year-old austere reserved urban Hispanic man (Julian's Father), clean-shaven angular face, neatly combed salt-and-pepper hair, thin dark rectangular eyeglasses, guarded impassive dark eyes, rigid upright posture. He wears a closed charcoal-gray fine-knit crewneck sweater over a crisp pale light-blue collared dress shirt with no tie. Soft cool neutral indoor daylight illuminating his face evenly without glare on his glasses, softly blurred cool-gray minimalist interior wall background with zero clutter, centered safe framing (15% top, 22% bottom), 50mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

### `REF_08_madre.png` (`@ref_madre`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic drama film realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 51-year-old gentle understated urban Hispanic woman (Julian's Mother), warm-pale complexion, caring cautiously worried dark eyes, subtle soft expression, dark-brown hair with fine silver strands pulled neatly back into a low ponytail, tiny discreet pearl stud earrings. She wears a muted dusty-mauve slate knit cardigan buttoned neatly over a soft cream blouse. Soft even cool-warm indoor daylight lighting her face clearly, softly blurred neutral cream-gray plaster wall background with zero clutter, centered safe framing (15% top, 22% bottom), 50mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

### `REF_09_empleado.png` (`@ref_empleado`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic portrait photography, medium shot from waist up, contemporary Hispanic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. A 48-year-old calm unhurried Hispanic small-town railway clerk, friendly weathered light-tan face, short neat two-day stubble, relaxed practical eyes, wearing a worn dark slate-blue railway uniform jacket with subtle matte metal buttons over a light-gray collared shirt, and a dark navy railway cap worn slightly tilted back so his face and eyes remain fully lit. Even soft evening-warm neutral lighting cleanly illuminating his face under the cap visor, softly blurred muted wooden station wall background with zero clutter, centered safe framing (15% top, 22% bottom), 50mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

---

## 4. Tabla Maestra y Prompts de Locaciones (`12 @loc_` / 8 Locaciones Canónicas)

> **Regla Anti-Clonación en Locaciones:** TODAS las imágenes de referencia `@loc_` se generan **completamente vacías de personas (`no people in frame`)** y con **zona central despejada**, impidiendo que Omni 1.2 genere extras clones o rostros distorsionados en primer plano.  
> **Separación Día / Atardecer / Noche:** Las locaciones que cambian radicalmente de luz (`LOC-05`, `LOC-06`, `LOC-07`, `LOC-08`) tienen referencias independientes para impedir contaminación lumínica en Google Flow.

### 4.1 Tabla Maestra de Locaciones

| `@loc_id` | Código Base | Nombre y Variante de Luz / Atmósfera | Paleta Lumínica | Capítulos |
| :--- | :---: | :--- | :--- | :---: |
| **`@loc_facultad`** | `LOC-01` | Facultad y Auditorio de Derecho (Capital — Día frío institucional) | Madera oscura, gris frío, luz difusa de ventanal alto | Cap 01, Cap 02 |
| **`@loc_casa_capital`** | `LOC-02` | Casa Familiar de Julián en la Capital (Comedor silencioso / cuarto gris) | Gris pizarra, luz cálida apagada de sobremesa / tarde nublada gris | Cap 02, Cap 03 |
| **`@loc_tren_largo`** | `LOC-03` | Tren de Larga Distancia Capital → Valdeviento (Día nublado costero) | Ventanilla amplia, tapiz azul-gris, niebla baja y mar plomo líquido afuera | Cap 03, Cap 04 |
| **`@loc_anden_valdeviento`** | `LOC-04` | Andén de la Estación de Valdeviento (Tarde otoñal ventosa gris-plata) | Piedra húmeda, árboles inclinados por el viento, cielo plateado luminoso | Cap 04 |
| **`@loc_casa_tios_ext`** | `LOC-05A` | Calle y Exterior Casa de los Tíos en Valdeviento (Tarde otoñal costera) | Empedrado gris, puertas madera azul, chimeneas humeantes, membrillo | Cap 04 |
| **`@loc_casa_tios_int`** | `LOC-05B` | Interior Casa de los Tíos — Comedor cálido / Cuarto al mar (Noche/Mañana) | Madera miel, luz ámbar acogedora, contraventanas y vista al mar gris-azul | Cap 04, Cap 05 |
| **`@loc_tranvia_dia`** | `LOC-06A` | Tren Local Costero «El Tranvía» de 2 Vagones (Mañana otoñal) | Vagón regional clásico junto a acantilados, luz fría-dorada de octubre | Cap 06 |
| **`@loc_tranvia_noche`** | `LOC-06B` | Interior Nocturno «El Tranvía» — 4 Asientos Enfrentados (Noche cálida) | Luz interior ámbar acogedora, noche azul profunda afuera, luces del pueblo | Cap 11, Cap 15, Cap 16 |
| **`@loc_torre_albarada_dia`** | `LOC-07A` | Sendero de Robles y Ruinas de Torre Albarada (Tarde otoñal cobriza) | Robles amarillo/cobre en espiral, murallas piedra hueso, cielo gris-cobre | Cap 06, Cap 07 |
| **`@loc_torre_albarada_atardecer`** | `LOC-07B` | Muralla Norte de Torre Albarada (Atardecer naranja violento sobre el mar) | Naranja brasa encendido, nubes desgarradas, océano oscuro brillante | Cap 08 |
| **`@loc_estacion_albarada_tarde`** | `LOC-08A` | Estación de Torre Albarada — Crepúsculo 18:15–18:55 (Con Elisa) | Luz azulada-dorada tardía, andén techado, reloj antiguo, cartel lata, 3 bancas | Cap 08, Cap 09, Cap 10 |
| **`@loc_estacion_albarada_noche`** | `LOC-08B` | Estación de Torre Albarada — Noche bajo Faroles 19:00–20:15 (Acto III) | Azul noche profundo, faroles ámbar cálidos, ventanilla y 3 bancas despintadas | Cap 11, Cap 12, Cap 13, Cap 14, Cap 15 |

---

### 4.2 Prompts Maestros de Imágenes de Referencia — Locaciones (`12 @loc_`)

> Guardar en `PROYECTOS/2026-12-02_novela-julian-1/01_fuentes/graficos/refs_omni12/`.

#### `LOC_01_facultad.png` (`@loc_facultad`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic establishing location photograph, no people in frame, contemporary Hispanic drama film look, NO borders, NO letterboxing, NO blurred bars top or bottom. Solemn classic law school auditorium and institutional hallway in a gray capital city: polished dark wood moot-court podium on one side, tall muted gray-stone corridor with a glass-enclosed wooden notice board displaying printed official result lists in the soft midground, cool overcast daylight filtering through high rectangular windows. Desaturated slate-gray and dark-walnut palette, clean open foreground floor space ready for actors, 35mm cinema lens, subtle natural depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_02_casa_capital.png` (`@loc_casa_capital`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic interior location photograph, completely empty room with no people, contemporary Hispanic drama realism, NO borders, NO letterboxing, NO blurred bars top or bottom. Quiet austere urban family apartment dining room and adjoining study corner in a gray capital city: tidy dark wooden dining table with understated ceramic plates under a dim restrained overhead pendant lamp, cool slate-gray walls, large window revealing a dreary gray concrete apartment building opposite with a crooked metal rooftop antenna beneath a flat colorless sky. Quiet melancholic desaturated palette, clean open foreground space for actors around the table, 35mm cinema lens, natural shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_03_tren_largo.png` (`@loc_tren_largo`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic interior location photograph, empty passenger train carriage with no people, contemporary European-Hispanic cinema style, NO borders, NO letterboxing, NO blurred bars top or bottom. Classic long-distance regional passenger train interior during an eleven-hour autumn journey: comfortable muted blue-gray fabric window seats beside a wide clean train window looking out onto misty autumn yellow fields transitioning toward low fog and a vast liquid-lead gray coastal sea under overcast silver clouds. Soft cool overcast window daylight bathing the seats and interior aisle, open foreground composition ideal for a seated protagonist by the window, 35mm cinema lens, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_04_anden_valdeviento.png` (`@loc_anden_valdeviento`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic establishing location photograph, completely empty railway platform with no people, contemporary coastal cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. Small southern coastal railway station platform of Valdeviento in early October: weathered wet stone platform under a classic iron-and-wood canopy, steel train tracks to one side, and a distinctive row of coastal trees lining the station edge permanently bent and leaning toward the exact same direction from decades of ocean wind, damp autumn golden leaves scattered across the ground, crisp silver-gray windy coastal sky with hint of lead-gray sea air in the distance. Open clear central foreground platform space for reuniting characters, 35mm cinema lens, authentic damp textures, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_05A_casa_tios_ext.png` (`@loc_casa_tios_ext`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic establishing location photograph, empty charming coastal hillside street with no people, contemporary Hispanic coastal drama film look, NO borders, NO letterboxing, NO blurred bars top or bottom. Upper cobblestone street in the windy coastal town of Valdeviento in October autumn: traditional two-story whitewashed stone-and-plaster houses with distinctive weathered blue-painted wooden front doors, stone chimneys puffing gentle white woodsmoke blown sideways by the wind, and a cozy small front garden featuring a gnarled quince tree bearing late-season golden-yellow quince fruits beside a low stone wall. Cool luminous autumn afternoon coastal light with rich blue-door and golden-quince color accents, open cobblestone foreground for walking actors, 35mm cinema lens, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_05B_casa_tios_int.png` (`@loc_casa_tios_int`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic interior location photograph, completely empty cozy home dining room with no people, contemporary Hispanic drama film look, NO borders, NO letterboxing, NO blurred bars top or bottom. Warm rustic wooden interior of a two-story coastal family home in Valdeviento: solid honey-toned wooden dining table set warmly with rustic ceramic soup bowls and linen napkins, soft amber glow from an off-frame hearth and warm pendant lamp, wooden window shutters slightly vibrating with autumn coastal wind, glimpses of deep twilight coastal sky through the paned window, warm oak sideboard and classic wooden staircase leading to an upstairs sea-view bedroom. Inviting warm amber-and-wood color grading contrasting with the cool blue evening outside, open central space around the table for three actors, 35mm cinema lens, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_06A_tranvia_dia.png` (`@loc_tranvia_dia`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic location photograph, no people in frame, contemporary Hispanic coastal cinema style, NO borders, NO letterboxing, NO blurred bars top or bottom. Charming short two-car local coastal commuter train ("el tranvía") curving along a scenic rocky ocean cliffside track in early October autumn: vintage-modern cream and dark-blue regional train car interior/exterior view with wide sunlit-overcast windows framing steep autumn oak slopes, golden-copper trees, and choppy lead-gray ocean waves far below under crisp windy coastal skies. Bright natural autumn daylight with gentle reflections on glass, clear open interior seating aisle ready for passengers, 35mm cinema lens, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_06B_tranvia_noche.png` (`@loc_tranvia_noche`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic interior location photograph, completely empty passenger carriage at night with no people, contemporary romantic cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. Warm intimate night interior of a short local coastal train ("el tranvía") returning toward Valdeviento: four facing cushioned cloth seats (two facing two) beside a large dark rain-and-wind-brushed window, cozy glowing warm amber overhead carriage lights casting golden highlights on worn wood and metal armrests; outside the dark night glass, distant warm pinprick lights of a hillside coastal town (Valdeviento) shimmer softly in the deep blue-black October night. Rich warm amber-vs-deep-night-blue contrast, clean open facing-seat composition ideal for two or three seated actors, 35mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_07A_torre_albarada_dia.png` (`@loc_torre_albarada_dia`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic establishing location photograph, completely empty historic ruins with no people, contemporary European-Hispanic cinema style, NO borders, NO letterboxing, NO blurred bars top or bottom. Atmospheric medieval castle ruins of Torre Albarada perched high on an ocean cliff in the first week of October: weathered bone-colored ancient stone courtyard (patio de armas), a half-collapsed main stone watchtower, a graceful crumbling chapel stone arch, worn stone staircase and fallen carved stone capital surrounded by fiery autumn oak trees blazing in golden-yellow and burnt-copper foliage, golden leaves swirling through the wind against a moody silver-gray coastal sky and lead-gray ocean visible through empty stone window frames. Open stone courtyard foreground ready for actors, crisp overcast-copper autumn daylight, 35mm cinema lens, rich authentic stone textures, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_07B_torre_albarada_atardecer.png` (`@loc_torre_albarada_atardecer`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic establishing location photograph, completely empty castle rampart with no people, contemporary romantic cinema look, NO borders, NO letterboxing, NO blurred bars top or bottom. High north stone rampart wall of medieval castle ruins (Torre Albarada) overlooking the vast open ocean at dramatic October sunset: the setting sun sinking into the choppy sea through torn dramatic storm-rimmed clouds, igniting the entire coastline, weathered bone-colored stone parapet, and swirling autumn oak leaves in a fierce glowing ember-orange and deep amber-gold light. Open stone walkway along the rampart edge in the foreground for a solitary reflective actor, breathtaking natural sunset backlight with realistic lens warmth, 35mm cinema lens, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_08A_estacion_albarada_tarde.png` (`@loc_estacion_albarada_tarde`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic establishing location photograph, completely empty small rural railway station with no people, contemporary cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. Small picturesque coastal-forest railway station of Torre Albarada at late autumn dusk (6:15 PM): modest weathered wooden-roofed platform beside steel tracks and an ascending path of copper-gold autumn oak trees, a classic vintage circular station wall clock, a weathered metal station name sign slightly trembling in the wind, and three worn peeling-paint wooden platform benches facing the tracks. Soft poetic blue-and-amber late twilight light fading across the sky, golden oak leaves drifting across the damp stone platform, clean open central wooden bench foreground ready for two seated actors, 35mm cinema lens, shallow depth of field, photorealistic, natural realistic scene with no camera equipment visible.
```

#### `LOC_08B_estacion_albarada_noche.png` (`@loc_estacion_albarada_noche`)
```text
Full-bleed edge-to-edge native vertical 9:16 cinematic establishing location photograph, completely empty small railway station at night with no people, contemporary romantic-comedy cinema realism, NO borders, NO letterboxing, NO blurred bars top or bottom. The exact same small coastal-forest railway station of Torre Albarada after nightfall (7:15–8:15 PM): modest covered wooden platform, classic circular station clock, small glowing wooden ticket window booth on one side, steel tracks disappearing into darkness, and three weathered peeling-paint wooden benches bathed in pools of warm golden-amber light from vintage overhead platform streetlamps contrasting vividly against a deep velvety indigo-blue autumn night sky and dark swaying oak silhouettes. Clear open foreground showing the wooden benches illuminated warmly for actors, 35mm cinema lens, cinematic night contrast, photorealistic, natural realistic scene with no camera equipment visible.
```

---

## 5. Props y Elementos Visuales Clave (Continuidad de Trama)

No requieren `@ref` propio (para conservar todas las ranuras de Google Flow bajo `<= 4`), pero deben describirse SIEMPRE con las **mismas palabras exactas en inglés** cada vez que aparezcan en un prompt:

| # | Prop / Símbolo | Capítulos | Función Dramática | Descripción Visual Canónica (Inglés para Prompts) |
| :-: | :--- | :---: | :--- | :--- |
| **1** | **Lista en vitrina + Toga prestada** | Cap 01 | Derrota administrativa silenciosa por un voto. | `printed official results list behind a glass university notice board` / `slightly oversized borrowed black academic law gown` |
| **2** | **Pelota de fútbol desinflada en plástico** | Cap 04 | Duelo silencioso por Tomás (cero melodrama gráfico). | `a deflated vintage leather soccer ball carefully wrapped in clear protective plastic resting on the top shelf of a wooden bedroom wardrobe` |
| **3** | **Sopa espesa de Leonor + Membrillos** | Caps 04–05, 14 | Calor hogareño de Valdeviento y puente cultural con el ranking de Maite. | `steaming bowls of thick homemade golden autumn vegetable soup on a warm wooden table` / `late-season golden quince fruits on a coastal garden tree` |
| **4** | **Cámara profesional negra de Elisa** | Caps 06–11 | Extensión de su mirada arquitectónica; objeto-firma que delata su identidad en el Cap 16. | `a classic black DSLR photography camera hanging on a black neck strap held calmly with both hands` *(NUNCA usar palabras de rodaje ni equipamiento externo)* |
| **5** | **Reloj antiguo y cartel de lata vibrando** | Caps 08–14 | Marca el atraso de las 6:45 → 6:50, la espera hasta las 8:15 y el pulso del viento. | `vintage circular railway station wall clock` + `weathered metal station name sign rattling gently in the autumn breeze` |
| **6** | **Gorras iguales, banderines y bastones** | Caps 10, 11, 15 | Firma visual cómica de la avalancha educada de excursionistas (paralelismo 6:45 vs. 8:15). | `soft-focus background weekend hikers wearing matching bright caps, carrying small tour agency pennants and walking poles` |
| **7** | **Venda blanca limpia + Bota ortopédica gris** | Caps 11–16 | Detonante del duelo verbal y prueba viviente de la escalera de tres peldaños. | `a neat clean white elastic bandage wrapped from ankle to below knee fitted into a clean gray orthopedic walking boot on her right leg` |
| **8** | **Manga del abrigo azul marino de Julián** | Cap 15 | Punto exacto del rescate heroico-cómico de Maite antes de cerrar las puertas. | `Maite gripping the sleeve of Julian's dark navy wool overcoat with a lively energetic pull guiding him safely inside the train doorway` |
| **9** | **Viento de octubre y hojas de roble en espiral** | Caps 04–16 | Leitmotiv poético que une a Germán, Elisa, Maite y el cierre de T1. | `swirling golden-yellow and copper autumn oak leaves lifted by the persistent coastal October breeze` |

---

## 6. Matriz Anti-Clonación Facial de Google Flow (`Omni 1.2 Flash`)

### 6.1 Regla Inquebrantable de Presupuesto de Referencias (`<= 4 @refs` POR TOMA)

> **TECHO ABSOLUTO DEL ESTUDIO:** Cada clip de Google Flow (`Omni 1.2 Flash 360p 9:16`) puede cargar **MÁXIMO 4 `@refs` totales**:  
> **`Máximo 3 personajes (@ref_) + 1 locación (@loc_) <= 4 @refs`**.  
> - **PROHIBIDO** cargar 5 o más referencias en un mismo clip.  
> - **PROHIBIDO** cargar un personaje que no aparezca físicamente en el encuadre de ese clip.  
> - **PROHIBIDO** mezclar **`@ref_elisa`** y **`@ref_maite`** en el mismo clip (en la novela nunca comparten plano; separarlas garantiza `0 %` contaminación facial).

### 6.2 Tabla Maestra por Tipo de Encuadre (`<= 4/4`)

| Tipo de Toma | Ranura 1 (Izq.) | Ranura 2 (Centro/Der.) | Ranura 3 (Der.) | Ranura 4 (Fondo) | Total `@refs` | Seguridad Anti-Clonación |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **A. Solitario / Evocación / POV** | `@ref_personaA` | `@loc_escenario` | *(Vacía)* | *(Vacía)* | **2 / 4** | **Máxima (100 %)** |
| **B. Dúo / Diálogo 1 a 1** *(~60 % de la serie)* | `@ref_personaA` (Izq.) | `@ref_personaB` (Der.) | `@loc_escenario` | *(Vacía)* | **3 / 4** | **Óptima (98 %+)** |
| **C. Trío Familiar / Estación** *(~35 % de la serie)* | `@ref_personaA` (Izq.) | `@ref_personaB` (Centro) | `@ref_personaC` (Der.) | `@loc_escenario` | **4 / 4** | **Muy Alta** *(hablan de 2 en 2)* |
| **D. Escena con 4+ Personas o Multitud** *(~5 %)* | **FRACCIONAR EN PLANO / CONTRAPLANO** (`<= 3 @ref_ + 1 @loc_`) y dejar extras sin `@ref` totalmente desenfocados o de espaldas. | — | — | — | **<= 4 / 4** | **Muy Alta (0 clonaciones)** |

---

### 6.3 Cómo Resolver las 4 Escenas Grupales Críticas Sin Romper `<= 4 @refs`

1. **Cap 01 — Final del Concurso Jurídico (Julián + jurado + rival):**
   - Cargar SOLO **`@ref_julian` + `@loc_facultad`** (`2 @refs`).
   - El jurado y el rival se describen exclusivamente como `softly blurred background silhouettes of academic judges and a distant competitor out of focus` (cero rostros nítidos de extras → `"Strictly 1 distinct main person in crisp focus"` o `"Strictly 1 distinct person in frame"` en planos individuales de Julián).
2. **Cap 06 & Cap 07 — Patio de Armas de Torre Albarada (Julián + Germán + Leonor observando a Elisa a 30 metros):**
   - **NUNCA** juntar los 4 personajes en un solo clip (`5 @refs` prohibido).
   - **Plano A (Observadores):** `@ref_julian` + `@ref_german` + `@ref_leonor` + `@loc_torre_albarada_dia` (**4/4**, `"Strictly 3 distinct people in frame"`). Julián mira fuera de cuadro; Germán le suelta la broma socarrona.
   - **Plano B (Contraplano subjetivo de Elisa):** `@ref_elisa` + `@loc_torre_albarada_dia` (**2/4**, `"Strictly 1 distinct person in frame"`). Elisa inmóvil junto al arco de la capilla fotografiando la torre; máxima nitidez de su rostro, abrigo arena y cámara DSLR.
3. **Cap 10 & Cap 11 — Avalancha de Excursionistas en el Tren de las 6:45 (Julián + Elisa + multitudes):**
   - Cargar SOLO **`@ref_julian` + `@ref_elisa` + `@loc_estacion_albarada_tarde`** (**3/4**).
   - En los clips de despedida tras el vidrio (Cap 11): plano de `@ref_elisa` tras el vidrio iluminado (**2/4**) cortando a plano de `@ref_julian` solo en el andén (**2/4**).
   - Los excursionistas se muestran únicamente como `soft-focus passing backs and shoulders of weekend hikers wearing matching caps and carrying small tour flags moving past the foreground edge`, manteniendo el conteo nítido controlado.
4. **Cap 11 & Cap 15 — Segundo Aluvión de las 8:15 (Julián + Maite + Amanda + excursionistas):**
   - Cargar **`@ref_julian` + `@ref_maite` + `@ref_amanda` + `@loc_estacion_albarada_noche`** (**4/4**, `"Strictly 3 distinct people in frame"` cuando el foco está limpio en el trío; o fragmentar el tirón heroico de la manga en el umbral de la puerta a **3/4**: `@ref_julian` + `@ref_maite` + `@loc_tranvia_noche` con `"Strictly 2 distinct people in frame"` para máxima precisión física de la mano agarrando la manga azul marino!).

---

### 6.4 Mapa de Ranuras Canónicas para los 16 Capítulos de Temporada 1

| Cap | Título | Escenas / Combinaciones Exactas de `@refs` Permitidas | Uso Máx. | Control Anti-Clonación |
| :---: | :--- | :--- | :---: | :--- |
| **01** | Por Un Solo Voto | `@ref_julian` + `@loc_facultad` (`2/4`) · Cierre casa: `@ref_julian` + `@ref_padre` + `@loc_casa_capital` (`3/4`) | **3 / 4** | Jurado/rival solo siluetas desenfocadas |
| **02** | La Mesa del Silencio | Cena: `@ref_julian` + `@ref_padre` + `@ref_madre` + `@loc_casa_capital` (`4/4`) · Cuarto: `@ref_julian` + `@loc_casa_capital` (`2/4`) | **4 / 4** | Azul marino vs. gris carbón (gafas) vs. malva |
| **03** | La Casa Callada | Llamada paralela: `@ref_julian` + `@loc_casa_capital` (`2/4`) alternado con `@ref_german` + `@loc_casa_tios_int` (`2/4`) · Tren: `@ref_julian` + `@loc_tren_largo` (`2/4`) | **2 / 4** | Corte paralelo telefónico ultra nítido |
| **04** | Donde el Viento Manda | Tren: `@ref_julian` + `@loc_tren_largo` (`2/4`) · Andén/Calle: `@ref_julian` + `@ref_german` + `@ref_leonor` + `@loc_anden_valdeviento` / `@loc_casa_tios_ext` (`4/4`) · Armario: `@ref_julian` + `@loc_casa_tios_int` (`2/4`) | **4 / 4** | Azul marino + pardo (bigote) + verde salvia (pañuelo) |
| **05** | Lo Que el Viento Te Quita | Cena/Desayuno: `@ref_julian` + `@ref_german` + `@ref_leonor` + `@loc_casa_tios_int` (`4/4`) · Insomnio: `@ref_julian` + `@loc_casa_tios_int` (`2/4`) | **4 / 4** | Julián sin abrigo (suéter gris piedra) en interior |
| **06** | La Ruina Más Hermosa | Tranvía/Ruinas: `@ref_julian` + `@ref_german` + `@ref_leonor` + `@loc_tranvia_dia` / `@loc_torre_albarada_dia` (`4/4`) · Aparición final: `@ref_elisa` + `@loc_torre_albarada_dia` (`2/4`) | **4 / 4** | **Corte separado** para presentar a Elisa sola (`2/4`) |
| **07** | La Quietud en el Viento | Trío/Jaqueca: `@ref_julian` + `@ref_german` + `@ref_leonor` + `@loc_torre_albarada_dia` (`4/4`) · Observación Elisa: `@ref_elisa` + `@loc_torre_albarada_dia` (`2/4`) | **4 / 4** | Nunca juntar 4 personajes en cuadro |
| **08** | El Atardecer y el Andén | Muralla: `@ref_julian` + `@loc_torre_albarada_atardecer` (`2/4`) · Estación: `@ref_julian` + `@ref_elisa` + `@loc_estacion_albarada_tarde` (`3/4`) | **3 / 4** | Contraste oro-arena de Elisa vs. marino de Julián |
| **09** | La Piedra Dice la Verdad | Banca estación: `@ref_julian` + `@ref_elisa` + `@loc_estacion_albarada_tarde` (`3/4`) | **3 / 4** | Todo el capítulo en 3/4 = fidelidad facial máxima |
| **10** | Tres Peldaños y un Tren | Banca/Embarque 6:45: `@ref_julian` + `@ref_elisa` + `@loc_estacion_albarada_tarde` (`3/4`) | **3 / 4** | Excursionistas solo espaldas/gorras desenfocadas |
| **11** | La Despedida Tras el Vidrio | Elisa vidrio: `@ref_elisa` + `@loc_tranvia_noche` (`2/4`) · Ventanilla: `@ref_julian` + `@ref_empleado` + `@loc_estacion_albarada_noche` (`3/4`) · Final: `@ref_maite` + `@ref_amanda` + `@loc_estacion_albarada_noche` (`3/4`) | **3 / 4** | Transición limpia de Acto II a Acto III (`@ref_elisa` y `@ref_maite` jamás juntas) |
| **12** | El Que Mira Vendas Ajenas | Estación noche: `@ref_julian` + `@ref_maite` + `@ref_amanda` + `@loc_estacion_albarada_noche` (`4/4`) · Planos duelo 1v1: `@ref_julian` + `@ref_maite` + `@loc_estacion_albarada_noche` (`3/4`) | **4 / 4** | Marino + Mostaza/Gorro + Granate = cero choque |
| **13** | Gremio de Alto Riesgo | Estación noche: `@ref_julian` + `@ref_maite` + `@ref_amanda` + `@loc_estacion_albarada_noche` (`4/4`) | **4 / 4** | En chiste «lesión laboral» priorizar tono juguetón 3/4 o 4/4 |
| **14** | Dos Casas en el Mismo Terreno | Estación noche: `@ref_julian` + `@ref_maite` + `@ref_amanda` + `@loc_estacion_albarada_noche` (`4/4`) · Dúo charla: `@ref_julian` + `@ref_maite` + `@loc_estacion_albarada_noche` (`3/4`) | **4 / 4** | Reflejar energía cinética de Maite sin exagerar |
| **15** | Jurisprudencia de Andén | Dique andén: `@ref_julian` + `@ref_maite` + `@ref_amanda` + `@loc_estacion_albarada_noche` (`4/4`) · Tirón manga / Entrada vagón: `@ref_julian` + `@ref_maite` + `@loc_tranvia_noche` (`3/4`) | **4 / 4** | Separar rescate de la manga a `3/4` para precisión física |
| **16** | El Tren Correcto *(Final T1)* | Cuatro asientos vagón noche: `@ref_julian` + `@ref_maite` + `@ref_amanda` + `@loc_tranvia_noche` (`4/4`) · Primeros planos epifanía final: `@ref_julian` + `@ref_maite` + `@loc_tranvia_noche` (`3/4`) | **4 / 4** | Amanda dormida junto a ventanilla; foco cálido en Julián y Maite |

---

### 6.5 Protocolo Obligatorio de Redacción de Prompts (`Omni 1.2 Flash`)
Para mantener `0` intercambios faciales, `0` cruces de voz y `0` bloqueos de política:
1. **Apertura Full-Bleed Obligatoria:** Todo prompt de clip inicia con `Full-bleed edge-to-edge native vertical 9:16..., NO borders, NO letterboxing, NO blurred bars top or bottom`.
2. **Conteo Exacto de Personas:** Incluir explícitamente `"Strictly N distinct people in frame"` coincidiendo con el número de `@ref_` de personajes cargados (`1`, `2` o `3`).
3. **Anclaje Triple (Posición + Nombre `@ref` + Prenda/Color):**
   - *Correcto:* `On the left, Julian Vera (@ref_julian, dark navy overcoat, heather-gray sweater) leans forward; on the right, Maite (@ref_maite, 19-year-old young adult woman, mustard-ochre parka, dark teal knit beanie, gray orthopedic walking boot) gestures playfully.`
4. **Orden de Carga = Orden Espacial:** Subir los `@ref_` en Google Flow de izquierda a derecha según su posición en pantalla y la `@loc_` siempre en la última ranura.
5. **Diálogos Sin Comillas y Cero Equipamiento:** Escribir los diálogos en español **sin comillas** dentro del prompt, con tono/acento indicado, y prohibir absolutamente mencionar soportes de cámara o equipo de rodaje (usar siempre `smooth static framing, natural realistic scene with no equipment visible`).
6. **Rescate Rápido ante *Face-Swap* o *Voice-Swap*:** Si un clip de `4/4` confunde voces o gestos, **no gastar créditos repitiendo igual**: bajar el clip a un plano-contraplano limpio de `3/4` o `2/4` y unirlo por corte en FilmCraft.

---

> **Estado de Certificación Visual:** Biblia cerrada y verificada (`9 @ref_` personajes + `12 @loc_` locaciones + `9` props canónicos + matriz estricta `<= 4 @refs` para los 16 capítulos de Temporada 1). Lista para producción directa en Google Flow (`Omni 1.2 Flash`) y auditoría de `@verificador`.
