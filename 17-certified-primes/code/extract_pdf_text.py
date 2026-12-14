"""Extract text from a downloaded PDF (untrusted data) to a .txt next to it.
Run with python -I (isolated: nothing is imported from the PDF's folder or the cwd);
the user site-packages are added explicitly so that pypdf can be imported.
Usage: python -I extract_pdf_text.py <pdf> [<pdf> ...]"""
import site
import sys
sys.path.append(site.getusersitepackages())
import pypdf  # noqa: E402

for path in sys.argv[1:]:
    r = pypdf.PdfReader(path)
    out = path + ".txt"
    with open(out, "w", encoding="utf-8") as f:
        for i, page in enumerate(r.pages):
            f.write(f"\n=== PAGE {i+1} ===\n")
            f.write(page.extract_text() or "")
    print(out, len(r.pages), "pages")
