# Resumen ejecutivo (para el comité doctoral)

**Título de trabajo:** Deuda de verificación en las matemáticas generadas por máquina: procedencia, regímenes de publicación y confianza en los corpus de OpenAI y Anthropic (octubre a diciembre de 2026).

**Autor:** M. en C. Luis Rodolfo Nájera Ramírez (Maestro en Ciencias Computacionales y Telecomunicaciones; Ingeniero en Sistemas Computacionales, ESCOM-IPN). Doctorando en Gestión e Innovación Tecnológica, UTEL. Director de Ingeniería, Sisvox Soft México.

## El problema

Entre el 6 de octubre y el 12 de diciembre de 2026, OpenAI y Anthropic publicaron, como repositorios públicos, cientos de resultados matemáticos generados por modelos internos de inteligencia artificial, entre ellos pruebas reclamadas de la hipótesis de Riemann, la conjetura abc y la conjetura de Schanuel. Los resultados se producen más rápido de lo que la comunidad puede leerlos. El cuello de botella del conocimiento matemático se movió del descubrimiento a la verificación y la comprensión. ¿Cómo debe un sistema científico confiar en ese conocimiento, y a qué costo?

## Qué hicimos

Construimos un conjunto de datos reproducible a partir de tres fuentes: el corpus de OpenAI (747 manuscritos vigentes en 379 familias, snapshot del 12 de diciembre), el repositorio Lean de Anthropic (seis proyectos) y los archivos Lean de Levent Alpöge con Claude. Extrajimos de las fuentes LaTeX las 598 citas entre manuscritos generados por máquina, las cruzamos con el catálogo de formalización del editor y calculamos, para cada manuscrito, sus dependencias transitivas y cuántas de ellas carecen de prueba formal. Proponemos el concepto de deuda de verificación (por analogía con la deuda técnica del software) y la medida de exposición por resultado.

## Qué encontramos

1. La cobertura de verificación depende de la unidad que se cuenta: 26 % de los manuscritos, 66 % de las familias y "alrededor de 42 %" según el editor. Tres de cada cuatro manuscritos no tienen prueba formal de su afirmación principal.
2. El corpus se construye sobre sí mismo y la deuda se compone: un resultado de octubre descansaba en 1.3 manuscritos previos del corpus; uno de diciembre, en 27.4. La prueba reclamada de la hipótesis de Riemann descansa en 29 manuscritos anteriores generados por máquina, cuatro de ellos sin verificación formal.
3. La deuda se concentra: 227 manuscritos no verificados (41 % de ese grupo) dependen de al menos otro manuscrito no verificado; el estado de verificación se agrupa a lo largo de las cadenas de dependencia (dentro de cada ola, la exposición observada supera en 15 % a la esperada si el estado se asignara al azar; z = 4.3, p = 0.0001); los manuscritos más citados de octubre no están verificados, pero a escala de todo el corpus los manuscritos con diez o más descendientes están formalizados con más frecuencia (71 % contra 24 %), de modo que la afirmación «los más citados no están verificados» se debilita en la v0.8; la confianza se propaga incluso fuera del corpus (una biblioteca de DeepMind marcó como resuelta la conjetura de Poincaré suave en 4D a los pocos días, solo por coincidencia de enunciados).
4. Existen tres regímenes de publicación con distinta auditabilidad: informal con Lean parcial (OpenAI), formal primero con integración continua (Anthropic) y formal puro o solo enunciados (Alpöge). Los laboratorios publicaron resultados pareados con horas de diferencia; uno de ellos renuncia a reclamar prioridad.

## Por qué importa para la gestión y la innovación tecnológica

Los laboratorios conservan el modelo y liberan sus productos; el valor migra hacia quien controla los activos complementarios: capacidad de verificación, formalización y exposición. Para revistas, comités de premios (las reglas Clay nombran a "personas o herederos") y sistemas de evaluación que cuentan artículos (incluido el SNII mexicano, cuyos criterios 2026 no mencionan la IA), las medidas propuestas dan un instrumento para distinguir un resultado verificado, uno no verificado y un artículo humano que explica un resultado de máquina. Para universidades y empresas fuera de la frontera, construir capacidad de verificación es más barato que construir modelos, y es donde la deuda documentada debe pagarse.

## Estado y siguientes pasos

- Artículo v0.4 (unas 7,100 palabras, 5 figuras, 5 tablas) en PDF, DOCX y LaTeX; datos, código y snapshots con hash en el repositorio.
- Revistas objetivo: Research Policy; Quantitative Science Studies; Scientometrics. Preprint en arXiv cs.DL.
- Trabajo futuro ya mapeado en `analysis/INDICE_PUBLICACIONES.md`: más de quince artículos derivados, con veredicto de novedad y relevancia internacional.
