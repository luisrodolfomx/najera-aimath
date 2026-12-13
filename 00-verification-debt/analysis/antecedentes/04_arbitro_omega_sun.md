# 04. Antecedentes y factibilidad: un árbitro numérico de tamaño finito para la cota n^{9/4} de rango de borde

Memo de evidencia, 13 de diciembre de 2026. Fuentes en la sección 8. [no verificado] marca lo que no pude confirmar; [inferencia] marca deducción propia. El texto completo del preprint de Sun se extrajo localmente del PDF de arXiv (67 páginas) y se leyó en sus secciones 1, 2, 3, 12, 13, Apéndice A y bibliografía.

## 1. Resumen y veredicto

El conflicto que el propio paper de OpenAI señala con Sun es real y aritméticamente limpio: OpenAI afirma rango de borde de ⟨n,n,n⟩ al menos n^{9/4} para todo n ≥ 2 (sin constantes), y Sun afirma rango de borde a lo más 2·N² para N = 2^n, n ≥ 5, con una degeneración que describe como explícita. A n = 32 eso da 2436 contra 2048. Ambas cosas no pueden ser ciertas.

El hallazgo central para la factibilidad es asimétrico. La cota de OpenAI no puede comprobarse por cómputo a ningún tamaño en que diga algo nuevo (el primer n donde supera la mejor cota inferior conocida es n = 16, por 5 unidades, y las técnicas certificables de cota inferior tienen barreras y tamaños de matriz astronómicos). La cota de Sun, en cambio, se presenta como una degeneración de Laurent concreta con «protocolo de reconstrucción» en el Apéndice A, y verificar una degeneración explícita es una identidad polinomial que un chequeo aleatorizado resuelve en segundos. Por tanto el «árbitro de tamaño finito» solo puede arbitrar a Sun; a OpenAI no lo toca salvo en el caso, a mi juicio muy improbable, de que la construcción de Sun resulte correcta.

Veredicto: vale una semana acotada, con regla de parada, si el objetivo se reformula como «reconstruir y verificar el certificado de Sun a n = 32 o n = 64» y el artículo se escribe como nota de deuda de verificación en ambos lados. Estimación propia, sin más base que el estado del arte: Sun correcto, menos de 2 %; reconstruible y falso, 40 a 50 %; no reconstruible, 50 a 60 %. Los dos últimos dan una nota modesta; el primero, un terremoto.

## 2. Qué dice Sun exactamente

Ficha. Zhi-Wei Sun, «Tensor Degenerations for Matrix Multiplication», arXiv:2610.13971v1, math.GM, 67 páginas, MSC 15A69, 14N07, 15A03, 68Q25. arXiv da como envío el 14 de septiembre de 2026, pero el identificador 2610 es de octubre y el PDF marca 2026-10-14: compatible con un mes de moderación y reclasificación a math.GM [inferencia]. Hay una versión previa en ChinaXiv (202609.00167, 18 de septiembre, School of Mathematics, Nanjing University) cuyo resumen afirma la cota «para todo entero positivo n»; arXiv la restringe a n ≥ 5. ChinaXiv: «pendiente de evaluación», «no enviado a revista». Sin v2, retractación ni erratum. Firma zwsun@nju.edu.cn, beca NSFC 12371004.

Autor. El buscador de autores de arXiv lista 2610.13971 junto con la producción de teoría de números de Zhi-Wei Sun (239 resultados; 20 en 2026). Wikipedia: nacido en 1965, Universidad de Nanjing. En 2026 tiene otro preprint en math.GM con reclamación mayor: «Catalan's constant is irrational» (2609.04176). Es el conocido teórico de números; los tensores están fuera de su campo [inferencia].

Contenido. Notación S ⊴ T cuando T admite una degeneración de Laurent de un parámetro cuyo coeficiente director es S. Fuentes: tensores de Coppersmith–Winograd grandes C_q (Definición 2.4; C_3 con rango de borde 5, C_2 con 4), tensor «esquina» W (tres términos, rango de borde 2) y diagonales D_r.

- Teorema 1.1 (char ≠ 2): M_1024 ⊴ D_512 ⊠ D_32 ⊠ S*_128 con S*_128 = 14C_3 ⊕ 4C_2 ⊕ 7W ⊕ 5D_4 ⊕ D_8; luego R̲(M_1024) ≤ 2^21 y ω ≤ 2.1.
- Teorema 1.2: R̲(M_64) ≤ 2^13 y R̲(M_256) ≤ 2^17 como «restricciones finitas» del compilador de 1024.
- Teorema 1.3(a): M_32 ⊴ D_16 ⊠ (14C_3 ⊕ 6C_2 ⊕ 7W ⊕ 5D_4), presupuesto 16·128 = 2048, ω ≤ 2.2. Variante (b) con 2128.
- Teorema 1.4 (todo cuerpo): para todo n ≥ 5, R̲(M_{2^n}) ≤ 2^{2n+1}, de donde ω = 2. La Observación 1.4 añade, sin prueba, que la cota «también vale para n ≤ 4», lo que daría R̲(M_4) ≤ 32, R̲(M_8) ≤ 128 y R̲(M_16) ≤ 512.

Explicitud. El paper se autodescribe como construcción explícita: la Sección 3 da fórmulas cerradas (3.1) a (3.5) para un «tensor de órbita» O_64 = M_64 vía un mapa de defecto sobre F_2^5 × F_2 × F_2; la Sección 13 fija una «realización de referencia» sobre F_311 con 133 evaluaciones y 133·2^21 = 278 921 216 productos para un producto exacto 1024×1024; el Apéndice A promete matrices finitas, máscaras de paquetes, mapas de reemplazo y conteos de verificación, con A.11 «ensamblaje literal de los tres mapas laterales». La 13.4 afirma que «una implementación independiente no necesita búsqueda de parámetros». No hay código, repositorio ni URL. El vocabulario (paquetes, libros mayores, compilador módulo-carta, transporte de completación, mapas de Heisenberg, Weyl e «incidencia física») no pertenece a la literatura de tensores; la bibliografía tiene 12 entradas y omite a Landsberg, Bläser, Bini–Lotti–Romani y la teoría de degeneración de Strassen. El estilo es consistente con asistencia intensa de un modelo de lenguaje [inferencia, no verificado].

Dos cotejos propios que la construcción sí pasa: el rango del aplanamiento de la fuente D_16 ⊠ S es 16·135 = 2160 ≥ 1024, y el presupuesto 2048 queda 6 por encima de la cota inferior probada de Landsberg–Michałek (2042). Dato llamativo: su conteo exacto a 1024 (2.79·10^8) coincide casi con Strassen (7^10 = 2.82·10^8); la ganancia reclamada está toda en el rango de borde (2^21 contra 7^10 ≈ 2^28), un factor 134 en un solo tamaño, sin precedente en 50 años.

Recepción. Ningún comentario en MathOverflow, Hacker News, alphaxiv ni en los blogs de Gasarch, Kalai o Aaronson; Semantic Scholar devolvió 429 y la página de Sun en Nanjing no respondió. La única mención pública es la frase de OpenAI, repetida por lilting.ch y dev.to/axrisi. No pude revisar X [no verificado].

## 3. Qué dice OpenAI exactamente a n pequeño

intro.tex, Corolario 1.2: «For every n ≥ 2 and every field F, the geometric border rank of T_n is at least n^{9/4}, and the asymptotic rank of T_n over F equals n^{9/4}. Every formal arithmetic circuit over F for this product has at least ⌈n^{9/4}/2⌉ nonscalar multiplication or division gates». Y: «an exact bilinear algorithm at side n uses at least ⌈n^{9/4}⌉ products». El rango de borde geométrico se define como pertenencia a la clausura de Zariski sobre F̄ de los tensores computados con r productos: es el rango de borde estándar, el mismo que usa Sun. Son cotas exactas para cada n, sin constantes; solo la cota superior es asintótica (O_{F,ε}(n^{9/4+ε})).

consequences.tex deriva el rango de borde del teorema de circuitos: si T_n está en la clausura de rango ≤ r, T_n^{⊗j} cae en el span de potencias j-ésimas, de dimensión O_n(j^{dim V − 1}); comparando con la cota inferior en lado n^j y tomando raíces j-ésimas, r ≥ n^{9/4}. Ahí está el pasaje sobre Sun: «Corollary 1.2 also conflicts with the dyadic border-rank estimate proposed in the first version of Sun's preprint. At n = 2^8 the proposed upper bound is 2^17 and our lower bound is 2^18». references.bib cita arXiv:2610.13971v1 sin nota; history.tex y el README no mencionan a Sun. «First version» podría aludir a ChinaXiv o anticipar una revisión [no verificado].

Tabla (cálculo propio; LM = 2n² − ⌈log₂ n⌉ − 1):

| n | n^{9/4} | OpenAI ≥ | LM ≥ | Sun ≤ | Situación |
|---|---|---|---|---|---|
| 2 | 4.76 | 5 | 6 | 8 | conocido 7; nada nuevo |
| 4 | 22.6 | 23 | 29 | 32 (Obs. 1.4) | conocido ≤ 48; OpenAI no añade |
| 8 | 107.6 | 108 | 124 | 128 (Obs. 1.4) | OpenAI no añade |
| 16 | 512.0 | 512 | 507 | 512 (Obs. 1.4) | OpenAI añade 5; compatible con Sun |
| 32 | 2435.5 | 2436 | 2042 | 2048 | conflicto: 2436 vs 2048 |
| 64 | 11585.2 | 11586 | 8185 | 8192 | conflicto |
| 256 | 262144 | 2^18 | 131063 | 2^17 | el ejemplo del paper |

Corrección al memo 06: a n = 32 OpenAI exige ≥ 2436, no 2435. n^{9/4} supera 2n² justo cuando n > 16, así que la afirmación finita de OpenAI solo rebasa lo probado desde n = 16, y la de rango ordinario solo rebasa la de Landsberg (3n² − o(n²)) para n > 81. Nada conocido contradice a OpenAI; el único conflicto es Sun.

## 4. Estado del arte en rango de borde y métodos

Valores. ⟨2,2,2⟩: rango 7, rango de borde 7 (Landsberg, JAMS 2006; reprueba en Hauenstein–Ikenmeyer–Landsberg 2013). ⟨3,3,3⟩: rango entre 19 y 23; rango de borde entre 17 (Conner–Harper–Landsberg 2019, apolaridad de borde) y 20 (Smirnov 2013). ⟨4,4,4⟩: rango ≤ 48 sobre C (AlphaEvolve 2025) y racional (Dumas–Pernet–Sedoglavic), 47 en característica 2 (AlphaTensor 2022); rango de borde entre 29 y 48. ⟨5,5,5⟩: rango ≤ 98, rango de borde ≤ 89 (Sedoglavic–Smirnov 2021).

Cotas inferiores generales de rango de borde: Strassen–Lickteig 3n²/2 + n/2 − 1; Landsberg–Ottaviani 2n² − n (2013, Koszul); Landsberg–Michałek 2n² − ⌈log₂ n⌉ − 1 (IMRN 2018, sustitución de borde más Koszul). Rango: Bläser 5n²/2 − 3n sobre todo cuerpo; Landsberg 3n² − o(n²) sobre C.

Barreras. Landsberg (Oberwolfach 2018): «around 2014 several authors independently proved that the existing lower bound methods would not go much further», citando a Efremenko–Garg–Oliveira–Wigderson (métodos de rango no superan 8m para tensores m×m×m, es decir 8n² para M_n) y a Gałązka (fibrados vectoriales limitados por variedades cactus). La apolaridad de borde de Buczyńska–Buczyński esquiva esas barreras, pero su única aplicación a matrices es M_3 con cómputo algebraico pesado; n = 4 sigue abierto [evaluación propia]. Certificar R̲(M_16) ≥ 512 o R̲(M_32) ≥ 2436 por aplanamientos requeriría matrices de tamaño m·C(m,p) con m = 1024: inviable, y el método tiene techo cerca de 2n².

Métodos numéricos de cota superior: mínimos cuadrados alternados con familias en ε (Bini–Capovani–Lotti–Romani 1979 para ⟨2,2,3⟩ con 10; Smirnov 2013; Sedoglavic–Smirnov 2021), grafos flip (Kauers–Moosbauer 2022 y sucesores), AlphaTensor y AlphaEvolve. Salvo la línea de Smirnov, todos buscan rango exacto; la búsqueda de rango de borde está mal condicionada y su mayor logro es ⟨5,5,5⟩:89 en dimensión 25.

Verificación de un certificado explícito. Si alguien entrega tres familias de mapas laterales con r términos y afirma Σ a_s(t)⊗b_s(t)⊗c_s(t) = t^k M_n + O(t^{k+1}), la comprobación es una identidad polinomial: contraer con vectores aleatorios sobre F_p (Schwartz–Zippel) o aritmética exacta de polinomios truncados. Para M_32 con 2048 términos en dimensión 1024 son unos 6·10^6 operaciones por evaluación y grado ≤ 132: segundos en NumPy. Para M_1024 la versión densa cuesta 10^13 por evaluación, pero los mapas de Sun son dispersos por construcción; horas como máximo, y basta con n = 32 o 64. Refutar a OpenAI buscando desde cero una descomposición de rango de borde ≤ 2435 para M_32 significa optimizar 6.3·10^6 parámetros más grados en ε en un problema no convexo donde ni M_3 se ha cerrado en una década: no es realista.

## 5. Experimento mínimo y costo

Día 1: verificador genérico de degeneraciones de Laurent (entrada: tres listas de vectores dispersos con coeficientes en F_p[t, t^{-1}], r, k; salida: pasa o falla, con semilla y p ≥ 311 para evitar las características 2 y 3 que Sun trata aparte). Reutilizable para cualquier certificado futuro, incluidos los generados por IA.

Días 2 a 5: reconstruir el objeto cerrado más pequeño de Sun: la restricción M_64 de la Sección 3 más Apéndices A y B (fórmulas (3.1) a (3.5) ya cerradas) o el certificado M_32 con fuente S_2048 (Secciones 4 a 8). En paralelo, escribir a Sun pidiendo los datos de su «realización de referencia» sobre F_311; si existe código, todo se reduce a una tarde. Regla de parada: si al día 5 la prosa no determina los tres mapas laterales, documentar qué falta y cerrar.

Días 6 y 7: redactar.

Titulares por desenlace:

- Identidad verdadera: «Una degeneración explícita de rango de borde 2048 para ⟨32,32,32⟩ refuta la cota n^{9/4}». Caen el Corolario 1.2 y el Teorema 1.1 de OpenAI y se tendría ω ≤ 2.2 por certificado. Menos de 2 %.
- Identidad falsa: «La construcción diádica de Sun falla una identidad polinomial a n = 32; el conflicto con 9/4 se disuelve». Nota corta, con el registro de que ningún humano había revisado ninguno de los dos lados.
- No reconstruible: «El preprint ω = 2 no es reconstruible a partir de su propio protocolo de reconstrucción». El más débil; deja el verificador y un inventario de la subespecificación.

Costo: una persona, una semana, una laptop. Sin GPU ni cómputo remoto.

## 6. Antecedentes 2026

Cota superior 9/4, expositores humanos (verifiqué resúmenes; ninguno menciona a Sun, cotas inferiores ni rango de borde): Lü 2610.18914 (12 oct, separación de pierna compartida en toda característica); Pass 2610.28627 (20 y 30 oct, «polynomial packings», constructivo, O(n^{9/4+γ}) operaciones enteras); Amanov–van den Berg–Zuiddam 2610.30054 (21 oct, todo cuerpo, barrera operacional); Shpilka ECCC TR26-281 (27 oct, algoritmos explícitos, tamaño base 2^{(1/ε)^{O(1)}}); Doğan–Lysikov–Sakabe–Walter 2611.09716 (6 nov, valor de tensor; Lean qit-lmu/omega según memo 06); Li ECCC TR26-298 (sumas semidirectas); repositorio Lean de Zuiddam; build de Weis.

Cota inferior: sin revisión humana. lilting.ch (25 nov) compiló el Lean en 942 s con axiomas estándar y 108 constantes del Comparator coincidentes, y escribe «I found no external papers or articles explaining the lower-bound proof»; no revisó a Sun ni hizo cómputo alguno. dev.to/axrisi (25 nov): ningún experto nombrado había revisado la prueba. Scientific American (1 dic): «yet to be fully understood and verified». Gasarch y Fortnow (29 nov): «if the result holds up». Aaronson (25 nov): asume corrección salvo prueba en contra; un comentarista habla de «proofslop». Kalai (9 dic): acepta. Hilo de HN (leído completo por tramos) y los cinco comentarios de alphaxiv: nada sobre Sun ni sobre n pequeño. arXiv 2611.34814 ya usa la cota de rango de borde como hipótesis.

Fuera del propio paper y de las dos reseñas que lo parafrasean, nadie ha señalado el conflicto con Sun, y nadie ha intentado verificar numéricamente la cota inferior a tamaño finito. El nicho está vacío.

## 7. Riesgos

- El resultado más probable es modesto (Sun falla o no se reconstruye). Mitigación: encuadrar como deuda de verificación simétrica y entregar el verificador como artefacto.
- La reconstrucción puede tragarse la semana. Mitigación: parada al día 5 y contacto temprano con el autor.
- Sun es un matemático reconocido; cualquier insinuación sobre autoría asistida por IA debe quedar fuera del texto publicable o marcarse como observación estilística sin prueba.
- «First version» sugiere que podría aparecer una v2 de Sun; revisar arXiv y ChinaXiv el día de enviar.
- Las construcciones de Sun exigen char ≠ 2; verificar sobre F_311 o Q.
- Memo 06 llevaba 2435 en lugar de 2436; corregir allí.
- Límites: búsqueda web agotada antes de revisar X y MathOverflow a fondo; Semantic Scholar con 429; página de Nanjing inalcanzable; no leí las secciones 4 a 11 de Sun línea por línea.

## 8. Fuentes

- Sun: https://arxiv.org/abs/2610.13971 ; https://arxiv.org/pdf/2610.13971 (texto extraído localmente) ; https://chinaxiv.org/abs/202609.00167 ; https://arxiv.org/search/?query=Sun%2C+Zhi-Wei&searchtype=author ; https://arxiv.org/abs/2609.04176 ; https://en.wikipedia.org/wiki/Zhi-Wei_Sun
- OpenAI: https://raw.githubusercontent.com/openai/math/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/{intro,consequences,obstruction,history}.tex y references.bib ; README del mismo directorio ; https://api.github.com/repos/openai/math/contents/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build
- Memo previo: C:\Users\wwwlu\paper-aimath-provenance\analysis\implications\06_matrix_multiplication_9_4.md
- Verificaciones y prensa: https://lilting.ch/en/articles/matrix-multiplication-exponent-nine-fourths-openai ; https://dev.to/axrisi/openais-claim-that-the-matrix-multiplication-exponent-is-exactly-94-and-what-has-been-checked-398j ; https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/ ; https://blog.computationalcomplexity.org/2026/11/reflections-on-lower-bound-on-matrix.html ; https://gilkalai.wordpress.com/2026/12/09/the-sunflower-conjecture-matrix-multiplication-factoring-large-girth-graphs-and-a-million-other-things/ ; https://scottaaronson.blog/?p=10379 ; https://news.ycombinator.com/item?id=50637220 ; https://www.alphaxiv.org/abs/2611.matrix-multiplication-exponent-lower-bound ; https://arxiv.org/pdf/2611.34814
- Expositores 2026: https://arxiv.org/abs/2610.18914 ; https://arxiv.org/abs/2610.30054 ; https://arxiv.org/abs/2610.28627 ; https://eccc.weizmann.ac.il/report/2026/281/ ; https://eccc.weizmann.ac.il/report/2026/298/ ; https://arxiv.org/abs/2611.09716
- Rango de borde: https://arxiv.org/abs/math/0407224 ; https://arxiv.org/abs/1305.0779 ; https://arxiv.org/abs/1112.6007 ; https://arxiv.org/abs/1608.07486 ; https://arxiv.org/abs/1911.07981 ; https://arxiv.org/abs/1710.09502 ; https://arxiv.org/pdf/1811.11667 (texto extraído localmente) ; https://arxiv.org/abs/2101.12568 ; https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=zvmmf&paperid=9955&option_lang=eng ; https://arxiv.org/abs/2609.12027 ; https://arxiv.org/pdf/2609.13596 ; https://hexagonmath.org/pdf/2611.00372v2 ; https://arxiv.org/pdf/2610.08504
