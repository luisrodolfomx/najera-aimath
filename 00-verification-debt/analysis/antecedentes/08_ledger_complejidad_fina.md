# Antecedentes 08: un «hypothesis ledger» para la complejidad de grano fino después de octubre de 2026

Fecha de corte: 13 de diciembre de 2026. Complementa el memo `analysis/implications/05_eth_fine_grained_complexity.md`. Marcas: [secundario] = descansa en un tercero porque no pude abrir la fuente primaria; [inferencia] = deducción mía a partir de la forma de la reducción, pendiente de comprobar en el ledger; [no verificado] = no alcancé a confirmarlo en línea (el presupuesto de búsqueda web se agotó al final y las APIs de citas devolvieron 429).

## 1. Resumen y veredicto

La propuesta del memo 05 (clasificar 80 a 120 cotas inferiores condicionales por la forma exacta de hipótesis que usa su prueba y por su estado actual) no existe todavía como trabajo publicado. Sí hay piezas parciales, todas de entre el 23 de octubre y el 7 de diciembre de 2026: Szeider (un capítulo, 29 cotas), Molter (survey y siete cotas bajo FPT ≠ W[1]), el marco SH del MIT Hardness Group, etiquetas de vacuidad en cinco módulos de complexitylib, una página de tres hipótesis en atlas-lean, la lista de ssenge, la tabla de DeMeo y el re-anclaje geométrico de Fischer. Ninguna cubre el lado SETH/OV a nivel de cita, ninguna registra qué evento vació cada cota y ninguna es un dataset.

Veredicto: la idea es novedosa y viable en 2 a 3 meses, con dos condiciones. Primera, el objeto es móvil: entre el 5 de octubre y el 3 de diciembre cayeron, en preprints no arbitrados, 3SUM, APSP, k-SUM impar, hyperclique (dos versiones), k-Clique, la hipótesis k-AP y la Set Cover Conjecture; el ledger tiene que ser un dataset versionado con fecha de corte, acompañado de un artículo. Segunda, el veredicto de Impagliazzo, Paturi y Williams sigue sin publicarse; si la refutación de ETH cayera, el ledger no se invalida (la forma de hipótesis de cada prueba no cambia), pero la columna de estado se reescribe.

## 2. Catálogos existentes

**Surveys humanos (prosa, sin formato de datos).**
- Lokshtanov, Marx y Saurabh, «Lower bounds based on the Exponential Time Hypothesis», Bulletin of the EATCS 105 (2011) [no verificado hoy: dblp me bloqueó; cito de memoria]. Lado ETH y parametrizado.
- Cygan et al., *Parameterized Algorithms* (2015), capítulo 14. Semantic Scholar registra 2,542 citas (verificado vía API). Szeider cuenta 29 cotas en ese capítulo.
- Vassilevska Williams, «On some fine-grained questions in algorithms and complexity», ICM 2018. No pude abrir el PDF. Su columna de problemas abiertos en SIGACT News (2018) nombra como hipótesis base CNF-SAT, OV, 3SUM y APSP, y recuerda que bajo NSETH no hay reducción determinista de OV a 3SUM ni a APSP (Carmosino et al.).
- Bringmann, tutorial STACS 2019 (LIPIcs 126) y «Conditional lower bounds for computational geometry» (arXiv 2110.10283, centrado en OVH). Abboud: no revisado hoy.

**Catálogos en Lean o legibles por máquina.**
- **complexitylib** (cslib-community). Tiene `not_ETH` y `not_SETH` (PR #1344). El PR #1822 (30 de octubre, fusionado el mismo día tras una auditoría con un agente Claude y revisión marcada «agent approval, not human approval») anotó en cinco módulos que toda cota ETH-condicional y `OVH_of_SETH` son vacuas, que reducciones, cotas de tamaño y equivalencias siguen incondicionales y que OVH está «neither proved nor refuted here». Solo docstrings.
- **cslib-frontier**. PR #8843 (26 de noviembre, edemaine) formaliza `SharpSH_iff_WeakSharpETH` siguiendo el Teorema 2.4 de arXiv 2611.02650 v2; el issue #8457 «Port ETH-based lower bounds to the Satisfiability Hypothesis» rastrea el resto. Hay un registro de resultados, no un catálogo de hipótesis.
- **atlas-lean** (facebookresearch, «The Graph of all Maths»). Grafo de resultados en blueprint markdown más Lean 4. Tiene la página `fine-grained-hypotheses/the-3sum-apsp-and-orthogonal-vectors-hypotheses.md`. El issue #16255 y el PR #16661 (2 de diciembre) fijaron una regla útil para el ledger: la frase «The 3-SUM and APSP hypotheses are false» salió del enunciado y pasó a «Remarks» como afirmación del preprint arXiv 2610.06783 v1; la oración de que el algoritmo «no toca OV» se borró por carecer de fuente.
- **HardnessReductionsLean** (Dominik Peters): 38 problemas y 60 reducciones certificadas, estilo Garey y Johnson; NP-dureza, no grano fino. Otros: «Descriptive Complexity in Lean» (arXiv 2609.18261), «The Karp Dataset» (arXiv 2501.14705, pruebas textuales de reducciones NP; formato no verificado), Complexity Zoo (clases, no hipótesis).

No encontré nada llamado «Fine-Grained Complexity Zoo» ni «hardness zoo». No existe un catálogo legible por máquina de reducciones de grano fino con forma de hipótesis y estado; lo más cercano son cinco módulos de complexitylib y una página de atlas-lean.

## 3. Antecedentes 2026

| Trabajo | Fecha | Hipótesis afectadas | Estado declarado |
|---|---|---|---|
| Alman, Vassilevska Williams, arXiv 2610.06783 | 5 oct | 3SUM, APSP, versiones reales, Exact Triangle, Zero-Weight k-Clique | Refutadas; el texto dice que Claude halló el algoritmo. O(n^1.9992), O(n^2.9995) [secundario] |
| Fischer, 2610.32162 | 23 oct | 3SUM refutada; propone k-AP Hypothesis | Re-anclaje de cotas geométricas |
| OpenAI, «The ETH is False» | 26 oct | ETH, k-SAT-SETH, #ETH, Gap-ETH, NSETH refutadas; OV no [secundario] | Lean prueba la cota de conteo, no «ETH es falsa» |
| Anthropic, «2^{o(n)} for 3-SAT» | 27 oct | ETH (`ETHIsFalse`); el README no menciona SETH ni OV | Lean con `MainTheorem` |
| Fortnow, blog | 28 oct | ETH y SETH «toast»; Subset Sum y TSP sin cambio | Opinión; «las implicaciones no son falsas» |
| ssenge/eth-corollaries | 28–29 oct | Caen ETH, SETH, #ETH, Gap-ETH, NSETH; quedan OV, CNF-SAT unbounded, k-Clique, SCC, P ≠ NP | Corolarios en Lean; su lista «quedan» ya falla en dos ítems |
| DeMeo, blog | 29 oct | k-SAT-SETH cae; CNF-SAT unbounded y OV sobreviven; Gap-ETH solo según OpenAI | Tabla; dice que ambos preprints afirman que OV sobrevive |
| complexitylib PR #1822 | 30 oct | ETH y SETH vacuas; OVH ni probada ni refutada | Fusionado |
| Chan, Itakura, Ma, Yu, 2610.42012 | 30 oct (v2 14 nov) | k-SUM impar refutada; Real 3SUM y Real APSP derandomizadas | Refutación |
| Majdoddin 2610.41622; Dias, Lima 2611.00517 | 30–31 oct | Ninguna; crossover #3-SAT densidad 1 de 2^33858 a ~2^420 cláusulas; barrera ~2^6000 variables | Constantes y práctica |
| Fischer, 2611.03880 | 2 nov | Hyperclique y k-AP refutadas («almost entirely due to AI») | La k-AP del 23 oct cae a los 10 días |
| Szeider, Zenodo 24088151 | 2 nov, v3 9 nov | Propone k×k Clique (ETH la implica); con Weak ETH y dos hipótesis no nombradas en el resumen recupera 20 de 29 cotas del cap. 14 | Re-anclaje; k×k Clique sobrevive a VW–Zamir |
| Alman, Li, Pant, Pratt, Williams, 2611.05082 | 3 nov | Hyperclique (Lincoln, VW, Williams 2018) refutada; Max-k-SAT en 2^{(1−ε)n} | Refutación |
| MIT Hardness Group, 2611.02650 | nov (v2) | Weak ETH ≡ SH; #SH ≡ Weak #ETH; SH viva | Re-anclaje; Manurangsi («Almost-ETH») independiente [secundario] |
| Chan, Itakura, Ma, Yu, 2611.06813 | 4 nov | 3-uniform hyperclique refutada; Max-3-SAT | Refutación |
| Chukhin, 2611.06231 | 4 nov | k-OV probada en circuitos de profundidad constante, dimensión polilog | Soporte parcial a OVH |
| Vassilevska Williams, Zamir, 2611.09764 | 6 nov | k-Clique refutada para toda ω ≥ 2 | Humana; usaría una descomposición del preprint de OpenAI [secundario] |
| Karthik C.S., «PolyFPT» | 6 nov | Anuncio expositivo, sin hipótesis nombrada | Sin resultado |
| Molter, 2611.26080 | 19 nov (v2 22 nov) | FPT ≠ W[1] como reemplazo; survey más 7 cotas nuevas | Re-anclaje |
| Mazor, Pass, ECCC TR26-347 | 27 nov | ETH, refutación elemental vía esparsificación IPZ | Humana, sin Lean |
| Kundu, Panolan, Saurabh, Xue, Zehavi, 2612.03668 | 2 dic | «Quantitative d-SAT Assumption»; 2^{o(k)} para d-Hitting Set, Cluster Editing, Max Leaf; CVC y Min-Weight 3-SAT atados a FPT = W[1] | Algoritmos condicionales |
| atlas-lean #16255 / #16661 | 2 dic | 3SUM y APSP: la refutación pasa a «Remarks» como afirmación de preprint; frase OV borrada | Gobernanza editorial |
| Chen, Mao, Zhang, 2612.05587 | 3 dic | Set Cover Conjecture refutada para todo k fijo; ancho logarítmico abierto | Refutación; sin nota de IA |
| Kundu et al. 2612.10660; Koana, Kumabe 2612.10657 | 7 dic | d-Set Packing/Cover bajo Quantitative d-SAT; problemas equivalentes a FPT = W[1] (Set Cover por universo, Steiner Tree, CVC, Directed k-Path) | Algoritmos y caracterización; no refutan SCC |
| ethdiscussion.blog | 26 oct a 12 nov; comentarios hasta 12 dic | Ninguna decidida | Sin veredicto; objeción «cut-rank» del 8 nov sin respuesta visible |

Dos re-anclajes ya fallaron o quedaron en duda dentro de la misma ventana. Fischer re-ancló geometría a k-AP el 23 de octubre y él mismo refutó k-AP el 2 de noviembre. La lista «siguen en pie» de ssenge (29 de octubre) incluía k-Clique y SCC, caídas el 6 de noviembre y el 3 de diciembre. Si una de las «dos hipótesis adicionales» de Szeider es la Set Cover Conjecture (su comentario del 2 de noviembre en ethdiscussion nombra Set Cover y CNF-SAT al responder a Lampis [secundario]), parte de sus 20 cotas necesitaría re-anclarse otra vez; lo dejo en [no verificado] porque el resumen de Zenodo no las nombra.

## 4. Qué queda vivo

Con fecha 13 de diciembre y suponiendo que los preprints se sostienen:

**Caídas.** ETH, k-SAT-SETH (lim s_k = 1), #ETH, NSETH y Gap-ETH (las dos últimas por deducción directa: un algoritmo determinista exacto decide la brecha y es un caso particular de co-no-determinista; Lee Miller anotó que los preprints no lo escriben paso a paso [secundario]). 3SUM y APSP, enteras y reales. Exact Triangle, Zero-Weight k-Clique. k-SUM para k impar. k-Clique. Hyperclique en todas las uniformidades. k-AP. Set Cover Conjecture para ancho fijo.

**Vivas.** La hipótesis CNF-SAT de ancho no acotado y poli(n) cláusulas (la «SETH» que la mayoría de los artículos de grano fino usa de hecho). OVH y k-OV (Williams 2005 las deriva de CNF-SAT; la dependencia en k de los exponentes, k² en Anthropic y O_k en OpenAI, no las toca). Weak ETH ≡ SH y #SH. k×k Clique. FPT ≠ W[1]. k-SUM par (no abordado). Set Cover con ancho logarítmico. Hitting Set Conjecture [inferencia: no vi que nadie la mencione]. P ≠ NP.

**Cotas famosas, por la forma de hipótesis de su prueba** [inferencia salvo donde se indica]:
- Edit distance (Backurs, Indyk 2015), LCS (Abboud, Backurs, VW 2015; Bringmann, Künnemann), Fréchet (Bringmann 2014), diámetro 3/2 (Roditty, VW 2013): reducciones desde OV, y OV desde CNF-SAT. Intactas. Dos citantes de 2026 a Backurs–Indyk escriben «under the Orthogonal Vectors Hypothesis» y «under SETH»; el ledger debe leer la prueba para fijar cuál «SETH».
- Independent Set parametrizado por treewidth (Lokshtanov, Marx, Saurabh 2011): la reducción parte de CNF-SAT de ancho arbitrario. Intacta.
- RNA folding y parsing de gramáticas (Abboud, Backurs, VW 2015): bajo k-Clique. Vacías desde el 6 de noviembre; re-anclables a k×k Clique solo si la reducción respeta el parámetro.
- k-SUM y geometría 3SUM (Gajentaan, Overmars; Pătraşcu 2010): vacías; el re-anclaje de Fischer a k-AP también. Candidatas a «doblemente vacías».
- Problemas dinámicos (Abboud, VW 2014) bajo 3SUM, APSP, OV y SETH: quedan los de OV y CNF-SAT.
- Clique n^{Ω(k)}, Hamiltonian Cycle y Subset Sum 2^{Ω(n)}, optimalidad de la DP en treewidth bajo ETH: vacías; re-anclables bajo SH, k×k Clique o FPT ≠ W[1] según Szeider y Molter.

## 5. Metodología

**Semillas de citación.** IPZ 2001 (JCSS 63), Impagliazzo y Paturi 2001 (JCSS 62), LMS 2011, Cygan et al. 2015 (2,542 citas en S2, verificado), Williams 2005 (OV desde CNF-SAT), Backurs e Indyk 2015 (462 citas en S2, verificado; S2 subestima frente a Google Scholar), Abboud, VW y Weimann 2014, Bringmann 2014, Pătraşcu 2010, Lincoln, VW y Williams 2018, Abboud, Backurs y VW 2015. No obtuve los conteos de IPZ ni IP por el 429; de memoria rondan 1,500 cada uno [no verificado].

**APIs.** Semantic Scholar `/graph/v1/paper/{id}/citations?fields=contexts,intents`: comprobé que `contexts` trae la oración que contiene la cita (dos de tres citantes de 2026 a Backurs–Indyk) y que `intents` llega vacío. Sin llave devuelve 429 en pocas llamadas; con llave el nivel inicial es 1 petición por segundo. OpenAlex `works?filter=cites:W...` con cursor y 100 por página (verificado en la documentación; también dio 429 hoy); no entrega contextos, sirve para la unión y la deduplicación.

**Pipeline.** (1) Unión de citantes de las semillas, estimada en 3,000 a 6,000 trabajos [inferencia]. (2) Filtro por contexto con expresiones regulares sobre los nombres de las hipótesis y «under/assuming/unless». (3) Selección de 80 a 120 artículos cuyo teorema principal es una cota inferior condicional. (4) Lectura humana del enunciado y de la primera línea de la reducción para fijar la forma exacta. (5) Columnas «estado» (vacía, re-anclable con hipótesis candidata, intacta) y «evento» (arXiv y fecha de la refutación que la vació). (6) Dataset CSV y JSON con esquema fijo, y stubs Lean opcionales al estilo de complexitylib. (7) Contraste con Szeider, Molter, Fischer y complexitylib donde se superpongan.

**Viabilidad en 2 a 3 meses.** Sí, con un lector. La parte automática toma dos semanas; la lectura, a uno o dos artículos por hora, tres semanas para 100; el resto es redacción y circulación. El riesgo de etiquetado es la palabra «SETH», que en grano fino casi siempre significa CNF-SAT y en parametrizada a veces k-SAT; se mitiga con doble lectura cuando la reducción parte directamente de SAT.

## 6. Plan y venue

**Parte 1, el ledger.** arXiv cs.CC con el dataset en Zenodo, y propuesta simultánea a la SIGACT News Complexity Theory Column (la columna 117 de Hemaspaandra pasó la edición a Ben Lee Volk; no confirmé quién la edita en 2026) o a la Computational Complexity Column del Bulletin of the EATCS (editor 2026 no verificado; números en febrero, junio y octubre, cierre el 15 del mes anterior). Extensión típica, 15 a 25 páginas.

**Parte 2, el re-anclaje como procedencia.** Research Policy, Minerva o Science and Public Policy. Casos ya documentados: k-AP, la lista de ssenge, la regla editorial de atlas-lean, las etiquetas de complexitylib con aprobación de agente y la posible dependencia de Szeider en SCC. El mismo dataset sirve a ambas partes si se añaden las columnas «quién afirma» (lab, humano, agente) y «fuente del estado» (preprint, Lean, blog).

**Cronograma.** Semanas 1 y 2, extracción; 3 a 6, lectura y etiquetado; 7 y 8, dataset y stubs; 9 y 10, redacción; 11 y 12, circulación a Szeider, Molter, Fischer y Bringmann para comentarios, sin coautoría, y envío.

## 7. Riesgos

- Sin veredicto experto: ethdiscussion.blog no publica desde el 12 de noviembre; la objeción cut-rank del 8 de noviembre sigue sin respuesta visible. Si la refutación cae, la columna de estado se reescribe; la de forma de hipótesis sobrevive.
- Objetivo móvil: siete refutaciones en nueve semanas. Sin versionado y fecha de corte el ledger nace viejo, como le pasó a ssenge en cinco semanas.
- Competencia cercana: PolyFPT (Karthik C.S.), Molter, Szeider, cslib-frontier #8457, posibles columnas invitadas de los autores de las refutaciones.
- Atribución IA/humano: separar «almost entirely due to AI» (Fischer), «Claude discovered» (Alman, VW), humano con herramienta prestada (VW, Zamir [secundario]) y humano sin nota (Chan et al.; Chen, Mao, Zhang).
- Límites de esta sesión: no abrí los PDFs de VW ICM 2018, OpenAI ni Anthropic; Lee Miller devolvió 403; dblp bloqueó; conteos de IPZ e IP pendientes; editores de columnas 2026 sin confirmar.

## 8. Fuentes

Abiertas: https://github.com/cslib-community/complexitylib/pull/1822 ; https://github.com/cslib-community/cslib-frontier/pull/8843 ; https://github.com/facebookresearch/atlas-lean ; https://github.com/facebookresearch/atlas-lean/issues/16255 ; https://github.com/facebookresearch/atlas-lean/pull/16661 ; https://github.com/ssenge/eth-corollaries ; https://github.com/rohanvinaik/refining-hardness-after-eth ; https://github.com/anthropics/formal-math/tree/main/eth ; https://hexagonmath.org/2610.00577v1 ; https://ethdiscussion.blog/ ; https://ethdiscussion.blog/2026/11/01/announce-your-results/comment-page-1/ ; https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html ; https://williamdemeo.org/blog/the-eth-refutation-and-its-impact/ ; https://en.wikipedia.org/wiki/Exponential_time_hypothesis ; https://zenodo.org/records/24088151 ; https://zenodo.org/api/records/24088151 ; https://zenodo.org/records/24243988 ; https://arxiv.org/abs/2610.06783 ; https://arxiv.org/abs/2610.32162 ; https://arxiv.org/abs/2610.42012 ; https://arxiv.org/abs/2610.41622 ; https://arxiv.org/abs/2611.00517 ; https://arxiv.org/abs/2611.02650 ; https://arxiv.org/abs/2611.03880 ; https://arxiv.org/abs/2611.05082 ; https://arxiv.org/abs/2611.06231 ; https://arxiv.org/abs/2611.06813 ; https://arxiv.org/abs/2611.09764 ; https://arxiv.org/abs/2611.26080 ; https://arxiv.org/abs/2611.41330 ; https://arxiv.org/abs/2611.41566 ; https://arxiv.org/abs/2612.03668 ; https://arxiv.org/abs/2612.05587 ; https://arxiv.org/abs/2612.10657 ; https://arxiv.org/abs/2612.10660 ; https://arxiv.org/abs/2501.14705 ; https://eccc.weizmann.ac.il/report/2026/333/ (resultó ser Arnon, Mazor, Pass, Silbak sobre witness indistinguishability, no relacionado) ; https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/978-3-319-21275-3 ; https://api.semanticscholar.org/graph/v1/paper/DOI:10.1145/2746539.2746612 (y su endpoint `/citations?fields=contexts,intents`).

Vistas solo en resultados de búsqueda: https://eccc.weizmann.ac.il/report/2026/347/ ; https://arxiv.org/abs/2611.11832 ; https://arxiv.org/abs/2611.00994 ; https://arxiv.org/abs/2611.17215 ; https://arxiv.org/abs/2510.08185 ; https://arxiv.org/abs/2110.10283 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2019.4 ; https://www.cs.umd.edu/~gasarch/open/finegrain.pdf ; https://github.com/DominikPeters/HardnessReductionsLean/ ; https://arxiv.org/abs/2609.18261 ; https://docs.openalex.org/api-entities/works/filter-works ; https://developers.openalex.org/guides/recipes ; https://semanticscholar.org/product/api ; https://www.lee-miller.com/eth (403) ; https://scottaaronson.blog/?p=10362 ; https://par.nsf.gov/biblio/10422842 (columna 117 de SIGACT News).
