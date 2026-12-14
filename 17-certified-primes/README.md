# Artículo 17 — Generación certificada de primos a tamaños criptográficos

Estado 13-dic-2026: `paper/main.md` en **versión 0.5, borrador para revisión del autor** (esqueleto del
mismo día ya rellenado; el aviso «CONDICIONADO» se retiró: la recomendación final sigue a las mediciones).

## Qué hay

- `paper/main.md` — artículo completo (abstract, 6 secciones, certificado real de 512 bits, 4 tablas,
  referencias). `paper/check_style.py` — verificador de estilo de la serie (0 problemas).
- `code/maurer_gen.py` — construcción de Maurer (1995) con cadena de Pocklington y exportador MBN-cert/0.1.
  `--bench` genera 512/1024/2048/4096 bits × 5 semillas.
- `code/verify_mbn.py` — verificador independiente (no importa nada del generador; base de confianza:
  aritmética entera + Pocklington 1914 + división por tentativa).
- `code/test_tamper.py` — 10 manipulaciones rechazadas + 1 alteración que debe aceptarse (a+1 sigue siendo testigo).
- `code/bach_route.py` → `bach_route.json`/`.log` — ruta (i): conteo exacto de bases de Bach por criba,
  tiempos de exponenciación, corridas completas a 512 y 1024 bits, extrapolación a 2048.
- `code/baseline_probable.py` → `baseline_probable.json`/`.log` — línea base Miller–Rabin con rondas de la
  Tabla B.1 de FIPS 186-5 y `sympy.randprime`.
- `code/extract_pdf_text.py` — extractor de texto de PDFs descargados; correr con `python -I`.
- `certs/` — 20 certificados `maurer_<bits>_seed<s>.json`, `bench_generate.csv/.log`, `verify.log`.
- `downloads/` — datos NO confiables (no ejecutar): FIPS 186-5 (PDF + .txt), HAC cap. 4 y bibliografía
  (PDF + .txt), escaneo de Maurer 1995 (sin texto).

## Pendientes para el autor

- Tres marcas `[VERIFY: Zenodo DOI]` en las referencias a los artículos 1, 5 y 8 de la serie.
- Medir la ruta (iii) (ECPP) si se instala PARI/GP (`primecert`, `primecertisvalid`); hoy está estimada.
- Decidir si se recorta la prosa (≈7,000 palabras sin tablas ni certificado) hacia las 6,000 del objetivo.
- Espejo en el repositorio público (`najera-aimath`) y nombre de carpeta.
