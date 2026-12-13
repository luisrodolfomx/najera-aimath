% La igualdad de valores zeta múltiples es decidible tras el teorema de la base de Hoffman: una forma normal efectiva con hipótesis en capas
% Luis Rodolfo Nájera Ramírez
% M. en C. en Ciencias Computacionales y Telecomunicaciones; Ing. en Sistemas Computacionales (ESCOM, Instituto Politécnico Nacional). Doctorando, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Ciudad de México; Director de Tecnología, Sisvox Soft México, Ciudad de México. Autor de correspondencia: [email]

## Resumen

Dos preprints de 2026 se combinan en un procedimiento de decisión para la igualdad de valores zeta múltiples (MZV). Hirose (arXiv:2610.23719, 16 de octubre de 2026) escribe toda palabra admisible como una combinación $\mathbb{Z}_{(2)}$-lineal explícita de palabras de Hoffman módulo relaciones de confluencia. El repositorio de matemáticas de OpenAI (11 y 12 de diciembre de 2026) afirma, con enunciados Lean verificados por el kernel y sin revisión humana, que la familia de Hoffman es linealmente independiente sobre $\mathbb{Q}$ y $\overline{\mathbb{Q}}$. Registramos la consecuencia bajo tres hipótesis etiquetadas: (A) las relaciones de confluencia de Hirose–Sato, (B) el teorema de reducción de Hirose, (C) el teorema de la base de Hoffman de OpenAI. Entonces las relaciones de confluencia generan todas las relaciones $\mathbb{Q}$-lineales entre MZV en cada peso, la reducción a palabras de Hoffman es una forma normal canónica, y la igualdad de expresiones polinomiales en MZV con coeficientes racionales o algebraicos es decidible. La observación está a tres líneas del comentario de Hirose sobre los MZV motívicos junto con la inyectividad del mapa de periodos. La nota aporta el enunciado en capas, la distinción entre relaciones de confluencia y relaciones de doble shuffle extendido, cuatro corolarios (bases del Data Mine, algoritmo de descomposición de Brown, periodos con igualdad decidible, reconocimiento de cero) y el procedimiento de decisión con su orden de magnitud. Enunciamos lo que no se afirma y cómo se degrada el resultado si un preprint falla.

**Palabras clave:** valores zeta múltiples; base de Hoffman; relaciones de confluencia; forma normal; decidibilidad; periodos; matemáticas generadas por máquina.

## 1. Introducción

Kontsevich y Zagier (2001) pidieron un algoritmo que decida si dos periodos son iguales. Sertöz, Ouaknine y Worrell (2025) lo respondieron para 1-periodos. Esta nota trata de los valores zeta múltiples. Para un índice $\boldsymbol{k} = (k_1, \ldots, k_d)$ de enteros positivos con $k_d \geq 2$ (un índice admisible), $\zeta(\boldsymbol{k}) = \sum_{0 < n_1 < \cdots < n_d} n_1^{-k_1} \cdots n_d^{-k_d}$, y $\zeta(\varnothing) = 1$. El peso es $k_1 + \cdots + k_d$. Sea $\mathcal{Z}_w$ el $\mathbb{Q}$-espacio generado por los MZV de peso $w$ y $\mathcal{Z}$ la $\mathbb{Q}$-álgebra que generan. Un índice con todas sus entradas en $\{2, 3\}$ es un índice de Hoffman, o palabra de Hoffman.

Lo que se sabía. Zagier conjeturó $\dim_{\mathbb{Q}} \mathcal{Z}_w = d_w$, $d_w = d_{w-2} + d_{w-3}$, con base en evidencia numérica: "of the $2^{10} = 1024$ MZV's of weight 12, only 12 were linearly independent" (de los $2^{10} = 1024$ MZV de peso 12, solo 12 eran linealmente independientes) (Zagier, 2012). La cota superior $\dim \mathcal{Z}_w \leq d_w$ se debe a Terasoma (2002) y Goncharov, refinada por Deligne y Goncharov (2005). En la otra dirección, "there is not a single value of $k$ for which it is known that $\dim \mathcal{Z}_k > 1$" (no hay un solo valor de $k$ para el cual se sepa que $\dim \mathcal{Z}_k > 1$) (Zagier, 2012). Hoffman (1997, Conjetura C) conjeturó que las palabras de Hoffman generan $\mathcal{Z}_w$. Brown (2012, Teorema 1.1) demostró que los elementos de Hoffman motívicos forman una base del álgebra $\mathcal{H}$ de los MZV motívicos (independencia: Teorema 7.4, por una inducción 2-ádica). El mapa de periodos $\mathrm{per} \colon \mathcal{H} \to \mathbb{R}$ da entonces la conjetura de Hoffman y la cota superior. Faltaba su inyectividad: "it is not even known whether $\zeta(5)$ and $\zeta(3)\zeta(2)$ are linearly independent over $\mathbb{Q}$" (ni siquiera se sabe si $\zeta(5)$ y $\zeta(3)\zeta(2)$ son linealmente independientes sobre $\mathbb{Q}$) (Brown, 2011, Sección 2.5). Las tablas de reducción (el Data Mine de Blümlein, Broadhurst y Vermaseren, 2010, hasta peso 22; HyperInt, Panzer, 2015, hasta peso 12) y el algoritmo de descomposición de Brown (Brown, 2011) compartían una limitación: una forma normal cero certificaba igualdad y una forma normal distinta de cero no certificaba nada, pues podía existir una relación oculta.

Lo que cambió. El 16 de octubre de 2026 Hirose publicó arXiv:2610.23719. Su Teorema 4 establece que, módulo el $\mathbb{Z}$-módulo $\mathcal{I}_{\mathrm{CF}}$ de relaciones de confluencia y tras tensorizar con $\mathbb{Z}_{(2)}$, toda palabra admisible de peso $N$ es una $\mathbb{Z}_{(2)}$-combinación de palabras de Hoffman de peso $N$, con coeficientes explícitos (Secciones 1.3 y 6). La Sección 1.2 observa que, con el teorema de Brown, "confluence relations or equivalently associator relations generate all rational relations among motivic MZVs" (las relaciones de confluencia, o equivalentemente las relaciones de asociador, generan todas las relaciones racionales entre MZV motívicos). Seki (arXiv:2611.18536, 13 de noviembre de 2026) construye a partir de las mismas relaciones una base del espacio formal de MZV módulo confluencia. El 11 y 12 de diciembre de 2026 el repositorio `openai/math` añadió el preprint generado por máquina "Algebraic independence of odd zeta values" (OpenAI, 2026). Su Teorema 1.2 establece que para $E = \mathbb{Q}$ o $\overline{\mathbb{Q}}$ la familia de Hoffman es una $E$-base de la $E$-álgebra de los MZV y, en cada peso, del $E$-espacio generado por los MZV de ese peso; el Corolario 5.2 hace del mapa de periodos un isomorfismo. Los archivos Lean `HoffmanBasis.lean` y `ZagierMZV.lean` definen `HoffmanBasisOver` y enuncian `hoffman_basis_rat`, `hoffman_basis_alg` y `zagier_conjecture`.

La observación es breve. Hirose acota por arriba con $d_w$ la dimensión del espacio formal módulo confluencia; OpenAI acota por abajo con $d_w$ la dimensión del espacio numérico; la evaluación aplica el primero sobre el segundo. Así, los dos coinciden, las relaciones de confluencia son completas en cada peso, y la reducción de Hirose es una forma normal canónica para números reales. Esto está a tres líneas de la Sección 1.2 de Hirose junto con la inyectividad del mapa de periodos. Ninguna de las dos fuentes extrae la conclusión; el preprint de OpenAI no menciona ni confluencia ni decidibilidad, y el artículo de Hirose es anterior a él. Casi toda la matemática que sigue pertenece a Hirose, a Hirose y Sato, a Brown y al preprint de OpenAI. La nota aporta el enunciado en capas, la distinción entre relaciones de confluencia y de doble shuffle extendido, cuatro corolarios y el procedimiento de decisión con su orden de magnitud.

## 2. Notación y las tres hipótesis en capas

Sean $\mathcal{A} = \mathbb{Z}\langle e_0, e_1 \rangle$ y $\mathcal{A}^0 = \mathbb{Z} \oplus e_1 \mathcal{A} e_0$, con $\mathsf{w}(\boldsymbol{k}) = e_1 e_0^{k_1 - 1} \cdots e_1 e_0^{k_d - 1}$ y $\mathsf{w}(\varnothing) = 1$ (Hirose, 2026, Sección 1.1). Sea $\mathcal{A}^0_w$ el espacio generado por las palabras de longitud $w$ en $\mathcal{A}^0$; para $w \geq 2$ su base consta de los $2^{w-2}$ índices admisibles de peso $w$ (restar uno a la última entrada da las composiciones de $w - 1$). Sea $\mathcal{I}_{\mathrm{CF}} \subset \mathcal{A}^0$ el $\mathbb{Z}$-submódulo generado por las relaciones de confluencia (Hirose y Sato, 2019, Definición 22 y Observación 23). Hirose define $\mathcal{Z}^{\mathrm{cf}} = (\mathcal{A}^0 / \mathcal{I}_{\mathrm{CF}}) \otimes \mathbb{Z}_{(2)}$ y $\zeta^{\mathrm{cf}}(\boldsymbol{k}) = (-1)^d [\mathsf{w}(\boldsymbol{k})]$. Trabajamos sobre $\mathbb{Q}$ y peso por peso: $\mathrm{FC}_w = (\mathcal{A}^0_w / (\mathcal{I}_{\mathrm{CF}} \cap \mathcal{A}^0_w)) \otimes \mathbb{Q}$ es el espacio formal de MZV de peso $w$ módulo confluencia, $\mathcal{H}_w$ la parte de peso $w$ del $\mathcal{H}$ de Brown, y $d_w$ el número de índices de Hoffman de peso $w$. Siguen las hipótesis, con su estado al 13 de diciembre de 2026.

**(A) Las relaciones de confluencia se cumplen.** Todo elemento de $\mathcal{I}_{\mathrm{CF}}$ se evalúa a cero bajo $\mathsf{w}(\boldsymbol{k}) \mapsto \zeta(\boldsymbol{k})$ (Hirose y Sato, 2019, Teorema 21, citado en Hirose, 2026, ecuación (1.2)). El mismo artículo muestra que la confluencia implica las relaciones de doble shuffle regularizadas y la dualidad. Estado: Advances in Mathematics 348 (2019), arbitrado.

**(B) Reducción explícita módulo confluencia.** Para todo $\boldsymbol{k}$ admisible de peso $N$, $\zeta^{\mathrm{cf}}(\boldsymbol{k})$ es una $\mathbb{Z}_{(2)}$-combinación de $\zeta^{\mathrm{cf}}(\boldsymbol{b})$, con $\boldsymbol{b}$ de Hoffman de peso $N$ (Hirose, 2026, Teorema 4). Los coeficientes son $-(-1)^{\mathrm{depth}(\boldsymbol{k}) + \mathrm{depth}(\boldsymbol{b})} (M_N^{-1} M'_N)_{\boldsymbol{k}, \boldsymbol{b}}$, donde las matrices enteras $M_N$, $M'_N$ recogen los coeficientes de las relaciones $\mathrm{cf}'(R(\boldsymbol{b})) \in \mathcal{A}^0_N$ de la Sección 6, que por tanto son homogéneas de peso $N$; $M_N$ es triangular inferior módulo 2 con diagonal unitaria, así que $\det M_N$ es impar. Estado: preprint, 16 de octubre de 2026, sin arbitraje, sin formalización.

**(C) La familia de Hoffman es una base.** Para $E = \mathbb{Q}$ o $\overline{\mathbb{Q}}$, los números $\zeta(u)$, con $u$ de Hoffman (índice vacío incluido), son linealmente independientes sobre $E$, generan la $E$-álgebra de los MZV y, en cada peso $w$, generan el $E$-espacio generado por los MZV de peso $w$, cuya dimensión es por tanto $d_w$ (OpenAI, 2026, Teorema 1.2, a partir del Corolario 5.2 y del teorema de Brown). Estado: preprint generado por máquina. El enunciado está codificado en `lean/ComparatorChallenges/HoffmanBasis.lean` (`HoffmanBasisOver E`, `hoffman_basis_rat`, `hoffman_basis_alg`) y `ZagierMZV.lean` (`zagier_conjecture`); las pruebas se ensamblan en `lean/OAI/NumberTheory/Transcendence/MixedTate/HoffmanBasis.lean` a partir de un módulo `Proofs`. El catálogo `lean/formalization.yaml` lista las declaraciones con la configuración de comparador `HoffmanBasis.json` y lleva, a nivel de catálogo, `methods: method: agent` y `review: status: unchecked`.

Brown (2012, Teoremas 1.1 y 7.4), que da $\dim_{\mathbb{Q}} \mathcal{H}_w = d_w$, y Furusho (2022), quien demostró que la ecuación del pentágono de Drinfeld es equivalente a las relaciones de confluencia, entran solo a través de la Observación 2.

**Tabla 1.** Las tres hipótesis y su estado al 13 de diciembre de 2026.

| Etiqueta | Enunciado | Fuente | Estado |
|---|---|---|---|
| (A) | Las relaciones de confluencia se cumplen; implican doble shuffle y dualidad | Hirose y Sato (2019) | Publicado, arbitrado |
| (B) | Reducción $\mathbb{Z}_{(2)}$ explícita a palabras de Hoffman módulo confluencia | Hirose (2026), Teorema 4, Sección 6 | Preprint, sin arbitraje, sin formalización |
| (C) | La familia de Hoffman es una base sobre $\mathbb{Q}$ y $\overline{\mathbb{Q}}$, por peso y a través de los pesos | OpenAI (2026), Teorema 1.2, Corolario 5.2 | Generado por máquina; verificación por el kernel del enunciado codificado; revisión "unchecked" (sin verificar); sin revisión humana |

## 3. Teorema principal

**Lema 1 (conteo).** El número $d_w$ de índices de Hoffman de peso $w$ es el coeficiente de $X^w$ en $1/(1 - X^2 - X^3)$: $d_0 = 1$, $d_1 = 0$, $d_2 = 1$, $d_w = d_{w-2} + d_{w-3}$. Para $w \geq 2$ hay $2^{w-2}$ índices admisibles de peso $w$.

*Demostración.* Un índice de Hoffman de peso $w \geq 2$ termina en 2 o en 3; quitar la última entrada es una biyección sobre los índices de Hoffman de peso $w - 2$ o $w - 3$. La recurrencia es equivalente a la función generatriz. El segundo conteo se dio en la Sección 2. $\square$

Los valores son $d_2, \ldots, d_{12} = 1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12$ y $d_{22} = 200$.

**Teorema 1.** Supóngase (A), (B) y (C). Entonces para todo peso $w \geq 0$:

(i) Las relaciones de confluencia generan todas las relaciones $\mathbb{Q}$-lineales entre MZV admisibles de peso $w$: el núcleo del mapa de evaluación $\mathcal{A}^0_w \otimes \mathbb{Q} \to \mathcal{Z}_w$, $\mathsf{w}(\boldsymbol{k}) \mapsto \zeta(\boldsymbol{k})$, es igual a $(\mathcal{I}_{\mathrm{CF}} \cap \mathcal{A}^0_w) \otimes \mathbb{Q}$.

(ii) Sea $\mathrm{N}(\boldsymbol{k}) \in \mathbb{Q}^{d_w}$ el vector de coordenadas de $\zeta^{\mathrm{cf}}(\boldsymbol{k})$ respecto a la familia $(\zeta^{\mathrm{cf}}(\boldsymbol{b}))$, con $\boldsymbol{b}$ de Hoffman de peso $w$, dado por (B). Entonces $\mathrm{N}$ es una forma normal: $\sum c_{\boldsymbol{k}} \zeta(\boldsymbol{k}) = \sum c'_{\boldsymbol{k}} \zeta(\boldsymbol{k})$ como números reales, para índices admisibles de pesos cualesquiera, si y solo si $\sum c_{\boldsymbol{k}} \mathrm{N}(\boldsymbol{k}) = \sum c'_{\boldsymbol{k}} \mathrm{N}(\boldsymbol{k})$ peso por peso.

(iii) La igualdad de combinaciones $\mathbb{Q}$-lineales de MZV es decidible, y también lo es la igualdad de combinaciones $\overline{\mathbb{Q}}$-lineales, a través de `hoffman_basis_alg`. Las expresiones polinomiales en MZV con coeficientes en $\mathbb{Q}$ o $\overline{\mathbb{Q}}$ se reducen al caso lineal mediante el producto stuffle.

*Demostración.* Fijemos $w$ y consideremos $\mathcal{A}^0_w \otimes \mathbb{Q} \twoheadrightarrow \mathrm{FC}_w \twoheadrightarrow \mathcal{Z}_w$. El primer mapa es el cociente. El segundo envía la clase de $\mathsf{w}(\boldsymbol{k})$ a $\zeta(\boldsymbol{k})$; está bien definido por (A) y es sobreyectivo porque todo MZV de peso $w$ es la imagen de su palabra. La composición es el mapa de evaluación de (i). Por (B), cada $\mathsf{w}(\boldsymbol{k})$ de peso $w$ es igual, en $\mathcal{A}^0_w \otimes \mathbb{Z}_{(2)}$, a una combinación de las relaciones $\mathrm{cf}'(R(\boldsymbol{b})) \in \mathcal{I}_{\mathrm{CF}} \cap \mathcal{A}^0_w$ más una combinación de las $d_w$ palabras de Hoffman de peso $w$ (Hirose, 2026, Sección 1.3); así que las clases de Hoffman generan $\mathrm{FC}_w$ y $\dim_{\mathbb{Q}} \mathrm{FC}_w \leq d_w$. Por (C), los $d_w$ números $\zeta(\boldsymbol{b})$, con $\boldsymbol{b}$ de Hoffman de peso $w$, son independientes y generan $\mathcal{Z}_w$, así que $\dim_{\mathbb{Q}} \mathcal{Z}_w = d_w$. Una sobreyección desde un espacio de dimensión a lo sumo $d_w$ sobre un espacio de dimensión $d_w$ es un isomorfismo. Por tanto $\mathrm{FC}_w \cong \mathcal{Z}_w$, las clases de Hoffman son una base de $\mathrm{FC}_w$, y el núcleo del mapa de evaluación es el núcleo del mapa cociente; esto es (i).

Para (ii), $\mathrm{N}(\boldsymbol{k})$ es el vector de coordenadas de $(-1)^{\mathrm{depth}(\boldsymbol{k})}[\mathsf{w}(\boldsymbol{k})]$ en la base $((-1)^{\mathrm{depth}(\boldsymbol{b})}[\mathsf{w}(\boldsymbol{b})])$ de $\mathrm{FC}_w$, que el isomorfismo lleva a la base de Hoffman de $\mathcal{Z}_w$; así que $\sum c_{\boldsymbol{k}} \mathrm{N}(\boldsymbol{k})$ es el vector de coordenadas del número real $\sum c_{\boldsymbol{k}} \zeta(\boldsymbol{k})$. A través de los pesos, (C) establece que toda la familia de Hoffman es independiente, así que $\mathcal{Z} = \bigoplus_w \mathcal{Z}_w$ y una combinación de pesos mixtos se anula si y solo si cada componente se anula.

Para (iii), $\mathrm{N}(\boldsymbol{k})$ es computable: la Sección 6 de Hirose (2026) construye $R(\boldsymbol{k})$ mediante un número finito de productos shuffle, sustituciones y operadores diferenciales algebraicos sobre palabras, $M_w$ y $M'_w$ tienen entradas enteras, y $M_w$ es invertible sobre $\mathbb{Q}$ porque su determinante es impar. Sobre un cuerpo de números $K$, `hoffman_basis_alg` dice que la familia de Hoffman es independiente sobre $\overline{\mathbb{Q}}$, así que una $K$-combinación se anula si y solo si sus coordenadas de Hoffman, que son $K$-combinaciones de los vectores racionales $\mathrm{N}(\boldsymbol{k})$, se anulan en $K$, una prueba exacta. Por último, el producto de dos MZV es una combinación entera finita de MZV del peso sumado mediante el producto stuffle (cuasi-shuffle) sobre índices (Hoffman, 1997), lo cual no necesita ninguna hipótesis. $\square$

**Observación 2 (la cadena motívica).** La demostración usa los dos extremos de $\mathcal{A}^0_w \otimes \mathbb{Q} \twoheadrightarrow \mathrm{FC}_w \twoheadrightarrow \mathcal{H}_w \twoheadrightarrow \mathcal{Z}_w$. El mapa intermedio existe porque el asociador motívico satisface la ecuación del pentágono, que Furusho (2022) mostró equivalente a la confluencia (Hirose, 2026, Sección 1.2). Brown (2012) da $\dim \mathcal{H}_w = d_w$, así que (B) por sí sola hace de $\mathrm{FC}_w \to \mathcal{H}_w$ un isomorfismo: esta es la observación de Hirose, de la cual deriva una demostración alternativa de la conjetura de Deligne–Drinfeld, presentada por primera vez en la publicación de OpenAI y simplificada por Willwacher (2026). (C) hace del mapa de periodos en peso $w$ un isomorfismo (OpenAI, 2026, Corolario 5.2).

**Observación 3 (canonicidad).** Bajo (A), (B) y (C) las clases de Hoffman son una base de $\mathrm{FC}_w$, así que $\mathrm{N}(\boldsymbol{k})$ es único: cualquier reducción correcta módulo confluencia da el mismo vector.

**Observación 4 (qué aporta cada capa).** Bajo (A) sola, una forma normal cero certifica igualdad: la diferencia se exhibe como un elemento de $\mathcal{I}_{\mathrm{CF}}$. Bajo (A) y (B), las coordenadas de Hoffman de todo MZV existen como un objeto computable con denominadores impares. Solo con (C) una forma normal distinta de cero certifica desigualdad. Todo lo nuevo de esta nota se sitúa en ese último paso.

## 4. Corolarios, y lo que no se afirma

**Corolario 5 (bases del Data Mine).** Supóngase (C). Entonces los elementos de base elegidos por Blümlein, Broadhurst y Vermaseren (2010) para cada peso $w \leq 22$ forman una $\mathbb{Q}$-base de $\mathcal{Z}_w$, y las relaciones demostradas que usaron para reducir todo MZV de peso $w \leq 22$ generan todas las relaciones $\mathbb{Q}$-lineales en esos pesos.

*Demostración.* El Data Mine reduce todo MZV de peso $w \leq 22$ a un conjunto $B_w$ mediante relaciones demostradas, con $|B_w|$ la dimensión conjeturada. Si $|B_w| = d_w$, (C) hace de $B_w$ una base, y el cociente por las relaciones usadas tiene dimensión a lo sumo $d_w = \dim \mathcal{Z}_w$, así que estas generan el núcleo. $\square$

Advertencia. El autor ha leído el resumen y no las tablas. Que $|B_w| = d_w$ para todo $w \leq 22$, y qué relaciones se usaron (doble shuffle, dualidad, posiblemente otras), quedan [por verificar].

**Corolario 6 (el algoritmo de descomposición de Brown se vuelve exacto).** Supóngase (A), (B) y (C). El algoritmo de Brown (Brown, 2011) descompone un MZV motívico en la base de Hoffman motívica con los operadores de coacción $D_{2r+1}$; su único paso inexacto identifica numéricamente un coeficiente racional $c_\xi$, porque la coacción no distingue $\xi$ de $\xi + \alpha \zeta^{\mathfrak{m}}(N)$ (Observación 3.10 allí). Reemplazar ese paso por el cálculo de $\mathrm{N}(\boldsymbol{k})$ da un algoritmo exacto, pues por la Observación 2 las coordenadas motívicas y numéricas coinciden, y la cota de denominadores que Brown esperaba (Sección 5.3(iii) allí) ya no es necesaria para la corrección.

**Corolario 7 (una clase de periodos con igualdad decidible).** Supóngase (A), (B) y (C). El problema de igualdad de Kontsevich–Zagier es decidible en la $\overline{\mathbb{Q}}$-álgebra generada por los MZV. Tras los 1-periodos de Sertöz, Ouaknine y Worrell (2025), esta es una segunda clase natural de periodos con un procedimiento de decisión para la igualdad. Hasta donde el autor sabe, es la primera clase de este tipo cerrada bajo multiplicación y no contenida en los polinomios en $\pi$ sobre $\overline{\mathbb{Q}}$ [por verificar].

**Corolario 8 (reconocimiento de cero).** Supóngase (A), (B) y (C). Dados un polinomio $P$ sobre un cuerpo de números $K$ e índices admisibles $\boldsymbol{k}_1, \ldots, \boldsymbol{k}_m$, es decidible si $P(\zeta(\boldsymbol{k}_1), \ldots, \zeta(\boldsymbol{k}_m)) = 0$, por el Teorema 1(iii).

Lo que no se afirma. Primero, la completitud de las relaciones de doble shuffle extendido (Ihara, Kaneko y Zagier, 2006) ni se afirma ni se usa. Como la confluencia implica doble shuffle por (A), el espacio formal de doble shuffle $\mathrm{FDS}_w$ se sobreyecta sobre $\mathrm{FC}_w$; el Teorema 1 da $\dim \mathrm{FC}_w = d_w$ y no dice nada sobre $\dim \mathrm{FDS}_w \geq d_w$, cuya igualdad para todo $w$ es la conjetura de Ihara–Kaneko–Zagier y sigue abierta. La independencia de los números de Hoffman es una cota inferior sobre $\mathcal{Z}_w$; la completitud del doble shuffle es una cota superior sobre $\mathrm{FDS}_w$; las dos son independientes. Un reductor que usa solo doble shuffle decide condicionalmente a Ihara–Kaneko–Zagier; un reductor que usa confluencia decide incondicionalmente dadas (A), (B), (C). Segundo, las sumas de Euler y los valores de polilogaritmos múltiples en raíces de la unidad de nivel $N > 1$ no están cubiertos: (C) concierne solo a los MZV. Tercero, la conjetura de Broadhurst–Kreimer sobre la filtración por profundidad queda intacta. Cuarto, nada se afirma sobre periodos en general.

## 5. Procedimiento de decisión y complejidad

**Procedimiento.** Entrada: una expresión polinomial $P$ en un número finito de símbolos $\zeta(\boldsymbol{k}_i)$ con coeficientes en $\mathbb{Q}$ o en un cuerpo de números $K$.

1. Linealizar. Expandir $P$ y reescribir todo producto de símbolos mediante el producto stuffle, de modo que $P = \sum_w \sum_{\boldsymbol{k}} c_{\boldsymbol{k}} \zeta(\boldsymbol{k})$ con $\boldsymbol{k}$ admisible de peso $w$.
2. Reducir. Para cada peso $w$ que aparezca y cada $\boldsymbol{k}$ con $c_{\boldsymbol{k}} \neq 0$, calcular $\mathrm{N}(\boldsymbol{k})$: construir las relaciones $\mathrm{cf}'(R(\boldsymbol{b}))$ para los índices $\boldsymbol{b}$ no de Hoffman de peso $w$ (Hirose, 2026, Sección 6), ensamblar $M_w$, $M'_w$, y resolver sobre $\mathbb{Q}$.
3. Comparar. Devolver $v_w = \sum_{\boldsymbol{k}} c_{\boldsymbol{k}} \mathrm{N}(\boldsymbol{k}) \in K^{d_w}$ para cada peso. Entonces $P = 0$ si y solo si todo $v_w$ es cero.

**Certificados.** Si todo $v_w$ se anula, las relaciones halladas en el paso 2 exhiben $P$ como un elemento de $\mathcal{I}_{\mathrm{CF}} \otimes K$ más identidades stuffle; comprobar esto necesita solo (A) y aritmética finita sobre palabras. Si algún $v_w$ es distinto de cero, el certificado es $v_w$ con los datos de la reducción, y su significado "$P \neq 0$" descansa en (B) y (C).

**Nomenclatura.** Proponemos llamar al vector de coordenadas de Hoffman $\mathrm{N}(\boldsymbol{k})$ la forma normal de Hoffman–Hirose, y al formato de certificado de la implementación planeada el certificado HHN (Hoffman–Hirose–Nájera). La matemática es de Hirose y de OpenAI; los nombres se refieren solo al procedimiento y al formato de certificado.

**Complejidad.** Sea $n_w = 2^{w-2} - d_w$ el número de índices admisibles no de Hoffman de peso $w$; $M_w$ es $n_w \times n_w$ y $M'_w$ es $n_w \times d_w$.

**Tabla 2.** Tamaño del problema de reducción por peso (Lema 1).

| Peso $w$ | Índices admisibles $2^{w-2}$ | Índices de Hoffman $d_w$ | Filas de $M_w$: $n_w$ |
|---|---|---|---|
| 8 | 64 | 4 | 60 |
| 12 | 1,024 | 12 | 1,012 |
| 16 | 16,384 | 37 | 16,347 |
| 22 | 1,048,576 | 200 | 1,048,376 |

Orden de magnitud. Cada relación $\mathrm{cf}'(R(\boldsymbol{b}))$ involucra productos shuffle y operadores diferenciales sobre palabras de longitud cercana a $w$ y produce un vector con hasta $2^{w-2}$ entradas, así que cuesta al menos tiempo exponencial en $w$. La eliminación densa sobre $\mathbb{Q}$ cuesta alrededor de $n_w^3 \approx 8^w/64$ operaciones de campo antes del crecimiento de coeficientes: alrededor de $10^9$ en peso 12 y $10^{18}$ en peso 22, fuera del alcance de los métodos densos en una sola máquina. Dos características de (B) ayudan: $M_w$ es triangular inferior módulo 2 con diagonal unitaria, así que el levantamiento de Hensel da $M_w^{-1}$ módulo $2^t$; y la solución tiene denominadores impares, así que la reconstrucción racional a partir de su expansión 2-ádica está bien planteada y se verifica por multiplicación exacta, pues no se conoce ninguna cota a priori de altura. Esto es un plan; todavía no existe ninguna implementación. El peso 12 está al alcance de una laptop; el peso 22, la frontera del Data Mine, tomó años de cómputo especializado con FORM en 2010.

**Versión 2 planeada.** La segunda versión de esta nota reportará una implementación de los pasos 1 a 3, cotejada contra el Data Mine (peso a lo sumo 22, hasta donde llegue el cómputo) y HyperInt (peso a lo sumo 12), con tiempos de ejecución, alturas de coeficientes y el formato de certificado HHN. La concordancia con el Data Mine también pondría a prueba (B) independientemente de (C).

## 6. Confianza y riesgos

El resultado hereda el estado más débil entre sus hipótesis. La capa (A) es matemática arbitrada. La capa (B) es un preprint de dos meses de antigüedad sin prueba formal; es lo bastante explícito para que una implementación lo ponga a prueba en cada peso calculado, y una falla aparecería como una $M_w$ singular o como una discrepancia con el Data Mine. La capa (C) es un preprint generado por máquina cuyo enunciado codificado fue verificado por el kernel de Lean; el catálogo registra su estado de revisión como "unchecked" y su método como "agent", y ninguna revisión humana había aparecido al 13 de diciembre de 2026. La verificación del kernel establece solo que el enunciado formal se sigue de los axiomas de Lean y Mathlib. No establece que el enunciado diga lo que dice el Teorema 1.2, ni que algún humano entienda la prueba. La publicación de octubre de 2026 del mismo repositorio incluyó formalizaciones que se quedaban por debajo de sus afirmaciones, así que la brecha es real.

Comprobación de fidelidad de los enunciados Lean. El autor leyó los dos archivos de desafío y el archivo de ensamblaje, y no leyó el árbol `Proofs`. En `HoffmanBasis.lean`, `mzv s` es la suma no ordenada (`tsum`) sobre mapas estrictamente crecientes $m \colon \mathrm{Fin}\, s.\mathrm{length} \to \mathbb{N}$ de $\prod_i 1/(m_i + 1)^{s_i}$, que es $\sum_{0 < n_1 < \cdots < n_d} \prod n_i^{-k_i}$ con los índices desplazados en uno; `Admissible s` exige entradas positivas y última entrada al menos 2; `hoffman w` es `mzv (digits w)` para una lista booleana que codifica 2 y 3, con la lista vacía dando 1; y `HoffmanBasisOver E` es la conjunción de `LinearIndependent E hoffman`, la igualdad de la $E$-álgebra de los MZV con el $E$-espacio generado por la familia de Hoffman, la misma igualdad en cada peso, y `finrank` igual al coeficiente de $X^n$ en $(1 - X^2 - X^3)^{-1}$. En Mathlib la `tsum` de una familia no sumable es 0; los enunciados cuantifican solo sobre listas admisibles, donde la serie converge absolutamente, así que la suma no ordenada es el MZV. `ZagierMZV.lean` (encabezado: "The Formal Conjectures Authors") usa la convención de orden invertida; ambos describen los mismos números. El autor no encontró ninguna discrepancia entre los enunciados Lean y el Teorema 1.2. Esta es la comprobación de un lector y no sustituye una revisión.

Degradación. Si (C) falla, el Teorema 1 vuelve al enunciado condicional "si la familia de Hoffman es linealmente independiente sobre $\mathbb{Q}$ en cada peso, entonces la reducción por confluencia es una forma normal y la igualdad es decidible", y el contenido incondicional son las dos primeras capas de la Observación 4. Si (B) falla, la forma normal sigue existiendo por (C), y las formas conocidas de calcularla (la descomposición exacto-numérica de Brown, las reducciones por doble shuffle) deciden solo condicionalmente. Si (A) falla, la cadena se derrumba; (A) es la capa arbitrada y el autor no ve razón para dudar de ella.

Prioridad. Hirose y Seki tienen todas las piezas del argumento y ya citan la publicación de OpenAI. El autor recibiría con agrado una versión de esta observación de parte de ellos; la presente nota deja constancia del enunciado en capas mientras se escribe la implementación.

## 7. Disponibilidad de datos y código; uso de inteligencia artificial

La nota y el código futuro vivirán en un repositorio público cuyo nombre se anunciará. Las fuentes se listan en la Sección 8 con identificadores arXiv y, para el material de OpenAI, con rutas de archivo en el repositorio público `openai/math` tal como se consultó el 13 de diciembre de 2026. El autor usó Claude (Anthropic) para buscar en la literatura, extraer texto de las fuentes y redactar el borrador del texto. El autor es responsable de cada afirmación.

## Referencias

Blümlein, J., Broadhurst, D. J. and Vermaseren, J. A. M. (2010). The Multiple Zeta Value Data Mine. Computer Physics Communications 181. arXiv:0907.2557.

Brown, F. (2011). On the decomposition of motivic multiple zeta values. arXiv:1102.1310.

Brown, F. (2012). Mixed Tate motives over $\mathbb{Z}$. Annals of Mathematics 175, 949–976. arXiv:1102.1312.

Deligne, P. and Goncharov, A. B. (2005). Groupes fondamentaux motiviques de Tate mixte. Annales Scientifiques de l'École Normale Supérieure (4) 38, 1–56. arXiv:math/0302267.

Furusho, H. (2022). The pentagon equation and the confluence relations. American Journal of Mathematics 144, 873–894. arXiv:1809.00789. DOI 10.48550/arXiv.1809.00789.

Hirose, M. (2026). Confluence relations, Hoffman basis over $\mathbb{Z}_{(2)}$, and the Deligne–Drinfeld conjecture. arXiv:2610.23719, 16 October 2026. DOI 10.48550/arXiv.2610.23719.

Hirose, M. and Sato, N. (2019). Iterated integrals on $\mathbb{P}^1 \setminus \{0, 1, \infty, z\}$ and a class of relations among multiple zeta values. Advances in Mathematics 348, 163–182. arXiv:1801.03807. DOI 10.48550/arXiv.1801.03807.

Hoffman, M. E. (1997). The algebra of multiple harmonic series. Journal of Algebra 194, 477–495.

Ihara, K., Kaneko, M. and Zagier, D. (2006). Derivation and double shuffle relations for multiple zeta values. Compositio Mathematica 142, 307–338.

Kontsevich, M. and Zagier, D. (2001). Periods. In: Engquist, B. and Schmid, W. (eds.), Mathematics Unlimited: 2001 and Beyond. Springer, 771–808.

OpenAI (2026). Algebraic independence of odd zeta values. Machine-generated preprint dated 9 December 2026, in the repository github.com/openai/math, folder `preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf`; Lean statement files `lean/ComparatorChallenges/HoffmanBasis.lean` and `lean/ComparatorChallenges/ZagierMZV.lean`; proof assembly `lean/OAI/NumberTheory/Transcendence/MixedTate/HoffmanBasis.lean`; catalogue `lean/formalization.yaml`; documentation `lean/docs/382.md`. Accessed 13 December 2026.

Panzer, E. (2015). Algorithms for the symbolic integration of hyperlogarithms with applications to Feynman integrals. Computer Physics Communications 188. arXiv:1403.3385.

Seki, S. (2026). On Zhao's conjectural basis for finite multiple zeta values. arXiv:2611.18536, 13 November 2026. DOI 10.48550/arXiv.2611.18536.

Sertöz, E. C., Ouaknine, J. and Worrell, J. (2025). Computing transcendence and linear relations of 1-periods. arXiv:2505.20397. DOI 10.48550/arXiv.2505.20397.

Terasoma, T. (2002). Mixed Tate motives and multiple zeta values. Inventiones Mathematicae 149, 339–369. arXiv:math/0104231.

Willwacher, T. (2026). The Deligne–Drinfeld conjecture after OpenAI. arXiv:2610.15592 (v4, 28 October 2026).

Zagier, D. (2012). Evaluation of the multiple zeta values $\zeta(2, \ldots, 2, 3, 2, \ldots, 2)$. Annals of Mathematics 175, 977–1000.
