# 11 — Mayor factor primo de 2^n − 1 tras el reclamo abc de 2026

**Decisión de Luis (13-dic-2026):** desarrollar ya, con el abc de OpenAI como hipótesis
etiquetada (B), sin esperar la revisión. Mismo patrón que el artículo 3 con la base de Hoffman.

**Qué es:** Murty–Wong 2002 (bajo abc, inefectivo) → con el abc efectivo de la familia 383
(K_ε computable), cota EXPLÍCITA para P(2^n − 1). Corolario sobre Mersenne compuestos.

**Qué NO es:** no dice cuáles Mersenne son primos. No acelera GIMPS. No toca RSA.

**Primera tarea real:** leer el manuscrito de la familia 383 en openai/math y extraer el
enunciado exacto del abc que reclama y la forma de K_ε. Si K_ε no es efectivo, el artículo
se reduce a «Murty–Wong con una hipótesis menos» y vale mucho menos.

**Segunda tarea:** verificar numéricamente contra las tablas de Cunningham (n ≤ 1200).
