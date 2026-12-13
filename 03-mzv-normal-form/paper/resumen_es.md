# Resumen ejecutivo: igualdad de MZV decidible tras la base de Hoffman

**Qué afirma la nota.** Que la igualdad entre expresiones polinomiales en valores zeta múltiples (MZV), con coeficientes racionales o algebraicos, es decidible, y que la reducción de cada MZV a la base de Hoffman mediante las relaciones de confluencia de Hirose es una forma normal canónica. La nota da el procedimiento, su costo (exponencial en el peso) y propone los nombres «forma normal de Hoffman–Hirose» y «certificado HHN» solo para el procedimiento y el formato.

**Sobre qué tres hipótesis.** (A) Las relaciones de confluencia de Hirose–Sato (Adv. Math. 2019, arbitrado). (B) El Teorema 4 de Hirose (arXiv 2610.23719, octubre 2026, preprint sin formalizar): reducción explícita de toda palabra admisible a palabras de Hoffman módulo confluencia. (C) El teorema de la base de Hoffman de OpenAI (diciembre 2026): enunciado verificado por el kernel de Lean, sin revisión humana. La prueba es un conteo de dimensiones: (B) acota por arriba, (C) por abajo.

**Qué no afirma.** No afirma la completitud del doble shuffle (conjetura de Ihara–Kaneko–Zagier, abierta y no usada). No cubre sumas de Euler ni nivel mayor que 1. No toca la conjetura de Broadhurst–Kreimer. Si (C) falla, el teorema vuelve a ser condicional.

**Por qué importa.** Una forma normal distinta de cero ahora certifica desigualdad, con certificados en capas: el de igualdad solo usa (A); el de desigualdad usa (B) y (C). Las bases del Data Mine quedan como bases hasta peso 22 y el algoritmo de Brown se vuelve exacto.

**Riesgo de adelanto.** Alto. Hirose y Seki tienen todas las piezas y la observación está a tres líneas de la sección 1.2 de Hirose. Subir la nota a arXiv pronto fija prioridad; la versión 2, con implementación cotejada contra Data Mine e HyperInt, aportaría el valor propio.
