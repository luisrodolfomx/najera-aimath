# 09. Kit determinista de teoría de números para programación competitiva tras las pruebas de 2026: antecedentes e hipótesis exactas

Fecha de corte: 2026-12-13. Todo lo citado fue verificado por búsqueda y lectura de la fuente (ver sección 8). Donde no pude leer la fuente primaria lo marco como **[no verificado]**.

## 1. Resumen

Los componentes del kit (Miller determinista, menor no residuo y raíces cuadradas mod p, raíz primitiva y primos NTT, primo siguiente bajo RH) dependen únicamente de **RH** o de **GRH para caracteres de Dirichlet de todo módulo**, y eso es exactamente lo que cubre el archivo Lean de Alpöge (teoremas `LFunction_ne_zero_of_half_lt_re` y `LFunction_eq_zero_re`, cuantificados sobre todo `N` y todo `χ : DirichletCharacter ℂ N`, replicados por Sutherland y Rubinstein). Matiz importante: el comunicado conjunto de Lean FRO y Mathlib Initiative del 21-nov certifica textualmente «the statement and the proof of the Riemann Hypothesis»; la cobertura de GRH descansa en los replays independientes de Sutherland (comparator, lean4lean, nanoda, kernel paranoid) y Rubinstein, no en el comunicado.

Los componentes de cuerpos finitos (Adleman–Lenstra, Huang, Rónyai, Evdokimov) necesitan además caracteres de Hecke o zetas de Dedekind de cuerpos no abelianos; eso solo lo cubre la prueba **reclamada** de OpenAI (familia 384, 11/12-dic, verificada por kernel, sin revisión humana; Sutherland advierte que «whether they say what the papers claim is a separate question»). Deben quedar fuera del núcleo del kit o marcarse como condicionales.

Hallazgos que condicionan la novedad: (a) ya hay una formalización Lean de Bach 1990 con constante 2 y un `millerPrime` ejecutable que depende del archivo de Alpöge (amrehan/grh-miller); (b) dos bibliotecas implementan Miller con la cota de Bach y documentan la condición GRH (libmiller, det-prime); (c) dos catálogos «assuming-rh» ya marcan Miller, no residuo, raíces cuadradas, Linnik y Cramér como «unlocked», todos `ai-classified` sin revisión humana; (d) Qin–Sun (arXiv 2612.17054, 10-dic) dieron un test determinista casi cúbico bajo GRH de Dirichlet y siguen tratándola como hipótesis. Lo que **no** existe: implementación de 128 bits con bases primas y benchmarks reproducibles, auditoría humana de hipótesis por componente, y exposición para la comunidad olímpica.

## 2. Tabla de componentes

| Componente | Resultado y constante explícita | Referencia | Hipótesis mínima | Cubierta por | Novedad posible |
|---|---|---|---|---|---|
| Miller determinista | Todo n impar compuesto tiene testigo a < 2 (ln n)²; basta a primo (Miller, modificación de bases primas) | Miller 1976 JCSS 13, 300–317; Bach 1990 Math. Comp. 55, 355–380, Thm 2 | GRH Dirichlet, todo módulo, caracteres imprimitivos incluidos | Alpöge (thm 4 de Sutherland) | Implementación 128 bits, bases primas, benchmarks; Lean ya hecho por amrehan |
| Casi cúbico | O(L³ e^{O(√(ln L ln ln L))}) determinista | Qin–Sun arXiv 2612.17054 (10-dic-2026) | GRH Dirichlet (y Bach–Sorenson para extensiones abelianas) | Alpöge | Autores siguen diciendo «under GRH»; nadie lo ha implementado |
| Menor no residuo cuadrático | n_p < 2 (ln p)²; n_p < (ln p)² para p ≥ 5 primo; asintótico < 0.7615 (ln p)² | Ankeny 1952; Bach 1990; LLS 2015 Math. Comp. 84, 2391–2412, Cor. 1.1; Carneiro–Milinovich–Quesada-Herrera–Ramos arXiv 2404.08380 | GRH Dirichlet mod p | Alpöge | Tonelli–Shanks y Cipolla deterministas con cota explícita (el catálogo lo llama «folklore corollary, no single paper») |
| Menor no residuo q-ésimo, raíces q-ésimas en F_p | Si q divide p−1, el menor no residuo q-ésimo es primo y ≤ 2 (ln p)² | Bach 1997 Math. Comp. 66, 1719–1727 (recoge Bach 1990); Adleman–Manders–Miller 1977 | GRH Dirichlet mod p | Alpöge | Raíces k-ésimas deterministas en F_p |
| Raíz primitiva mod p | g(p) = O((log p)⁶) [forma en r = ω(p−1) no verificada]; conjunto de búsqueda O((log p)⁴/(log log p)³); g(p) < √p − 2 para p > 409 | Shoup 1992 Math. Comp. 58, 369–380; Bach 1997; McGown–Treviño–Trudgian 2016 Funct. Approx. 55, 215–225 | GRH Dirichlet mod p | Alpöge | Construcción explícita g = Π a_q^{(p−1)/q^e} con ≤ 2ω(p−1)(ln p)² exponenciaciones |
| Linnik explícito | P(a,q) ≤ 2 (q log q)²; P(a,q) ≤ (φ(q) log q)² para q > 3; asintótico < (8/9)(φ(q) log q)² | Bach–Sorenson 1996 Math. Comp. 65, 1717–1735; LLS 2015 Cor. 1.2 (+ corrigendum Math. Comp. 86, 2551–2554); Carneiro et al. 2024 Thm 3 | GRH Dirichlet mod q | Alpöge | Garantía de terminación al generar primos k·2^m+1 |
| Primos en intervalos cortos | Para x ≥ 4 hay primo en [x, x + (22/25)√x log x]; limsup gap/(√p log p) < 21/25; Dudek: primo en (x − (4/π)√x log x, x] para x ≥ 2 | Cramér 1920; Dudek arXiv 1402.6417 (IJNT 2015); CMS 2019 Comment. Math. Helv. 94, 533–568, Thm 5 y Cor. 4 | RH | Alpöge y comunicado Lean FRO/Mathlib | «next_prime» con cota de peor caso explícita (débil en la práctica) |
| Polinomios irreducibles grado d | Determinista polinomial bajo «ERH»; variante incondicional de grado ≈ d | Adleman–Lenstra 1986 STOC 350–355; Shoup 1990 Math. Comp. 54, 435–447 | Chebotarev en cuerpos ciclotómicos/Kummer: Hecke/Dedekind **[inferido, PDF escaneado no legible]** | Solo OpenAI (reclamada) | Caso especial x^{2^j} − a con a no residuo y p ≡ 1 mod 4 (binomios, solo Dirichlet) **[verificar Lidl–Niederreiter Thm 3.75]** |
| Factorización de polinomios | (n^{log n} log q)^{O(1)} determinista; «GRH only to take roots in finite fields» | Huang 1991 J. Algorithms 12, 464–481; Rónyai 1992; Evdokimov 1994 ANTS-I LNCS 877, 209–219 | F_p: Dirichlet; F_{p^m}: no residuos en extensiones, vía caracteres de Hecke (catálogo: «still-conditional», confianza baja) | F_p: Alpöge; F_{p^m}: solo OpenAI | Separar el caso F_p (incondicional) del general |
| Grupos de clases (bnfinit, Bach bound) | Generadores de norma ≤ c (log |d_K|)², c₂ = 4 (Grenié–Molteni) | Bach 1990; PARI docs | GRH Hecke (caracteres del grupo de clases) | Solo OpenAI | Fuera del kit; PARI sigue correcto al exigir `bnfcertify` |

## 3. Detalle por componente y costos para 64/128/256 bits

### 3.1 Test de Miller

Miller (1976) probó bajo «ERH» (su nombre para GRH de Dirichlet) que basta probar bases hasta c (ln n)²; Bach (1990, Thm 2) fijó c = 2: si χ es un carácter no trivial mod m y χ(n) = 1 para todo 0 < n < x, entonces x < 2 (log m)². La reducción (formalizada en cslib-frontier PR #7077): los «liars» de un compuesto impar caen en un subgrupo propio de las unidades; un carácter no trivial del cociente vale 1 en todos ellos y su primer testigo es primo (multiplicatividad), así que **basta probar bases primas**. LLS 2015 (Thm 1.1) acotan el menor primo fuera de un subgrupo por (log q + B(q))² para q ≥ 3000, sin enunciar una cota de testigos de Miller; la constante segura sigue siendo 2.

Número de bases primas por debajo de 2 (ln n)² (cálculo propio, criba):

| bits | 2 (ln n)² | π(2 (ln n)²) | Comparación |
|---|---|---|---|
| 32 | 984 | 166 | 3 bases fijas {2,7,61} bastan para n < 4,759,123,141 |
| 64 | 3,936 | 546 | 7 bases (Sinclair 2011) o 12 primos ≤ 37 bastan; Lean de amrehan usa 4,050 bases (todas, no solo primas) |
| 81 | 6,304 | 820 | 13 primos ≤ 41 bastan hasta ψ₁₃ ≈ 2^{81.5} |
| 128 | 15,743 | 1,836 | **Ningún conjunto verificado**; única opción determinista rápida |
| 256 | 62,973 | 6,316 | det-prime reporta 6,316 bases para el primo de secp256k1 (coincide) |
| 1024 | 1,007,582 | 79,060 | ECPP/APRCL son mucho más rápidos en la práctica |

Costo: con Montgomery sobre `unsigned __int128`, estimo 1 a 2 µs por exponenciación de 128 bits (escalando el dato de det-prime: 36.3 ms / 6,316 bases ≈ 5.7 µs a 256 bits en Rust sobre Apple M); un primo de 128 bits costaría 2 a 4 ms y un compuesto termina casi siempre en la base 2. Para n < 2^64 el conjunto de 7 bases es unas 80 veces más barato que 546 bases primas, así que la cota de Bach solo compite por encima de ψ₁₃. Complejidad Õ(L⁴), frente a Õ(L⁶) de Lenstra–Pomerance 2019 (JEMS 21, 1229–1269) y L^{O(log log L)} de APRCL, incondicionales.

Sin GRH: PSW 1980 (ψ₂..ψ₄), Jaeschke 1993 Math. Comp. 61, 915–926 (ψ₅..ψ₈ = 341,550,071,728,321), Jiang–Deng 2014 (ψ₉ = ψ₁₀ = ψ₁₁ = 3,825,123,056,546,413,051), Sorenson–Webster 2017 Math. Comp. 86, 985–1003 (ψ₁₂ = 318,665,857,834,031,151,167,461 ≈ 3.19·10²³; ψ₁₃ = 3,317,044,064,679,887,385,961,981 ≈ 3.3·10²⁴). El conjunto de 7 bases {2, 325, 9375, 28178, 450775, 9780504, 1795265022} (Sinclair, abr-2011) está cotejado contra la lista de Feitsma de pseudoprimos base 2 bajo 2^64 (118,968,378 psp(2), 31,894,014 spsp(2), editada por Galway); Greathouse (pari-users, jul-2024) recuerda que ese cómputo nunca se publicó ni se replicó. **No existe conjunto de bases demostrado para 128 bits**: el hueco va de 2^{81.5} a 2^{128}. AKS es incondicional pero impráctico; ECPP es aleatorizado con certificado.

### 3.2 Menor no residuo cuadrático y raíces cuadradas

Ankeny 1952 (Ann. Math. 55, 65–72): n_p = O((log p)²) bajo ERH. Bach 1990: n_p < 2 (ln p)². LLS Cor. 1.1: para q ≥ 5 primo, n_q < (log q)². Carneiro et al. 2024 (v2 ago-2025): limsup n_p/(log p)² < 0.7615 (asintótico). Tonelli–Shanks (Shanks 1973) y Cipolla son deterministas dado un no residuo; buscarlo cuesta ≤ (ln p)² símbolos de Jacobi de O((log p)²) bits, es decir O((log p)⁴) en el peor caso y 2 o 3 intentos en la práctica: 1,968 candidatos a 64 bits, 7,872 a 128. Hipótesis: GRH de Dirichlet mod p, cubierta.

### 3.3 Raíz primitiva y módulos NTT

Shoup 1992: bajo ERH, g(p) = O((log p)⁶) (citado así por Bach 1997 y Wikipedia; la forma en función de r = ω(p−1) **[no verificada]**). Bach 1997: conjunto de búsqueda de tamaño O((log p)⁴/(log log p)³) construible bajo ERH; lema clave: si q | p−1, el menor no residuo q-ésimo es primo y ≤ 2 (log p)². McGown–Treviño–Trudgian 2016: bajo GRH, g(p) < √p − 2 para p > 409 (explícito pero exponencial en bits).

Para el kit conviene la construcción clásica: para cada q^e ∥ p−1 buscar el menor no residuo q-ésimo a_q (≤ 2 (ln p)² candidatos) y devolver g = Π a_q^{(p−1)/q^e}, de orden p−1. Peor caso ≤ 2 ω(p−1)(ln p)² exponenciaciones (ω(p−1) ≤ 15 si p < 2^64): unas 59,000 a 64 bits, 236,000 a 128; en la práctica decenas. Devuelve una raíz primitiva, no la mínima.

Linnik explícito: Bach–Sorenson 1996 (P(a,q) ≤ 2 (q log q)²), LLS Cor. 1.2 (P(a,q) ≤ (φ(q) log q)² para q > 3), Carneiro et al. 2024 Thm 3 (limsup < 8/9). Para p ≡ 1 (mod 2^m) la cota LLS da a lo sumo 2^{m−2}(m ln 2)² candidatos k: 5.0·10⁷ con m = 20, 1.2·10¹⁰ con m = 27; garantía de terminación honesta pero holgada (heurísticamente k ≈ 14 a 19). El kit debe precomputar la tabla de primos NTT (998244353 = 119·2^23+1, 469762049, los de 62 y 63 bits) y usar la cota solo para probar que el bucle termina. Hipótesis: Dirichlet, cubierta. Shoup para GF(p²) y la conjetura de Artin (Hooley 1967) necesitan Dedekind/Hecke y quedan bajo la prueba reclamada.

### 3.4 Primos en intervalos cortos bajo RH

Cramér 1920: p_{n+1} − p_n = O(√p_n log p_n). Dudek (arXiv 1402.6417): primo en (x − (4/π)√x log x, x] para x ≥ 2. CMS 2019, Thm 5: **para x ≥ 4 hay primo en [x, x + (22/25)√x log x]**; Cor. 4: limsup < 21/25 (confirmado en ar5iv). Para `next_prime(x)` con x ≈ 2^64 la cota da 1.7·10¹¹ candidatos frente a la heurística (ln x)² ≈ 2,000; para 2^128, 1.4·10²¹. Es cota de peor caso finita y explícita, no estimación de costo. Hipótesis: RH, cubierta por Alpöge y por el comunicado Lean FRO/Mathlib.

### 3.5 Polinomios irreducibles y factorización en cuerpos finitos

Adleman–Lenstra 1986: polinomial determinista bajo «generalized Riemann hypotheses» (así lo describe Rai 2024) más una variante incondicional de grado aproximado; el PDF de Leiden es un escaneo que no pude leer. Mi lectura: la construcción pide primos r con condiciones de Frobenius en cuerpos ciclotómicos/Kummer, es decir Chebotarev con zetas de Dedekind no abelianas o L de Hecke de Q(ζ_d): solo lo cubre OpenAI. Shoup 1990: Õ(d⁴ √p log⁴ q) incondicional, polinomial en característica pequeña, y reducción a factorizar sobre F_p. Evdokimov 1994: (n^{log n} log q)^{O(1)} bajo GRH, «used only to take roots in finite fields»; Arora–Ivanyos–Karpinski–Saxena 2014 definen GRH para caracteres de Dirichlet pero delegan las raíces en Huang [Hua84]; el catálogo assuming-rh clasifica la factorización como Dirichlet + Hecke, «still-conditional», confianza baja. Conclusión operativa: lo que vive en F_p (raíces k-ésimas con k | p−1, QNR, Tonelli–Shanks, Cipolla, AMM77) es incondicional; lo que exige no residuos en F_{p^m} queda condicional a la prueba reclamada. Candidato para el kit (verificar enunciado): si p ≡ 1 (mod 4) y a es no residuo cuadrático, x^{2^j} − a es irreducible sobre F_p para todo j (binomios irreducibles, Lidl–Niederreiter 3.75), lo que da torres F_{p^{2^j}} para primos NTT con solo GRH de Dirichlet.

### 3.6 Software existente

GMP `mpz_probab_prime_p`: BPSW y reps−24 rondas Miller–Rabin; devuelve 2/1/0; «reasonable values of reps are between 15 and 50»; `mpz_nextprime` es probabilístico. FLINT: `n_is_prime` «deterministic for all n» (BPSW cotejado contra tablas hasta 2^64), `fmpz_is_probabprime` «exact up to about 81 bits» (coincide con ψ₁₃), `fmpz_is_prime` «with a proof»; sin mención de GRH. PARI `isprime`: BPSW, p−1 si es suave, APRCL bajo 1500 bits, ECPP arriba, «proves or disproves rigorously»; `ispseudoprime`: BPSW, «all composites ≤ 2^64 are correctly detected»; GRH aparece en `bnfinit` («conditional on the GRH»), `bnfcertify`, `quadclassunit`, `qfbhclassno`, con B_i = c_i (log |d_K|)² y c₂ = 4 (Grenié–Molteni): todo GRH-Hecke, fuera de la prueba certificada. Sage `is_prime(proof=None)`: True llama PARI `isprime`, False usa BPSW; el default es True. KACTL `MillerRabin.h`: 7 bases, «Guaranteed to work for numbers up to 7·10^18; for larger numbers, use Python and extend A randomly». AtCoder Library: `is_prime_constexpr` con {2, 7, 61} sobre `int` (cita Forišek–Jančina); `primitive_root_constexpr` factoriza m−1 por división y prueba g = 2, 3, … con 998244353 → 3 fijo. cp-algorithms: da la cota de Bach a ≤ 2 ln² n y los conjuntos de 7 y 12 bases; según mi lectura no menciona GRH **[revisar manualmente]**. Ninguna biblioteca de concurso ofrece hoy un camino determinista probado entre 2^64 y 2^128.

## 4. Antecedentes posteriores a oct-2026 (quién ya lo dijo)

- 20-nov: archivo Lean de Alpöge (175,187 módulos, 17.4 M líneas); 21-nov: comunicado Lean FRO + Mathlib («We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct»; sin mención de GRH); Sutherland (actualizado 27-nov) replica los cinco teoremas, GRH para todo módulo y carácter, solo axiomas estándar; Rubinstein igual; 25-nov: Sernau et al. publican la versión compacta (76,000 líneas).
- 21-nov: amrehan/grh-miller formaliza Bach Thm 2 con constante 2, Miller con testigo < 2 (log n)², Ankeny y subgrupos con 270 (log q + 1)², RH para zetas de Dedekind abelianas, y un `millerPrime : ℕ → Bool` probado equivalente a primalidad dentro del archivo de Alpöge; 4,050 bases a 64 bits; 2^64 − 59 verificado por kernel en menos de un minuto; «formalization of known results, not new mathematics».
- 25-nov: Mathlib cslib-frontier PR #7077 fusionado (Miller dado un «character-witness bound»; la descarga desde GRH sigue abierta en #6780).
- 21 y 22-nov: catálogos leecrossley/assuming-rh y RiskAverseTech/assuming-rh: Miller, menor no residuo, raíces cuadradas, Linnik y Cramér «unlocked»; factorización de polinomios «still-conditional» (Hecke). Todos `ai-classified`. Thomas Bloom (X) recordó que estos corolarios se demostraron hace décadas y pasan a incondicionales de forma automática.
- Bibliotecas: libmiller (C, Python, JS; dependencia GRH explícita; «no speed advantage»), det-prime (Rust `no_std`; < 2^64 incondicional, arriba bases de Bach; 36.3 ms para el primo de secp256k1; GRH «claimed … still under review»), grh-prime-prover (GPU, 100 a 1,500 dígitos, «Unconditional … post-GRH», marco inconsistente y más lento que ECPP).
- 10-dic: Qin–Sun, casi cúbico bajo GRH de Dirichlet; nota al pie sobre Alpöge y mantienen la hipótesis («peer-reviewed mathematical exposition is still pending»).
- 11/12-dic: OpenAI familia 384 (ERH de Dedekind para todo cuerpo de números; Hecke de orden finito y Artin con factores de Euler omitidos); Sutherland (12-dic) replica 2,008 módulos sin fallos y advierte que la fidelidad de los enunciados a los artículos no está verificada.
- Wikipedia (Miller–Rabin) ya menciona la prueba de Alpöge en la sección del test de Miller.

## 5. Qué sería nuevo y publicable

Ya existen los teoremas, la formalización Lean de Bach y Miller, los catálogos y dos bibliotecas genéricas con la cota de Bach. Aportes posibles, con incertidumbre moderada:

1. **Auditoría humana de hipótesis** por algoritmo, con la referencia exacta al teorema Lean del que depende cada garantía (`LFunction_eq_zero_re` para todo N y χ), separando lo certificado (Dirichlet) de lo reclamado (Hecke/Dedekind). Hoy solo hay clasificaciones de IA sin revisar.
2. **Primer test determinista demostrado para todos los enteros de 128 bits** implementado y medido: bases primas < 15,744, Montgomery de 128 bits, salida temprana, comparado con BPSW, el conjunto de 7 bases, ψ₁₃ y ECPP; análisis de cruce (2^{81.5}).
3. Kit completo con cotas de peor caso: `sqrt_mod`, `kth_root_mod`, `primitive_root` constructiva, `ntt_prime(m)` con garantía de terminación, `next_prime` con la cota (22/25)√x log x, torre binomial F_{p^{2^j}}.
4. Exposición pedagógica: qué cambió para las bibliotecas de concurso (KACTL, ACL, cp-algorithms) y cómo documentar una garantía que antes era condicional.

Título sugerido: «Deterministic number-theoretic primitives for 128-bit competitive programming after the 2026 proofs of RH and Dirichlet GRH». Venues: ACM Communications in Computer Algebra (SIGSAM; artículo de software con benchmarks, encaje alto), SIGACT News (columna «what changed for algorithms», encaje alto), Olympiads in Informatics (ioinformatics.org/journal; versión pedagógica; no encontré artículo previo sobre el tema), Mathematics of Computation (solo con contenido computacional nuevo, por ejemplo ψ₁₄, cuyo costo B^{2/3+o(1)} con B ≈ 10²⁵ parece inviable; encaje bajo), Journal of Number Theory (sin teoremas nuevos, encaje bajo).

## 6. Plan de implementación y benchmarks

- Núcleo C++20 header-only (apto para jueces) y referencia Python; rutas u64 (7 bases, cotejo con la lista de Feitsma), u128 (bases primas < 2 (ln n)², con la restricción a primos demostrada en el artículo) y GMP opcional.
- Funciones: `is_prime_u64`, `is_prime_u128`, `next_prime`, `qnr`, `sqrt_mod`, `kth_root_mod`, `primitive_root`, `ntt_prime(m, bits)`, `irreducible_binomial(p, j)`; cada docstring cita teorema e hipótesis.
- Verificación: igualdad con PARI `isprime` (ECPP/APRCL) y FLINT `fmpz_is_prime` en 10⁴ enteros aleatorios de 128 bits y en adversarios (spsp de Feitsma, Carmichael, compuestos tipo Arnault).
- Benchmarks (ns por llamada, bases usadas): 64/96/128 bits contra GMP `mpz_probab_prime_p(25)`, FLINT, PARI `ispseudoprime` y det-prime; peor caso de `qnr` y `primitive_root` con ω(p−1) grande.
- Opcional: enlace con Lean (extraer `millerPrime` de amrehan o cotejarlo con la implementación C) para una cadena de confianza del kernel al binario.

## 7. Riesgos

- La aceptación es formal, todavía no comunitaria: hay críticas (Nielsen, «vacuously true witnesses»; auditorías de dependencias) y el comunicado oficial solo cubre RH; citar los replays de Sutherland para GRH y escribir «unconditional given the Lean-verified GRH».
- Nada del kit debe depender de la prueba de OpenAI; las extensiones F_{p^m} van marcadas como condicionales.
- Novedad: amrehan, det-prime y libmiller ya ocupan parte del espacio; el aporte tiene que ser la ingeniería de 128 bits, los benchmarks, la auditoría y la pedagogía.
- Constantes: Bach usa logaritmo natural; LLS tiene corrigendum 2017 (el catálogo dice que no afecta Cor. 1.2; no lo comprobé); 0.7615 es asintótico.
- La lista de Feitsma no está replicada; el camino u64 hereda ese riesgo, igual que FLINT y PARI.
- Errores en `mulmod` de 128 bits o en la reducción a bases primas; mitigación: pruebas cruzadas con PARI y FLINT.

## 8. Fuentes

- https://math.mit.edu/~drew/grh/ (Sutherland, replays y enunciados Lean exactos)
- https://math.mit.edu/~drew/erh/ (Sutherland, replay de OpenAI 384, 12-dic)
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (Rubinstein)
- https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (comunicado Lean FRO + Mathlib, 21-nov)
- https://github.com/rh-lean-roadmap/rh-lean-roadmap y https://github.com/lsernau/grh-lean
- https://github.com/openai/math/blob/main/lean/docs/384.md
- https://arxiv.org/abs/2612.17054 y https://arxiv.org/html/2612.17054 (Qin–Sun)
- https://github.com/amrehan/grh-miller
- https://github.com/cslib-community/cslib-frontier/pull/7077
- https://github.com/leecrossley/assuming-rh (README y data/theorems/*.yaml: miller-deterministic-primality, least-quadratic-nonresidue, deterministic-square-roots-mod-p, least-prime-in-arithmetic-progression, cramer-prime-gap-bound, deterministic-polynomial-factoring); https://github.com/RiskAverseTech/assuming-rh
- https://github.com/miller-primality/libmiller ; https://github.com/san-digital/det-prime ; https://github.com/atonalfreerider/grh-prime-prover
- https://www.ams.org/journals/mcom/1990-55-191/S0025-5718-1990-1023756-8 (Bach 1990, abstract)
- https://ar5iv.labs.arxiv.org/html/1309.3595 (LLS 2015, Thm 1.1, Cor. 1.1, Cor. 1.2)
- https://arxiv.org/html/2404.08380v2 (Carneiro, Milinovich, Quesada-Herrera, Ramos)
- https://ar5iv.labs.arxiv.org/html/1708.04122 (CMS 2019, Thm 5, Cor. 4)
- https://arxiv.org/abs/1402.6417 (Dudek)
- https://ar5iv.labs.arxiv.org/html/1509.00864 (Sorenson–Webster, ψ₁₂ y ψ₁₃)
- https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test (conjuntos de bases, cota de Bach)
- https://miller-rabin.appspot.com/ (conjunto de 7 bases, Feitsma/Galway)
- https://www.ams.org/mcom/1997-66-220/S0025-5718-97-00890-9/ (Bach 1997, vía fragmentos)
- https://arxiv.org/abs/1508.05182 (McGown–Treviño–Trudgian)
- https://en.wikipedia.org/wiki/Primitive_root_modulo_n ; https://en.wikipedia.org/wiki/Linnik%27s_theorem ; https://en.wikipedia.org/wiki/Evdokimov%27s_algorithm
- https://ar5iv.labs.arxiv.org/html/1205.5653 (Arora–Ivanyos–Karpinski–Saxena, definición de GRH)
- https://arxiv.org/html/2410.04071v1 (Rai 2024, descripción de Adleman–Lenstra y Shoup)
- https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1986a/art.pdf (Adleman–Lenstra, escaneo no legible)
- https://gmplib.org/manual/Number-Theoretic-Functions.html ; https://flintlib.org/doc/ulong_extras/index.html ; https://flintlib.org/doc/fmpz/index.html
- https://pari.math.u-bordeaux.fr/dochtml/html/Arithmetic_functions.html ; https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html
- https://doc.sagemath.org/html/en/reference/rings_standard/sage/rings/integer.html
- https://github.com/kth-competitive-programming/kactl/blob/main/content/number-theory/MillerRabin.h ; https://github.com/atcoder/ac-library/blob/master/atcoder/internal_math.hpp ; https://cp-algorithms.com/algebra/primality_tests.html
- https://pari.math.u-bordeaux.fr/archives/pari-users-2407/msg00012.html (Greathouse sobre Feitsma)
- https://t5k.org/prove/prove2_3.html (Prime Pages, cotas SPRP y Miller bajo ERH)
- https://thenextweb.com/news/lean-mathlib-certify-riemann-hypothesis-proof-alpoge-claude
- https://www.cs.cmu.edu/~glmiller/Publications/b2hd-Mi76.html (Miller 1976)
