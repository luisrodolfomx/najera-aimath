# 16 — Primalidad determinista generalizada: curva de costo, hueco del certificado, negativos

Es la tabla de bits que Luis pidió desarrollar (13-dic-2026). Generaliza el artículo 1 a
todo N, pero el artículo dice primero que eso NO es nuevo (Miller 1976) y pone lo nuevo en
la medición, el hueco del certificado y los negativos con cuentas.

Procedimiento: Miller–Bach–Nájera-N. Certificado, si se materializa: MBN-cert.

Primera tarea real: el benchmark MEDIDO contra ECPP (Primo) para encontrar el cruce. Todo lo
de la tabla es estimación de hoy.
Segunda: verificar paso por paso si ECPP se vuelve determinista y en qué capa cae CM.

Regla: ningún título ni resumen con «RSA» y «romper», ni «Mersenne» y «acelerar».

**Estado 13-dic-2026 (v0.5, borrador para revisión del autor):** `paper/main.md` escrito completo.
Código en `code/` (mbn.py, bench_curve.py, negatives.py), datos medidos en `data/`. Medición completa
de 64 a 2048 bits (2048 completo: 285,000 bases, 1.40 h, 17.7 ms/base); 4096 y 8192
muestreados; ECPP no medido (sin gp ni Primo): anclas publicadas de Morain 2007, Enge y el manual de
PARI. Rónyai 1992 leído solo a través de Spaenlehauer 2026 (arXiv 2610.32508). Las cuatro marcas de
verificación pendiente de la v0.5 se resolvieron el 13-dic (abstracts, reseñas zbMATH y AKS 2004); el texto quedó sin marcas.
