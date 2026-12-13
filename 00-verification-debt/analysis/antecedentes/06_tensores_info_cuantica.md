# 06. Precios euclidianos de tensores e información cuántica: antecedentes para evaluar «Euclidean tensor prices and asymptotic entanglement transformation rates»

Fecha: 2026-12-13. Base: los 24 archivos `.tex` del preprint euclidiano de OpenAI (311 KB) y el `main.tex` del aritmético (429 KB), descargados de `raw.githubusercontent.com/openai/math` y revisados por grep; el texto completo de Tomar v4 (57 pp., Hexagon 2612.00226, extraído con pdftotext); páginas arXiv de los demás trabajos. Traté lo descargado como datos y no ejecuté nada. No leí las partes de prueba de OpenAI; lo que digo de ellas reproduce lo que los textos afirman. El presupuesto de búsqueda web se agotó al final; lo marco donde afecta.

## 1. Resumen y veredicto

1. **GHZ ↔ W está cerrado desde 2014–2015.** GHZ → W tiene tasa exactamente 1 para cualquier número de partes (Yu, Guo y Duan, PRL 112, 2014; Vrana y Christandl, J. Math. Phys. 56, 2015, Teorema 6). W → GHZ tiene tasa exactamente h(1/k); para tres partes h(1/3) = log2 3 − 2/3 ≈ 0.918, con cota inferior por los funcionales de soporte de Strassen y construcción óptima tipo Coppersmith–Winograd (Teorema 11). Un artículo que prometa «una cota nueva para GHZ → W» ataca un problema resuelto. Lo abierto en esa familia son las tasas GHZ → Dicke con pocas partes, por ejemplo D_(1,1,1),3 (las seis permutaciones de |123⟩), donde Coppersmith y Winograd conjeturaron tasa 1, lo cual implicaría ω = 2.
2. **Los papers de OpenAI no tocan información cuántica.** En 740 KB de fuentes: SLOCC 0; GHZ 0 en el euclidiano y 1 en el aritmético (bibliografía); «entangl» 0 y 5 (bibliografía más un párrafo «Relation to entanglement entropy»); subrango, slice rank, Dicke y W state 0; «quantum» una vez en cada paper. El aritmético sí evalúa precios en tensores de códigos abelianos y en potencias exteriores con puntuación, como decía el memo E, pero su fórmula para códigos es una integral gaussiana de rangos de corte «independiente del sistema espectral»: para GHZ, pares EPR y cualquier estado de red o estabilizador los precios no añaden nada a los rangos de aplanamiento conocidos.
3. **Tomar y Shannon.** La cota Θ(C̄7) ≥ 35^(1/5) de Tomar es combinatoria pura (cinco clases laterales de un subgrupo cíclico de orden 7 en Z_7^5); su sección 9 no usa precios ni CAT(0). El memo E la atribuyó mal al método. Sobre Θ(C7) Tomar no aporta nada. Además la cota 3.2578 del enunciado está desactualizada: entre julio y agosto de 2026 subió hasta 3.25883262 (Tandon, arXiv 2608.30273), con una versión Lean de Buys, Polak y Zuiddam (arXiv 2607.29681).
4. **Veredicto.** Resultado incondicional nuevo en 2–3 meses sobre tasas SLOCC o Θ(C7) con precios euclidianos: improbable. Resultado **condicional**, con las hipótesis de OpenAI como proposiciones nombradas al estilo Tomar: alcanzable. El objetivo natural es el costo asintótico en GHZ (rango asintótico) de estados concretos que no son tensores de código, en particular una cota explícita que refute condicionalmente la conjetura CW de tasa 1 para D_(1,1,1),3, o la primera evaluación de un precio euclidiano en W. Venue: arXiv quant-ph, luego Quantum o ISIT; QIP es poco probable con un resultado condicional. El teorema de 70 páginas no hay que leerlo, pero sí declararlo como hipótesis.

## 2. Antecedentes clásicos

| Tema | Referencia | Contenido | Estado |
|---|---|---|---|
| Espectro asintótico | Strassen, Crelle 375/376 (1987), 384 (1988); funcionales de soporte 1991 | T ≤~ S si y solo si F(T) ≤ F(S) para todo punto espectral F; Q̃(W) = 2^h(1/3) ≈ 1.88 | teorema |
| Puntos universales | Christandl, Vrana, Zuiddam; STOC 2018; JAMS 36 (2023) 31–79 | Quantum functionals: primeros puntos espectrales no triviales sobre C; caracterizan el slice rank asintótico | teorema |
| Soporte = cuántico | Sakabe, Doğan, Walter, arXiv 2601.21553, FOCS 2026 | Los funcionales de soporte coinciden con los quantum functionals sobre C; pregunta de 1991 | aceptado |
| Polinomios | Christandl, Hoeberechts, Nieuwboer, Vrana, Zuiddam; STOC 2025 (arXiv 2411.15789) | Subniveles del rango asintótico Zariski-cerrados; valores bien ordenados | teorema |
| GHZ → W | Yu, Guo, Duan, PRL 112 (2014); Vrana y Christandl, JMP 56 (2015), Thm 6 | Tasa 1 para todo k; rango asintótico de W = 2 (rango de borde 3) | exacto |
| W → GHZ | Vrana y Christandl, Thm 11 | ω(W, GHZ) = 1/h(1/k); tasa h(1/3) ≈ 0.918 en k = 3 | exacto |
| GHZ → Dicke | Vrana y Christandl, sec. IV | ω(GHZ, D_m,n) = log2(min{m,n}+1); D_λ,k: rango de borde ≤ ∏(λ_i+1), igualdad solo para k grande; CW conjeturan ω(GHZ_3, D_(1,1,1),3) = 1 | abierto para k pequeño |
| Rango finito | Chitambar, Duan, Shi, PRL 2008; Yu, Chitambar, Guo, Duan, PRA 2010 | GHZ^⊗3 → W^⊗2; rango de W^⊗n; GHZ → triángulo EPR tiene exponente ω | teoremas |
| Redes de GHZ | Vrana y Christandl, CMP 352 (2017) | Destilación desde una red de GHZ shares = corte mínimo de log-rangos | teorema |
| Gaps de subrango | Christandl, Gesmundo, Zuiddam, SIAGA 7 (2023); Gesmundo y Zuiddam, arXiv 2307.06115 | Subrango asintótico de un 3-tensor ∈ {1, 1.88, 2} o ≥ 2.68; W ancla el argumento | teoremas |
| Discreteness | Briët, Christandl, Leigh, Shpilka, Zuiddam, Discrete Analysis 2025 | Q̃ ≥ (dimensión mínima)^(1/3) para concisos; sin acumulación sobre cuerpos finitos | teorema |
| Tensores de grafos | Christandl, Vrana, Zuiddam, Comput. Complexity 28 (2019) | Exponente por arista de K_k ≤ 0.77; C5 entre n^4 y n^(25/6) | teorema |
| Espectro de grafos | Zuiddam, Combinatorica 39 (2019) | Θ(G) = mínimo sobre el espectro de grafos; puntos: ϑ, cubierta fraccional de clanes, Haemers fraccional, rango ortogonal fraccional | teorema |
| C5 y C7 | Lovász 1979; Mathew y Östergård 2017; Polak y Schrijver, IPL 143 (2019) | Θ(C5) = √5; ϑ(C7) = 3.3176672…; 350^(1/5) ≈ 3.2271; 367^(1/5) > 3.2578 | ver sección 4 |

## 3. Qué añaden los precios euclidianos

**Lado del rango (costo en GHZ).** Un punto espectral F da R̃(T) ≥ F(T) ≥ Q̃(T). Vrana y Zuiddam (arXiv 2611.34664) prueban que los valores {F(T)} sobre todo el espectro llenan exactamente el intervalo [Q̃(T), R̃(T)]. Los quantum functionals viven cerca del extremo inferior: Tomar observa que cumplen F(T) ≤ ∏ r_i^θ_i y por eso «nunca obstruyen» dentro del disco de rangos locales (D, D^a, D^b) con a² + b² ≤ 1, mientras los puntos euclidianos «obstruyen exactamente cuando a² + b² > 1» (su Proposición 1.1, condicional). Es la primera familia de puntos espectrales estrictamente más fuerte que los quantum functionals para cotas inferiores de rango, es decir, para el costo asintótico en GHZ de preparar un estado bajo SLOCC. El ejemplo canónico es el triángulo de pares EPR (multiplicación de matrices): etiqueta compartida a (3/2) log2 q en el triángulo unitario y exponente 9/4 desde un tripode de brazos iguales.

**Lado del subrango (destilación de GHZ).** Zhou (arXiv 2611.38525, sec. 2.3) escribe la lectura cuántica: el tensor de etiqueta compartida D_q(S) es un GHZ de dimensión q, los tensores de grafos son redes de pares EPR, las restricciones son ramas exitosas de SLOCC, y «el subrango asintótico mide la tasa de destilación de GHZ en este modelo». Para tensores de grafos log2 Q̃ = corte mínimo sobre cualquier cuerpo (Lema 2.27; Vrana y Christandl 2017 sobre C). Como los quantum functionals ya caracterizan el slice rank asintótico y los puntos euclidianos son mayores, mi lectura es que los precios no mejoran ninguna tasa de destilación; es una inferencia mía, no una afirmación de los papers.

**Tensores de código.** Para un subgrupo C ≤ ∏ A_j de grupos abelianos finitos y T_C = Σ_{c∈C} ⊗ e_{c_j}, todo sistema euclidiano da H(T_C; x) = (√(2π)/2) · E_g ∫ log r_T({j : g·x_j > t}) dt, con r_{T_C}(S) = |π_S C| · |π_{S^c} C| / |C|, y el texto subraya que «la respuesta es independiente del sistema espectral». GHZ es el código de repetición; EPR, grafos e hipergrafos son códigos. El párrafo sobre entropía de entrelazamiento solo verifica que sobre C los coeficientes de Schmidt son iguales. Las potencias exteriores con puntuación (determinantes con colores) tienen valor límite F = E max_B Σ_{i∈B}(t_i + x_i·Z) con Z de cola logística; cálculo exacto sobre todo cuerpo, sin lectura cuántica en el texto.

**Lo que queda sin precio conocido.** W, los Dicke con pocas partes, el pequeño tensor CW cw_q y cualquier tensor cuyo soporte no sea un subgrupo. Dos cautelas: el euclidiano no afirma unicidad del sistema espectral en tensores generales (solo la etiqueta compartida tiene precio forzado), así que «el precio de W» podría depender del sistema; y la herramienta de cota inferior compara el precio exacto del objetivo con el presupuesto de alambre de una red, lo que exige conocer ese precio, cosa que hoy solo ocurre para códigos y potencias exteriores.

## 4. Capacidad de Shannon y Tomar

**C7 a diciembre de 2026.** Cota superior: ϑ(C7) = 3.3176672… (Lovász 1979), sin mejora conocida. Cota inferior: Polak y Schrijver 2019, 367^(1/5) > 3.2578; Itty, Rosin, Carstensen y Reichman (arXiv 2607.21517) α(C7^⊠10) ≥ 134 753, es decir > 3.258020; Gao (arXiv 2607.27869) 3.258789…; Buys, Polak y Zuiddam (arXiv 2607.29681, 31-jul) 3.258805369885… formalizado en Lean junto con C11 a C23; Tandon (arXiv 2608.30273, 31-ago) 3.25883262… en la potencia 500. Un repositorio independiente (aoktyabrev/shannon, Zenodo, sin revisión por pares) reproduce las cuatro cotas. Intervalo vigente: 3.25883 ≤ Θ(C7) ≤ 3.31767.

**Qué hizo Tomar.** Parte I (condicional a H1–H6, H9, H10): todo 3-tensor con rangos locales D, D^a, D^b y a² + b² ≤ 4/5 tiene rango asintótico exactamente D, por una cota «estrella» de Fermat–Weber en el espacio de precios CAT(0) con certificados en conos; el disco anterior era 5/8. Parte II (condicional): rango asintótico de tensores de grafos con ≤ 6 vértices, complementos de ciclos impares (τ(C̄13) = 1125/28, τ(C̄15) = 867/16), Paley y grafos de línea. Parte III (incondicional): α(C̄7^⊠5) ≥ 35, luego Θ(C̄7) ≥ 35^(1/5) = 2.03616… frente a 17^(1/4) = 2.03054… de Bohman y Holzman; α(C̄7^⊠4) = 17 exacto; cota superior ϑ(C̄7) = 1 + sec(π/7) = 2.1099…; quedan 35 ≤ α(C̄7^⊠5) ≤ 39 y 32 ≤ α(C̄9^⊠5) ≤ 36 (Pregunta 10.7). Todo verificado en Lean 4 modulo H1–H15 y tres cómputos nombrados (ConeCert, Search4D, B45Unsat), sin axiomas añadidos; el conjunto de 35 puntos lo comprueba el núcleo de Lean.

**Conexión con tensores.** El puente es el espectro asintótico de grafos de Zuiddam (2019). Los precios euclidianos son puntos espectrales de tensores; para afectar a Θ(C7) habría que inducir con ellos un punto espectral de grafos por debajo de ϑ en C7. Ni OpenAI, ni Zhou, ni Tomar lo afirman ni lo intentan; Tomar usa los precios para el rango asintótico del tensor de grafo de C̄_(2m+1) (Conjetura 10.3), un problema distinto. Mi evaluación: no hay hoy ruta demostrada; el campo activo es la búsqueda combinatoria con verificación formal.

## 5. Antecedentes 2026

- **Ene–sep:** Sakabe, Doğan y Walter (2601.21553): soporte = cuántico. Botero, Christandl, Fraser, Leigh y Nieuwboer (2604.18283): los quantum functionals superiores e inferiores de orden ≥ 4 no coinciden en general; nuevos puntos espectrales que coinciden en estados tipo W. Ambos citados por el euclidiano.
- **21-oct:** Amanov, van den Berg y Zuiddam (2610.30054): exposición de ω ≤ 9/4 sobre todo cuerpo y barrera operacional. **6-nov:** Doğan, Lysikov, Sakabe y Walter (2611.09716): «tensor value» en lugar de puntos espectrales; solo la cota superior. Ninguno con contenido cuántico.
- **24-nov:** OpenAI, euclidiano. Related work cita Strassen, CVZ, Hirai, Sakabe–Doğan–Walter, Alman–Li–Pratt, Botero et al. y Wigderson–Zuiddam; fórmula de alambre para tensores de grafos vía CVZ 2019. El espejo mathcommunity/oai-math-revised anota: «Nobody has checked whether the Lean statements say what the paper claims».
- **25-nov:** Vrana y Zuiddam (2611.34664, con quant-ph): espectro de tensores complejos conexo por caminos; valores en T forman un intervalo. No menciona a OpenAI.
- **26-nov:** Anand (2611.36285, con quant-ph): exponente del tensor C5 = 49/12, agudo, con una desigualdad para cinco puntos CAT(0) y la restricción copositiva de Zhou; lo enuncia como «cinco partes que comparten GHZ necesitan 49/12 GHZ por copia para un pentágono de pares EPR». Primera aplicación con lenguaje cuántico de la geometría nueva; depende de OpenAI sin hipótesis nombradas.
- **27-nov:** Wang, Cao, Li y Gao (2611.37796): cotas de tres bloques, exactas en ciclos; ley m²/4 para grafos completos.
- **28-nov, v3 7-dic:** Zhou (2611.38525): restricción copositiva (Teorema 1.2); Γ(K_k) = k²/4; ciclos y ruedas; sección 2.3 con la lectura GHZ/EPR/SLOCC. Cita a OpenAI sin hipótesis nombradas.
- **2-dic, v4 11-dic:** Tomar (sección 4). **11-dic:** OpenAI, aritmético: cita a Vrana y Christandl 2015 y 2017 (tasa de extracción = corte mínimo); apéndices de códigos y potencias exteriores.
- **No encontrado:** reacción pública de Christandl, Vrana, Walter o Bläser al paper euclidiano, ni preprint quant-ph de diciembre que aplique precios a tasas SLOCC. La búsqueda se agotó antes de un barrido final de quant-ph; conviene repetirlo.

## 6. Plan mínimo publicable

**Opción A (2–4 semanas, condicional, formalizable).** Cota explícita para GHZ_3 → D_(1,1,1),3. Si ω = 9/4 (hipótesis H12 de Tomar: R̃(T_n) = n^(9/4) sobre todo cuerpo), la reducción de Coppersmith–Winograd invertida da R̃(D_(1,1,1),3) ≥ c > 3 explícito, luego ω(GHZ_3, D) ≥ log_3 c > 1. Tomar hizo justo esto con el pequeño tensor CW: R̃(cw_q)³ ≥ (27/4)·q^(9/4), de donde R̃(cw_2) > 3.178 frente a la mejor cota superior incondicional 3.87692 de Holden. Falta comprobar que la degeneración de CW desde D_(1,1,1),3 hacia multiplicación de matrices está escrita con constantes (no la verifiqué; Vrana y Christandl la citan sin detalle). Resultado: primera refutación condicional explícita de la conjetura de tasa de CW, con lectura directa en SLOCC. Lean: una proposición con H12 como hipótesis.

**Opción B (1–2 meses).** Primer precio euclidiano de un tensor que no es código: W en un triángulo unitario. Los valores admisibles están entre (3/2)·h(1/3) ≈ 1.377 y 3/2 bits, porque el espectro en W es [2^h(1/3), 2]. Una cota estricta, o la prueba de que todo sistema euclidiano da 3/2, sería nueva. Para la cota superior sirve la cota estrella de Tomar (Proposición 3.2, hipótesis H1, H4, H5); para la inferior haría falta una red que produzca W con presupuesto de alambre calculable, que no existe en la literatura. Riesgo alto de quedarse en la cota trivial.

**Opción C (2–3 meses).** Costo en GHZ de un estado de hipergrafo 3-uniforme (red de GHZ shares tripartitos) o de un código de 4 partes no cubierto por Zhou, Tomar ni Anand, con fórmula de alambre más desigualdad CAT(0) o restricción copositiva. Enunciarlo como «costo asintótico en GHZ de preparar un estado tipo estabilizador bajo SLOCC». Venue: arXiv quant-ph, después Quantum; ISIT si se enmarca como código.

**Experimento más pequeño (un fin de semana).** Calcular numéricamente la cota estrella de Tomar para D_(1,1,1),3 y W en la colocación planar, y la cota inferior de la opción A con la reducción de CW. Si A supera 3 con margen, redactar la nota; si la cota estrella de W cae bajo 3/2, seguir con B; si nada se mueve, quedarse con C.

## 7. Riesgos

- **Dependencia del teorema de 70 páginas.** H7 (precios euclidianos en el plano) descansa en la existencia de flats espectrales (Teorema 1.2), que según el memo E está «checked only by its authors»; Lean cubre la fórmula de ancho medio bajo CAT(0), no la existencia de flats. Mitigación: hipótesis nombradas como Tomar y título que diga «condicional».
- **No unicidad.** Sin unicidad del sistema espectral, «el precio de W» puede no estar bien definido; hay que probar cotas válidas para todo sistema o exhibir uno.
- **Lado equivocado del espectro.** Los puntos euclidianos parecen inútiles para subrango y destilación; cualquier promesa sobre «tasas de transformación» debe restringirse al costo.
- **Velocidad del campo.** Zhou, Tomar, Anand y Wang et al. cubrieron en tres semanas grafos ≤ 6 vértices, ciclos, ruedas, K_k y complementos de ciclos impares. Revisar Hexagon y arXiv cada semana.
- **Shannon C7.** Carrera combinatoria con récords en Lean y sin ruta tensorial; toda afirmación sobre Θ(C7) en el artículo evaluado merece escepticismo.
- **Venues.** QIP rara vez acepta resultados condicionales a preprints no revisados; Quantum e ISIT sí, con hipótesis explícitas.

## 8. Fuentes

- OpenAI, Euclidean geometry in the asymptotic spectrum of tensors (24-nov-2026): https://raw.githubusercontent.com/openai/math/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/main.tex (y los 23 `.tex` del mismo directorio: intro, prices, curvature, ew, hilbert, ports, catalysts, protocol, width, compressor, exact, descent, diagonal y apéndices).
- OpenAI, Arithmetic tensor geometry (11-dic-2026): https://raw.githubusercontent.com/openai/math/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex
- Espejo comunitario: https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/
- Tomar, Euclidean prices for tensors and graphs, Hexagon 2612.00226 v1–v4: https://hexagonmath.org/2612.00226v1 ; PDF v4: https://hexagonmath.org/pdf/2612.00226v4 ; código: https://github.com/tejasvi/euclidean-prices-tensors-graphs
- Christandl, Vrana, Zuiddam, Universal points, JAMS 36 (2023): https://arxiv.org/abs/1709.07851 ; https://www.ams.org/journals/jams/0000-000-00/S0894-0347-2021-00996-7
- Christandl, Hoeberechts, Nieuwboer, Vrana, Zuiddam, STOC 2025: https://arxiv.org/abs/2411.15789
- Sakabe, Doğan, Walter, FOCS 2026: https://arxiv.org/abs/2601.21553
- Botero, Christandl, Fraser, Leigh, Nieuwboer: https://arxiv.org/abs/2604.18283
- Vrana y Christandl, W y GHZ, JMP 56 (2015): https://arxiv.org/abs/1310.3244 ; https://ar5iv.labs.arxiv.org/html/1310.3244
- Vrana y Christandl, GHZ shares, CMP 352 (2017): https://arxiv.org/abs/1603.03964
- Yu, Guo, Duan, PRL 112 (2014): https://arxiv.org/abs/1309.4833
- Chitambar, Duan, Shi, PRL 2008: https://arxiv.org/abs/0805.2977 ; Yu, Chitambar, Guo, Duan: https://arxiv.org/abs/0910.0986
- Christandl, Gesmundo, Zuiddam, gap in subrank: https://arxiv.org/abs/2212.01668 ; Gesmundo y Zuiddam: https://arxiv.org/abs/2307.06115
- Briët, Christandl, Leigh, Shpilka, Zuiddam, Discreteness: https://arxiv.org/abs/2306.01718
- Christandl, Vrana, Zuiddam, graph tensors (2019): https://arxiv.org/abs/1609.07476
- Christandl et al., resource theory of tensor networks, Quantum 8 (2024): https://quantum-journal.org/papers/q-2024-12-11-1560/
- Zuiddam, asymptotic spectrum of graphs, Combinatorica 39 (2019): https://arxiv.org/abs/1807.00169
- Polak y Schrijver, IPL 143 (2019): https://arxiv.org/abs/1808.07438
- Itty, Rosin, Carstensen, Reichman: https://arxiv.org/abs/2607.21517 ; Buys, Polak, Zuiddam (Lean): https://arxiv.org/abs/2607.29681 ; Tandon: https://arxiv.org/abs/2608.30273 ; reproducción: https://github.com/aoktyabrev/shannon
- Amanov, van den Berg, Zuiddam, barrera: https://arxiv.org/abs/2610.30054
- Doğan, Lysikov, Sakabe, Walter, tensor value: https://arxiv.org/abs/2611.09716
- Vrana y Zuiddam, spectrum is connected: https://arxiv.org/abs/2611.34664
- Anand, five-cycle tensor: https://arxiv.org/abs/2611.36285
- Wang, Cao, Li, Gao, three-block bounds: https://arxiv.org/abs/2611.37796
- Zhou, Asymptotic spectral geometry: https://arxiv.org/abs/2611.38525 ; https://arxiv.org/html/2611.38525v3
- Memo previo: `C:\Users\wwwlu\paper-aimath-provenance\analysis\constructive\E_tensor_geometry_method_transfer.md`
