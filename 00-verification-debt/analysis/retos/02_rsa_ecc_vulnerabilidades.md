# Reto 02. RSA y curvas elípticas frente a lo que la IA demostró en 2026: ¿hay alguna vulnerabilidad demostrada con cómputo clásico?

Memo, 13 de diciembre de 2026. Alcance: RSA y criptografía de curva elíptica (ECC) atacadas con computación clásica actual, a la luz de los resultados de OpenAI, Anthropic y Alpöge, más dos actores que aparecieron en la búsqueda y tocan RSA directamente: Google DeepMind y Google Research (Cogentic). La criptografía poscuántica y el ataque cuántico de Anthropic a retículas quedan fuera; se mencionan en una frase para delimitar. Marcas: [V] leí la fuente primaria o lo verifiqué por cómputo propio; [S] tomado de una fuente secundaria o de un resumen de búsqueda; [I] inferencia propia; [M] de memoria, pendiente de verificar.

## 1. Veredicto

No. Al 13 de diciembre de 2026 ningún resultado demostrado por IA rompe ni debilita de forma pública y verificable RSA-2048, P-256, Curve25519 ni secp256k1 con cómputo clásico. Lo que sí existe, por niveles:

**(i) Ataque práctico contra parámetros desplegados: ninguno público.** Los hechos más cercanos son récords de cómputo con algoritmos conocidos: RSA-260 (3 de septiembre, Cognition, GNFS en GPU) y RSA-896 (19 de septiembre, Stephen Weis con Claude, unas 2,048 GPU), ambos sin mejora del tiempo del NFS [S]; y la reproducción por DeepMind del cálculo de raíces e-ésimas módulo un N de 1024 bits con oráculo de firma, en 391 años-núcleo frente a 1,380, «with the same algorithm, polynomials and bounds» [V]. Nada toca 2048 bits. Para curvas no hay una sola clave P-256 o secp256k1 recuperada en público: «Nobody has published a method that reaches a curve in deployed use or recovered such a key in a public test» [S, Ivezic, 7-dic].

**(ii) Mejora asintótica demostrada de un algoritmo de ataque: sí, cuatro líneas, todas galácticas.** (a) ECDLP sobre F_p en tiempo esperado 2^{O(b/(log b)^{1/4})} (Akshima, Bacho, Huang, Kiltz, Nishaburi, Nooripoor, Tittelbach y Wiedijk; Bochum y MPI-SP; v0.1 del 28-oct, v1.0 del 2-dic; ePrint 2026/3187 aprobado el 9-dic). Es condicional al Teorema D.1 de OpenAI (contracción de tensores booleanos, p. 53 del preprint de ETH, no formalizado; «The manuscript is under external review»). Los autores: «Our result is asymptotic and conditional, and the algorithm is galactic»; el ahorro aparece solo con redes de al menos 2^{2^17} aristas; el cruce con Pollard rho queda en log₂ b ≈ 10^15; «For curves such as P-256 and Ed25519, our analysis therefore gives no improvement over Pollard's rho algorithm» [V]. Variantes: Kaarelson (Claude Opus 5.5 en bucle de agente; p^{2/m+o(1)}; cruce en log₂ log₂ p ≥ 6.3·10^7) [V] y Liu, Zhang y Ren (ePrint 2026/3020, determinista, corregido por Saroha en 2026/3145) [S]. (b) Factorización determinista en N^{o(1)} (Rudich y Rousseau, 28-oct, Lean generado por Claude, los autores no leyeron la prueba) y en 2^{O(n/√log n)} (Shunia, 31-oct, sin Lean, usa el Teorema D.1); el récord determinista previo era N^{1/5+o(1)}. Es derandomización, no ataque: el NFS aleatorizado sigue siendo exponencialmente más rápido [V]. (c) DeepMind, 5 y 6-nov: exponente del problema de raíz afín (firma PKCS#1 v1.5 con digest de 32 bytes, con oráculo) de L_N[1/3, 1.8171] a L_N[1/3, 1.5803] bajo las heurísticas estándar del NFS; y «fan factories»: cada entero adicional de 1024 bits a 1/58 del costo del NFS tras una precomputación, 30 veces menos que MNFS. Los autores: «Our results don't threaten deployed cryptosystems today that are based on 2048-bit and larger RSA» [V]. (d) Cogentic (Google Research, 25-nov): factorización incondicional Las Vegas en L_N[1/3, 105]; la constante es unas 55 veces la del NFS heurístico (1.923); el Lean «will be released in a companion submission» [V]. Ninguna de las cuatro cambia el costo de atacar una clave en uso.

**(iii) Rigorización de análisis heurísticos o condicionales, sin cambio de tiempo: sí.** Con la GRH de Dirichlet certificada (Alpöge y Claude, 20-nov): test de Miller determinista, cota de Bach y Sorenson para el menor primo en una progresión (generación de primos), derandomización de Jeřábek (Factoring ∈ PPA ∩ PPP), no residuos de Ankeny y Bach. Ninguna es un ataque; FIPS 186-5 no cambia. Con la ERH de Dedekind y Hecke de OpenAI (12-dic; verificada por kernel; fidelidad de enunciados sin revisión humana): cotas de generadores de grupos de clases (Bach, Hafner y McCurley), Chebotarev efectivo (Lagarias y Odlyzko; Serre) y la autorreducibilidad aleatoria del ECDLP dentro de una clase de isogenia (Jao, Miller y Venkatesan 2005) [M]. Son garantías de corrección, no capacidades del atacante. Si la prueba de Cogentic se confirma, sería la primera cota L[1/3] demostrada para factorizar (la mejor demostrada era L_N[1/2, 1] de Lenstra y Pomerance, 1992 [M]) y la única rigorización de 2026 que toca el algoritmo de ataque mismo.

**(iv) Señales institucionales sin prueba pública: sí, y son el único indicio de una debilidad real en ECC.** NSA (aviso fechado 1-dic, prensa 2-dic), ONCD, NSA y CISA (2-dic), Chrome (3-dic), Mozilla (3-dic), OpenAI y Anthropic (5-dic), Ethereum Foundation (6-dic) y el NYT (7-dic, fuentes anónimas). Ninguna fuente primaria nombra un algoritmo, una curva ni un tamaño de clave. La atribución a curvas de 256 bits descansa en una inferencia por exclusión del inventario de la NSA (Valsorda), en una «fuente confiable» de Schneier y en filtraciones anónimas al NYT. No existe paper, método ni demostración pública. Mozilla lo dice sin rodeos: «The nature of the discoveries has not been disclosed to Mozilla» [S].

**secp256k1** (Bitcoin, Ethereum): mismo veredicto, con detalle propio en la sección 8. Ningún resultado demostrado la toca; el único vínculo nominal (el cuerpo Q(√−3) en las familias 003 y 029 de OpenAI) no es un puente al logaritmo discreto; las señales (iv) la alcanzan solo por ser una curva de 256 bits.

Respuesta corta a la pregunta de Luis: lo demostrado en 2026 no da ninguna vulnerabilidad de RSA ni de ECC. Lo que preocupa a las agencias (S2) no está demostrado en público. Un artículo que «publique cuáles son» las vulnerabilidades no tiene materia prima; el artículo publicable es el ledger de niveles de evidencia (sección 10).

## 2. Delimitación

El proyecto `lattices` de Anthropic (30-nov) es un algoritmo cuántico contra retículas estructuradas, y la declaración conjunta del 5-dic afirma que las nuevas debilidades «do not affect NIST's post-quantum standards» y son «unrelated to Anthropic's recent papers on lattice cryptography»; nada de eso toca RSA ni ECC y queda fuera de este memo (ver `analysis/implications/12_lattices_post_quantum_crypto.md` y `analysis/antecedentes/05_pqc_ataque_galactico.md`). La única intersección entre retículas y curvas con cómputo clásico, los ataques de nonces en ECDSA, se trata en la sección 8.4.

## 3. Qué hay en el corpus de OpenAI

Método: barrido de `data/raw/openai_math/CONTENTS.md` (379 familias, 748 manuscritos) con unos 45 términos (factoring, factorization, discrete log, elliptic, isogeny, class group, class number, Coppersmith, NFS, index calculus, RSA, Diffie, pairing, MOV, anomalous, Semaev, Weil descent, point decomposition, Schoof, Sato-Tate, Lang-Trotter, Koblitz, Cohen-Lenstra, Hasse, Chebotarev, Pollard, Lenstra, ECM, smooth, Siegel, primitive root, primality, L-function, Hecke, Artin, quantum, Shor, subexponential, cryptograph) cruzado con `families.csv` (lean_doc, n_formalized_manuscripts) y `manuscripts.csv` (exposure). Salida completa en el scratchpad `reto2/corpus_scan.txt`.

Hallazgo central: ninguna familia del corpus menciona logaritmo discreto, NFS, ECM, Coppersmith, Pollard, index calculus, MOV, Semaev, isogenias como ataque ni la palabra «cryptography». Las familias que tocan de lejos RSA o ECC:

| Fam. | Título | Fecha | Lean | Expos. máx | Qué reclama | Qué toca de RSA/ECC |
|---|---|---|---|---|---|---|
| 378 | Disproof of the Exponential Time Hypothesis | 17-oct, rev. 25-oct (R2) | sí (1/1), pero solo la cota de conteo más débil 2^{O(n (log log n)²/√log n)}; `lean/docs/378.md` no mapea el Teorema D.1 ni lo menciona | 0 | #k-SAT en (n+m)^{O(1)} 2^{n/(log n)^{1/2+o(1)}}. Motor: Teorema D.1 (p. 53), contracción de redes de tensores booleanos con s aristas y grado ≤ s^{9/10} en (s+L)^{O(1)} 2^{O(s/√log s)} | Indirecto y decisivo: es el motor de la línea ECDLP y de la factorización determinista de terceros. El preprint no menciona criptografía, factorización ni logaritmos [V, pdftotext] |
| 279 | Exact quantum factoring over a fixed finite gate set | 25-sep (R1) | familia sí; manuscrito 0/1 | 1 | Familia uniforme de circuitos cuánticos polinomiales que factoriza todo N con probabilidad 1, con un conjunto fijo de puertas | Cuántico; fuera del alcance clásico. Derandomiza a Shor, no abarata su costo |
| 142 | Deterministic polynomial factorization over prime fields | 4-oct (R1) | no | 6 | Factoriza polinomios sobre F_p en tiempo ((n+1) log p)^{10^12} | No: polinomios, no enteros (ver `antecedentes/10`) |
| 029 | Primitive roots for every admissible integer base | 4-oct (R1) | no (0/2) | 6 | Artin para toda base admisible; franja libre de ceros uniforme Re s > 1 − 10^{-6} para L de Hecke de orden finito sobre ciclotómicos con ζ₁₂ | Solo como insumo de 142; sin Lean. Sobre Q(√−3) ver sección 8.2 |
| 003 | The quasi-Riemann hypothesis | 30-sep, 1-oct, 5-oct | sí (2/3) | 1 | Re s > 7/8 libre de ceros para L de Dirichlet y para L de Hecke de orden finito sobre Q(√−3) | Superada por 384. Sobre Q(√−3) ver sección 8.2 |
| 384 | The extended Riemann hypothesis for Dedekind zeta functions | 11-dic (R5) | sí (1/1), kernel | 0 | ERH para ζ_K de todo cuerpo de números y L de Hecke de orden finito | Garantías de nivel (iii); ningún ataque (sección 6) |
| 383 | Diophantine problems (abc, Vojta, Zilber-Pink) | 11-dic (R5) | sí (3/3) | 0 | abc sobre todo cuerpo de números; Vojta truncado efectivo; «We do not claim effective error constants» en los Teoremas B y C | Granville y Stark (2000) necesitan abc uniforme y explícita en el discriminante para excluir ceros de Siegel; el manuscrito no la da efectiva (memo 04). Sin consecuencia criptográfica |
| 002, 006, 030, 004 | BSD de corango bajo; Goldfeld; modularidad sobre cuadráticos imaginarios; Hilbert 10 sobre Q | oct (R1) | no | 4 a 5 | Rangos, L-funciones y modularidad de curvas sobre Q | Ninguna: el ECDLP vive en E(F_p); rango y conductor sobre Q no intervienen |

Sobre el punto (d) del encargo, algoritmos nuevos de la propia IA para factorizar o para logaritmos: dentro del corpus de OpenAI no hay ninguno clásico (279 es cuántico). Fuera del corpus, los algoritmos de 2026 con autoría declarada de IA son Rudich y Rousseau (Claude, Lean), Kaarelson (Claude), DeepMind (dos agentes; AMR y fan factories; «Two cooperating AI agents designed, ran and debugged this computation in under four days») y Cogentic (Gemini 4; «There was no human interaction other than the initial prompt»). Detalle en la sección 5.

## 4. Tabla: resultado 2026 → qué toca de RSA/ECC

| Resultado 2026 | Verificación | RSA | ECC | Nivel |
|---|---|---|---|---|
| RH y GRH de Dirichlet (Alpöge y Claude, 20-nov) | Certificado (Lean FRO para RH; Sutherland y Rubinstein para GRH-Dirichlet) | Miller determinista Õ(log⁴ n) y Bach y Sorenson (menor primo en progresión ≤ 2(q log q)²) incondicionales: generación de claves, no ataque. Jeřábek derandomizado: Factoring ∈ PPA ∩ PPP, ubicación en clases de complejidad, sin algoritmo. Nada sobre NFS, ECM ni Pollard | No residuo cuadrático < 2 ln² p: Tonelli y Shanks determinista (raíces cuadradas para descompresión de puntos). Nada sobre rho, MOV ni index calculus | (iii) |
| ERH de Dedekind y Hecke (OpenAI 384, 12-dic) | Kernel-checked; fidelidad sin revisión; enunciados de Hecke y Artin existenciales (memo 01) | Hafner y McCurley, Buchmann: grupos de clases de cuerpos cuadráticos; rigoriza parámetros de criptografía de grupos de clases de orden desconocido (CL, VDF), no RSA | Jao, Miller y Venkatesan 2005: los grafos de isogenias entre curvas ordinarias con el mismo anillo de endomorfismos son expansores bajo GRH para L de Hecke de caracteres del grupo de clases; el ECDLP es igual de difícil en toda la clase [M]. Serre: Chebotarev efectivo para cuerpos de división [M]. CSI-FiSh y de Boer, Pellet-Mary y Wesolowski: isogenias supersingulares, no ECC clásica | (iii) |
| abc y Vojta (OpenAI 383, 12-dic) | Kernel-checked; constantes tipo torre | Ninguna (Granville y Stark no se activa) | Ninguna | ninguno |
| Schanuel (OpenAI) | fuera del perímetro Lean | Nada | Nada | ninguno |
| ETH falsa (OpenAI 378; Anthropic, Hexagon 2610.00577; Mazor y Pass, ECCC TR26-347) | 378 Lean solo para la cota débil; Teorema D.1 sin Lean; Anthropic «formalized in Lean 4» | ETH falsa por sí misma es irrelevante para factorizar (da 2^{o(n)} para SAT). Pero el Teorema D.1 es el motor de la factorización determinista N^{o(1)} (Rudich y Rousseau) y 2^{O(n/√log n)} (Shunia): derandomización galáctica | El Teorema D.1 es el motor del ECDLP subexponencial 2^{O(b/(log b)^{1/4})} (Bochum; Kaarelson; Liu, Zhang y Ren). Condicional y galáctico; la maquinaria de conteo de Anthropic da la misma cota (nota 4 de Bochum) | (ii) condicional |
| VP≠VNP, ω = 9/4 (OpenAI) | varios | Nada práctico; el álgebra lineal del NFS es dispersa y usa Wiedemann por bloques | Nada | ninguno |
| Retículas (Anthropic, 30-nov) | Lean sin Palomar | No | No (ver 8.4 para nonces ECDSA) | fuera |
| DeepMind AMR (6-nov) y fan factories (5-nov) | «standard heuristics of NFS analyses»; identidades algebraicas en Lean 4 | Oráculo de firma RSA-1024: por raíz L[1.8171] → L[1.5803]; lote: 1/58 del NFS por entero extra; «don't threaten ... 2048-bit» | No | (ii) heurístico |
| Cogentic, factorización L_N[1/3, 105] (25-nov) | Lean «will be released»; sin revisión externa | Primera cota L[1/3] demostrada si se confirma; 105 frente a 1.923: sin efecto práctico | No | (iii) si correcto |
| Cogentic, DLP en característica fija (25-nov) | Igual | No | No: F_{p^n}^× con p fijo; sin uso desplegado desde 2014 | (ii) en régimen sin uso |
| S2: NSA, ONCD y CISA, Chrome, Mozilla, OpenAI y Anthropic, EF, NYT (1 a 8-dic) | Sin prueba pública | No señalado («They are not calling out RSA», Valsorda; «RSA is still acceptable», Bellovin) | Señalado por exclusión: quedan P-384 y P-521; P-256, X25519 y Ed25519 no | (iv) |
| **secp256k1** (resumen de la sección 8) | Parámetros verificados por cómputo [V]; ningún resultado 2026 la nombra | No aplica | (i) nada; (ii) solo la línea galáctica genérica de Bochum, que no la nombra; (iii) nada: su clase de isogenia con End = Z[ω] tiene h(−3) = 1 y Jao, Miller y Venkatesan es vacío; (iv) alcanzada solo por ser de 256 bits; Bitcoin Core propuso el 9-dic un tipo de salida con firmas hash o P-521 [S] | (iv) por arrastre |

## 5. (a) Factorización entera y logaritmo discreto, algoritmo por algoritmo

### 5.1 Factorización entera

- **NFS.** Heurístico desde 1993 (Lenstra, Lenstra, Manasse y Pollard; Coppersmith). Ni OpenAI, ni Anthropic, ni Alpöge tocaron su análisis. DeepMind bajó exponentes en dos variantes bajo «the standard heuristics of NFS analyses» [V]: con oráculo de firma (AMR) y en lote (fan factories, por entero adicional L[1/3, 1.793] con presupuesto de una factorización, frente a L[1/3, 1.902] de MNFS). Cogentic reclama L_N[1/3, 105] con «no unproven number-theoretic hypotheses» [V]. Nada mueve el costo de RSA-2048; a 2048 bits la fórmula de Cogentic queda por encima de la división por tentativa [S].
- **ECM.** Lenstra 1987: tiempo L_p[1/2, √2] bajo la conjetura de que los enteros del intervalo de Hasse (p+1−2√p, p+1+2√p) son tan suaves como los enteros aleatorios de ese tamaño. RH y GRH controlan primos en intervalos de longitud del orden √x log x; no controlan la densidad de números suaves en intervalos cortos [I]. Ningún resultado de 2026 lo toca. Sigue siendo heurístico.
- **Pollard rho y p−1.** Genéricos; nada en 2026.
- **Coppersmith y raíces pequeñas.** DeepMind AMR es la rama Joux, Naccache y Thomé (2007): raíces e-ésimas tras una fase offline con oráculo. Mejora heurística, modelo con oráculo, 1024 bits. Nada de OpenAI, Anthropic ni Alpöge.
- **Claves débiles** (primos cercanos, ROCA, factores compartidos). Nada en el corpus ni en la búsqueda.
- **Generación de primos.** Miller determinista (Alpöge) y menor primo en progresión (Bach y Sorenson 1996; Lamzouri, Li y Soundararajan 2015) incondicionales: garantizan primos con condiciones de congruencia bajo cotas explícitas. FIPS 186-5 usa Miller y Rabin con rondas fijas y Shawe-Taylor; sin cambio normativo (memo 02). Qin y Sun (arXiv 2612.17054) siguen escribiendo «under GRH».
- **Determinista.** Rudich y Rousseau, Hexagon 2610.00600 (28-oct): menor factor primo en N^{o(1)}; «the ideas and the Lean proof were generated by AI (Claude Opus 5.5, Anthropic)»; cota C_k 2^{n/k} para cada k; constantes «astronomically large» [V/S]. Shunia, Hexagon 2610.00711 (31-oct): factorización completa en 2^{O(n/√log n)} y espacio polinomial, «establishes the bound conjectured by Rudich and Rousseau», usa el teorema de contracción de OpenAI y la codificación de multiplicación de Bochum; «Primarily AI-generated»; sin Lean [V]. Cogentic: divisor no trivial en L_N[3/4, o(1)] [S]. Récord anterior: N^{1/5+o(1)} (Harvey 2021) y N^{2/9+o(1)} (Hittmeir) [S]. Para RSA no importa: el atacante usa aleatoriedad y el NFS es L[1/3].

### 5.2 Logaritmo discreto en F_p^×

- NFS para DLP y Joux-Lercier: heurísticos; nada en 2026.
- Característica fija (F_{2^n}, F_{3^n}): Cogentic reclama exp((2+o(1))(ln n)²/ln ln ln n) = (p^n)^{o(log n)}, Las Vegas, incondicional, sin factorizar p^n − 1 [V README]. Mejoraría el cuasi-polinomial demostrado de Kleinjung y Wesolowski [M]. Régimen sin uso desplegado desde los ataques de Joux y de Barbulescu, Gaudry, Joux y Thomé (2013 y 2014).
- Liu, Zhang y Ren cubren F_p^× con 2^{O(b/√log log b)} determinista y condicional [S].

### 5.3 ECDLP

- **Pollard rho.** Intacto; es el costo de referencia, «roughly 2^128 group operations» para P-256 [V Bochum].
- **MOV y Frey-Rück.** Incondicionales; nada nuevo. BN254: la Ethereum Foundation (Drake y Sanso, 6-dic) lo declara «insecure, including against classical, non-quantum attackers», sin paper ni detalle matemático (ni grado de inmersión, ni TNFS, ni F_{p^12}) [V]. Su debilidad conocida es el DLP en F_{p^12} vía TNFS (Kim y Barbulescu 2016, unos 100 bits [M]; Buterin: «~78 bits» [S]). No se ha publicado un ataque nuevo; la conexión con S2 es inferencia de prensa.
- **Anómalas** (Smart; Satoh y Araki; Semaev). Incondicional; nada.
- **Index calculus y polinomios de sumación (Semaev 2004).** Hasta 2026 no existía algoritmo subexponencial sobre F_p. La línea de Bochum es exactamente index calculus con bases de factores hasheadas al azar: la búsqueda de relaciones (descomposición de puntos) se codifica como red de tensores booleanos y se resuelve con el Teorema D.1; la curva entra solo por codificaciones de O(b) aristas de pertenencia y suma. Resultado 2^{o(b)} pero no 2^{O(b^{1−ε})}; «There is no contradiction with the generic lower bound, because the algorithm computes on the coordinates of points». Sobre tamaños prácticos: «elliptic curves may still behave generically at practical sizes even though their coordinate representation permits an asymptotic speedup» [V]. Lean de Bochum (apéndice D.5): «Nothing is executable»; redes y constantes «chosen from existence proofs»; el solucionador de contracción es una hipótesis del enunciado [V].
- **Isogenias entre curvas ordinarias.** Jao, Miller y Venkatesan: autorreducibilidad aleatoria bajo GRH de Hecke; nivel (iii) con la capa de OpenAI; no es ataque [M].
- **Descenso de Weil y GHS.** Solo cuerpos de extensión; nada.

## 6. (b) RH y GRH certificadas y la seguridad de RSA y ECC

La separación del memo 01 aplica aquí: la GRH certificada por Alpöge cubre solo L de Dirichlet; todo lo que pasa por grupos de clases, Chebotarev de cuerpos no abelianos o cuerpos de Kummer depende del reclamo de OpenAI (384), cuyos enunciados de Hecke y Artin son existenciales y no tienen revisión humana.

**Capa A (certificada).**
- Generación de primos de RSA. Bach y Sorenson (parte racional) y LLS: el menor primo p ≡ a (mod q) satisface p ≤ 2(q log q)² y p ≤ (φ(q) log q)². Consecuencia: las variantes de «primos con condiciones» (p ≡ 3 mod 4, factores grandes de p−1 como en X9.31) tienen garantía explícita de existencia. Efecto práctico: ninguno; la densidad de primos bastaba y FIPS 186-5 no menciona hipótesis de Riemann [V memo 02].
- Miller determinista: Õ(log⁴ n), del orden de 1 a 4 millones de bases a 1024 y 2048 bits; ningún estándar lo adoptará (memo 02).
- Jeřábek 2016: las reducciones de Factoring a PPA y PPP se derandomizan con GRH_q (caracteres cuadráticos), hoy teorema. Dice dónde vive factorizar en TFNP, no cómo factorizar.
- No residuo de Ankeny y Bach (< 2 ln² p): raíces cuadradas determinísticas, útiles para descompresión de puntos y hashing a curvas; no afectan la dureza del ECDLP.

**Capa O (solo reclamo de OpenAI).**
- Número de clases y generadores del grupo de clases (Bach Teorema 4; Hafner y McCurley; Buchmann). Afecta a la criptografía de grupos de clases de orden desconocido (CL, VDF de Wesolowski) y a los parámetros de Hamdy y Möller, no a RSA ni a ECC [V memo 01].
- Órdenes de grupos de curvas. Hasse y Weil es incondicional desde 1933 (|#E(F_p) − p − 1| ≤ 2√p); Sato-Tate es teorema para curvas no CM sobre Q (Taylor y coautores) [M]. Lo que sigue condicional o abierto no se mueve con Dirichlet: la conjetura de Koblitz (infinitos primos con #E(F_p) primo) y Lang-Trotter siguen abiertas; las cotas superiores bajo GRH (Murty, Murty y Saradha; Cojocaru) y el Chebotarev efectivo de Serre para los cuerpos de división Q(E[ℓ]) requieren RH para zetas de Dedekind de cuerpos no abelianos, es decir, la familia 384 [M/I]. Nada de esto es un ataque; son cotas de distribución.
- Isogenias ordinarias: Jao, Miller y Venkatesan (2005) prueban, bajo GRH para L de Hecke de caracteres del grupo de clases de órdenes cuadráticos imaginarios, que el grafo de isogenias de grado pequeño entre curvas con el mismo anillo de endomorfismos es expansor, luego el ECDLP es igual de difícil en toda la clase [M]. Con 384 (si la fidelidad se sostiene) el resultado se vuelve incondicional. Es una garantía de uniformidad, favorable al defensor.
- Lenstra y el ECM: la heurística de Lenstra es sobre números suaves en el intervalo de Hasse; no es una hipótesis de Riemann y ningún resultado de 2026 la toca [I].

**Sin capa alguna.** NFS, Pollard rho, MOV, anómalas, Weil descent, Coppersmith, claves débiles: nunca dependieron de RH ni de GRH; nada cambia.

## 7. (c) El choque S2: qué dicen exactamente las fuentes y qué prueba pública hay

| Fecha | Actor | Texto o dato | Fuente |
|---|---|---|---|
| oct / nov | Anthropic / OpenAI | Según el NYT (anónimas): Anthropic halló la debilidad en octubre y OpenAI la replicó en noviembre; «serious mathematical attack» sobre ECC; «the weakness only affects a weaker version of the standard»; «does not require quantum computers»; la severidad «could not be determined» | [S] The Block 8-dic citando NYT |
| 30-nov | Kobeissi (X) | «Yes, there is a result. Yes, it's very significant»; «entirely discovered by prompting Claude»; «the result does not concern RSA» | [S] TNW |
| 1-dic (PDF) / 2-dic (prensa) | NSA, «Immediate Actions to Push Toward Post-Quantum» (PP-26-4956 según el memo 05; el número no aparece en la web) | Inventario: «elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA»; «Verify the use of RSA 3K or P-384 as the base size for roots»; nota: «2K may be required for legacy support in certain instances»; híbridos «according to IETF RFC 10024»; motivo: «recent discoveries» de «Frontier SI companies». No nombra algoritmo roto | [S] vía Valsorda, Schneier y Bellovin; PDF en media.defense.gov con 403 |
| 2-dic | ONCD, NSA, CISA | «Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities»: modelos «frontier» resolvieron problemas matemáticos abiertos «with implications for cryptographic systems»; «do not present an immediate and widespread threat to that cryptography». Sin algoritmos, sin curvas, sin empresas | [V] cisa.gov |
| 2-dic | Valsorda | «256-bit elliptic curves (P-256 and Curve25519/X25519/Ed25519) are likely broken or significantly weaker than we thought»; «They are not calling out RSA»; el ataque es probablemente clásico porque no se menciona un CRQC. Es lectura por exclusión, no dato | [V] words.filippo.io |
| 3-dic | Schneier | «This implies a break to elliptic curve systems»; actualización: «I just heard from a reliable source that ECC P-256 was broken. I don't know the details (and they matter), but other things are safe (for now)» | [V] schneier.com |
| 3-dic | Bellovin | «some elliptic curves are no longer considered strong enough»; «Somewhat more surprising: RSA is still acceptable»; infiere que «the AI systems have not made any progress on factoring» | [V] cs.columbia.edu/~smb |
| 3-dic | Chrome Security Team | «As of March 15, 2027, Chrome intends to stop trusting Certification Authority (CA) keys using ECDSA P-256 (secp256r1)»; motivo: «emerging attacks», «increased urgency»; recomienda migrar claves de servidor fuera de P-256 y X25519MLKEM768. Ningún algoritmo declarado roto | [V] blog.google |
| 3-dic | Mozilla (Jackson y Schanck) | «The nature of the discoveries has not been disclosed to Mozilla, but we understand there has been a substantial advance in classical cryptanalysis of at least one widely deployed public-key cryptosystem»; Firefox «promote the use of the stronger P-384 elliptic curve ahead of X25519 and P-256 where hybrid PQ is unavailable» | [S] HN y The Register; post primario no localizado |
| 3-dic | Cloudflare | «AI-accelerated research has given us a second reason, and a reason to move faster»; mueve «every system that depends on RSA or elliptic curve cryptography»; 2029 → 2027. Ningún algoritmo declarado roto | [V] blog.cloudflare.com |
| 4 y 5-dic | Kobeissi | «everything points to 128-bit security elliptic curves being partially weakened without being broken outright»; aplica a P-256 y curvas de ese nivel | [S] Ivezic |
| 5-dic | OpenAI y Anthropic | «found weaknesses in some of the cryptography that protects the internet»; «These findings do not affect NIST's post-quantum standards and they aren't an immediate threat to the public»; «are not publishing our methods or exact discovery timelines»; migración propia «to the first half of 2027». No nombra curvas, RSA, logaritmo ni factorización | [V] anthropic.com |
| 5-dic | Aaronson, «BQP lives another day!» | «the new weaknesses almost certainly affect elliptic curve cryptography»; «whether they also affect RSA and Diffie-Hellman is less clear»; «does something classically that was only previously known to be doable quantumly»; en comentarios, como hipótesis: «Even if what OpenAI and Anthropic have is 'merely' (let's say) an improvement from √N to N^{1/3} for elliptic curve discrete logarithms»; «I don't know whether there are any improvements whatsoever for factoring». Dan Roberts (OpenAI) negó que exista prueba de P=BQP | [V] scottaaronson.blog |
| 5-dic | Costos rumoreados | Bünz: «$12 million or more per key»; Guillemet (Ledger): «$860 billion» en GPU rentadas, asumiendo unas 2^85 operaciones; Menezes: «about the cube root of the group size». Todo sin método | [S] Ivezic |
| 6-dic | Ethereum Foundation (Drake y Sanso) | «BN254 should now be treated as insecure, including against classical, non-quantum attackers»; «Ethereum L1 is not at risk»; retirar fondos de Tornado Cash «in the coming weeks». Sin paper, sin cifra, sin mención a Anthropic u OpenAI | [V] blog.ethereum.org |
| 9-dic | Diez desarrolladores de Bitcoin | Propuesta de un nuevo tipo de salida gastable con SHRINCS (firma basada en hash), firmas P-521 o ambas; motivo: «confidence in the discrete logarithm problem for secp256k1 is weakening» | [S] crypto.news, cryptobriefing |
| 30-nov y después | CIRG | Solo la declaración sobre retículas; nada sobre ECC | [V] cirg.org |
| al 13-dic | NIST | Ninguna declaración sobre descubrimientos criptográficos recientes; IR 8547 final del 27-oct es lo último | [S] búsqueda |

**Prueba pública: ninguna.** No hay preprint, ePrint, código, clave recuperada ni demostración. Las únicas fuentes que afirman la curva (P-256) son una «fuente confiable» anónima (Schneier), anónimas del NYT y una inferencia por exclusión (Valsorda). Las fuentes primarias (NSA, ONCD y CISA, Chrome, Mozilla, OpenAI y Anthropic, EF) no nombran algoritmo. Mozilla declara que no conoce la naturaleza del hallazgo. Para un artículo esto es un hecho reportable: la primera migración coordinada de la historia de la criptografía de clave pública motivada por un resultado que ningún actor público ha visto.

**Lectura propia [I].** La hipótesis más consistente con todas las señales es una mejora clásica del ECDLP por debajo de √N que no afecta a P-384 ni a P-521 en términos prácticos, y que no se extiende a RSA (la NSA conserva RSA-3072 e incluso RSA-2048 «legacy»). Eso es compatible con la rama index calculus con estructura (Bochum) pero con constantes mucho mejores de las publicadas, o con otra idea. Nada de esto está demostrado en público y el memo no lo afirma.

## 8. secp256k1: la curva de Bitcoin y Ethereum

**Veredicto.** Ningún resultado demostrado por IA en 2026 toca a secp256k1. Ninguno de los papers de OpenAI, Anthropic, Alpöge, Bochum, DeepMind o Cogentic la nombra (verifiqué el texto de Bochum: cero menciones a secp256k1, Koblitz, Bitcoin o endomorfismo) [V]. El único vínculo con el corpus de OpenAI es nominal: el cuerpo Q(√−3) de las familias 003 y 029 es el cuerpo de multiplicación compleja de la curva, pero las L de Hecke de orden finito sobre ese cuerpo no controlan el grupo E(F_p) ni dan algoritmo alguno. Las señales institucionales (iv) la alcanzan por ser una curva de 256 bits, no por nada específico suyo. El 9-dic desarrolladores de Bitcoin propusieron un tipo de salida con firmas hash o P-521 por «confidence ... weakening» [S], una reacción a (iv), no a una prueba.

### 8.1 Parámetros y estructura

Verificado por cómputo propio (script `secp256k1_check.py` en el scratchpad; Miller y Rabin con 40 rondas; aritmética entera exacta) salvo donde se marca:

- Ecuación y = x³ + 7 sobre F_p con p = 2^256 − 2^32 − 977; a = 0, b = 7; p primo; p ≡ 1 (mod 3) y p ≡ 3 (mod 4) [V]. El generador G de SEC 2 está en la curva [V].
- j-invariante 0 (porque a = 0) [V, trivial]; curva de tipo Koblitz en la terminología de SEC 2 [S, SEC 2].
- Orden n = FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFE BAAEDCE6 AF48A03B BFD25E8C D0364141, primo; cofactor 1 [V]. Traza t = p + 1 − n = 432420386565659656852420866390673177327, dentro de la cota de Hasse [V].
- Multiplicación compleja por el orden maximal Z[ω] de Q(√−3): t² − 4p = −3 f² con f entero, verificado [V]; h(−3) = 1 [M, clásico].
- Endomorfismo eficiente: existe β ∈ F_p con β³ = 1, β ≠ 1, y λ ∈ Z/n con λ³ = 1, λ ≠ 1 [V]; φ(x, y) = (βx, y) = [λ](x, y) (GLV, Gallant, Lambert y Vanstone 2001) [M]. Consecuencia para el atacante: Pollard rho sobre clases de equivalencia bajo el grupo de automorfismos de orden 6 (negación y φ) corre un factor √6 más rápido que rho simple; el endomorfismo de orden 3 aporta √3 y la negación √2 (Duursma, Gaudry y Morain 1999; Wiener y Zuccherato 1999) [M]. Costo de referencia: unas 2^127 operaciones de grupo [I, de 2^128/√6 ≈ 2^126.7, redondeado].
- Grado de inmersión (MOV y Frey-Rück): el orden de p módulo n es un entero de 254 bits (igual a (n−1)/6 salvo error de cómputo; verificado con la factorización completa de n−1) [V]. El ataque por emparejamiento no aplica.
- No anómala: n ≠ p [V]. Smart, Satoh y Araki y Semaev no aplican.
- Factorización de n − 1 = 2^6 · 3 · 149 · 631 · 107361793816595537 · 174723607534414371449 · 341948486974166000522343609283189 (producto y primalidad de los factores verificados) [V]. Relevante solo para el ataque de Cheon con entradas auxiliares, que requiere que un protocolo entregue potencias del secreto; ECDSA no lo hace [M].
- n + 1 = 2 · 13 · 83 · 45751 · 509879 · (primo de 211 bits) [V]; misma observación.
- Cuadrática torcida: orden 2p + 2 − n = 3² · 13² · 3319 · 22639 · (primo de 220 bits) [V]. Un atacante que logre enviar puntos de la torcida (sin validación de entrada) enfrenta rho en unas 2^110 operaciones [V, de la mitad de 220 bits]. Es un asunto de validación de implementación; con validación de puntos, irrelevante. SafeCurves lista a secp256k1 con la misma objeción [S/M].

### 8.2 Cruce con las familias 003, 029 y 142 (L de Hecke sobre Q(√−3))

La familia 003 prueba (con Lean) que toda L de Hecke de orden finito sobre Q(√−3) es libre de ceros en Re s > 7/8; la 029 (sin Lean) reclama una franja uniforme Re s > 1 − 10^{-6} para L de Hecke de orden finito sobre ciclotómicos que contienen ζ₁₂, cuerpos que contienen a Q(√−3); la 142 (sin Lean) usa la 029 para factorizar polinomios sobre F_p. La coincidencia con el cuerpo de CM de secp256k1 es real, y aun así no hay puente:

1. secp256k1 es una curva sobre F_p, un objeto finito. Su función zeta es la función racional Z(T) = (1 − tT + pT²)/((1 − T)(1 − pT)) con t conocido exactamente [V, por Hasse y Weil y el cómputo de t]. No queda nada analítico por conjeturar sobre ella.
2. La L-función que sí vive sobre Q(√−3) es la de un levantamiento a Q, por ejemplo y² = x³ + 7 sobre Q, cuya L de Hasse y Weil es L(s, ψ) para un carácter de Hecke ψ de orden infinito (Grössencharakter de peso 1) de Q(√−3) (Deuring) [M]. Los caracteres de orden finito, que son los de las familias 003 y 029, son los caracteres de clases de rayos; controlan la distribución de primos en extensiones abelianas de Q(√−3) (por ejemplo, residuos cúbicos y séxticos), no los valores individuales de ψ.
3. La traza t en nuestro p sí se obtiene por aritmética explícita en Z[ω]: p = π π̄ con π normalizado por un símbolo de residuo séxtico de 4·7 módulo π [M]. Es un cálculo finito, no una consecuencia de regiones libres de ceros.
4. Lo que una franja libre de ceros para caracteres de orden finito sobre Q(√−3) sí controla es estadística sobre muchos primos: por ejemplo, con qué frecuencia un primo p ≡ 1 (mod 3) da una traza en una clase dada módulo 3 o módulo 6 para la familia y² = x³ + D [I]. Eso es teoría de distribución, útil para contar curvas, no para calcular un logaritmo en una curva fija.
5. Ningún algoritmo conocido de ECDLP usa regiones libres de ceros ni GRH de Hecke como insumo (ver 8.3). Por tanto, aunque las familias 003 y 029 fueran impecables, no cambian el costo de atacar secp256k1 en nada. Y la 029 y la 142 no tienen Lean (antecedente 10).

Conclusión honesta: no hay puente. Es tentador decir «la IA probó algo sobre el cuerpo de la curva de Bitcoin»; sería cierto en la letra y falso en la implicación.

### 8.3 ERH de Dedekind y Hecke (OpenAI 384): ¿algún algoritmo de ECDLP para j = 0 o CM por −3 era condicional a GRH?

Ninguno, revisado por ramas:

- **Isogenias (Jao, Miller y Venkatesan 2005; Galbraith 1999; Galbraith, Hess y Smart 2002).** La autorreducibilidad aleatoria del ECDLP dentro de una clase de isogenia es condicional a GRH para L de Hecke de caracteres del grupo de clases del orden de endomorfismos [M]. Para secp256k1, End(E) = Z[ω] con h(−3) = 1: hay una sola clase de F_p-isomorfismo con ese anillo y esa traza; las otras curvas con j = 0 sobre F_p son sus seis torcidas, con trazas distintas y órdenes distintos [M]. No hay grafo que recorrer; el resultado es vacío para esta curva. Con 384 no cambia nada.
- **Cálculo de índices en curvas, polinomios de sumación de Semaev, descomposición de puntos (Gaudry, Diem; Bochum 2026).** Ningún paso usa GRH; la rama 2026 es condicional al Teorema D.1 de OpenAI, no a hipótesis analíticas [V Bochum].
- **Conteo de puntos (Schoof, SEA) y fórmula CM.** Incondicionales; para j = 0 el orden se obtiene por la factorización de p en Z[ω] [M].
- **MOV, anómalas, Weil descent.** Incondicionales y no aplicables (8.1).
- **Cheon (entradas auxiliares).** Usa la factorización de n ± 1, ya conocida [V]; sin GRH.

Lo que la ERH sí rigoriza en el entorno de j = 0 es teoría de distribución (Chebotarev efectivo en cuerpos de división de curvas CM, cotas de Lang-Trotter para curvas CM, que de hecho se conocen incondicionalmente en el caso CM [M]). Nada de eso es un algoritmo de ataque.

### 8.4 Ataques prácticos conocidos: de implementación, no de la curva

- **Nonces repetidos o sesgados en ECDSA.** Reutilizar k revela la clave con dos firmas (PlayStation 3, 2010) [M]. Nonces con pocos bits sesgados o filtrados se recuperan con el problema del número oculto (Boneh y Venkatesan) resuelto por reducción de retículas LLL y BKZ (Howgrave-Graham y Smart 2001; Nguyen y Shparlinski 2002) [M]; Breitner y Heninger (ePrint 2019/023, «Biased Nonce Sense») recuperaron cientos de claves de Bitcoin y Ethereum con nonces de pocos bits [S]; Gao y Wang (ePrint 2024/296) mejoran el régimen de pocos bits; Couteau y Makriyannis (ePrint 2026/2545, ASIACRYPT 2026) tratan ECDSA con prefirmas o nonces sesgados [S]. arXiv 2611.18449 analiza ECDSA determinista sobre secp256k1 y señala como riesgo propio de GLV un canal lateral en la descomposición del escalar, explotable como ataque de retícula con decenas de firmas [S].
- **Fallas de RNG.** Android, agosto de 2013: SecureRandom defectuoso produjo nonces repetidos y robo de bitcoins [M].
- **Canales laterales.** Minerva (2019 y 2020), TPM-FAIL (2019), LadderLeak (2020): filtraciones de uno o pocos bits del nonce, convertidas en recuperación de clave por retículas [M].
- **¿Cambia algo el resultado de Anthropic sobre retículas?** No, por tres razones [I]. Primera: es un algoritmo cuántico, fuera del alcance de este memo; con cómputo clásico no aporta nada. Segunda: ataca módulos sobre anillos ciclotómicos de grado n potencia de 2 con n ≥ 2^29 en los enunciados Lean (memo 12); las retículas del HNP son retículas enteras sin estructura de anillo, de dimensión de decenas a unos cientos, para las que LLL y BKZ ya terminan en segundos u horas. Tercera: el cuello de botella de los ataques de nonces es la cantidad de bits filtrados por firma y el número de firmas, no la dureza del SVP; con un bit de sesgo se usa el método de Bleichenbacher (FFT) y no retículas [M]. Es el único punto donde «retículas» y «secp256k1» se tocan sin ser poscuántico, y ahí no pasa nada.

### 8.5 Búsqueda web dirigida

- «secp256k1 vulnerability 2026»: solo cobertura del rumor S2 y la propuesta de Bitcoin del 9-dic; «no vulnerability in Bitcoin's secp256k1 curve has been confirmed» [S, crypto.news]. Drake, 12-oct: «no such method is known to yield a large asymptotic improvement for secp256k1» [S, Crypto Times].
- «secp256k1 OpenAI proof»: nada; los únicos resultados técnicos de 2026 sobre la curva son de cómputo cuántico (Google Quantum AI, marzo de 2026, estimación de recursos con prueba de conocimiento cero, ePrint 2026/625; fuera de alcance) y una verificación formal de la multiplicación escalar (bitcoindev) [S].
- «Bitcoin ECDLP 2026 AI»: los costos rumoreados («hundreds of millions to billions», NYT vía Cointelegraph; Bünz; Guillemet) no nombran la curva; «Anthropic, OpenAI and the NSA have not said which curves the findings apply to» [S].
- «j-invariant 0 discrete logarithm attack»: solo literatura de GLV para acelerar la multiplicación escalar (Galbraith, Lin y Scott; Hu, Longa y Xu); ningún ataque específico a j = 0 [S].
- «IACR ePrint 2026 secp256k1»: 2026/2545 (nonces y prefirmas), 2026/625 (cuántico), 2026/2102 (no abierto); ninguno rompe la curva [S].

### 8.6 Fila de niveles y frase publicable

| Nivel | secp256k1 |
|---|---|
| (i) ataque práctico | Ninguno público; cero claves recuperadas por ECDLP; los robos conocidos son por nonces, RNG o canal lateral |
| (ii) mejora asintótica | Solo la línea genérica Bochum, Kaarelson, Liu, Zhang y Ren, condicional al Teorema D.1 de OpenAI, con cruce en log₂ b ≈ 10^15; no la nombra; «no improvement over Pollard's rho» a 256 bits |
| (iii) rigorización | Ninguna: la única rama condicional a GRH (isogenias, Jao, Miller y Venkatesan) es vacía para h(−3) = 1; conteo, MOV, anómalas, Cheon ya eran incondicionales |
| (iv) señal institucional | Alcanzada por arrastre como curva de 256 bits (NSA deja solo P-384 y P-521; Chrome retira P-256 de las CA); ninguna fuente primaria la nombra; Bitcoin Core propuso el 9-dic firmas hash o P-521 por precaución |

Frase que Luis podría publicar sin exagerar: «Al 13 de diciembre de 2026 no existe ninguna demostración pública, humana o de IA, que reduzca el costo de calcular un logaritmo discreto en secp256k1 por debajo del de Pollard rho con automorfismos (unas 2^127 operaciones); las pruebas de 2026 sobre L-funciones del cuerpo Q(√−3) no tocan ese problema, y la alerta institucional de diciembre sobre curvas de 256 bits se apoya en hallazgos que ningún actor público ha visto.»

## 9. Búsqueda web general: qué encontré y qué no

Encontrado:
- «RSA broken 2026 OpenAI»: solo desmentidos; FT (dos fuentes): RSA-2048 «was not compromised» [S]; Trail of Bits: los resultados no afectan RSA [S].
- «elliptic curve discrete logarithm 2026 AI proof»: la línea Bochum, Kaarelson, Liu, Zhang y Ren y Saroha (sección 5.3); el roundup de postquantum.com (7-dic) con la tabla de cruces; Mage (arXiv 2512.12483, transformers para recuperar claves ECC) sin relevancia.
- «Anthropic ECC findings NSA December 2026» y «PP-26-4956»: el identificador no aparece en ningún buscador; el aviso se encuentra por título. Schneier, Bellovin, Valsorda, Bitsight, CSO.
- «Cloudflare post-quantum 2027 ECC deprecation»: el post no depreca ECC por su cuenta; mueve todo lo clásico a PQC por el aviso de EE.UU.
- ePrint diciembre 2026 con OpenAI o Anthropic: 2026/3187 (Bochum, cita [Ope26, Theorem D.1]), 2026/3020 y 2026/3145. ePrint devuelve 403 (Cloudflare) a todo fetch y a Playwright; leí la v1.0 de Bochum desde su repositorio de GitHub.
- Blogs: Schneier (3-dic), Bellovin (3-dic), Aaronson (5-dic). Matthew Green y Daniel Bernstein: nada específico localizado sobre S2 (Bernstein aparece solo en la discusión de híbridos).
- Hallazgos no pedidos y relevantes: DeepMind (5 y 6-nov), Cogentic (25-nov), Rudich y Rousseau y Shunia (Hexagon, octubre), récords RSA-260 y RSA-896 (septiembre).

No encontrado:
- Ningún texto primario que nombre P-256, X25519 o secp256k1 como afectados.
- Ninguna declaración de NIST ni de CIRG sobre S2.
- El post primario de Mozilla y el PDF de la NSA (403).
- El contenido del ePrint 2026/1984 (Weis) que una fuente secundaria asocia a «2^94 a 2^102 operaciones»; no pude confirmar tema ni existencia.

## 10. Propuesta de artículo

No hay vulnerabilidad demostrada que publicar. El artículo honesto y publicable es un ledger con niveles de evidencia.

**Título provisional.** «Lo que las pruebas de 2026 sí y no cambian para RSA y ECC: un ledger con niveles de evidencia». En inglés: «What the 2026 machine proofs do and do not change for RSA and ECC: an evidence-graded ledger». Alternativa con gancho: «Four levels of evidence: RSA and ECC after the 2026 AI proofs and the undisclosed weakness».

**Tesis.** Cuatro niveles (ataque práctico; mejora asintótica demostrada; rigorización sin cambio de tiempo; señal institucional sin prueba) con una fila por resultado, su estado de verificación (certificado, kernel-checked sin revisión, informal, rumor) y su efecto en parámetros desplegados. Conclusión defendible: cero en (i), cuatro líneas galácticas en (ii), varias rigorizaciones en (iii), y un choque (iv) sin precedente que movió a navegadores, NSA y CDN sin un solo enunciado público.

**Secciones.**
1. Pregunta y método: los cuatro niveles; marcas de fuente; corte temporal.
2. Qué dependía de RH y GRH en RSA y ECC y qué quedó cubierto por Alpöge (Dirichlet) frente a OpenAI (Dedekind y Hecke): Miller, Bach y Sorenson, Jeřábek, no residuos; grupos de clases; Jao, Miller y Venkatesan; Chebotarev efectivo. Reutiliza la tabla del memo 01 filtrada a criptografía.
3. El motor común: el Teorema D.1 de OpenAI y la maquinaria de Anthropic como fuente de tres algoritmos galácticos (ECDLP, factorización determinista, DLP en característica fija vía Cogentic por otra ruta). Análisis de cruces (log₂ b ≈ 10^15; log₂ log₂ p ≥ 6.3·10^7; 2^{2^{2^{524279}}}) y de lo que el Lean sí y no cubre («Nothing is executable»).
4. Lo que DeepMind y Cogentic cambian del cuadro clásico de factorización: exponentes heurísticos con oráculo y en lote; L[1/3, 105] como rigorización; comparación con Lenstra y Pomerance.
5. Lo que no se movió: NFS, ECM (heurística de Lenstra), Pollard rho, MOV, anómalas, Weil descent, Coppersmith, claves débiles.
6. Caso secp256k1: parámetros verificados, el falso puente por Q(√−3), ataques de implementación, y por qué el resultado de retículas no cambia los ataques de nonces.
7. El choque S2 como estudio de caso de evidencia de nivel (iv): cronología con textos exactos, quién nombró qué, qué pruebas hay (ninguna), y cómo leerlo con el marco de divulgación coordinada.
8. Recomendaciones de ingeniería condicionadas al nivel: nada que hacer por (i) a (iii); por (iv), seguir la guía institucional (P-384 o RSA-3072 como puente, híbridos X25519MLKEM768) sin afirmar un ataque.

**Novedad frente a lo publicado.** Los roundups existentes son blogs (postquantum.com, HackerNoon, dev.to, cve.tools) sin método ni fuentes primarias leídas; el catálogo `assuming-rh` no tiene eje criptográfico; nuestro memo 05 de PQC trata la gobernanza de retículas (S1) y debe seguir tratando solo eso. Este artículo es sobre criptografía clásica y evidencia. Aportes propios: (1) la lectura primaria de Bochum, DeepMind, Cogentic, Rudich y Rousseau con sus cruces; (2) la separación Dirichlet frente a Dedekind aplicada a RSA y ECC, con Jao, Miller y Venkatesan como caso nuevo y su vaciedad para h(−3) = 1; (3) la cronología S2 con textos exactos y la demostración de que ninguna fuente primaria nombra algoritmo; (4) el hecho de que el mismo teorema no formalizado (D.1) sostiene toda la rama (ii); (5) la refutación del puente Q(√−3) → secp256k1.

**Venue.** Para la versión técnica con el ledger: Journal of Mathematical Cryptology o IACR Communications in Cryptology (arXiv primero, cs.CR y math.NT). Para la versión corta y oportuna: IEEE Security & Privacy (columna de práctica). Para el argumento de gobernanza de (iv): Communications of the ACM Viewpoint. Cryptologia encaja si el eje es la historia del rumor y la migración; Journal of Cryptographic Engineering encaja menos (no hay implementación). Recomendación: arXiv en 3 a 4 semanas, luego JMC o CiC; derivar la Viewpoint.

**Riesgo de scoop.** Alto para la parte S2: si OpenAI o Anthropic publican el método, el nivel (iv) pasa a (ii) o (i) y la cronología pierde valor como incógnita (gana valor como registro). Medio para el ledger técnico: los blogs compilan pero no leen primarias; CIRG o un grupo académico podría publicar un análisis en semanas. Mitigación: fechar todo, publicar en arXiv pronto, y diseñar la tabla para absorber la divulgación (una columna «estado al cierre»).

**Si algo demostrado no estuviera publicado.** No lo encontré. Lo más cercano a «demostrado y no publicado» es el Lean de Cogentic (prometido, no liberado) y el método de los laboratorios (no publicado por decisión). Ninguno es citable como prueba.

## 11. Lo que no pude verificar

- El PDF de la NSA (media.defense.gov y nsa.gov devuelven 403); el texto del aviso viene de tres secundarias concordantes (Valsorda, Schneier, Bellovin). El identificador PP-26-4956 no aparece en la web.
- Las páginas de ePrint (2026/3187, 3020, 3145, 1984, 2131, 2545, 625): Cloudflare bloquea fetch y Playwright. Leí Bochum v1.0 (2-dic) desde GitHub; la versión aprobada el 9-dic puede diferir. Liu, Zhang y Ren, Saroha y Couteau y Makriyannis solo por resúmenes de búsqueda.
- El post primario de Mozilla (Jackson y Schanck); el artículo del NYT (vía The Block); los posts de Kobeissi en X; la propuesta de Bitcoin del 9-dic (vía prensa).
- Los Lean de Cogentic (no liberados) y el repositorio Lean de Rudich y Rousseau (no abierto; descrito en Hexagon y en secundarias).
- Si el «external review» del preprint de ETH de OpenAI concluyó; el Teorema D.1 no está en `lean/docs/378.md`.
- De memoria [M]: Lenstra y Pomerance L[1/2, 1] (1992); Kleinjung y Wesolowski; Jao, Miller y Venkatesan (2005) y la familia exacta de L que usan; Serre (1981) y Murty, Murty y Saradha; Kim y Barbulescu (2016) y la cifra de seguridad de BN254; Harvey (2021) N^{1/5}; la fórmula de Deuring para y² = x³ + D y el carácter séxtico; Duursma, Gaudry y Morain (√6); los incidentes PS3 2010 y Android 2013; Minerva, TPM-FAIL, LadderLeak.
- Qué motivó a Chrome: el post no lo dice; Valsorda y la prensa lo ligan a S2.

## 12. Fuentes

Corpus y repositorio: `data/raw/openai_math/CONTENTS.md`, `data/processed/families.csv`, `data/processed/manuscripts.csv`; `analysis/implications/02_rh_cryptography_security.md`, `12_lattices_post_quantum_crypto.md`, `04_abc_effective_diophantine.md`, `05_eth_fine_grained_complexity.md`; `analysis/antecedentes/01_which_grh_ledger.md`, `05_pqc_ataque_galactico.md`, `10_familia_142_factorizacion_determinista.md`; memorias `reference_inventario_poscuantico_8dic2026.md` y `reference_implicaciones_matematicas_ia_dic2026.md`. Archivos descargados, textos extraídos y scripts en `C:\Users\wwwlu\AppData\Local\Temp\claude\s\773258288407\scratchpad\reto2\` (bochum/, deepmind/, openai_eth/, corpus_scan.txt) y `...\scratchpad\scripts\` (scan_corpus.py, secp256k1_check.py).

Primarias leídas o verificadas [V]:
- OpenAI, «The Exponential Time Hypothesis is False» (25-oct), Teorema D.1 p. 53: https://raw.githubusercontent.com/openai/math/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf ; Lean: https://raw.githubusercontent.com/openai/math/main/lean/docs/378.md
- Akshima et al., «A Subexponential Time Algorithm for Elliptic Curve Discrete Logarithm», v1.0 2-dic: https://github.com/bochum-crypto/subexponential-ecdl (PDF) ; ePrint 2026/3187 (no accesible)
- Kaarelson, fast-ecdlp: https://github.com/kaarelkaarelson/fast-ecdlp
- Rudich y Rousseau, Hexagon 2610.00600: https://hexagonmath.org/2610.00600v1 ; Shunia, Hexagon 2610.00711: https://hexagonmath.org/2610.00711v1 ; Anthropic, «A 2^{o(n)} Time Algorithm for 3-SAT», Hexagon 2610.00577: https://hexagonmath.org/2610.00577v1
- DeepMind, «Modular Roots from a Restricted Oracle: Faster Affine Roots and a 1024-bit Computation»: https://storage.googleapis.com/deepmind-media/papers/Faster_Affine_Root_and_a_1024bit%20Computation.pdf ; «Fan Factories» (5-nov): https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf
- Cogentic (Google Research): https://github.com/google-research/google-research/tree/master/cogentic_research_papers/integer_factorization y .../discrete_logarithm (README)
- Anthropic, formal-math lattices README: https://raw.githubusercontent.com/anthropics/formal-math/main/lattices/README.md
- Declaración conjunta OpenAI y Anthropic (5-dic): https://www.anthropic.com/news/joint-statement-cryptography ; Anthropic, «Discovering cryptographic weaknesses with Claude» (28-jul): https://www.anthropic.com/research/discovering-cryptographic-weaknesses
- ONCD, NSA, CISA (2-dic): https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- Chrome Security Team (3-dic): https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Cloudflare (3-dic): https://blog.cloudflare.com/project-quantum-leap/
- Ethereum Foundation (6-dic): https://blog.ethereum.org/2026/12/06/bn254-security-warning
- Valsorda (2-dic): https://words.filippo.io/nsa-advisory/ ; Schneier (3-dic): https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html ; Bellovin (3-dic): https://www.cs.columbia.edu/~smb/blog/2026-12/2026-12-03.html ; Aaronson (5-dic): https://scottaaronson.blog/?p=10454
- CIRG: https://cirg.org/ ; arXiv 2611.00517 (Dias y Lima): https://arxiv.org/abs/2611.00517 ; arXiv 2611.11832 (Strassle y Subercaseaux): https://arxiv.org/abs/2611.11832
- secp256k1: parámetros de SEC 2 verificados por cómputo propio (script `secp256k1_check.py`).

Secundarias [S]:
- postquantum.com: https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/ ; https://postquantum.com/security-pqc/256-bit-elliptic-curves-broken/ ; https://postquantum.com/security-pqc/deepmind-rsa-1024-attacks/ ; https://postquantum.com/security-pqc/cogentic-factoring-proof/ ; https://postquantum.com/security-pqc/sa-260-factored-gpu-devin/ ; https://postquantum.com/security-pqc/rsa-896-factored-claude-gpus/
- The Block (NYT): https://www.theblock.co/post/451185/anthropic-openai-weakness-elliptic-curve-cryptography-nyt ; TNW (Kobeissi): https://thenextweb.com/news/anthropic-cryptography-result-theoretical-not-rsa ; Bankless (EF): https://www.bankless.com/read/news/zk-teams-scramble-after-ethereum-foundation-declares-bn254-insecure ; The Register (Mozilla): https://www.theregister.com/a/5314707 ; HN (Mozilla): https://news.ycombinator.com/item?id=50758696 ; datastudios (Cogentic): https://www.datastudios.org/post/google-cogentic-gemini-4-six-math-papers-proven-l-1-3-factoring ; Cognition (RSA-260): https://cognition.com/blog/factoring-rsa-260 ; cve.tools: https://cve.tools/blog/was-rsa-broken-what-is-confirmed-december-2026 ; Bitsight: https://www.bitsight.com/blog/is-nist-p-256-elliptic-curve-broken
- secp256k1 y Bitcoin: https://crypto.news/can-ai-break-bitcoins-cryptography-without-quantum-computers/ ; https://cryptobriefing.com/anthropic-ai-finds-cryptography-flaw-bitcoin-upgrade-urgency-rises/ ; https://www.cryptotimes.io/2026/10/12/bitcoins-secp256k1-developer-details-open-classical-attack-research-directions/ ; https://cointelegraph.com/news/anthropics-elliptic-curve-attack-could-cost-hundreds-of-millions-to-billions ; ePrint 2019/023 (Breitner y Heninger); ePrint 2024/296 (Gao y Wang); ePrint 2026/2545 (Couteau y Makriyannis); arXiv 2611.18449; ePrint 2026/625 (Google Quantum AI, cuántico)
- NSA (403): https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF ; https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/
- ePrint (403): https://eprint.iacr.org/2026/3187 ; https://eprint.iacr.org/2026/3020 ; https://eprint.iacr.org/2026/3145 ; https://eprint.iacr.org/2026/1984 ; https://eprint.iacr.org/2026/2131
