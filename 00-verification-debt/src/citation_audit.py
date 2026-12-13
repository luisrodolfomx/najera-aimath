#!/usr/bin/env python
"""Audit of the internal-citation parser (Corpus A), for the robustness section of the article.

Usage: python src/citation_audit.py <path_to_openai_math_sparse_clone> <processed_dir>
Standard library only. Reads preprints/*/build/*.{tex,bib}; never executes corpus files.
Writes <processed_dir>/citation_audit.json and <processed_dir>/edges_augmented.csv.

Three questions:
 1. Source coverage: which current manuscripts ship no LaTeX, a wrapper plus bibliography only, or the body text.
 2. Precision: for a fixed random sample of 30 edges, is the OAI key a genuine bibliography entry for the target,
    and, when the body is shipped, is that entry cited in the body (with context for manual reading)?
 3. Recall: bibliography entries that link to a corpus preprint by URL without an OAI key (missed by the parser).
"""
import sys, os, re, csv, json, random
from collections import Counter, defaultdict

clone, proc = sys.argv[1], sys.argv[2]
PRE = os.path.join(clone, 'preprints')
DATE_RE = r'-(January|February|March|April|May|June|July|August|September|October|November|December)-(\d{1,2})-(\d{4})$'
stem = lambda s: re.sub(DATE_RE, '', s)
OAI_RE = r'OAI:([A-Za-z0-9.\-]+?)(?=[\s,}\]\)]|$)'          # identical to build_dataset.py
URL_RE = r'github\.com/openai/math/blob/main/preprints/([^/\s}]+)/'
CITE_RE = r'\\(?:cite|citep|citet|citealp|citealt|textcite|parencite|autocite)[a-z*]*(?:\[[^\]]*\])*\{([^}]*)\}'

def rd(p):
    with open(p, encoding='utf-8', errors='replace') as f: return f.read()
def files(slug):
    b = os.path.join(PRE, slug, 'build'); out = []
    if not os.path.isdir(b): return out
    for root, _, fs in os.walk(b):
        for fn in fs:
            if fn.endswith(('.tex', '.bib')): out.append(os.path.join(root, fn))
    return sorted(out)
def strip_bib(t): return re.sub(r'\\begin\{thebibliography\}.*?\\end\{thebibliography\}', '', t, flags=re.S)
def bib_entries(p, t):
    """Bibliography entries: @-records in .bib files, \\bibitem blocks in .tex files."""
    if p.endswith('.bib'): return [e for e in re.split(r'\n(?=@)', t) if e.lstrip().startswith('@')]
    return [e for e in re.split(r'(?=\\bibitem)', t) if e.startswith(r'\bibitem')]
def entry_key(e):
    m = re.match(r'@\w+\{([^,]+),', e.strip()) or re.match(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}', e)
    return m.group(1).strip() if m else None

M = list(csv.DictReader(open(os.path.join(proc, 'manuscripts.csv'), encoding='utf-8')))
E = list(csv.DictReader(open(os.path.join(proc, 'edges.csv'), encoding='utf-8')))
cur = [r for r in M if r['status'] == 'current']
slugs = {r['slug'] for r in cur}; wave = {r['slug']: r['wave'] for r in M}; fam = {r['slug']: r['family_id'] for r in M}
Eset = {(e['source'], e['target']) for e in E}

# ---------- 1. source coverage ----------
cov = {}; cov_wave = defaultdict(Counter)
for r in cur:
    fs = files(r['slug'])
    if not fs: cls = 'no_latex'
    else:
        ncite = sum(len(re.findall(r'\\cite', strip_bib(rd(p)))) for p in fs if p.endswith('.tex'))
        cls = 'body_shipped' if ncite >= 1 else 'bibliography_only'
    cov[r['slug']] = cls; cov_wave[r['wave']][cls] += 1
coverage = {'counts': dict(Counter(cov.values())), 'by_wave': {w: dict(c) for w, c in sorted(cov_wave.items())},
            'edges_with_body_shipped_source': sum(1 for e in E if cov.get(e['source']) == 'body_shipped'),
            'no_latex_cited_internally': sum(1 for r in cur if cov[r['slug']] == 'no_latex' and int(r['internal_cites_in']) > 0),
            'no_latex_formalized': sum(1 for r in cur if cov[r['slug']] == 'no_latex' and r['formalized_main_result'] == '1')}

# ---------- 2. precision sample ----------
rng = random.Random(20261213)
sample = rng.sample(E, 30)
prec = []
for e in sample:
    s, t = e['source'], e['target']; ts = stem(t)
    keys = set(); entry_kind = None
    for p in files(s):
        t_ = rd(p)
        for ent in bib_entries(p, t_):
            if re.search(r'OAI:' + re.escape(ts), ent):
                k = entry_key(ent)
                if k: keys.add(k)
                entry_kind = 'bib' if p.endswith('.bib') else 'bibitem'
    body_cites = []; 
    if cov.get(s) == 'body_shipped':
        for p in files(s):
            if not p.endswith('.tex'): continue
            body = strip_bib(rd(p))
            for m in re.finditer(CITE_RE, body):
                if any(k.strip() in keys for k in m.group(1).split(',')):
                    body_cites.append(re.sub(r'\s+', ' ', body[max(0, m.start() - 200):m.end() + 40]))
    prec.append({'source': s, 'target': t, 'entry_found': bool(keys), 'entry_kind': entry_kind, 'bibkeys': sorted(keys),
                 'source_ships_body': cov.get(s) == 'body_shipped', 'body_citations': len(body_cites), 'contexts': body_cites[:3]})
precision = {'seed': 20261213, 'n': 30, 'entry_found': sum(p['entry_found'] for p in prec),
             'source_ships_body': sum(p['source_ships_body'] for p in prec),
             'body_cited_given_body_shipped': sum(1 for p in prec if p['source_ships_body'] and p['body_citations'] > 0),
             'edges': prec}

# ---------- 3. recall: URL-only bibliography entries ----------
missed = []; dup_entries = 0; oai_entries = 0
for r in cur:
    s = r['slug']
    for p in files(s):
        t_ = rd(p)
        for ent in bib_entries(p, t_):
            if not re.search(URL_RE, ent): continue
            if 'OAI:' in ent: oai_entries += 1; continue
            for m in re.finditer(URL_RE, ent):
                tgt = m.group(1)
                if stem(tgt) == stem(s): continue
                if tgt not in slugs: missed.append({'source': s, 'target': tgt, 'status': 'target_not_current'}); continue
                if (s, tgt) in Eset: dup_entries += 1; continue
                missed.append({'source': s, 'target': tgt, 'status': 'new_edge', 'same_family': fam[s] == fam[tgt], 'wave': wave[s]})
new_edges = sorted({(m['source'], m['target']) for m in missed if m['status'] == 'new_edge'})
recall = {'bibliography_entries_with_url_and_oai_key': oai_entries, 'url_only_entries_duplicating_an_oai_edge': dup_entries,
          'url_only_entries_target_not_current': sum(1 for m in missed if m['status'] == 'target_not_current'),
          'new_edges': len(new_edges), 'new_edges_by_wave': dict(Counter(wave[s] for s, _ in new_edges)),
          'new_edges_same_family': sum(1 for s, t in new_edges if fam[s] == fam[t]),
          'manuscripts_with_new_out_edges': len({s for s, _ in new_edges}), 'new_edge_list': [list(x) for x in new_edges]}

with open(os.path.join(proc, 'edges_augmented.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['source', 'target', 'detector'])
    for e in E: w.writerow([e['source'], e['target'], 'oai_key'])
    for s, t in new_edges: w.writerow([s, t, 'url_only'])
json.dump({'coverage': coverage, 'precision': precision, 'recall': recall}, open(os.path.join(proc, 'citation_audit.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(json.dumps(coverage, indent=1)); print(json.dumps({k: v for k, v in precision.items() if k != 'edges'}, indent=1)); print(json.dumps({k: v for k, v in recall.items() if k != 'new_edge_list'}, indent=1))
for p in prec:
    print('-', p['source'][:50], '->', p['target'][:50], '| entry', p['entry_found'], p['entry_kind'], '| body', p['source_ships_body'], p['body_citations'])
