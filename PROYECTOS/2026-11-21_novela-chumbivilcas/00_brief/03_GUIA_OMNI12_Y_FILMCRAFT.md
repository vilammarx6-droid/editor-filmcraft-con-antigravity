# Guía Técnica de Producción: Google Flow (Gemini Omni 1.2 Flash 360p) + Post-Producción en FilmCraft / EditorVideo

**Proyecto:** `2026-11-21_novela-chumbivilcas` (*Orgullo Qorilazo: La Herencia de Pampa Blanca*)  
**Formato de Entrega:** Micro-novela vertical `9:16` (`1080x1920`, `30 fps`, audio estéreo `48 kHz` EBU R128 `[-16.0, -13.0] LUFS`, True Peak `<= -1.0 dBTP`)  
**Volumen Total:** 2 horas (`120 minutos` = `7,200 s`) estructuradas en **80 capítulos de ~90 segundos**  
**Motor de Generación:** Google Flow — **Gemini Omni 1.2 Flash (`360p`)** (`1 crédito = 1 segundo`, clips personalizables de `1 s` a `15 s` en incrementos de `1 s`, hasta **6 imágenes de referencia**, multi-speaker con *lip-sync* nativo)  
**Motor de Montaje y Masterización:** Repositorio local `EditorVideo` (`HERRAMIENTAS\montar-proyecto.py` v1.2.0 + `FilmCraft CLI` + `remediar-audio.py` + `auditar-calidad.py` + `PhotoCraft CLI`)

---

## 1. Plan Financiero de Créditos (Estrategia Híbrida 360p)

### 1.1 Principio de Ahorro: Arquitectura Híbrida por Capítulo (90 s)

Si generáramos los `7,200 s` completos de la novela directamente en Omni 1.2 (`360p`), el costo base sería de **7,200 créditos** (y ~`8,280` créditos con 15% de reintentos = ~9 semanas).  
Con la **Estrategia Híbrida (Omni 1.2 + Puentes Gratuitos en FilmCraft)** reducimos el consumo efectivo por capítulo a **`70–75 créditos`** sin sacrificar ritmo ni retención:

| Bloque del Capítulo (`90 s`) | Motor | Duración típica | Costo (créditos) | Función narrativa y visual |
| :--- | :--- | :---: | :---: | :--- |
| **Cortinilla de Apertura + Placa Título** (`Color Matte` + `Essential Graphics` + *Wakawaqra*) | FilmCraft (`0 cr`) | `4.0–5.0 s` | **0** | Marca la serie, el número y título del capítulo en `1080p` nítido |
| **Escenas de Diálogo Multi-Speaker** (6–7 clips dinámicos de `8–12 s`; hasta `15 s` en clímax) | Omni 1.2 (`360p`) | `72–75 s` | **72–75** | Acción dramática, ida y vuelta rápido, comedia sutil y *cliffhanger* |
| **Puente de Locación / Freeze Dramático** (placa tipográfica + *Charango* o fotograma congelado) | FilmCraft (`0 cr`) | `2.0–4.0 s` | **0** | Respira el ritmo, ubica lugar/tiempo o congela el impacto del *cliffhanger* |
| **Cartela de Moraleja + Cierre / CTA** (`Color Matte` + `Essential Graphics` + *Tinya*) | FilmCraft (`0 cr`) | `8.0–10.0 s` | **0** | Entrega la moraleja explícita y retiene hacia el siguiente capítulo |
| **TOTAL POR CAPÍTULO** | **Híbrido** | **`90.0 s`** | **`72–75`** | **Ahorro de 15–18 créditos/capítulo (`1,200–1,440` créditos en 80 caps)** |

> **Regla de Oro de Duraciones Dinámicas:** En Google Flow no pagues por segundos muertos. Como Omni 1.2 permite elegir duración en incrementos de **1 segundo** (`1–15 s`), ajusta cada clip exactamente al conteo de palabras (`6 s`, `8 s`, `9 s`, `10 s`, `11 s`, `12 s` o `15 s`). Ahorrar `2 s` inútiles por clip en `6–7` clips equivale a `12–14 créditos` salvados por capítulo (`960–1,120 créditos` en toda la serie).

---

### 1.2 Presupuesto Exacto — Tanda Semana 1 (`830 créditos` disponibles hoy)

**Meta Semana 1:** Producir los **Capítulos 1 al 10** (`15 minutos` terminados, **70 clips totales a razón de 7 beats/capítulo**) gastando exactamente **`731 créditos`** (`<= 750 cr`) y manteniendo un colchón real de **`99 créditos`** (`11.9%` del presupuesto total de `830 cr`, equivalente a `13.5%` sobre la generación base) para reintentos quirúrgicos.

| Capítulo | Clips Omni 1.2 (7 beats reales por capítulo) | Segundos IA (= Créditos) | Puentes FilmCraft (`0 cr`) | Duración Final | Estado Presupuestal |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **Cap 01** | `10s + 12s + 10s + 12s + 10s + 12s + 8s` (7 clips) | **74 cr** | `16.0 s` | `90.0 s` | Piloto / *El Sombrero en la Puerta* |
| **Cap 02** | `8s + 12s + 10s + 12s + 10s + 12s + 8s` (7 clips) | **72 cr** | `18.0 s` | `90.0 s` | Continuidad directa Cap 1 |
| **Cap 03** | `10s + 12s + 8s + 12s + 10s + 12s + 9s` (7 clips) | **73 cr** | `17.0 s` | `90.0 s` | Ritmo estándar |
| **Cap 04** | `9s + 12s + 10s + 12s + 10s + 11s + 8s` (7 clips) | **72 cr** | `18.0 s` | `90.0 s` | Ritmo estándar |
| **Cap 05** | `10s + 12s + 11s + 12s + 10s + 12s + 8s` (7 clips) | **75 cr** | `15.0 s` | `90.0 s` | Mini-clímax mitad de tanda |
| **Cap 06** | `8s + 12s + 10s + 12s + 10s + 12s + 9s` (7 clips) | **73 cr** | `17.0 s` | `90.0 s` | Relevo quirúrgico desde Cap 5 |
| **Cap 07** | `10s + 11s + 10s + 12s + 10s + 11s + 8s` (7 clips) | **72 cr** | `18.0 s` | `90.0 s` | Ritmo estándar |
| **Cap 08** | `9s + 12s + 10s + 12s + 10s + 12s + 8s` (7 clips) | **73 cr** | `17.0 s` | `90.0 s` | Ritmo estándar |
| **Cap 09** | `10s + 12s + 10s + 12s + 10s + 10s + 8s` (7 clips) | **72 cr** | `18.0 s` | `90.0 s` | Preparación de cierre |
| **Cap 10** | `10s + 12s + 10s + 12s + 10s + 12s + 9s` (7 clips) | **75 cr** | `15.0 s` | `90.0 s` | Cliffhanger fin de semana 1 |
| **SUBTOTAL GENERACIÓN** | **70 clips Omni 1.2 (`360p`, 7 beats/cap)** | **`731 cr`** | **`169.0 s`** | **`900 s` (15 min)** | **Promedio: `73.1 cr/cap`** |
| **RESERVA REINTENTOS** | Retomas selectivas (`6–10 s`) o edición conversacional | **`99 cr`** | — | — | **11.9% de `830 cr` (`13.5%` s/ base)** |
| **TOTAL SEMANA 1** | **Caps 01–10 completos** | **`830 cr`** | — | **`15 min`** | **Saldo final previsto: `0–30 cr`** |

> **Regla de Control de Caja en Semana 1:** No gastes más de **`15 créditos` de reintento por cada bloque de 2 capítulos**. Si un capítulo llega a `82 cr` acumulados, cualquier imperfección menor se resuelve en FilmCraft (recorte `in`/`out` o inserto gráfico) en vez de regenerar.

---

### 1.3 Proyección Completa de 7 Semanas (80 Capítulos = 2 Horas Completas)

A partir de la Semana 2 el plan renueva **`1,000 créditos/semana`**. Con un promedio real de **`72.5–73.1 cr/cap`** + **12–13% de reserva de reintentos** (`~83 cr` efectivos asignados por capítulo), la novela de 2 horas se completa de forma segura en **7 semanas** (o **6 semanas y media** en escenario optimizado de `70 cr/cap` y `<= 8%` de reintentos):

| Semana | Créditos Disponibles | Rango de Capítulos | Caps / Sem | Acumulado Caps | Duración Acumulada | Generación Base (`~72.6 cr/cap`) | Reserva Reintentos | Hito de Producción |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Sem 1** | **830** *(hoy)* | Caps `01–10` | 10 | `10 / 80` | `15.0 min` | `731 cr` | `99 cr` *(11.9%)* | Piloto + Estreno Arco 1 |
| **Sem 2** | **1,000** | Caps `11–22` | 12 | `22 / 80` | `33.0 min` | `870 cr` | `130 cr` *(13.0%)* | Cierre Arco 1 (`Cap 16`) + Inicio Arco 2 |
| **Sem 3** | **1,000** | Caps `23–34` | 12 | `34 / 80` | `51.0 min` | `870 cr` | `130 cr` *(13.0%)* | Cierre Arco 2 (`Cap 32`) + Inicio Arco 3 |
| **Sem 4** | **1,000** | Caps `35–46` | 12 | `46 / 80` | `69.0 min` | `870 cr` | `130 cr` *(13.0%)* | Mitad de novela (`1 hora` superada) |
| **Sem 5** | **1,000** | Caps `47–58` | 12 | `58 / 80` | `87.0 min` | `870 cr` | `130 cr` *(13.0%)* | Cierre Arco 3 (`Cap 48`) + Arco 4 |
| **Sem 6** | **1,000** | Caps `59–70` | 12 | `70 / 80` | `105.0 min` | `870 cr` | `130 cr` *(13.0%)* | Cierre Arco 4 (`Cap 64`) + Inicio Arco 5 |
| **Sem 7** | **1,000** | Caps `71–80` | 10 | **`80 / 80`** | **`120.0 min` (2h)** | `730 cr` | `270 cr` *(cierre)* | **Gran Final + Tráiler (`~60 s`) + Retomas VIP** |
| **TOTAL** | **`6,830 cr`** | **80 capítulos** | **80** | **100%** | **`2 horas`** | **`5,811 cr`** | **`1,019 cr`** | **Novela completa + margen de pulido** |

> **Escenario Acelerado (6 Semanas):** Si a partir de la Semana 2 estabilizas los prompts con `<= 7%` de reintentos y `70 cr/cap` promedio (`~75 cr` reales/cap), puedes producir **13 capítulos/semana** en Semanas 2–5 (`10 + 52 = 62`) y cerrar los últimos **18 capítulos** entre Semana 6 (`13 caps`) y los primeros días de Semana 7 (`5 caps`).

---

## 2. Reglas de Oro para Prompts Multi-Speaker en Omni 1.2 (`9:16`, `360p`)

### 2.1 Gestión Estricta de las 6 Ranuras de Imágenes de Referencia

Gemini Omni 1.2 acepta hasta **6 imágenes de referencia** por generación, pero cargar ranuras innecesarias es la causa #1 de *face bleeding* (fusión de rostros, intercambio de sombreros/ponchos o voces asignadas al personaje equivocado).

**Regla Maestra:** **Carga ÚNICAMENTE los personajes que aparecen en cuadro en ESE clip + 1 imagen de la locación exacta.** Nunca subas el elenco completo si solo hablan 2 personas.

| Tipo de Toma | Ranura 1 | Ranura 2 | Ranura 3 | Ranura 4 | Ranura 5 | Ranura 6 | Ranuras usadas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Diálogo 1 a 1 (Estándar — 70% de la serie)** | Personaje A (frente) | Personaje B (frente) | Locación exacta | *(Vacía o utilería clave)* | *(Vacía)* | *(Vacía)* | **3–4 / 6** |
| **Trío / Discusión Familiar** | Personaje A | Personaje B | Personaje C | Locación exacta | *(Vacía)* | *(Vacía)* | **4 / 6** |
| **Mesa Familiar / Feria / Plaza (Máximo recomendado)** | Personaje A | Personaje B | Personaje C | Personaje D | Locación exacta | *(Vacía o Personaje E)* | **5–6 / 6** |
| **Plano de Reacción / Comedia Individual (`6–8 s`)** | Personaje A (frente) | Personaje A (perfil/gesto) | Locación exacta | *(Vacía)* | *(Vacía)* | *(Vacía)* | **3 / 6** |

**Buenas prácticas de anclaje en el prompt:**
1. **Identificación por vestuario y posición espacial:** Siempre vincula el nombre del personaje a su rasgo visual inmutable y a su lado del encuadre:
   - *Bien:* `A la izquierda, [Personaje A] (sombrero qorilazo oscuro, poncho rojo); a la derecha, [Personaje B] (chompa azul marino, trenza).`
   - *Mal:* `Dos personas discuten en la casa.`
2. **Una sola locación por clip:** No pidas cambios de escenario dentro de un mismo clip de `15 s`. Los cambios de locación se hacen por corte en FilmCraft.
3. **Resolución y limpieza de las imágenes de referencia:** Sube retratos en vertical (`9:16` o `3:4`), fondo neutro o iluminación pareja, rostro bien visible sin sombras duras, y el mismo vestuario de la biblia de personajes.

---

### 2.2 Presupuesto de Palabras por Duración (Diálogo Rápido sin Cortes de Lip-Sync)

En español peruano expresivo, el habla ágil oscila entre **2.2 y 2.7 palabras por segundo**. Si sobrepasas este techo, Omni 1.2 acelera artificialmente las voces, superpone hablantes o corta la última palabra al llegar al límite del clip.

| Duración del Clip | Costo | Presupuesto de Palabras | Réplicas sugeridas | Ritmo y Uso Narrativo Óptimo | Respiro obligatorio |
| :---: | :---: | :---: | :---: | :--- | :--- |
| **`6 s`** | `6 cr` | **`12–16 palabras`** | 1–2 réplicas cortas | Remate cómico, reacción seca, amenaza breve o corte de gancho | `0.4 s` inicio / `0.6 s` final |
| **`8 s`** | `8 cr` | **`18–22 palabras`** | 2–3 réplicas rápidas | Pregunta punzante + respuesta cortante o *cliffhanger* seco | `0.5 s` inicio / `0.7 s` final |
| **`9 s`** | `9 cr` | **`20–25 palabras`** | 2–3 réplicas ágiles | Giro breve de diálogo o cierre de capítulo con réplica final | `0.5 s` inicio / `0.7 s` final |
| **`10 s`** | `10 cr` | **`24–28 palabras`** | 2–3 réplicas tensas | Discusión rápida con giro o interrupción | `0.5 s` inicio / `0.7 s` final |
| **`11 s`** | `11 cr` | **`26–31 palabras`** | 3–4 réplicas tensas | Escalada de conflicto o réplica cómica seguida de corte serio | `0.5 s` inicio / `0.8 s` final |
| **`12 s`** | `12 cr` | **`28–34 palabras`** | 3–4 réplicas ágiles | Debate familiar, negociación en feria o enredo costumbrista | `0.5 s` inicio / `0.8 s` final |
| **`15 s`** | `15 cr` | **`34–42 palabras`** | **3 a 5 réplicas ágiles** | Clímax de escena, confrontación grupal o revelación clave | `0.5 s` inicio / `0.8 s` final |

**Reglas de redacción para dicción impecable en Omni 1.2:**
- **Español peruano estándar, natural y claro:** Usa giros expresivos fáciles de pronunciar (*"¡No me digas eso!", "¿Y ahora qué hacemos?", "Con calma, pues", "No te pases"*). Evita vocablos quechuas complejos o abreviaturas; limita los términos locales a topónimos claros (`Chumbivilcas`, `Santo Tomás`, `qorilazo`).
- **Formato explícito de diálogo:** Marca quién habla, su tono y hacia quién mira para asegurar *lip-sync* exacto:
  ```text
  [0-4s] PERSONAJE A (molesto, mirando a la derecha): "¡Ese terreno no se vende ni loco!"
  [4-9s] PERSONAJE B (firme, levantando el documento): "Pues lee bien el papel, hermano. Ya no depende solo de tu orgullo."
  [9-15s] PERSONAJE A (bajando la voz, herido): "¿Me hiciste esto a mis espaldas? En esta casa la palabra valía más que la firma."
  ```
- **Regla del silencio limpio:** Añade siempre al final del prompt técnico: `Clean dialogue audio, subtle Andean wind ambience, no background music, natural lip-sync, end with 0.7 seconds of silent reaction hold.` (La música y los SFX los añadimos en `A2`/`A3` dentro de FilmCraft para mantener control absoluto de niveles y EBU R128).

---

### 2.3 Reglas de Cámara Vertical `9:16` y Zonas Seguras (TikTok / Reels / Shorts + `C1`)

Todo prompt debe proteger el encuadre contra los botones de las redes sociales y contra nuestra pista nativa de subtítulos `C1` (`anchor: "bottom"`, `margin: 0.22`).

```text
+------------------------------------------+  Y = 0 px (0%)
|         ZONA PROHIBIDA SUPERIOR          |  15% superior (0–288 px en 1080x1920)
|   (UI plataforma + badge de capítulo)    |  -> NO colocar ojos ni cabezas cortadas
+------------------------------------+-----+  Y = 288 px (15%)
|                                    |     |
|                                    | UI  |
|       ZONA SEGURA DE ACCIÓN        | DER |  15% derecho (918–1080 px)
|     (Rostros, gestos y miradas)    | 15% |  -> Botones Like / Comentario / Share
|        X: 60..918 px               |     |  -> Evitar rostros pegados al borde derecho
|        Y: 288..1498 px             |     |
|                                    |     |
+------------------------------------+-----+  Y = 1498 px (78%)
|         ZONA PROHIBIDA INFERIOR          |  22% inferior (1498–1920 px)
|   (Subtítulos C1 + descripción/audio)    |  -> NO colocar bocas ni objetos clave aquí
+------------------------------------------+  Y = 1920 px (100%)
```

**Reglas de fotografía optimizadas para `360p` (máxima nitidez percibida):**
1. **Prioriza planos cercanos:** Usa **Plano Medio (`Medium Shot`)**, **Plano Medio Corto (`Medium Close-Up`)** y **Primer Plano (`Close-Up`)** en el 85% de los clips. En `360p` (`360x640`), los rostros pequeños en planos generales abiertos pierden definición ocular y de labios; los planos medios cortos mantienen ojos, expresiones y *lip-sync* nítidos incluso tras escalar a `1080x1920`.
2. **Dos hablantes en vertical `9:16`:** Colócalos en diagonal cercana (*over-the-shoulder* o *tight two-shot* con ligera profundidad) o usa plano/contraplano cortado en FilmCraft. Nunca los separes a extremos opuestos del cuadro vertical.
3. **Iluminación y textura:** Pide siempre luz natural direccional de sierra andina (mañana despejada o *golden hour* en Santo Tomás), contraste moderado y fondo suavemente desenfocado (`shallow depth of field`). El bokeh natural oculta la menor resolución del fondo y concentra el detalle del codec en los rostros.
4. **Estabilidad de cámara:** Evita *whip pans* rápidos, *zooms* bruscos o multitudes corriendo; en `360p` generan macrobloques de compresión. Prefiere cámara en trípode o *handheld* muy suave (`gentle subtle handheld`).

---

### 2.4 Checklist Anti-Reintentos (Protección de Créditos)

#### A. Verificación obligatoria ANTES de pulsar *Generate*
- [ ] **Resolución:** `360p` confirmada (`1 crédito/segundo`).
- [ ] **Relación de aspecto:** `9:16` vertical confirmada.
- [ ] **Duración exacta:** ajustada al segundo necesario (`6–15 s`), sin segundos vacíos de sobra.
- [ ] **Referencias limpias:** solo los personajes que salen en ese clip + 1 locación (máx. 6 ranuras; ideal 3–4).
- [ ] **Conteo de palabras verificado:** dentro de la tabla de la sección 2.2.
- [ ] **Audio limpio:** prompt incluye `"no background music"` y español peruano claro sin palabras trabadas.

#### B. Escalera de Rescate ANTES de volver a gastar créditos en regenerar un clip fallido

| Nivel | Tipo de fallo en el clip generado | Solución recomendada | Costo |
| :---: | :--- | :--- | :---: |
| **Nivel 1** | Artefacto visual, parpadeo o gesto raro en el primer `0.5–1.5 s` o en el último `1–2 s` | **Recortar en FilmCraft** ajustando `in` y `out` en `edit-plan.json` (compensando `1–2 s` en la placa de cierre o puente). | **`0 cr`** |
| **Nivel 2** | El audio y *lip-sync* están bien, pero hay una mano deforme o glitch breve (`1–2 s`) en medio | **Cubrir en `V2` en FilmCraft** con un inserto gráfico (`essential_graphics`), un plano reacción reciclado de otro clip o un fotograma B-roll mientras `A1` mantiene intacto el diálogo. | **`0 cr`** |
| **Nivel 3** | Falló un detalle puntual (un sombrero mal puesto, un objeto extra, o solo la última frase) | Usar **edición conversacional** en Google Flow sobre el clip o generar únicamente un plano de inserción/reacción corto de **`6 s`** en vez de regenerar todo un clip de `15 s`. | **`6 cr` (ahorra `9 cr`)** |
| **Nivel 4** | *Lip-sync* desfasado grave, voz cruzada entre personajes o deformación facial severa durante todo el clip | **Regenerar el clip completo**, simplificando primero el prompt: reduce 1 personaje del cuadro o baja el diálogo en `4–6` palabras antes de reintentar. | **`6–15 cr`** |

---

## 3. Flujo de Ensamblaje en `EditorVideo` / `FilmCraft` (De `360p` a Master Profesional `1080x1920`)

### 3.1 Cómo Hacer que el `360p` Luzca Profesional en `1080x1920`

En pantallas de teléfono (ancho físico de ~6.5 cm), el cerebro evalúa la calidad de un video vertical principalmente por **tres anclas**: (1) nitidez cristalina de tipografías y subtítulos, (2) ausencia de bordes pixelados duros en el video, y (3) calidad del sonido (`48 kHz`, diálogo limpio, música y SFX bien mezclados).

Nuestro flujo combina las 3 capas:
1. **Pre-escalado limpio por lote con FFmpeg (recomendado antes de importar a FilmCraft):** Convierte los clips `360p` (`360x640`) a `1080x1920` a `30 fps` exactos usando interpolación **Lanczos** (`flags=lanczos`), un micro-enfoque suave (`unsharp=5:5:0.45:3:3:0.0`) que recupera contornos de ojos/ropa sin crear halos, grano fílmico ultra sutil (`noise=alls=3:allf=t`) que elimina el aspecto "plástico/borroso" del escalado, y estandariza el audio embebido a **`48,000 Hz` estéreo** (exigencia estricta de `auditar-calidad.py`).
2. **Viñeta cinemática y capas vectoriales nativas en `1080x1920`:** Al superponer en `V2` y `V3` las placas `Color Matte`, `Essential Graphics` (títulos de capítulo, ubicación y cartela de Moraleja) y subtítulos nativos `C1` renderizados a resolución `1080x1920` real, el espectador percibe un acabado de producción televisiva vertical.
3. **Mezcla multipista con identidad sonora de Chumbivilcas:** Diálogo Omni 1.2 en `A1` (`essential_sound: "dialogue"`), cama musical local en `A2` (`gain_db: -18.0`, `essential_sound: "music"`) y remates tradicionales de `RECURSOS_COMPARTIDOS\02_efectos_sonido\cultural_cusco_chumbivilcas\` (*Wakawaqra*, *Charango*, *Tinya*, *Espuelas Qorilazo*) en `A3` (`essential_sound: "sfx"`), finalizando con normalización 2-Pass EBU R128 (`-14.0 LUFS`, `-1.0 dBTP`).

#### Script PowerShell de Pre-Procesado por Lote (`360p` -> `1080x1920` + `48 kHz estéreo`)

Guarda tus descargas crudas de Google Flow en `01_fuentes\video\cap_01\raw_360p\` y ejecuta este comando desde PowerShell para dejar los clips listos en `01_fuentes\video\cap_01\`:

```powershell
$capDir = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo\PROYECTOS\2026-11-21_novela-chumbivilcas\01_fuentes\video\cap_01"
$rawDir = Join-Path $capDir "raw_360p"

Get-ChildItem -Path $rawDir -Filter "*.mp4" | ForEach-Object {
    $outFile = Join-Path $capDir $_.Name
    ffmpeg -y -i $_.FullName `
      -vf "scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920,unsharp=5:5:0.45:3:3:0.0,noise=alls=3:allf=t,fps=30,format=yuv420p" `
      -c:v libx264 -preset slow -crf 17 `
      -c:a aac -b:a 192k -ar 48000 -ac 2 `
      $outFile
}
```

> **Alternativa sin pre-escalado:** Si prefieres importar directamente los MP4 `360p` (`360x640`) sin pasar por FFmpeg, puedes colocarlos directo en `01_fuentes\video\cap_01\` y ajustar `motion.scale` en `edit-plan.json` (`300.0` si FilmCraft los coloca a tamaño de píxel nativo, o `100.0` si los auto-ajusta al lienzo — verifícalo siempre con `crear-collage-qa.py`). Aun así, **el pre-escalado con FFmpeg es superior** porque aplica `lanczos + unsharp + fps=30 + 48kHz estéreo` en segundos y evita cualquier desfase de framerate o frecuencia de muestreo en `auditar-calidad.py`.

---

### 3.2 Estructura de Carpetas por Capítulo (Convención Obligatoria)

> **Regla Crítica de `montar-proyecto.py`:** FilmCraft indexa los medios importados por **nombre de archivo base**. Por eso cada archivo debe llevar el prefijo del capítulo (`cap01_clip01_llegada.mp4`, nunca `clip01.mp4` genérico), garantizando unicidad a lo largo de los 80 capítulos.

```text
C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo\PROYECTOS\2026-11-21_novela-chumbivilcas\
├── 00_brief\
│   ├── brief.md
│   ├── 01_ARQUITECTURA_NOVELA_2H.md
│   ├── 02_BIBLIA_PERSONAJES_Y_REFERENCIAS_OMNI12.md
│   ├── 03_GUIA_OMNI12_Y_FILMCRAFT.md          <-- Esta guía
│   ├── guiones\
│   │   ├── CAP_01.md                          <-- Guiones + prompts Caps 01–05 (366 cr)
│   │   ├── ...
│   │   └── CAP_10.md                          <-- Guiones + prompts Caps 06–10 (365 cr)
│   ├── edit-plan_cap01.json                   <-- Un plan determinista por capítulo
│   ├── edit-plan_cap02.json
│   └── ... (hasta edit-plan_cap80.json)
├── 01_fuentes\
│   ├── video\
│   │   ├── cap_01\
│   │   │   ├── raw_360p\                      <-- Descargas originales de Google Flow
│   │   │   ├── cap01_clip01_llegada.mp4       <-- Pre-escalado 1080x1920 30fps 48kHz (10s)
│   │   │   ├── cap01_clip02_choque_frio.mp4   <-- (12s)
│   │   │   ├── cap01_clip03_duelo_abuelo.mp4  <-- (10s)
│   │   │   ├── cap01_clip04_comedia_lucas.mp4 <-- (12s)
│   │   │   ├── cap01_clip05_sospecha.mp4      <-- (10s)
│   │   │   ├── cap01_clip06_estallido.mp4     <-- (12s)
│   │   │   └── cap01_clip07_cliffhanger.mp4   <-- (8s) -> Total Cap 01: 74s = 74 cr
│   │   ├── cap_02\
│   │   └── ...
│   ├── audio\
│   │   ├── cap_01\
│   │   │   └── cap01_subs.srt                 <-- Subtítulos en español para pista C1
│   │   └── ...
│   └── graficos\
│       ├── cap01_freeze_mateo.png             <-- Último frame de clip07 para freeze 2s (0 cr)
│       └── portada_cap01_hero.png             <-- Opcional para PhotoCraft
├── 02_filmcraft\
│   ├── novela-chumbivilcas-cap01_v01.fcproj   <-- Generado por montar-proyecto.py
│   └── edit-manifest.json
├── 03_exports\
│   ├── novela-chumbivilcas-cap01_v01_timeline.mp4
│   └── novela-chumbivilcas-cap01_v01_master.mp4   <-- Master final EBU R128 aprobado
└── 04_previews\
    ├── qa_01_frame.png
    ├── collage_qc.png
    └── thumb_cap01_9x16.png                   <-- Portada vertical PhotoCraft
```

---

### 3.3 Recursos Locales Disponibles en `RECURSOS_COMPARTIDOS` (Con Licencias Verificadas)

Al usar `source_root: "shared"` en `edit-plan.json`, el esquema v1.2.0 **exige** el campo `"license"` y valida que `out` no exceda la duración real del archivo:

| Archivo relativo a `RECURSOS_COMPARTIDOS/` | Duración real | Licencia | Uso recomendado en la novela |
| :--- | :---: | :---: | :--- |
| `01_musica/Acoustic_Warmth_Minimal.mp3` | `48.0 s` | `Royalty-Free` | Cama emocional / conflicto familiar Acto 1 (`gain_db: -18.0`) |
| `01_musica/Ambient_Documentary_Pad.mp3` | `60.0 s` | `Royalty-Free` | Tensión dramática Acto 2 + cierre con Moraleja (`gain_db: -17.0`) |
| `01_musica/Cumbia_Cultural_Bailable.mp3` | `206.5 s` | `Royalty-Free` | Escenas festivas, feria ganadera o cierre alegre (`gain_db: -18.0`) |
| `02_efectos_sonido/cultural_cusco_chumbivilcas/wakawaqra_llamada_corta.wav` | `4.2 s` | `CC0-1.0` | Firma sonora de apertura de capítulo (`gain_db: -10.0`) |
| `02_efectos_sonido/cultural_cusco_chumbivilcas/charango_rasgueo_cuerdas.wav` | `10.3 s` | `CC0-1.0` | Cortinilla de transición entre escenas / toque costumbrista (`gain_db: -12.0`) |
| `02_efectos_sonido/cultural_cusco_chumbivilcas/chillador_rasgueo_huaylia_chumbivilcana.wav` | `8.0 s` | `CC0-1.0` | Acento musical de comedia sutil o celebración local (`gain_db: -12.0`) |
| `02_efectos_sonido/cultural_cusco_chumbivilcas/tinya_bombo_andino_tradicional.wav` | `6.0 s` | `CC0-1.0` | Golpe dramático al entrar el *cliffhanger* o la Moraleja (`gain_db: -9.0`) |
| `02_efectos_sonido/cultural_cusco_chumbivilcas/cascabeles_espuelas_qorilazo.wav` | `4.0 s` | `CC0-1.0` | Entrada de personaje qorilazo o tensión en corral/plaza (`gain_db: -11.0`) |
| `02_efectos_sonido/cultural_cusco_chumbivilcas/wakawaqra_remate_takanakuy.wav` | `6.5 s` | `CC0-1.0` | Clímax fuerte o cierre de arco de temporada (`gain_db: -9.0`) |
| `03_animaciones_y_graficos/vineta_cinematica_vertical_720.png` | Imagen | `MIT` | Viñeta suave en `V3` (`opacity: 35.0`) para enmarcar clips `360p` |

---

### 3.4 Plantilla Real de `edit-plan.json` v1.2.0 (100% Válida contra `esquema-edit-plan.schema.json`)

**Detalles técnicos críticos verificados en `montar-proyecto.py`:**
1. **`V1` solo coloca video (`video: true, audio: false`)**: Por eso los **7 clips** MP4 de Omni 1.2 (`CAP_01.md`) se declaran en `V1` (imagen) **y también** en `A1` (diálogo nativo *lip-sync* con `essential_sound: "dialogue"` y `gain_db: 0.0`).
2. **`allow_gaps: false`**: `V1` cubre exactamente `0.0 -> 90.0 s` sin huecos ni solapamientos (`3 + 2 + 10 + 12 + 10 + 12 + 10 + 12 + 8 + 2 + 9 = 90.0 s`; **74 créditos IA** + **16.0 s gratuitos**).
3. **`A2` respeta la duración real de cada pista**: `Acoustic_Warmth_Minimal.mp3` (`48.0 s`) cubre `0.0–48.0 s`, y `Ambient_Documentary_Pad.mp3` (`60.0 s`) cubre `48.0–90.0 s` (`out: 42.0`).
4. **Cero propiedades extra no permitidas**: Cumple `additionalProperties: false` en raíz, `sequence`, clips, `motion`, `captions`, `markers` y `output`.

Guarda una copia adaptada por capítulo como `00_brief\edit-plan_cap01.json` (alineada exactamente con `00_brief\guiones\CAP_01.md`):

```json
{
  "schema_version": "1.2.0",
  "project": "2026-11-21_novela-chumbivilcas",
  "description": "Cap 01: El Sombrero en la Puerta (90s) — 74s Omni 1.2 en 7 clips + 16s FilmCraft + SFX Chumbivilcas + C1",
  "sequence": {
    "name": "Cap01_Principal",
    "width": 1080,
    "height": 1920,
    "fps": 30,
    "sample_rate": 48000,
    "video_tracks": 3,
    "audio_tracks": 3
  },
  "duration": 90.0,
  "allow_gaps": false,
  "tracks": {
    "V1": [
      {
        "type": "color_matte",
        "name": "Fondo_Intro_Serie",
        "color": "#1A0A08",
        "start": 0.0,
        "duration": 3.0
      },
      {
        "type": "color_matte",
        "name": "Fondo_Titulo_Cap01",
        "color": "#24140E",
        "start": 3.0,
        "duration": 2.0
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip01_llegada.mp4",
        "start": 5.0,
        "in": 0.0,
        "out": 10.0,
        "motion": { "scale": 100.0 }
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip02_choque_frio.mp4",
        "start": 15.0,
        "in": 0.0,
        "out": 12.0,
        "motion": { "scale": 100.0 }
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip03_duelo_abuelo.mp4",
        "start": 27.0,
        "in": 0.0,
        "out": 10.0,
        "motion": { "scale": 100.0 }
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip04_comedia_lucas.mp4",
        "start": 37.0,
        "in": 0.0,
        "out": 12.0,
        "motion": { "scale": 100.0 }
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip05_sospecha.mp4",
        "start": 49.0,
        "in": 0.0,
        "out": 10.0,
        "motion": { "scale": 100.0 }
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip06_estallido.mp4",
        "start": 59.0,
        "in": 0.0,
        "out": 12.0,
        "motion": { "scale": 100.0 }
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip07_cliffhanger.mp4",
        "start": 71.0,
        "in": 0.0,
        "out": 8.0,
        "motion": { "scale": 100.0 }
      },
      {
        "type": "media",
        "source": "graficos/cap01_freeze_mateo.png",
        "start": 79.0,
        "duration": 2.0,
        "motion": { "scale": 106.0 }
      },
      {
        "type": "color_matte",
        "name": "Fondo_Moraleja_Cap01",
        "color": "#160907",
        "start": 81.0,
        "duration": 9.0
      }
    ],
    "V2": [
      {
        "type": "essential_graphics",
        "name": "Intro_Serie_Cap01",
        "start": 0.2,
        "duration": 2.7,
        "shapes": [
          {
            "shape": "rectangle",
            "position": [540, 880],
            "size": [860, 280],
            "props": { "fill_color": "#9B1C24", "corner_radius": 24 }
          }
        ],
        "texts": [
          {
            "text": "ORGULLO QORILAZO",
            "position": [540, 825],
            "size": 62,
            "font": "Bebas Neue",
            "fontStyle": "Regular",
            "props": { "fill_color": "#EAB308", "align": "center" }
          },
          {
            "text": "La Herencia de Pampa Blanca",
            "position": [540, 920],
            "size": 40,
            "font": "Montserrat",
            "fontStyle": "Bold",
            "props": { "fill_color": "#FFFFFF", "align": "center" }
          }
        ]
      },
      {
        "type": "essential_graphics",
        "name": "Titulo_Cap01",
        "start": 3.1,
        "duration": 1.8,
        "shapes": [
          {
            "shape": "rectangle",
            "position": [540, 870],
            "size": [860, 320],
            "props": { "fill_color": "#1E3A5F", "corner_radius": 24 }
          }
        ],
        "texts": [
          {
            "text": "CAPÍTULO 1",
            "position": [540, 770],
            "size": 48,
            "font": "Montserrat",
            "fontStyle": "Bold",
            "props": { "fill_color": "#EAB308", "align": "center" }
          },
          {
            "text": "EL SOMBRERO EN LA PUERTA",
            "position": [540, 865],
            "size": 56,
            "font": "Bebas Neue",
            "fontStyle": "Regular",
            "props": { "fill_color": "#FFFFFF", "align": "center" }
          },
          {
            "text": "Estancia Pampa Blanca • Chumbivilcas",
            "position": [540, 955],
            "size": 32,
            "font": "Montserrat",
            "fontStyle": "Regular",
            "props": { "fill_color": "#FFFDF5", "align": "center" }
          }
        ]
      },
      {
        "type": "essential_graphics",
        "name": "Cartela_Moraleja_Cap01",
        "start": 81.2,
        "duration": 5.3,
        "shapes": [
          {
            "shape": "rectangle",
            "position": [540, 880],
            "size": [880, 440],
            "props": { "fill_color": "#9B1C24", "corner_radius": 28 }
          }
        ],
        "texts": [
          {
            "text": "MORALEJA DEL CAPÍTULO",
            "position": [540, 745],
            "size": 40,
            "font": "Montserrat",
            "fontStyle": "Bold",
            "props": { "fill_color": "#EAB308", "align": "center" }
          },
          {
            "text": "Quien abandona su casa por orgullo\npuede volver y encontrar a otro\nsentado en su mesa.",
            "position": [540, 910],
            "size": 40,
            "font": "Montserrat",
            "fontStyle": "Bold",
            "props": { "fill_color": "#FFFFFF", "align": "center" }
          }
        ]
      },
      {
        "type": "essential_graphics",
        "name": "CTA_Siguiente_Cap02",
        "start": 86.7,
        "duration": 3.1,
        "shapes": [
          {
            "shape": "rectangle",
            "position": [540, 900],
            "size": [840, 240],
            "props": { "fill_color": "#1E3A5F", "corner_radius": 22 }
          }
        ],
        "texts": [
          {
            "text": "MAÑANA: CAPÍTULO 2 — PAPELES DE CIUDAD",
            "position": [540, 865],
            "size": 36,
            "font": "Montserrat",
            "fontStyle": "Bold",
            "props": { "fill_color": "#EAB308", "align": "center" }
          },
          {
            "text": "¿Dejará Mateo que vendan Pampa Blanca?",
            "position": [540, 945],
            "size": 32,
            "font": "Montserrat",
            "fontStyle": "Regular",
            "props": { "fill_color": "#FFFFFF", "align": "center" }
          }
        ]
      }
    ],
    "V3": [
      {
        "type": "media",
        "source_root": "shared",
        "source": "03_animaciones_y_graficos/vineta_cinematica_vertical_720.png",
        "license": "MIT",
        "start": 5.0,
        "duration": 76.0,
        "motion": {
          "position": [540.0, 960.0],
          "scale": 150.0,
          "opacity": 35.0
        }
      }
    ],
    "A1": [
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip01_llegada.mp4",
        "start": 5.0,
        "in": 0.0,
        "out": 10.0,
        "gain_db": 0.0,
        "essential_sound": "dialogue"
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip02_choque_frio.mp4",
        "start": 15.0,
        "in": 0.0,
        "out": 12.0,
        "gain_db": 0.0,
        "essential_sound": "dialogue"
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip03_duelo_abuelo.mp4",
        "start": 27.0,
        "in": 0.0,
        "out": 10.0,
        "gain_db": 0.0,
        "essential_sound": "dialogue"
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip04_comedia_lucas.mp4",
        "start": 37.0,
        "in": 0.0,
        "out": 12.0,
        "gain_db": 0.0,
        "essential_sound": "dialogue"
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip05_sospecha.mp4",
        "start": 49.0,
        "in": 0.0,
        "out": 10.0,
        "gain_db": 0.0,
        "essential_sound": "dialogue"
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip06_estallido.mp4",
        "start": 59.0,
        "in": 0.0,
        "out": 12.0,
        "gain_db": 0.0,
        "essential_sound": "dialogue"
      },
      {
        "type": "media",
        "source": "video/cap_01/cap01_clip07_cliffhanger.mp4",
        "start": 71.0,
        "in": 0.0,
        "out": 8.0,
        "gain_db": 0.0,
        "essential_sound": "dialogue"
      }
    ],
    "A2": [
      {
        "type": "media",
        "source_root": "shared",
        "source": "01_musica/Acoustic_Warmth_Minimal.mp3",
        "license": "Royalty-Free",
        "start": 0.0,
        "in": 0.0,
        "out": 48.0,
        "gain_db": -18.0,
        "essential_sound": "music"
      },
      {
        "type": "media",
        "source_root": "shared",
        "source": "01_musica/Ambient_Documentary_Pad.mp3",
        "license": "Royalty-Free",
        "start": 48.0,
        "in": 0.0,
        "out": 42.0,
        "gain_db": -17.0,
        "essential_sound": "music"
      }
    ],
    "A3": [
      {
        "type": "media",
        "source_root": "shared",
        "source": "02_efectos_sonido/cultural_cusco_chumbivilcas/wakawaqra_llamada_corta.wav",
        "license": "CC0-1.0",
        "start": 0.1,
        "in": 0.0,
        "out": 2.8,
        "gain_db": -10.0,
        "essential_sound": "sfx"
      },
      {
        "type": "media",
        "source_root": "shared",
        "source": "02_efectos_sonido/cultural_cusco_chumbivilcas/cascabeles_espuelas_qorilazo.wav",
        "license": "CC0-1.0",
        "start": 15.2,
        "in": 0.0,
        "out": 2.0,
        "gain_db": -12.0,
        "essential_sound": "sfx"
      },
      {
        "type": "media",
        "source_root": "shared",
        "source": "02_efectos_sonido/cultural_cusco_chumbivilcas/chillador_rasgueo_huaylia_chumbivilcana.wav",
        "license": "CC0-1.0",
        "start": 37.2,
        "in": 0.0,
        "out": 2.2,
        "gain_db": -13.0,
        "essential_sound": "sfx"
      },
      {
        "type": "media",
        "source_root": "shared",
        "source": "02_efectos_sonido/cultural_cusco_chumbivilcas/tinya_bombo_andino_tradicional.wav",
        "license": "CC0-1.0",
        "start": 78.8,
        "in": 0.0,
        "out": 2.8,
        "gain_db": -9.0,
        "essential_sound": "sfx"
      }
    ]
  },
  "captions": {
    "source": "audio/cap_01/cap01_subs.srt",
    "name": "C1",
    "language": "es",
    "style": {
      "font": "Montserrat",
      "fontStyle": "Bold",
      "size": 56,
      "color": "#FFFDF5",
      "background": true,
      "backgroundColor": "#1A0A08E6",
      "align": "center",
      "anchor": "bottom",
      "margin": 0.22
    }
  },
  "markers": [
    { "seconds": 0.0, "name": "Intro", "comment": "Intro serie + Wakawaqra", "color": "#EAB308" },
    { "seconds": 3.0, "name": "Titulo", "comment": "Cap 01: El Sombrero en la Puerta", "color": "#38BDF8" },
    { "seconds": 5.0, "name": "Hook", "comment": "Llegada Mateo y Lucas a Pampa Blanca (10s)", "color": "#38BDF8" },
    { "seconds": 37.0, "name": "Comedia", "comment": "Intervención de Lucas + Chillador (12s)", "color": "#F59E0B" },
    { "seconds": 59.0, "name": "Estallido", "comment": "Don Aurelio revela las heladas (12s)", "color": "#EF4444" },
    { "seconds": 71.0, "name": "Cliffhanger", "comment": "Ramiro anuncia venta de Pampa Blanca (8s)", "color": "#A855F7" },
    { "seconds": 81.0, "name": "Moraleja", "comment": "Cartela 1080p + CTA Cap 02", "color": "#22C55E" }
  ],
  "output": {
    "slug": "novela-chumbivilcas-cap01",
    "version": 1
  }
}
```

> **Tip para generar `cap01_subs.srt` rápido:** Mantén bloques de máximo **4 a 6 palabras por línea** (2 líneas máximo) sincronizados a partir de `00:00:05,500` (cuando entra el diálogo de `clip01`). Con `margin: 0.22` en `1080x1920`, los subtítulos quedan justo encima de la UI inferior de TikTok/Reels sin tapar las bocas. Para crear `graficos/cap01_freeze_mateo.png` (`0 cr`), extrae el último fotograma de `cap01_clip07_cliffhanger.mp4` con `ffmpeg -sseof -0.1 -i cap01_clip07_cliffhanger.mp4 -frames:v 1 cap01_freeze_mateo.png`.

---

### 3.5 Comandos Exactos de Ejecución (`EditorVideo\HERRAMIENTAS`)

Abre PowerShell y define las rutas base una sola vez:

```powershell
$repo = "C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo"
$proj = "$repo\PROYECTOS\2026-11-21_novela-chumbivilcas"
```

#### Paso 1 — Montaje determinista + Export + Remediación EBU R128 + Quality Gate automático (`montar-proyecto.py`)

- **Modo verificación rápida (solo crea `.fcproj` y verifica timeline, sin exportar):**
```powershell
python "$repo\HERRAMIENTAS\montar-proyecto.py" `
  --project "$proj" `
  --plan "00_brief/edit-plan_cap01.json" `
  --no-export
```

- **Modo producción completo (monta `.fcproj`, exporta H.264, ejecuta `remediar-audio.py` y valida con `auditar-calidad.py`):**
```powershell
python "$repo\HERRAMIENTAS\montar-proyecto.py" `
  --project "$proj" `
  --plan "00_brief/edit-plan_cap01.json"
```
> *Nota:* `montar-proyecto.py` nunca sobrescribe una versión existente (`v01`). Si re-editas el mismo capítulo, omite `"version"` en `output` o pasa `--version 2` para generar `v02`.

#### Paso 2 — Remediación manual de audio EBU R128 (`remediar-audio.py`)

Úsalo si exportaste o retocaste manualmente un archivo desde la interfaz gráfica de FilmCraft (`-c:v copy`, audio AAC `192k`, `48,000 Hz`, normalización lineal 2-Pass a `-14.0 LUFS` con limitador `-2.0 dB` para mantener True Peak `<= -1.0 dBTP`):

```powershell
python "$repo\HERRAMIENTAS\remediar-audio.py" `
  "$proj\03_exports\novela-chumbivilcas-cap01_v01_timeline.mp4" `
  --out "$proj\03_exports\novela-chumbivilcas-cap01_v01_master.mp4"
```

#### Paso 3 — Auditoría estricta de Calidad / Quality Gate (`auditar-calidad.py`)

Verifica que el master cumpla estrictamente `1080x1920`, `30 fps`, `48,000 Hz` estéreo (`2` canales), duración `90.0 s +/- 0.25 s`, sonoridad integrada en **`[-16.0, -13.0] LUFS`** y True Peak **`<= -1.0 dBTP`** (sale con código `1` si falla cualquier criterio):

```powershell
python "$repo\HERRAMIENTAS\auditar-calidad.py" `
  "$proj\03_exports\novela-chumbivilcas-cap01_v01_master.mp4" `
  --width 1080 `
  --height 1920 `
  --fps 30 `
  --channels 2 `
  --duration 90.0 `
  --duration-tolerance 0.25
```

#### Paso 4 — Extracción de fotogramas QA y Miniatura / Portada Vertical `9:16` (`pc_thumbnail.py`)

1. Extrae un fotograma limpio del momento de mayor emoción del capítulo (por ejemplo, en `t = 58 s`) para usarlo como imagen *hero* en `04_previews\qa_01_frame.png` y revisar visualmente encuadre/subtítulos:
```powershell
ffmpeg -y -ss 00:00:58 -i "$proj\03_exports\novela-chumbivilcas-cap01_v01_master.mp4" `
  -frames:v 1 "$proj\04_previews\qa_01_frame.png"
```

2. Genera la portada vertical `1080x1920` (`9:16`) con tipografía de impacto y manifiesto criptográfico SHA-256 usando **PhotoCraft CLI**:
```powershell
python "$repo\HERRAMIENTAS\photocraft\pc_thumbnail.py" `
  --project "$proj" `
  --aspect 9:16 `
  --title "CAP. 1: EL SOMBRERO EN LA PUERTA" `
  --subtitle "ORGULLO QORILAZO • CHUMBIVILCAS" `
  --hero "$proj\04_previews\qa_01_frame.png" `
  --out "$proj\04_previews\thumb_cap01_9x16.png"
```

---

## 4. Resumen Operativo de Flujo Diario (Por Capítulo)

1. **Pre-vuelo (`2 min`):** Revisa el guion del capítulo (`72–75 s` de clips Omni 1.2), verifica el conteo de palabras de cada clip y prepara las 3–5 imágenes de referencia exactas por toma.
2. **Generación en Google Flow (`10–15 min`):** Genera los **7 clips** en `360p` (`9:16`, duración exacta al segundo). Aplica la Escalera de Rescate antes de regenerar cualquier clip.
3. **Pre-escalado y SRT (`3 min`):** Ejecuta el lote FFmpeg (`360p -> 1080x1920 + 48 kHz estéreo`) y guarda `capXX_subs.srt` en `01_fuentes\audio\cap_XX\`.
4. **Montaje y Quality Gate (`2 min`):** Duplica `edit-plan_cap01.json`, actualiza rutas/tiempos/título/moraleja y corre `montar-proyecto.py` (exporta, normaliza audio EBU R128 y audita automáticamente).
5. **Portada y Publicación (`1 min`):** Extrae fotograma clave + ejecuta `pc_thumbnail.py --aspect 9:16`. Capítulo listo para TikTok, Reels y YouTube Shorts.
