# Cover letter (draft) and submission checklist

## Cover letter (Research Policy; adapt the first paragraph for Quantitative Science Studies or Scientometrics)

Dear Editors,

Please consider the enclosed manuscript, "Verification debt in machine-generated mathematics: provenance, release regimes and trust in the OpenAI and Anthropic corpora (October to December 2026)", for publication as a research article.

Between October and December 2026 two artificial-intelligence laboratories released hundreds of machine-generated mathematical results, including claimed proofs of the Riemann hypothesis, the abc conjecture and Schanuel's conjecture. The manuscript treats these releases as a natural experiment in how a scientific system absorbs knowledge produced faster than it can be understood. It builds a reproducible dataset from the three public sources, introduces an internal provenance graph and a per-result measure of exposure to unverified dependencies, and compares three release regimes. The main findings are that formal-verification coverage depends strongly on the unit of analysis, that the corpus increasingly builds on its own unverified outputs (the claimed proof of the Riemann hypothesis rests on twenty-nine earlier machine-generated manuscripts), and that the two laboratories released paired results within hours of each other while one of them disclaimed priority.

The manuscript speaks to the journal's interest in the organisation of research, the economics of discovery and the governance of emerging technologies. All data and code are public and released with the article. The work has not been published elsewhere and is not under consideration by another journal. The author used an AI assistant for data-extraction scripts, literature search and drafting under his direction, as declared in the manuscript; no AI system is an author.

Suggested reviewers: scholars of the science of science and of formal verification (to be completed by the author).

Yours sincerely,

M. en C. Luis Rodolfo Nájera Ramírez
Universidad Tecnológica Latinoamericana en Línea (UTEL) and Sisvox Soft México

## Target venues, in order

| Venue | Fit | Format | Notes |
|---|---|---|---|
| Research Policy (Elsevier) | Innovation studies, science policy; the race and complementary-asset framing | Word or PDF; "Your Paper Your Way"; references author-year | Highest prestige in the field; long review; consider a shorter "Research note" variant |
| Quantitative Science Studies (MIT Press, open access) | Scientometrics, citation networks, provenance | PDF/LaTeX; APA-like references | Fast, open, strong fit for the dependency-graph core |
| Scientometrics (Springer) | Same as above | Word or LaTeX | Larger volume; good fallback |
| Technological Forecasting and Social Change | Technology governance | Word | Fit for the regimes and policy sections |
| Preprint: arXiv cs.DL (cross-list cs.CY, math.HO) | Timestamp and visibility | LaTeX source (paper/out/main.tex + figures) | New submitters may need an endorsement; alternatives for an immediate timestamp: SSRN, Zenodo (DOI) |

## Checklist before submission

1. Fill in the corresponding-author e-mail and ORCID in the title block of paper/main.md and rebuild (python src/build_paper.py paper/main.md paper/out).
2. Read the whole PDF once; check every number against data/processed/summary.json and waves.csv.
3. Re-run the novelty search on the day of submission (openai/math audits, Laufer, borism, arXiv cs.DL and math.HO) and update Section 2.2 if new audits appeared.
4. Decide whether to shorten to a research note (about 4,000 words) for Research Policy, or keep the full article for QSS.
5. Add two or three suggested reviewers.
6. Upload the data package (data/processed, data/raw/SNAPSHOT.txt, src/) to Zenodo and cite the DOI in "Data and code availability".
7. For arXiv: compile paper/out/main.tex on Overleaf (LuaLaTeX or pdfLaTeX; figures in figures/), fix any overfull tables, obtain endorsement if asked.
8. Keep the AI-use declaration; most journals now require it and reject AI authorship.
9. Press: prepare a 300-word plain-language summary in Spanish and English with the three headline numbers (26 percent, 27.4 versus 1.3, 29 dependencies of the Riemann proof).
