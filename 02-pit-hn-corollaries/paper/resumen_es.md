# Resumen ejecutivo

Nota corta (estilo ECCC / IPL, cs.CC) de Luis Rodolfo Nájera Ramírez, 13 de diciembre de 2026.

La nota registra dos consecuencias de las pruebas generadas por máquina en 2026 que nadie había escrito al 13 de diciembre.

**Teorema 1 (capa V).** Depende de la cota de Anthropic del 23 de noviembre, verificada en Lean: todo circuito aritmético para el permanente de $m \times m$ sobre los reales tiene más de $m^{c(\log m)^{1/3}}$ compuertas. Con ella, el método de Kabanets e Impagliazzo (generador de Nisan y Wigderson) da un algoritmo determinista que decide si un circuito aritmético sin divisiones de tamaño $n$, con grado y coeficientes polinomiales, es el polinomio cero, en tiempo $2^{2^{O((\log n)^{3/4})}} = 2^{n^{o(1)}}$. El artículo de Anthropic dice que no calculó qué da su cota aquí; la nota hace la cuenta explícita. La constante $c$ y el umbral $m_0$ no son explícitos. El exponente es "galáctico": el algoritmo supera al trivial solo para entradas que nunca se procesarán.

**Teorema 2 (capa E).** Depende del reclamo de OpenAI del 11 de diciembre: la hipótesis extendida de Riemann para la zeta de Dedekind de todo cuerpo de números. Koiran (1996) usa la GRH en un solo punto, su Teorema 9, un teorema efectivo de ideales primos para $K = \mathbb{Q}[X]/(f)$. Con (E), el Nullstellensatz de Hilbert sobre $\mathbb{C}$ queda en $\mathrm{RP}^{\mathrm{NP}} \subseteq \Pi_2^p$ y en AM sin hipótesis. La GRH de Dirichlet certificada de Alpöge y Claude no basta, porque $K$ no es abeliano en general.

Nadie lo había escrito: el reclamo de Dedekind tiene un día de exposición y los autores de las pruebas no derivaron corolarios. No es nuevo: los MDP fuertemente polinomiales (OpenAI ya lo enuncia), la refutación de la conjetura de rango asintótico de Strassen (OpenAI) y el resultado negativo sobre ciclo hamiltoniano, refutado el 3 de diciembre. Ambos teoremas heredan el estado "verificado por kernel, revisión humana pendiente". Son publicables como nota en ECCC porque fijan parámetros y auditan hipótesis; su valor práctico es nulo.
