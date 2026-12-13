# 10. Familia 142 del corpus: factorización determinista sobre F_p «sin GRH» y su cadena de reclamos sin Lean

Memo de antecedentes, 13-dic-2026 03:05. Marcas: [V] = leído en la fuente primaria (PDF extraído con pdftotext o dataset propio); [S] = tomado de un resumen o de un agente de lectura; [I] = inferencia propia.

## 1. Resumen

El manuscrito **«Deterministic Polynomial Factorization over Prime Fields»** (OpenAI, 4-oct-2026, familia 142, ola R1) reclama un algoritmo determinista uniforme que factoriza por completo cualquier polinomio denso f ∈ F_p[x] en O(((n+1) log₂ p)^{10^{12}}) operaciones de bit, «sin aleatoriedad, oráculo de factorización entera, oráculo de raíz primitiva ni hipótesis GRH» (Teorema 1.1) [V]. Resolvería un problema abierto desde Berlekamp (1967) que seguía abierto incluso bajo la ERH en toda su generalidad (Imran 2026, Spaenlehauer 2026) [S].

La cadena de confianza es la siguiente [V, dataset `data/processed/`]:

| Eslabón | Familia | Fecha | Lean | Ancestros sin Lean | Exposición | Descendientes en el corpus |
|---|---|---|---|---|---|---|
| Factorización determinista sobre F_p | 142 | 4-oct | no (lean_doc 0; 0 de 1 formalizado) | 5 | 6 | 0 |
| «Primitive roots for every admissible integer base» (Artin para toda base admisible; contiene el Teorema 1.2 de franja libre de ceros uniforme para L de Hecke de orden finito sobre cuerpos ciclotómicos con ζ₁₂) | 029 | 4-oct | no (0 de 2) | 4 | 5 | 1 (la propia 142) |
| Quasi-RH (Re s > 7/8 para toda L de Dirichlet y toda L de Hecke de orden finito sobre Q(√−3)) | 003 | 30-sep / 5-oct | sí (2 de 3) | 0 | 0 | ancestro de RH y de otros |

El insumo analítico que hace incondicional a la familia 142 es el **Teorema 11.1 = [21, Teorema 1.2]** del manuscrito de raíces primitivas: «For every cyclotomic number field K containing the twelfth roots of unity, and every finite-order Hecke character χ of K, the Hecke L-function L_K(s, χ) has no zero in Re s > 1 − δ, δ = 10^{-6}. The principal character is included, with its pole at s = 1 permitted. There is no restriction on conductor or imaginary part.» [V]. El propio manuscrito 142 subraya que «the uniform width is what matters for the application: a zero-free region whose width deteriorates with the field discriminant or the height would not give the bound below by the same calculation» [V]. Ese enunciado implica, en particular, la inexistencia de ceros de Siegel para toda L de Dirichlet (L(s, χ) divide a L_K(s, χ∘N_{K/Q}) para K = Q(ζ₁₂)) [I]; es mucho más fuerte que la familia 003, que solo cubre Dirichlet y Hecke sobre Q(√−3). La familia 003 sí tiene Lean; la 029 no.

## 2. Estructura del manuscrito 142 [V]

- **Teorema 1.2 (reducción algebraica, sin insumo analítico).** Dado p, f y, si p > B^{200000} y n ≥ 2, un «primo auxiliar» ℓ_q por cada primo q ≤ n (ℓ ∉ {2,3,p,q}, ℓ ≡ 1 mod 12q, p^{(ℓ−1)/q} ≢ 1 mod ℓ), factoriza por completo en O((B+E)^C) operaciones, con B = 20 + (n+1)(L+1), E = max ℓ_q (su valor numérico, no su longitud) y C absoluta. «The reduction in Theorem 1.2 does not use that theorem.»
- **Sección 11 (insumo analítico).** Con el Teorema 11.1, la Proposición 11.3 da ℓ_q ≤ c₀ B^{20,000,000}; búsqueda hacia arriba con división por tentativa y exponenciación modular. De ahí el exponente 10^{12}.
- **Método algebraico.** Álgebra de Berlekamp para reducir a partir un polinomio mónico libre de cuadrados totalmente escindido; grado par: orientación del grafo completo de raíces con el generador 2-primario (Rónyai 1988 con no residuo); grado impar: curva cíclica Y^q = F(X), acción ciclotómica en el jacobiano, filtración de clases de ramificación levantadas, retículo de divisores en el infinito, ecuaciones de norma en álgebras cíclicas vía órdenes maximales (Ivanyos–Kutas–Rónyai), reducción de Riemann–Roch. Cita a Schoof (raíz cuadrada de a fijo), Pila, Rónyai (bajo GRH), Evdokimov ((n^{log n} log p)^{O(1)} bajo GRH), Shoup (p^{1/2+o(1)}), Altman (amortizado sobre muchos primos, arXiv 2509.12705), Poonen–Schaefer.
- **Observación propia del manuscrito.** «GRH for finite-order Hecke L-functions places their nontrivial zeros on Re s = 1/2, and therefore implies the strip used above. Thus the reduction yields deterministic polynomial-time factorization under GRH independently of the companion's proof of Theorem 11.1.»
- El `README.md` del preprint solo trae título, autor «OpenAI», fecha y BibTeX; el PDF se llama `Deterministic-Polynomial-Factorization-over-Prime-Fields.pdf` (no `paper.pdf`) [S, agente de lectura].

## 3. Cómo lo trata la comunidad [S, agente de lectura; comprobar citas textuales en los PDF antes de citar]

- **Imran, «Exact quantum splitting and the structure of finite algebras», arXiv 2608.30340 v2 (16-oct-2026, quant-ph y cs.CC):** «A manuscript released by OpenAI on October 4, 2026 [23] claims an unconditional deterministic algorithm that completely factors a polynomial over a prime field»; «Its analytic input, a uniform zero-free region for Hecke L-functions, is taken from a companion manuscript in the same release»; «According to the accompanying release, the manuscript was produced by an AI system, and to our knowledge neither it nor its companion has been peer reviewed; we do not rely on either»; «Should the deterministic claim be confirmed, the comparison with classical computation in Section 6 would change for prime fields, but the statements proved here would not.» Referencia [23] anotada «not peer reviewed».
- **Spaenlehauer, «Deterministic Root-Finding over Finite Fields with Elliptic Curves», arXiv 2610.32508 (23-oct-2026, cs.SC):** sección 1.3 «A recent claim by OpenAI»: el preprint reclama el algoritmo incondicional con la cota 10^{12}; «Its unconditionality rests on a uniform zero-free region for Hecke L-functions established in a companion preprint»; «its algebraic part alone is claimed to yield a polynomial-time algorithm under GRH»; «At the time of writing, this claim has not been reviewed or validated by the community» y «no formalization of its proof is available».
- Dentro del corpus, ningún manuscrito posterior cita a la familia 142 (0 descendientes) [V]. En la búsqueda web estándar no apareció ningún blog ni hilo que la discuta; la cobertura de X y Mathstodon no se revisó.

Dos lecturas para el artículo 0: (i) dos autores humanos ya usan «no formalization available» como criterio explícito de confianza, lo que apoya la tesis del artículo; (ii) un reclamo que cerraría un problema abierto de 59 años lleva diez semanas en el corpus con exposición 6, sin Lean, sin descendientes y sin discusión pública visible.

## 4. Consecuencias para nuestros artículos

**Artículo 1 (kit NT-GRH).** El kit debe declarar tres capas y no mezclarlas:
- Capa A (certificada, Alpöge y Claude, GRH de Dirichlet): Miller–Bach (testigo < 2 ln² n), no residuo cuadrático de Ankeny/Bach (< 2 ln² p), raíz cuadrada mod p vía Tonelli–Shanks con ese no residuo, menor raíz primitiva (Shoup 1992 Thm 1.3), Linnik explícito (LLS 2015), primo en intervalo corto (Bach–Sorenson parte Q).
- Capa O (reclamo de OpenAI del 12-dic con Lean, enunciados existenciales para Hecke): factorización determinista de polinomios vía Kummer (Adleman–Lenstra, Huang, Rónyai, Evdokimov), raíces q-ésimas con q | p − 1 grande.
- Capa X (reclamos de OpenAI del 4-oct sin Lean, exposición 5 y 6): factorización determinista incondicional (familia 142) y raíces primitivas para toda base (familia 029). El kit no debe apoyarse en X; la mención va en una sección «rutas no verificadas» con la cadena de la tabla anterior. El exponente 10^{12} hace que X no tenga valor práctico aunque sea cierto: para el kit solo importa como hecho de confianza.

**Artículo 5 (ledger Which GRH).** Añadir un cuarto código de cobertura, «X = solo reclamo sin Lean», y dos filas nuevas (142 y 029). Añadir la observación del propio manuscrito 142 de que su reducción funciona «bajo GRH de Hecke», lo que la coloca en la columna O del ledger además de X. Es el ejemplo más vistoso del ledger: el único algoritmo del corpus que elimina la hipótesis por completo lo hace apoyándose en un teorema analítico sin formalizar.

**Artículo 0 (deuda de verificación).** Candidato a párrafo en la sección 4 (hubs y exposición): la familia 142 como caso de «reclamo mayor con exposición 6, cero descendientes, dos preprints humanos que lo citan como no verificado». No lo añado sin el visto bueno de Luis, porque el v0.7 está cerrado para envío.

**Candidato 10 (nuevo, baja factibilidad).** «Verificación finita de la reducción algebraica de la familia 142»: el Teorema 1.2 es un algoritmo cuya corrección se puede probar por implementación en casos pequeños (grado par con no residuo dado; grado impar con q = 3 y curvas Y³ = F(X)), separando la parte algebraica (verificable) del insumo analítico (no verificable por cómputo). Estimación: 2 a 4 meses de trabajo real, 40 páginas de geometría efectiva; relevancia bimodal como el árbitro de Sun. No entra en la secuencia de los próximos dos meses.

## 5. Fuentes
- PDF: https://raw.githubusercontent.com/openai/math/main/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/Deterministic-Polynomial-Factorization-over-Prime-Fields.pdf [V, pp. 1–6 y 44–48 extraídas]
- README del preprint (solo BibTeX) [S]
- `data/raw/openai_math/CONTENTS.md` líneas 66–84 (familia 003), 698–705 (familia 029), 3436–3445 (familia 142) [V]
- `data/processed/families.csv`, `manuscripts.csv`, `edges.csv` (arista 142 → 029) [V]
- arXiv 2608.30340 v2 (Imran) y arXiv 2610.32508 (Spaenlehauer) [S]
- Búsqueda web estándar «OpenAI "Deterministic Polynomial Factorization over Prime Fields"» (13-dic) [V]
