#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Sincroniza los artículos finales con (1) el repo público najera-aimath y (2) los PDF de la
sección Investigación de luisrodolfo.com. Solo copia: no hace git ni deploy.

    python src/sync_public.py            # copia todo lo que exista
"""
import os
import shutil

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = r"C:\Users\wwwlu\najera-aimath"
SITE_PDF = r"C:\Users\wwwlu\luisrodolfo-com\public\investigacion\pdf"

# slug público, carpeta del paper (md + out/ + out_es/), nombre de PDF en el sitio (EN, ES)
ART = [
    ("00-verification-debt", "paper", "00-verification-debt-en.pdf", "00-deuda-verificacion-es.pdf"),
    ("03-mzv-normal-form", "notes/mzv_normal_form", "03-mzv-normal-form-en.pdf", "03-mzv-forma-normal-es.pdf"),
    ("02-pit-hn-corollaries", "notes/pit_hn_corollaries", "02-pit-hn-en.pdf", "02-pit-hn-es.pdf"),
    ("01-ntgrh-kit", "papers/01_kit_ntgrh/paper", "01-ntgrh-kit-en.pdf", None),
    ("05-which-grh-ledger", "papers/05_ledger_which_grh/paper", "05-which-grh-ledger-en.pdf", None),
    ("06-sun-arbiter", "papers/06_arbitro_sun/paper", "06-sun-arbiter-en.pdf", None),
    ("04-pqc-governance", "papers/04_pqc_gobernanza/paper", "04-pqc-governance-en.pdf", None),
    ("08-zero-test", "notes/zero_test_exp_log/paper", "08-zero-test-en.pdf", None),
    ("15-subset-sum-arbiter", "papers/15_subset_sum_049/paper", "15-subset-sum-arbiter-en.pdf", None),
]
# carpetas de código/datos/cartas que también se refrescan (origen -> nombre en el repo público)
EXTRA = {
    "00-verification-debt": [("src", "src"), ("data/processed", "data"), ("figures", "figures")],
    "03-mzv-normal-form": [("notes/mzv_normal_form/code", "code")],
    "01-ntgrh-kit": [("papers/01_kit_ntgrh/code", "code"), ("papers/01_kit_ntgrh/data", "data")],
    "05-which-grh-ledger": [("papers/05_ledger_which_grh/data", "data"), ("papers/05_ledger_which_grh/letters", "letters")],
    "06-sun-arbiter": [("papers/06_arbitro_sun/code", "code"), ("papers/06_arbitro_sun/data", "data")],
    "04-pqc-governance": [("papers/04_pqc_gobernanza/data", "data")],
    "08-zero-test": [("notes/zero_test_exp_log/code", "code"), ("src/prototypes/zero_test", "zero_test")],
    "15-subset-sum-arbiter": [("papers/15_subset_sum_049/code", "code"), ("papers/15_subset_sum_049/notes", "notes")],
}
SKIP_DIRS = {"__pycache__", "sources", "results"}
SKIP_FILES = {"GUIA_PUBLICACION.md", "cover_letter_and_checklist.md"}


def copytree(src, dst):
    n = 0
    for r, ds, fs in os.walk(src):
        ds[:] = [d for d in ds if d not in SKIP_DIRS and not d.startswith("_")]
        for f in fs:
            if f.endswith((".pyc", ".tar.gz")) or f in SKIP_FILES:
                continue
            s = os.path.join(r, f)
            d = os.path.join(dst, os.path.relpath(s, src))
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(s, d)
            n += 1
    return n


def main():
    os.makedirs(SITE_PDF, exist_ok=True)
    for slug, pd, pdf_en, pdf_es in ART:
        base = os.path.join(SRC, pd)
        if not os.path.isdir(base):
            print("falta", pd)
            continue
        pdst = os.path.join(PUB, slug, "paper")
        os.makedirs(pdst, exist_ok=True)
        for f in os.listdir(base):
            p = os.path.join(base, f)
            if os.path.isfile(p) and f.endswith(".md") and f not in SKIP_FILES:
                shutil.copy2(p, os.path.join(pdst, f))
        for sub, tag, site_name in (("out", "en", pdf_en), ("out_es", "es", pdf_es)):
            o = os.path.join(base, sub)
            if not os.path.isdir(o):
                continue
            for f in ("main.pdf", "main.tex", "main.docx"):
                src = os.path.join(o, f)
                if os.path.exists(src):
                    shutil.copy2(src, os.path.join(pdst, "main_%s%s" % (tag, os.path.splitext(f)[1])))
            if site_name and os.path.exists(os.path.join(o, "main.pdf")):
                shutil.copy2(os.path.join(o, "main.pdf"), os.path.join(SITE_PDF, site_name))
        for ex, name in EXTRA.get(slug, []):
            n = copytree(os.path.join(SRC, ex), os.path.join(PUB, slug, name))
        print("ok", slug)
    print("sitio:", sorted(os.listdir(SITE_PDF)))


if __name__ == "__main__":
    main()
