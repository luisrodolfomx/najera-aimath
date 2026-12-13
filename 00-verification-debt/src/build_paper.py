#!/usr/bin/env python
"""Build LaTeX and DOCX (and PDF through Word) from paper/main.md.

Usage: python src/build_paper.py paper/main.md paper/out
Markdown subset: '% ' title lines (3), '## ' and '### ' headings, paragraphs, pipe tables,
**bold**, *italic*, `code`, and a final '## Figure captions' section whose
'**Figure N.** caption' lines are turned into figure environments / docx figures.
"""
import sys, os, re, subprocess

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
root = os.path.dirname(os.path.dirname(os.path.abspath(src)))
figdir = os.path.join(root, 'figures')
text = open(src, encoding='utf-8').read().replace('\r\n', '\n')
lines = text.split('\n')

# ---------- parse ----------
title = [l[2:].strip() for l in lines[:3] if l.startswith('% ')]
AUTHOR_EMAIL = 'www.luisrodolfo@gmail.com'  # Luis, 13-dic-2026: va en la línea de autor
AUTHOR_ORCID = '0009-0008-7239-9969'  # Luis, 13-dic-2026
title = [t.replace('[email]', AUTHOR_EMAIL + '. ORCID: ' + AUTHOR_ORCID).replace('[correo]', AUTHOR_EMAIL + '. ORCID: ' + AUTHOR_ORCID) for t in title]
body = lines[3:]
blocks = []           # (kind, payload)
i = 0
while i < len(body):
    l = body[i]
    if l.startswith('## '):
        blocks.append(('h1', l[3:].strip())); i += 1
    elif l.startswith('### '):
        blocks.append(('h2', l[4:].strip())); i += 1
    elif l.startswith('|'):
        rows = []
        while i < len(body) and body[i].startswith('|'):
            rows.append([c.strip() for c in body[i].strip().strip('|').split('|')]); i += 1
        rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r)]
        blocks.append(('table', rows))
    elif l.strip() == '':
        i += 1
    else:
        para = []
        while i < len(body) and body[i].strip() != '' and not body[i].startswith('#') and not body[i].startswith('|'):
            para.append(body[i].strip()); i += 1
        blocks.append(('p', ' '.join(para)))

# split off figure captions
caps = {}
main_blocks = []
in_caps = False
for k, v in blocks:
    if k == 'h1' and (v.lower().startswith('figure captions') or v.lower().startswith('pies de figura')):
        in_caps = True; continue
    if in_caps and k == 'p':
        m = re.match(r'\*\*Figur[ea] (\d+)\.\*\*\s*(.*)', v)
        if m: caps[int(m.group(1))] = m.group(2)
        continue
    main_blocks.append((k, v))
FIGFILES = {1: 'fig1_timeline', 2: 'fig2_exposure', 3: 'fig3_waves', 4: 'fig4_ancestry', 5: 'fig5_hubs'}

# ---------- LaTeX ----------
UNI = {'≠': r'$\neq$', '≥': r'$\geq$', '≤': r'$\leq$', '→': r'$\to$', 'ω': r'$\omega$', 'ℓ²': r'$\ell^2$', '−': '--', '×': r'$\times$',
       '≈': r'$\approx$', '∪': r'$\cup$', '⁴': r'$^4$', '⇒': r'$\Rightarrow$', '–': '--', '—': '---', '“': '``', '”': "''", '‘': '`', '’': "'",
       '…': r'\ldots{}', '·': r'$\cdot$', '∞': r'$\infty$',
       # símbolos fuera de math que pdflatex (inputenc utf8) no conoce: se mapean a comandos
       'ℂ': r'$\mathbb{C}$', 'ℚ': r'$\mathbb{Q}$', 'ℕ': r'$\mathbb{N}$', 'ℝ': r'$\mathbb{R}$', 'ℤ': r'$\mathbb{Z}$', '𝔽': r'$\mathbb{F}$',
       '∀': r'$\forall$', '∃': r'$\exists$', '⟨': r'$\langle$', '⟩': r'$\rangle$', '∧': r'$\wedge$', '∨': r'$\vee$', '¬': r'$\neg$',
       '⊗': r'$\otimes$', '⊕': r'$\oplus$', '⊠': r'$\boxtimes$', '∈': r'$\in$', '∉': r'$\notin$', '⊂': r'$\subset$', '⊆': r'$\subseteq$', '⊴': r'$\trianglelefteq$',
       '⌈': r'$\lceil$', '⌉': r'$\rceil$', '⌊': r'$\lfloor$', '⌋': r'$\rfloor$', '∏': r'$\prod$', '∑': r'$\sum$', '√': r'$\surd$', '∖': r'$\setminus$', '∅': r'$\emptyset$',
       '≡': r'$\equiv$', '≅': r'$\cong$', '↠': r'$\twoheadrightarrow$', '↦': r'$\mapsto$', '⇔': r'$\Leftrightarrow$', '∘': r'$\circ$', '∂': r'$\partial$', '∫': r'$\int$',
       '∼': r'$\sim$', '∤': r'$\nmid$', '∣': r'$\mid$', '∥': r'$\parallel$', '⊥': r'$\perp$', 'ℓ': r'$\ell$', '✓': r'$\checkmark$', '✗': r'$\times$', '±': r'$\pm$',
       'α': r'$\alpha$', 'β': r'$\beta$', 'γ': r'$\gamma$', 'δ': r'$\delta$', 'ε': r'$\varepsilon$', 'ζ': r'$\zeta$', 'η': r'$\eta$', 'θ': r'$\theta$', 'κ': r'$\kappa$', 'λ': r'$\lambda$',
       'μ': r'$\mu$', 'ν': r'$\nu$', 'ξ': r'$\xi$', 'π': r'$\pi$', 'ρ': r'$\rho$', 'σ': r'$\sigma$', 'τ': r'$\tau$', 'φ': r'$\varphi$', 'χ': r'$\chi$', 'ψ': r'$\psi$',
       'Γ': r'$\Gamma$', 'Δ': r'$\Delta$', 'Θ': r'$\Theta$', 'Λ': r'$\Lambda$', 'Π': r'$\Pi$', 'Σ': r'$\Sigma$', 'Φ': r'$\Phi$', 'Ψ': r'$\Psi$', 'Ω': r'$\Omega$',
       '⁰': r'$^{0}$', '¹': r'$^{1}$', '²': r'$^{2}$', '³': r'$^{3}$', '⁵': r'$^{5}$', '⁶': r'$^{6}$', '⁷': r'$^{7}$', '⁸': r'$^{8}$', '⁹': r'$^{9}$', '⁻': r'$^{-}$', 'ⁿ': r'$^{n}$', 'ᶜ': r'$^{c}$',
       '₀': r'$_{0}$', '₁': r'$_{1}$', '₂': r'$_{2}$', '₃': r'$_{3}$', '₄': r'$_{4}$', '₅': r'$_{5}$', '₆': r'$_{6}$', '₇': r'$_{7}$', '₈': r'$_{8}$', '₉': r'$_{9}$',
       '′': r"$'$", '″': r"$''$", '⸫': r'$\therefore$'}
def tex_escape(s):
    s = s.replace('\\', r'\textbackslash{}')
    for a, b in [('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_'), ('$', r'\$'), ('{', r'\{'), ('}', r'\}'), ('~', r'\textasciitilde{}'), ('^', r'\textasciicircum{}')]:
        s = s.replace(a, b)
    s = re.sub(r'(\S)\u0332', r'\\underline{\1}', s)
    s = re.sub(r'(\S)\u0304', r'$\\bar{\1}$', s)
    for a, b in UNI.items(): s = s.replace(a, b)
    return s
def tex_inline(s):
    # protect code spans and inline math ($...$) first; math passes through untouched
    parts = re.split(r'(`[^`]*`|\$[^$\n]+\$)', s)
    outp = []
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p) >= 2:
            outp.append(r'\texttt{' + tex_escape(p[1:-1]) + '}')
        elif p.startswith('$') and p.endswith('$') and len(p) >= 3:
            outp.append(p)
        else:
            p = tex_escape(p)
            p = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', p)
            p = re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', r'\\emph{\1}', p)
            p = re.sub(r'(https?://[^\s\)]+)', lambda m: r'\url{' + m.group(1).replace(r'\_', '_').replace(r'\%', '%').replace(r'\#', '#').replace(r'\&', '&') + '}', p)
            outp.append(p)
    return ''.join(outp)

abs_open = False
tex = [r'\documentclass[11pt,a4paper]{article}', r'\usepackage[utf8]{inputenc}', r'\usepackage[T1]{fontenc}', r'\usepackage{lmodern}', r'\usepackage{amsmath,amssymb}',
       r'\usepackage[margin=2.5cm]{geometry}', r'\usepackage{graphicx}', r'\usepackage{booktabs}', r'\usepackage{tabularx}', r'\usepackage{ltablex}', r'\usepackage{array}',
       r'\usepackage[hyphens]{url}', r'\usepackage[colorlinks=true,linkcolor=black,citecolor=black,urlcolor=blue!50!black]{hyperref}', r'\usepackage{setspace}', r'\usepackage{caption}',
       r'\captionsetup{font=small,labelfont=bf}', r'\keepXColumns', r'\setlength{\parskip}{4pt}', r'\graphicspath{{../../figures/}{../figures/}{figures/}}',
       r'\title{' + tex_inline(title[0]) + '}', r'\author{' + tex_inline(title[1]) + r'\\[4pt] \small ' + tex_inline(title[2]) + '}', r'\date{December 2026}',
       r'\begin{document}', r'\maketitle', r'\onehalfspacing']
figcount = 0
def flush_fig(n):
    return [r'\begin{figure}[htbp]', r'\centering', r'\includegraphics[width=\linewidth]{' + FIGFILES[n] + '.pdf}', r'\caption{' + tex_inline(caps.get(n, '')) + '}', r'\label{fig:' + str(n) + '}', r'\end{figure}']
pending_figs = set()
for k, v in main_blocks:
    if k == 'h1':
        low = v.lower()
        if low.startswith('abstract') or low.startswith('resumen'):
            tex.append(r'\begin{abstract}'); abs_open = True; continue
        if low.startswith('references') or low.startswith('referencias'):
            tex.append(r'\section*{References}'); tex.append(r'\begin{list}{}{\setlength{\leftmargin}{1.5em}\setlength{\itemindent}{-1.5em}}'); ref_mode = True; continue
        if abs_open: tex.append(r'\end{abstract}'); abs_open = False
        m = re.match(r'(\d+)\.\s+(.*)', v)
        tex.append(r'\section' + ('' if m else '*') + '{' + tex_inline(m.group(2) if m else v) + '}')
    elif k == 'h2':
        m = re.match(r'(\d+\.\d+)\s+(.*)', v)
        tex.append(r'\subsection{' + tex_inline(m.group(2) if m else v) + '}')
    elif k == 'table':
        rows = v; ncol = len(rows[0])
        caption = None
        if tex and (tex[-1].startswith(r'\textbf{Table') or tex[-1].startswith(r'\textbf{Tabla')):
            caption = tex.pop()
        colspec = 'l' + 'X' * (ncol - 1) if ncol > 2 else 'lX'
        if ncol >= 5: colspec = 'l' + 'X' * (ncol - 1)
        tex.append(r'\begin{table}[htbp]\small')
        if caption:
            m = re.match(r'\\textbf\{Tabl[ea] (\d+)\.\}\s*(.*)', caption)
            tex.append(r'\caption{' + (m.group(2) if m else caption) + '}')
        tex.append(r'\begin{tabularx}{\linewidth}{' + colspec + '}'); tex.append(r'\toprule')
        tex.append(' & '.join(tex_inline(c) for c in rows[0]) + r' \\'); tex.append(r'\midrule')
        for r in rows[1:]: tex.append(' & '.join(tex_inline(c) for c in r) + r' \\')
        tex.append(r'\bottomrule'); tex.append(r'\end{tabularx}'); tex.append(r'\end{table}')
    elif k == 'p':
        if v.startswith('**Keywords:**') or v.startswith('**Palabras clave:**'):
            if abs_open: tex.append(r'\end{abstract}'); abs_open = False
            tex.append(r'\noindent ' + tex_inline(v)); continue
        if v.startswith('**Table ') or v.startswith('**Tabla '):
            tex.append(tex_inline(v)); continue
        if v.startswith(r'\* '):
            tex.append(r'{\small ' + tex_inline(v[3:]) + '}'); continue
        if 'ref_mode' in globals() and ref_mode:
            tex.append(r'\item ' + tex_inline(v)); continue
        tex.append(tex_inline(v)); tex.append('')
        for n in re.findall(r'Figur[ea] (\d)', v):
            n = int(n)
            if n not in pending_figs and n in FIGFILES:
                pending_figs.add(n); tex.extend(flush_fig(n))
if 'ref_mode' in globals() and ref_mode: tex.append(r'\end{list}')
tex.append(r'\end{document}')
open(os.path.join(out, 'main.tex'), 'w', encoding='utf-8').write('\n'.join(tex))
print('LaTeX written:', os.path.join(out, 'main.tex'))
if '--solo-tex' in sys.argv: sys.exit(0)

# ---------- DOCX ----------
try:
    import docx
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print('python-docx missing; DOCX skipped'); sys.exit(0)
d = docx.Document()
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import RGBColor
BODY_FONT = 'Cambria'
def _set_font(style, name, size, bold=None, italic=None, color=None):
    style.font.name = name; style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for k in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(k), name)
    if bold is not None: style.font.bold = bold
    if italic is not None: style.font.italic = italic
    if color is not None: style.font.color.rgb = RGBColor(*color)
st = d.styles['Normal']; _set_font(st, BODY_FONT, 11)
st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.12
for lvl, size in ((0, 17), (1, 13), (2, 11.5)):
    hs = d.styles['Title' if lvl == 0 else 'Heading %d' % lvl]; _set_font(hs, BODY_FONT, size, bold=True, color=(0, 0, 0))
    hs.paragraph_format.space_before = Pt(14 if lvl else 0); hs.paragraph_format.space_after = Pt(6); hs.paragraph_format.keep_with_next = True
    hs.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER if lvl == 0 else WD_ALIGN_PARAGRAPH.LEFT
    if lvl == 0:
        bdr = hs.element.get_or_add_pPr().find(qn('w:pBdr'))
        if bdr is not None: hs.element.get_or_add_pPr().remove(bdr)
for sec in d.sections:
    sec.left_margin = sec.right_margin = Cm(2.5); sec.top_margin = sec.bottom_margin = Cm(2.5)
    short = re.sub(r'[:.].*$', '', title[0]).strip()[:80]
    hp = sec.header.paragraphs[0]; hp.text = short; hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for r in hp.runs: r.font.size = Pt(8.5); r.font.name = BODY_FONT; r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run(); fr.font.size = Pt(9); fr.font.name = BODY_FONT
    for tag, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if tag:
            el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), tag); fr._r.append(el)
        else:
            el = OxmlElement('w:instrText'); el.set(qn('xml:space'), 'preserve'); el.text = txt; fr._r.append(el)
THEOREM_RE = re.compile(r'^\*\*(Theorem|Lemma|Corollary|Proposition|Definition|Remark|Conjecture|Teorema|Lema|Corolario|Proposición|Definición|Observación|Conjetura)\b[^*]*\*\*')
# ---- inline LaTeX math -> readable Unicode (for the DOCX/PDF reading copy only; the .tex keeps the real math) ----
_MATH_ALPH = {'mathbb': {'Q': 'ℚ', 'Z': 'ℤ', 'R': 'ℝ', 'C': 'ℂ', 'N': 'ℕ', 'F': '𝔽', 'P': 'ℙ', 'A': '𝔸', 'H': 'ℍ'},
              'mathcal': {'A': '𝒜', 'B': 'ℬ', 'C': '𝒞', 'D': '𝒟', 'H': 'ℋ', 'I': 'ℐ', 'L': 'ℒ', 'M': 'ℳ', 'O': '𝒪', 'P': '𝒫', 'Z': '𝒵', 'S': '𝒮', 'N': '𝒩'},
              'mathfrak': {'m': '𝔪', 'p': '𝔭', 'g': '𝔤'}}
_MATH_CMD = {'zeta': 'ζ', 'pi': 'π', 'alpha': 'α', 'beta': 'β', 'gamma': 'γ', 'delta': 'δ', 'epsilon': 'ε', 'varepsilon': 'ε', 'eta': 'η', 'theta': 'θ', 'kappa': 'κ',
             'lambda': 'λ', 'mu': 'μ', 'nu': 'ν', 'xi': 'ξ', 'rho': 'ρ', 'sigma': 'σ', 'tau': 'τ', 'phi': 'φ', 'varphi': 'φ', 'chi': 'χ', 'psi': 'ψ', 'omega': 'ω',
             'Delta': 'Δ', 'Gamma': 'Γ', 'Theta': 'Θ', 'Lambda': 'Λ', 'Pi': 'Π', 'Sigma': 'Σ', 'Omega': 'Ω', 'Phi': 'Φ', 'Psi': 'Ψ',
             'to': '→', 'rightarrow': '→', 'twoheadrightarrow': '↠', 'hookrightarrow': '↪', 'Rightarrow': '⇒', 'Leftrightarrow': '⇔', 'leftrightarrow': '↔', 'mapsto': '↦', 'colon': ':',
             'leq': '≤', 'le': '≤', 'geq': '≥', 'ge': '≥', 'neq': '≠', 'ne': '≠', 'approx': '≈', 'equiv': '≡', 'cong': '≅', 'sim': '∼', 'simeq': '≃', 'propto': '∝', 'll': '≪', 'gg': '≫',
             'in': '∈', 'notin': '∉', 'ni': '∋', 'subseteq': '⊆', 'subset': '⊂', 'supseteq': '⊇', 'supset': '⊃', 'cup': '∪', 'cap': '∩', 'setminus': '∖', 'emptyset': '∅', 'varnothing': '∅',
             'otimes': '⊗', 'oplus': '⊕', 'bigoplus': '⊕', 'times': '×', 'cdot': '·', 'cdots': '⋯', 'ldots': '…', 'dots': '…', 'vdots': '⋮', 'circ': '∘', 'pm': '±', 'mp': '∓', 'ast': '∗',
             'sum': '∑', 'prod': '∏', 'int': '∫', 'infty': '∞', 'partial': '∂', 'nabla': '∇', 'forall': '∀', 'exists': '∃', 'neg': '¬', 'wedge': '∧', 'vee': '∨', 'land': '∧', 'lor': '∨',
             'mid': '|', 'nmid': '∤', 'parallel': '∥', 'perp': '⊥', 'langle': '⟨', 'rangle': '⟩', 'lceil': '⌈', 'rceil': '⌉', 'lfloor': '⌊', 'rfloor': '⌋', 'square': '□', 'ell': 'ℓ', 'hbar': 'ℏ',
             'sqrt': '√', 'log': 'log', 'ln': 'ln', 'exp': 'exp', 'dim': 'dim', 'deg': 'deg', 'max': 'max', 'min': 'min', 'gcd': 'gcd', 'det': 'det', 'ker': 'ker', 'lim': 'lim', 'sup': 'sup', 'inf': 'inf',
             'quad': ' ', 'qquad': '  ', ',': ' ', ';': ' ', '!': '', ' ': ' ', 'left': '', 'right': '', 'big': '', 'Big': '', 'bigl': '', 'bigr': '', 'displaystyle': '', 'textstyle': ''}
_SUP = str.maketrans('0123456789+-=()ni', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ')
_SUB = str.maketrans('0123456789+-=()aehijklmnoprstuvx', '₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ')
def _brace_arg(s, i):
    """s[i] == '{'; return (content, index after matching '}')."""
    depth = 0; j = i
    while j < len(s):
        if s[j] == '{': depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0: return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)
def unimath(m):
    m = m.strip('$')
    m = re.sub(r'\\(mathbb|mathcal|mathfrak)\{([^{}])\}', lambda x: _MATH_ALPH[x.group(1)].get(x.group(2), x.group(2)), m)
    m = re.sub(r'\\(mathrm|mathsf|mathit|mathbf|boldsymbol|text|operatorname|textrm|mathbb|mathcal|mathfrak)\{([^{}]*)\}', r'\2', m)
    m = re.sub(r'\\overline\{([^{}]*)\}', lambda x: x.group(1) + '\u0304', m)
    m = re.sub(r'\\(tilde|hat|bar|vec)\{([^{}]*)\}', lambda x: x.group(2) + {'tilde': '\u0303', 'hat': '\u0302', 'bar': '\u0304', 'vec': '\u20d7'}[x.group(1)], m)
    m = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'(\1)/(\2)', m)
    m = re.sub(r'\\([A-Za-z]+|[,;! ])', lambda x: _MATH_CMD.get(x.group(1), x.group(1)), m)
    out = []; i = 0
    while i < len(m):
        ch = m[i]
        if ch in '^_' and i + 1 < len(m):
            if m[i + 1] == '{': arg, i = _brace_arg(m, i + 1)
            else: arg = m[i + 1]; i += 2
            arg = unimath(arg)
            tbl = _SUP if ch == '^' else _SUB
            if all(c in (('0123456789+-=()ni') if ch == '^' else '0123456789+-=()aehijklmnoprstuvx') for c in arg) and arg:
                out.append(arg.translate(tbl))
            else:
                out.append(('^' if ch == '^' else '_') + '(' + arg + ')' if len(arg) > 1 else ('^' if ch == '^' else '_') + arg)
            continue
        if ch in '{}': i += 1; continue
        out.append(ch); i += 1
    return re.sub(r' {2,}', ' ', ''.join(out))
def add_runs(par, s):
    parts = re.split(r'(\*\*.+?\*\*|(?<!\*)\*(?!\*).+?(?<!\*)\*(?!\*)|`[^`]*`|\$[^$\n]+\$)', s)
    for p in parts:
        if not p: continue
        if p.startswith('**'): r = par.add_run(p[2:-2]); r.bold = True
        elif p.startswith('`'): r = par.add_run(p[1:-1]); r.font.name = 'Consolas'
        elif p.startswith('$') and p.endswith('$') and len(p) >= 3: r = par.add_run(unimath(p)); r.italic = True; r.font.name = 'Cambria Math'
        elif p.startswith('*'): r = par.add_run(p[1:-1]); r.italic = True
        else: par.add_run(p)
h = d.add_heading(title[0], 0); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
pa = d.add_paragraph(); pa.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = pa.add_run(title[1]); r.bold = True
pa = d.add_paragraph(title[2]); pa.alignment = WD_ALIGN_PARAGRAPH.CENTER
done_figs = set(); ref_mode = False
for k, v in main_blocks:
    if k == 'h1':
        d.add_heading(re.sub(r'\$[^$\n]+\$', lambda x: unimath(x.group(0)), v), 1); ref_mode = v.lower().startswith('references') or v.lower().startswith('referencias')
    elif k == 'h2':
        d.add_heading(re.sub(r'\$[^$\n]+\$', lambda x: unimath(x.group(0)), v), 2)
    elif k == 'table':
        rows = v; t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Light Grid Accent 1'
        for ri, r in enumerate(rows):
            for ci, c in enumerate(r):
                cell = t.cell(ri, ci); cell.text = ''; par = cell.paragraphs[0]; add_runs(par, c)
                for run in par.runs: run.font.size = Pt(9); run.bold = run.bold or ri == 0
        d.add_paragraph()
    elif k == 'p':
        par = d.add_paragraph()
        if ref_mode: par.paragraph_format.left_indent = Cm(1.27); par.paragraph_format.first_line_indent = Cm(-1.27); par.paragraph_format.space_after = Pt(4)
        add_runs(par, v[3:] if v.startswith(r'\* ') else v)
        if THEOREM_RE.match(v):
            par.paragraph_format.space_before = Pt(4)
            for run in par.runs:
                if not run.bold: run.italic = True
        for n in re.findall(r'Figur[ea] (\d)', v):
            n = int(n)
            if n not in done_figs and n in FIGFILES:
                done_figs.add(n)
                d.add_picture(os.path.join(figdir, FIGFILES[n] + '.png'), width=Cm(15.5))
                d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
                cp = d.add_paragraph(); cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rr = cp.add_run(('Figura %d. ' if 'Figura' in text else 'Figure %d. ') % n); rr.bold = True; rr.font.size = Pt(9); rc = cp.add_run(caps.get(n, '')); rc.font.size = Pt(9)
docx_path = os.path.join(out, 'main.docx'); d.save(docx_path); print('DOCX written:', docx_path)

# ---------- PDF via Word ----------
try:
    import win32com.client, pythoncom
    pythoncom.CoInitialize()
    word = win32com.client.DispatchEx('Word.Application'); word.Visible = False; word.DisplayAlerts = 0
    doc = word.Documents.Open(os.path.abspath(docx_path), ReadOnly=True)
    pdf = os.path.abspath(os.path.join(out, 'main.pdf'))
    # if the target is locked (open in a viewer), write a timestamped file instead of blocking on a dialog
    try:
        if os.path.exists(pdf): os.rename(pdf, pdf)
    except OSError:
        import time; pdf = os.path.abspath(os.path.join(out, time.strftime('main_%Y%m%d_%H%M.pdf')))
    doc.SaveAs2(pdf, FileFormat=17); doc.Close(False); word.Quit(); print('PDF written:', pdf)
except Exception as e:
    print('PDF via Word failed:', e)
