# Antecedentes para «Which GRH? A dependency ledger of conditional algorithms in computational number theory and complexity after the 2026 proofs»

Memo de antecedentes, 13 de diciembre de 2026. Marcas: **[V]** = leí la fuente primaria; **[S]** = frase tomada de una fuente que cita a la primaria; **[I]** = inferencia mía. Cobertura: **A** = teorema certificado de Alpöge y Claude (RH y GRH para L de Dirichlet, `LFunction_eq_zero_re`, todo módulo y carácter); **O** = solo el reclamo de OpenAI del 12-dic (`extended_riemann_hypothesis` para todo cuerpo de números vía `IsDedekindZeta`; `exists_heckeLFunction` para Hecke de orden finito; `exists_artinLFunction`); **N** = ninguna o no determinada.

## 1. Resumen

De 25 resultados, nueve usan la hipótesis solo para L de Dirichlet y quedan cubiertos por el teorema certificado: Miller 1976, Ankeny 1952, los testigos de Bach 1990, Lamzouri, Li y Soundararajan 2015 (LLS), la parte racional de Bach y Sorenson 1996, el Teorema 1.3 de Shoup 1992, Jeřábek 2016, el caso racional de Wesolowski 2018 y Qin y Sun 2026. Todo lo que pasa por grupos de clases (Bach Teorema 4, Hafner y McCurley, Buchmann, Biasse y Song, CSI-FiSh, Hamdy y Möller, de Boer, Pellet-Mary y Wesolowski), por Chebotarev efectivo (Lagarias y Odlyzko, Koiran, Bürgisser) o por cuerpos de Kummer (Hooley, Adleman y Lenstra, Huang, Rónyai, Buchmann y Shoup) necesita L de Hecke o zetas de Dedekind de cuerpos no abelianos y hoy depende solo del reclamo de OpenAI, sin revisión humana de la fidelidad de sus enunciados.

El hallazgo que más cambia el plan: ya existe un ledger abierto, `RiskAverseTech/assuming-rh` (21-nov, mantenido por «Jaz»), con 715 entradas, siete códigos de hipótesis (RH, GRH-Dirichlet, ERH-Dedekind, GRH-Hecke, GRH-Artin, GRH-automorphic, PLUS-EXTRA), entradas para casi todos los resultados de la tabla y una página «Software caveats» sobre PARI, Sage y Magma. Todas sus entradas son `ai-classified`, ninguna `human-checked`, su estado de prueba data del 25-nov y no incorpora la capa de OpenAI. El 6-dic la lista pari-users discutió la misma pregunta (Bill Allombert, Aurel Page). La novedad del artículo debe ser la auditoría con fuentes primarias, la segunda capa (Hecke y Artin de OpenAI, con análisis de fidelidad), el mapa a teoremas Lean y la postura documentada de los mantenedores.

## 2. Tabla ledger

| Resultado | Referencia | Hipótesis declarada (textual) | Cob. | Fuente |
|---|---|---|---|---|
| Miller 1976, primalidad determinista Õ(log⁴ n) | JCSS 13, 300–317 | «assuming the Extended Riemann Hypothesis (ERH)»; apéndice: «(ERH). The zeros of [L(s,χ)] in the critical strip lie on the line» Re s = 1/2, con χ símbolos de Legendre y Jacobi más un carácter | A | [V] PDF escaneado |
| Ankeny 1952, no residuo O(log² q) | Ann. Math. 55 | LLS: «Assuming GRH, Ankeny [1] established that the least prime lying outside a proper subgroup H of (Z/qZ)* is O((log q)²)» | A | [S] |
| Bach 1990, testigo ≤ 2 ln² m | Math. Comp. 55, 355–380 | Jeřábek, Thm 2.5 bajo GRH_q: «If χ is a nonprincipal quadratic character with modulus n, there exists 0<a<2(ln n)² such that χ(a)≠1» | A | [S] AMS 403 |
| Bach 1990, Th. 4: Cl(K) generado por normas ≤ 12 log²\|Δ\| | misma | Grenié y Molteni: «Assuming Generalized Riemann's Hypothesis, Bach proved that the class group may be generated using prime ideals whose norm is bounded by 12 log² Δ_K»; PR 569: «GRH for the Hecke L-functions of the field»; Allombert lo confirma | O | [S] cuatro fuentes |
| LLS 2015 | Math. Comp. 84; arXiv 1309.3595v3 | «we assume the truth of the Generalized Riemann Hypothesis» para L(s,χ) primitivos mod q; Cor. 1.1: no residuo < (log q)²; Cor. 1.2: P(a,q) ≤ (φ(q) log q)² | A | [V] |
| Bach y Sorenson 1996 | Math. Comp. 65 | LLS: «Under the assumption of the Generalized Riemann Hypothesis, Bach and Sorenson [4] showed that» P(a,q) ≤ 2(q log q)²; la versión en clases de rayos usa L de Hecke | A (Q) / O (cuerpos) | [S] AMS 403 |
| Shoup 1990, irreducibles | Math. Comp. 54 | Hereda la ERH de Adleman y Lenstra: «give a deterministic algorithm that runs in polynomial time assuming the Extended Riemann Hypothesis» | ver Adleman–Lenstra | [S] PDF Type 3 ilegible |
| Shoup 1992, menor raíz primitiva O(r⁴(log r+1)⁴ log² p) | Math. Comp. 58 | assuming-rh: «Theorem 1.3, proved in Section 6 from Proposition 4.1, a character sum estimate for Dirichlet characters» | A (Thm 1.3) | [S] PDF ilegible |
| Buchmann y Shoup 1996, no residuos en F_{p^n} | Math. Comp. 65 | Título: «and the Extended Riemann Hypothesis»; familia no determinada | N | [S] solo título |
| Adleman y Lenstra 1986 | STOC 18, 350–355 | «Assuming extended Riemann hypothesis, halts within (d log p)^c steps»; Prop. 3: primo q ≡ 1 (mod n), q < c n⁴(log np)², con «p is inert in the (unique) subfield K ⊂ Q(ζ_q) with [K:Q] = n» | O [I] | [V] |
| Huang 1985/1991 | STOC 17; J. Algorithms 12 | IKRS: «showed under GRH that f(x) can be factored in deterministic polynomial time if it has an Abelian Galois group» | N | [S] |
| Rónyai 1989/1992 | Combinatorica 9; SIAM JDM 5 | IKRS: «under GRH one can find a nontrivial factor of f(x) in deterministic polynomial time»; polinomial en \|G\| | N | [S] SIAM 403 |
| Evdokimov 1989/1994 | Zapiski 176; ANTS I | 1989: «Assuming the Generalized Riemann Hypothesis (GRH) we construct a deterministic algorithm»; IKRS: GRH sirve para que «one can find primitive r-th nonresidues» en k | A si k = F_p; N si extensión [I] | [V] 1989; [S] 1994 |
| Hafner y McCurley 1989 | JAMS 2, 837–850 | assuming-rh: «Theorem 2 (generators of the class group, quoted from Schoof)», caracteres del grupo de clases | O | [S] AMS 403 |
| Buchmann 1990 | Sém. Paris 1988–89, 27–41 | «under GRH»; misma dependencia que Bach Th. 4 más residuo de ζ_K | O | [S] |
| de Boer, Pellet-Mary, Wesolowski 2026 | arXiv 2512.01588v2 | «assuming the Extended Riemann Hypothesis (ERH)»; assuming-rh: «its Extended Riemann Hypothesis means the Riemann Hypothesis for Hecke L-functions» | O | [V] resumen |
| Lagarias y Odlyzko 1977 | Durham 1975, 409–464 | arXiv 2508.09480: «The Generalized Riemann Hypothesis (GRH) is the assertion that within the critical strip» los ceros de ζ_L están en Re s = 1/2 | A si L abeliano; O en general | [S] |
| Hooley 1967, Artin | Crelle 225 | Moree: «if the Riemann Hypothesis holds for the number fields Q(ζ_k, g^{1/k}) with k squarefree, then» | O | [V] en Moree |
| Koiran 1996, HN ∈ RP^NP ⊂ Π₂ | J. Complexity 12, 273–286 | «if the Generalized Riemann Hypothesis is true, [HN] is in the second level of the polynomial hierarchy (in fact, this problem is in RP^NP)»; «relies on GRH through an effective version of the Chebotarev density theorem (Lagarias and Odlyzko, 1977)» | O | [V] |
| Bürgisser 1999/2000 | DMTCS 3; TCS 235 | «in the second case [characteristic zero] we assume a generalized Riemann hypothesis» (hereda Koiran) | O | [V] DMTCS; [S] TCS |
| Jeřábek 2016, Factoring ∈ PPA ∩ PPP | JCSS 82; arXiv 1207.5220 | «Both reductions can be derandomized under the assumption of the generalized Riemann hypothesis»; «Let GRH_q denote the special case of GRH for quadratic characters» | A | [V] |
| Biasse y Song 2016/2025 | SODA 16; arXiv 2510.02280v2 | Props. 8 y 9: «Under the Generalized Riemann Hypothesis, Algorithm 5 [7] is correct and runs in polynomial time»; normas ≤ 48 log²\|Δ\| | O; S-unidades y PIP sin GRH | [V] |
| Wesolowski 2018 | ANTS XIII; arXiv 1807.01561 | «The ERH implies that all Hecke L-functions are zero-free in the half-plane Re(s) > 1/2»; Thm 1.3 sobre Z: 16([G:H] log m)² | A (Z) / O (general) | [V] |
| Hamdy y Möller 2000 | ASIACRYPT, LNCS 1976 | Parámetros derivados del tiempo de Hafner y McCurley; frase no leída | O [I] | [S] |
| CSI-FiSh 2019 | ASIACRYPT | «We now assume that the ideal classes of the prime ideals in F generate the class group. [...] it follows from GRH if F is chosen appropriately» | O | [V] |
| Qin y Sun 2026, primalidad casi cúbica | arXiv 2612.17054 | «Under the generalized Riemann hypothesis for Dirichlet L-functions (GRH)» | A | [V] |

## 3. Casos engañosos

**Cuerpos abelianos y grupos de clases.** Que ζ_K factorice en L de Dirichlet para K abeliano no basta para `bnfinit`: la cota de Bach usa caracteres del grupo de clases, cuyas L de Hecke son L de Artin de dimensión dos del cuerpo de clases de Hilbert, no abeliano sobre Q salvo casos triviales. `grh-flags` marca Q(√229) como «cleared», engañoso para el grupo de clases; assuming-rh cayó en el mismo error, reclasificó Bach y Hafner y McCurley a GRH-Hecke y lo llama «the trap». Allombert lo confirmó.

**Dos ingredientes en `bnfinit`.** Allombert: GRH también se usa para el residuo de ζ_K, que fija cuántos factores de Euler tomar. Page: ese paso «only assumes RH for the Dedekind zeta function», luego para K abeliano ya es incondicional; la generación del grupo de clases sigue condicional. El ledger debe separar ambos pasos.

**Caracteres de género.** James K preguntó si GRH-Dirichlet basta, vía los caracteres de orden ≤ 2, para que los primos pequeños generen un subgrupo de índice impar del grupo de clases de un cuerpo cuadrático. Nadie respondió. Es un lema pequeño y publicable.

**«ERH» no nombra una familia fija.** Para Miller es Dirichlet; para Bach, Wesolowski y de Boer et al., Hecke; para Wikipedia, Dedekind. Hay que leer la demostración, no la etiqueta.

**Kummer disfrazado.** La Proposición 3 de Adleman y Lenstra pide p inerte en el subcuerpo de grado n de Q(ζ_q), es decir, p no es potencia ℓ-ésima mod q para cada ℓ | n: una condición de Chebotarev en Q(ζ_n, p^{1/ℓ}), no abeliano. Es mi lectura [I]; Bach y Shallit 1985 no fue abierto. Hooley es el caso canónico.

**Koiran: RP^NP, no AM.** La versión publicada dice RP^NP y Π₂; «HN ∈ AM» está en la versión revisada. Alderliefste en Hexagon (hexagon:2611.01018v2, 25-nov, cs.CC, «Primarily AI-generated text») sustituye GRH por un semiplano libre de ceros común a todas las zetas de Dedekind; Rojas y Zhu 2018 ya daban P^{NP^NP}.

**La capa de OpenAI es existencial.** `exists_heckeLFunction` afirma que para un carácter de Hecke de orden finito existe una L con los factores de Euler de un conjunto finito omitidos, holomorfa en la banda abierta y sin ceros fuera de la línea; `exists_artinLFunction` solo controla ceros y polos, y el Corolario 1.2 no excluye polos sobre la línea crítica. Pasar de ahí a la cota explícita de Bach exige un argumento de fidelidad que nadie ha escrito.

**Quitar la hipótesis no cambia el tiempo.** Qin y Sun (10-dic) siguen escribiendo «under GRH» y no citan a Alpöge; se gana certeza, no velocidad.

## 4. Antecedentes 2026

- **RiskAverseTech/assuming-rh** (creado 21-nov, último push 29-nov, 1 estrella, MIT y CC BY 4.0). 715 entradas (336 unlocked, 33 partial, 326 still-conditional, 18 proved-otherwise), siete `lean-verified`, ninguna `human-checked`. Marca ERH-Dedekind cubierta solo para extensiones abelianas de Q y GRH-Hecke no cubierta «even over a quadratic field». Tiene entradas para Miller (lean-verified), Bach Th. 4 y Hafner y McCurley (GRH-Hecke), Chebotarev efectivo (partial), Koiran, factorización determinista, Shoup, Hooley, LLS, Wesolowski y de Boer et al. Su página «Software caveats» ya dice que `bnfinit`, `quadclassunit`, `proof=False` y `Proof := "GRH"` siguen condicionales por los caracteres de Hecke, y advierte que esa clasificación «is this project's, made by an AI system, and is the single point on this site most worth an expert's check». No menciona OpenAI ni pari-users. `leecrossley/assuming-rh` es un fork del mismo día.
- **amrehan/grh-miller** (22-nov): Lean 4, Teorema 2 de Bach con constante 2 y test de Miller ejecutable; importa `LFunction_eq_zero_re`; «This is a formalization of known results». **hhh2210/rh-grh-consequences**: «Proving the uniform estimates from GRH remains open here». **FibonacciAi/grh-flags** (28-nov): checker por cuerpo; ignora Hecke y OpenAI. **alkahest PR 569** (21–22 nov): documenta «GRH for the Hecke L-functions of the field» y no relabela.
- **Sutherland**: `robin_inequality`, `lagarias_inequality` y `cyclotomic_corrected_ideal_robin` derivados el 23–24 nov; sus páginas `grh/` y `erh/` no mencionan algoritmos y la segunda dice que la fidelidad «is a separate question, not settled by these checks».
- **pari-users, 6-dic**: hilo «Does GRH for Dirichlet L-functions alone make bnfinit / quadclassunit unconditional?» (James K, Allombert, Page); única discusión de mantenedores hallada. pari-dev de noviembre y diciembre no trata el tema.
- **Tao** (24-nov, «G.R.H. Polymath») y **Calegari** (23-nov): nada algorítmico; Booker y Rubinstein tampoco. El archivo público de Zulip de Lean no tiene stream de RH.
- **Elsenhans y Voight** (arXiv 2510.05501): «There is no known unconditional bound for the norms of a set of generators». **Hoshi e Iida** (2603.18802): `bnfcertify` por cuerpo. **Wikipedia**, Artin: «still unresolved as of 2026», con un reclamo de OpenAI de «the existence part».

Respuesta a la pregunta 3: existe un ledger clasificado por IA, sin revisión humana, sin la capa de OpenAI ni diálogo con mantenedores; ninguno arbitrado.

## 5. Software

**PARI/GP** (`bnfinit`): «The result is conditional on the GRH, hence any output from functions requiring a bnf may be wrong»; «Assuming GRH, the correction of bnfinit output does not depend on the chosen parameters»; `bnfcertify` «checks whether the result is correct, i.e. whether it is possible to remove the assumption of the Generalized Riemann Hypothesis»; `quadclassunit`: «By default, the results are conditional on the GRH». `isprime` usa APRCL y ECPP sin GRH; `ispseudoprime` es Miller–Rabin más Lucas; `ffinit` usa «a fast variant of Adleman and Lenstra's algorithm» sin GRH. [V]

**SageMath**: «Unlike in PARI/GP, class group computations in Sage do not by default assume the Generalized Riemann Hypothesis»; `proof=False` «assume the GRH in computing the class group»; «It can easily take 1000s of times longer to do computations with proof=True (the default)»; `hilbert_symbol_negative_at_S`: «class and unit groups are computed using the generalized Riemann hypothesis. If it is false, this may result in an infinite loop». Issues con GRH desde el 15-nov: cero. [V]

**Magma** (handbook 2.19.8 en espejo; el actual rechazó la conexión): «If Proof := "Full" (the default) a guaranteed result is computed»; con `Proof := "GRH"`, «The result will hence be correct under the GRH»; `BachBound` «(proven under GRH)». Elsenhans y Voight: «Calling ClassGroup with proof level GRH will result in a GRH-conditional rigorous computation». [V]

**FLINT**: `fmpz_is_prime` devuelve una prueba y `aprcl` usa sumas de Jacobi, sin GRH. **Hecke.jl**: sin issues. [V]

Ningún mantenedor ha relabelado. Allombert (6-dic) ve poco sentido en documentar de cerca el estado de estas conjeturas porque se prueban nuevos casos de RH con regularidad (paráfrasis); Page prefiere esperar.

## 6. Novedad y venue

La novedad es relativa y hay que declararla: assuming-rh ya tiene taxonomía, entradas y página de software. Aportes posibles: (1) auditoría con fuentes primarias leídas, incluidas las que el catálogo reconoce no haber abierto (Bach 1990, Hafner y McCurley); (2) la segunda capa del 12-dic, con tres grados epistémicos (certificado, kernel-checked sin revisión, enunciado sin prueba) y el análisis de fidelidad de `IsDedekindZeta`, orden finito y factores omitidos; (3) el mapa resultado → teorema Lean (`LFunction_eq_zero_re`, `OAI.NumberTheory.ERH.extended_riemann_hypothesis`, `exists_heckeLFunction`); (4) la posición de los mantenedores; (5) dos lemas: caracteres de género e índice impar, y residuo frente a generadores en `bnfinit`.

Venue: ACM Communications in Computer Algebra encaja con la parte de software y admite notas cortas; una nota en Mathematics of Computation necesitaría contenido matemático propio (el lema de género o una derivación formal del Teorema 2 de Bach) y podría leerse como survey; Journal of Mathematical Cryptology para la parte cripto. Recomiendo arXiv (math.NT y cs.CC) primero y proponer a «Jaz» una versión `human-checked` conjunta, citando el catálogo con versión fija.

## 7. Riesgos

- Fidelidad de OpenAI: predicados existenciales, factores de Euler omitidos, posible polo en la línea crítica, sin revisión humana; OpenAI retiró tres manuscritos el 7-oct. Si cae, la columna O queda vacía.
- La certificación del Lean FRO nombra RH; GRH-Dirichlet descansa en Sutherland y Rubinstein, y el catálogo anota que esa parte «has less checking».
- Once de 25 filas son [S]: AMS devolvió 403 (Bach 1990, Bach y Sorenson, Hafner y McCurley); Springer, IACR y SIAM bloquearon Evdokimov 1994, Hamdy y Möller y Rónyai; los PDF de Shoup no tienen texto. Leerlos en biblioteca antes de enviar.
- Dos inferencias propias [I]: la familia de L en Adleman y Lenstra y en Evdokimov sobre extensiones.
- El catálogo puede absorber la novedad antes de la publicación; coordinar.
- Búsqueda agotada: sin revisar el Zulip del Polymath, un posible post de Booker ni el handbook actual de Magma.
- Efecto práctico pequeño: `isprime` ya es incondicional y `bnfcertify` existe; hay que cuantificar qué cambia.

## 8. Fuentes

Primarias leídas: Miller 1976 (PDF, francoatmega.github.io); Adleman y Lenstra 1986 (pub.math.leidenuniv.nl/~lenstrahw, 1986a); Koiran 1996 (cs.uwaterloo.ca/~r5olivei, K96-HN-PH.pdf); Bürgisser 1999 (dmtcs.episciences.org/260); CSI-FiSh (cosicdatabase.esat.kuleuven.be, 3102); Moree (arXiv math/0412262); arXiv 1309.3595, 1207.5220, 2510.02280v2, 1807.01561, 1607.02430, 2512.01588, 2612.17054, 0811.3165, 2508.09480, 2510.05501; mathnet.ru/eng/znsl4535.
2026: github.com/RiskAverseTech/assuming-rh (README, PHASE1_REPORT, ROADMAP, data/) y riskaversetech.github.io/assuming-rh (index, software, about); repos leecrossley/assuming-rh, amrehan/grh-miller, hhh2210/rh-grh-consequences, FibonacciAi/grh-flags, alkahest PR 569, leanprover-community/riemann-hypothesis; openai/math ComparatorChallenges (ExtendedRiemannHypothesis.lean, HeckeArtin.lean); math.mit.edu/~drew/grh y /erh; math.uwaterloo.ca/~mrubinst (alpoge_claude_grh, openai_erh); pari.math.u-bordeaux.fr/archives (pari-users-2612 msg00002 a 00005, pari-dev-2611, pari-users-2611); terrytao.wordpress.com 2026/11/24; galoisrepresentations.org 2026/11/23; hexagonmath.org (Alderliefste, hexagon:2611.01018v2); Wikipedia (Generalized Riemann hypothesis; Artin's conjecture on primitive roots).
Software: PARI dochtml (General_number_fields, Arithmetic_functions); doc.sagemath.org (number_field, class_group, unit_group); math.uzh.ch/sepp/magma-2.19.8-cr text378; flintlib.org/doc (fmpz, aprcl); api.github.com (issues y metadatos de repos).
No accesibles: ams.org, Springer, SIAM, ScienceDirect, IACR y magma.maths.usyd.edu.au (detalle en la sección 7); los PDF de shoup.net se descargaron sin texto extraíble.
