# Un árbitro finito para una disputa de rango de borde: ¿puede reconstruirse y verificarse el certificado de Sun para ⟨32,32,32⟩?

Resumen en español, 13 de diciembre de 2026.

Dos preprints de 2026 afirman cosas incompatibles sobre el rango de borde del tensor de multiplicación de matrices 32 × 32. Zhi-Wei Sun (arXiv:2610.13971v1) afirma una degeneración explícita con 2048 términos. El manuscrito de OpenAI "The matrix multiplication exponent is nine fourths" (24 de noviembre de 2026) demuestra en papel que el rango de borde geométrico de ⟨n,n,n⟩ es al menos n^{9/4}, es decir 2436 en n = 32, y señala el conflicto con Sun. A lo sumo uno tiene razón.

El cómputo solo puede decidir un lado. Una cota superior de rango de borde es una identidad polinomial finita: con los tres mapas laterales, una laptop la verifica en segundos. Una cota inferior de este tipo no es verificable en n = 32 con ningún método conocido; el récord probado es 2042 (Landsberg y Michałek).

Entregamos un verificador genérico de certificados de rango de borde con polinomios de Laurent sobre F_p o Q, con modo exacto y modo Schwartz-Zippel, probado con Strassen, Bini-Capovani-Lotti-Romani, Schönhage y Coppersmith-Winograd. Después intentamos reconstruir el certificado de Sun siguiendo su propio "protocolo de reconstrucción". Todo lo que el artículo escribe como fórmula pasa: la tabla de paquetes, la Proposición 5.1, el módulo de cinco C_3, los lemas de rango cuatro. Los tres mapas laterales que constituyen el certificado nunca están escritos; la reconstrucción se detiene en la Sección 8.

Un hecho estructural afina la brecha: el "tensor de fibra cero" que el artículo usa como tensor local es isomorfo a dieciséis copias disjuntas de ⟨2,2,2⟩ y tiene rango 112, con certificado verificado. Con mapas globales de grado cero sobre él, el rango de borde de M_32 sería a lo más 1792, por debajo de la cota probada 2016. El reclamo descansa en un tensor más fino que el artículo nunca escribe y cuyo rango de borde tendría que ser exactamente 128.

Desenlace: escenario "no reconstruible". Se incluye una carta al autor pidiendo la realización explícita.
