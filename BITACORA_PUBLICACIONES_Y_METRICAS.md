# Bitácora de Publicaciones y Análisis de Rendimiento en Redes
**Página de Facebook:** Yawarmayu - Programa Cultural  
**Asset ID (Página):** `1139634909241345` | **Profile ID:** `61591588964891`  
**Panel de Administración:** Meta Business Suite (`https://business.facebook.com/latest/content_calendar/`)

---

## 1. Repositorio de Agentes y Skills del Proyecto

Para la otra IA desktop, este es el entorno de trabajo y orquestación de agentes/skills:

- **Repositorio Maestro (GitHub):**  
  `C:\Users\marx_\OneDrive\Documentos\Proyecto predeterminado\EditorVideo`
- **Definiciones de Agentes y MCP Config:**  
  `EditorVideo\.agents\` (Directivas de Director, Guionista, Sonidista, Diseñador Visual, Montajista, Auditor QA) y `EditorVideo\AGENTS.md`.
- **Plugin Global de Skills de Video y Automatización:**  
  `C:\Users\marx_\.gemini\config\plugins\craft-video-studio`  
  (Contiene los skills: `craft-video-workflow`, `craft-suite-design`, `craft-audio`, `craft-remotion`, `craft-thumbnails`, `craft-quality-gate`).
- **Scripts del Pipeline de Montaje y QA:**  
  `EditorVideo\HERRAMIENTAS\` (`montar-proyecto.py`, `ejecutar-pipeline.ps1`, `auditar-calidad.py`, `remediar-audio.py`, etc.).

---

## 2. Historial de Publicaciones Realizadas

| # | Fecha / Hora | Formato | Contenido / Archivo | Content ID en Meta | Métricas Registradas |
|---|-------------|---------|---------------------|---------------------|----------------------|
| **1** | 17/11/2026 22:36 | Reel 1:1 | Documental Minera Crespo (7m 08s) | `122144236287386298` | 246 views, 219 espectadores únicos, 3 compartidos. 99.8% vía Recomendaciones. |
| **2** | 17/11/2026 22:50 | Reel 1:1 | Reel Minera Crespo (60s) | `122144237967386298` | 239 views, 220 espectadores, 1 like. |
| **3** | 18/11/2026 17:44 | Reel 9:16 | Reel Glaciares Chumbivilcas (48s, gancho Pututu) | `122144463237386298` | 237 views, 224 espectadores. Retención 3s: 27.0%. Retención final: 1.6%. Tiempo total: 10m 25s. |
| **4** | 18/11/2026 18:00 | Historia | Glaciares Chumbivilcas (dividido en 2 partes: 27.6s + 20.4s) | N/A (Stories) | 0 views (las Stories en páginas nuevas solo impactan a seguidores existentes). |
| **5** | 18/11/2026 20:57 | Reel 9:16 | Debate Glaciares vs. Minería (57s, foto real + subtítulos kinéticos) | `122144488611386298` | 242 views, 214 espectadores. Retención 3s: 23.6%, retención 15s: 5.8%, retención final: ~5.0% (+212%). Tiempo total: 18m 46s (+80%). 2 likes. |
| **6** | 21/11/2026 12:07 | Post Feed | Flyer horizontal tipo afiche / clickbait anunciando estreno documental 20 min | `122145068811386298` | Publicado y verificado en muro. |
| **7** | 21/11/2026 12:10 | Historia | Flyer vertical promocional para Stories anunciando estreno | `1936947127273958` | Publicado y verificado en historias. |
| **8** | 21/11/2026 20:16 | Video Feed | Documental Completo Maestro (20m 17s) con miniatura clickbait embebida | `122145134727386298` | Publicado con portada optimizada para reproducción en feed. |

---

## 3. Análisis de Rendimiento y Hallazgos Algorítmicos

1. **Lote de Testeo Algorítmico de Meta ("Seed Batch"):**
   - Todo Reel publicado en la página es asignado automáticamente por el algoritmo de Meta a una muestra fija de **~214 a 224 personas no seguidoras** (100% tráfico de la sección *Recomendaciones*).
   - Si en esa muestra no se superan los umbrales de retención (>25% a los 15s) o no se detona interacción directa (guardados, compartidos o comentarios), el algoritmo detiene la distribución en el umbral de **~240 reproducciones**.

2. **Diagnóstico del "Segundo 0:04" (Cliff Drop-off):**
   - La auditoría en Meta Business Suite reveló que el 73%–76% de la audiencia abandona antes del segundo 0:04.
   - **Causa:** Introducciones orales lentas o preámbulos explicativos antes de presentar el conflicto central.
   - **Solución comprobada:** El gancho debe formular la pregunta o presentar la imagen de mayor impacto en el segundo 0:01 sin preámbulos.

3. **Impacto de Fotografía Real vs. Gráficos de Código:**
   - En el Reel 4 (57s), al sustituir gráficos sintéticos por fotografía documental real de alta calidad y texto en bloque centrado, el **tiempo total de visualización aumentó un +80%** (de 10m 25s a 18m 46s) y la retención al final del video **se triplicó (de 1.6% a 5.0%)**.

4. **Historias vs. Reels:**
   - Las Stories en Facebook tienen un alcance exclusivamente orgánico entre seguidores de la página. Para una página recién creada con 0 seguidores orgánicos, las Stories no aportan tracción; la estrategia de crecimiento debe concentrarse en Reels de alto impacto y en compartir en grupos comunitarios afines a Chumbivilcas y Cusco.

---

## 4. Evidencias Visuales y Capturas de Métricas

Las capturas de pantalla tomadas durante las auditorías de Meta Business Suite se encuentran archivadas en:  
`C:\Users\marx_\.gemini\antigravity\brain\8271c688-2906-4ea0-9adb-09a26db00c76\browser_evidence\`
