# 03. Relevancia para la comunidad IOI de los resultados de 2026: tareas IOI 2018 a 2026, Syllabus vigente, veredicto y propuestas

Memo de análisis, 13-dic-2026. Encargo de Luis Rodolfo Nájera Ramírez. Redactado como entrenador y problemista.

Marcas de confianza: **[V]** leído en la fuente primaria (PDF, TeX o código descargado y abierto en esta sesión); **[M]** de memoria del autor como entrenador, cotejado con el enunciado oficial descargado; **[S]** fuente secundaria; **[I]** inferencia propia. Los archivos descargados viven en `C:\Users\wwwlu\AppData\Local\Temp\claude\s\773258288407\scratchpad\reto3\` (enunciados 2018 a 2026, editoriales 2024 y 2026, soluciones oficiales 2024 a 2026, Syllabus en PDF y TeX, actas del IC y la GA, volumen 20 de la revista, artículos de Pachocki y Radoszewski y de Forišek y Jančina).

## 1. Veredicto en cinco líneas

1. Ninguna de las 54 tareas de la IOI 2018 a 2026 requiere primos grandes con inversos, hashing, primalidad, factorización, FFT o NTT, programación lineal ni multiplicación de matrices: 0 de 54 en cada columna. Lo exponencial para problemas NP-duros aparece solo en subtareas con N ≤ 19 (Monuments 2026, Partition 2026).
2. El Syllabus vigente (texto oficial de 2025, declarado sin cambios para 2026 y 2027) marca como **Explicitly excluded** los inversos modulares, el hashing de Rabin-Karp, las tablas hash, la FFT, el álgebra lineal (incluida la multiplicación de matrices) y la programación lineal; «Randomized algorithms» y su análisis están **Outside of focus**. Lo que RH y GRH, ETH, ω = 9/4 y la LP fuertemente polinomial tocan no puede ser requisito de una tarea.
3. Para el concursante, los resultados de 2026 no cambian nada en cinco horas de examen. La hipótesis de partida se confirma con tres datos independientes: constantes galácticas, Syllabus y formato de las tareas (en 2026 hubo una sola tarea batch de seis).
4. Donde sí hay valor real: (a) herramientas del lado del juez (primalidad determinista de 64 y 128 bits con garantía por teorema, primos NTT con terminación demostrada) y (b) material para entrenadores y problemistas en *Olympiads in Informatics*, que en 20 volúmenes no tiene nada sobre esto; su único artículo sobre hashing es de 2013 y el mantenedor del Syllabus publicó en 2015 el test determinista para palabras de máquina.
5. No hay un algoritmo nuevo defendible. Hay ingeniería con una cadena de confianza nueva: teorema certificado en Lean, ya no un cómputo no replicado. La propuesta 1 es un artículo para la revista con el kit de 128 bits como artefacto.

## 2. Qué leí y cómo

- **Tareas.** Lista oficial de las 54 tareas 2018 a 2026 en stats.ioinformatics.org [V]. Los 48 enunciados 2018 a 2025 y los 6 de 2026 descargados de ioinformatics.org y convertidos con pdftotext [V]; sobre ellos corrí un conteo de las palabras «modulo», «prime», «random», «adaptive», «interactive», «output-only» y de las frases de dos corridas (comunicación). Editoriales oficiales de 2024 (6 PDF) y 2026 (6 PDF) leídos [V]. Código oficial de 2024, 2025 y 2026 (zips `ioiYYYYsolutions.zip`) revisado con grep de `rand`, `mt19937`, `hash`, `mod` [V]. Técnicas de 2018 a 2023 y 2025: de memoria, cotejadas con el enunciado [M]; para 2025 también con los nombres de archivo del zip oficial.
- **Syllabus.** PDF oficial `ioi-syllabus-2025.pdf` (ioinformatics.org) y PDF más fuente TeX de la versión vigente en algo.sk (`ioi-syllabus.pdf`, `ioi-syllabus.tex`) [V]. Los glifos de categoría se pierden en pdftotext; las categorías de este memo salen de las macros del TeX (`\Iincluded`, `\Idefine`, `\Icodeonly`, `\Inofocus`, `\Iexmaybe`, `\Iexcluded`). El diff entre el texto del PDF 2025 y el PDF vigente solo difiere en el párrafo de versión y la paginación (35 líneas de diff, todas en la portada).
- **Gobernanza y revista.** Actas GA IOI 2025, IC jul-2025, IC feb-2026 [V]; actas GA 2026 no publicadas (la URL devuelve HTML de error). Volumen 20 (2026) de *Olympiads in Informatics* completo en PDF, con grep por «syllabus», «hash», «prime», «random», «Lean», «number theory» [V].
- **Antecedentes.** Pachocki y Radoszewski 2013 [V]; Forišek y Jančina 2015 [V]; KACTL `Hashing.h` y cp-algorithms (vía agente de lectura) [S]; preprint de NVIDIA arXiv 2609.02849 (abstract) [V].
- **Corpus de OpenAI.** `data/raw/openai_math/CONTENTS.md` (373 familias parseadas; 145 con alguna palabra de la lista) cruzado con `data/processed/families.csv` para Lean sí/no [V].

## 3. Tareas de la IOI 2018 a 2026

### 3.1 Tabla

Tipo: B = batch, I = interactiva o reactiva, C = comunicación (dos corridas o instancias), O = output-only, Cons = constructiva. Columnas: (a) aritmética modular con primos, (b) hashing o aleatoriedad en la solución oficial completa, (c) primalidad o factorización, (d) NTT o FFT, (e) programación lineal, (f) algoritmo exponencial para NP-duro, (g) multiplicación de matrices, (h) juegos. «no» significa que no aparece en la solución oficial ni en las usuales.

| Año | Tarea | Tipo | Técnica principal | Tamaño | a | b | c | d | e | f | g | h | Base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2018 | Combo | I | consultas adaptativas, construcción incremental con O(N) llamadas | N ≤ 2000 | no | no | no | no | no | no | no | no | M |
| 2018 | Seats | B | segment tree con conteo de esquinas en una matriz | H·W ≤ 10^6, Q ≤ 50 000 | no | no | no | no | no | no | no | no | M |
| 2018 | Werewolf | B | DSU offline, árbol de reconstrucción de Kruskal, consulta de rango persistente | N ≤ 2·10^5, Q ≤ 2·10^5 | no | no | no | no | no | no | no | no | M |
| 2018 | Mechanical Doll | Cons | construcción de un árbol binario de interruptores | M ≤ 10^5 | no | no | no | no | no | no | no | no | M |
| 2018 | Highway Tolls | I | búsqueda binaria más BFS sobre el grafo | N ≤ 90 000 | no | no | no | no | no | no | no | no | M |
| 2018 | Meetings | B | DP con divide y vencerás sobre árbol cartesiano y segment tree de funciones lineales | N, Q ≤ 750 000 | no | no | no | no | no | no | no | no | M |
| 2019 | Arranging Shoes | B | Fenwick, conteo de inversiones, greedy | n ≤ 10^5 | no | no | no | no | no | no | no | no | M |
| 2019 | Split the Attractions | Cons | grafos, árbol DFS, argumento de centroide | n ≤ 10^5 | no | no | no | no | no | no | no | no | M |
| 2019 | Rectangles | B | pilas monótonas, barrido, conteo con estructuras | n, m ≤ 2500 | no | no | no | no | no | no | no | no | M |
| 2019 | Broken Line | O | construcción de polilínea rectilínea, puntuación parcial por segmentos (enunciado: «output-only task with partial scoring») | n ≤ 10^5 | no | no | no | no | no | no | no | no | V/M |
| 2019 | Vision Program | O/Cons | construcción de un programa de instrucciones (circuito) | H, W ≤ 200 | no | no | no | no | no | no | no | no | M |
| 2019 | Sky Walking | B | Dijkstra sobre grafo comprimido, barrido rectilíneo | n, m ≤ 10^5 | no | no | no | no | no | no | no | no | M |
| 2020 | Comparing Plants | B | orden parcial, segment tree, saltos binarios | n, q ≤ 2·10^5 | no | no | no | no | no | no | no | no | M |
| 2020 | Connecting Supertrees | Cons | componentes, construcción con DSU y ciclos | n ≤ 1000 | no | no | no | no | no | no | no | no | M |
| 2020 | Carnival Tickets | Cons | greedy con argumento de intercambio | n, m ≤ 1500 | no | no | no | no | no | no | no | no | M |
| 2020 | Packing Biscuits | B | DP sobre bits e intervalos, conteo | k ≤ 60, x ≤ 10^18 | no | no | no | no | no | no | no | no | M |
| 2020 | Counting Mushrooms | I | consultas adaptativas con constante ajustada (≤ 226); el enunciado declara grader adaptativo | n ≤ 20 000 | no | no (aleatoriedad opcional de concursantes) | no | no | no | no | no | no | V/M |
| 2020 | Stations | C | etiquetado de árbol con intervalos DFS, ruteo | n ≤ 1000 | no | no | no | no | no | no | no | no | M |
| 2021 | Distributing Candies | B | segment tree de máximos y mínimos de prefijos, offline | n, q ≤ 2·10^5 | no | no | no | no | no | no | no | no | M |
| 2021 | Keys | B | DSU con llaves, fusión amortizada | n, m ≤ 3·10^5 | no | no | no | no | no | no | no | no | M |
| 2021 | Fountain Parks | Cons | grafo en rejilla, árbol de expansión, coloración por paridad | n ≤ 2·10^5 | no | no | no | no | no | no | no | no | M |
| 2021 | Mutating DNA | B | sumas de prefijos | n, q ≤ 10^5 | no | no | no | no | no | no | no | no | M |
| 2021 | Dungeons Game | B | saltos binarios con umbrales por potencias | n ≤ 4·10^5, q ≤ 5·10^4 | no | no | no | no | no | no | no | solo el nombre | M |
| 2021 | Bit Shift Registers | O/Cons | programa sobre registros; suma «modulo 2^b» | m = 100, b = 2000 | módulo 2^b, sin primo | no | no | no | no | no | no | no | V |
| 2022 | Catfish Farm | B | DP por columnas con prefijos | N ≤ 10^5, M ≤ 3·10^5 | no | no | no | no | no | no | no | no | M |
| 2022 | Prisoner Challenge | C/Cons | estrategia de comunicación, representación en base 3 | N ≤ 5000 | no | no | no | no | no | no | no | estrategia, sin teoría de juegos | M |
| 2022 | Radio Towers | B | sparse table o segment tree, greedy sobre picos, offline | N, Q ≤ 10^5 | no | no | no | no | no | no | no | no | M |
| 2022 | Digital Circuit | B | segment tree con propagación perezosa; conteo «modulo 1 000 002 022» | N, M, Q ≤ 10^5 | módulo compuesto (par), sin inversos | no | no | no | no | no | no | no | V |
| 2022 | Rarest Insects | I | búsqueda binaria sobre la respuesta con consultas adaptativas | N ≤ 2000 | no | no | no | no | no | no | no | no | V/M |
| 2022 | Thousands Islands | Cons | grafos, búsqueda de ciclos | N ≤ 10^5, M ≤ 2·10^5 | no | no | no | no | no | no | no | no | M |
| 2023 | Closing Time | B | greedy con colas de prioridad, casos sobre el camino X a Y | N ≤ 2·10^5, K ≤ 10^18 | no | no | no | no | no | no | no | no | M |
| 2023 | Longest Trip | I | camino hamiltoniano con densidad D ≥ 1, construcción con consultas | N ≤ 256 | no | no | no | no | no | toca «hamiltoniano», pero es construcción polinomial | no | no | V/M |
| 2023 | Soccer Stadium | B | DP sobre rectángulos de la rejilla con memoización | N ≤ 2000 | no | no | no | no | no | no | no | no | M |
| 2023 | Beech Tree | B | verificación en árbol, fusión small-to-large | N ≤ 2·10^5 | no | no | no | no | no | no | no | no | M |
| 2023 | Overtaking | B | offline, ordenamiento, segment tree o saltos binarios | N, M ≤ 1000, Q ≤ 10^6 | no | no | no | no | no | no | no | no | M |
| 2023 | Robot Contest | O/Cons | programar Pulibot con ≤ 20 colores; BFS celular | Z_MAX = 19 | no | no | no | no | no | no | no | no | V/M |
| 2024 | Nile | B | DSU offline con aristas ordenadas; paridad de componentes (editorial) | N, Q ≤ 10^5 | no | no | no | no | no | no | no | no | V |
| 2024 | Message | C | codificación con canal adversario (31 bits, 15 controlados); «(a_{i+1} − a_i) mod 31» (editorial) | S ≤ 1024 | mod 31 trivial en la codificación | no (hashing solo en parciales `badawy_hashing_*.cpp`) | no | no | no | no | no | no | V |
| 2024 | Tree | B | greedy sobre árbol con lemas, segment tree (editorial) | N ≤ 2·10^5, Q ≤ 10^5 | no | no | no | no | no | no | no | no | V |
| 2024 | Hieroglyphs | B | subsecuencia común universal; DP O(nm) en subtarea, greedy con estructuras en la completa (editorial) | N, M ≤ 10^5 | no | no | no | no | no | no | no | no | V |
| 2024 | Mosaic | B | prefijos 2D y patrón; «mod 2» para paridad (editorial) | N, Q ≤ 2·10^5 | paridad | no | no | no | no | no | no | no | V |
| 2024 | Sphinx's Riddle | I | recuperar colores con experimentos, búsqueda binaria sobre componentes (editorial) | N ≤ 250 | no | no | no | no | no | no | no | no | V |
| 2025 | Souvenirs | I | consultas adaptativas con restricción de monedas | N ≤ 100 | no | no | no | no | no | no | no | no | M |
| 2025 | Triple Peaks | B + O | parte I: conteo de ternas con estructuras; parte II: construcción (output-only) con búsqueda aleatoria de semilla fija en la solución modelo (código) | N ≤ 2·10^5 | no | semilla fija solo en la construcción | no | no | no | no | no | no | V/M |
| 2025 | World Map | Cons | construir rejilla cuyo grafo de adyacencia sea el dado; heurísticas aleatorias en soluciones alternas de autores (código) | N ≤ 40 | no | heurística en soluciones alternas | no | no | no | no | no | no | V/M |
| 2025 | Festival | B | ordenamiento, DP sobre cupones multiplicadores, poda | N ≤ 2·10^5 | no | no | no | no | no | no | no | no | M |
| 2025 | Migrations | C | comunicación con pocos bits (modelo `Z4_M8`), diámetro de árbol en línea | N = 10 000 | no | no | no | no | no | no | no | no | V/M |
| 2025 | Obstacles for a Llama | B | consultas offline, DSU, descomposición raíz (`charles-sqrt.cpp`) | N, M, Q ≤ 2·10^5 | no | no | no | no | no | no | no | no | V/M |
| 2026 | Ball Machine | I | reconstruir árbol oculto con insert y collect; descomposición en caminos; raíz cuadrada para C ≤ 71 (editorial) | N ≤ 1000 | no | no (parcial aleatorizada `aidar_partial_rnd_sqrt_log.cpp`) | no | no | no | no | no | no | V |
| 2026 | Monuments | B | DP con transiciones acotadas y Fenwick, O(N log N); O(N) con prefijos (editorial) | N ≤ 5·10^5 | no | no | no | no | no | solo subtareas: O(N!) con N ≤ 10, máscaras con N ≤ 19 | no | no | V |
| 2026 | Tiling Game | I | estrategia en línea contra adversario no adaptativo; reducción a bloques con tres negras (editorial) | N, M ≤ 100 | no | no | no | no | no | no | no | juego de estrategia, sin Sprague-Grundy | V |
| 2026 | Classroom Game | C | registros con residuos módulo 3, recuperación de la permutación, C = 2 (editorial) | N, M ≤ 63 | mod 3 trivial | no | no | no | no | no | no | comunicación | V |
| 2026 | Magic City | O | construcción de grafo con 2K tipos y grado ≤ K, N ≤ 12K; cliques y corrimientos mod 2K (editorial) | K ≤ 50 | mod 2K en la construcción | no | no | no | no | no | no | no | V |
| 2026 | Partition | C | agregar ≤ K − 1 enteros; greedy por izquierda y derecha, búsqueda binaria, `std::set` (editorial) | N, K ≤ 10^5, M ≤ 10^9 | «S + r ≡ 0 (mod 2K)» en subtarea | no (el `rand` de `riku_full.cpp` es un generador de pruebas interno) | no | no | no | solo subtarea N ≤ 10 | no | comunicación | V |

Tamaños marcados [V] en el enunciado para 2021 a 2026; los de 2018 a 2020 son de memoria porque pdftotext perdió los símbolos ≤ en esos PDF.

### 3.2 Conteo por columna (54 tareas)

- **(a) Aritmética modular con primos: 0.** Hay aritmética modular en 7 tareas, ninguna con un primo grande ni con inversos: 2^b (Bit Shift Registers), 1 000 002 022 (Digital Circuit; es par, luego compuesto; el enunciado solo pide conteo módulo ese número, sin divisiones), 31 (Message, en el esquema de codificación del editorial), 2 (Mosaic), 3 (Classroom Game), 2K (Magic City, Partition). Que la ISC haya elegido en 2022 un módulo compuesto es coherente con la exclusión explícita de inversos modulares en el Syllabus (sección 4) [I].
- **(b) Hashing o aleatoriedad en la solución oficial completa: 0.** La aleatoriedad aparece en tres sitios acotados: búsqueda aleatoria con semilla fija dentro de la construcción de Triple Peaks (el código fija `seed = 175691` para n = 500: en la práctica es determinista); soluciones *parciales* con hashing en Message 2024 y aleatorizada en Ball Machine 2026; heurísticas aleatorias en soluciones alternas de World Map 2025. Ningún enunciado menciona «hash».
- **(c) Primalidad o factorización: 0. (d) NTT o FFT: 0. (e) Programación lineal: 0. (g) Multiplicación de matrices: 0.**
- **(f) Exponencial para NP-duro: 0 en soluciones completas.** Solo subtareas (Monuments N ≤ 19, Partition N ≤ 10). Longest Trip 2023 pide un camino hamiltoniano, pero la hipótesis de densidad lo convierte en una construcción con O(N) consultas.
- **(h) Juegos: 0 con teoría de juegos combinatorios.** Tiling Game es una estrategia en línea contra adversario; Prisoner Challenge, Classroom Game y Partition son comunicación. Nada de Sprague-Grundy ni minimax.
- **Tamaños.** El N máximo en tareas batch está entre 10^5 y 7.5·10^5; las interactivas van de 63 a 20 000. Todo cabe en 64 bits con técnicas del Syllabus.

### 3.3 Formato

De las 54 tareas, 27 son batch y 27 son interactivas, de comunicación, output-only o constructivas. En 2026 hubo **una** batch de seis (Monuments); el blog de un participante lo resume: «there was only one batch» [S, soi.ch]. El volumen 20 de la revista trae un artículo dedicado a los temas recurrentes de constructivas e interactivas (Serapio, Panti y Wu) [V]. La ISC reportó en febrero de 2026 «a high number of low-quality AI-generated task proposals (9 of 57)» [V, actas IC]. La deriva del formato es hacia tareas donde la técnica de libro pesa menos, y por tanto donde los resultados de 2026 pesan aún menos.

## 4. Syllabus vigente, leído completo

### 4.1 Versión leída

- `https://ioinformatics.org/files/ioi-syllabus-2025.pdf` (enlazado desde `https://ioinformatics.org/page/syllabus/12`, página fechada 10-nov-2026): «This is the official Syllabus version used for IOI 2025. The most recent changes in this version of the Syllabus were made in February 2024 and published as a draft in March 2024. At the end of IOI 2024 this version of the document became the official Syllabus.» [V]
- `https://algo.sk/ioi-syllabus/ioi-syllabus.pdf` y `ioi-syllabus.tex` (mantenedor Michal Forišek; página modificada 15-ago-2026): «This is the official Syllabus version used for IOI 2027. There were no changes between the 2026 and the 2027 versions of the Syllabus. The most recent changes in this version of the Syllabus were made in February 2025 and published as a draft in March 2025. The new version became the official Syllabus at the end of IOI 2025.» La página dice: «There have been no changes to the IOI Syllabus since the 2025 version» y lista la «official 2025 version (also used in 2026 and 2027)». [V]
- Las dos fuentes discrepan en el año de los últimos cambios (febrero 2024 contra febrero 2025); el contenido clasificado es idéntico (diff solo en portada). Actas IC jul-2025: «ISC discussed potential syllabus changes, but decided to leave the current version as is.» [V]
- Mantenedores: Forišek, Łącki, Peng; autores originales Verhoeff, Horváth, Diks, Cormack. [V]

### 4.2 Las seis categorías (texto del Syllabus)

| Glifo (macro TeX) | Categoría | Definición textual |
|---|---|---|
| ✓ (`\Cincluded`) | Included, unlimited | «prerequisite knowledge. Contestants are expected to know them. These topics can appear in task descriptions without further clarification.» |
| ✓ más icono de hoja vacía (`\Cdefine`) | Included, to be defined | «Contestants should know this topic, but when it appears in a task description, the statement should contain a sufficient definition.» |
| ✓ más icono de hoja llena (`\Ccodeonly`) | Included, not for task description | «should not appear in tasks descriptions. However, developing solutions and understanding model solutions may require the knowledge of these topics.» «This is the main category that should be of interest when preparing contestants for the IOI.» |
| ? (`\Cnofocus`) | Outside of focus | «Contestants are not expected to have knowledge of these topics. Most competition tasks will not be related to any topics from this category. However, this does not prevent the inclusion of a competition task that is related to a particular topic from this category.» |
| ✗? (`\Cexmaybe`) | Excluded, but open to discussion | «temporarily classified ... we encourage all members of the IOI community to give us feedback» |
| ✗ (`\Cexcluded`) | Explicitly excluded | «It is guaranteed that there will not be a competition task that *requires* the contestants to know these areas. Furthermore, the tasks will be set with the goal that knowledge of Excluded topics should not help in obtaining simpler solutions / solutions worth more points.» Y: «the Syllabus must not be interpreted to restrict in any way the techniques that contestants are allowed to apply in solving the competition tasks.» |

Reglas de cierre: «Anything that is a prerequisite of an Included topic is also Included. Anything that is an extension of an Excluded topic or similar to an Excluded topic is also Excluded. Anything else that is not mentioned in the Syllabus is considered Outside of focus.» [V]

### 4.3 Qué dice, textual y con categoría, sobre los temas del encargo

| Tema | Ítem textual del Syllabus | Categoría | Sección |
|---|---|---|---|
| Enteros, exponenciación | «Integers, operations (incl. exponentiation), comparison» | Included, unlimited | 5.1 |
| Divisibilidad, paridad | «Basic properties of integers (sign, parity, divisibility)» | Included, unlimited | 5.1 |
| Aritmética modular | «Basic modular arithmetic: addition, subtraction, multiplication» | Included, unlimited | 5.1 |
| Primos | «Prime numbers» | Included, not for task description | 5.1 |
| Inverso modular | «Modular division and inverse elements» | **Explicitly excluded** | 5.1 |
| Más teoría de números | Línea comentada en el TeX: «Additional topics from number theory», con la nota «discussed at the 2022 ISC winter meeting and no specific topics will be added in the foreseeable future» | retirada del documento (antes «Excluded, but open to discussion») | 5.1, fuente TeX |
| Criba, primalidad, factorización, Euclides | «Simple algorithms on integers: radix conversion, Euclid's algorithm, primality test by O(√n) trial division, Sieve of Eratosthenes, factorization (by trial division or a sieve), efficient exponentiation» | Included, not for task description | AL3a |
| Precisión arbitraria | «Simple operations on arbitrary precision integers (addition, subtraction, simple multiplication)» | Included, not for task description | AL3a |
| Teorema chino del resto, φ de Euler, Miller-Rabin, Fermat, pruebas probabilísticas | No se mencionan. Por las reglas de cierre: el TCR usa inversos, así que es Excluded por extensión [I]; Miller-Rabin cae en «Randomized algorithms», Outside of focus [I] | ausentes | |
| Aleatoriedad | «Randomized algorithms» | Outside of focus | AL2 |
| Análisis de aleatorizados | «Analysis of randomized algorithms» | Outside of focus | AL8 |
| Probabilidad discreta | «Applications where everything is finite (and thus arguments about probability can be easily turned into combinatorial arguments) are [Outside of focus], everything more complicated is [Explicitly excluded].» | mixto | DS6 |
| Complejidad promedio | «Asymptotic analysis of average complexity bounds» | Explicitly excluded | AL1 |
| Hashing de cadenas | «String algorithms and data structures (KMP, Rabin-Karp hashing, suffix arrays/trees, suffix automata, Aho-Corasick)» | **Explicitly excluded** | AL3b |
| Tablas hash | «Using and implementing hash tables (incl. strategies to resolve collisions)» | **Explicitly excluded** | AL3b |
| FFT y multiplicación de matrices | «Linear algebra, including (but not limited to): Matrix multiplication, exponentiation, inversion, and Gaussian elimination; polynomial interpolation; Fast Fourier transform» | **Explicitly excluded** | 5.3 |
| NTT | No se menciona; extensión de FFT, Excluded por regla [I] | | |
| Programación lineal | «Linear programming in 3 or more dimensions and its geometric interpretations»; nota 18 en AL3a: «Also note that linear programming is [Excluded] in AL10.» | **Explicitly excluded** | AL10, AL3a |
| NP-duros | «Topics related to non-determinism, proofs of NP-hardness (reductions), and everything related is [Excluded] ... The classification of these topics as [Excluded] does not mean that an NP-hard problem cannot appear at an IOI.» | Explicitly excluded como tema; el problema puede aparecer | AL6 |
| Búsqueda exhaustiva | «Brute-force algorithms (exhaustive search)», «Backtracking (recursive and non-recursive), Branch-and-bound» | Included, not for task description | AL2 |
| Computabilidad | «All topics related to computability are [Excluded]» | Explicitly excluded | AL5 |
| Geometría básica | «Line, line segment, angle, triangle, rectangle, square, circle», «Point, vector, coordinates in the plane», «Polygon (...)» | Included, unlimited; «Euclidean distances» to be defined; «Pythagorean theorem» not for task description | 5.1 |
| Geometría algorítmica | puntos y vectores, productos cruz, intersección de dos rectas, área de polígono, punto en polígono, compresión de coordenadas, «O(n log n) time algorithms for convex hull», «Sweeping line method» | Included, not for task description | AL10 |
| Geometría excluida | «Point-line duality», «Halfspace intersection, Voronoi diagrams, Delaunay triangulations», intersecciones con círculos, «Center of mass», composición de transformaciones; «Geometry in three or more dimensions»; «Trigonometric functions»; «Complex numbers»; «General conics» | Explicitly excluded | AL10, 5.1 |
| Preferencias geométricas | «strong preference towards problems that can be solved using integer arithmetics»; «prefers problems in which such objects are rectilinear»; nota 12: «avoiding floating point computations completely is the preferred solution» | texto | AL10, PF3 |
| Juegos | «Theory of combinatorial games, e.g., bitwise xor solution to the general NIM game, Sprague-Grundy theory» | Explicitly excluded | 5.3 |
| Juegos, básico | «Basics of combinatorial game theory, winning and losing positions, minimax algorithm for optimal game playing»; «Alpha-beta pruning» excluido | Included, not for task description | AL3a |
| Tareas reactivas | «Implementing such an interaction with the provided environment is [Included, to be defined]. Everything not directly related to the implementation of reactive tasks is [Outside of focus].» | | PF5 |
| Flujos y emparejamientos | Ford-Fulkerson y emparejamiento bipartito O(VE) Included, not for task description; «More efficient implementations», «Maximum matching in polynomial time on general graphs», «Minimum cost versions» Explicitly excluded; nota 17: diseñar para que algoritmos más eficientes «doesn't give any significant advantage» | mixto | AL3a |
| Grafos excluidos | «Hypergraphs», «perfect graphs», «treewidth and expansion», «Planarity testing», «Finding separators for planar graphs» | Explicitly excluded | DS5 |
| Optimizaciones de DP | nota 14: convex hull trick, Knuth-Yao, divide y vencerás son Included, not for task description, «but problems where a standard optimization is a mechanical last step are generally discouraged» | | AL2 |
| Verificación formal | «Formal verification», «Formal specification languages» | Explicitly excluded | SE10 |
| Criptografía | «This entire section is [Outside of focus]» | Outside of focus | AL9 |

### 4.4 Lectura operativa

Todo lo que las pruebas de 2026 tocan (primalidad bajo GRH, raíces cuadradas y primitivas módulo p, primos NTT, FFT, multiplicación de matrices, LP, juegos de paridad, SAT exponencial) está en «Explicitly excluded» u «Outside of focus», o directamente ausente. El Syllabus garantiza que una tarea no lo requerirá y que saberlo no dará ventaja. La única puerta abierta es «Outside of focus»: la ISC puede incluir una tarea de ese tipo si «can reasonably be solved without prior knowledge». En 54 tareas no ocurrió con ninguno de estos temas.

## 5. Qué hay en el corpus de OpenAI que toque temas de olimpiada

Grep sobre `CONTENTS.md` con la lista del encargo (373 familias parseadas, 145 con alguna coincidencia; la mayoría son falsos positivos de «interval», «tree», «graph», «planar» en análisis o probabilidad). Familias con tema algorítmico, con Lean según `families.csv` (`doc` = hay documento Lean; «form.» = manuscritos formalizados):

| Fam. | Título (fecha) | Lean | Qué reclama | Toca una tarea IOI |
|---|---|---|---|---|
| 089 | L1 embeddings of planar and bounded-treewidth graphs (23-sep) | doc 1 | distorsión constante | no; treewidth excluido |
| 099 | Edit-distance distortion (27-sep) | doc 1 | cotas en el exponente | no |
| 102 | Unique Games Conjecture (23-sep) | doc 1 | dureza de aproximación | no |
| 103 | L = RL = BPL (23-sep) | doc 1, 1 de 1 form. | desaleatorización de espacio logarítmico | no; conceptual |
| 104 | Quasipolynomial mean-payoff, stochastic, parity games (25-sep, 5-oct) | doc 1, 1 de 4 form. | algoritmos cuasipolinomiales | no; juegos excluidos |
| 106 | Hardness of coloring 3-colorable graphs | doc 1 | dureza | no |
| 108 | Cubic permanent-determinant lower bound | doc 1 | cota inferior | no |
| 109 | Integer multiplication below n log n (23-sep) | doc 1, **0 de 1 form.** (ancestro de RH sin prueba Lean, como dice el encargo) | n(1 + log n)^{1/2+o(1)} en cintas | no; «simple multiplication» incluida; galáctico |
| 110 | Randomized k-server | doc 1 | cota óptima | no |
| 113 | FPRAS perfect matchings general graphs | doc 1 | conteo aproximado | no |
| 118 | Bin packing configuration-LP gaps | doc 1 | dureza aditiva | no |
| 120 | Almost-linear exact matching general graphs (24-sep) | **doc 0** | emparejamiento casi lineal | no; emparejamiento general excluido |
| 121 | Almost-linear approximation of edit distance | doc 1, 0 de 1 form. | aproximación | no |
| 124 | Three-machine scheduling polynomial | doc 1 | polinomial | no |
| 125 | Metric k-median threshold | doc 1 | aproximación | no |
| 126 | PSD rank perfect matching | doc 1 | cota | no |
| 128 | Shortest common superstring 2-approx | doc 1 | aproximación | no |
| 129 | Two-way automata state costs | doc 1 | cotas | no |
| 130 | Exact Fourier transforms below n log n (25-sep) | doc 1, 2 de 2 form. | DFT exacta con ahorro de potencia | no; FFT excluida |
| 131 | Switch chain mixing | doc 1 | mezcla rápida | no |
| 133 | Weisfeiler-Leman complexity | doc 1 | complejidad | no |
| 135 | Depth-five iterated matrix multiplication | doc 1 | cota inferior | no |
| 138 | Subset Sum in O(2^{0.49n}) (26-sep, 4-oct) | **doc 0, 0 de 2** | exponencial mejorado | no; a N ≤ 40 el meet-in-the-middle 2^{n/2} ya sirve |
| 142 | Deterministic polynomial factorization over F_p (4-oct) | **doc 0** | exponente 10^12 (memo 10) | no |
| 174 | Deterministic strong thin trees | doc 1 | construcción polinomial | no |
| 178 | Deterministic Ramanujan graphs | **doc 0** | construcción | no |
| 180 | Barnette's Hamiltonian-cycle conjecture | doc 1 | ciclos hamiltonianos en cúbicos bipartitos planos | no |
| 107 | Matrix multiplication exponent 9/4 (ola R1; cota inferior 24-nov) | doc 1, 3 de 3 form. | ω = 9/4 (memo 06) | no; álgebra lineal excluida; galáctico |
| 378 | Disproof of ETH (25-oct; compañeros 24-nov, 4-dic, 11-dic) | doc 1, 1 de 1 form. | SAT en 2^{o(n)} (memo 05) | no; n > 10^32 para ganar a 2^n |
| 380 | Strongly polynomial LP (24-nov) | doc 1, 2 de 2 form. (solo racionales) | LP fuertemente polinomial (memo 08) | no; LP excluida; exponente ≈ 797 |
| 384 | ERH for Dedekind zeta functions (11/12-dic) | doc 1, 1 de 1 form. | GRH de Hecke y Dedekind, reclamada | solo vía kit (capa O del memo 09) |
| 003 | Quasi-RH (30-sep, 5-oct) | doc 1, 2 de 3 form. | franja libre de ceros | antecedente de RH |

Fuera del corpus, pero decisivo para este memo: RH y GRH de Dirichlet certificadas (Alpöge, Lean, 20 y 21-nov; réplicas de Sutherland y Rubinstein), que son la hipótesis del kit del memo 09.

**Conclusión de la sección:** no hay en el corpus un resultado que cambie la resolución o el diseño de una tarea IOI. Lo que hay son (i) cotas asintóticas con constantes inútiles y (ii) temas que el Syllabus excluye.

## 6. Veredicto sobre la premisa

Hipótesis del encargo: «los resultados profundos no cambian la resolución de tareas; lo que puede tener relevancia es (a) un kit determinista de 64 y 128 bits para jueces y validadores, (b) material educativo en la revista, (c) herramientas para problemistas». Contraste con los datos:

- **Resultados profundos (RH, ETH, ω, LP): confirmado que no cambian nada.** Tres razones independientes, cada una suficiente: constantes (memos 05, 06, 08); el Syllabus excluye los temas (sección 4); las 54 tareas no los usan (sección 3). La tercera razón es la que el encargo pedía verificar y es la más fuerte: incluso lo que el Syllabus permite (primos, criba, módulos) se usa en la IOI sin primos grandes y sin inversos.
- **(a) Kit determinista: confirmado con matices.** Para concursantes, irrelevante (hashing excluido; Miller-Rabin ausente; 7 bases para 64 bits ya son deterministas en la práctica). Para jueces y validadores, sí cambia la *garantía*: hoy el test de 64 bits descansa en la lista de Feitsma, nunca publicada ni replicada (Greathouse, pari-users jul-2024, citado en memo 09), y entre 2^81.5 y 2^128 no existe conjunto de bases demostrado. Con GRH certificada, el test de Miller con bases primas < 2 ln² n es un teorema para todo n. Ninguna tarea IOI 2018 a 2026 necesitó validar un primo de entrada; la utilidad está en olimpiadas nacionales y en jueces en línea donde sí se garantiza «P es primo» en el enunciado.
- **(b) Revista: confirmado, hueco real.** Veinte volúmenes; el único artículo sobre hashing es Pachocki y Radoszewski (2013, vol. 7): «one should always keep in mind that hashing is a heuristic algorithm» [V]. El volumen 20 (2026) trae cuatro artículos sobre IA (Mykhalko et al.: GPT-4o resuelve por completo el 13 % y GPT-5.4 el 37 % de las tareas de Eolymp; Tabesh y Saghafian, generador de problemas; Pankov y Tagaeva: «tasks must be designed so that the AI cannot solve them»; Serapio et al., constructivas e interactivas) y ninguno sobre teoría de números ni sobre lo que cambió en 2026 [V]. Forišek, mantenedor del Syllabus, publicó en 2015 el test determinista para 32 y 64 bits con bases por hash (FJ32_256, FJ64_262k; SOFSEM Student Research Forum, CEUR 1326) [V]: la persona y la venue existen.
- **(c) Herramientas para problemistas: confirmado, con alcance pequeño.** Generador de primos NTT con terminación demostrada (Linnik explícito), raíz primitiva con cota e `is_prime_u128`. Ninguna tarea IOI lo necesitó; las que lo usan están en CEOI, JOI, Codeforces y AtCoder (998244353). El valor es de biblioteca, no de tarea.
- **Lo que la premisa no contemplaba y pesa más en la comunidad:** la IOI discute hoy la participación de IA (sección 7) y el diseño de tareas resistentes a IA. Un memo sobre «lo que cambió con las matemáticas de 2026» será leído si se conecta a eso.

## 7. Estado de la IA en la IOI (contexto, con fuentes primarias)

- **IOI 2025 (Sucre).** Actas GA: «Companies have been invited to have their AI systems compete against humans as a pioneer project to be formalized after IOI 2025»; «One company was participating on-site ... Four companies were participating offsite where the extent of human intervention could not be guaranteed»; «one-week moratorium on the announcement of results»; sondeo de la GA «mostly okay» sin «support for future AI competitions»; Australia pidió que el IC «strongly enforce its rules about communication and publicity» [V]. ISC (Agustín Santiago Gutiérrez): «strong preference for onsite participation»; metas: «Minimize any kind of interference with the "human IOI"» y «no room for cheating» [V]. IC jul-2025: solo el formato onsite «as a contest result officially accepted by IOI»; «The published results should not mention any other AI companies»; CMS «got an API for use by AI contestants» [V]. Resultado conocido por prensa: OpenAI en la pista en línea, nivel oro, sexto lugar (The Decoder, memo 17) [S].
- **IOI 2026 (Tashkent, 9 a 16 de agosto; días de concurso 11 y 13).** IC feb-2026: «Sun Teck said the intention is to host an AI contest at IOI 2026. J.P. clarified that IC has not yet agreed to this»; se formó un grupo de trabajo (Sun Teck, Fredrik, Wolfgang, Arnar Bjarni, más Luca Versari y Ali Sharifi-Zarchi) [V]. Actas GA 2026: no publicadas al 13-dic. NVIDIA (arXiv 2609.02849, v1 2-sep, v2 4-sep): Nemotron-3-Ultra-CC «scores 535.4 out of 600, exceeding both the gold threshold of 361.12 and the top human score of 498.27», «Under the same time, internet-access, and submission constraints as human contestants», evaluado «prospectively during IOI 2026» [V abstract]; el resultado es autorreportado y la prensa lo califica como no adjudicado por la IOI [S]. No encontré comunicado oficial de la IOI sobre resultados de IA en 2026. Euronews (18-ago): el presidente Tan Sun Teck defiende los fundamentos; el líder italiano dice que la comunidad sigue debatiendo [S].
- **Benchmarks externos [S]:** LiveOIBench (ICML 2026): el mejor modelo supera al concursante promedio y no a los medallistas de oro; vals.ai (8-dic-2026) reporta 100 % para dos modelos en su variante IOI.

## 8. Propuestas, ordenadas por relevancia real para la comunidad IOI

Cada propuesta lleva la fila exigida: **¿el Syllabus permite que esto aparezca en una tarea de IOI?**

### Propuesta 1. Artículo «Qué sigue siendo verdad y qué cambió: las pruebas de 2026 vistas desde el Syllabus de la IOI»

- **Qué es.** Artículo de la pista de investigación de *Olympiads in Informatics* (vol. 21, conferencia de la IOI 2027, anfitrión Alemania según actas IC) con tres partes: la auditoría de 54 tareas de este memo; la tabla «hipótesis → estado 2026 → categoría del Syllabus → efecto en tareas (ninguno) → efecto en herramientas de juez»; y el kit de 128 bits como artefacto reproducible (propuesta 2). Versión corta como blog en Codeforces.
- **Para quién.** Entrenadores, problemistas, ISC y comités científicos nacionales.
- **Resultado de 2026 y capa.** GRH de Dirichlet certificada (Alpöge, Lean, réplicas): capa certificada, para Miller y Bach, no residuo, raíces primitivas, Linnik. ETH, ω = 9/4 y LP: se citan como «lo que no cambia», con su estado Lean y sus constantes (memos 05, 06, 08). Nada de la capa sin Lean (142, 029) entra en la parte normativa.
- **Tarea IOI que ilustra la necesidad.** Digital Circuit 2022: la ISC eligió un módulo compuesto para no necesitar inversos; muestra cómo el Syllabus moldea las tareas. Triple Peaks 2025: la única aleatoriedad oficial en nueve años es una búsqueda con semilla fija; muestra dónde vive de verdad la aleatoriedad en la IOI. Message 2024: hashing solo en soluciones parciales.
- **Qué existiría de nuevo.** No hay en la revista ningún artículo sobre teoría de números para jueces ni sobre los resultados de 2026; el antecedente directo es de 2013.
- **Venue.** *Olympiads in Informatics* (revisada por pares, ISSN 1822-7732), conferencia IOI 2027; Codeforces blog.
- **Esfuerzo.** 4 a 6 semanas sobre este memo y el memo 09.
- **Riesgo de que ya exista.** Bajo para la revista (búsqueda en el índice y en el vol. 20). Medio para la parte de primalidad como blog aislado (Wikipedia ya menciona a Alpöge en Miller; amrehan, det-prime y libmiller existen).
- **¿El Syllabus permite que aparezca en una tarea?** No. Todos los temas tocados son Explicitly excluded (inversos, hashing, FFT, LP, álgebra lineal, juegos) u Outside of focus (aleatorizados). Relevancia para concursantes: nula. Para entrenadores y problemistas: alta, porque el artículo explica por qué nada cambia y qué sí cambia en sus herramientas.

### Propuesta 2. `ioi-ntkit`: primitivas deterministas de teoría de números para validadores y checkers

- **Qué es.** Header C++17 (compatible con testlib y con checkers de CMS) y referencia en Python: `is_prime_u64` (7 bases; depende de Feitsma), `is_prime_u64_proof` (546 bases primas < 2 ln² n; garantía por teorema, 80 veces más lento, útil en validadores donde la velocidad no importa), `is_prime_u128` (≤ 1 836 bases primas; única opción determinista demostrada entre 2^81.5 y 2^128), `next_prime`, `ntt_prime(m, bits)` con terminación demostrada (LLS 2015), `primitive_root` constructiva, `sqrt_mod`. Cada función documenta teorema e hipótesis, con la referencia al enunciado Lean (`LFunction_eq_zero_re`, todo N y χ).
- **Para quién.** Problemistas, ITC y HSC de la IOI, comités de olimpiadas nacionales (OMI, COMI, OBI, OIA), autores de Codeforces y AtCoder.
- **Resultado de 2026 y capa.** Solo capa certificada (Alpöge). Nada de Hecke ni Dedekind (384) ni de la familia 142.
- **Tarea IOI que ilustra la necesidad.** Ninguna de las 54 la necesitó; hay que decirlo. La necesidad está en validadores que deben comprobar «P es primo» o «g es raíz primitiva» en entradas garantizadas por el enunciado, frecuentes fuera de la IOI.
- **Qué existiría de nuevo.** Implementación de 128 bits con bases primas, benchmarks contra BPSW, el conjunto de 7 bases, ψ13 y ECPP, cruce de rendimiento en 2^81.5, auditoría humana de hipótesis por función, e integración con testlib. Lo que ya existe: amrehan (Lean `millerPrime`, 64 bits, todas las bases), det-prime (Rust, bases de Bach genéricas), libmiller (C, Python, JS); KACTL y ACL cubren 64 y 32 bits.
- **Venue.** Repositorio público con licencia permisiva; blog en Codeforces; apéndice de la propuesta 1; versión larga en ACM Communications in Computer Algebra (memo 09).
- **Esfuerzo.** 3 a 4 semanas de código y pruebas cruzadas con PARI y FLINT.
- **Riesgo de que ya exista.** Medio: la ingeniería genérica existe; la combinación 128 bits, bases primas, benchmarks y jueces no.
- **¿El Syllabus permite que aparezca en una tarea?** No como requisito. «Prime numbers» es Included, not for task description; la primalidad incluida es «by O(√n) trial division»; Miller-Rabin no se menciona; «Modular division and inverse elements» está Explicitly excluded. La herramienta vive del lado del juez, donde el Syllabus no aplica. Relevancia para concursantes: nula. Para problemistas y jueces: media.

### Propuesta 3. Módulo de entrenamiento «verdad por teorema y verdad por cómputo» para entrenadores iberoamericanos

- **Qué es.** Unidad de 90 minutos para entrenadores de OMI, COMI, OBI y OIA: (1) por qué el test de 7 bases para 64 bits es «verdad por cómputo» no replicado y el test de bases primas es «verdad por teorema» desde noviembre de 2026; (2) por qué el hashing con módulo 2^64 falla con Thue-Morse (KACTL: «works on evil test data (e.g. Thue-Morse, where ABBA... and BAAB... of length 2^10 hash the same mod 2^64)» [S]) y por qué el Syllabus lo excluye; (3) qué garantías dan y no dan los resultados de 2026 (ETH, ω, LP) con una lámina por resultado; (4) ejercicio de lectura de un enunciado Lean frente a su enunciado informal (tema del memo 17).
- **Para quién.** Entrenadores y comités nacionales; indirectamente concursantes avanzados.
- **Resultado de 2026 y capa.** Capa certificada para la primalidad; los demás resultados solo como «estado de verificación».
- **Tarea IOI que ilustra la necesidad.** Message 2024 (parciales con hashing, completa determinista) y Counting Mushrooms 2020 (concursantes usaron aleatoriedad para una tarea con solución determinista).
- **Qué existiría de nuevo.** No encontré material en español ni portugués sobre esto; en inglés, los blogs de Codeforces sobre anti-hash existen (purplesyringa, dmkozyrev) y ninguno trata la capa de verificación.
- **Venue.** Materiales de la COMI y la OMI; pista de reportes de *Olympiads in Informatics*; blog.
- **Esfuerzo.** 2 a 3 semanas.
- **Riesgo de que ya exista.** Bajo.
- **¿El Syllabus permite que aparezca en una tarea?** No: «Rabin-Karp hashing» y «hash tables» Explicitly excluded; «Randomized algorithms» Outside of focus. El módulo enseña lo que la IOI no examina y lo que las olimpiadas nacionales sí usan. Relevancia para concursantes de la IOI: baja. Para entrenadores: media.

### Propuesta 4. «Ledger para problemistas»: qué resultado de 2026 toca qué tema de olimpiada y por qué no sirve en una tarea

- **Qué es.** Tabla pública (la sección 5 ampliada) con las ≈ 30 familias del corpus de tema algorítmico, más RH/GRH, ETH, ω y LP: enunciado, fecha, Lean sí/no, constantes, categoría del Syllabus y veredicto «no usable en tarea» con la razón. Pensada también como antídoto a propuestas de tareas generadas por IA que invoquen estos resultados (la ISC reportó 9 de 57 propuestas de ese tipo en feb-2026 [V]).
- **Para quién.** ISC, comités científicos nacionales, problemistas.
- **Resultado de 2026 y capa.** Mixta; cada fila lleva su capa.
- **Tarea IOI que ilustra la necesidad.** Ninguna. La necesidad es preventiva.
- **Qué existiría de nuevo.** No existe nada orientado a problemistas; los ledgers de complejidad (memo 05) y de ω (memo 06) son para investigadores.
- **Venue.** Repositorio público; sección de la propuesta 1.
- **Esfuerzo.** 1 a 2 semanas.
- **Riesgo de que ya exista.** Bajo.
- **¿El Syllabus permite que aparezca en una tarea?** No: todos los temas listados son Explicitly excluded u Outside of focus. Relevancia para concursantes: nula. Para la ISC: informativa.

### Propuesta 5 (adyacente, fuera de la premisa matemática). «IA en la IOI 2025 y 2026 y la mezcla de formatos»

- **Qué es.** Estudio empírico: resultados por tarea de los sistemas de IA (NVIDIA si publica el desglose, vals.ai, LiveOIBench, Mykhalko et al.) cruzados con el censo de formatos de este memo (2026: 1 batch de 6; 2018 a 2026: 27 de 54 no batch) y con la pregunta de si las tareas interactivas y de comunicación resisten más. Encaja con el candidato 1 del memo 17 (gobernanza de entradas de IA en IMO, IOI e ICPC).
- **Para quién.** ISC e IC.
- **Resultado de 2026 y capa.** No aplica.
- **Venue.** Pista de investigación de *Olympiads in Informatics*; alternativa Research Policy (memo 17).
- **Esfuerzo.** 2 a 3 meses.
- **Riesgo de que ya exista.** Medio (LiveOIBench, Mykhalko; ninguno cruza con formato ni con las actas).
- **¿El Syllabus permite que aparezca en una tarea?** No aplica: trata del formato y la gobernanza, no de temas.

## 9. Algoritmo candidato con identidad

**Candidato defendible: `mb128`, test de Miller con bases primas para 128 bits.** Para n impar, 2^64 ≤ n < 2^128, probar la condición de pseudoprimo fuerte para toda base prima a < 2 ln² n (a lo sumo 1 836 bases, de 15 743 candidatos); n es primo si y solo si pasa todas. Corrección: Miller 1976 (testigo < c ln² n bajo GRH), Bach 1990 Teorema 2 (c = 2), reducción a bases primas por multiplicatividad (formalizada en cslib-frontier PR 7077), GRH de Dirichlet para todo módulo y carácter (Alpöge, Lean; réplicas de Sutherland y Rubinstein). Costo estimado: 2 a 4 ms por primo con Montgomery sobre `unsigned __int128`; los compuestos salen casi siempre en la base 2. Identidad: «el primer test de primalidad para todo entero de 128 bits cuya corrección es un teorema verificado por máquina y no un cómputo».

**Lo que es y lo que no es, con honestidad.** No es matemática nueva. Es ingeniería sobre Miller, Bach y Alpöge, con una cadena de confianza nueva. Ya existen: amrehan/grh-miller (Lean, 64 bits, 4 050 bases), det-prime (Rust, bases de Bach, probado en 256 bits), libmiller. No existe: implementación de 128 bits con bases primas, benchmarks reproducibles, auditoría humana de la hipótesis por función, integración con validadores. La novedad publicable es la del memo 09, punto 2.

**Alternativas consideradas y descartadas.**
- «Comprobador determinista de igualdad de cadenas y multiconjuntos sin probabilidad de error» como sustituto del hashing polinomial: ya existe y es de libro (arreglo de sufijos con LCP y sparse table; función Z; ordenar y comparar). Los checkers comparan cadenas directamente. El Syllabus excluye el tema. No hay identidad que defender.
- «Generador determinista de primos NTT con cota garantizada»: la cota de Linnik explícita (LLS 2015, P(a, q) ≤ (φ(q) log q)² para q > 3) da una prueba de terminación para la búsqueda de k·2^m + 1; en la práctica el bucle termina en decenas de intentos. Vale como función del kit con una nota de prueba, no como algoritmo con nombre.
- Cualquier cosa derivada de ETH, ω = 9/4 o LP: galáctico (n > 10^32 para SAT; lado > 10^{1 078 625} para la multiplicación; exponente ≈ 797 para LP).

## 10. Lo que no pude verificar y límites

- Actas de la GA de la IOI 2026: la URL `ioi2026minutes.pdf` devuelve HTML de error; no sé si hubo concurso de IA oficial en Tashkent ni su resultado. El preprint de NVIDIA es autorreportado.
- Qué empresa participó onsite en IOI 2025: las actas no la nombran.
- Técnicas de las tareas 2018 a 2023 y 2025: de memoria, cotejadas con el enunciado oficial y, en 2025, con los nombres de archivo del zip de soluciones; los editoriales oficiales que leí son los de 2024 y 2026. Tamaños de 2018 a 2020: de memoria.
- Codeforces: el blog de discusión de IOI 2026 (entry 145172) devolvió 403 y el espejo rechazó la conexión; la lectura de KACTL y cp-algorithms fue vía agente, no directa.
- No abrí el borrador 2025 del Syllabus con cambios resaltados (`ioi-syllabus-2025-draft.pdf`, descargado), así que no sé qué cambió entre 2024 y 2025.
- Fechas de la convocatoria del vol. 21 de la revista: no las busqué.
- Presupuesto de búsqueda: no se agotó (14 búsquedas, 17 lecturas web); la cobertura de X, Mastodon y Reddit no se revisó.

## 11. Fuentes

Tareas y gobernanza IOI
- https://stats.ioinformatics.org/tasks/ (lista 2018 a 2026, puntajes y resueltas completas)
- https://ioinformatics.org/page/ioi-2026 ; enunciados `https://ioinformatics.org/files/ioi2026problem{1..6}.pdf` ; soluciones y editoriales `https://ioinformatics.org/files/ioi2026solutions.zip`
- https://ioinformatics.org/page/ioi-2025 ; `https://ioinformatics.org/files/ioi2025problem{1..6}.pdf` ; `https://ioinformatics.org/files/ioi2025solutions.zip`
- `https://ioinformatics.org/files/ioiYYYYproblemK.pdf` para YYYY = 2018 a 2024, K = 1 a 6 ; `https://ioinformatics.org/files/ioi2024solutions.zip`
- https://ioinformatics.org/files/ioi2025minutes.pdf (GA 2025) ; https://ioinformatics.org/minutes/ic/ic-2025-jul-minutes.pdf ; https://ioinformatics.org/minutes/ic/ic-2026-feb-minutes.pdf ; https://ioinformatics.org/files/ioi2026minutes.pdf (no disponible)
- https://soi.ch/blog/ioi2026 ; https://www.euronews.com/next/2026/08/18/from-code-to-reasoning-ai-reshapes-the-skills-of-young-programmers ; https://www.globaltimes.cn/page/202608/1368314.shtml

Syllabus
- https://ioinformatics.org/page/syllabus/12 ; https://ioinformatics.org/files/ioi-syllabus-2025.pdf
- https://algo.sk/ioi-syllabus/ ; https://algo.sk/ioi-syllabus/ioi-syllabus.pdf ; https://algo.sk/ioi-syllabus/ioi-syllabus.tex ; https://algo.sk/ioi-syllabus/ioi-syllabus-2025-draft.pdf

Revista y antecedentes
- https://ioinformatics.org/files/volume20.pdf (vol. 20, 2026) ; https://ioinformatics.org/journal/v20_2026_43_60_Mykhalko.pdf ; https://ioinformatics.org/journal/v20_2026_123_133_Tabesh.pdf
- https://ioinformatics.org/journal/INFOL119.pdf (Pachocki y Radoszewski, «Where to Use and How not to Use Polynomial String Hashing», Olympiads in Informatics 7 (2013) 90 a 100)
- https://ceur-ws.org/Vol-1326/020-Forisek.pdf (Forišek y Jančina, «Fast Primality Testing for Integers That Fit into a Machine Word», SOFSEM 2015 SRF)
- https://raw.githubusercontent.com/kth-competitive-programming/kactl/main/content/strings/Hashing.h ; https://cp-algorithms.com/string/string-hashing.html ; https://codeforces.com/blog/entry/60442 ; https://codeforces.com/blog/entry/100027

IA en la IOI
- https://arxiv.org/abs/2609.02849 (NVIDIA, Nemotron-3-Ultra-CC) ; https://www.techtimes.com/articles/326744/20260905/nvidia-ai-outscored-every-human-ioi-2026-how-gencorrect-made-it-possible.htm ; https://aiweekly.co/alerts/nvidias-550b-nemotron-beats-top-human-coder-at-ioi-2026
- https://arxiv.org/abs/2510.09595 (LiveOIBench) ; https://vals.ai/benchmarks/ioi ; https://the-decoder.com/openais-ai-system-wins-a-gold-medal-level-score-at-the-international-olympiad-in-informatics-2025/

Resultados de 2026 y kit (ver memos 05, 06, 08, 09, 10, 17 del repositorio para el detalle)
- https://math.mit.edu/~drew/grh/ ; https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ ; https://github.com/amrehan/grh-miller ; https://github.com/san-digital/det-prime ; https://github.com/miller-primality/libmiller ; https://github.com/cslib-community/cslib-frontier/pull/7077
- https://github.com/openai/math ; `data/raw/openai_math/CONTENTS.md` ; `data/processed/families.csv`
- https://ar5iv.labs.arxiv.org/html/1309.3595 (LLS 2015) ; https://www.ams.org/journals/mcom/1990-55-191/S0025-5718-1990-1023756-8 (Bach 1990) ; https://pari.math.u-bordeaux.fr/archives/pari-users-2407/msg00012.html (Greathouse sobre Feitsma)
