# Antecedentes: corolarios incondicionales de los reclamos verificados por kernel en 2026

Nota de investigación, 2026-12-13. Revisa los corolarios de `analysis/constructive/A_derived_algorithms_catalogue.md` (memo A) y `C_p_vs_np_assessment.md` (memo C). [VERIFICADO] = leí la fuente primaria (PDF o página oficial); [SECUNDARIO] = solo resumen, reseña o listado. El presupuesto de búsqueda se agotó antes de barrer X y Mathstodon; esa ausencia no es evidencia.

## 1. Resumen

Tres hallazgos cambian el ranking del memo A.

Primero, el corolario que el memo A puso en el lugar 1 (MDP descontado con γ en la entrada y MDP promedio multicadena en tiempo fuertemente polinomial) **ya está enunciado por OpenAI** en el propio preprint de LP: el Teorema 11 y la sección 9.2 tratan el caso de un jugador con probabilidades, recompensas y descuentos reales arbitrarios, citan a Ye 2011, Hansen–Miltersen–Zwick y Post–Ye como lo que se supera, y escriben el LP de d'Epenoux; el pago medio se resuelve con LPs de coeficientes polinomiales en t (política de Blackwell). El README no lo menciona y por eso el memo A lo pasó por alto.

Segundo, el PIT determinista subexponencial vía Kabanets–Impagliazzo es el único corolario que la propia fuente declara **no trabajado**: el artículo de Anthropic dice que las cotas del permanente tienen consecuencias para la derandomización de PIT [KI04] «but we have not worked out what our bound gives there». Nadie lo ha enunciado en ECCC, arXiv cs.CC de diciembre ni en los blogs revisados. Es el candidato más limpio a nota nueva.

Tercero, el resultado negativo A5 del memo A (ciclo hamiltoniano sin 2^{o(v)}) **quedó refutado el 3 de diciembre** por dos artículos independientes (Koana–Kumabe–Nederlof, arXiv 2612.05927; Ajaykrishnan–Lokshtanov–Saurabh–Xue, arXiv 2612.06420). El primero además refuta la Set Cover Conjecture, lo que toca la observación D2.

El resto: HN_C ∈ AM incondicional sigue sin enunciarse por nadie y descansa en el Lean de Dedekind del 12-dic; Koiran usa la GRH en un solo punto, su Teorema 9 (teorema efectivo de ideales primos de Lagarias–Odlyzko). La refutación de la conjetura de rango asintótico ya la escribe OpenAI (§2.4); la vacuidad de Björklund–Kaski y Pratt no. Los exponentes de determinante e inversa iguales a ω son texto de libro (Bürgisser–Clausen–Shokrollahi, cap. 16); sustituir 9/4 no es un teorema nuevo.

## 2. Tabla

| Corolario | Reducción y referencia | Hipótesis exactas | Parte Lean que lo sostiene | ¿Ya enunciado? | Veredicto |
|---|---|---|---|---|---|
| B1 Juegos matriciales | Dantzig 1951 (juego → LP); recíproco Adler 2013 IJGT 42(1):165–177 [VERIFICADO PDF] | Reales; la reducción tipo Karp de Adler es fuertemente polinomial solo con datos algebraicos, la tipo Cook (≤ m+n llamadas) con reales | LP Lean solo racional (docs/380.md) | OpenAI LP p. 4 lo cita como aplicación clásica | Folclore |
| B2 MDP descontado, γ en la entrada | d'Epenoux 1963 Mgmt Sci 10(1):98–108 [SECUNDARIO]; Ye 2011 MOR 36(4); Post–Ye 2015 MOR 40(4):859–868 | Reales; |S| variables, |S||A| restricciones | Racional formalizado; reales informal | **Sí: OpenAI LP Teorema 11 y §9.2** [VERIFICADO PDF] | Ya publicado por la fuente |
| B2' MDP promedio multicadena | Denardo–Fox 1968 SIAM J. Appl. Math 16(3):468–487 [SECUNDARIO] | Igual | Igual | Sí: OpenAI §9.2 (Blackwell) | Ya publicado |
| B3 Flujo generalizado de costo mínimo; B4 fraccional lineal (Charnes–Cooper 1962) | LP explícito | Reales | Igual | No encontrado | Observación de una línea |
| B5 Redondeos: UFL 1.488 (Li 2013), multiway cut 1.2965 (Sharma–Vondrák STOC 2014), correlation clustering 2.06 (CMSY STOC 2015) [VERIFICADO abstracts] | Un LP polinomial explícito + redondeo | 1.2965 «verified only by computer»; CMSY determinista; 1.73 y 1.437 posteriores usan Sherali–Adams o cluster-LP y no entran | Igual | No encontrado | Nota corta, valor modesto |
| PIT determinista en 2^{2^{O((log n)^{3/4})}} | Kabanets–Impagliazzo STOC 2003 Teorema 31 (revista 2004, numeración no verificada) [VERIFICADO PDF STOC] | Circuito libre de divisiones sobre Z o Q, grado poly(n), coeficientes poly(n); familia dura multilineal exp-computable; Lema 30 (Kaltofen) pide |F| > d_f d_p | Statement.lean: `Beyond c m s := m^(c·(log₂ m)^{1/3}) < s`; ∃c>0 ∀p ∃m₀ ∀F car p; perm con p≠2; `permanent_over_real`; sorries solo en Challenge.lean | **No; Anthropic lo declara no trabajado** | Teorema nuevo |
| HN_C ∈ AM (y RP^NP) | Koiran 1996 J. Complexity 12:273–286 [VERIFICADO PDF]; AM en DIMACS TR 96-27 | GRH solo en Teorema 9 (Adleman–Odlyzko; Weinberger) vía teorema efectivo de ideales primos de ζ_K, K = Q[X]/(f) | docs/384.md: ERH para ζ_K de todo cuerpo de números | No; Alderliefste (Hexagon 2611.01018, 25-nov/2-dic) hizo la versión con semiplano libre de ceros, IA sin revisión | Teorema nuevo (auditoría) |
| Bürgisser 2000 descargado y vacío | TCS 235(1):71–88 [SECUNDARIO: reseña zbMATH; Anthropic lo cita como «RH para zeta de Dedekind»] | Característica 0 asume GRH | ERH Dedekind + VP≠VNP | No | Observación |
| D1 Exponentes det/inv/LUP/charpoly = 9/4 | Strassen 1969; Bunch–Hopcroft 1974; Baur–Strassen 1983 TCS 22:317–330 [SECUNDARIO]; BCS cap. 16 | Modelo no escalar; la cota finita ⌈n^{9/4}/2⌉ cuenta divisiones | docs/107.md: ω=9/4 solo sin divisiones (MatrixExponent.lean l.106–131); cota finita, border rank y rango asintótico informales | No | Folclore |
| D2 ARC falsa; BK 2024 y Pratt 2024 vacíos | Björklund–Kaski STOC 2024; Pratt STOC 2024 [SECUNDARIO] | BK usan ARC para un tensor específico | Exponente formalizado + equivalencia clásica exponente/rango asintótico | ARC falsa: **sí, OpenAI §2.4**; vacuidad: no | Observación; SCC ya refutada por 2612.05927 |
| E Tasas explícitas #IS, #VC, k-col, DS | Codificaciones del Cor. 7 de Anthropic; CIP 2006; IPZ 2001 JCSS 63(4):512–530 solo para m ≤ Dn | k fijo; C no explícita | MainResults.lean: ∃M C, cuenta en ⌊2^{C·min(km/√lg m, k²n lg lg n/√lg n)}⌋ pasos, TM2 Mathlib [VERIFICADO] | Cualitativo sí (Kundu et al. 2-dic); tasas no | Apéndice técnico |
| A5 Hamiltoniano negativo | | | | **Refutado** 3-dic (2612.05927, 2612.06420) | Retirar |

## 3. Detalle por corolario

**B1, B2, B2'.** El preprint de OpenAI (58 pp.) define fuertemente polinomial como «polynomially many steps in m, n, counting exact scalar arithmetic, comparisons and control work». La segunda viñeta del Teorema 11 dice que en un MDP «the step bound is polynomial in the size of the arena and its discrete data even for arbitrary real transition probabilities supplied as scalars»; la §9.2 escribe «minimize Σ xᵢ subject to x ≥ T(x)» y concluye «Theorem 1 solves the LP for arbitrary scalar data». Dos jugadores estocásticos: polinomial en bits; arenas deterministas: fuertemente polinomial. B2 y B2' pierden toda novedad. Lo único no escrito es la cuenta de operaciones: con Li–Tang–Fang (arXiv 2612.15390) O(nm²+m^{50}) y n=|S|, m=|S||A| sale O(|S|³|A|²+(|S||A|)^{50}), que solo mejora la cota de Ye cuando 1/(1−γ) supera el orden de (|S||A|)^{48}. Adler 2013 confirma la equivalencia bajo reducciones fuertemente polinomiales; Adler–von Stengel (1-dic) la simplifican «over any ordered field» sin citar a OpenAI.

**B3, B4, B5.** Nadie los enuncia en 2026; son instancias directas del Teorema 1. Correcciones al memo A: el 1.2965 de Sharma–Vondrák es la cota verificada por computadora (a mano, (10+4√3)/13 ≈ 1.30217); CMSY es determinista. El redondeo de Li usa una distribución continua sobre el parámetro de escala, y la versión «fuertemente polinomial aleatorizada» necesita justificar la discretización. Como los mejores factores actuales usan jerarquías o LPs exponenciales, el corolario queda en factores superados.

**PIT.** Enunciado exacto de KI (STOC 2003, Teorema 31): sea p={p_m} una familia de polinomios multilineales no nulos computable en tiempo exponencial con coeficientes poly(m) y complejidad de circuito s_p(m) sobre Z; sea C un circuito libre de divisiones de tamaño poly(n) que computa f_n de grado total poly(n) y coeficientes poly(n); entonces f_n ≡ 0 se decide en 2^{n^ε} para todo ε si s_p es superpolinomial, y en 2^{polylog n} si s_p ∈ 2^{m^{Ω(1)}}. El abstract habla de «arithmetic formula»; el cuerpo cubre circuitos de grado polinomial. Con s_p(m) = m^{c(log₂ m)^{1/3}} (c existencial, m₀ dependiente de la característica) la cuenta del memo C da 2^{2^{O((log n)^{3/4})}}; hay que rehacerla con el diseño de Nisan–Wigderson y el Lema 30 (Kaltofen). El Lean solo asegura la cota del permanente; la transferencia es clásica e informal. El resultado es «galáctico».

**HN_C ∈ AM.** Koiran prueba HN ∈ RP^NP ⊆ Π₂ en la versión de revista; AM aparece en el abstract del DIMACS TR 96-27. La única entrada de la GRH es el Teorema 9, |S(x)| = O(x^{1/2} log(D xⁿ)), que «relies on GRH through an effective version of the Chebotarev density theorem (Lagarias and Odlyzko, 1977) (in fact, only the effective prime ideal theorem is used)». El cuerpo es Q[X]/(f) con grado hasta exponencial en la entrada; por eso hace falta ERH para ζ_K de todo cuerpo de números, que es lo que enuncia docs/384.md y no cubre la GRH de Dirichlet de Alpöge–Claude. El PDF de ERH de OpenAI (145 pp.) no contiene consecuencias de complejidad. Alderliefste ya aisló que basta un semiplano libre de ceros común (7/8 de Hu o 31/32 de Cureton–Thorner). El catálogo assuming-rh sigue fechado al 22-nov con «ERH-Dedekind: not in general».

**Bürgisser 2000.** La reseña zbMATH confirma: si la hipótesis de Valiant es falsa, las versiones no uniformes de NC y PH coinciden y PH colapsa al segundo nivel; característica cero asume una GRH, que Anthropic lee como la de Dedekind. Con VP≠VNP el antecedente es falso; con ERH el teorema es incondicional. Ninguna lectura acerca P vs NP.

**D1 y D2.** El preprint de ω admite división por funciones racionales y prueba ⌈n^{9/4}/2⌉ compuertas no escalares (Cor. 1.2); el Lean cubre solo programas sin división con identidades formales. La igualdad de exponentes de producto, inversión, determinante y LUP es clásica (Strassen 1969 reduce el producto a invertir una matriz 3n×3n; Baur–Strassen 1983 da la adjunta con factor constante). La cota finita del determinante que el memo A estimó con constante «≈1/10» me sale del orden de 1/(6·3^{9/4}) ≈ 1/71 con esa reducción y factor 3 de Baur–Strassen; depende de la parte informal y hay que recalcularla. OpenAI §2.4 ya escribe «Strassen's conjecture for tight tensors predicts asymptotic rank n² in this case [53, Conjecture 5.3]. Corollary 1.2 gives n^{9/4}». La vacuidad de «ARC ⇒ ¬SCC» no está escrita, pero su interés bajó: Koana–Kumabe–Nederlof refutan la Set Cover Conjecture directamente desde #k-SAT.

**E y A5.** MainResults.lean fija ⌊2^{C·min(k·m/√lg m, k²·n·lg lg n/√lg n)}⌋ con C existencial uniforme en k, máquinas TM2 de Mathlib con alfabetos finitos, contando asignaciones. Las tasas del memo A son ejercicios de codificación sobre esa cota; Kundu et al. dan solo 2^{o(k)}|I|^{O(1)} para Vertex Cover, d-Hitting Set, q-Coloring, Cluster Editing y Max Leaf. A5 debe retirarse: hay 2^{o(n)} para Hamiltonicidad dirigida por contenedores (2^{O(n(log log n)²/√log n)}) y por otra vía (2^{O_δ(n/log^{1/2−δ} n)}), ambas condicionales a los algoritmos de conteo. El argumento del memo A solo mostraba que una codificación concreta no funciona.

## 4. Antecedentes desde octubre de 2026

- 25-oct OpenAI, 27-oct Anthropic: ETH refutada; O(2^{δv}) para IS, VC, colorear, DS. 28-oct Fortnow, 29-oct DeMeo: sin tasas.
- 31-oct Chen–Jiang–Zhu (2611.00994): Exact-One Hitting Set con tasa. 2-nov MIT Hardness Group (2611.02650): sin problemas de grafos concretos.
- 5-nov ECCC TR26-313 Chukhin et al.: PIT de bajo grado ⇒ cotas inferiores (dirección opuesta).
- 23-nov Anthropic VP≠VNP: §1.2 declara no trabajada la consecuencia PIT; cita Bürgisser 2000 con «Dedekind».
- 24-nov OpenAI LP: Teorema 11 y §9.2 (MDP reales, pago medio, juegos estocásticos en bits); Teorema 5 (LCP monótono), Cor. 6 (QP convexa), Cor. 12 (factibilidad tropical). Nada de flujo generalizado, fraccional ni redondeos.
- 24-nov OpenAI ω: Cor. 1.2 y §2.4 (Strassen tight refutada). Sin determinante, inversa, BK ni Pratt. 27-oct ECCC TR26-281 Shpilka: exposición.
- 25-nov (v2 2-dic) Alderliefste, Hexagon 2611.01018: HN ∈ AM desde semiplano libre de ceros. 25-nov ECCC TR26-347 Mazor–Pass. 27-nov Huiberts: LCP, QP, mean-payoff; sin MDP.
- 1-dic Adler–von Stengel (2612.00930). 1-dic Fearnley (2612.02217): OpenAI resuelve parity, mean-payoff, discounted, simple stochastic y Shapley games en tiempo polinomial; sin MDP.
- 2-dic Kundu–Panolan–Saurabh–Xue–Zehavi (2612.03668): sin tasas.
- 3-dic Koana–Kumabe–Nederlof (2612.05927): k-Set Cover en 2^{O(kn log log n/√log n)}, Hamiltonicidad dirigida, Set Cover Conjecture refutada. 3-dic Ajaykrishnan–Lokshtanov–Saurabh–Xue (2612.06420). 3-dic ECCC TR26-359 Raz: no toca nuestros corolarios.
- 6-dic (v2 9-dic) Comin (2612.09645): O(m+n^{175}) mean-payoff, O(m+n^{163}) parity. 9-dic Li–Tang–Fang (2612.15390).
- 11/12-dic OpenAI ERH Dedekind: sin consecuencias de complejidad en el PDF.
- Blogs de diciembre (Fortnow 3, 6, 9; Aaronson 2, 4, 5, 13; Kalai 9): nada sobre PIT, Koiran, MDP ni determinante. ECCC TR26-200 a 373 y Hexagon dic-2026 (245 trabajos): nada.

## 5. Venue y plan

1. **Nota principal (ECCC, luego IPL o SIGACT News):** «Explicit deterministic PIT from the quasi-polynomial permanent bound». Teorema 31 de KI con parámetros explícitos, dependencia de c y m₀, versión sobre cuerpos finitos grandes, y la observación de que toda disyunción tipo KI se resuelve del lado algebraico (Cor. 5a del memo C). Única pieza que la fuente declara abierta. 6–8 semanas.
2. **Nota de auditoría (IPL o ECCC):** «Which Riemann hypothesis does complexity theory need?»: Koiran, Bürgisser 2000, Koiran–Perifel, grafo Dirichlet / Dedekind / Hecke y qué artefacto Lean cubre cada uno; incluir las vacuidades de BK/Pratt y Bürgisser. 4–6 semanas.
3. **Operations Research Letters:** no recomendado; B2 ya está en OpenAI. A lo sumo una nota técnica de dos páginas sobre B3 y B4 citando el problema abierto de Végh y Olver–Végh.
4. **Tasas explícitas (E):** apéndice del catálogo; retirar A5 y citar los dos artículos del 3-dic.

## 6. Riesgos

- Todo hereda «kernel-checked, human review pending»; lo de Dedekind descansa en un Lean con un día de exposición y conteo de sorries no visible en docs/384.md.
- Lo que use datos reales (B1–B5, MDP reales) descansa en la parte informal del LP; enunciar con racionales y marcar la versión real como informal.
- KI exige grado y coeficientes polinomiales; la constante c es existencial, así que la O del doble exponente no es explícita.
- ω: el Lean no cubre divisiones ni la cota finita; la constante 1/71 frente a 1/10 exige recálculo.
- Novedad frágil: seis «After ETH» en diez días; el PIT explícito puede aparecer de otros en semanas. Publicar primero en ECCC.
- No leí la versión de revista de KI, ScienceDirect devolvió 403 para Bürgisser 2000 y la página de Kabanets en SFU no respondió.

## 7. Fuentes

Primarias leídas: openai/math `preprints/.../paper.pdf` de LP, ω, ERH y VP≠VNP; `lean/docs/380.md`, `107.md`, `384.md`; anthropics/formal-math `vp-vnp/paper.pdf`, `Statement.lean`, `Challenge.lean`, `README.md`, `eth/MainResults.lean`, `eth/README.md`; KI STOC 2003 (cs.montana.edu p355-kabanets.pdf; el PDF ECCC TR02-055 no se pudo extraer); Koiran 1996 (cs.uwaterloo.ca K96-HN-PH.pdf); Adler 2013 (adler.ieor.berkeley.edu lp_zsg_2012.pdf); arXiv abs 1008.0530, 1309.2729, 1807.09735, 2406.06217 (parcial), 2612.00930, 2612.02217, 2612.03668, 2612.05927, 2612.06420, 2612.07599, 2612.09645, 2612.15390, 2611.02650; hexagonmath.org 2611.01018v2 y list/2612; eccc.weizmann.ac.il year/2026 y report/2002/055; blogs de Fortnow (2026/11, 2026/12), Aaronson (202612), Kalai (2026/12), Huiberts (hirsch); github RiskAverseTech/assuming-rh; Crossref y MaRDI para Bürgisser 2000; arXiv list cs.CC, cs.DS, math.OC 2026-12.

Secundarias: INFORMS (Ye 2011, Post–Ye 2015, d'Epenoux 1963); SIAM (Denardo–Fox 1968); dblp (IPZ 2001); bibliografía TCS (Baur–Strassen 1983); arXiv 2310.11926, 2311.02774, 2404.04987; arXiv 1412.0681 (CMSY); UFL-IC2013 (Li); arXiv 2610.02131 (Zhong–Ye).
