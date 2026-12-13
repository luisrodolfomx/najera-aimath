# Antecedentes 05. Del ataque «galáctico» a la gobernanza: literatura técnica, institucional y de gestión para el artículo sobre las respuestas al resultado de Anthropic (nov-dic 2026)

Memo de antecedentes, 13 de diciembre de 2026. Complementa el memo 12 (`analysis/implications/12_lattices_post_quantum_crypto.md`), que ya documentó los cuatro papers y la verificación Lean. Etiquetas: [P] leído en fuente primaria; [S] solo en secundarias; [M] cita de memoria, pendiente de verificar.

## 1. Resumen

El algoritmo de Anthropic (30-nov-2026) es quasi-polinomial en el grado n del anillo, pero su exponente crece como k^8 en el rango k del módulo (enunciado Lean; en la Tabla 2 del paper aparece k^4 dentro de log m*, y al elevar al cuadrado sale k^8). ML-KEM y ML-DSA fijan n = 256 y escalan la seguridad solo con k (2, 3, 4 y 4, 6, 8): la única dirección en que el algoritmo se degrada más rápido. CIRG estima que 2^1000 operaciones cuánticas quedan «muy por debajo» del costo contra ML-KEM-512 y ML-DSA-44; Cloudflare escribe que a los niveles desplegados «ni siquiera es realmente quasi-polinomial», es exponencial.

Los precedentes (Rainbow y SIKE 2022, Chen 2024, HAWK 2026) siguen un patrón: los ataques prácticos se resolvieron dentro del calendario de NIST, sin comunicados de emergencia; los asintóticos o fallidos no tuvieron reacción oficial. Nov-dic de 2026 rompe el patrón: en seis días hablaron CIRG, NCSC, Cloudflare, NSA/ONCD/CISA, ocho (hoy nueve) empresas, BSI y ANSSI; dos hojas de ruta se adelantaron (Cloudflare de 2029 a 2027; OpenAI y Anthropic al primer semestre de 2027) y hubo reacción bursátil de dos dígitos. Clave analítica: coexisten dos choques, (S1) un resultado público, asintótico y verificable sobre retículas estructuradas, y (S2) hallazgos no divulgados sobre criptografía desplegada (curvas elípticas, según prensa e inferencias) que motivan el aviso de la NSA. Las respuestas los mezclan; el artículo debe separarlos. No existe análisis académico de estas respuestas (arXiv, SSRN, ePrint al 13-dic); la ventana de novedad es corta.

## 2. Antecedentes técnicos

### 2.1 Qué parámetro escala y por qué k^8 es la «dirección lenta»

FIPS 203: n = 256, q = 3329, k = 2, 3, 4. FIPS 204: n = 256, q = 8 380 417, (k, l) = (4,4), (6,5), (8,7) [S, consistente entre implementaciones; confirmar en las tablas de NIST]. Rango entero kn = 512, 768, 1024 en ML-KEM.

Derivación propia: la Tabla 2 acota los pasos por 2^{C log² m*} con m* = ⌈(2n)^{Ck²} 2^{Ck⁴}⌉; log m* ≈ Ck² log(2n) + Ck⁴, cuyo cuadrado tiene término dominante C²k⁸, que es lo que `ModuleLWETheorem` recoge como 2^{c·rank⁸·log²n}. A n fijo, pasar de k = 2 a k = 4 multiplica el exponente por 256, mientras la seguridad core-SVP de Kyber crece casi linealmente con kn (118, 182, 256 bits clásicos en la especificación de ronda 3 [M]). Peikert: «much worse than exponential» en k; Debris-Alazard: super-exponencial a n fijo. El paper admite instancias con Z-rango > 2^10400 para ML-KEM-512 y una cota de probabilidad que «excede 1» para ML-DSA; los enunciados Lean exigen n ≥ 2^29 y 2^30, umbrales que `departures.md` reconoce que el paper no nombra.

### 2.2 Ataques previos a retículas estructuradas

| Ataque | Año | Objetivo | ¿GRH u otra hipótesis? | Impacto en parámetros reales |
|---|---|---|---|---|
| Eisenträger, Hallgren, Kitaev, Song (STOC 2014) | 2014 | Grupo de unidades, cuántico poli-tiempo, vía HSP continuo en R^n | Ninguna en el abstract [S] | Ninguno; herramienta base |
| Biasse, Song (SODA 2016) | 2016 | Grupo de clases y PIP, cuántico poli-tiempo, vía S-unidades | GRH [M] | Ninguno; habilita CDPR |
| Cramer, Ducas, Peikert, Regev (Eurocrypt 2016; ePrint 2015/313) | 2016 | Generador corto de un ideal principal en ciclotómicos de potencia de primo; con Biasse-Song, Ideal-SVP principal con factor 2^{Õ(√n)} | Heurística h⁺ pequeño; GRH heredado | Rompió Smart-Vercauteren y Soliloquy; nada sobre Ring/Module-LWE |
| Cramer, Ducas, Wesolowski (Eurocrypt 2017; ePrint 2016/885) | 2017 | Ideal-SVP en ideales arbitrarios, factor exp(Õ(√n)), relaciones de Stickelberger | «Hipótesis número-teórica plausible» y GRH [P abstract] | Solo Ideal-SVP; Ducas, Plançon, Wesolowski (Crypto 2019) [M]: factor irrelevante a n prácticos |
| Pellet-Mary, Hanrot, Stehlé (Eurocrypt 2019; ePrint 2019/215) | 2019 | Approx-SVP en ideales con preproceso 2^{Õ(n)}; intercambio tiempo/aproximación (parámetro α) | Heurístico, no uniforme [P abstract]; cotas en α por verificar | Ideal-SVP; no toca Module-LWE |
| MATZOV (abr-2022, Zenodo 6412487) | 2022 | Ataque dual mejorado: Kyber, Saber, Dilithium | Heurísticas dual-sieve, cuestionadas por Ducas-Pulles (Crypto 2023) | Concreto: IR 8413-upd1 reconoce que los tres Kyber «caen ligeramente por debajo» si no se cuenta el costo de memoria [P]; Carrier et al. (ePrint 2022/1750): 3.5/11.9/12.3 bits [S]; parámetros sin cambio |
| Chen (ePrint 2024/555) | 2024 | LWE no estructurado, cuántico poli-tiempo | Error en el paso 9 (Wu, Vidick), reconocido el 18-abr | Ninguno; aun correcto no rompía Kyber [S] |
| HAWK (retiro 29-jul-2026) | 2026 | Firma de retícula, ronda 3 de firmas adicionales; recuperación de clave asistida por IA | No aplica | Retiro; no afecta ML-KEM/ML-DSA [S] |
| Anthropic, Paper 1 (30-nov-2026) | 2026 | SVP/SIVP/CVP en módulos de rango k ≤ log^{O(1)} n, Module-LWE/SIS, NTRU; ideales ciclotómicos con factor n^{O(1)} | Ninguna (Lean sin conjeturas); constantes «muy grandes» | Nulo a n = 256 por k^8; CIRG: > 2^1000 [P] |

Cotas concretas: Albrecht, Player, Scott, J. Math. Cryptol. 9(3), 2015, DOI 10.1515/jmc-2015-0046, y el Lattice Estimator (github.com/malb). Categoría 1: 2^143 puertas; Kyber-512 de ronda 3 se estimaba entre 2^135.5 y 2^165.5 según el modelo de costo [S].

Lección: ningún ataque a retículas estructuradas ha alterado un parámetro estandarizado; el cambio de η en Kyber fue preventivo. El resultado de 2026 cae en «impacto nulo» y produjo la mayor reacción institucional.

## 3. Antecedentes institucionales

### 3.1 Tres precedentes

**Rainbow.** Beullens publicó ePrint 2022/214 el 25-feb-2022 y lo anunció en pqc-forum; el equipo (Ding) propuso el 26-feb subir parámetros [S]. NIST no emitió comunicado; la decisión llegó en el calendario previsto, IR 8413 del 5-jul-2022: «Lacking confidence in its security, NIST did not select Rainbow» [P]. Reacción formal: 130 días, sin cambio de calendario.

**SIKE.** Castryck y Decru avisaron al equipo el 22-jul-2022 y publicaron el 30-jul (ePrint 2022/975), 25 días después de que SIKE avanzara a la ronda 4 [S]. NIST habló por prensa (Moody, IEEE Spectrum 19-ago-2022): «our process was designed to allow for attacks and breaks» [P vía Spectrum]. La eliminación formal consta en IR 8545 (mar-2025): «SIKE is an insecure KEM, and it has been eliminated from the NIST PQC project»; los proponentes «recommended against its further use» [P]. La selección de HQC (11-mar-2025) como complemento «basado en un problema subyacente distinto» es la respuesta estructural. No encontré comunicado de BSI o ANSSI sobre SIKE o Rainbow; su respuesta fue doctrinal (hibridación obligatoria en ANSSI; TR-02102 en BSI) [ausencia de evidencia].

**Chen.** Publicado el 10-abr-2024; error reconocido el 18-abr. Autocorrección comunitaria; sin declaración de NIST; FIPS 203/204/205 salieron el 13-ago-2024 según lo previsto.

### 3.2 Nov-dic 2026: cronología con sellos

| Fecha | Actor | Acto | Fuente |
|---|---|---|---|
| mediados nov | Anthropic | Papers enviados por adelantado a Peikert y otros (taller MIT) | Spectrum 8-dic [S] |
| 30-nov | Anthropic | Cuatro papers en `anthropics/formal-math/lattices` | [P] |
| 30-nov | CIRG (21 miembros) | Continuar la transición; nivel más alto; híbridos de matemáticas distintas; agilidad; estandarizar alternativas; que los laboratorios compartan intentos fallidos; «reasonable to expect that the attack will be improved» | cirg.org [P] |
| 30-nov | Peikert | Hilo en X: costo «(ultra-)galactic» | [S] |
| 1-dic | NCSC (Whitehouse) | «does not represent a threat» a ML-KEM/ML-DSA; «advice ... remains unchanged»; foco 2031; agilidad | [P] |
| 1-dic | Cloudflare | «purely theoretical»; «billions of logical qubits»; 73 % del tráfico humano ya PQ | [P] |
| 1-dic (PDF) / 2-dic (prensa) | NSA | PP-26-4956: «immediately accelerate»; seis acciones; CNSA 2.0; RFC 10024; motivo: «newly disclosed cryptographic discoveries affecting systems currently in use»; no nombra algoritmo ni a Anthropic | [S; PDF 403] |
| 2-dic | ONCD, NSA, CISA | Avances que «do not present an immediate and widespread threat» | CSA [S] |
| 2-dic (03:18 UTC 3-dic) | Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle | Dos frases: apoyar la guía de EE.UU., migrar a NIST PQC «as soon as possible». Anthropic lista hoy a Meta como noveno; la prensa dice ocho [discrepancia] | [P] |
| 2-dic | NCSC | «urgent action»: prioridades antes del 1-ene-2031; responde a la NSA | [P] |
| 3-dic | BSI (Plattner) | «keine unmittelbare und großflächige Gefährdung»; si la IA avanza, plazos «deutlich verkürzt»; no nombra a Anthropic | [P] |
| 3-dic | Cloudflare | Project Quantum Leap: 2029 a 2027; «AI-accelerated research has given us a second reason»; cita a ONCD/NSA/CISA, no a Anthropic; PQC obligatoria a proveedores | [P] |
| 3-dic | Mercado | NET +13.2 %; PANW, CRWD, ZS +13 a 14 %; SEALSQ y Arqit +30 % premercado | [S] |
| 3-dic | NCSC (The Record) | Hallazgo separado «new and valid», «not in the same ballpark», «no immediate threat»; por canales clasificados | [S] |
| 4-dic | ANSSI | Sin «menace opérationnelle immédiate»; mantiene 2030; hibridación; agilidad; cualificación 2027/2028 | [S] |
| 5-dic | OpenAI y Anthropic | Debilidades «in the underlying mathematics», «aren't an immediate threat», «do not affect NIST's post-quantum standards», sin relación con los papers; sin métodos; migración propia al primer semestre de 2027 | [P] |
| 6-dic | Ethereum Foundation | BN254 «should now be treated as insecure», atacante clásico | [S] |
| 7-8 dic | NYT (vía The Block) | Curvas elípticas; Anthropic en octubre, OpenAI replicó en noviembre | [S, anónimas] |
| 9-dic | Anthropic | Amplía salvaguardas contra criptoanálisis | [S] |
| al 13-dic | NIST | Nada en CSRC después del 27-oct (IR 8547) | [P] |

Marco de plazos: EO 14412 (22-jun-2026; claves PQ en sistemas de alto impacto al 31-dic-2030, firmas 2031, resto 2035; OMB M-26-15) [S]; CNSA 2.0 (nuevas adquisiciones NSS desde 1-ene-2027, retiro 2030, total 2031) [S]; NCSC 2028/2031/2035; ANSSI 2030.

### 3.3 Contraste

Rainbow y SIKE: ataque práctico, respuesta procedimental, sin cambio de plazos. Chen: ataque fallido, silencio. 2026: ataque sin efecto concreto, respuesta en horas y coordinada, con adelanto de plazos privados. Hipótesis central: la aceleración responde a S2 y usa S1 como ocasión pública. Indicio: el aviso NSA y Project Quantum Leap no mencionan a Anthropic; CIRG, NCSC y Cloudflare del 1-dic responden solo a S1.

## 4. Literatura de gestión y política

**Crypto-agilidad.** NIST CSWP 39, final 19-dic-2025, upd1 29-jun-2026 [P listado]; CSWP 15 (2021) [M]; ETSI TR 103 619 (2020) y TR 104 016 (2024) [P listado]; ANSSI «views on crypto agility» [S]; Ott, Peikert et al., arXiv 1909.07353. La definición de NIST (capacidad de reemplazar y adaptar algoritmos) sirve como variable de resultado: quién tenía agilidad y pudo adelantar plazos.

**HNDL y el teorema de Mosca** (IEEE S&P 16(5), 2018 [M]): migrar si x + y > z. En 2026, z se acorta por descubrimiento algorítmico y no por hardware, caso que la literatura casi no modela.

**Adopción.** Cloudflare Radar: < 3 % a inicios de 2024, > 60 % en feb-2026, 73 % el 1-dic-2026 (conexiones humanas) [P]; orígenes ~18 % [S]. ISACA 2025: 5 % con estrategia; Gartner 2026: 51 % de CISOs sin actividad, retrasar pilotos tras 2027 eleva el costo 200 %; DigiCert 2026: 87 % planea, 7 % desplegó [S]. Joseph et al., Nature 605:237-243 (2022), es la referencia de gestión.

**Event studies.** Telang y Wattal, IEEE TSE 33(8), 2007: una vulnerabilidad anunciada cuesta 0.6 % de valor al proveedor [S]; Campbell et al. 2003; Cavusoglu et al. 2004 [M]; Durumeric et al., «The Matter of Heartbleed», IMC 2014: top 500 parcheado en 48 h, 3 % vulnerable a los dos meses, notificar elevó el parcheo 47 % [S]. En 2026 el signo se invierte: los proveedores de seguridad subieron; esto apunta a un choque de demanda regulatoria.

**Economía de estándares.** Teece, Research Policy 15(6):285-305 (1986): el valor lo captura el dueño de activos complementarios; los operadores con agilidad (Cloudflare) convierten la alerta en ventaja. Tassey, Research Policy 29(4-5):587-602 (2000): estándares como infraestructura con contenido de bien público; Blind (Edward Elgar, 2004) [M]; Gordon y Loeb (2002) y opciones reales [M] para «agilidad como opción».

**Gobernanza de la divulgación.** La nota de Cloud Security Alliance (3-dic) es el único análisis estructurado: la secuencia habitual (publicación, revisión, deliberación) se invirtió; la analogía con la divulgación coordinada falla en tres puntos (no hay parche, no hay fin de embargo, los descubridores son empresas de IA cuya herramienta es el modelo). Punto de partida, no trabajo académico.

## 5. Antecedentes 2026 y novedad

Estado de las fuentes: primarias para CIRG, NCSC, Cloudflare, BSI, Anthropic y NIST; solo secundarias para NSA (PDF 403), ONCD/NSA/CISA, ANSSI, Peikert, Whitehouse 3-dic, NYT y mercado.

La declaración del 5-dic no nombra curvas ni RSA; dice que las debilidades «han existido siempre», no afectan los estándares PQC de NIST y no se relacionan con los papers de retículas. La atribución a ECC viene del NYT (anónimas), de la inferencia de Valsorda a partir del inventario del aviso NSA (todas las curvas salvo P-384 y P-521) y del aviso sobre BN254. Es hipótesis documentada, no hecho.

Novedad: ninguna publicación académica sobre las respuestas. arXiv 2611.41407 y 2605.24542 mencionan CIRG o la gobernanza de pasada; el resto son notas de proveedores y blogs. Tampoco hay literatura sobre un resultado «galáctico», de autoría de IA y verificado por máquina pero no registrado ni revisado por pares, como detonante de política pública.

## 6. Plan del artículo y datos

**Título de trabajo.** «From galactic to governance: institutional responses to AI-discovered asymptotic attacks on post-quantum standards (Nov-Dec 2026)», con núcleo técnico breve: la sección 2.1 ampliada con `Cases.lean` y `departures.md` sobre FIPS 203/204.

**Pregunta.** ¿Por qué un resultado sin efecto en parámetros produjo la respuesta más rápida y coordinada del proceso PQC, y qué parte corresponde a un segundo choque no divulgado?

**Diseño.** Caso comparado (Rainbow, SIKE, Chen, HAWK, 2026) con tres variables: tiempo a la primera respuesta oficial, cambio de calendario, cambio de doctrina (híbridos, diversidad, agilidad). Más un event study diario (1 a 9-dic) sobre NET, PANW, CRWD, ZS, SEALSQ, Arqit con control sectorial.

**Datos.**
1. Sellos primarios: commit inicial en `anthropics/formal-math`; cirg.org/statements/1; ids de Peikert (2127543051232907656 y siguientes); PDF NCSC 1-dic y su `modified` 3-dic; ruta del PDF NSA (1-dic) frente a prensa (2-dic); metadatos de Cloudflare; hora UTC de la declaración empresarial.
2. Hojas de ruta antes y después: Cloudflare, OpenAI, Anthropic; verificar Apple, Google, Microsoft, Amazon, Oracle, Meta; Radar diario. Firmantes: ocho frente a nueve.
3. Doctrina: EO 14412, OMB M-26-15, CNSA 2.0, NCSC timelines (ago-2026), avis ANSSI, TR-02102, IR 8547.
4. Entrevistas: CIRG (Peikert, Micciancio, Stephens-Davidowitz, Heninger); Cloudflare (Westerbaan, Aumasson); NCSC (Whitehouse); NIST (Moody); BSI y ANSSI; Anthropic (Weis); Valsorda y Bernstein como críticos; autores de la nota CSA. Preguntas: qué sabían y cuándo; qué choque motivó cada acto; qué cambió.

**Venue.** Journal of Cybersecurity (OUP): «Perspectives» y política interdisciplinaria, mejor ajuste. Technology Analysis & Strategic Management si el eje es estándares y estrategia de proveedores. IEEE Security & Privacy para una versión corta y temprana. Computers & Security para la variante con agilidad como opción real.

## 7. Riesgos

1. Conflación de choques: si el hallazgo sobre ECC se divulga, parte de las respuestas se reatribuye; diseñar para absorberlo.
2. Secreto: NSA, NCSC y las empresas no publicarán el sustento de S2; las entrevistas pueden rendir poco.
3. Secundarias: NSA, ONCD/CISA, ANSSI, Peikert y mercado; conseguir los PDF por Wayback o correo.
4. Base de confianza de S1: enunciados escritos por IA, equivalencia juzgada por «lectores IA», sin reconstrucción independiente; la prueba formal prueba el Lean, no el inglés. La dependencia en k puede mejorar (CIRG, Peikert); fechar las afirmaciones.
5. Independencia percibida de CIRG (anunciado por un investigador de Anthropic, según CyberScoop) y acceso previo de miembros a los papers; tratarlo como dato.
6. Reacción bursátil confundida con macro y con el propio anuncio de Cloudflare. No citar arXiv 2605.17412 (Luo).
7. Posición propia: el proyecto estudia la procedencia de resultados de IA; declararlo.

## 8. Fuentes

Primarias abiertas: cirg.org/statements/1/; ncsc.gov.uk (statement 1-dic; urgent action 2-dic); blog.cloudflare.com/pq-is-still-safe/ y /project-quantum-leap/; bsi.bund.de Pressemitteilung 261203; anthropic.com/news/joint-statement-post-quantum-cryptography y /joint-statement-cryptography; csrc.nist.gov PQC news; NIST.IR.8413-upd1 (texto con pdftotext); IR 8545 (vía tex2e.github.io); CSWP 39; ePrint 2016/885, 2019/215, 2022/214 (abstracts; PDF 403); Zenodo 6412487; degruyterbrill jmc-2015-0046; ideas.repec.org (Tassey; Joseph et al.); spectrum.ieee.org (2022 SIKE; 8-dic-2026); labs.cloudsecurityalliance.org (3-dic); techcrunch 5-dic; cnbc 6-dic; helpnetsecurity 7-dic; therecord.media; venturebeat; lemondeinformatique; quantumcomputingreport; securitybrief.com.au; paddo.dev/blog/hurry-and-hedge.

Solo vistas en búsqueda: media.defense.gov/2026/Dec/01/2004039413 (403); nsa.gov 4662430 (403); cyber.gouv.fr avis 4-dic (vacía); x.com/ChrisPeikert/status/2127543051232907656; x.com/ethereumfndn/status/2129579712187949567; theblock.co (NYT); fastcompany.com/91650570 (403); cacm.acm.org SIKE (403); unusualwhales, gurufocus; arXiv 2611.41407, 2605.24542, 1909.07353; hawk-sign.info, 4m4.it; encuestas ISACA, Gartner, DigiCert, IDC vía prensa.

[M] por verificar: Mosca 2018; CSWP 15; Blind 2004; Gordon-Loeb 2002; Campbell 2003; Cavusoglu 2004; Ducas-Plançon-Wesolowski 2019; core-SVP de Kyber ronda 3; GRH exacta en Biasse-Song y EHKS.
