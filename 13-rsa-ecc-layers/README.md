# 13 — Lo que las pruebas de 2026 cambian para RSA y ECC, con tres capas

Era la fila 13 del ranking original; es el mismo artículo que la propuesta «18» del 13-dic,
que se retira. Urgente: es el único cruce real entre la ola de 2026 y la criptografía, y pasa
por la capa O (isogenias vía grupos de clases).

Insumos ya hechos hoy (13-dic): tabla de costos primalidad vs GNFS; medición 0/2000 de
factores vía Miller en módulo RSA; demostración de que con λ(n) conocido factoriza al
instante; Pollard p−1 en primo friable vs primo RSA; Mersenne 14 órdenes de magnitud.
Código de esas mediciones: ver analysis/propuestas/ y el historial de la sesión.

Primera tarea real: seguir el ledger (artículo 5) hasta las referencias concretas de CSIDH
que invocan GRH para la estructura del grupo de clases, y clasificarlas por capa.
