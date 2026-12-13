% Deuda de verificación en las matemáticas generadas por máquina: procedencia, regímenes de publicación y confianza en los corpus de OpenAI y Anthropic (octubre a diciembre de 2026)
% Luis Rodolfo Nájera Ramírez
% Maestro en Ciencias Computacionales y Telecomunicaciones; Ingeniero en Sistemas Computacionales (ESCOM, Instituto Politécnico Nacional). Doctorando en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Ciudad de México; Director de Ingeniería, Sisvox Soft México, Ciudad de México. Autor de correspondencia: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Versión 1.0, 13 de diciembre de 2026. Preprint.

## Resumen

Entre el 6 de octubre y el 12 de diciembre de 2026, dos laboratorios de inteligencia artificial publicaron, como repositorios públicos, cientos de resultados matemáticos generados por máquina, entre ellos pruebas reclamadas de la hipótesis de Riemann, la conjetura abc, la conjetura de Schanuel, la refutación de la Hipótesis del Tiempo Exponencial y la separación de las clases VP y VNP de Valiant. Este artículo trata esas publicaciones como un experimento natural sobre cómo un sistema científico absorbe conocimiento producido más rápido de lo que puede comprenderse. Construimos un conjunto de datos reproducible a partir del corpus matemático de OpenAI (747 manuscritos vigentes en 379 familias de resultados, instantánea del 12 de diciembre de 2026), del repositorio formal-math de Anthropic (seis proyectos Lean) y de los archivos Lean publicados por Levent Alpöge con Claude. Definimos la cobertura de verificación en tres unidades de análisis, un grafo de procedencia interna con 598 citas entre manuscritos generados por máquina y la *exposición*, el número de manuscritos no verificados sobre los que un resultado descansa de forma transitiva. Auditamos el analizador (parser) de citas contra las fuentes LaTeX y sometemos cada estadístico principal a definiciones alternativas, al colapso de los ciclos de citas, a dos modelos nulos de permutación con 10,000 extracciones, a intervalos bootstrap y a una regresión logística. Destacan cuatro hallazgos. Primero, la cobertura depende de la unidad elegida: 26.4 por ciento de los manuscritos, 66.5 por ciento de las familias y "about 42 percent" (alrededor de 42 por ciento) de los resultados principales según el conteo del propio editor. Segundo, el corpus se construye cada vez más sobre sí mismo: el número medio de manuscritos previos del corpus detrás de un resultado nuevo pasó de 1.3 (intervalo bootstrap al 95 por ciento de 1.1 a 1.5) en octubre a 27.4 (25.8 a 28.8) en diciembre, y la prueba reclamada de la hipótesis de Riemann descansa en 29 manuscritos anteriores generados por máquina, cuatro de ellos sin verificación formal. Tercero, 227 manuscritos no verificados (41 por ciento del total no verificado) dependen de al menos otro manuscrito no verificado, y el estado de verificación se agrupa a lo largo de las cadenas de dependencia: dentro de cada oleada de publicación, la exposición observada es 15 por ciento mayor que bajo la reasignación aleatoria del estado de formalización (z = 4.3, p = 0.0001). Cuarto, los manuscritos más citados de la entrega de octubre no están verificados, pero en el conjunto del corpus el grado de entrada y el estado de formalización no están correlacionados (rho de Spearman = 0.05, p = 0.19). Caracterizamos tres regímenes de publicación (informal primero con formalización parcial, formal primero con integración continua y solo formal), documentamos dos casos en los que resultados de máquina no verificados han entrado en preprints de autoría humana, damos al concepto recientemente propuesto de deuda de verificación su primera medición a nivel de corpus y enunciamos, como implicaciones, lo que las medidas sugieren para revistas, comités de premios, evaluación de la investigación y organizaciones fuera de los laboratorios de frontera.

**Palabras clave:** matemáticas generadas por IA; verificación formal; Lean; procedencia; deuda técnica; ciencia de la ciencia; política científica; ciencia abierta.

## 1. Introducción

El 12 de diciembre de 2026 el repositorio público `openai/math` añadió doce manuscritos cuyos títulos habrían sido, en cualquier año anterior, la noticia matemática de una década: "Schanuel's conjecture", "The abc conjecture", "The Mumford–Tate conjecture for abelian varieties" y "The extended Riemann hypothesis for Dedekind zeta functions" (OpenAI, 2026a). Los manuscritos no llevan autor humano. Fueron producidos por un modelo interno sin nombre que, según el README del repositorio, dedicó en promedio unas tres horas de cómputo por resultado y recibió alrededor de 4,000 problemas (OpenAI, 2026b). Tres semanas antes, un matemático empleado por Anthropic, Levent Alpöge, había anunciado una prueba de la hipótesis de Riemann escrita con el modelo Claude y publicada únicamente como 17.4 millones de líneas de código para el asistente de pruebas Lean (Rubinstein, 2026a). Un día después de que OpenAI afirmara haber refutado la Hipótesis del Tiempo Exponencial, Anthropic publicó su propia refutación, con "Claude" como único autor del artículo (Anthropic, 2026).

La comunidad matemática reaccionó con una mezcla de asombro y alarma. Peter Sarnak dijo que no llamaría teoremas a los resultados hasta que humanos los verificaran y comprendieran; veintiocho medallistas Fields firmaron una declaración sobre el "severe misalignment" (desalineamiento severo) de la inteligencia artificial en matemáticas; Terence Tao habló de una transición de "Math 1.0" a "Math 2.0" (Wikipedia contributors, 2026a). Cualquiera que sea el veredicto final sobre cada prueba, un hecho estructural ya es visible: los resultados se producen más rápido de lo que las personas capaces de juzgarlos pueden leerlos. El cuello de botella de la producción de conocimiento matemático se movió del descubrimiento a la verificación y la comprensión.

Este artículo estudia ese cuello de botella de manera empírica. Hacemos tres preguntas. (PI1) ¿Qué parte del corpus generado por máquina está verificada por máquina, y cómo depende la respuesta de lo que se cuenta? (PI2) ¿Cómo dependen entre sí los resultados generados por máquina, y cómo se propaga la ausencia de verificación por esas dependencias? (PI3) ¿En qué difieren, como regímenes para establecer confianza, las prácticas de publicación de los dos laboratorios y las de un individuo que publica archivos formales, y qué revelan sus tiempos sobre la dinámica competitiva?

Para responderlas construimos un conjunto de datos reproducible a partir de tres fuentes: el corpus de OpenAI (747 manuscritos vigentes, 379 familias, cinco oleadas de publicación entre el 6 de octubre y el 12 de diciembre de 2026), el repositorio `formal-math` de Anthropic (seis proyectos Lean, cuatro de ellos con artículos firmados por "Claude") y los archivos Lean publicados por Alpöge (una prueba de 17.4 millones de líneas el 20 de noviembre, una reescritura compacta el 25 de noviembre y cuarenta y un archivos de solo enunciados el 7 de diciembre). Analizamos las fuentes LaTeX de los manuscritos para recuperar 598 citas entre manuscritos generados por máquina, las cruzamos con el catálogo de formalización del editor y calculamos, para cada manuscrito, sus dependencias transitivas y el número de ellas que carecen de prueba formal. Después sometemos las medidas a las comprobaciones que un estudio cuantitativo de ciencia de la ciencia debe a sus lectores: una auditoría manual del analizador de citas, definiciones alternativas de "verificado", un tratamiento de los ciclos de citas, modelos nulos de permutación, intervalos bootstrap y regresión.

La contribución es triple. En lo empírico, ofrecemos el primer análisis de procedencia de corpus completo de una literatura matemática generada por máquina que combina la estructura de dependencia transitiva con el estado de verificación a lo largo de las cinco oleadas de publicación, y documentamos un crecimiento rápido de la autodependencia: los resultados de diciembre descansan en docenas de salidas previas de la máquina. Lecturas anteriores de la instantánea de octubre (Laufer, 2026; yuyauchuncn-dot, 2026) examinaron por separado el grafo de citas y los denominadores de cobertura; construimos sobre ambas y añadimos comprobaciones inferenciales que ninguna de las dos realizó. En lo conceptual, tomamos la *deuda de verificación*, término que la ingeniería de software usa para el código generado por IA sin revisar y que Celik y Al-Hashimi (2026) propusieron recientemente para las colaboraciones de investigación entre humanos e IA, y le damos una medición operativa sobre un corpus de conocimiento real, con la *exposición* como indicador por resultado. Para la política y la gestión, caracterizamos tres regímenes de publicación y enunciamos implicaciones para revistas, comités de premios, sistemas de evaluación de la investigación y para las empresas y universidades que consumirán, auditarán o construirán sobre resultados generados por máquina sin producirlos. A lo largo del texto separamos lo que los datos muestran de lo que inferimos y de lo que recomendamos.

El artículo pertenece a los estudios de innovación y a la ciencia de la ciencia (Fortunato et al., 2018), y no a las matemáticas. No tomamos posición sobre si los teoremas reclamados son verdaderos. Medimos cómo están organizadas, verificadas y publicadas las afirmaciones, ya que esas propiedades acotan cuánta confianza puede depositar en ellas el resto del sistema y a qué costo.

## 2. Antecedentes y trabajos relacionados

### 2.1 Las matemáticas generadas por máquina en 2026

Los acontecimientos estudiados aquí tienen precedentes en el descubrimiento asistido por máquina (Davies et al., 2021; Romera-Paredes et al., 2024; Trinh et al., 2024) y en grandes pruebas formales verificadas por computadora (Gonthier, 2008; Hales et al., 2017). Difieren en escala y en autoría. La Tabla 1 resume la cronología reconstruida a partir de los historiales de commits de los repositorios y de registros de terceros; la Figura 1 coloca las publicaciones de las tres fuentes sobre un mismo eje.

**Tabla 1.** Cronología de las publicaciones, 6 de octubre a 12 de diciembre de 2026 (fechas UTC de los commits de los repositorios salvo indicación).

| Fecha | Actor | Evento |
|---|---|---|
| 6 oct | OpenAI | Se crea `openai/math`; 722 manuscritos en 372 familias (entrega R1) |
| 7 oct | OpenAI | Tres manuscritos retirados por un error de signo; 14 revisados; 13 actualizaciones de citas |
| 26 oct | OpenAI | R2: local smoothing y Kakeya; "The Exponential Time Hypothesis is False" |
| 27 oct | Anthropic | `eth`: "A 2^o(n) Time Algorithm for 3-SAT", artículo de Claude, prueba Lean |
| 20 nov | Alpöge con Claude | Hipótesis de Riemann y GRH para funciones L de Dirichlet: 175,187 archivos Lean, 17.4 M de líneas |
| 21 nov | Rubinstein; Lean FRO y Mathlib Initiative | Verificaciones independientes de kernel aprobadas; certificación conjunta de enunciado y prueba |
| 23 nov | Anthropic | `vp-vnp`: VP ≠ VNP, artículo de Claude, prueba Lean (20:04 UTC) |
| 24 nov | OpenAI | "VP and VNP are different" (01:14 UTC); R3: nueve manuscritos, incl. exponente de multiplicación de matrices 9/4 y programación lineal fuertemente polinomial |
| 25 nov | Sernau (Anthropic) con Claude | Reescritura compacta de la prueba de Riemann: 112,827 líneas (76,149 líneas de código) |
| 30 nov | Anthropic | `lattices`: cuatro artículos con algoritmos cuánticos cuasipolinomiales para retículas |
| 2 dic | Anthropic | `isp-hilbert-spaces`: respuesta negativa al problema del subespacio invariante en ℓ² |
| 4 dic | OpenAI | R4: seis manuscritos sobre 4-esferas exóticas (la conjetura de Poincaré suave en dimensión cuatro es falsa) |
| 7 dic | Alpöge con Claude | Anuncio de abc, Vojta, Bombieri–Lang, Zilber–Pink, ERH; 41 archivos Lean de solo enunciados |
| 12 dic | OpenAI | R5: doce manuscritos, incl. Schanuel, abc, hipótesis de Riemann extendida; cita los enunciados de Alpöge y renuncia a reclamar prioridad |

Fuentes: OpenAI (2026a, 2026b); Anthropic (2026); Lean community (2026); Rubinstein (2026a, 2026b); nasqret (2026).

Dos rasgos de la publicación de OpenAI importan para lo que sigue. El editor describe los manuscritos como "a form of raw research data" (una forma de datos crudos de investigación) y declara que "some of the unformalized results could have issues" (algunos de los resultados no formalizados podrían tener problemas) (OpenAI, 2026b). Y el corpus se cita a sí mismo: los manuscritos remiten a manuscritos anteriores del mismo corpus mediante una clave de cita dedicada (`OAI:<manuscript>`), lo que hace recuperable por máquina la mayor parte de la estructura interna de dependencias. La Sección 3.3 mide cuánto de ella.

### 2.2 La verificación formal como infraestructura de confianza

Una prueba verificada por el kernel de un asistente de pruebas como Lean 4 (de Moura y Ullrich, 2021) establece que un enunciado formal se sigue de los axiomas del sistema por las reglas de su lógica. La garantía es fuerte y estrecha. No dice nada sobre si el enunciado formal significa lo que dice el teorema informal, propiedad que llamamos fidelidad del enunciado, y no dice nada sobre si algún humano entiende por qué el teorema se cumple (Avigad, 2024; Tao, 2025). Los corpus de 2026 hacen visibles ambos límites. Para el manuscrito de Navier–Stokes de OpenAI de octubre, Bastounis, Circelli y Hansen (2026) mostraron que el desarrollo Lean no corresponde a la prueba en lenguaje natural. Una auditoría de terceros de 245 familias formalizadas del mismo corpus encontró 210 consistentes a nivel de enunciado, 5 en las que el "resultado principal" formal es un lema auxiliar, 5 más débiles o parciales, 21 familias etiquetadas como formalizadas sin un titular formalizado y 2 que dependen de grandes definiciones a la medida (borism, 2026). Para las bibliotecas de diciembre de OpenAI, Sutherland (2026) registra replays independientes: el desarrollo de la hipótesis de Riemann extendida (1,081 módulos) pasó la verificación del comparador y los replays de kernel; el desarrollo de abc (1,189 módulos) pasó sus tres retos abc mientras un reto auxiliar falló el comparador; el desarrollo de Schanuel pasó las verificaciones a nivel de exportación mientras los replays de kernel por módulo se quedaron sin memoria. CellCog reportó una repetición de las verificaciones de Riemann por Rubinstein (Rubinstein, 2026c). Todas esas páginas declaran que si los enunciados formales dicen lo que afirman los artículos es una cuestión aparte. Para la prueba de Riemann de Alpöge, los enunciados se anclaron a la biblioteca comunitaria Mathlib (The mathlib Community, 2020), y sobre esa base el Lean FRO y la Mathlib Initiative certificaron que "the statement is correct" (el enunciado es correcto) y "the Lean proof is valid" (la prueba Lean es válida) sobre una exportación inerte de la prueba (Lean community, 2026); siguió una disputa sobre predicados auxiliares vacuos, que Schiller (2026) examinó sin certificar en ningún sentido.

Han surgido tres mecanismos para estrechar la brecha entre verificar una prueba y confiar en ella. Las herramientas de comparación cotejan los enunciados finales de una prueba con un archivo de reto escrito solo contra Mathlib, de modo que la superficie confiable sea lo bastante pequeña para que un lector la inspeccione. Los kernels independientes (nanoda, lean4lean, con-leche y otros) vuelven a verificar los términos de prueba exportados con código escrito por separado de Lean. Y registros como Palomar fijan las versiones de las herramientas y ejecutan la comparación en un entorno aislado. El repositorio de Anthropic ejecuta los tres en integración continua y documenta, proyecto por proyecto, cada desviación entre artículo y prueba (Anthropic, 2026). El catálogo de OpenAI lista configuraciones de comparador para 291 resultados principales pero registra su propio estado de revisión como "unchecked" y su método como "agent" (OpenAI, 2026c). Un conjunto creciente de auditorías examina el corpus de OpenAI. MechAlign revisó 201 resultados principales formalizados en busca de discrepancias entre afirmación y codificación Lean (Shen et al., 2026); una auditoría archivada en Zenodo reporta que el 99.998 por ciento de los archivos Lean del corpus compila mientras solo una fracción pequeña de una muestra de 100 afirmaciones superó sus verificaciones semánticas (mif4x4, 2026); una auditoría publicada el 13 de diciembre de 2026 encuentra que 454 de 456 configuraciones de comparador omiten o desactivan el kernel independiente nanoda y que 227 configuraciones están ausentes del catálogo de formalización (Olivier, 2026); y Eigner, Süli y Hollós (2026) proponen un marco de verificación con humano en el bucle motivado por la misma publicación. Dos lecturas independientes de la instantánea de octubre anticiparon partes de nuestro análisis: Laufer (2026) construyó la red de citas internas de los 722 manuscritos iniciales y observó su autocitación y sus ciclos, y el proyecto openai-math-audit (yuyauchuncn-dot, 2026) observó que los manuscritos más citados carecían de entradas Lean y que la cifra de cobertura del editor admite tres denominadores. Actualizamos ambas a la instantánea de diciembre, añadimos el estado de verificación a cada nodo y cada ruta, ponemos a prueba estadísticamente la observación sobre los concentradores (hubs) y extendemos la comparación a los otros dos regímenes.

### 2.3 Cascadas de citas, propagación de errores y deuda de verificación

Cuatro literaturas enmarcan el análisis.

La primera trata las redes de citas como la huella de los flujos de conocimiento. Garfield (1955) propuso la indexación de citas para seguir las ideas a través de la literatura; Price (1965) mostró que las redes de artículos tienen distribuciones de grado de entrada muy sesgadas, que después modeló como ventaja acumulativa (Price, 1976), el mecanismo que Merton (1968) llamó efecto Mateo; desde entonces la ciencia de la ciencia ha hecho de esas redes su principal objeto empírico (Fortunato et al., 2018). La misma literatura advierte que una cita es una señal débil de uso: Moravcsik y Murugesan (1975) encontraron, leyendo los pasajes que citan, que una proporción grande de las citas son perfunctorias; Simkin y Roychowdhury (2003) estimaron, a partir de erratas que se propagan, que muchos citantes copian referencias sin leer la obra citada; y Bornmann y Daniel (2008) revisan qué miden los conteos de citas. Estos hallazgos atañen a nuestro constructo: una cita interna en el Corpus A es una entrada bibliográfica escrita por una máquina, y la leemos como dependencia tras comprobar, donde las fuentes lo permiten, que el cuerpo del texto usa un enunciado específico del manuscrito citado (Sección 3.3).

La segunda literatura estudia cómo se propagan por la cita los errores y las afirmaciones sin sustento. Greenberg (2009) rastreó una red de 242 artículos alrededor de una afirmación biomédica y mostró cómo el sesgo de cita, la amplificación y la invención convirtieron cuatro artículos de datos primarios, algunos de ellos contradictorios, en un hecho incuestionado. Ioannidis (2005) argumentó que en campos con efectos pequeños y diseños flexibles la mayoría de los hallazgos publicados son falsos, y Nissen et al. (2016) modelaron cómo el sesgo de publicación puede "canonizar" afirmaciones falsas como hechos una vez que se acumulan suficientes citas positivas. La literatura sobre retractaciones mide lo que ocurre cuando se encuentra un error: los artículos biomédicos retractados pierden alrededor de dos tercios de sus citas pero siguen siendo citados (Furman, Jensen y Murray, 2012), y la penalización se extiende a la obra anterior de los autores (Lu et al., 2013; Azoulay, Bonatti y Krieger, 2017), mientras que la mayoría de las retractaciones se remontan a conducta indebida (Fang, Steen y Casadevall, 2012). Nuestra Sección 4.5 describe una cascada de otro tipo: un solo editor que retira un error raíz y sus dos dependientes, y actualiza trece manuscritos citantes, en un día.

La tercera literatura es la deuda técnica. Cunningham (1992) nombró el costo futuro en que se incurre cuando el software se entrega antes de hacerlo sólido. La expresión *deuda de verificación* se usa desde principios de 2026 para el código generado por IA que se produce más rápido de lo que puede revisarse, y Celik y Al-Hashimi (2026) la propusieron para la investigación: trabajo de validación pendiente antes de que una contribución pueda ser confiable, a rastrear en una topología que registre procedencia, dependencias y estado de verificación para que las correcciones se propaguen por las afirmaciones dependientes. Su comentario cita las publicaciones de OpenAI como motivación y propone un marco; no mide nada. Nosotros aportamos la medición: en un corpus donde las dependencias y el estado de verificación son legibles por máquina, la deuda de verificación se vuelve una cantidad.

La cuarta literatura concierne a la economía y la sociología del crédito. La visión de activos complementarios de la innovación (Teece, 1986) predice que cuando la capacidad central (aquí, el modelo de descubrimiento) se mantiene propietaria mientras se liberan los productos, el valor se acumula en quien controla los activos necesarios para usar esos productos; la capacidad de verificación es uno de esos activos. La prioridad y el crédito son la moneda de la investigación (Merton, 1957; Latour y Woolgar, 1979; Dasgupta y David, 1994). Los corpus generados por máquina rompen supuestos de cada una: ningún autor humano reclama prioridad, el editor "defers to the math community completely on matters of credit" (difiere por completo a la comunidad matemática en materia de crédito) (OpenAI, 2026b), y las citas dentro del corpus conectan salidas del mismo sistema.

## 3. Datos y métodos

### 3.1 Corpus e instantáneas

El Corpus A es el repositorio `openai/math` en el commit `0a7d702b` (12 de diciembre de 2026). Clonamos solo el mapa de manuscritos (`CONTENTS.md`), el historial de publicaciones, el catálogo de formalización (`lean/formalization.yaml`), el README de cada manuscrito y las fuentes LaTeX y BibTeX de su directorio `build`; no se ejecutó código alguno del repositorio. La instantánea contiene 779 directorios de manuscritos. De ellos, 747 están enlazados desde el mapa de manuscritos y se tratan como vigentes (el encabezado del mapa dice 748; un identificador está enlazado dos veces); 3 están retirados; 29 son ediciones sustituidas conservadas para el registro tras las revisiones del 7 de octubre. El Corpus B es `anthropics/formal-math` en el commit `6bb031d7` (2 de diciembre de 2026): seis proyectos Lean autocontenidos para los que contamos archivos Lean, líneas y marcadores `sorry`, y registramos autoría, disponibilidad del artículo y canal de verificación a partir del README de cada proyecto. El Corpus C comprende los archivos de Alpöge tal como los documentan verificadores independientes: la prueba del 20 de noviembre (175,187 archivos; 17,374,215 líneas), la reescritura compacta del 25 de noviembre (794 módulos; 112,827 líneas) y el archivo de solo enunciados del 7 de diciembre, que descargamos (41 archivos, 7,424 líneas, cada teorema cerrado con `sorry`) (Rubinstein, 2026a, 2026b; nasqret, 2026). Los hashes completos de los commits, el resumen SHA-256 del archivo de enunciados y la hora de la instantánea (13 de diciembre de 2026, 06:16 UTC) se registran en `data/raw/SNAPSHOT.txt`.

### 3.2 Definiciones formales

*Conjunto de manuscritos y estado.* Sea $D$ el conjunto de los 779 directorios de manuscritos de la instantánea. Cada nombre de directorio (slug) termina en una fecha; la *raíz* $\sigma(d)$ es el slug sin su fecha. Un directorio es *vigente* si el mapa de manuscritos enlaza su PDF; *retirado* si no es vigente y su README contiene la palabra "withdrawn"; *sustituido* en los demás casos. Sea $C \subset D$ el conjunto vigente, $|C| = 747$. El *sucesor* $\pi(d)$ de un directorio es el directorio vigente con la misma raíz y la fecha más reciente, cuando existe; las 29 ediciones sustituidas y los 3 manuscritos retirados carecen de sucesor vigente solo cuando ningún directorio vigente comparte su raíz.

*Relación de cita.* Para cada manuscrito vigente $a$ con un directorio `build`, sea $K(a)$ el conjunto de cadenas que coinciden con la expresión regular `OAI:([A-Za-z0-9.\-]+?)(?=[\s,}\]\)]|$)` en sus archivos `.tex` y `.bib`, una vez eliminados los puntos y guiones finales. El patrón es la propia clave de cita interna del editor. Cada clave $k$ se resuelve a un directorio: $k$ mismo si $k \in D$, y en otro caso el directorio con la misma raíz; en la instantánea ninguna clave dejó de resolverse. El directorio resuelto se reemplaza por su sucesor cuando lo tiene. El par $(a, b)$ es una arista cuando $b$ se resuelve y $\sigma(b) \neq \sigma(a)$; por tanto se descartan las autocitas y las citas entre ediciones del mismo manuscrito. El conjunto de aristas $E$ tiene 598 pares distintos, obtenidos de 617 entradas bibliográficas que llevan una clave interna (los duplicados surgen cuando un manuscrito lista dos ediciones o dos entradas para el mismo destino). Leemos la arista $a \to b$ como "$a$ depende de $b$"; la Sección 3.3 pone a prueba esa lectura.

*Grafo de procedencia, ancestros y descendientes.* $G = (C, E)$ es un grafo dirigido. Los *ancestros* $\mathrm{anc}(a)$ son los manuscritos alcanzables desde $a$ a lo largo de las aristas, excluido $a$ mismo; los *descendientes* $\mathrm{desc}(a)$ se definen dualmente sobre el grafo invertido. El *grado de entrada* $d^-(a)$ es el número de manuscritos vigentes que citan a $a$. Las componentes fuertemente conexas se calculan con el algoritmo de Tarjan; un *ciclo* es una componente de tamaño al menos dos. Como las aristas se fechan por publicación y los manuscritos compañeros se citan entre sí, $G$ no es acíclico.

*Indicadores de formalización.* El indicador de base es $\phi(a) = 1$ cuando el PDF del manuscrito aparece como fuente en el catálogo de formalización, que registra artículos "with a formalized main result" (con un resultado principal formalizado) (199 fuentes; 197 entre los manuscritos vigentes), y $\phi(a) = 0$ en otro caso. En la Sección 5.1 se usan dos indicadores alternativos: $\phi_2(a) = 1$ cuando el mapa de manuscritos enlaza una página de documentación Lean para la familia de $a$; $\phi_3(a) = 1$ cuando al menos un manuscrito de la familia de $a$ tiene $\phi = 1$.

*Exposición.* Para un manuscrito vigente $a$, el número de ancestros no formalizados es $u(a) = \sum_{b \in \mathrm{anc}(a)} (1 - \phi(b))$ y la exposición es

$x(a) = (1 - \phi(a)) \cdot (1 + u(a)).$

Un manuscrito no formalizado sin ancestros no formalizados tiene exposición 1; un manuscrito formalizado tiene exposición 0 por convención. La convención refleja que una prueba verificada por el kernel es autocontenida digan lo que digan sus citas informales. Reportamos $u(a)$ también para los manuscritos formalizados, pues mide cuánto del argumento legible por humanos descansa en material no verificado aun cuando la prueba formal no lo haga.

*Oleadas de publicación.* Los manuscritos se asignan a oleadas por la fecha de su slug: R1 hasta el 7 de octubre; R2 del 26 al 29 de octubre; R3 noviembre; R4 del 1 al 6 de diciembre; R5 del 7 al 12 de diciembre. Un manuscrito vigente ("Tangent flow uniqueness", fechado el 24 de septiembre de 2026 en un formato de slug no estándar) no se asigna y se excluye de las tablas por oleada; se incluye en todas las cifras a nivel de corpus.

*Cobertura en tres unidades.* La cobertura a nivel de manuscrito es $\kappa_M = |C|^{-1} \sum_{a \in C} \phi(a)$. La cobertura a nivel de familia es $\kappa_F = |\mathcal{F}|^{-1} \sum_{F \in \mathcal{F}} \lambda(F)$, donde $\mathcal{F}$ es el conjunto de las 379 familias y $\lambda(F) = 1$ cuando la familia tiene una página de documentación Lean. La unidad del editor es el "top-line result" (resultado principal), para la que reporta 300 de 719 el 7 de octubre y "about 42 percent" (alrededor de 42 por ciento) después; la unidad no es reproducible a partir de la instantánea. Como aproximación reproducible reportamos también $\kappa_3 = |C|^{-1} \sum_{a \in C} \phi_3(a)$, la proporción de manuscritos que pertenecen a una familia con al menos un resultado formal catalogado.

*Concentradores.* Un concentrador es un manuscrito con rango alto ya sea por grado de entrada (los quince más altos se listan en `hubs.csv`) o por número de descendientes (la Figura 5 muestra los diez manuscritos no formalizados con más descendientes). La Sección 5.5 pone a prueba si los concentradores difieren del resto en estado de formalización.

*Tiempos entre laboratorios.* Para las afirmaciones pareadas (ETH, VP ≠ VNP, la hipótesis de Riemann) registramos las marcas de tiempo de los commits en ambos repositorios y las fechas de anuncio público de los archivos de Alpöge.

### 3.3 Auditoría del analizador de citas

La relación de cita vale tanto como su extracción. La auditamos en tres pasos contra las fuentes LaTeX de la instantánea (`src/citation_audit.py`; resultados en `citation_audit.json`, resumidos en la Tabla 2).

*Cobertura de fuentes.* De 747 manuscritos vigentes, 63 (8.4 por ciento, todos de R1) no incluyen fuente LaTeX y aparecen en el grafo solo como destinos. Otros 512 incluyen un envoltorio con el preámbulo, la bibliografía y comandos `\input` cuyos archivos de cuerpo están ausentes del repositorio, de modo que sus citas son observables en la bibliografía y no en el texto. Los 172 restantes incluyen el cuerpo del texto; 168 de las 598 aristas tienen una fuente de ese tipo.

*Precisión.* Extrajimos 30 aristas al azar (semilla 20261213) y leímos las fuentes. En las 30, la clave interna está en una entrada bibliográfica genuina para el manuscrito destino (16 registros `@misc`, 14 entradas `\bibitem`). En 8 de las 30 la fuente incluye su cuerpo; en 7 de esas 8 la entrada se cita en el texto, y las 7 citas apuntan a un teorema, lema o sección específicos del destino (por ejemplo "\cite[Theorem 1.1, §§1.3 and 3]" en el uso que el manuscrito de Riemann hace del manuscrito de multiplicación de matrices). En el caso restante la entrada está en el archivo `.bib` y el cuerpo incluido no la cita. La precisión a nivel de bibliografía es así de 30 de 30; donde el texto puede leerse, las citas son orgánicas en el sentido de Moravcsik y Murugesan (1975) en 7 de 8 casos; para las 430 aristas cuya fuente no incluye el cuerpo, el uso a nivel de cuerpo es una inferencia.

*Exhaustividad (recall).* Buscamos en cada entrada bibliográfica de cada manuscrito vigente enlaces a un preprint del corpus (`github.com/openai/math/blob/main/preprints/`) sin clave interna. Hay 21, todos entre los seis manuscritos de la entrega del 4 de diciembre sobre 4-esferas exóticas (familia 381), que citan a sus compañeros por URL y con las palabras "companion manuscript" (manuscrito compañero). El analizador de base reporta por tanto que ningún manuscrito de R4 cita al corpus, un artefacto. Conservamos el grafo de base como objeto primario, ya que sigue la propia clave del editor, y reportamos cada estadístico afectado bajo el *grafo aumentado* $E^{+}$ (619 aristas) en la Sección 5.2. No se encontró ningún otro patrón omitido.

*Orden temporal.* De las 598 aristas, 346 (57.9 por ciento) unen manuscritos con la misma fecha de slug, 205 (34.3 por ciento) apuntan a un manuscrito con fecha anterior y 47 (7.9 por ciento) apuntan a uno con fecha posterior. Los manuscritos compañeros se escriben juntos y se fechan por publicación, de modo que el grafo no está ordenado en el tiempo; la relación de ancestro registra dependencia lógica y no tiene significado cronológico.

**Tabla 2.** Auditoría del analizador de citas (Corpus A, 747 manuscritos vigentes, 598 aristas).

| Concepto | Valor |
|---|---|
| Manuscritos vigentes sin fuente LaTeX (todos de R1) | 63 (17 citados internamente; 13 formalizados) |
| Manuscritos vigentes solo con bibliografía (cuerpo no incluido) | 512 |
| Manuscritos vigentes con cuerpo del texto incluido | 172 (R1 145; R2 1; R3 8; R4 6; R5 12) |
| Aristas cuya fuente incluye su cuerpo | 168 de 598 |
| Entradas bibliográficas que llevan una clave interna | 617 (598 aristas distintas tras fusionar ediciones y duplicados) |
| Claves que no se resolvieron | 0 |
| Muestra aleatoria de 30 aristas: clave hallada en una entrada bibliográfica para el destino | 30 de 30 (16 `.bib`, 14 `\bibitem`) |
| Muestra: fuentes que incluyen su cuerpo | 8 de 30 |
| Muestra: entrada citada en el cuerpo, dado que el cuerpo está incluido | 7 de 8 (las 7 citan un teorema, lema o sección específicos) |
| Referencias internas sin clave (solo URL) | 21 aristas, 6 manuscritos, todas dentro de la familia 381 (R4) |
| Aristas hacia un destino de la misma fecha / fecha anterior / fecha posterior | 346 / 205 / 47 |

### 3.4 Procedimientos de robustez e inferencia

Todos los análisis de robustez están implementados en `src/robustness.py` con semilla fija 20261213 y leen únicamente las tablas publicadas.

*Denominadores alternativos.* La exposición y su distribución se recalculan con $\phi_2$ (la familia tiene una página de documentación Lean) y $\phi_3$ (la familia tiene al menos un manuscrito catalogado) como sustitutos de $\phi$.

*Ciclos.* Los miembros de una misma componente fuertemente conexa son ancestros mutuos y por tanto cuentan para la exposición de los demás. Recalculamos la exposición sobre la condensación de $G$: para cada manuscrito los ancestros se restringen a los manuscritos fuera de su propia componente. Esto elimina la contribución de los manuscritos compañeros que se citan entre sí.

*Modelos nulos.* Preguntamos si el estado de formalización está colocado al azar respecto de la estructura de dependencias. Se observan tres estadísticos: $S_1$, la exposición media sobre los 747 manuscritos (1.651); $S_2$, el número de manuscritos no formalizados con al menos un ancestro no formalizado (227); $S_3$, el número de manuscritos formalizados con al menos un ancestro no formalizado (61). Bajo el *nulo sin restricción* las 197 etiquetas de formalización se permutan entre los 747 manuscritos. Bajo el *nulo dentro de oleada* se permutan dentro de cada oleada de publicación, lo que conserva los conteos por oleada de la Tabla 4 y pregunta si, dado cuánto de cada oleada está formalizado, los manuscritos formalizados son los que tienen menos ancestros no formalizados. Cada nulo usa 10,000 extracciones. El valor p bilateral es $(1 + \#\{b : |S^{(b)} - \bar S| \geq |S_{obs} - \bar S|\}) / 10001$, con $\bar S$ la media nula; reportamos también la desviación estándar nula y $z = (S_{obs} - \bar S)/\mathrm{sd}$ como tamaño de efecto estandarizado.

*Incertidumbre de los estadísticos por oleada.* Para cada oleada, el número medio de ancestros recibe un intervalo bootstrap percentil a partir de 10,000 remuestreos de los manuscritos de la oleada; las proporciones reciben intervalos de Wilson al 95 por ciento. Las oleadas R2 a R5 contienen 2, 9, 6 y 12 manuscritos, de modo que sus intervalos son amplios y se reportan como tales.

*Concentradores y formalización.* Calculamos correlaciones de rangos de Spearman entre el estado de formalización y el grado de entrada, y entre el estado de formalización y el número de descendientes, para todo el corpus y dentro de R1; una prueba de Mann–Whitney del grado de entrada entre manuscritos formalizados y no formalizados; pruebas exactas de Fisher sobre tablas 2 × 2 que cruzan la formalización con la pertenencia a un conjunto de concentradores (grado de entrada al menos 5, los quince grados de entrada más altos, citado al menos una vez, al menos 10 descendientes), en total y dentro de R1; y una regresión logística de $\phi$ sobre $\log(1 + d^-)$, un indicador de publicación en R2 a R5 y el $\log$ del tamaño de la familia, ajustada por Newton–Raphson con errores estándar de Wald y una prueba de razón de verosimilitudes contra el modelo de solo intercepto. Una segunda especificación reemplaza el grado de entrada por el número de descendientes, y una tercera se ajusta solo dentro de R1, donde el indicador de oleada es constante.

*Software.* El análisis sintáctico usa la biblioteca estándar de Python; los análisis de robustez usan numpy 2.4 y scipy 1.17; las figuras usan matplotlib. El script de robustez comprueba que reproduce la distribución de exposición del resumen publicado antes de ejecutar cualquier análisis.

## 4. Resultados

### 4.1 La cobertura depende de la unidad de análisis (PI1)

La Tabla 3 da los conteos principales del Corpus A. La proporción de resultados con un enunciado principal verificado por máquina es 26.4 por ciento cuando se cuentan manuscritos y 66.5 por ciento cuando se cuentan familias; la unidad propia del editor da alrededor de 42 por ciento, y nuestra aproximación reproducible, la proporción de manuscritos en una familia con al menos un resultado formal catalogado, da 41.2 por ciento (308 de 747). Las cuatro son correctas; responden preguntas distintas, como la auditoría de octubre señaló primero con las cifras de entonces (yuyauchuncn-dot, 2026). La cifra por familia es la más generosa por dos razones. Una familia con ocho manuscritos cuenta como cubierta si uno de ellos tiene un resultado principal formal: 313 manuscritos vigentes están en una familia cubierta sin tener formalización propia. Y 108 de las 252 familias cubiertas tienen una página de documentación Lean sin ningún manuscrito catalogado, de modo que la página documenta resultados parciales. Para un lector que pregunta "¿puedo confiar en este manuscrito?", la cifra por manuscrito es la pertinente, y dice que aproximadamente tres de cada cuatro manuscritos del corpus no llevan prueba formal de su afirmación principal.

**Tabla 3.** El Corpus A en la instantánea del 12 de diciembre de 2026.

| Cantidad | Valor |
|---|---|
| Directorios de manuscritos (vigentes / retirados / sustituidos) | 779 (747 / 3 / 29) |
| Familias de resultados (identificadores hasta 384; cinco ausentes) | 379 |
| Manuscritos con resultado principal formalizado | 197 (26.4 %) |
| Familias con página de documentación Lean | 252 (66.5 %) |
| De ellas sin ningún manuscrito catalogado | 108 |
| Manuscritos en una familia con al menos un manuscrito catalogado | 308 (41.2 %) |
| Declaraciones de resultado principal formalizado en el catálogo | 291 |
| Cobertura declarada por el editor de "resultados principales" | alrededor de 42 % |
| Aristas de cita interna entre manuscritos vigentes | 598 (619 con las citas de solo URL) |
| Manuscritos que citan al menos un manuscrito del corpus | 345 (46.2 %) |
| Manuscritos citados por al menos un manuscrito del corpus | 345 (46.2 %); 402 nunca citados; grado de entrada máximo 15 |
| Aristas que cruzan fronteras de familia | 174 (29.1 %) |
| Ciclos de citas (componentes fuertemente conexas de tamaño ≥ 2) | 59, la mayor de tamaño 7, 152 manuscritos; 15 abarcan dos o más familias; 16 mezclan miembros formalizados y no formalizados |
| Número máximo de dependencias transitivas de un manuscrito | 33 |

La cobertura también varía entre oleadas de publicación (Figura 3; Tabla 4). La gran entrega de octubre está formalizada al 24.1 por ciento (intervalo de Wilson al 95 por ciento de 21.1 a 27.4). Las pequeñas entregas de noviembre y diciembre que llevan las afirmaciones más famosas están formalizadas al 100 por ciento a nivel de manuscrito, con la excepción de la familia de 4-esferas exóticas del 4 de diciembre, donde uno de seis manuscritos tiene un resultado principal catalogado. Con 2, 9, 6 y 12 manuscritos, las oleadas posteriores son un puñado de decisiones editoriales, y sus intervalos así lo dicen. El patrón es consistente con un editor que, tras los retiros de octubre, adjuntó pruebas formales a los resultados con más probabilidad de ser escrutados; los datos no pueden distinguir esa lectura de un cambio en los tipos de problemas intentados.

**Tabla 4.** Oleadas de publicación del Corpus A (grafo de base). Intervalos: Wilson al 95 por ciento para proporciones; bootstrap percentil al 95 por ciento (10,000 remuestreos) para medias.

| Oleada (fechas) | Manuscritos | Familias | Formalizados (intervalo 95 %) | Proporción que cita al corpus | Dependencias transitivas medias (intervalo 95 %) | Proporción con una dependencia no formalizada (intervalo 95 %) |
|---|---|---|---|---|---|---|
| R1 (6 a 7 oct) | 717 | 371 | 173, 24.1 % (21.1 a 27.4) | 45.2 % | 1.27 (1.10 a 1.45) | 37.2 % (33.8 a 40.8) |
| R2 (26 a 29 oct) | 2 | 2 | 2, 100 % (34.2 a 100) | 100 % | 5.5 (5.0 a 6.0) | 100 % (34.2 a 100) |
| R3 (23 a 24 nov) | 9 | 2 | 9, 100 % (70.1 a 100) | 77.8 % | 14.8 (8.4 a 19.0) | 77.8 % (45.3 a 93.7) |
| R4 (4 dic)\* | 6 | 1 | 1, 16.7 % (3.0 a 56.4) | 0 % | 0.0 | 0 % (0 a 39.0) |
| R5 (12 dic) | 12 | 3 | 12, 100 % (75.7 a 100) | 100 % | 27.4 (25.8 a 28.8) | 100 % (75.7 a 100) |

\* Analizador de base. Con las citas de solo URL de la Sección 3.3 añadidas, R4 tiene 100 % citando al corpus, una media de 5.0 dependencias y 100 % con una dependencia no formalizada (Tabla 8). Un manuscrito vigente con fecha de slug no estándar no está asignado a ninguna oleada.

### 4.2 El corpus se construye sobre sí mismo (PI2)

Casi la mitad de los manuscritos vigentes citan otro manuscrito del corpus (Laufer, 2026, encontró lo mismo para la entrega de octubre), y 174 de las 598 aristas internas cruzan fronteras de familia, de modo que las dependencias no se confinan a artículos compañeros escritos juntos. Las citas recibidas están concentradas: 402 manuscritos nunca son citados internamente, 217 son citados una vez y un puñado hasta quince veces. El manuscrito más citado, "Log abundance in characteristic zero" (familia 34), no tiene prueba formal. Entre los manuscritos que citan al corpus, el número medio de ancestros es 4.0 (intervalo bootstrap al 95 por ciento de 3.4 a 4.7).

El patrón longitudinal es el crecimiento de la autodependencia (Figura 3, panel derecho). Un manuscrito de la entrega de octubre descansa en promedio en 1.3 manuscritos previos del corpus; uno de la entrega de noviembre, en 14.8; uno de la entrega del 12 de diciembre, en 27.4, con un intervalo bootstrap de 25.8 a 28.8 que no se superpone con el de ninguna oleada anterior. Los resultados de diciembre se obtuvieron con una herramienta, la "geometría aritmética de tensores", que el mismo sistema construyó en noviembre para el exponente de multiplicación de matrices y luego extendió a problemas de trascendencia y diofánticos (OpenAI, 2026a). La Figura 4 muestra las dependencias transitivas de las tres afirmaciones de diciembre más conocidas: 32 manuscritos enlazados por 92 citas internas, de septiembre a diciembre. La prueba reclamada de la hipótesis de Riemann extendida cita, directamente o a través de intermediarios, 29 manuscritos previos del corpus (13 de octubre, 1 de finales de octubre, 7 de noviembre, 8 de diciembre); el manuscrito de abc, 29; la conjetura de Schanuel, 27; el manuscrito de Zilber–Pink efectivo, 33 (Tabla 5).

**Tabla 5.** Resultados principales y su procedencia dentro del Corpus A.

| Resultado (edición) | Resultado principal en Lean | Dependencias transitivas | De ellas sin formalizar |
|---|---|---|---|
| Hipótesis de Riemann extendida para funciones zeta de Dedekind (11 dic) | sí | 29 | 4 |
| La conjetura abc (11 dic) | sí | 29 | 3 |
| Conjetura de Schanuel (11 dic) | sí | 27 | 3 |
| Conjetura de Mumford–Tate para variedades abelianas (11 dic) | sí\* | 27 | 3 |
| Zilber–Pink efectivo para variedades de Shimura mixtas (11 dic) | sí | 33 | 8 |
| El exponente de multiplicación de matrices es 9/4 (24 nov) | sí | 19 | 3 |
| Cotas inferiores de circuitos para el permanente; VP ≠ VNP (24 nov) | sí | 19 | 3 |
| Programación lineal fuertemente polinomial (24 nov) | sí (datos racionales; el teorema con datos reales y los corolarios de teoría de juegos no están formalizados) | 0 | 0 |
| La Hipótesis del Tiempo Exponencial es falsa (25 oct) | sí (una cota de conteo más débil; el corolario ETH y el Teorema D.1 son informales) | 5 | 1 |
| Local smoothing para la ecuación de onda euclidiana (25 oct) | sí | 6 | 6 |
| 4-esferas exóticas detectadas por homología de Khovanov (4 dic) | no (familia: 1 de 6 manuscritos; tres objetivos de comparador) | 0 (5 con las citas de solo URL) | 0 (5) |
| La hipótesis quasi-Riemann (5 oct) | no (familia cubierta) | 0 | 0 |

\* El catálogo lista el manuscrito como fuente, mientras la documentación Lean de la familia declara que la conjetura de Mumford–Tate en sí no está entre los enunciados del comparador.

Los ancestros no formalizados del manuscrito de Riemann son "Integer multiplication below n log n", "A cubic lower bound for border determinantal complexity of the permanent", "Constant-factor hardness of uniform sparsest cut" y "The quasi-Riemann hypothesis". Cada uno es un resultado de la entrega de octubre cuya familia está cubierta a nivel de familia pero cuyo teorema principal propio no tiene prueba formal catalogada. Como el desarrollo de Riemann está verificado por el kernel, esas citas no debilitan la prueba formal; sí significan que el argumento legible por humanos de 145 páginas cita cuatro resultados generados por máquina que ninguna máquina ha verificado y ningún humano ha arbitrado.

La presencia de ciencias de la computación teórica entre los ancestros de una prueba de teoría de números pasa por el concentrador central del corpus. "Arithmetic tensor geometry" (11 de diciembre; 104 páginas) tiene 11 dependientes transitivos, entre ellos todos los titulares de teoría de números del 12 de diciembre, y 20 ancestros propios, 17 de ellos resultados sobre tensores, circuitos, transformadas de Fourier, Unique Games y multiplicación de enteros publicados en octubre y noviembre. Sus secciones 9 a 15 obtienen las cotas "planas" clave verificando cómputos no deterministas acotados mediante trazas de memoria ordenadas, redes de ordenamiento y un programa "controlador" aplicado a sí mismo "as in Kleene's recursion theorem" (como en el teorema de recursión de Kleene), un argumento diagonal importado del artículo de tensores de noviembre (OpenAI, 2026d). El teórico de la complejidad Ryan O'Donnell llamó la atención pública sobre esto el 12 de diciembre, señalando que las afirmaciones de trascendencia, abc, Riemann, Schanuel y Vojta descansan todas en verificación Cook–Levin cuasilineal combinada con autosimulación (O'Donnell, 2026). De ahí siguen dos consecuencias para la deuda de verificación. Arbitrar el argumento informal exige pericia que abarque complejidad computacional y teoría de números, lo que reduce el conjunto de lectores calificados. Y aunque la biblioteca Lean contiene módulos llamados Compiler, Tensor y TensorRate bajo su directorio Transcendence, consistentes con la ruta informal, una verificación por comparador del enunciado final no establece que la prueba formal siga esa ruta en absoluto.

### 4.3 Exposición y concentradores

La Figura 2 da la distribución de la exposición. De 747 manuscritos vigentes, 197 tienen exposición 0 (formalizados), 323 tienen exposición 1 (no formalizados, sin dependencia no formalizada) y 227 tienen exposición 2 o más. Dicho de otro modo, el 41.3 por ciento de los 550 manuscritos no formalizados descansa en al menos otro manuscrito no formalizado del mismo corpus generado por máquina, y la exposición máxima es 21. La exposición media entre los manuscritos no formalizados es 2.24. Otros 61 manuscritos formalizados citan ancestros no formalizados en su texto informal.

La exposición se concentra alrededor de unos pocos concentradores de octubre (Figura 5). Seis manuscritos de tres familias sobre programas de modelos minimales de Kähler y subaditividad de Iitaka (familias 33, 34 y 36) tienen cada uno entre 25 y 27 dependientes transitivos, y ninguno de los seis está formalizado. Las mismas familias estuvieron entre las revisadas el 7 de octubre después de que el editor encontrara necesarias reparaciones de prueba (OpenAI, 2026a). Dos resultados de octubre de ciencias de la computación teórica, "Constant-factor hardness of uniform sparsest cut" e "Integer multiplication below n log n", sostienen cada uno 21 manuscritos posteriores y están en la ruta de dependencia de los manuscritos de Riemann, abc y Schanuel. En el lenguaje de la ingeniería de software, son los módulos con mayor entrada ponderada por deuda: los lugares donde un error se propagaría más lejos.

Estos hechos describen la entrega de octubre y los concentradores específicos nombrados. No se generalizan a una regla según la cual el corpus formaliza sus concentradores con menor frecuencia. La Sección 5.5 muestra que, a lo largo de todas las oleadas, el grado de entrada y el estado de formalización no están correlacionados, y que los manuscritos con diez o más descendientes están formalizados con mayor frecuencia que el resto, ya que los manuscritos de tensores de noviembre que anclan los resultados de diciembre están todos formalizados. La lectura de octubre de yuyauchuncn-dot (2026), según la cual los manuscritos más citados carecían de entradas Lean, se cumple para los concentradores de octubre y no se cumple para el corpus en su conjunto.

### 4.4 Dos casos de propagación de confianza más allá del corpus

El grafo de procedencia se detiene en la frontera del corpus. Dos casos muestran que resultados de máquina no verificados ya la han cruzado hacia preprints de autoría humana, en ambas direcciones de la confianza.

*Familia 142: factorización determinista sobre cuerpos primos.* El manuscrito "Deterministic polynomial factorization over prime fields" (4 de octubre, familia 142, entrega R1) reclama un algoritmo determinista incondicional que factoriza por completo cualquier polinomio sobre $\mathbb{F}_p$ en tiempo polinomial, con exponente $10^{12}$, y declara que su insumo analítico es una región libre de ceros uniforme para funciones L de Hecke probada en un manuscrito compañero de la misma entrega, "Primitive roots for every admissible integer base" (familia 29). En nuestros datos el manuscrito no tiene resultado formal catalogado, su familia no tiene página de documentación Lean y su exposición es 6: sus cinco ancestros están todos sin formalizar (el manuscrito de la familia 29, a su vez de exposición 5; tres manuscritos de la familia 11 sobre predecesores primos; y "The quasi-Riemann hypothesis", cuya familia está cubierta mientras el teorema principal propio del manuscrito no está catalogado). Ningún manuscrito del corpus lo cita (grado de entrada 0, cero descendientes). Fuera del corpus, dos preprints de autoría humana lo citan con una declaración explícita de confianza: Imran (2026) señala que la afirmación y su compañera no han sido revisadas por pares y que su artículo no depende de ninguna de las dos, y Spaenlehauer (2026) registra que la afirmación no ha sido revisada ni validada por la comunidad y que no hay disponible ninguna formalización de su prueba. Ambas declaraciones se parafrasean a partir de una lectura de los dos preprints; se omiten las comillas. Una afirmación que cerraría un problema abierto desde el trabajo de Berlekamp de 1967 ha pasado así diez semanas en el corpus con exposición 6, sin prueba formal, sin descendientes y con dos citas humanas que tratan la ausencia de una formalización como el criterio operativo.

*Teorema D.1 del manuscrito de ETH.* "The Exponential Time Hypothesis is False" (25 de octubre, familia 378, entrega R2) tiene un resultado principal formal catalogado, que cubre una cota de conteo más débil; su Apéndice D enuncia el Teorema D.1, un algoritmo de contracción para redes tensoriales booleanas, que no está entre los enunciados del comparador de la documentación Lean de la familia. Dentro del corpus el manuscrito tiene grado de entrada 4 y 19 descendientes: 7 de los 9 manuscritos de noviembre y los 12 manuscritos de diciembre, incluidos todos los titulares de la Tabla 5. Fuera del corpus, una línea de criptoanálisis humano descansa en el Teorema D.1: Akshima et al. (2026) prueban un algoritmo de tiempo subexponencial para el logaritmo discreto en curvas elípticas sobre cuerpos primos condicionado a él, declaran que el resultado es asintótico, condicional y galáctico, y no dan ninguna mejora para las curvas en uso desplegado; Shunia (2026) usa el mismo teorema para una cota de factorización determinista. Aquí la prueba formal del resultado principal del manuscrito no confiere verificación alguna al teorema que otros usan: la confianza se propaga a lo largo del enunciado informal y rodea al verificado por el kernel. Los dos casos son pocos en número y grandes en lo que está en juego, y motivan el estudio de difusión propuesto en la Sección 7.5.

### 4.5 Corrección de errores: la cascada del 7 de octubre

La única falla documentada hasta ahora es instructiva. El 7 de octubre, un día después de la entrega inicial, el editor encontró que un error de signo en "Algebraicity of Weil classes on split abelian eightfolds" invalidaba un argumento usado por dos manuscritos dependientes, y retiró los tres; otros catorce manuscritos recibieron reparaciones de prueba o enunciados corregidos, y trece más se actualizaron para citar las ediciones revisadas (OpenAI, 2026a). Ninguno de los tres manuscritos retirados tenía formalización Lean. En la instantánea, ningún manuscrito vigente cita a uno retirado, y los 29 directorios sustituidos siguen accesibles. La cascada funcionó, pues, como una retractación consciente de las dependencias: un error raíz, sus dos descendientes y un anillo de actualizaciones de citas, completados en un día. También muestra el mecanismo que la exposición mide. Si el manuscrito de las clases de Weil hubiera sido tan central como el concentrador no formalizado del que más dependen otros en la Sección 4.3, la cascada habría tocado 27 manuscritos, 3.6 por ciento del corpus vigente.

### 4.6 Tres regímenes de publicación (PI3)

La Tabla 6 compara las tres fuentes como regímenes para establecer confianza.

**Tabla 6.** Regímenes de publicación comparados.

| Dimensión | OpenAI `openai/math` | Anthropic `formal-math` | Alpöge con Claude |
|---|---|---|---|
| Unidad de publicación | Manuscrito informal (PDF + LaTeX), agrupado en familias | Proyecto Lean con división Challenge/Solution y un artículo | Archivo Lean; después solo enunciados |
| Volumen (instantánea) | 747 manuscritos, 379 familias | 6 proyectos (4 de "Claude", 2 que formalizan preprints humanos) | 5 teoremas (RH, GRH); 41 enunciados |
| Cobertura formal de las afirmaciones principales | 26 % de manuscritos; 100 % en R3 y R5 | 100 % por construcción (la CI falla con `sorry`) | 100 % (prueba) / 0 % (enunciados del 7 dic) |
| Anclaje de enunciados | Archivos de reto de comparador, en parte de la biblioteca Formal Conjectures | Archivos Challenge solo con Mathlib; DEVIATIONS.md y PaperIndex.lean | `RiemannHypothesis` de Mathlib |
| Reverificación independiente | Editor: "unchecked"; terceros, parcial | CI con comparador y nanoda; registro Palomar (excepto `lattices`) | Replays de Rubinstein y Sutherland; certificación del Lean FRO y Mathlib; repositorio comunitario |
| Argumento legible por humanos | Sí (manuscritos de hasta 145 páginas) | Sí (artículos de Claude; el argumento del ISP fue leído por investigadores de Anthropic) | No al publicarse; guías de terceros de 265 y 61 páginas |
| Autoría | "OpenAI" | "Claude (Anthropic)" | Humano con Claude |
| Manejo de errores observado | 3 retiros, 14 reparaciones en un día; archivo de historial público | Ninguno documentado | Tres versiones del archivo; disputa sobre predicados vacuos |
| Tamaño de la huella Lean | Biblioteca única, 291 resultados principales | 3,753 (ISP) a 894,633 (lattices) líneas por proyecto | 17.4 M de líneas, reescritas a 112,827 |

Un cuarto régimen queda fuera de nuestros datos y merece mención. Entre el 2 y el 4 de diciembre de 2026 Google DeepMind publicó, sin artículo acompañante, formalizaciones Lean de unos 25,000 artículos de autoría humana generadas por sus propios modelos, construidas sobre una biblioteca compartida en la que los resultados que requerirían teoría faltante se enuncian como axiomas etiquetados llamados megateoremas; su README declara que las formalizaciones se generaron de forma autónoma y que se esperan errores en los enunciados (Google DeepMind, 2026b). Ese régimen formaliza la literatura humana con máquinas; los tres regímenes estudiados aquí generan afirmaciones nuevas con máquinas. Ambos plantean la misma pregunta de fidelidad del enunciado, y la auditoría del 13 de diciembre ya trata juntos los dos corpus más grandes (Olivier, 2026). Los regímenes también están conectados. El artículo de Anthropic sobre el subespacio invariante acredita la idea de su construcción a un manuscrito de OpenAI generado por máquina del 27 de septiembre de 2026 que su modelo encontró a través de una revisión humana del corpus de OpenAI (Anthropic, 2026), de modo que el Corpus B ya construye sobre el Corpus A a través de las fronteras de los laboratorios; a los dos días de esa publicación un teórico de operadores publicó una exposición autocontenida de 48 páginas (Badea, 2026). Los regímenes intercambian cosas distintas. El régimen informal primero maximiza el volumen y la legibilidad humana a costa de una deuda de verificación que hemos medido. El régimen formal primero produce pocos resultados, cada uno con una superficie confiable pequeña y una lista documentada de desviaciones entre artículo y prueba, que es la forma más auditable que observamos; su punto más débil es el proyecto `lattices`, publicado sin envío al registro y con 385 marcadores `sorry` en archivos de enunciados. El régimen solo formal produce un teorema certificado sin argumento que un humano pueda leer, y en cuestión de días apareció a su alrededor un mercado de guías, tableros y reescrituras compactas de terceros; la publicación de solo enunciados del 7 de diciembre invierte el régimen, ofreciendo afirmaciones sin pruebas.

### 4.7 Tiempos entre laboratorios

Los dos laboratorios publicaron los mismos resultados con horas de diferencia. La refutación de Anthropic de la Hipótesis del Tiempo Exponencial siguió a la de OpenAI por aproximadamente un día (27 contra 26 de octubre). El commit de VP ≠ VNP de Anthropic entró a las 20:04 UTC del 23 de noviembre; el de OpenAI a las 01:14 UTC del 24 de noviembre, el mismo día calendario en hora de Estados Unidos. En la hipótesis de Riemann el orden se invirtió: el archivo de Alpöge apareció el 20 de noviembre, y el manuscrito de OpenAI veintidós días después, con una sección que cita los enunciados de Alpöge y "makes no claims of priority, insofar as this notion is applicable" (no reclama prioridad, en la medida en que esa noción sea aplicable) (OpenAI, 2026a). Ambos laboratorios reportan además fechas internas de descubrimiento anteriores a sus commits: las dos refutaciones de la Hipótesis del Tiempo Exponencial fechan la idea central el 16 de octubre según los artículos, y el archivo de historial de OpenAI fecha su resultado VP ≠ VNP el 6 de noviembre (OpenAI, 2026a). Esas fechas son autorreportadas e inverificables; los commits son las únicas marcas de tiempo públicas. No sabemos si la casi simultaneidad refleja listas de problemas compartidas, literatura compartida u observación mutua; las tres son compatibles con los datos. La observación mutua tiene al menos apoyo anecdótico: Terence Tao ha relatado, citando contactos en OpenAI según lo recogió la prensa, que un rumor de que Anthropic se acercaba a un problema del Premio del Milenio desencadenó una gran reasignación de cómputo en OpenAI en septiembre (Tao, 2026); tratamos ese relato como secundario. Lo que los datos sí muestran es que la prioridad, la moneda más antigua de la ciencia (Merton, 1957), está siendo dejada de lado por un editor y reclamada solo implícitamente, mediante marcas de tiempo, por el otro.

## 5. Robustez y sensibilidad

### 5.1 Denominadores alternativos

La Tabla 7 recalcula la cobertura y la exposición bajo los tres indicadores de formalización de la Sección 3.2. El cuadro cualitativo sobrevive a cada elección. Bajo el indicador más generoso, la documentación Lean a nivel de familia ($\phi_2$), 510 manuscritos (68.3 por ciento) cuentan como verificados, y aun así 103 manuscritos tienen exposición 2 o más, con un máximo de 16. Bajo el indicador intermedio ($\phi_3$), que coincide con el "about 42 percent" del editor, 184 manuscritos tienen exposición 2 o más. La exposición media entre los manuscritos no verificados es casi invariante (2.20 a 2.26) entre las tres definiciones: el denominador cambia cuántos manuscritos cargan deuda y deja casi sin cambio qué tan profunda es la deuda para los que la cargan. El número de manuscritos verificados que citan ancestros no verificados baja de 61 a 41 y a 16 conforme la definición se relaja.

**Tabla 7.** Cobertura y exposición bajo tres indicadores de formalización (747 manuscritos vigentes).

| Indicador de "verificado" | Verificados, n (proporción) | Exposición 0 / 1 / ≥ 2 | Exposición máx. | Exposición media entre no verificados | No verificados que descansan en un ancestro no verificado | Verificados que citan un ancestro no verificado |
|---|---|---|---|---|---|---|
| $\phi$: resultado principal catalogado (base) | 197 (26.4 %) | 197 / 323 / 227 | 21 | 2.24 | 227 | 61 |
| $\phi_3$: la familia tiene un manuscrito catalogado | 308 (41.2 %) | 308 / 255 / 184 | 20 | 2.26 | 184 | 41 |
| $\phi_2$: la familia tiene una página de documentación Lean | 510 (68.3 %) | 510 / 134 / 103 | 16 | 2.20 | 103 | 16 |

### 5.2 Ciclos de citas y las citas de solo URL

La Tabla 8 reporta dos comprobaciones de sensibilidad sobre el grafo mismo. Colapsar las 59 componentes fuertemente conexas (152 manuscritos) cambia la exposición de 82 manuscritos. El número con exposición 2 o más baja de 227 a 177, la exposición media entre los manuscritos no formalizados de 2.24 a 1.96, y el número de manuscritos formalizados que citan ancestros no formalizados de 61 a 46; el máximo se mantiene en 21. Alrededor de una quinta parte de la exposición contada en la base proviene por tanto de manuscritos compañeros que se citan entre sí, y el resto de cadenas que corren a través de entregas y familias. Añadir las 21 citas de solo URL halladas por la auditoría mueve cinco manuscritos de R4 de exposición 1 a exposición 5, eleva el conteo con exposición 2 o más a 232 y deja sin cambio todos los demás estadísticos de la Tabla 3 (el conteo entre familias se mantiene en 174, ya que las aristas nuevas están todas dentro de la familia 381). La fila de la Tabla 5 para el manuscrito de 4-esferas exóticas se corrige en consecuencia.

**Tabla 8.** Sensibilidad de la exposición a los ciclos de citas y a la exhaustividad del analizador.

| Variante | Aristas | Manuscritos cuya exposición cambia | Exposición 1 | Exposición ≥ 2 | Máx. | Exposición media entre no formalizados | Formalizados que citan un ancestro no formalizado |
|---|---|---|---|---|---|---|---|
| Grafo de base | 598 | 0 | 323 | 227 | 21 | 2.24 | 61 |
| Componentes fuertemente conexas colapsadas | 598 | 82 | 373 | 177 | 21 | 1.96 | 46 |
| Citas de solo URL añadidas (grafo aumentado) | 619 | 5 (todos de R4) | 318 | 232 | 21 | 2.28 | 61 |

### 5.3 Modelos nulos para la colocación de la formalización

La Tabla 9 reporta las pruebas de permutación. Bajo el nulo sin restricción, en el que las 197 etiquetas de formalización se dispersan al azar sobre el corpus, la exposición media observada (1.651) es indistinguible del azar (media nula 1.742, DE 0.084, z = −1.09, p = 0.28), y lo mismo ocurre con el conteo de manuscritos no formalizados que descansan en ancestros no formalizados (227 contra 223.4, p = 0.63). Un estadístico sí difiere: los manuscritos formalizados citan ancestros no formalizados con menor frecuencia que el azar (61 contra 80.0, DE 6.5, z = −2.94, p = 0.0035). En este nulo se mezclan dos patrones opuestos. Las oleadas tardías, que llevan las cadenas de dependencia más profundas, están completamente formalizadas, lo que baja la exposición respecto del azar; y dentro de las oleadas, como muestra el segundo nulo, los manuscritos no formalizados se asientan sobre cadenas no formalizadas más profundas que el azar, lo que la sube.

El nulo dentro de oleada aísla el segundo patrón al conservar los conteos de formalización por oleada. La exposición media observada es entonces 15 por ciento mayor que la esperada (1.651 contra 1.438, DE 0.049, z = 4.34, p = 0.0001), y los manuscritos formalizados citan ancestros no formalizados con mucha menor frecuencia que la esperada (61 contra 90.2, DE 6.1, z = −4.76, p = 0.0001); el conteo de manuscritos no formalizados que descansan en ancestros no formalizados es mayor que el esperado sin alcanzar significación convencional (227 contra 217.2, z = 1.44, p = 0.16). Leemos esto como agrupamiento del estado de verificación a lo largo de las cadenas de dependencia: dentro de una entrega, los manuscritos sin prueba formal tienden a descansar en otros sin ella, y los manuscritos con prueba formal en otros con ella. Las decisiones de catálogo se toman por familia y por objetivo de comparador, y el 71 por ciento de las citas internas permanece dentro de una familia, de modo que las decisiones a nivel de familia son un mecanismo suficiente; no hemos puesto a prueba alternativas. La deuda está así más concentrada de lo que sugiere su recuento: pagarla a lo largo de las cadenas eliminaría una exposición mayor que pagarla al azar.

**Tabla 9.** Pruebas de permutación sobre la colocación del estado de formalización (10,000 extracciones cada una; semilla 20261213).

| Estadístico | Modelo nulo | Observado | Media nula (DE) | Percentiles 2.5 a 97.5 del nulo | z | p (bilateral) |
|---|---|---|---|---|---|---|
| $S_1$ exposición media, todos los manuscritos | sin restricción | 1.651 | 1.742 (0.084) | 1.582 a 1.909 | −1.09 | 0.28 |
| $S_1$ exposición media, todos los manuscritos | dentro de oleada | 1.651 | 1.438 (0.049) | 1.344 a 1.533 | 4.34 | 0.0001 |
| $S_2$ no formalizados que descansan en un ancestro no formalizado | sin restricción | 227 | 223.4 (7.1) | 210 a 237 | 0.50 | 0.63 |
| $S_2$ no formalizados que descansan en un ancestro no formalizado | dentro de oleada | 227 | 217.2 (6.8) | 204 a 230 | 1.44 | 0.16 |
| $S_3$ formalizados que citan un ancestro no formalizado | sin restricción | 61 | 80.0 (6.5) | 67 a 92 | −2.94 | 0.0035 |
| $S_3$ formalizados que citan un ancestro no formalizado | dentro de oleada | 61 | 90.2 (6.1) | 78 a 102 | −4.76 | 0.0001 |

### 5.4 Incertidumbre de los estadísticos por oleada

Los intervalos de la Tabla 4 muestran qué afirmaciones a nivel de oleada están sustentadas. El aumento de las dependencias medias de R1 (1.27; 1.10 a 1.45) a R5 (27.4; 25.8 a 28.8) descansa en intervalos que no se superponen; la cifra de R3 (14.8; 8.4 a 19.0) es imprecisa, ya que los nueve manuscritos de noviembre se dividen en un grupo de tensores con 19 ancestros cada uno y tres manuscritos sin ninguno. Las proporciones de formalización de R2, R3 y R5 son 100 por ciento con cotas inferiores de 34, 70 y 76 por ciento; la proporción de R4 de 16.7 por ciento tiene un intervalo de 3 a 56 por ciento; las cifras de R1 son precisas hasta unos tres puntos porcentuales. Las comparaciones de octubre con diciembre están por tanto sustentadas; las afirmaciones sobre cualquier oleada posterior individual describen entre 2 y 12 manuscritos y no son estimaciones de una tasa.

### 5.5 ¿Están sin formalizar los concentradores?

Las auditorías de octubre y nuestra Sección 4.3 reportan que los manuscritos más citados carecen de pruebas formales. Las Tablas 10 y 11 ponen a prueba la afirmación general. En los 747 manuscritos vigentes, la correlación de Spearman entre el grado de entrada y el estado de formalización es 0.048 (p = 0.19), y entre el número de descendientes y la formalización 0.068 (p = 0.065); dentro de R1 ambas son cero (−0.004 y 0.008). Una prueba de Mann–Whitney no encuentra diferencia en el grado de entrada entre manuscritos formalizados y no formalizados (p = 0.19; medias 0.92 y 0.76). La proporción formalizada es 23.6 por ciento entre los manuscritos nunca citados, 33.2 por ciento entre los citados una vez, 20.2 por ciento entre los citados de dos a cuatro veces y 50.0 por ciento (7 de 14) entre los citados cinco o más veces. Las tablas 2 × 2 apuntan en la misma dirección: los manuscritos con grado de entrada al menos 5 están formalizados al doble de la tasa del resto (razón de momios u odds ratio de 2.9, p de Fisher = 0.062), los quince más citados al 46.7 por ciento (razón de momios 2.5, p = 0.081), y los manuscritos con diez o más descendientes al 71.4 por ciento contra 24.2 por ciento (razón de momios 7.8, p < 0.001). Dentro de R1 los concentradores están formalizados con menor frecuencia (1 de 8 con grado de entrada al menos 5), con una razón de momios de 0.45 cuyo intervalo incluye al 1 (p = 0.69).

**Tabla 10.** Estado de formalización según pertenencia a un conjunto de concentradores (pruebas exactas de Fisher, bilaterales).

| Grupo | Formalizados en el grupo | Formalizados fuera del grupo | Razón de momios | p |
|---|---|---|---|---|
| Grado de entrada ≥ 5 (todas las oleadas) | 7 de 14 (50.0 %) | 190 de 733 (25.9 %) | 2.86 | 0.062 |
| Quince grados de entrada más altos (todas las oleadas) | 7 de 15 (46.7 %) | 190 de 732 (26.0 %) | 2.50 | 0.081 |
| Citados al menos una vez (todas las oleadas) | 102 de 345 (29.6 %) | 95 de 402 (23.6 %) | 1.36 | 0.068 |
| Al menos 10 descendientes (todas las oleadas) | 25 de 35 (71.4 %) | 172 de 712 (24.2 %) | 7.85 | $1.4 \times 10^{-8}$ |
| Grado de entrada ≥ 5, dentro de R1 | 1 de 8 (12.5 %) | 172 de 709 (24.3 %) | 0.45 | 0.69 |
| Citados al menos una vez, dentro de R1 | 84 de 327 (25.7 %) | 89 de 390 (22.8 %) | 1.17 | 0.38 |

La regresión logística (Tabla 11) resuelve la contradicción aparente. Una vez fijados la oleada de publicación y el tamaño de la familia, el grado de entrada se asocia positivamente con la formalización (razón de momios 1.55 por unidad de $\log(1 + d^-)$, intervalo al 95 por ciento de 1.07 a 2.24, p = 0.022), la publicación en R2 a R5 multiplica los momios por 22.6 (8.2 a 62.4), y cada unidad del $\log$ del tamaño de la familia los divide por dos (razón de momios 0.50, 0.38 a 0.65): los manuscritos en familias grandes están formalizados con menor frecuencia, lo que es consistente con un catálogo que registra uno o unos pocos resultados principales por familia. El modelo explica poca varianza (pseudo-$R^2$ de McFadden = 0.083; $\chi^2$ de razón de verosimilitudes = 71.4 con 3 grados de libertad), y dentro de R1 el coeficiente del grado de entrada pierde significación (razón de momios 1.33, 0.90 a 1.96, p = 0.16) mientras el tamaño de la familia la conserva. La afirmación que sobrevive es estrecha: los concentradores de octubre nombrados en la Sección 4.3 están sin formalizar y llevan los mayores conteos de dependientes del corpus; el corpus en su conjunto no muestra tendencia a dejar sin formalizar sus manuscritos más citados, y sus concentradores de noviembre están todos formalizados.

**Tabla 11.** Regresiones logísticas del estado de formalización (razones de momios con intervalos de Wald al 95 por ciento; ajuste por Newton–Raphson).

| Predictor | Todas las oleadas, modelo de grado de entrada | Todas las oleadas, modelo de descendientes | Solo R1, modelo de grado de entrada |
|---|---|---|---|
| $\log(1 + \text{in-degree})$ o $\log(1 + \text{descendants})$ | 1.55 (1.07 a 2.24), p = 0.022 | 1.42 (1.13 a 1.79), p = 0.003 | 1.33 (0.90 a 1.96), p = 0.16 |
| Publicación en R2 a R5 | 22.6 (8.2 a 62.4), p < 0.001 | 20.1 (7.2 a 55.7), p < 0.001 | (constante) |
| $\log$ del tamaño de la familia | 0.50 (0.38 a 0.65), p < 0.001 | 0.49 (0.38 a 0.64), p < 0.001 | 0.52 (0.40 a 0.68), p < 0.001 |
| n; $\chi^2$ de RV (gl); $R^2$ de McFadden | 747; 71.4 (3); 0.083 | 747; 75.0 (3); 0.087 | 717; 25.5 (2); 0.032 |

## 6. Amenazas a la validez

*Validez de constructo.* La formalización no es verificación. El indicador de base registra que el catálogo del editor lista un objetivo de comparador para el manuscrito; no registra que el objetivo enuncie el teorema titular (borism, 2026, encontró una familia cubierta de cada siete con un objetivo más débil, parcial o auxiliar), que la comparación se haya ejecutado con un kernel independiente (Olivier, 2026, lo encuentra desactivado en 454 de 456 configuraciones) ni que algún humano haya leído la prueba. La fidelidad del enunciado entre el objetivo Lean y el teorema informal queda fuera de nuestra medición para los tres corpus; donde terceros la han comprobado, los citamos. La exposición cuenta manuscritos, no dependencia lógica: un manuscrito citado puede aportar un lema o el argumento completo, y todos los ancestros no formalizados pesan lo mismo. La auditoría del analizador muestra que, donde el texto puede leerse, las citas apuntan a enunciados específicos en 7 de 8 casos, lo que sustenta la lectura como dependencia sin probarla para las 430 aristas cuyo cuerpo no está incluido. La convención de que los manuscritos formalizados tienen exposición 0 es una elección de modelado; la cantidad $u(a)$ reportada junto a ella muestra lo que la elección oculta (61 manuscritos formalizados con ancestros no formalizados).

*Validez interna.* La relación de cita tiene una precisión medida de 30 de 30 a nivel de bibliografía y una brecha conocida de exhaustividad de 21 aristas dentro de familia en R4; ambas se reportan, y cada cifra afectada se da bajo ambos grafos. Sesenta y tres manuscritos vigentes sin fuentes LaTeX no pueden citar nada en nuestro grafo, de modo que la proporción de manuscritos que citan al corpus (46.2 por ciento) es una cota inferior de la proporción entre los manuscritos cuyas fuentes están disponibles (345 de 684, o 50.4 por ciento). Las citas a las 29 ediciones sustituidas se redirigen a sus sucesoras vigentes, cuyo contenido puede diferir de la edición citada. Los manuscritos compañeros se citan entre sí, de modo que 152 manuscritos están en ciclos; la Sección 5.2 muestra que colapsarlos elimina alrededor de una quinta parte de la exposición de base. La asignación a oleadas usa la fecha del slug, y 47 aristas apuntan a manuscritos con fecha posterior; el grafo es un grafo de dependencias, no una serie temporal de influencia. El estado de formalización se toma del catálogo en un commit; la versión del catálogo es la v0.4, y las versiones anteriores diferían.

*Validez externa.* El estudio cubre dos laboratorios, un individuo y diez semanas. Las oleadas R2 a R5 suman 29 manuscritos en total, de modo que toda afirmación sobre "entregas posteriores" describe un puñado de decisiones editoriales; los intervalos de la Tabla 4 son el tamaño honesto de ese límite. Los tres regímenes son los únicos con publicaciones públicas de afirmaciones generadas por máquina al momento de la instantánea; el corpus de DeepMind de artículos humanos formalizados por máquina es un cuarto régimen que no analizamos. Los hallazgos sobre este corpus no tienen por qué transferirse a publicaciones futuras del mismo editor, cuyas convenciones de catálogo y de cita ya cambiaron entre octubre y diciembre (las citas de solo URL de R4 son uno de esos cambios).

*Fiabilidad.* La instantánea está identificada por los hashes de commit (`0a7d702ba75db81ba09de7600adeefcd637588c1` para el Corpus A, `6bb031d7ecd6f25331359cd20e5d4333f389da9b` para el Corpus B) y por el resumen SHA-256 del archivo de enunciados de Alpöge, todos registrados en `data/raw/SNAPSHOT.txt` junto con la hora de la instantánea. El constructor del conjunto de datos usa únicamente la biblioteca estándar de Python; el script de robustez fija su semilla y comprueba que reproduce la distribución de exposición publicada antes de ejecutarse. Volver a ejecutar el constructor sobre un clon parcial en el mismo commit reproduce cada número de las Tablas 3 a 5; el script de auditoría requiere el clon y reproduce la Tabla 2. Las figuras se generan por código a partir de las tablas publicadas.

## 7. Discusión

### 7.1 La deuda de verificación como propiedad de un corpus

La deuda técnica se convirtió en un concepto operativo en la ingeniería de software una vez que se trató como una cantidad que los equipos podían rastrear y pagar. Celik y Al-Hashimi (2026) argumentaron que la deuda de verificación debería desempeñar el mismo papel para la investigación asistida por IA y pidieron representaciones en las que procedencia, dependencias y estado de verificación se registren juntos. Los corpus generados por máquina estudiados aquí son, sin pretenderlo, tales representaciones, y nuestras medidas dan contenido operativo al concepto: la cobertura dice cuánta deuda existe; la exposición dice dónde se concentra; el grafo de dependencias dice cómo se propagaría. Para el Corpus A la deuda es grande (tres cuartas partes de los manuscritos bajo el indicador estricto, un tercio bajo el más generoso), estructurada (concentrada en unos pocos concentradores de octubre y agrupada a lo largo de cadenas, Sección 5.3) y creciente en profundidad (cada entrega descansa en más de las anteriores). La confianza también se propaga más allá del corpus: a los pocos días de la entrega del 4 de diciembre, la biblioteca Formal Conjectures mantenida por Google DeepMind etiquetó como resuelta la conjetura de Poincaré suave en dimensión cuatro, citando el archivo Lean de OpenAI, sobre la sola base de la coincidencia de enunciados, mientras las configuraciones de comparador incluidas para esa familia dejan desactivado el kernel independiente (Google DeepMind, 2026a); y la Sección 4.4 muestra dos teoremas no verificados entrando en preprints humanos. A nuestro juicio, el crecimiento en profundidad es la propiedad que más debería preocupar a los gestores de investigación: una literatura que construye sobre sus propias salidas no verificadas tendría, con el tiempo, una corrección que es una sola apuesta correlacionada. Eso es una implicación de la estructura, no una falla observada; la única falla observada hasta ahora fue detectada y corregida en un día.

El análisis también aclara qué compra la verificación formal. Para los 197 manuscritos formalizados, la deuda sobre la afirmación *formal* está pagada, digan lo que digan sus citas informales y sujeto a la tasa de fidelidad de enunciados medida por borism (2026). Para el argumento legible por humanos no lo está: 61 manuscritos formalizados, incluido el de Riemann, citan resultados de máquina no verificados, y el nulo dentro de oleada muestra que ese número es menor que el que produciría el azar (90), lo que es consistente con decisiones de formalización que siguen las cadenas de dependencia. Comprender sigue heredando la deuda que verificar ha pagado.

### 7.2 Cascadas, distorsiones y la economía de la comprobación

La literatura sobre citas ofrece tres comparaciones. Primera, los mecanismos de distorsión descritos por Greenberg (2009), a saber, sesgo de cita, amplificación e invención, operan en las literaturas humanas a través de muchos autores que actúan de forma independiente. En el Corpus A un solo sistema escribe cada bibliografía, y donde el texto está disponible las citas son específicas y orgánicas, de modo que la cita perfunctoria documentada por Moravcsik y Murugesan (1975) y Simkin y Roychowdhury (2003) es aquí un riesgo menor. El riesgo es la amplificación sin verificación: los seis concentradores de Kähler acumulan entre 25 y 27 dependientes cada uno, y la estructura que permite a un lector ver la acumulación es explícita de un modo que las literaturas humanas nunca ofrecen. Segunda, la dinámica de canonización de Nissen et al. (2016), en la que la cita positiva repetida convierte una afirmación en un hecho, tiene un análogo en el etiquetado de la conjetura de Poincaré en dimensión cuatro como "solved" (resuelta) en una biblioteca de conjeturas tras una sola publicación; nuestros datos muestran un evento de ese tipo. Tercera, los artículos humanos retractados siguen siendo citados (Furman, Jensen y Murray, 2012); la cascada del 7 de octubre no dejó cita residual alguna, algo que un solo editor con dependencias legibles por máquina puede lograr y una literatura distribuida no. Los dos casos de la Sección 4.4 marcan el límite: una vez que un resultado de máquina es citado por un preprint humano, la cascada del editor ya no lo alcanza, y las declaraciones de confianza de los autores humanos se vuelven el único registro de su estado.

La lectura económica sigue a Teece (1986): la verificación es ahora el activo complementario escaso, y nuestras medidas le ponen precio de un modo tosco pero reproducible. De 550 manuscritos sin resultado principal formal, 227 descansan en otros manuscritos sin comprobar y no pueden comprobarse de forma aislada, y la prueba dentro de oleada muestra que los manuscritos sin comprobar son más interdependientes que el azar. Un comprobador que empiece por los concentradores de la Figura 5 reduce la exposición del mayor número de manuscritos por unidad de esfuerzo; uno que empiece al azar la reduce menos. Esa es una implicación sobre el orden de trabajo para quien pague la deuda, y del tipo que un grafo de dependencias puede sustentar.

### 7.3 Implicaciones para revistas, premios y evaluación

Lo que sigue son implicaciones derivadas de las medidas, no hallazgos del estudio. Las instituciones han empezado a moverse. Toda política de revista que localizamos exige un autor humano responsable y una declaración de uso de IA; los Annals of Mathematics añadieron una declaración explícita de uso de IA, cinco revistas de probabilidad suspendieron envíos el 19 de octubre de 2026 y reabrieron bajo reglas de autoría humana (Société Mathématique de France, 2026), y arXiv limitó a los autores a dos envíos por mes desde el 1 de octubre de 2026 (arXiv, 2026). Una declaración firmada por 208 científicos de la computación teórica limita la evaluación para contratación a tres trabajos como máximo fechados desde julio de 2026 y exige evaluar la comprensión (TCS Hiring Statement, 2026). Los criterios 2026 del sistema nacional de investigadores de México cuentan artículos registrados antes de la revisión cualitativa y no mencionan la inteligencia artificial (SECIHTI, 2026).

De aquí siguen tres implicaciones. Primera, las revistas que acepten resultados generados o asistidos por máquina podrían exigir los tres artefactos que el régimen formal primero ya produce: un archivo de enunciados anclado en Mathlib lo bastante pequeño para leerse, un replay de kernel independiente sobre una exportación inerte y un documento de desviaciones que liste cada diferencia entre artículo y prueba. Nuestros datos muestran que el régimen informal primero no los produce por defecto y que los terceros los producen de forma desigual. Segunda, los comités de premios enfrentan un problema de definición. Las reglas del Clay Mathematics Institute exigen publicación en un medio arbitrado calificado y dos años de aceptación general, y nombran como receptores a personas o a sus herederos (Clay Mathematics Institute, 2018); el 4 de diciembre de 2026 el Instituto calificó de histórico el anuncio de Alpöge, describió como arduo el paso de una prueba verificada por máquina a la comprensión humana y mantuvo su proceso deliberadamente pausado (Clay Mathematics Institute, 2026). Nada de esto contempla a un autor corporativo que renuncia a la prioridad, y la certificación de un enunciado por el mantenedor de una biblioteca es un tipo nuevo de arbitraje. Tercera, los sistemas de evaluación de la investigación que cuentan productos, incluidos los comunes en América Latina, tendrán que decidir si un resultado de máquina verificado, uno no verificado y un artículo humano que explica un resultado de máquina son la misma unidad. Nuestras medidas sugieren que no lo son, y que el artículo explicativo lleva ahora un valor distinto y escaso; la guía de 265 páginas y la exposición de 48 páginas citadas arriba son ejemplos tempranos.

### 7.4 Implicaciones para empresas y universidades fuera de la frontera

Ambos laboratorios conservan el modelo de descubrimiento como propietario y liberan sus productos. En el marco de los activos complementarios (Teece, 1986) esta es una estrategia conocida: el valor fluye hacia quien controla los activos necesarios para usar los productos, y aquí esos activos son la capacidad de verificación, la pericia en formalización y la capacidad de convertir un teorema certificado en un argumento que humanos y software puedan reutilizar. A los cinco días de la publicación de Alpöge, terceros habían producido verificaciones independientes, una guía de 265 páginas y una reescritura compacta; lo mismo hará falta para cada resultado principal de la Tabla 5. Para universidades y empresas de países que no entrenarán modelos de frontera, esto es, a nuestro juicio, una oportunidad: construir capacidad en prueba formal, auditoría de enunciados y análisis de dependencias cuesta menos que construir modelos, y es donde se pagaría la deuda aquí documentada. El grafo de dependencias publicado con este artículo es un mapa inicial para ese trabajo.

### 7.5 Trabajo futuro

El conjunto de datos es una instantánea de repositorios que cambian cada semana, y el grafo de procedencia solo ve citas explícitas. Tres extensiones son inmediatas. Una auditoría de fidelidad de enunciados muestrearía manuscritos formalizados y compararía el enunciado del comparador con el teorema informal, extendiendo la auditoría de borism (2026) a las entregas de noviembre y diciembre y a los otros dos regímenes; el agrupamiento dentro de oleada hallado aquí sugiere muestrear a lo largo de las cadenas de dependencia. Un estudio de difusión rastrearía las citas de manuscritos del corpus en artículos de autoría humana, midiendo cómo entran los resultados generados por máquina a la literatura humana y si los resultados verificados se difunden más rápido que los no verificados; la Sección 4.4 da dos semillas, y hay señales fuera de arXiv: una nota de seis páginas publicada en GitHub el 12 de diciembre de 2026 desde una cuenta seudónima, atribuida en el PDF a un teórico de números de Stanford, prueba las conjeturas de los primos gemelos y de Goldbach sobre cuerpos de funciones en discusión con un modelo de frontera y cita para una cota clave una nota generada por máquina de Claude y Alpöge en Hexagon (Lichtman, 2026, atribución no verificada); el tope de envíos de arXiv puede estar empujando ese trabajo hacia plataformas de alojamiento de código, fuera de la indexación habitual. Una exposición ponderada reemplazaría el conteo de ancestros no formalizados por una medida de cuánto de cada argumento se importa, usando las citas puntuales que 7 de 8 citas legibles proporcionan. Las tres son factibles con el código publicado.

## 8. Conclusión

Entre octubre y diciembre de 2026 apareció una literatura matemática generada por máquina que es grande, autocitante y desigualmente verificada. Medimos su deuda de verificación y encontramos que depende de la unidad de análisis, que dentro de las entregas se agrupa a lo largo de las cadenas de dependencia y que crece en profundidad conforme cada entrega construye sobre la anterior: la prueba reclamada de la hipótesis de Riemann descansa en veintinueve salidas previas de la máquina. Las medidas sobreviven a definiciones alternativas de verificación, al colapso de los ciclos de citas y a la corrección de una brecha del analizador; una afirmación anterior, que el corpus deja sin verificar sus manuscritos más citados, se cumple para los concentradores de octubre y no para el corpus en su conjunto, y la hemos debilitado. Comparamos tres regímenes de publicación y encontramos que el que produce menos resultados, el repositorio formal primero de Anthropic, es el más auditable, mientras que el que produce más, el corpus informal primero de OpenAI, carga la mayor deuda. El cuello de botella de las matemáticas se movió del descubrimiento a la verificación y la comprensión. Las medidas aquí introducidas son un primer instrumento para gestionarlo.

## Disponibilidad de datos y código

Las tablas procesadas (`manuscripts.csv`, `edges.csv`, `edges_augmented.csv`, `families.csv`, `waves.csv`, `headline_results.json`, `robustness.json`, `citation_audit.json`), las instantáneas crudas con hashes de commit y los scripts de análisis sintáctico, auditoría, robustez y figuras (`src/build_dataset.py`, `src/citation_audit.py`, `src/robustness.py`, `src/make_figures.py`) están disponibles en el repositorio público del artículo, https://github.com/luisrodolfomx/najera-aimath (carpeta `00-verification-debt`), y están enlazados desde la página académica del autor, https://luisrodolfo.com/investigacion.html. No se ejecutó código alguno de los repositorios analizados.

## Declaración sobre el uso de inteligencia artificial

El autor usó Claude (Anthropic) como asistente de investigación para scripts de extracción de datos, búsqueda bibliográfica y redacción bajo su dirección; todos los análisis, interpretaciones y el texto final son responsabilidad del autor. Ningún sistema de IA es autor de este artículo.

## Semblanza del autor

Luis Rodolfo Nájera Ramírez es Maestro en Ciencias Computacionales y Telecomunicaciones e Ingeniero en Sistemas Computacionales por la ESCOM del Instituto Politécnico Nacional. Es doctorando en Gestión e Innovación Tecnológica en UTEL y Director de Ingeniería de Sisvox Soft México, empresa de software para centros de contacto. Fue jefe de delegación de México en la Olimpiada Internacional de Informática (2022, 2023) y medallista de la Olimpiada Iberoamericana de Informática.

## Agradecimientos

El autor agradece a los mantenedores de los repositorios públicos, auditorías y tableros de verificación citados, cuyos registros hicieron posible el análisis.

## Referencias

Akshima, Bacho, R., Huang, Y., Kiltz, E., Nishaburi, A., Nooripoor, M., Tittelbach, J., & Wiedijk, F. (2026). A subexponential time algorithm for elliptic curve discrete logarithm. Version 1.0, 2 December 2026, Ruhr University Bochum and Max Planck Institute for Security and Privacy. https://github.com/bochum-crypto/subexponential-ecdl (consultado el 13 de diciembre de 2026). También listado como IACR ePrint 2026/3187; el identificador proviene de resultados de búsqueda sobre el archivo, y la página de ePrint en sí no se consultó.

Annals of Mathematics (2026). Submission guidelines, including the AI use declaration. https://annals.math.princeton.edu/submission-guidelines (consultado el 13 de diciembre de 2026).

Anthropic (2026). formal-math: machine-checked Lean 4 formalizations published by Anthropic. GitHub repository, commit 6bb031d7, 2 December 2026. https://github.com/anthropics/formal-math (consultado el 13 de diciembre de 2026).

arXiv (2026). Updated rate limit policy, 1 October 2026. https://blog.arxiv.org/2026/10/01/updated-rate-limit-policy/ (consultado el 13 de diciembre de 2026).

Avigad, J. (2024). Mathematics and the formal turn. Bulletin of the American Mathematical Society, 61(2), 225–240.

Azoulay, P., Bonatti, A., & Krieger, J. L. (2017). The career effects of scandal: evidence from scientific retractions. Research Policy, 46(9), 1552–1569.

Badea, C. (2026). Quasinilpotent and quasidiagonal operators without invariant subspaces on real and complex Hilbert spaces. arXiv:2612.11974, 7 December 2026. A 48-page self-contained exposition of the counterexample by the same author appeared on 4 December 2026 as Hexagon preprint 2612.00458; the text cites both as Badea (2026).

Bastounis, A., Circelli, F., & Hansen, A. C. (2026). Navier–Stokes lost in translation: why Lean verification of AI autoformalisation does not guarantee correct natural language proofs. arXiv:2610.08144, 6 October 2026.

borism (2026). Statement-level audit of 245 formalized families in openai/math. GitHub, openai-math-slop, issue 2, 5 November 2026. https://github.com/borism/openai-math-slop/issues/2 (consultado el 13 de diciembre de 2026).

Bornmann, L., & Daniel, H.-D. (2008). What do citation counts measure? A review of studies on citing behavior. Journal of Documentation, 64(1), 45–80.

Celik, A., & Al-Hashimi, B. M. (2026). Managing verification debt: a framework for responsible human–AI research partnerships. arXiv:2611.29434, 22 November 2026.

Clay Mathematics Institute (2018). Rules for the Millennium Prizes. https://www.claymath.org/wp-content/uploads/2022/03/millennium_prize_rules_0.pdf (consultado el 13 de diciembre de 2026).

Clay Mathematics Institute (2026). Millennium Prize Problems update, 4 December 2026. https://www.claymath.org/news/millennium-prize-problems-update/ (consultado el 13 de diciembre de 2026).

Cunningham, W. (1992). The WyCash portfolio management system. OOPSLA '92 Addendum to the Proceedings, 29–30.

Dasgupta, P., & David, P. A. (1994). Toward a new economics of science. Research Policy, 23(5), 487–521.

Davies, A., Veličković, P., Buesing, L., et al. (2021). Advancing mathematics by guiding human intuition with AI. Nature, 600, 70–74.

de Moura, L., & Ullrich, S. (2021). The Lean 4 theorem prover and programming language. In Automated Deduction, CADE 28 (LNCS 12699, pp. 625–635). Springer.

Eigner, G., Süli, P. P., & Hollós, R. (2026). Trust, but verify, audit and attribute: a human-in-the-loop framework for checking AI-produced research results. arXiv:2611.13042, 9 November 2026.

Fang, F. C., Steen, R. G., & Casadevall, A. (2012). Misconduct accounts for the majority of retracted scientific publications. Proceedings of the National Academy of Sciences, 109(42), 17028–17033.

Fortunato, S., Bergstrom, C. T., Börner, K., et al. (2018). Science of science. Science, 359(6379), eaao0185.

Furman, J. L., Jensen, K., & Murray, F. (2012). Governing knowledge in the scientific community: exploring the role of retractions in biomedicine. Research Policy, 41(2), 276–290.

Garfield, E. (1955). Citation indexes for science: a new dimension in documentation through association of ideas. Science, 122(3159), 108–111.

Google DeepMind (2026a). Formal Conjectures: a collection of formalized conjectures in Lean (entry for the smooth four-dimensional Poincaré conjecture, December 2026). GitHub repository. https://github.com/google-deepmind/formal-conjectures (consultado el 13 de diciembre de 2026).

Google DeepMind (2026b). Formal Papers and PaperLib: an open collection of machine-checked formalizations in Lean 4 (repositories formal-papers and formal-papers-2026, created 2 to 4 December 2026). https://github.com/google-deepmind/formal-papers (consultado el 13 de diciembre de 2026).

Gonthier, G. (2008). Formal proof, the four-color theorem. Notices of the American Mathematical Society, 55(11), 1382–1393.

Greenberg, S. A. (2009). How citation distortions create unfounded authority: analysis of a citation network. BMJ, 339, b2680.

Hales, T., Adams, M., Bauer, G., et al. (2017). A formal proof of the Kepler conjecture. Forum of Mathematics, Pi, 5, e2.

Imran, M. (2026). Exact quantum splitting and the structure of finite algebras. arXiv:2608.30340, version 2, 16 October 2026. Citado en la Sección 4.4 en paráfrasis; la redacción no se cotejó contra el PDF.

Ioannidis, J. P. A. (2005). Why most published research findings are false. PLoS Medicine, 2(8), e124.

Latour, B., & Woolgar, S. (1979). Laboratory Life: The Social Construction of Scientific Facts. Sage.

Laufer, B. (2026). OpenAI's most cited mathematician is OpenAI: what can we learn from the citation network of 722 math papers? Applied Overthinking, 8 October 2026. https://appliedoverthinking.substack.com/p/openais-most-cited-mathematician (consultado el 13 de diciembre de 2026).

Lichtman, J. D. (2026, attributed). A short proof of the twin prime and Goldbach conjectures over F_q[T]. PDF in the GitHub repository primitiveprime/TwinGoldFqt, 12 December 2026 (authorship stated in the PDF; the account is pseudonymous). https://github.com/primitiveprime/TwinGoldFqt (consultado el 13 de diciembre de 2026).

Lean community (2026). The Riemann hypothesis: statement of the Lean FRO and the Mathlib Initiative, 21 November 2026. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (consultado el 13 de diciembre de 2026).

Lu, S. F., Jin, G. Z., Uzzi, B., & Jones, B. (2013). The retraction penalty: evidence from the Web of Science. Scientific Reports, 3, 3146.

Merton, R. K. (1957). Priorities in scientific discovery: a chapter in the sociology of science. American Sociological Review, 22(6), 635–659.

Merton, R. K. (1968). The Matthew effect in science. Science, 159(3810), 56–63.

mif4x4 (2026). Measuring the gap: formal vs semantic validity in AI-generated mathematics. Audit of the OpenAI Math Release, Zenodo, doi:10.5281/zenodo.24555576, 26 November 2026. https://github.com/mif4x4/math-openai-audit (consultado el 13 de diciembre de 2026).

Moravcsik, M. J., & Murugesan, P. (1975). Some results on the function and quality of citations. Social Studies of Science, 5(1), 86–92.

nasqret (2026). riemann-rev: status dashboard, guide and map of the formal proof of the Riemann hypothesis announced by Levent Alpöge on 20 November 2026. GitHub repository. https://github.com/nasqret/riemann-rev (consultado el 13 de diciembre de 2026).

Nissen, S. B., Magidson, T., Gross, K., & Bergstrom, C. T. (2016). Publication bias and the canonization of false facts. eLife, 5, e21451.

O'Donnell, R. (2026). Post on X, 12 December 2026: on the use of quasilinear Cook–Levin verification and self-simulation in the arithmetic tensor geometry paper. https://x.com/BooleanAnalysis/status/2131838635955687909 (consultado el 13 de diciembre de 2026).

Olivier, A. (2026). Counterproof-Formal: independent, offline-reproducible audit of DeepMind's formal-papers-2026 and OpenAI's openai/math. GitHub repository, 13 December 2026. https://github.com/antoine-olivier/counterproof (consultado el 13 de diciembre de 2026).

OpenAI (2026a). History of the mathematics manuscript collection. `openai/math`, file history.md, 12 December 2026. https://github.com/openai/math/blob/main/history.md (consultado el 13 de diciembre de 2026).

OpenAI (2026b). Readme of the mathematics manuscript collection. `openai/math`, 12 December 2026. https://github.com/openai/math (consultado el 13 de diciembre de 2026).

OpenAI (2026c). formalization.yaml: catalog of papers with a formalized main result (version v0.4). `openai/math`, lean/formalization.yaml (consultado el 13 de diciembre de 2026).

OpenAI (2026d). Arithmetic tensor geometry. `openai/math`, preprint of 11 December 2026, 104 pages. https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf (consultado el 13 de diciembre de 2026).

OpenAI (2026e). The Exponential Time Hypothesis is False. `openai/math`, preprint of 25 October 2026 (Theorem D.1, p. 53); Lean documentation lean/docs/378.md. https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf (consultado el 13 de diciembre de 2026).

OpenAI (2026f). Deterministic polynomial factorization over prime fields. `openai/math`, preprint of 4 October 2026 (family 142). https://github.com/openai/math/blob/main/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/ (consultado el 13 de diciembre de 2026).

Price, D. J. de S. (1965). Networks of scientific papers. Science, 149(3683), 510–515.

Price, D. J. de S. (1976). A general theory of bibliometric and other cumulative advantage processes. Journal of the American Society for Information Science, 27(5), 292–306.

Romera-Paredes, B., Barekatain, M., Novikov, A., et al. (2024). Mathematical discoveries from program search with large language models. Nature, 625, 468–475.

Rubinstein, M. O. (2026a). Alpöge/Claude proof of the Generalized Riemann Hypothesis: outlines, guides and checks. University of Waterloo. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (consultado el 13 de diciembre de 2026).

Rubinstein, M. O. (2026b). Alpöge's 41 Lean files described, draft 0.5, 7 December 2026. University of Waterloo. https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/ (consultado el 13 de diciembre de 2026).

Rubinstein, M. O. (2026c). Re-run of the Lean checks for OpenAI's extended Riemann hypothesis development, 12 December 2026, as reported by CellCog, "OpenAI claims proofs of abc and Riemann: what's checked". https://cellcog.ai/blog/openai-abc-riemann-proofs/ (consultado el 13 de diciembre de 2026).

SECIHTI (2026). Criterios específicos de evaluación del Sistema Nacional de Investigadoras e Investigadores. Secretaría de Ciencia, Humanidades, Tecnología e Innovación, Mexico. https://secihti.mx/wp-content/uploads/2026/04/Criterios-Especificos-de-Evaluacion-del-Sistema-Nacional-de-Investigadoras-e-Investigadores.pdf (consultado el 13 de diciembre de 2026).

Shen, H., Qiu, R., Zhi, L., & Gao, X.-S. (2026). MechAlign: evaluating semantic alignment at the project level in mathematical formalization. arXiv:2610.35269, 26 October 2026.

Schiller, E. (2026). Does a trivially true predicate invalidate a kernel-checked proof? An independent build and dependency audit of the Alpöge Lean archive for the Riemann hypothesis. arXiv:2611.37492, 27 November 2026.

Shunia, J. (2026). An improved subexponential bound for deterministic integer factorization. Hexagon preprint 2610.00711, 31 October 2026; título tal como aparece en el servidor Hexagon. https://hexagonmath.org/2610.00711v1 (consultado el 13 de diciembre de 2026).

Simkin, M. V., & Roychowdhury, V. P. (2003). Read before you cite! Complex Systems, 14(3), 269–274.

Société Mathématique de France (2026). Communiqué: fermeture temporaire des journaux de probabilités, 19 October 2026. https://smf.emath.fr/actualites-smf/19-10-26-communique-fermeture-journaux-de-probabilites (consultado el 13 de diciembre de 2026).

Spaenlehauer, P.-J. (2026). Deterministic root-finding over finite fields with elliptic curves. arXiv:2610.32508, 23 October 2026. Citado en la Sección 4.4 en paráfrasis; la redacción no se cotejó contra el PDF.

Sutherland, A. V. (2026). Independent checks of the Lean libraries for the extended Riemann hypothesis, the abc conjecture and Schanuel's conjecture (openai/math, December 2026). https://math.mit.edu/~drew/erh/ , https://math.mit.edu/~drew/abc/ and https://math.mit.edu/~drew/schanuel/ (consultado el 13 de diciembre de 2026).

Tao, T. (2026). Terence Tao on AI: a living summary of public statements. https://teorth.github.io/tao-web/ai-views.html (consultado el 13 de diciembre de 2026).

Tao, T. (2025). Machine-assisted proof. Notices of the American Mathematical Society, 72(1), 6–13.

TCS Hiring Statement (2026). A statement on hiring and evaluation in theoretical computer science after July 2026, signed by 208 faculty at 92 institutions. https://njbergam.github.io/tcs-hiring-statement/ (consultado el 13 de diciembre de 2026).

Teece, D. J. (1986). Profiting from technological innovation: implications for integration, collaboration, licensing and public policy. Research Policy, 15(6), 285–305.

The mathlib Community (2020). The Lean mathematical library. In Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020), 367–381.

Trinh, T. H., Wu, Y., Le, Q. V., He, H., & Luong, T. (2024). Solving olympiad geometry without human demonstrations. Nature, 625, 476–482.

yuyauchuncn-dot (2026). openai-math-audit: an independent reading of openai/math (data as read 15 October 2026). GitHub repository. https://github.com/yuyauchuncn-dot/openai-math-audit (consultado el 13 de diciembre de 2026).

Wikipedia contributors (2026a). OpenAI bulk release of mathematical papers. Wikipedia, revision of 12 December 2026. https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers (consultado el 13 de diciembre de 2026).

Wikipedia contributors (2026b). Millennium Prize Problems. Wikipedia, revision of December 2026. https://en.wikipedia.org/wiki/Millennium_Prize_Problems (consultado el 13 de diciembre de 2026).

## Pies de figura

**Figura 1.** Cronología de publicaciones de las tres fuentes, 28 de septiembre a 20 de diciembre de 2026. El área del marcador de OpenAI escala con el número de manuscritos publicados. Las líneas punteadas marcan afirmaciones pareadas publicadas por ambos laboratorios.

**Figura 2.** Distribución de la exposición en los 747 manuscritos vigentes del Corpus A (grafo e indicador de base). Exposición 0: resultado principal formalizado en Lean; exposición 1: no formalizado sin dependencia no formalizada; exposición k ≥ 2: no formalizado y descansando en k − 1 manuscritos no formalizados del corpus. La Sección 5 reporta la distribución bajo indicadores alternativos, con los ciclos colapsados y con las citas de solo URL añadidas.

**Figura 3.** Oleadas de publicación del Corpus A: manuscritos publicados (escala logarítmica), proporción con resultado principal formalizado y número medio de dependencias transitivas sobre manuscritos previos del corpus (grafo de base; intervalos en la Tabla 4; el valor de R4 es 5.0 bajo el grafo aumentado).

**Figura 4.** Dependencias transitivas de los resultados principales del 12 de diciembre de 2026 (hipótesis de Riemann extendida, abc, Schanuel) dentro del Corpus A: 32 manuscritos y 92 citas internas, ubicados por fecha de edición. Azul: resultado principal formalizado; naranja: sin formalización.

**Figura 5.** Los diez manuscritos no formalizados del Corpus A con más dependientes transitivos. Los diez pertenecen a la entrega de octubre; la Sección 5.5 muestra que el corpus en su conjunto no formaliza con menor frecuencia sus manuscritos más citados.
