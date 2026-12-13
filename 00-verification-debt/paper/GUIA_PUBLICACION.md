# Guía de publicación (13-dic-2026)

Para: Luis Rodolfo Nájera Ramírez. Qué hacer con los artículos del repo, en qué orden y por qué. Marcas: [V] verificado en la fuente el 13-dic; [S] fuente secundaria; [M] de memoria, confirmar.

## 1. Cómo publican hoy los científicos en matemáticas e informática (2026)

1. **Preprint primero, revista después.** En matemáticas, informática teórica y ciencia de la ciencia la norma desde hace años es subir el preprint (arXiv) el mismo día o antes de enviar a la revista. El preprint fija la prioridad con fecha pública; la revista aporta la revisión por pares y el crédito curricular. Los dos caminos corren en paralelo, no en serie.
2. **Código y datos en un repositorio público con DOI.** GitHub o GitLab para el código, Zenodo (CERN) para el DOI de cada versión. Sin esto, hoy un artículo empírico o algorítmico no es creíble.
3. **Difusión después del preprint, nunca antes.** Hilo en X o LinkedIn, blog propio, Mathstodon, el Zulip de Lean para lo formal, y prensa solo cuando hay un documento público y fechado al que apuntar. En 2026 la propia noticia matemática nace en GitHub: OpenAI y Anthropic publicaron sus resultados sin revista. Nuestro artículo 0 mide el costo de ese modelo, así que nosotros debemos cumplir con las dos cosas: preprint abierto y revisión.
4. **Declaración de IA obligatoria y autoría humana.** Ninguna revista acepta a la IA como autora; todas piden declarar su uso. Elsevier (Research Policy) pide una declaración separada al enviar, encima de las referencias, con herramienta y propósito [V]. Lo que vale es que el autor humano responde de cada enunciado; nuestros textos ya lo dicen.

## 2. Dónde publicar, artículo por artículo

| # | Artículo | Preprint (días) | Revista (meses) | Repositorio público |
|---|---|---|---|---|
| 0 | Deuda de verificación | SSRN (Elsevier lo acepta) y arXiv cs.DL o cs.CY; Zenodo con DOI | Research Policy (Elsevier, JCR Q1 en gestión e innovación: el mejor para tu doctorado); alternativa Quantitative Science Studies (MIT Press, acceso abierto) | `najera-aimath/00-verification-debt`: dataset, pipeline, figuras |
| 3 | Forma normal de MZV | arXiv math.NT con cruce a cs.SC, cuanto antes por riesgo de que Hirose o Seki lo publiquen; Zenodo el mismo día | ACM Communications in Computer Algebra (rápido, formato corto) o Journal of Symbolic Computation con la implementación; Journal of Number Theory si se prefiere teoría pura | `03-mzv-normal-form`: nota, código, certificados HHN |
| 2 | PIT explícito + HN_C ∈ AM | ECCC (el repositorio estándar de complejidad; revisión editorial ligera) y arXiv cs.CC | Information Processing Letters (Elsevier, notas cortas) o columna en SIGACT News | `02-pit-hn-corollaries`: nota y script de parámetros |
| 1 | Kit NT-GRH | arXiv cs.DS y math.NT; Zenodo | Olympiads in Informatics vol. 21 (revista de la IOI, conferencia IOI 2027 en Alemania; sin costo; llamado anual) para la versión pedagógica; ACM CCA para la técnica | `01-ntgrh-kit`: código Python y C++, bases, benchmarks |
| 5 | Ledger Which GRH | arXiv math.NT; Zenodo con el dataset | ACM CCA (software); Mathematics of Computation (nota) solo con los lemas; Journal of Mathematical Cryptology (parte cripto) | `05-which-grh-ledger`: CSV auditado |
| 6 | Árbitro de Sun | arXiv cs.CC o math.AG | SIAM J. Matrix Analysis si hay cálculo; si no, nota en arXiv | `06-sun-arbiter`: verificador y log |
| 4 | Gobernanza PQC | SSRN y arXiv cs.CR | Journal of Cybersecurity (Oxford, acceso abierto, Perspectives) | `04-pqc-governance`: cronología y matriz |
| 13 | Ledger RSA y ECC | ePrint de la IACR y arXiv cs.CR | Journal of Mathematical Cryptology o IACR Communications in Cryptology; versión corta en IEEE Security & Privacy; Viewpoint en CACM | `13-rsa-ecc-ledger` |
| 8 | Test de cero | arXiv cs.SC | ISSAC 2027 (short) o JSC | `08-zero-test` |
| 14 | Syllabus de la IOI | arXiv cs.CY | Olympiads in Informatics vol. 21 | `14-ioi-syllabus-audit` |

## 3. El obstáculo real: la endosación de arXiv

Desde diciembre de 2025 (matemáticas) y enero de 2026 (todas las áreas), un autor nuevo solo recibe endosación automática si tiene correo institucional **y** ya fue autor de un artículo aceptado en arXiv en esa sección; si no, necesita la endosación personal de un autor establecido en cada categoría (math.NT, cs.CC, cs.DL son endosaciones distintas) [V, blog de arXiv 10-dic-2025 y resumen de enero de 2026]. Un correo de Gmail no sirve; el correo de UTEL tampoco alcanza por sí solo. Además arXiv limita a dos envíos por mes por autor desde el 1-oct-2026 [M, de nuestras memorias].

Qué hacer esta semana: (a) pedir endosación a dos o tres personas que conozcas con artículos en arXiv (colegas de la IOI México, profesores de ESCOM-IPN o UNAM con publicaciones en math.NT o cs.CC; el sistema envía un código por correo y el endosante lo confirma en un minuto); (b) mientras llega, Zenodo da DOI inmediato sin endosación y fija la fecha; (c) ECCC para la nota 2 no requiere endosación, solo el envío por su formulario y una revisión editorial de pocos días; (d) SSRN para los artículos 0 y 4 tampoco requiere endosación.

## 4. ¿Publicar directo en prensa, en git y en tus páginas?

**Sí a git y a tus páginas, con tres condiciones.** Primero, que exista un DOI de Zenodo por versión (y arXiv cuando haya endosación), porque la comunidad cita DOIs, no páginas personales, y el DOI fija prioridad. Segundo, que cada PDF diga en la portada «preprint, no revisado por pares, versión X, fecha». Tercero, que el repositorio público tenga licencia (CC BY 4.0 textos, MIT código), `CITATION.cff` y un README por artículo con el estado (borrador, preprint, enviado, aceptado).

- **GitHub público `najera-aimath` con espejo en GitLab:** es la pieza central; se integra con Zenodo para emitir un DOI por release.
- **luisrodolfo.com:** la página académica personal con la lista de artículos, cada uno con su DOI, PDF y resumen en español. Es donde deben apuntar la prensa y tu CV.
- **sisvox.mx:** una entrada de blog en español que enlace al DOI y a tu página, sin alojar ahí el PDF como fuente primaria (la fuente primaria debe ser el DOI). Así Sisvox se asocia a la investigación sin que parezca material corporativo. (Regla de la casa: publicar PDF en sisvox.mx/docs solo si lo pides; aquí lo estás pidiendo, pero recomiendo el enlace al DOI.)

**Prensa: sí, pero después del preprint y con cuidado.** Ya tenemos `paper/press_summary.md` (ES y EN). Orden recomendado: preprint con DOI → hilo en X y LinkedIn con el enlace → nota a los contactos de ciencia (El País Ciencia, Xataka, Expansión, Gaceta Politécnica del IPN, comunicación de UTEL) → Quanta o Nature News solo con el artículo 0, que es el que tiene una historia. Dos reglas: decir siempre «preprint, sin revisión por pares», y no exagerar los corolarios (los posts satíricos que revisamos castigan justo eso). Lo que mejor viaja en prensa es el artículo 0 (los datos), el ledger RSA y ECC (Bitcoin, NSA, «no hay vulnerabilidad demostrada») y el kit (olimpiadas).

**Lo que no sustituye a la revista.** Para el doctorado en UTEL y para el SNII de la SECIHTI cuentan artículos en revistas indexadas (JCR o Scopus); los preprints y los repositorios suman visibilidad y prioridad, no puntos. Por eso el plan es ambos caminos a la vez.

## 5. Secuencia concreta

1. Hoy: crear ORCID (gratis, 5 minutos), cuenta en Zenodo (con GitHub), cuenta en arXiv y pedir endosaciones; decidir el nombre del repositorio público.
2. Esta semana: subir a Zenodo y GitHub los artículos 0, 3 y 2 en su versión extendida (v0.8 / v0.2), con DOI; enviar la nota 2 a ECCC; enviar el 0 a Research Policy; escribir a Hirose por cortesía antes de que la nota 3 salga en arXiv (dos párrafos: qué observamos, que su trabajo es el 90 por ciento, que agradeceremos comentarios).
3. Al tener endosación: arXiv de 3 (math.NT), 2 (cs.CC) y 0 (cs.DL).
4. Después del preprint: hilo, blog en luisrodolfo.com, entrada en sisvox.mx, notas de prensa.
5. Mes 1 a 2: kit (1), ledger (5), Sun (6) y PQC (4) por el mismo circuito; el 1 y el 14 apuntan al llamado 2027 de Olympiads in Informatics cuando se publique en ioinformatics.org (el de 2026 pedía artículos de investigación de 8 a 15 páginas [V]).

## 6. Tipografía y versión final

En esta máquina no hay LaTeX y la instalación quedó bloqueada. El generador produce `main.tex` (clase article, Latin Modern, amsmath) y un DOCX/PDF de lectura con Cambria y Cambria Math. Para la versión final: subir la carpeta `out/` (main.tex y figuras) a Overleaf con tu cuenta y compilar; el PDF de Overleaf es el que va a arXiv, Zenodo y las revistas (Elsevier y ACM aceptan también el DOCX).
