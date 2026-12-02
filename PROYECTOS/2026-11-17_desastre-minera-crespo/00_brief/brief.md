# Brief — Desastre Ambiental de Minera Crespo (Caso Río Yurac Cancha)

- **Fecha:** 2026-11-17
- **Slug:** `desastre-minera-crespo`
- **Formato:** `cuadrado_1080` (`1080x1080`, aspecto `1:1`, `30 FPS`, audio `48000 Hz` estéreo)
- **Duración exacta:** `427.897` segundos (`427.90s` / `12,837` frames @ `30 FPS` / `20,539,072` muestras @ `48,000 Hz`)
- **Tema:** Investigación documental ilustrada sobre el colapso de la poza de cianuración de Compañía Minera Crespo S.A.C. en el río Yurac Cancha (febrero de 2025), la destrucción de glaciares rocosos subterráneos, la contaminación con cadmio y plomo por encima de la Categoría 3, las obras ilegales detectadas por drones del OEFA (+30% y planta 20x más grande), los cargos penales contra directivos y la parálisis burocrática del Estado peruano.
- **Objetivo:** Denunciar con rigor documental, alto impacto visual y lectura ágil en feed móvil de Facebook 1:1 la tragedia socioambiental y la impunidad burocrática, protegiendo la claridad narrativa mediante ilustración minimalista expresiva (CERO video original fuente).
- **Público:** Audiencia de Facebook (Perú y Latinoamérica), comunidades andinas, defensores del agua, ciudadanía crítica.
- **Tono:** Grave, empático con las familias andinas, indignado con la impunidad empresarial y estatal, documental y reflexivo al cierre.

---

## Identidad Visual Yawarmayu & Reglas de Composición 1:1

- **Marca:** Programa Cultural Yawarmayu — *Cultura Viva*
- **Paleta oficial:**
  - `#F7E017` — **Amarillo Sol** (enfasis de datos críticos, portadas de sección, insignia Yawarmayu)
  - `#7C0A02` — **Rojo Carmesí** (alerta tóxica, denuncias penales, tipografía de sello, cajas de impacto)
  - `#120303` — **Negro Carbón** (fondos dramáticos de alto contraste, siluetas, cajas de subtítulos)
  - `#FFFDF5` — **Blanco Hueso** (lectura limpia de subtítulos base y contraste editorial)
- **Tipografía:** `Bebas Neue` / `Anton` (titulares, cifras y rótulos de alto impacto) + `Montserrat` / `Plus Jakarta Sans` (subtítulos móviles y fichas técnicas).
- **Zonas Seguras Facebook 1:1 (`1080x1080`):**
  - **Franja Superior (`y: 0..115`):** Barra de progreso de capítulo + badge compacto y logo Yawarmayu (`logo_yawarmayu_badge.png` / `logo_yawarmayu.jpg`) en esquina superior derecha.
  - **Escenario Ilustrativo Central (`y: 120..730`):** Personajes minimalistas dibujados con expresión clara y centrada, tarjetas de datos duros y diagramas sin saturación.
  - **Tercio Inferior Limpio (`y: 740..1040`):** Área reservada con fondo limpio/oscuro de alto contraste para subtítulos gigantes palabra por palabra (`subtitulos.srt`, máximo 5-7 palabras por bloque, palabras graves en MAYÚSCULAS).

---

## Fuentes y Licencias

- **Audio principal (`A1`):** Extraído exclusivamente de `C:\Users\marx_\Downloads\Desastre_Minera_Crespo.mp4` (`-vn`, PROHIBIDO usar el flujo visual original en `V1` o cualquier otra pista) y procesado con SoundCraft CLI a `48,000 Hz` 24-bit estéreo en `01_fuentes/audio/locucion_48k.wav` (copia MP3 en `remotion-studio-free/public/audio/desastre-minera-crespo.mp3`).
- **Subtítulos (`C1`):** `01_fuentes/audio/subtitulos.srt` (252 bloques sincronizados al milisegundo sobre marcas reales de palabra y detección de silencios, máx. 7 palabras por bloque).
- **Banda sonora emocional (`A2`):** `01_fuentes/musica/banda_sonora_emocional_48k.wav` (`48,000 Hz` 24-bit estéreo, `427.897s` exactos con envelope ducking automático guiado por `locucion_48k.wav`). Combina síntesis dramática (drones subgraves de tensión, quena melancólica, cuerdas fúnebres/esperanzadoras, ostinato de indignación) y activos libres verificados en `RECURSOS_COMPARTIDOS/LICENSES.json`:
  - `Ambient_Documentary_Pad.mp3`, `Acoustic_Warmth_Minimal.mp3`, `riser_tension_3s.wav`, `impact_bass_hit.wav`, `whoosh_cinematic.wav` (**MIT**, FilmCraft/EditorVideo).
  - `pututu_llamada_ceremonial_inca.wav`, `wakawaqra_eco_andino_montana.wav`, `tinya_bombo_andino_tradicional.wav`, `charango_rasgueo_cuerdas.wav` (**CC0-1.0**, Dominio Público / Grabaciones de Campo Cusco-Chumbivilcas).
  - *Nota legal:* Cero uso de la carpeta `memes_y_virales/`.
- **Marca / Gráficos base:** `01_fuentes/graficos/logo_yawarmayu.jpg` (y `remotion-studio-free/public/images/yawarmayu-logo.jpg`).

---

## Tabla de 12 Escenas / Beats (0.00s — 427.90s)

| # | start_sec | end_sec | Dur (s) | Título de Escena | Tema y Contenido Clave | Personaje Dibujado Sugerido | Nivel Emocional | Diseño Sonoro (`A2`) |
| :-: | :-: | :-: | :-: | :--- | :--- | :--- | :--- | :--- |
| **01** | `0.00` | `25.58` | `25.58` | **El Amanecer Envenenado del Río Yurac Cancha** | Hook visceral: despertar con el río cubierto de lodo tóxico tras el colapso de la poza de cianuro de Minera Crespo (febrero 2025); muerte de truchas, ranas, ovejas y alpacas. | Pastora andina y comunero sorprendidos al amanecer ante el río teñido de lodo cianurado junto a alpacas y truchas en peligro. | **8/10 — Impacto / Alarma** | Pututu ceremonial andino + impacto grave + dron sombrío en Re menor. |
| **02** | `25.58` | `58.55` | `32.97` | **Familias sin Sustento y Evidencia Fiscal** | No fue un "accidente industrial": familias pierden su sustento de la noche a la mañana. Presentación de la investigación basada 100% en expedientes fiscales y falla del Estado peruano. | Familia andina protegiendo su ganado frente a un expediente fiscal sellado y mapa de la cuenca. | **7/10 — Indignación / Rigor Investigativo** | Cuerdas graves melancólicas + charango sutil + riser de transición al cierre. |
| **03** | `58.55` | `85.20` | `26.65` | **Sección 1: Acta Fiscal del Colapso de Cianuro** | Verificación oficial de la Fiscalía: la poza de cianuración colapsó y el lodo tóxico llegó a los afluentes de agua, sepultando los pastos naturales bajo barro contaminado. | Fiscal ambiental con expediente oficial y sello rojo verificando el desborde de la poza sobre el valle. | **8/10 — Denuncia Documental** | Golpe subgrave en pausa + dron químico oscuro (tensión de cianuro). |
| **04** | `85.20` | `112.27` | `27.07` | **Saldo Ecológico: Bofedales y Vida Erradicada** | Saldo de terror: truchas y ranas erradicadas, ovejas y alpacas envenenadas, bofedales altoandinos supersensibles alterados y un costo incalculable para la vida local. | Comunero arrodillado junto a peces sin vida, pastos sepultados y bofedales andinos agrietados. | **9/10 — Duelo / Melancolía Profunda** | Quena andina melancólica con eco de montaña + cuerdas elegíacas en Re menor. |
| **05** | `112.27` | `159.30` | `47.03` | **Sección 2: Los Responsables Penales (Omisión)** | Detrás de la máquina hay responsables con nombre: investigación penal contra Edgardo Daniel Orderique Luperdi (gerente general) y Luis Alberto Espinosa Eslava (medio ambiente) por omisión. | Dos ejecutivos corporativos frente a la balanza de la justicia, mazo penal y silueta de rejas por delito ambiental. | **9/10 — Acusación / Pulso Penal** | Pulso rítmico urgente (104 BPM) + tinya andina como latido de denuncia. |
| **06** | `159.30` | `212.06` | `52.76` | **Sección 3: Glaciares Rocosos Subterráneos Destruidos** | Irreemplazables bloques milenarios de hielo sólido bajo tierra ("seguro hídrico" de las montañas) fueron aplastados con maquinaria pesada en zonas ya identificadas por el INAIGEM. | Excavadora amarilla rompiendo capas subterráneas de hielo glaciar azulado bajo la cordillera y laguna. | **9.5/10 — Tragedia Irreversible / Rabia** | Wakawaqra de montaña + dron glacial cristalino + quena solitaria en lamento. |
| **07** | `212.06` | `244.06` | `32.00` | **Sección 4: Cronología del Abandono (14 Feb – 4 Mar)** | Rapidez destructiva vs. lentitud estatal: 14 feb deslizamiento de lodo, 16 feb poza colapsada, 25 feb inspección policial tardía, recién el 4 mar análisis de metales pesados. | Reloj de arena burocrático enfrentado a línea de fechas críticas (14F, 16F, 25F, 4M) sobre el valle contaminado. | **8/10 — Urgencia / Frustración** | Whoosh cinemático + ostinato acelerado (112 BPM) marcando el paso del tiempo. |
| **08** | `244.06` | `266.22` | `22.16` | **Cadmio, Plomo y Colapso de Categoría 3** | Resultados devastadores del 4 de marzo: cadmio y plomo volaron los límites de la Categoría 3 (agua para riego y bebida animal). El agua que daba vida se volvió puro veneno. | Matraz y gota de agua ácida rojo-carmesi con símbolos `Cd` / `Pb` y alerta de Categoría 3 rebasada. | **9.5/10 — Alarma Química / Terror** | Impacto subgrave + dron disonante de alta tensión química + riser al final. |
| **09** | `266.22` | `309.24` | `43.02` | **Planta 20x Ilegal y Drones del OEFA (+30%)** | Planta de tratamiento aprobada de `59.7 m²` construida en `1,120 m²` (casi 20 veces más grande). Drones de julio 2025 revelaron 9 componentes mineros superando en más de +30% lo autorizado. | Dron topográfico proyectando haz amarillo sobre mega-planta minera ilegal marcando `+30%` y `20x`. | **9/10 — Indignación / Escándalo Técnico** | Pulso investigativo incisivo (116 BPM) + capa electrónica documental. |
| **10** | `309.24` | `350.57` | `41.33` | **Sección 5: Asambleas Ignoradas y Parálisis Estatal** | Anatomía del fracaso estatal: supervisiones del OEFA de 2024 trabadas años sin sanción; ANA aferrada a formalismos; comunidades suplicando en asambleas fueron ignoradas. | Asamblea comunal andina con brazos y carteles en alto frente a un muro de expedientes sellados que bloquea auxilio. | **9/10 — Impotencia / Reclamo Colectivo** | Pututu de convocatoria + tinya ritual grave + cuerdas densas de indignación. |
| **11** | `350.57` | `396.34` | `45.77` | **El Papeleo como Escudo de la Impunidad** | Ironía brutal: actas de agosto decían *"en etapa de análisis de resultados"* mientras el cianuro bajaba por el río. La burocracia estatal se volvió escudo de la impunidad minera. | Funcionario sellando montañas infinitas de papeles mientras un torrente de lodo cianurado desborda por debajo. | **10/10 — Clímax Crítico / Denuncia Moral** | Clímax orquestal con ostinato sostenido + cuerdas ascendentes hacia la pausa final. |
| **12** | `396.34` | `427.90` | `31.56` | **¿Quién Protege el Agua? Reflexión y Despedida** | Reflexión profunda: las garantías legales pierden sentido cuando el Estado es cómplice silencioso por inacción. Llamado ciudadano a cuestionar y despedida final bajo el horizonte andino. | Pastora y comunero contemplando la montaña andina y un hilo de agua viva que resiste bajo el sol amarillo de Yawarmayu. | **7/10 — Reflexión / Esperanza y Conciencia** | Transición luminosa a `Re mayor` con `Acoustic_Warmth_Minimal`, charango, quena esperanzadora y eco final de wakawaqra. |

---

## Guion

Imagínense despertar y encontrar su río cubierto de lodo tóxico. Fíjense en estas palabras: la poza de cianuro de la empresa Minera Crespo había colapsado en la madrugada, causando la muerte de truchas, ranas y otras especies, así como de ovejas y alpacas. Qué fuerte, ¿no? Esto no es un cuento. Es un testimonio real de febrero de 2025, un amanecer literal, donde el ecosistema de río Yurac Cancha amaneció envenenado.

No estamos hablando solo de un, entre comillas, accidente industrial. Estamos hablando de familias enteras perdiendo de la noche a la mañana su sustento, una herida gravísima para la comunidad. Exponiendo el desastre de Minera Crespo.

Bienvenidos a una nueva explicación. Hoy vamos a transformar toda esta tragedia visceral en hechos puros y duros. Nos vamos a basar 100% en expedientes fiscales, reportes y evidencia documental para entender qué pasó realmente, quién estaba a cargo y, lo más importante en este caso, cómo el Estado peruano falló rotundamente en su deber de prevenir este desastre.

Sección 1. Cianuro y muerte ecológica.

Para entender el tamaño de esta negligencia, tenemos que ver el impacto físico. Y ojo, no son rumores. Lo que vemos aquí es un documento oficial de la Fiscalía. Los mismos fiscales registraron en papel, como un hecho absolutamente verificado, que la poza de cianuración colapsó. El documento dice clarito que el lodo tóxico llegó a los afluentes de agua y sepultó por completo los pastos naturales bajo esa masa de barro.

Y fíjense en el saldo ecológico de todo esto porque es de terror. O sea, un desplazamiento masivo de lodo con cianuro directo al río; todo el pasto natural que comían los animales quedó completamente enterrado bajo este barro tóxico; la vida acuática local, como truchas y ranas, simplemente erradicada; ovejas y alpacas envenenadas. Y ni hablar de los bofedales, que son estos humedales súper sensibles en lo alto de los Andes, alterados por completo. Estamos hablando de un costo incalculable para la vida y el sustento de la zona.

Sección 2. Los responsables: Minera Crespo.

Pero a ver, detrás de cada máquina y cada poza mal hecha, hay personas tomando decisiones, ¿verdad? Las corporaciones no son fantasmas sin rostro. Y aquí está la prueba. Este es el sello oficial del Estado iniciando formalmente una investigación penal. La Fiscalía Especializada no acusó a una empresa abstracta, sino a los representantes específicos por el delito de contaminación ambiental.

Entonces, ¿quiénes tenían exactamente el deber de evitar esto? Según la Fiscalía, Edgardo Daniel Orderique Luperdi, quien asumió como gerente general el 13 de mayo de 2024, y Luis Alberto Espinosa Eslava, el gerente de medio ambiente desde el 15 de julio. A ellos se les acusa legalmente de omisión. Es decir, tenían todo el poder y la obligación de frenar esta catástrofe y simplemente no lo hicieron.

Sección 3. Glaciares ocultos destruidos.

Ahora, prepárense para esto, porque va más allá del cianuro. Se destruyó algo que literalmente no se puede reemplazar: glaciares rocosos subterráneos. Para que nos hagamos una idea, no son solo charquitos helados. Son bloques masivos, milenarios, de hielo sólido escondidos bajo la tierra y las rocas. Funcionan como esponjas gigantes, súper vitales, que almacenan y regulan el agua de todos los ríos y ecosistemas alrededor. Son básicamente el seguro de vida hídrico de las montañas.

Y aquí radica uno de los hallazgos que más rabia da en todo el reporte. Según las actas de la Fiscalía, la empresa metió maquinaria pesada enorme y destrozó directamente estas zonas, zonas donde el propio Instituto Nacional de Glaciares ya había identificado estas reservas subterráneas. O sea, modificaron físicamente el terreno, aplastaron los glaciares subterráneos y alteraron para siempre el flujo del agua. Todo esto sabiendo perfectamente lo increíblemente frágil que era el entorno.

Sección 4. Fechas clave del desastre.

Para entender cómo el Estado peruano falló tan estrepitosamente, miremos las fechas. Es de locos la rapidez de la destrucción comparada con la lentitud burocrática. El 14 de febrero ocurre un deslizamiento masivo de lodo tóxico. Dos días después, el 16, la comunidad se despierta y ve la poza de cianuro totalmente colapsada. Pasa más de una semana, recién el 25, para que la policía haga una inspección oficial. Y hasta el 4 de marzo —escuchen bien, 4 de marzo—, recién ahí el Estado se digna a hacer pruebas de metales pesados en el agua.

Y esos resultados del 4 de marzo son simplemente devastadores. Encontraron niveles de cadmio y plomo que volaban por los aires cualquier límite permitido. Superaron la famosa Categoría 3. Y ¿qué significa la Categoría 3? Pues es el estándar que mide si el agua es segura para regar vegetales o para que beban los animales. En resumen, el agua que daba vida ahora era puro veneno con metales pesados.

Pero la audacia de esta empresa iba a otro nivel. Miren esta diferencia entre lo que era legal y lo que realmente existía. La planta de tratamiento de agua que el Estado aprobó debía medir 59.7 metros cuadrados, redondeando 60 metros. Lo que descubrieron: 1,120 metros cuadrados. Construyeron una infraestructura casi 20 veces más grande del límite legal. Y ojo, se enteraron de esto recién meses después del derrame. Tuvieron que mandar drones especializados en julio de 2025 para mapear todo desde el cielo. Y ahí el OEFA descubre que 9 componentes mineros distintos superaban lo autorizado en más de un 30%. Armaron una mega operación minera ilegal a plena luz del día frente a las narices de un Estado que, por lo visto, no miraba.

Sección 5. ¿Cómo el Estado falló?

Y esto nos lleva al punto central de esta explicación. Si están aplastando glaciares y construyendo mega plantas ilegales, ¿dónde diablos estaban las autoridades? Esta es la anatomía del fracaso estatal. El OEFA hizo supervisiones en 2024 que literalmente se quedaron años trabadas en la fase de análisis de resultados. Cuando fue la emergencia en febrero, simplemente sumaron los reportes a la pila de trámites. Jamás dictaron una sanción firme para parar la mina. La Autoridad Nacional del Agua, aferrada a formalismos, se negó a proteger fuentes de agua súper vulnerables. Y lo más frustrante de todo: las comunidades llevaban semanas suplicando en asambleas que el Estado interviniera antes de que ocurriera la catástrofe. Y fueron ignoradas.

La ironía que quedó plasmada en este documento oficial es tremenda. Si leen la sección de las supervisiones de agosto, el trámite figura, y cito textualmente: "en etapa de análisis de resultados". Mientras los funcionarios evaluaban papeles en sus escritorios, el cianuro ya estaba bajando por el río. Es un ciclo eterno de burocracia que no sirvió para proteger ni una sola gota de agua.

Entonces, la gran conclusión que salta a la vista al revisar toda esta montaña de papeles y peritajes es súper clara: el papeleo interminable se convirtió en el escudo de la destrucción ambiental. Mientras el Estado peruano pasaba meses en una fase eterna de evaluaciones e instrucciones administrativas, Minera Crespo hacía lo que quería, aplastando glaciares y llenando pozas inestables que tenían que colapsar en algún momento. La burocracia estatal no fue una barrera de protección. En la práctica le dio cobertura a la impunidad.

Y esto nos deja con una reflexión bastante profunda. Si la destrucción de glaciares milenarios, el envenenamiento de los ríos y la muerte del sustento de toda una comunidad lo único que genera es un interminable análisis burocrático, entonces ¿quién está protegiendo realmente el medio ambiente? Las garantías legales pierden absolutamente todo el sentido cuando el Estado se vuelve un cómplice silencioso por pura inacción. Ojalá esto nos haga cuestionar cómo están funcionando las cosas allá afuera. Muchísimas gracias por acompañarnos en esta explicación y nos vemos en la próxima.
