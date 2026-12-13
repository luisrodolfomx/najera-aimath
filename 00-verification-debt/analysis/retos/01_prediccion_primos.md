# Reto 1. ¿Se pueden predecir los números primos con todo lo demostrado por IA en 2026?

Memo de evidencia, 13-dic-2026, 03:10. Pregunta de Luis Rodolfo Nájera Ramírez: «¿Podemos predecir números primos con todo lo sabido, con una técnica que combine todo lo IA-demostrado en las últimas semanas?».

Marcas: **[V]** leí la fuente primaria, o el dato sale del dataset propio (`data/processed/`, `data/raw/openai_math/CONTENTS.md`); **[S]** tomado de un resumen, catálogo, Wikipedia o fuente que cita a la primaria; **[I]** inferencia propia. Memos previos que no rehago: `implications/01_rh_computational_number_theory.md`, `antecedentes/01_which_grh_ledger.md`, `antecedentes/09_kit_grh_programacion.md`, `antecedentes/10_familia_142_factorizacion_determinista.md`.

Estado de las pruebas que uso como premisa (detalle en los memos previos): RH y GRH para L de Dirichlet de todo módulo están certificadas por kernel (Alpöge y Claude, 20-nov; replays de Sutherland y Rubinstein; comunicado Lean FRO y Mathlib del 21-nov nombra solo RH). ERH de Dedekind y Hecke de orden finito es un reclamo de OpenAI (familia 384, 11 y 12-dic) con Lean verificado por kernel y sin revisión humana del texto. Quasi-RH 7/8 (familia 003) tiene 2 de 3 manuscritos formalizados. Nada de esto está arbitrado.

## 0. Veredicto en cinco líneas

1. No. Ninguna combinación de RH, GRH, ERH, abc, quasi-RH o las 379 familias del corpus de OpenAI da una fórmula o un algoritmo que calcule el n-ésimo primo o el siguiente primo en tiempo polinomial en log n. Ese problema sigue abierto igual que el 19-nov-2026.
2. RH acota el error de li(x) a √x log x/(8π) (Schoenfeld 1976) y el hueco tras x a (22/25)√x log x (Carneiro, Milinovich y Soundararajan 2019). Esas cotas pasan de condicionales a teoremas. No se vuelven más pequeñas.
3. Hallar un primo determinista en [N, 2N] cuesta N^{1/2+o(1)} con o sin RH (Polymath 2012). Cramér con log² p, Legendre, Oppermann, Andrica y Firoozbakht siguen abiertas.
4. Lo único nuevo, «localización certificada» y «conteo certificado», ya está catalogado (RiskAverseTech/assuming-rh, 21 y 22-nov) y formalizado en Lean con versiones incondicionales que importan el archivo de Alpöge (senamakel/cramer-rh y schoenfeld-rh, 24 y 25-nov), todo sin revisión humana. No hay artículo de investigación nuevo aquí. Va como sección del kit y como filas del ledger. Cabe una nota divulgativa en español.
5. Mersenne: nada de 2026 toca a 2^p − 1 (cero menciones en el corpus). Lucas-Lehmer ya era determinista e incondicional. El único corolario con contenido sale de abc (familia 383): mayor factor primo de 2^n − 1 mayor que n^{2−ε} (Murty y Wong 2002), válido solo si el Lean de abc es fiel y la prueba sobrevive la revisión.

## 1. Qué puede significar «predecir primos»

La palabra mezcla cuatro problemas con estatus distinto. Conviene separarlos antes de responder.

### 1(a). Dar el n-ésimo primo, o el siguiente primo, en tiempo polinomial en log n

**Antes de 2026.** Abierto. Las dos rutas conocidas son contar y buscar.

- Contar. Calcular π(x) exacto cuesta O(x^{2/3} log^{−2} x) con el método combinatorio de Meissel, Lehmer, Lagarias, Miller, Odlyzko, Deléglise y Rivat, y O(x^{1/2+ε}) con el método analítico de Lagarias y Odlyzko (1987), que Platt implementó de forma rigurosa para obtener π(10^24) sin hipótesis [V, Platt arXiv 1203.5712]. El récord es π(10^29) (Walisch 2022) [V, Wikipedia]. Ningún método conocido baja de x^{1/2}; Polymath escribe «we do not know how to accomplish this» sobre x^{1/2−c} [V, ar5iv 1009.3956]. π(x) está en #P porque PRIMES está en P (AKS); si está en FP es un problema abierto [I, estándar].
- Buscar. Polymath (Math. Comp. 81, 2012): brute force O(N^{1+o(1)}); «the best unconditional algorithm, due to Odlyzko», O(N^{1/2+o(1)}); «if one assumes the Riemann hypothesis, then as is well known we obtain a prime in an interval» de longitud N^{1/2+o(1)}, es decir, RH da el mismo exponente 1/2 que el método incondicional. La conjetura de Cramér, hueco O(log² N), daría un algoritmo determinista en log^{O(1)} N y está «well out of reach of current technology» [V, ar5iv 1009.3956].
- Estimar en vez de calcular. Bajo RH, Arias de Reyna y Toulisse (J. Théor. Nombres Bordeaux 25, 2013, Teorema 6.2): |p_n − li^{−1}(n)| < (1/π)√n (log n)^{5/2} para n ≥ 11, y la cota es equivalente a RH [S, catálogo assuming-rh; el abstract de arXiv 1203.5413 no trae la fórmula]. Esto da p_n con ±√n log^{2.5} n de error en tiempo polinomial. No da p_n.

**Con RH certificada.** La estimación de Arias de Reyna y Toulisse pasa a teorema. Nada cambia en los exponentes 1/2 y 2/3. Polymath ya había señalado que RH no mejora la búsqueda determinista.

**Con los reclamos de OpenAI.** Nada. Quasi-RH 7/8 da π(x) = li(x) + O(x^{7/8+ε}), más débil que RH [I].

**Sigue igual.** No hay fórmula ni algoritmo polinomial para p_n ni para π(x). El hueco entre «estimar con error √n polylog» y «calcular exacto» es exactamente el que RH no cierra.

### 1(b). Contar o estimar π(x) con error certificado

**Antes de 2026.**
- Von Koch 1901: RH equivale a π(x) = li(x) + O(√x log x) [S].
- Schoenfeld 1976 (Math. Comp. 30, 337 a 360, Corolario 1, desigualdad (6.18)): bajo RH, |π(x) − li(x)| < √x log x/(8π) para x ≥ 2657; |ψ(x) − x| < √x log² x/(8π) para x ≥ 73.2; |θ(x) − x| < √x log² x/(8π) para x ≥ 599 [S: Wikipedia «Riemann hypothesis» y «Prime-counting function», Büthe arXiv 1410.7015, Lee y Nosal ec. (1), catálogo assuming-rh y README de schoenfeld-rh coinciden; AMS devolvió 403 y no leí el original].
- Lee y Nosal (arXiv 2312.05628 v4, oct-2025): bajo RH, |ψ(x) − x| y |θ(x) − x| ≤ √x log x (log x − log log x)/(8π) para x ≥ 101 (ψ) y x ≥ 2657 (θ) [V, abstract]. «All of our bounds are explicit and assume the Riemann Hypothesis» [V].
- Incondicional: sin ahorro de potencia (de la Vallée Poussin; Korobov y Vinogradov); explícitos de Rosser y Schoenfeld, Platt y Trudgian, Johnston y otros, todos con términos exp(−c√log x) o exp(−c (log x)^{3/5}) [S].

**Con RH certificada.** Schoenfeld y Lee y Nosal pasan a teoremas incondicionales. En Lean: senamakel/schoenfeld-rh prueba `Schoenfeld.schoenfeld_of_RH` (las tres cotas con 1/(8π) y umbrales 73.2, 599 y 2657) tomando `RiemannHypothesis` de Mathlib como hipótesis, y una carpeta `Unconditional/` que importa el repositorio riemann-hypothesis certificado y entrega `schoenfeld_statement` sin hipótesis. Advertencias del propio README: «Work in progress»; los teoremas principales dependen de 24 `native_decide`; la versión débil `schoenfeld_weak_of_RH` (constantes 1/8, 1/4 y 9/20) usa solo los tres axiomas estándar [S, fetch del README]. El catálogo assuming-rh marca la entrada `schoenfeld-prime-counting-error` como `unlocked`, `ai-classified`, con la nota de que no la marca `lean-verified` por esos `native_decide` [V, YAML descargado].

**Con los reclamos de OpenAI.** Quasi-RH 7/8 (familia 003, formalizada) daría el primer ahorro de potencia incondicional en el error de π(x), x^{7/8+ε}, sin pasar por Alpöge, si el enunciado Lean es fiel [I]. Queda superado por RH.

**Sigue igual.** √x es el orden correcto: Littlewood (1914) probó que π(x) − li(x) cambia de signo infinitas veces y es Ω(√x log log log x / log x) [S]. Ninguna cota puede bajar del orden √x. RH fija la constante, no el exponente.

### 1(c). Localizar un primo garantizado en un intervalo dado

**Antes de 2026, bajo RH.**
- Cramér 1920 (Ark. Mat. Astr. Fys. 15, no. 5, 1 a 32): p_{n+1} − p_n = O(√p_n log p_n) [S; referencia [14] de CMS leída en ar5iv; Wikipedia fecha el resultado condicional en 1936, Acta Arith. 2, que es el artículo de la conjetura]. Cramér 1936 conjetura O(log² p_n).
- Dudek 2015 (Int. J. Number Theory 11, 771 a 778; arXiv 1402.6417): hay primo en (x − (4/π)√x log x, x] para todo x ≥ 2; la constante baja a 1 + ε para x grande; en (x, x + (3+ε)√x log x] hay más de √x primos para x grande [V, abstract]. **Corrección al encargo:** el resultado de Dudek sobre primos entre cubos consecutivos es otro artículo (arXiv 1401.4233) y es **incondicional**: primo entre n³ y (n+1)³ para todo n ≥ exp(exp(33.217)) [V, abstract]. No usa RH.
- Dudek, Grenié y Molteni 2016 (IJNT 12, 1391 a 1407): c(x) = 1 + 4/log x [S, citado en CMS].
- Carneiro, Milinovich y Soundararajan 2019 (Comment. Math. Helv. 94, 533 a 568; arXiv 1708.04122), Teorema 5: «Assume the Riemann hypothesis. Then, for x ≥ 4, there is always a prime number in the interval [x, x + (22/25)√x log x]»; la prueba se reduce a x ≥ 4·10^18 por la verificación de p_{n+1} − p_n < log² p_n hasta 4·10^18. Corolario 4: limsup (p_{n+1} − p_n)/(√p_n log p_n) < 21/25 [V, ar5iv].
- Chamberland y Straub (arXiv 2602.22502, 26-feb-2026): bajo RH, combinando CMS con el cómputo de Sorenson y Webster, hay primo en [x^{2+δ}, (x+1)^{2+δ}] para todo real x ≥ 1 si δ ≥ 1/4, y para x ≥ x₀(δ) si 0 < δ < 1/4 [V, abstract]. Con δ = 1 esto da primo entre n³ y (n+1)³ para todo n ≥ 1 [I, caso particular directo].
- Progresiones aritméticas, bajo GRH de Dirichlet: Bach y Sorenson 1996, menor primo p(q, a) ≤ 2(q log q)² [S]; Lamzouri, Li y Soundararajan 2015 (Math. Comp. 84, Cor. 1.2), p(q, a) ≤ (φ(q) log q)² para q > 3 [V en memo 09].
- Incondicional: Baker, Harman y Pintz, hueco O(p^{0.525}), sin constantes explícitas [V, Wikipedia]; Linnik con exponente 5 (Xylouris) [S]; Bertrand-Chebyshev y los intervalos explícitos de Dusart y sucesores, de longitud x/log^k x [S].

**Con RH y GRH de Dirichlet certificadas.** Todo lo anterior queda incondicional. En Lean: senamakel/cramer-rh prueba `Cramer.cmsPrimeInterval_of_RH` (el intervalo con 22/25 para x ≥ 4), `Cramer.primeInShortInterval_107_of_RH` (107/100 para x ≥ 2) y `Cramer.cramer_of_RH`, todas con `RiemannHypothesis` de Mathlib como argumento; la carpeta `Unconditional/` importa leanprover-community/riemann-hypothesis (commit 507a75d91d) y entrega `cramer_cmsPrimeInterval` sin hipótesis; tres axiomas estándar, sin `sorry` ni `native_decide` según el README; «Work in progress» [S, fetch del README]. El catálogo assuming-rh marca `dudek-primes-short-intervals` como `lean-verified` con la nota: «The cited formalization was written by AI agents and is three days old. What is checked is the implication from the hypothesis to this result. It is not a check of the announced proof, and the build was run by an AI system, not reviewed by a person» [V, YAML descargado].

**Con los reclamos de OpenAI.** La ERH de Dedekind (384) convierte en incondicionales, si es fiel, el Chebotarev efectivo de Lagarias y Odlyzko 1977 y la cota de Lagarias, Montgomery y Odlyzko 1979 para el menor primo con un símbolo de Artin dado (c log² |d_L|), es decir, localizar un primo con comportamiento de factorización prescrito en un cuerpo de números [S, memo antecedentes/01 y entradas `least-prime-ideal-with-given-artin-symbol` del catálogo]. Para primos racionales no añade nada a lo que ya da Dirichlet.

**Sigue igual.** Legendre (primo entre n² y (n+1)²) no se sigue de RH: el hueco entre cuadrados es 2n + 1 ≈ 2√x y RH solo da √x log x [I, estándar]. Oppermann, Andrica, Firoozbakht y Cramér log² p siguen abiertas; Wikipedia las lista como «much weaker but still unproven upper bounds on prime gaps» [V]. Las cotas que RH hace teoremas son holgadas en la práctica: para x ≈ 2^64 el intervalo garantizado tiene 1.7·10^11 enteros frente a los ≈ 2,000 que predice la heurística log² x (memo 09).

### 1(d). Certificar primalidad de forma determinista

**Antes de 2026.** AKS 2002, polinomial e incondicional, impráctico; ECPP aleatorizado con certificado verificable; APRCL; Miller 1976 bajo GRH de Dirichlet con la cota de Bach 1990 (testigo primo < 2 ln² n), Õ(log⁴ n); Qin y Sun (arXiv 2612.17054, 10-dic-2026) casi cúbico bajo GRH de Dirichlet [V, memo 09]. Para Mersenne, Lucas-Lehmer desde 1878/1930, determinista e incondicional (sección 4).

**Con GRH de Dirichlet certificada.** Miller con la cota de Bach queda incondicional; amrehan/grh-miller ya lo formalizó con un `millerPrime` ejecutable que depende del archivo de Alpöge [V, memo 09]. Qin y Sun siguen escribiendo «under GRH».

**Con los reclamos de OpenAI.** Nada para enteros. Lo que cambia es la factorización de polinomios sobre F_{p^m} (memo 10).

**Sigue igual.** El tiempo de ejecución. Se gana certeza, no velocidad.

### Resumen de la sección

| Sentido | Antes de 2026 | RH y GRH-Dirichlet certificadas (Alpöge) | Reclamos de OpenAI (384, 003, 383) | Sigue igual |
|---|---|---|---|---|
| (a) p_n exacto en poly(log n) | Abierto; π(x) en x^{1/2+o(1)}; búsqueda determinista N^{1/2+o(1)} | Nada en exponentes; estimación de p_n con error (1/π)√n log^{5/2} n pasa a teorema | Nada | Abierto |
| (b) π(x) con error certificado | Schoenfeld y Lee-Nosal bajo RH | Pasan a teoremas; Lean con 24 `native_decide` (senamakel) | Quasi-RH 7/8 da x^{7/8+ε} sin Alpöge, si fiel | El orden √x es óptimo (Littlewood) |
| (c) Primo garantizado en intervalo | Cramér, Dudek, DGM, CMS, Chamberland-Straub bajo RH; LLS bajo GRH | Todo incondicional; Lean sin `native_decide` (senamakel/cramer-rh) | Chebotarev efectivo en cuerpos de números, si 384 es fiel | Legendre, Cramér log² p, Oppermann, Andrica, Firoozbakht |
| (d) Certificar primalidad | AKS, ECPP incondicionales; Miller-Bach bajo GRH | Miller-Bach incondicional (Lean: amrehan) | Nada para enteros | Tiempos de ejecución |

## 2. Veredicto directo y quién ya lo dijo

**No existe, ni con todo lo demostrado en 2026, una técnica que prediga el siguiente primo o el n-ésimo primo en tiempo polinomial en log n.** Las razones, cada una verificada por separado:

1. RH acota el error de li(x). No lo elimina. La cota √x log x/(8π) es del orden correcto por Littlewood, así que ninguna hipótesis sobre ceros puede dar li(x) ± o(√x) [S].
2. Calcular π(x) exacto sigue costando x^{1/2+o(1)} con Lagarias y Odlyzko o Platt, y x^{2/3} con los métodos combinatorios. Ninguno usa RH como insumo ni mejora con ella [V, Platt].
3. Los huecos bajo RH son O(√p log p) (Cramér 1920; 22/25 explícito en CMS). No son O(log² p). Polymath lo dice con claridad: con RH se obtiene un primo determinista en N^{1/2+o(1)}, el mismo exponente que sin RH; Cramér daría polinomial y está fuera de alcance [V].
4. «Combinar todo lo IA-demostrado» no produce sinergia. Cada pieza acota una cosa distinta: RH el error y los huecos racionales; GRH de Dirichlet las progresiones y los testigos de Miller; ERH de Dedekind (reclamo) la distribución de Frobenius en cuerpos de números; abc (reclamo) los radicales; quasi-RH 7/8 una franja más débil que RH; la familia 026 va en sentido contrario, pues prueba que una proporción positiva de huecos supera C log p para todo C. No hay una desigualdad conocida que, sumando esas cotas, baje el exponente 1/2 de la búsqueda ni el orden √x del error [I].

**Qué sí es nuevo y qué tan nuevo es.** Dos cosas pasan a ser teoremas por primera vez, condicionadas a la aceptación comunitaria del archivo de Alpöge:

- *Localización certificada*: para todo x ≥ 4 hay un primo en [x, x + (22/25)√x log x], y para q > 3 un primo ≡ a (mod q) por debajo de (φ(q) log q)². Con búsqueda lineal más Miller determinista (bases primas < 2 ln² n) se obtiene `next_prime(x)` con cota de peor caso explícita y sin hipótesis, todo incondicional por primera vez.
- *Conteo certificado*: |π(x) − li(x)| < √x log x/(8π) para x ≥ 2657, y |p_n − li^{−1}(n)| < (1/π)√n (log n)^{5/2} para n ≥ 11.

Quién ya lo dijo desde el 20-nov (búsqueda del 13-dic):

- **RiskAverseTech/assuming-rh** (21 y 22-nov): 715 entradas; entre ellas `schoenfeld-prime-counting-error`, `cramer-prime-gap-bound`, `dudek-primes-short-intervals`, `prime-gaps-limsup-below-21-25-sqrt-p-log-p`, `primes-between-consecutive-powers-above-squares` (Chamberland y Straub), `nth-prime-inverse-logarithmic-integral-explicit-bound` (Arias de Reyna y Toulisse), `least-prime-in-arithmetic-progression` (LLS), `explicit-prime-counting-in-arithmetic-progressions`, `primes-short-intervals-dudek-grenie-molteni`, `pnt-short-intervals-explicit-lee`, `mean-square-pnt-error-limsup-0-8603`. Todas `unlocked` bajo RH o GRH-Dirichlet. Todas `ai-classified`; ninguna `human-checked` [V, listado completo de 715 archivos descargado por la API de GitHub y filtrado con `python -I`; siete YAML leídos].
- **senamakel** (GitHub, 24 y 25-nov): `cramer-rh` (CMS 22/25, 107/100, Cramér, media cuadrática de ψ(x) − x) y `schoenfeld-rh` (las tres cotas de Schoenfeld), ambos con carpeta `Unconditional/` que importa el archivo certificado de Alpöge. El catálogo los describe como «written by AI agents». Sin revisión humana. `schoenfeld-rh` depende de 24 `native_decide` en los teoremas con constante 1/(8π) [S, READMEs y YAML].
- **Tao**, «G.R.H. Polymath» (24-nov): ni el post ni los comentarios visibles mencionan huecos, Cramér, Schoenfeld, Legendre, Mersenne, Miller ni algoritmos; un comentarista (Luca Donà, 27-nov) recuerda que RH equivale a la cota clásica del error de conteo [V, fetch]. Calegari (23-nov) tampoco (memo implications/01).
- **Prensa y foros**: Scientific American, TechCrunch, Slashdot, Physics Forums, eWeek y otros cubren el anuncio. Ninguno discute consecuencias concretas sobre primos ni «predicción». No encontré hilo de Hacker News ni post de Granville o Kowalski sobre el tema (tres búsquedas) [S, resultados de búsqueda].
- **Wikipedia**: el artículo «Riemann hypothesis» ya cuenta la prueba de Alpöge; «Prime-counting function» y «Cramér's conjecture» siguen presentando Schoenfeld y Cramér como condicionales [V, fetches del 13-dic].
- **Lo que no revisé**: Mathstodon (no indexado por los buscadores usados), Zulip de Lean fuera del archivo público, y la lista pari-users de diciembre más allá de lo citado en el memo antecedentes/01.

Conclusión: el contenido matemático de «localización y conteo certificados» ya está dicho dos veces, por un catálogo y por una formalización, ambos generados por IA y sin auditoría humana. La única novedad disponible es esa auditoría.

## 3. Propuesta concreta y honesta

**No hay artículo de investigación nuevo aquí.** Los teoremas tienen entre 50 y 106 años; la deducción desde RH es inmediata; el catálogo y las formalizaciones ya existen. Tres salidas con valor real, en orden de recomendación:

**A. Integrar al kit y al ledger (recomendado; sin costo adicional de novedad).**
- Kit NT-GRH (artículo 1 del plan, memo 09): sección «`next_prime` con cota de peor caso certificada» con la tabla de candidatos por tamaño (1.7·10^11 a 64 bits; 1.4·10^21 a 128), y sección «`prime_count_bounds(x)`» que devuelve el intervalo [li(x) − √x log x/(8π), li(x) + √x log x/(8π)] y la cota de p_n. Más una tabla «qué conjeturas sobre primos siguen abiertas tras RH» (Legendre, Cramér log², Oppermann, Andrica, Firoozbakht, gemelos, Goldbach), porque es la pregunta que todo lector hará.
- Ledger «Which GRH» (artículo 5): filas nuevas Schoenfeld 1976, Cramér 1920, Dudek 2015, DGM 2016, CMS 2019, Chamberland y Straub 2026, Arias de Reyna y Toulisse 2013, con hipótesis exacta (RH), grado epistémico, teorema Lean de senamakel y la observación sobre `native_decide`. El punto publicable del ledger es justo ese: el catálogo marca `lean-verified` a una formalización de tres días escrita por agentes y compilada por un agente.

**B. Nota divulgativa en español (6 a 8 páginas).**
Título: «¿Se pueden predecir los primos ahora que la hipótesis de Riemann es un teorema?». Contenido: los cuatro sentidos de la sección 1, la tabla «qué cambia y qué no», el ejemplo numérico del intervalo a 2^64, y la aclaración sobre Mersenne. Venue: *La Gaceta de la RSME* o *Miscelánea Matemática* (SMM); versión corta para *Olympiads in Informatics* orientada a entrenadores. Novedad: pedagógica; no hay texto así en español y los textos en inglés hallados son de prensa. Riesgo: medio de que *Quanta* o *Notices AMS* publiquen algo equivalente en inglés antes de marzo; bajo en español. No cuenta como investigación para el doctorado; cuenta como difusión.

**C. Aporte técnico pequeño con teorema o formalización (opcional).**
Eliminar los 24 `native_decide` de `schoenfeld-rh` para que la cota 1/(8π) dependa solo de los tres axiomas (hoy solo la versión 9/20 lo logra), o auditar la fidelidad de los enunciados Lean de senamakel contra Schoenfeld 1976 y CMS 2019 y publicar el resultado. Venue: nota corta en ITP o CPP, o PR al repositorio más informe en el ledger. Factibilidad media (semanas, no meses). Riesgo alto de que el autor del repositorio lo haga antes.

Lo que **no** recomiendo: un artículo titulado «Unconditional explicit bounds for primes in short intervals after the proof of RH». Sería un corolario de una línea de resultados ajenos, ya catalogado y ya formalizado.

## 4. Primos de Mersenne

**Veredicto directo.** Ningún resultado de 2026 permite predecir el siguiente exponente p con 2^p − 1 primo, ni acota cuál lo será. Lucas-Lehmer ya era determinista e incondicional y RH no lo acelera. El crédito en GIMPS lo recibe quien ejecuta la prueba en su equipo y la verifica; una predicción sin prueba no genera crédito ni premio. Lo único con contenido nuevo está en los *factores* de los Mersenne compuestos y depende de reclamos de OpenAI sin revisión humana (abc y ERH de Dedekind), no de RH.

### 4.1. Qué dicen los resultados de 2026 sobre M_p = 2^p − 1

Grep sobre `CONTENTS.md` (9,452 líneas, 379 familias) [V]:

| Término | Coincidencias |
|---|---|
| `Mersenne` | 0 |
| `2^p`, `2^{p}` | 0 |
| `Wagstaff` | 0 |
| `Lucas` | 0 |
| `Lenstra` | 0 |
| `Pomerance` | 2 (familia 012, conjetura de Erdős y Pomerance sobre P⁺(n) y P⁺(n+1); nada de Mersenne) |
| `Schanuel` en cabeceras | 0 |

- **RH y GRH.** Controlan π(x) y los huecos. No dicen nada sobre qué exponentes p dan primo. Ser primo de Mersenne es una propiedad de la forma 2^p − 1, no de la posición en la recta; la cota (22/25)√x log x evaluada en x = 2^{136,279,841} tiene tamaño 2^{68·10^6} y es irrelevante [I].
- **abc (familia 383, 3 de 3 manuscritos formalizados, exposición 0).** Es la única familia con un corolario concreto. Con a = 2^n − 1, b = 1, c = 2^n: rad(2^n − 1) ≥ 2^{n(1−ε)}/K'_ε, así que la parte no libre de cuadrados de M_n es a lo sumo K'_ε 2^{εn} [I, elemental]. Murty y Wong (2002, «The ABC conjecture and prime divisors of the Lucas and Lehmer sequences») probaron bajo abc que P(a^n − 1) ≫ n^{2−ε} para a > 1 [S, Akbary y Yazdani arXiv 1505.06500 y Ford, Luca y Shparlinski ar5iv 0704.1327], lo que resuelve la conjetura de Erdős P(2^n − 1)/n → ∞. Si el Lean de la familia 383 es fiel y la prueba sobrevive la revisión, ese corolario queda incondicional; como la familia afirma que K_ε es computable para ε racional, la cota podría hacerse efectiva [I]. Comparación: incondicional, Stewart 2013 da P(2^n − 1) > n exp(log n/(104 log log n)) [V, abstract arXiv 1008.1274]; bajo GRH para «various Kummerian fields», Murata y Pomerance 2004 dan P(2^n − 1) > n^{4/3}/log log n para casi todo n [S, citado por Ford, Luca y Shparlinski]. abc no decide si todo M_p con p primo es libre de cuadrados: un factor q² exige un primo de Wieferich q con ord_q(2) = p, y la cota del radical deja espacio para factores pequeños [I].
- **ERH de Dedekind (familia 384).** Engberg y Pollack 2020, Teorema 1.3: Σ 1/d sobre los d que dividen a algún 2^n − 1 con n ≤ x es (1/2 + o(1)) log x, bajo GRH para zetas de Dedekind (entra por el teorema de Kurlberg sobre el orden de 2 módulo n, familia de cuerpos de Kummer); confirma una conjetura de Pomerance. Sus Teoremas 1.1 y 1.2 necesitan además Elliott-Halberstam y siguen condicionales [S, abstract y YAML `mersenne-divisors-reciprocal-sum-by-order-of-two`, marcado `still-conditional` por el catálogo porque Alpöge no cubre Kummer]. Pasaría a `unlocked` solo bajo el reclamo 384.
- **Schanuel (familias de transcendencia).** Sin relación con 2^p − 1 [I].
- **Artin (familia 029, sin Lean).** Habla de primos q con ord_q(2) = q − 1. Un primo q divide a M_p si y solo si ord_q(2) = p. Son condiciones distintas; no hay puente [I].
- **Huecos grandes (familia 026, doc Lean, resultado principal sin formalizar; y el manuscrito de agosto de 2026 «A Tilted Residue-Class Construction for Long Prime-Free Intervals», firmado por GPT-5.6 Sol, con Lean de Boris Alexeev, que mejora la cota de Ford, Green, Konyagin, Maynard y Tao).** Prueban irregularidad. Nada de Mersenne [S, Wikipedia «Cramér's conjecture»; V dataset].

### 4.2. Por qué Lucas-Lehmer ya es determinista e incondicional, y qué cuesta

Enunciado: para p primo impar, con s₀ = 4 y s_k = s_{k−1}² − 2, M_p es primo si y solo si s_{p−2} ≡ 0 (mod M_p). Lucas 1878, demostración completa de Lehmer 1930 [V, Wikipedia «Lucas-Lehmer primality test»]. La prueba es álgebra en el anillo Z[√3] módulo M_p; no usa ceros de ninguna función L. Por eso ninguna hipótesis analítica, ni su demostración, la toca [I].

Costo: p − 2 cuadraturas de un número de p bits módulo M_p. Con multiplicación por FFT cada cuadratura cuesta O(p log p log log p), total O(p² log p log log p), es decir Õ(p²); con multiplicación escolar, O(p³) [V, Wikipedia]. Para p = 136,279,841 son 1.36·10^8 cuadraturas de 136 M bits; GIMPS las ejecuta en GPU con verificación por certificado y comprobación doble [S]. RH no cambia una sola operación de ese bucle.

Heurística de Lenstra, Pomerance y Wagstaff (Wagstaff 1983; Lenstra y Pomerance sugirieron la razón 2^{1/e^γ}): el número de primos de Mersenne con exponente p ≤ x es ≈ (e^γ/log 2) log x ≈ 2.5695 log x; entre x y 2x se esperan ≈ e^γ ≈ 1.781; la probabilidad de que M_p sea primo es ≈ e^γ log(ap)/(p log 2), con a = 2 si p ≡ 3 (mod 4) y a = 6 si p ≡ 1 (mod 4). La página de Prime Pages la presenta como plausible, «and eventually hope for a proof someday» [V, t5k.org/mersenne/heuristic.html]. Sigue siendo heurística. Ni siquiera se sabe si hay infinitos primos de Mersenne: «it is not even known whether the set of Mersenne primes is finite or infinite» [V, Wikipedia]. Nada de 2026 lo cambia (grep en 4.1).

### 4.3. ¿Hay alguna forma honesta de «predecir» el siguiente exponente?

No. Lo que se sabe:

1. Si M_p es primo, p es primo (necesario, no suficiente: M_11 = 23 · 89) [V, Wikipedia].
2. Todo primo q que divide a M_p con p primo cumple q ≡ 1 (mod 2p), es decir q = 2kp + 1, y q ≡ ±1 (mod 8) [V, Wikipedia]. GIMPS usa esto para la criba de factores pequeños (*trial factoring* sobre los candidatos 2kp + 1 con la restricción módulo 8) y el método P − 1 antes de gastar una prueba completa [S].
3. La probabilidad heurística e^γ log(ap)/(p log 2) es todo lo que hay como «predicción». Para p ≈ 10^8 vale ≈ 3·10^{−7}; ningún teorema la convierte en certeza ni excluye exponentes [I con la fórmula de 4.2].
4. RH no restringe cuál p da primo. Tampoco GRH, ERH ni abc.

Estado: el mayor conocido es M136279841 (41,024,320 dígitos), hallado por Luke Durant el 12-oct-2024 y anunciado el 21-oct-2024; 52 primos de Mersenne conocidos [V, Wikipedia]. La búsqueda del 13-dic-2026 no encontró ningún descubrimiento posterior [S, resultados de búsqueda; no consulté el servidor de GIMPS].

### 4.4. Atribución en GIMPS

Reglas leídas en mersenne.org/legal [V]:

- «Awardee» es el Participante «whose computer achieves a research discovery for which an award exists», o el grupo que representa. Si no es dueño del equipo necesita «written evidence satisfactory to the GIMPS board of directors» de autoridad sobre él.
- «No money will be awarded until the discovery is independently verified.» Para el premio de 100 millones de dígitos, además «EFF validates GIMPS' claim».
- Descubrimientos simultáneos: gana «the first to either send their result to the GIMPS PrimeNet server» (o por correo).
- Premios: Mersenne Prime Award de 3,000 USD, pagadero a un solo Awardee; premio EFF de 100 millones de dígitos repartido en 50,000 USD al descubridor, 50,000 a una organización de caridad matemática y 50,000 retenidos por GIMPS.
- No hay ninguna cláusula sobre «predecir» o reclamar un primo sin ejecutar la prueba. Si la evidencia no es satisfactoria, «it will be treated as an unclaimed award».

Conclusión: el crédito y el premio van a quien ejecuta la prueba en su equipo y la verifica. Una predicción, aun si fuese correcta, no entra en las reglas.

### 4.5. Propuesta alternativa con valor real

- **Sí, pequeña:** una subsección del ledger (artículo 5) titulada «Qué dicen y qué no dicen las pruebas de 2026 sobre los números de Mersenne», con cuatro filas: Murty y Wong 2002 (abc → familia 383, sin revisión humana), Murata y Pomerance 2004 (GRH Kummer → solo familia 384), Engberg y Pollack 2020 Teorema 1.3 (ERH-Dedekind → solo 384) y Teoremas 1.1 y 1.2 (Elliott-Halberstam, sigue condicional). Valor: corrige la lectura de prensa de que «RH predice primos» y documenta que lo único que se mueve en Mersenne pasa por reclamos no revisados. Costo: un día.
- **No:** cotas «incondicionales tras RH» para factores de Mersenne compuestos. RH sola no da ninguna cota sobre P(2^n − 1) que yo haya encontrado; las que existen usan Kummer (Murata y Pomerance) o abc (Murty y Wong). Dependen de OpenAI, no de Alpöge [I, con las fuentes de 4.1].
- **No:** cualquier ruta computacional. El premio EFF de 150,000 USD por 100 millones de dígitos se gana con cómputo bajo las reglas de 4.4.

## 5. Familias del corpus de OpenAI relacionadas con primos

Fuente: `CONTENTS.md`, `families.csv` y `manuscripts.csv` [V]. «Lean» = `lean_doc` / manuscritos con `formalized_main_result = 1` sobre el total. «Exposición» = valor `exposure` de cada manuscrito (0 significa sin ancestros sin formalizar en la cadena).

| Nº | Título | Fecha(s) | Lean | Exposición | Qué dice | ¿Cambia algo para «predecir»? |
|---|---|---|---|---|---|---|
| 003 | The quasi-Riemann hypothesis | 30-sep, 1-oct, 5-oct | sí; 2 de 3 (7/8 y Landau-Siegel sí; 11/12 no) | 0, 0, 1 | Toda L de Dirichlet y toda Hecke de orden finito sobre Q(√−3) libre de ceros en Re s > 7/8; exclusión uniforme de ceros de Landau-Siegel | No. Da π(x) = li(x) + O(x^{7/8+ε}), más débil que RH; Siegel queda superado por GRH |
| 007 | Ordinary two-point correlations and the corrected Elliott conjecture | 24-sep | doc sí; 0 de 1 | 1 | Chowla binaria con O(X/log^c X) | No. Correlaciones de Liouville, no posición de primos |
| 011 | Prime-factor statistics of p − 1 | 17-sep, 24-sep (2) | no; 0 de 3 | 3, 2, 2 | Ley de Poisson-Dirichlet para los factores de p − 1 (Ford, Konyagin y Luca) | No. Estadística, sin Lean |
| 012 | Independent largest prime factors of consecutive integers | 24-sep | doc sí; 0 de 1 | 1 | Erdős y Pomerance: P⁺(n) y P⁺(n+1) independientes | No |
| 013 | Ostmann's inverse Goldbach conjecture | 24-sep | doc sí; 0 de 1 | 2 | Los primos no son A + B salvo modificación finita | No. Dice que los primos no tienen estructura aditiva |
| 021 | A quadratic bound for Jacobsthal's function | 25-sep | sí; 1 de 1 | 0 | Todo intervalo de Ck² enteros contiene uno coprimo con cualquier n de k factores primos | No directamente. Es el modelo de criba de los huecos; acota coprimalidad, no primalidad |
| 026 | Positive lower density of large prime gaps | 25-sep | doc sí; 0 de 1 | 1 | Proporción positiva de huecos > C log p_n para todo C | En contra: prueba irregularidad; no da cota superior |
| 028 | Uniformly bounded components of Gaussian-prime graphs | 26-sep | sí; 1 de 1 | 0 | Conjetura del foso gaussiano: sin caminatas de paso acotado | No. Huecos en Z[i], sin localización |
| 029 | Primitive roots for every admissible integer base | 4-oct (2) | no; 0 de 2 | 5, 6 | Infinitud de Artin para toda base admisible; franja libre de ceros uniforme para Hecke sobre ciclotómicos con ζ₁₂ | No. Sin Lean; no toca Mersenne (ver 4.1) |
| 142 | Deterministic polynomial factorization over prime fields | 4-oct | no; 0 de 1 | 6 | Factorización determinista en F_p[x] en tiempo ((n+1) log p)^{10^12}, sin GRH | No. Factoriza polinomios, no localiza primos; sin Lean (memo 10) |
| 182 | Power savings for intersective polynomial differences and prime arguments | 24-sep, 5-oct (2) | doc sí; 0 de 3 | 1, 4, 1 | Ahorro de potencia para diferencias h(p) con p primo | No |
| 279 | Exact quantum factoring over a fixed finite gate set | 25-sep | doc sí; 0 de 1 | 1 | Factorización cuántica exacta con probabilidad 1 | No. Factoriza, no predice |
| 383 | Diophantine problems (abc sobre todo cuerpo de números, Vojta efectivo, Zilber-Pink) | 11-dic (3) | sí; 3 de 3 | 0, 0, 0 | abc con K_ε computable para ε racional | Solo para Mersenne compuestos: Murty y Wong P(2^n − 1) ≫ n^{2−ε} (sección 4.1); nada para localizar primos |
| 384 | The extended Riemann hypothesis for Dedekind zeta functions | 11-dic | sí; 1 de 1 | 0 | RH, GRH de Dirichlet primitivos, ERH para todo cuerpo de números, Hecke de orden finito y Artin con factores de Euler omitidos | Sí, para (c) en cuerpos de números: Chebotarev efectivo; nada para primos racionales que no dé ya Alpöge |

Familias buscadas y ausentes del corpus: Goldbach binario, primos gemelos, Mersenne, Bertrand explícito, Hardy-Littlewood (k-tuplas), correlación de pares de Montgomery, fórmula explícita, Dickson, Bateman-Horn, Schinzel, Bunyakovsky, Legendre, Oppermann, Andrica, Firoozbakht, Cramér (cota superior), Linnik, Chebotarev como título, Bombieri-Vinogradov (solo aparece Bombieri-Lang en 383) [V, grep].

## 6. Fuentes

Corpus y dataset propio
- `data/raw/openai_math/CONTENTS.md` (líneas 66 a 93, 166, 266, 300, 316, 570, 650 a 659, 682, 698 a 716, 3436 a 3445, 4220 a 4245, 7004 a 7011, 9405 a 9448) [V]
- `data/processed/families.csv`, `data/processed/manuscripts.csv` [V]

Cotas bajo RH y GRH
- Dudek, On the Riemann hypothesis and the difference between primes, IJNT 11 (2015): https://arxiv.org/abs/1402.6417 [V abstract]
- Dudek, An explicit result for primes between cubes: https://arxiv.org/abs/1401.4233 [V abstract]
- Carneiro, Milinovich y Soundararajan, Fourier optimization and prime gaps, CMH 94 (2019): https://arxiv.org/abs/1708.04122 y https://ar5iv.labs.arxiv.org/html/1708.04122 (Teorema 5, Corolario 4, referencias [14], [15], [19], [20]) [V]
- Chamberland y Straub, Weakening the Legendre Conjecture: https://arxiv.org/abs/2602.22502 [V abstract]
- Lee y Nosal, Sharper bounds for the error in the prime number theorem assuming RH: https://arxiv.org/abs/2312.05628 y https://arxiv.org/html/2312.05628v4 [V abstract; ec. (1) con Schoenfeld]
- Büthe, Estimating π(x) and related functions under partial RH assumptions: https://arxiv.org/pdf/1410.7015 [S, fragmento de búsqueda]
- Arias de Reyna y Toulisse, The n-th prime asymptotically, JTNB 25 (2013): https://arxiv.org/abs/1203.5413 [V abstract; la cota explícita viene del catálogo]
- Lamzouri, Li y Soundararajan 2015: ver memo antecedentes/09 (ar5iv 1309.3595) [V]
- Schoenfeld 1976, Math. Comp. 30, 337 a 360, doi 10.1090/S0025-5718-1976-0457374-X [S; AMS 403]
- Wikipedia: Riemann hypothesis; Prime-counting function; Cramér's conjecture [V, fetches 13-dic]

Complejidad
- Polymath, Deterministic methods to find primes, Math. Comp. 81 (2012): https://arxiv.org/abs/1009.3956 y https://ar5iv.labs.arxiv.org/html/1009.3956 [V]
- Platt, Computing π(x) analytically: https://arxiv.org/abs/1203.5712 y https://ar5iv.labs.arxiv.org/html/1203.5712 [V]
- Qin y Sun 2026, Miller 1976, Bach 1990, amrehan/grh-miller: ver memo antecedentes/09 [V]

Quién ya lo dijo
- RiskAverseTech/assuming-rh: listado completo https://api.github.com/repos/RiskAverseTech/assuming-rh/contents/data/theorems (715 archivos, descargado) y YAML `schoenfeld-prime-counting-error`, `cramer-prime-gap-bound`, `dudek-primes-short-intervals`, `prime-gaps-limsup-below-21-25-sqrt-p-log-p`, `primes-between-consecutive-powers-above-squares`, `nth-prime-inverse-logarithmic-integral-explicit-bound`, `least-prime-in-arithmetic-progression`, `mersenne-divisors-reciprocal-sum-by-order-of-two` en https://raw.githubusercontent.com/RiskAverseTech/assuming-rh/main/data/theorems/ [V]
- https://github.com/senamakel/cramer-rh y https://github.com/senamakel/schoenfeld-rh [S, READMEs vía fetch]
- https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/ [V]
- Prensa: https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/ ; https://techcrunch.com/2026/11/20/ai-claimed-a-solution-to-the-167-year-old-riemann-hypothesis-and-a-human-did-too/ ; https://tech.slashdot.org/story/26/11/21/028221/ ; https://www.physicsforums.com/posts/7329031/ [S]

Mersenne
- https://www.mersenne.org/legal/ [V]
- Wikipedia: Mersenne prime; Lucas-Lehmer primality test; Mersenne conjectures; Largest known prime number [V]
- https://t5k.org/mersenne/heuristic.html [V]
- Ford, Luca y Shparlinski, On the largest prime factor of the Mersenne numbers: https://ar5iv.labs.arxiv.org/html/0704.1327 (cita a Murata y Pomerance 2004 y a Murty y Wong 2002) [V]
- Stewart, On divisors of Lucas and Lehmer numbers: https://arxiv.org/abs/1008.1274 [V abstract]
- Akbary y Yazdani, On the greatest prime factor of some divisibility sequences: https://arxiv.org/abs/1505.06500 [V abstract]
- Engberg y Pollack, The reciprocal sum of divisors of Mersenne numbers: https://arxiv.org/abs/2006.02373 [V abstract]
- Murty y Wong 2002: https://mast.queensu.ca/~murty/murty-wong.pdf redirige a una página institucional; no leído [S]

Archivos descargados: `C:\Users\wwwlu\AppData\Local\Temp\claude\s\773258288407\scratchpad\reto1\` (JSON del listado y ocho YAML), leídos con `python -I`.

## 7. Lo que no pude verificar y límites de la búsqueda

1. Schoenfeld 1976 en su fuente primaria (AMS devuelve 403). Las constantes y umbrales (1/(8π); 2657, 73.2, 599) coinciden en cinco fuentes secundarias, pero no leí el Corolario 1.
2. La cota explícita de Arias de Reyna y Toulisse, (1/π)√n (log n)^{5/2} para n ≥ 11, viene del catálogo assuming-rh (ai-classified); el abstract de arXiv no la trae y no abrí el PDF.
3. Murty y Wong 2002: enunciado tomado de Akbary y Yazdani y de Ford, Luca y Shparlinski; el PDF original redirige.
4. Murata y Pomerance 2004: solo la cita de Ford, Luca y Shparlinski («various Kummerian fields»); no leí qué cuerpos exactamente.
5. Engberg y Pollack: hipótesis exacta de los Teoremas 1.1 a 1.3 tomada del abstract y del YAML del catálogo, que a su vez marca la familia de cuerpos como inferida.
6. Los READMEs de senamakel/cramer-rh y schoenfeld-rh los leí a través del agente de fetch, no línea a línea; no compilé nada ni comprobé los axiomas reportados.
7. Dudek, Grenié y Molteni 2016 (c(x) = 1 + 4/log x) solo por la cita de CMS.
8. Von Koch 1901, Littlewood 1914, Baker-Harman-Pintz 0.525, Linnik con exponente 5, y la pertenencia de π(x) a #P son conocimiento estándar sin fuente abierta en esta sesión.
9. Cobertura de novedad: no revisé Mathstodon, el Zulip de Lean fuera del archivo público, ni pari-users de diciembre más allá del memo antecedentes/01; no consulté el servidor de GIMPS para descubrimientos de 2025 y 2026. El presupuesto de búsqueda no se agotó; usé 10 búsquedas y 28 fetches.
10. La fecha del resultado condicional de Cramér: CMS citan 1920 (Ark. Mat. Astr. Fys.) y el catálogo también; Wikipedia lo fecha en 1936. Uso 1920 por la referencia [14] de CMS.
