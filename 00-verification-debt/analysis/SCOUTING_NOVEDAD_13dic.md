# Scouting de novedad (13-dic-2026, 02:30)

Pregunta de Luis: «tenemos que estar muy seguros de que esto no se sepa; que la IA genera cosas sin verificar ya se sabe».

## Lo que SÍ se sabe (y por tanto no es nuestra contribución)
- El hecho general: la IA produce matemáticas sin revisión humana. Prensa (Nature, Science, Quanta, SciAm), Tao («Math 2.0», «toxic waste»), Sarnak, declaración de 28 medallistas Fields.
- Cobertura Lean parcial (~42 %) y «formalizado ≠ verificado»: openai-math-audit (15-oct), borism (5-nov), MechAlign (arXiv 2610.35269), mif4x4 (Zenodo, 26-nov), Eunomia (6-nov), counterproof (13-dic).
- El grafo de citas internas del corpus de octubre: Laufer (Applied Overthinking, 8-oct; 390/722 citan a OpenAI; ciclos; citas a papers con fecha posterior).
- «Un número de cobertura, tres denominadores»: openai-math-audit (15-oct) con cifras de octubre.
- Dependencia de otros manuscritos de OpenAI en 38 familias: scoreboard de arXiv 2610.17090 (KSU, 12-oct).
- El término «verification debt»: software (CACM blog ene-2026; varios blogs 2026) y Celik & Al-Hashimi, arXiv 2611.29434 (22-nov): marco conceptual para investigación humano-IA, cita el corpus de OpenAI, propone una «topología» con procedencia, dependencias y estado de verificación. No mide nada.
- Marcos de verificación humano-en-el-bucle: Eigner, Süli & Hollós, arXiv 2611.13042 (9-nov).
- Cuarto régimen: DeepMind formal-papers / formal-papers-2026 (2–4 dic; ~25,000–27,939 formalizaciones de papers humanos; «megatheorem» = axioma etiquetado; ~1,109 papers con «Refuted Key Results»).

## Lo que NO se ha publicado (verificado el 13-dic con web, GitHub, Hacker News y arXiv API)
1. Exposición transitiva por manuscrito (dependencias × estado de formalización): 227 no verificados sobre no verificados; máximo 21; 61 formalizados con ancestros no verificados.
2. Serie longitudinal por oleada R1–R5 hasta el 12-dic: 1.3 → 27.4 dependencias promedio; cobertura 24 % → 100 %.
3. Ascendencia de los resultados del 12-dic: Riemann 29 (4 sin Lean), abc 29 (3), Schanuel 27 (3), Zilber–Pink 33 (8).
4. Hubs no verificados con cómputo transitivo (familias 33/34/36: 25–27 dependientes; sparsest cut e integer multiplication: 21) y su coincidencia con las correcciones del 7-oct.
5. Comparación de regímenes OpenAI / Anthropic / Alpöge con cronómetro (ETH 1 día; VP≠VNP mismo día; Riemann 22 días; fechas internas autorreportadas) y dependencia entre laboratorios (ISP de Anthropic acredita idea a manuscrito de OpenAI).
6. La medición del concepto de deuda de verificación sobre un corpus real (Celik & Al-Hashimi solo lo propusieron).

## Cambios aplicados al artículo (v0.5)
- Atribución del concepto a Celik & Al-Hashimi (2026) y al uso en ingeniería de software; nuestra contribución pasa de «proponemos» a «medimos por primera vez».
- Sección 2.2 cita MechAlign, mif4x4, counterproof (13-dic) y Eigner et al.
- Sección 4.5 añade el cuarto régimen de DeepMind como frontera del alcance.
- Sección 4.6 añade la evidencia secundaria de observación mutua (Tao vía The Observer: rumor de Anthropic → «code red» en OpenAI).

## Riesgo residual
La ventana es de días: los datos son públicos y al menos tres grupos (openai-math-audit, counterproof, mif4x4) iteran sobre el mismo corpus. Subir el preprint esta semana.
