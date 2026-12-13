# Antecedentes: test de cero certificado para constantes exp-log con terminación por el teorema de Schanuel

Fecha: 2026-12-13. Memo de antecedentes para el artículo «A certified zero test for exp-log constants whose termination follows from Schanuel's theorem». Prototipo: `src/prototypes/zero_test/`; memo técnico: `analysis/constructive/B_schanuel_zero_test_prototype.md`. Todo lo descargado se trató como datos; las páginas de FLINT llevan un aviso de que partes de su texto fueron generadas por un LLM, así que sus afirmaciones se citan como afirmaciones, no como hechos verificados.

## 1. Resumen

El prototipo decide si una constante construida con racionales, algebraicos exactos, las cuatro operaciones, `exp` y `log` principal es cero, con certificado en ambos sentidos (bola compleja que excluye 0, o identidad simbólica tras relaciones enteras verificadas). La corrección es incondicional; la terminación depende de la conjetura de Schanuel, igual que en Richardson (1992, 1995, 1997, 2007). Esa estructura está bien documentada en el survey de Karimov, Nieuwveld, Ouaknine, Vahanwala y Worrell (2025), en Chow (1999) y en la documentación de Calcium (Johansson 2020).

Tres hechos nuevos condicionan el artículo:

1. **OpenAI publicó el 12-dic-2026** (preprint fechado 9-dic, carpeta `Schanuels-conjecture-December-11-2026`) una prueba de Schanuel en forma `trdeg_Q Q(z, e^z) >= rk_Q z` (Teorema 1.1), con la cuatro exponenciales y, como Corolario 1.4, la decidibilidad de la teoría de primer orden de `(R, <, +, ·, exp)` vía Macintyre–Wilkie y Berarducci–Gallinaro. Las réplicas de Sutherland (math.mit.edu/~drew/schanuel/, actualizada 12-dic 22:01 UTC) pasan en lean4lean y los kernels alternativos; `leanchecker --fresh` seguía corriendo; la correspondencia enunciado Lean vs. enunciado del paper queda, en sus palabras, como «a separate question». No hay revisión humana publicada; Pasten lo llamó «particularly interesting» y «very short» (Scientific American, 12-dic).
2. **FLINT 3.7.0-dev fusionó el 13-dic-2026 el módulo `tca`** (PR #3010, Fredrik Johansson, «Tower arithmetic: exact real and complex numbers»). Su documentación afirma que «`tca` implements Richardson's approach throughout», que el test de cero es «complete for algebraic numbers and for exp-log numbers (Schanuel's theorem)», cita el preprint de OpenAI como prueba, y reporta un benchmark de 871 problemas que `tca` decide por completo (Calcium 565, SymPy 550 con 1 error). Esto es el mayor riesgo de solapamiento y, a la vez, el mejor punto de comparación.
3. **Nadie ha publicado un artículo** (arXiv, ISSAC, JSC) con un test de cero que invoque el teorema de Schanuel de OpenAI; la discusión pública (HN, 116 puntos, 73 comentarios) no toca álgebra computacional. Wikipedia incorporó el reclamo el 13-dic 00:47 UTC. MathOverflow, Zulip de Lean y Wolfram Community no se pudieron consultar con estas herramientas; sage-devel no tiene hilos con «Schanuel»; una última pasada por arXiv cs.SC quedó pendiente por agotarse el presupuesto de búsqueda.

Conclusión operativa: la contribución ya no puede ser «primera implementación completa». Debe ser el **teorema de terminación escrito con hipótesis explícitas**, el **ledger de variantes de Schanuel por paso**, **certificados verificables fuera del sistema**, la extensión a **puntos algebraicos implícitos** (clase de Richardson 1997, que `tca` no cubre) y una **comparación reproducible** contra `tca`, Calcium y los CAS.

## 2. Tabla de antecedentes

| Trabajo | Año | Clase de constantes | Garantía | Hipótesis | ¿Implementado? |
|---|---|---|---|---|---|
| Richardson, «The elementary constant problem», ISSAC | 1992 | Números elementales (polinomios en raíces no singulares de sistemas exponenciales) | Semi-algoritmo correcto; termina si Schanuel | Schanuel complejo | No se encontró software (originales de pago, no leídos) |
| Richardson, «A simplified method…», ISSAC | 1995 | Exp-log explícitos sobre Q | Correcto si termina; termina bajo Schanuel | Schanuel complejo | Idem |
| Richardson, «How to recognize zero», JSC 24(6) 627–645 | 1997 | Números elementales, representación (sistema, aprox., radio, test de Newton) | Decisión bajo Schanuel; si Schanuel falla, contraejemplo con números elementales (com. personal en Chow) | Schanuel complejo | Johansson 2020: «apparently never been implemented fully» |
| Richardson, «Zero tests for constants in simple scientific computation», MCS 1:21–37 | 2007 | Racionales, + − × ÷, raíces n-ésimas, exp, log principal (DAG) | Dos semi-algoritmos; certificados tipo 1 y 2 | Schanuel complejo (dos invocaciones) | Resumen del survey; abstract no accesible |
| Richardson, «The uniformity conjecture», LNCS 2064 | 2001 | Exp-log con argumentos de módulo ≤ 1 | Cota de dígitos por longitud sintáctica (conjetura) | Independiente de Schanuel | Contraejemplos: Richardson–Elsonbaty 2006 |
| Chow, «What is a closed-form number?», AMM 106 | 1999 | Números EL | Schanuel implica decidibilidad de igualdad de EL | Schanuel | No |
| van der Hoeven, «Zero-testing, witness conjectures…» | 2001 | Exp-log reales | Cotas de complejidad si witness conjecture | Witness débil (abierta; la fuerte tiene contraejemplos) | Zero-test de 1995 descrito; sin software hallado |
| Shackell–van der Hoeven, «Complexity bounds for zero-test algorithms» | 2006 | Series de potencias exp-log | Cota doblemente exponencial | Incondicional (versión de Ax) | No aplica a constantes |
| Macintyre–Wilkie, Kreiseliana 441–467 | 1996 | Teoría de primer orden de R_exp | Decidible | Schanuel **real**; equivalente a Schanuel **débil** (cota computable para raíces no singulares) | No |
| Karimov et al., «Algorithmic applications of Schanuel's conjecture» | 2025 | Survey; Sec. 2 reconstruye Richardson 2007 y 1997 | Expositivo | Schanuel complejo | No |
| Johansson, Calcium, arXiv:2011.01728 | 2020 | Q(a_1..a_n)/I con exp, log, trig, Γ, erf | Sólido; «incomplete»; devuelve Unknown | Ninguna | Sí (C; `gr_complex_ca_ctx` en python-flint) |
| Johansson, FLINT `tca` (PR #3010) | 13-dic-2026 | Torres sobre Q con exp, log, π, trig, funciones especiales, W | Teorema 5 (esbozo): completo para exp-log «si no se alcanza límite» | Schanuel = Teorema 1, citado al preprint de OpenAI | Sí (C; `flint_ctypes`); 871/871 en su benchmark |
| BFMSS (Burnikel, Funke, Mehlhorn, Schirra, Schmitt), ESA 2001 / Algorithmica 2009 | 2001 | Radicales y raíces de polinomios | Cota de separación constructiva; decisión incondicional | Ninguna | LEDA real, Core Library |
| Ferguson–Bailey–Arno, «Analysis of PSLQ», Math. Comp. 68 | 1999 | Relaciones enteras | Encuentra relación de norma ≤ M con precisión O(n log M) (enunciado aproximado; AMS 403) | Ninguna | mpmath.pslq, etc. |
| Ax, «On Schanuel's conjectures», Ann. Math. 93 | 1971 | Series de potencias | Teorema (versión funcional) | Incondicional | n/a |
| OpenAI, «Schanuel's conjecture», openai/math | 2026 | Schanuel complejo, cuatro exponenciales, Cor. 1.4 decidibilidad | Lean: kernels pasan; sin revisión humana | n/a | Lean 4.34.1, Mathlib d13f23b7 |

## 3. Richardson en detalle

Advertencia: los cuatro artículos de Richardson están detrás de muros de pago y no se leyeron; la reconstrucción sigue al survey de 2025 (Sec. 2.1 y 2.2), a Chow (1999) y a las páginas de FLINT. Antes de publicar hay que cotejar con los originales (DOIs 10.1145/143242.143284, 10.1145/220346.220360, 10.1006/jsco.1997.0157, 10.1007/s11786-007-0002-x).

**Clase y representación (2007).** DAG con hojas racionales y nodos `+ − × ÷`, raíz n-ésima, `exp`, `log` principal; las raíces se leen como `exp(log(z)/n)`, lo que incluye trigonométricas e inversas. Cada divisor o argumento de `log` se decide recursivamente distinto de cero. Se forman pares `(A_j, B_j)` con `B_j = exp(A_j)` o `A_j = log(B_j)`, valores `alpha_j`, `beta_j = exp(alpha_j)` y salida `gamma_j`. Todo valor es una función algebraica `f(gamma_1, …, gamma_k)`.

**Procedimiento.** (i) Si `f ≡ 0`, el valor es cero. (ii) Si los `alpha_j` son Q-linealmente independientes, Schanuel da `k` números algebraicamente independientes entre alphas y betas, lo que fuerza la independencia de los `gamma_j`; entonces `f ≢ 0` implica valor no nulo, certificado por aproximación. (iii) Si hay relación `c_1 alpha_1 + … + c_j alpha_j = 0`, se sustituye el último nodo (un `exp` por `(B_1^{-c_1}…B_{j-1}^{-c_{j-1}})^{1/c_j}`, un `log` por `−(c_1 A_1 + … + c_{j-1} A_{j-1})/c_j`) y el orden baja, finitas veces. (iv) Una relación solo se acepta con certificado: `sum c_j eta(A_j) ≡ 0` (tipo 1), o `prod eta(B_j)^{c_j} − 1 ≡ 0` con `|sum c_j alpha_j| < 1`, que fuerza múltiplo nulo de `2 pi i` (tipo 2). LLL o PSLQ aceleran la búsqueda, nunca la justifican.

**Dos invocaciones de Schanuel.** La primera en (ii). La segunda garantiza certificado para la relación **mínima**: con `alpha_1..alpha_{j-1}` independientes, la función algebraica que daría `sum c alpha` o `prod beta^c − 1` se evalúa en argumentos algebraicamente independientes, así que vale cero solo si es idénticamente cero. El survey: «we run a semi-algorithm that seeks to prove V(E) ≠ 0 by brute approximation, and a semi-algorithm that seeks to reduce the (finite) order of E. If Schanuel's conjecture holds, at least one of them will terminate». Si Schanuel es falsa, nunca hay progreso incorrecto. Variante usada: **Schanuel complejo** (Lang 1966).

**Clase 1997.** Sistema exponencial `p_1..p_r ∈ Q[x]`, `w_i − exp(z_i)`; punto elemental = raíz no singular; número elemental = `p(gamma)`. Representación: sistema, aproximación en `Q[i]^n`, radio racional con ínfimo computable del jacobiano y test estándar de convergencia de Newton. Es la clase L de Ritt; los EL de Chow son un subcuerpo. Ni el prototipo ni `tca` la cubren (`tca` lista «exponential-algebraic generators in general, of which W is the first instance» como abierto).

**Conjetura de uniformidad (2001) y witness conjectures.** Con argumentos de `exp` de módulo ≤ 1 en forma expandida, un múltiplo pequeño de la longitud sintáctica acotaría los dígitos necesarios para separar de cero. Van der Hoeven formuló antes las «witness conjectures» (1997, 2001); la fuerte tiene contraejemplos (van der Hoeven 2006, con sugerencia de Richardson), la débil sigue abierta, y Richardson–Elsonbaty (2006) refutaron la uniformidad original. Consecuencia: los métodos por teorema de estructura no dan cotas de complejidad; la sección de complejidad del artículo será empírica.

**Macintyre–Wilkie (1996).** Deciden `T_exp` axiomatizando `T ∪ E_exp` y enumerando; cada sentencia existencial se reduce a `∃x. p(x, exp x) = 0` y se certifica con una raíz no singular aislada por Newton. Usan **Schanuel real** solo para terminación, y la decidibilidad equivale a la **conjetura débil**: dado `p, q_1..q_n` se computa `delta` tal que toda raíz no singular con `|F_p| ≤ 1/delta` cumple `F_p = 0`. El prototipo es el fragmento libre de cuantificadores de un solo punto.

**¿Alguien implementó a Richardson?** Johansson (2020): «Richardson's algorithm has apparently never been implemented fully». El survey habla de «theory and practice» sin citar software; no se encontró código de Richardson. Hasta el 13-dic-2026, `tca` es la primera implementación pública que reclama completitud en la clase exp-log; no cubre la clase de 1997.

## 4. Software existente y comparación con el prototipo

**Calcium (Johansson 2020/2021).** Números en `Q(a_1..a_n)` módulo un ideal de relaciones conocido parcialmente («reduction ideal»). El test de cero devuelve True/False/Unknown: numerador en el ideal, bolas a precisión creciente hasta `CA_OPT_PREC_LIMIT` (4096 bits), búsqueda de relaciones (definitorias, Vieta, log-lineales y exp-multiplicativas por LLL con verificación exacta, funciones especiales, interrelaciones algebraicas). El paper: «inspired by Richardson's algorithm, but incomplete»; «We will not attempt to prove the completeness of Algorithm 2». Límite de grado `qqbar` 120; la documentación admite `T_UNKNOWN` en `log(e^2 e^3) − 5`. Expuesto en python-flint vía `gr_complex_ca_ctx` (Context7 no muestra `tca` en python-flint; verificar en la versión instalada).

**FLINT `tca` (13-dic-2026).** Torres ordenadas con conjuntos triangulares, evaluación dinámica (sin polinomios mínimos ni pruebas de irreducibilidad) y eliminación **in situ** de generadores al verificar una relación. Algoritmo 1: reducción módulo la torre; bola a baja precisión; test de cuerpo; si «field-nonzero» y los generadores trascendentes están probados independientes, `T_FALSE`; si no, rondas de relaciones (funciones especiales, luego logarítmicas y angulares por LLL), eliminación y reinicio; al final bolas hasta 65536 bits y `T_UNKNOWN`. Teorema 5 (marcado «Sketch»): torre sobre Q con generadores `exp` y `log`, «assume that no precision or size limit is reached», entonces termina con `T_TRUE` o `T_FALSE`; Schanuel entra por la Proposición 2. En modo `TCA_UNLIMITED` el test «terminate[s] exactly when a proof exists within the methods of tower arithmetic», «always, for exp-log constants, by Schanuel's theorem». Benchmark (20 s por caso; 871 casos de ejemplos de Calcium/FLINT, tests de SymPy, doctests de `QQbar`, Wester 1999, problemas tipo Richardson, funciones especiales, teoría de números): `tca` 871 ok; Calcium 565 ok, 115 indecisos, 170 incapaz, 19 timeout; `qqbar` 314 de 353 algebraicos; SymPy 550 ok, 1 erróneo, 146 timeout. No comparan Mathematica, Maple ni Sage SR. Abiertos declarados: números «structurally tiny or huge» (1 − erf(100)), sumas de 3+ partes disjuntas, generadores exponencial-algebraicos generales, cortes de rama elípticos y polilogarítmicos. No menciona puntos algebraicos implícitos.

**Arb / python-flint `acb`.** Bolas rigurosas; decide solo desigualdad. Sustituiría la guarda `2^(8−prec)|f|` del prototipo, su único paso no demostrado.

**Mathematica.** `PossibleZeroQ`: «provides a quick but not always accurate test», «may give incorrect positive answers» (ejemplo con `10^-20000`); `Method -> "ExactAlgebraics"` garantiza solo algebraicos explícitos. `RootApproximant`: sin garantía, «may not be unique». `FullSimplify`: «Some of the transformations … are only generically correct». Sin terminación garantizada ni certificados.

**Maple.** `testeq`: probabilístico (Gonnet 1984); «The result false is always correct; the result true may be incorrect with very low probability»; `FAIL` fuera de clase. `evala`: exacto en cuerpos de números con `RootOf`; no trata `exp`/`log`.

**SymPy.** `Expr.equals`: `simplify`, `is_constant`, sustitución aleatoria con `evalf`, `minimal_polynomial`; devuelve True/False/None. Memo B: 150 s en 57 casos, 2 timeouts; `nsimplify` da 6 ceros falsos (1e-37 a 1e-63). El benchmark de FLINT registra 1 respuesta errónea de `equals(0)`.

**Sage.** `QQbar`: exacto y decidible para algebraicos. Anillo simbólico: `is_trivial_zero` sintáctico, `is_zero` con simplificación; `test_relation` no se pudo leer (página truncada), queda por verificar su parámetro `proof`.

**Core Library y LEDA real.** `leda::real`: `+ − × ÷`, `sqrt`, `root(x, d)`, operador `diamond` para raíces de polinomios; `sign()` exacto por cota de separación (`sep_bfmss`, `sep_degree_measure`, `sep_li_yap`) y precisión creciente hasta `2^-q`. Sin `exp`/`log`. Yap (2006): «very limited zero bounds are known for transcendental expressions».

**Comparación con el prototipo.**

| Aspecto | Prototipo | `tca` | Calcium | CAS (Mma/Maple/SymPy) |
|---|---|---|---|---|
| Certificado exportable | Bola + relaciones legibles | Interno (T_TRUE/T_FALSE) | Interno | No |
| Rama principal, `i*pi` como `log(−1)` | Sí | Sí (angular relations) | Sí | Heurístico |
| Bolas rigurosas | Lipschitz + guarda no demostrada | Arb | Arb | No |
| Completitud exp-log | Argumento en memo, sin teorema formal | Teorema 5 «Sketch» | No | No |
| Puntos implícitos (1997) | No | No | No | No |
| Funciones especiales | No | Sí (Γ, ζ, Li, W, elípticas) | Parcial | Heurístico |
| Rendimiento | 1.2 s / 57 casos (Python) | 33 s / 871 casos (C) | 19 s / 565 ok | 150 s / 57 (SymPy) |

## 5. Novedad y riesgo de solapamiento con Calcium

**Riesgo alto en el eje «implementación completa».** `tca` reclama, con fecha del mismo día que este memo, la frase que el artículo quería reclamar: test de cero completo para constantes exp-log por el teorema de Schanuel, con Richardson como método. El PR está fusionado y la documentación del 2026-12-13 cita el preprint de OpenAI. Cualquier versión del artículo debe citarlo y compararse con él.

**Lo que `tca` no aporta (y el artículo sí puede).**
1. Un **teorema de terminación escrito**, con hipótesis explícitas y prueba completa. El Teorema 5 es un esbozo en documentación parcialmente generada por LLM, sin revisión por pares, y su hipótesis «no limit is reached» desplaza la terminación al modo ilimitado sin argumentar la finitud de eliminaciones ni la cota de precisión de PSLQ/LLL.
2. El **ledger de variantes**: qué paso usa Schanuel complejo (independencia de generadores; existencia de certificado para la relación mínima), qué paso es incondicional (bolas; identidad simbólica; cotas de separación en subproblemas algebraicos), y dónde bastaría Schanuel real o débil. Ni Richardson (según el survey) ni `tca` lo explicitan.
3. **Certificados verificables fuera del sistema**: bola con cota de Lipschitz reproducible, o identidad sobre un cuerpo de números comprobable en otro CAS o en Lean. `tca` devuelve un valor de verdad.
4. **Clase de 1997**: raíces no singulares de sistemas exponenciales con certificación de vecindad (Krawczyk/Newton–Kantorovich). `tca` lo lista como problema abierto.
5. **Reformulación incondicional** condicionada al preprint: enunciar el resultado como «teorema módulo OpenAI Teorema 1.1 (sin revisión humana)», con la tabla de verificaciones de Sutherland y la advertencia de correspondencia de enunciados. Ninguna fuente lo hace todavía.
6. **Benchmark cruzado** que incluya Mathematica, Maple y Sage SR, ausentes del benchmark de FLINT, y reporte respuestas erróneas (no solo indecisas).

**Qué no se encontró.** Ningún preprint posterior al 12-dic que use el teorema en un test de cero. HN discute decidibilidad en abstracto. Wikipedia registra el reclamo sin consecuencias algorítmicas. Zulip de Lean, MathOverflow y Wolfram Community quedan sin verificar (herramienta bloqueada o búsqueda agotada); se recomienda revisarlos manualmente antes de enviar.

## 6. Plan para un artículo ISSAC/JSC

1. **Aritmética de bolas con Arb** (`flint.acb` vía python-flint) en lugar de mpmath; elimina la guarda `2^(8−prec)`; certificar `CRootOf` con `qqbar` y comparar con `eval_rational`.
2. **Teorema de terminación.** Enunciado: «Sea E en la clase exp-log sobre Q̄. Bajo el Teorema 1.1 (Schanuel complejo), `decide(E)` termina con ZERO, NONZERO o UNDEFINED». Lemas: (a) finitud de eliminaciones; (b) sin relación, `eta(E) ≡ 0` o el valor es no nulo (Prop. 2 de `tca`, paso ii de Richardson); (c) la relación mínima tiene certificado tipo 1 o 2; (d) PSLQ halla una relación de norma ≤ M con precisión suficiente (Ferguson–Bailey–Arno 1999; fijar la cota tras leer el artículo, la AMS devolvió 403); (e) los cortes de rama se reducen a decidir realidad exacta de `(a − conj a)/2i`. Incluir el **ledger** por paso (complejo / real / débil / incondicional).
3. **Puntos algebraicos implícitos.** Representación de Richardson 1997 (sistema, aproximación, radio, test de Krawczyk) y extensión de `eta` a raíces de sistemas; es la parte con más novedad frente a `tca`.
4. **Complejidad.** Sin cotas salvo una conjetura de testigo (Shackell–van der Hoeven 2006); reportar precisión alcanzada y eliminaciones por caso.
5. **Benchmarks.** Catálogo de 871 problemas de FLINT (subconjunto exp-log; `src/python/gr_tower_profile.py` genera el reporte) más los 57 casos propios y los probes S1..S14; motores: prototipo, `tca` (limitado e ilimitado), Calcium, SymPy, Mathematica (`PossibleZeroQ`, `FullSimplify`), Maple (`testeq`, `evala`), Sage (`QQbar`, SR); columnas: ok, erróneo, indeciso, timeout, tiempo, tamaño del certificado.
6. **Certificados.** JSON con bola (centro, radio, cotas de Lipschitz por nodo) o identidad (relaciones, cuerpo de números, polinomio cero tras reducción); verificador independiente en python-flint; piloto en Lean de una identidad.
7. **Venue.** ISSAC 2027 (artículo completo si entra la clase 1997; si no, demo de software) o JSC con los puntos 2, 3 y 6; nota en ACM CCA como respaldo. Si FLINT publica un artículo sobre `tca` antes, el eje debe ser el teorema, el ledger y los certificados.

## 7. Fuentes

- OpenAI, «Schanuel's conjecture», openai/math, preprint 9-dic-2026, publicado 12-dic: github.com/openai/math (preprints/Schanuels-conjecture-December-11-2026/paper.pdf); `lean/formalization.yaml` (declaraciones `OAI.NumberTheory.Transcendence.schanuel`, `…Schanuel.finrank_span_discrepancy`, `…PadicSchanuel.trdeg_ge_rationalRank`). Leído el PDF.
- A. Sutherland, «Schanuel's Conjecture: Lean Verification Status», math.mit.edu/~drew/schanuel/ (act. 2026-12-12 22:01 UTC).
- Scientific American, J. Howlett, «Math war erupts…», 12-dic-2026; MadRobot Newsroom, 13-dic-2026; hn.today (HN, 116 puntos, 73 comentarios). Wikipedia «Schanuel's conjecture», editada 13-dic-2026 00:47 UTC.
- FLINT 3.7.0-dev: flintlib.org/doc/algorithms/exact/zero-testing.html, tower-design.html, effort-limits.html, overview.html, tca/index.html, ca/index.html (generado 2026-12-13, commit `ef6e41de1b`); PR github.com/flintlib/flint/pull/3010 (fusionado 13-dic-2026).
- F. Johansson, «Calcium: computing in exact real and complex fields», arXiv:2011.01728 (2020); ar5iv.
- Karimov, Nieuwveld, Ouaknine, Vahanwala, Worrell, «Algorithmic Applications of Schanuel's Conjecture» (2025), people.mpi-sws.org/~jnieuwve/Papers/algorithmic-schanuel25.pdf. Leído.
- T. Y. Chow, «What is a closed-form number?», Amer. Math. Monthly 106(5) 440–448 (1999); arXiv math/9805045.
- D. Richardson: ISSAC 1992 108–116 (10.1145/143242.143284); ISSAC 1995 104–109 (10.1145/220346.220360); JSC 24(6) 627–645 (1997, 10.1006/jsco.1997.0157); Math. Comput. Sci. 1(1) 21–37 (2007, 10.1007/s11786-007-0002-x); «The uniformity conjecture», LNCS 2064 253–272 (2001, 10.1007/3-540-45335-0_15). Metadatos vía Crossref y Semantic Scholar; textos no accesibles.
- D. Richardson, A. Elsonbaty, «Counterexamples to the uniformity conjecture», Comput. Geom. 33 (2006) 58–64.
- J. van der Hoeven, «Zero-testing, witness conjectures and differential diophantine approximation» (2001), texmacs.org/joris/witness/; «Counterexamples to witness conjectures» (2006), texmacs.org/joris/cexconj/; J. Shackell y J. van der Hoeven, «Complexity bounds for zero-test algorithms» (2006), texmacs.org/joris/zerotest/.
- A. Macintyre, A. J. Wilkie, «On the decidability of the real exponential field», Kreiseliana, A K Peters 1996, 441–467. A. J. Wilkie, JAMS 9(4) 1051–1094 (1996).
- J. Ax, «On Schanuel's conjectures», Ann. of Math. 93 (1971) 252–268.
- H. Ferguson, D. Bailey, S. Arno, «Analysis of PSLQ», Math. Comp. 68(225) 351–369 (1999).
- C. K. Yap, «Is it really zero?», KIAS Newsletter (2006), cs.nyu.edu/~exact/doc/isItZero.pdf. Leído. C. K. Yap, Fundamental Problems of Algorithmic Algebra, Oxford UP 2000. M. Mignotte, Mathematics for Computer Algebra, Springer 1992.
- Burnikel, Fleischer, Mehlhorn, Schirra, Algorithmica 27 (2000); Burnikel, Funke, Mehlhorn, Schirra, Schmitt, ESA 2001 / Algorithmica 55 (2009). LEDA `real`: algorithmic-solutions.info/leda_manual/real.html. Core Library: cs.nyu.edu/exact/.
- R. Risch, «Algebraic properties of the elementary functions of analysis», Amer. J. Math. 101 (1979); Rothstein, Caviness, SIAM J. Comput. 8 (1979) (teorema de estructura; citados en FLINT, no releídos).
- Wolfram: reference.wolfram.com/language/ref/PossibleZeroQ.html, RootApproximant.html, FullSimplify.html. Maple: maplesoft.com/support/help (testeq, evala). SymPy `sympy/core/expr.py` (`equals`). Sage `sage/symbolic/expression` (parcial). python-flint vía Context7 (`gr_complex_ca_ctx`, `is_zero`).
