#!/usr/bin/env python
"""Corpus A (openai/math): provenance and verification dataset.

Usage: python -I src/build_dataset.py <path_to_openai_math_sparse_clone> <out_dir>
Standard library only. Reads CONTENTS.md, history.md, lean/formalization.yaml,
preprints/*/README.md and preprints/*/build/*.{tex,bib}. Never executes corpus files.
"""
import sys, os, re, json, csv, datetime as dt
from collections import defaultdict, Counter

corpus, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
PRE = os.path.join(corpus, 'preprints')
MONTHS = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July',
                                      'August', 'September', 'October', 'November', 'December'], 1)}
DATE_RE = r'(January|February|March|April|May|June|July|August|September|October|November|December)-(\d{1,2})-(\d{4})$'

def read(p):
    with open(p, encoding='utf-8', errors='replace') as f:
        return f.read()

def slug_date(slug):
    m = re.search('-' + DATE_RE, slug)
    return dt.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2))) if m else None

def slug_stem(slug):
    return re.sub('-' + DATE_RE, '', slug)

def wave(d):
    if d is None: return 'unknown'
    if d <= dt.date(2026, 10, 7): return 'R1'
    if d <= dt.date(2026, 10, 29): return 'R2'
    if d <= dt.date(2026, 11, 30): return 'R3'
    if d <= dt.date(2026, 12, 6): return 'R4'
    return 'R5'
WAVE_LABEL = {'R1': 'R1 (6-7 Oct)', 'R2': 'R2 (26-29 Oct)', 'R3': 'R3 (23-24 Nov)', 'R4': 'R4 (4 Dec)', 'R5': 'R5 (12 Dec)'}

# ---------- manuscripts on disk ----------
dirs = sorted(d for d in os.listdir(PRE) if os.path.isdir(os.path.join(PRE, d)))
readme = {}
for d in dirs:
    p = os.path.join(PRE, d, 'README.md')
    readme[d] = read(p) if os.path.exists(p) else ''

# ---------- CONTENTS.md: families and current manuscripts ----------
contents = read(os.path.join(corpus, 'CONTENTS.md'))
families = {}
fam_of = {}
title_of = {}
cur_fam = None
for line in contents.splitlines():
    m = re.search(r'\*\*(\d{3})\.\s+(.*?)\*\*\s*(.*)$', line)
    if m:
        cur_fam = int(m.group(1))
        families[cur_fam] = {'family_id': cur_fam, 'title': m.group(2).rstrip('.'),
                             'lean_doc': '[Lean](lean/docs/' in line, 'manuscripts': []}
        continue
    for mm in re.finditer(r'\[([^\]]+)\]\(preprints/([^/\)]+)/[^\)]+\.pdf\)', line):
        slug = mm.group(2)
        if cur_fam is not None:
            families[cur_fam]['manuscripts'].append(slug)
            fam_of[slug] = cur_fam
            title_of[slug] = mm.group(1)
current = set(fam_of)

# ---------- status ----------
withdrawn = {d for d in dirs if re.search(r'withdrawn', readme[d], re.I) and d not in current}
status = {}
for d in dirs:
    if d in current: status[d] = 'current'
    elif d in withdrawn: status[d] = 'withdrawn'
    else: status[d] = 'superseded'
# successor map: superseded/withdrawn stem -> current slug with same stem (latest date)
by_stem = defaultdict(list)
for d in dirs: by_stem[slug_stem(d)].append(d)
successor = {}
for stem, ds in by_stem.items():
    cur = [x for x in ds if x in current]
    if cur:
        tgt = max(cur, key=lambda s: slug_date(s) or dt.date.min)
        for x in ds: successor[x] = tgt

# ---------- formalization.yaml ----------
fy = read(os.path.join(corpus, 'lean', 'formalization.yaml'))
form_slugs = set(re.findall(r'id:\s*\.\./preprints/([^/\s]+)/', fy))
n_main_results = len(re.findall(r'^\s*-\s*comparator_config:', fy, re.M))
formalized = {d: (d in form_slugs or (d in successor and successor[d] in form_slugs)) for d in dirs}

# ---------- edition dates ----------
def edition_date(d):
    m = re.search(r'·\s*([A-Z][a-z]+ \d{1,2}, \d{4}) edition', readme[d])
    if m:
        try: return dt.datetime.strptime(m.group(1), '%B %d, %Y').date()
        except ValueError: pass
    return slug_date(d)

# ---------- internal citation edges ----------
raw_edges = []          # (src_dir, cited_key)
for d in dirs:
    bdir = os.path.join(PRE, d, 'build')
    if not os.path.isdir(bdir): continue
    keys = set()
    for root, _, files in os.walk(bdir):
        for fn in files:
            if fn.endswith(('.tex', '.bib')):
                keys |= set(re.findall(r'OAI:([A-Za-z0-9.\-]+?)(?=[\s,}\]\)]|$)', read(os.path.join(root, fn))))
    for k in keys:
        raw_edges.append((d, k.rstrip('.-')))

dirset = set(dirs)
def resolve(key):
    if key in dirset: return key
    st = slug_stem(key)
    if st in by_stem:
        return successor.get(by_stem[st][0], by_stem[st][0])
    return None

edges = set(); dangling = Counter()
for src, key in raw_edges:
    if status[src] != 'current': continue          # analyse the live corpus
    tgt = resolve(key)
    if tgt is None: dangling[key] += 1; continue
    if tgt in successor: tgt = successor[tgt]
    if tgt == src or slug_stem(tgt) == slug_stem(src): continue
    edges.add((src, tgt))
edges = sorted(edges)
nodes = sorted(current | {t for _, t in edges})      # current + cited withdrawn

out_adj = defaultdict(set); in_adj = defaultdict(set)
for s, t in edges: out_adj[s].add(t); in_adj[t].add(s)

def closure(start, adj):
    seen = set(); stack = [start]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); stack.append(y)
    seen.discard(start)
    return seen

anc = {n: closure(n, out_adj) for n in nodes}       # what n depends on
desc = {n: closure(n, in_adj) for n in nodes}       # what depends on n

# Tarjan SCC (iterative)
index = {}; low = {}; onst = set(); st = []; sccs = []; idx = [0]
def strongconnect(v0):
    work = [(v0, iter(out_adj[v0]))]
    index[v0] = low[v0] = idx[0]; idx[0] += 1; st.append(v0); onst.add(v0)
    while work:
        v, it = work[-1]
        for w in it:
            if w not in index:
                index[w] = low[w] = idx[0]; idx[0] += 1; st.append(w); onst.add(w)
                work.append((w, iter(out_adj[w]))); break
            elif w in onst:
                low[v] = min(low[v], index[w])
        else:
            work.pop()
            if work: low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    w = st.pop(); onst.discard(w); comp.append(w)
                    if w == v: break
                sccs.append(comp)
for n in nodes:
    if n not in index: strongconnect(n)
cycles = [c for c in sccs if len(c) > 1]

# ---------- per-manuscript table ----------
rows = []
for n in nodes:
    a = anc[n]
    unf_anc = [x for x in a if not formalized.get(x, False)]
    rows.append({
        'slug': n, 'title': title_of.get(n, slug_stem(n).replace('-', ' ')), 'family_id': fam_of.get(n, ''),
        'status': status.get(n, 'unknown'), 'slug_date': slug_date(n), 'edition_date': edition_date(n) if n in readme else '',
        'wave': wave(slug_date(n)), 'formalized_main_result': int(formalized.get(n, False)),
        'family_has_lean': int(families.get(fam_of.get(n, -1), {}).get('lean_doc', False)),
        'internal_refs_out': len(out_adj[n]), 'internal_cites_in': len(in_adj[n]),
        'n_ancestors': len(a), 'n_descendants': len(desc[n]),
        'n_unformalized_ancestors': len(unf_anc),
        'exposure': 0 if formalized.get(n, False) else 1 + len(unf_anc),
        'cites_withdrawn': int(any(status.get(x) == 'withdrawn' for x in out_adj[n])),
    })
with open(os.path.join(out, 'manuscripts.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with open(os.path.join(out, 'edges.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['source', 'target']); w.writerows(edges)

# ---------- families ----------
frows = []
for fid, fam in sorted(families.items()):
    ms = fam['manuscripts']
    frows.append({'family_id': fid, 'title': fam['title'], 'lean_doc': int(fam['lean_doc']), 'n_manuscripts': len(ms),
                  'n_formalized_manuscripts': sum(formalized.get(m, False) for m in ms),
                  'wave': wave(min((slug_date(m) for m in ms if slug_date(m)), default=None)),
                  'internal_refs_out': len({t for m in ms for t in out_adj[m] if fam_of.get(t) != fid}),
                  'n_external_family_deps': len({fam_of.get(t) for m in ms for t in anc[m] if fam_of.get(t) not in (None, fid)}),
                  'n_unformalized_family_deps': len({fam_of.get(t) for m in ms for t in anc[m]
                                                     if fam_of.get(t) not in (None, fid) and not families[fam_of[t]]['lean_doc']})})
with open(os.path.join(out, 'families.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(frows[0].keys())); w.writeheader(); w.writerows(frows)

# ---------- waves ----------
wrows = []
cur_rows = [r for r in rows if r['status'] == 'current']
for wv in ['R1', 'R2', 'R3', 'R4', 'R5']:
    rs = [r for r in cur_rows if r['wave'] == wv]
    if not rs: continue
    fams = {r['family_id'] for r in rs}
    wrows.append({'wave': wv, 'label': WAVE_LABEL[wv], 'n_manuscripts': len(rs), 'n_families': len(fams),
                  'n_formalized': sum(r['formalized_main_result'] for r in rs),
                  'share_formalized': round(sum(r['formalized_main_result'] for r in rs) / len(rs), 3),
                  'n_families_lean': sum(families[f]['lean_doc'] for f in fams),
                  'share_with_internal_ref': round(sum(r['internal_refs_out'] > 0 for r in rs) / len(rs), 3),
                  'mean_internal_refs': round(sum(r['internal_refs_out'] for r in rs) / len(rs), 2),
                  'mean_ancestors': round(sum(r['n_ancestors'] for r in rs) / len(rs), 2),
                  'max_ancestors': max(r['n_ancestors'] for r in rs),
                  'share_depending_on_unformalized': round(sum(r['n_unformalized_ancestors'] > 0 for r in rs) / len(rs), 3)})
with open(os.path.join(out, 'waves.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(wrows[0].keys())); w.writeheader(); w.writerows(wrows)

# ---------- hubs, headline results, cascades ----------
hubs = sorted(cur_rows, key=lambda r: -r['internal_cites_in'])[:15]
with open(os.path.join(out, 'hubs.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['slug', 'title', 'family_id', 'wave', 'formalized_main_result', 'internal_cites_in', 'n_descendants'])
    w.writeheader(); [w.writerow({k: r[k] for k in w.fieldnames}) for r in hubs]

HEADLINES = ['The-extended-Riemann-hypothesis', 'The-abc-conjecture', 'Schanuels-conjecture', 'The-matrix-multiplication-exponent-is-nine-fourths',
             'Exponential-Time-Hypothesis', 'VP-and-VNP', 'Circuit-lower-bounds-for-Hamiltonian', 'Exotic-four-spheres-detected', 'Strongly-polynomial-linear',
             'The-Quasi-Riemann-Hypothesis', 'Local-smoothing', 'Mumford-Tate', 'Euclidean-geometry-in-the-asymptotic', 'Superpolynomial-graph-diameter',
             'Algebraic-independence-of-odd-zeta', 'Vojtas-conjecture', 'Effective-Zilber-Pink', 'Leopoldt']
head = []
for h in HEADLINES:
    for r in cur_rows:
        if r['slug'].startswith(h) or h in r['slug']:
            chain = sorted(anc[r['slug']], key=lambda s: (slug_date(s) or dt.date.min))
            head.append({**{k: r[k] for k in ['slug', 'family_id', 'wave', 'formalized_main_result', 'n_ancestors', 'n_unformalized_ancestors', 'exposure', 'internal_cites_in']},
                         'ancestors': [{'slug': s, 'formalized': int(formalized.get(s, False)), 'wave': wave(slug_date(s))} for s in chain]})
            break
json.dump(head, open(os.path.join(out, 'headline_results.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

cascade = {wd: {'title': slug_stem(wd), 'dependents_current': sorted(desc.get(wd, set()))} for wd in withdrawn}
# any current manuscript still citing a withdrawn one (edges built only from current sources)
json.dump({'withdrawn': sorted(withdrawn), 'cascade': cascade, 'cycles': cycles, 'dangling_keys': dangling.most_common()},
          open(os.path.join(out, 'cascade_cycles.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

# ---------- summary ----------
n_cur = len(cur_rows)
summary = {
    'snapshot_dirs': len(dirs), 'current_manuscripts': n_cur, 'withdrawn_dirs': len(withdrawn), 'superseded_dirs': sum(1 for d in dirs if status[d] == 'superseded'),
    'families': len(families), 'families_with_lean_doc': sum(f['lean_doc'] for f in families.values()),
    'share_families_with_lean': round(sum(f['lean_doc'] for f in families.values()) / len(families), 3),
    'formalized_manuscripts_current': sum(r['formalized_main_result'] for r in cur_rows),
    'share_formalized_manuscripts': round(sum(r['formalized_main_result'] for r in cur_rows) / n_cur, 3),
    'formalization_yaml_sources': len(form_slugs), 'formalization_yaml_main_results': n_main_results,
    'internal_edges': len(edges), 'manuscripts_with_internal_refs': sum(r['internal_refs_out'] > 0 for r in cur_rows),
    'share_with_internal_refs': round(sum(r['internal_refs_out'] > 0 for r in cur_rows) / n_cur, 3),
    'manuscripts_cited_internally': sum(r['internal_cites_in'] > 0 for r in cur_rows),
    'cross_family_edges': sum(1 for s, t in edges if fam_of.get(s) != fam_of.get(t)),
    'max_ancestors': max(r['n_ancestors'] for r in cur_rows), 'mean_ancestors_among_citing': round(sum(r['n_ancestors'] for r in cur_rows if r['n_ancestors']) / max(1, sum(1 for r in cur_rows if r['n_ancestors'])), 2),
    'unformalized_current': sum(1 for r in cur_rows if not r['formalized_main_result']),
    'unformalized_with_unformalized_ancestors': sum(1 for r in cur_rows if not r['formalized_main_result'] and r['n_unformalized_ancestors'] > 0),
    'formalized_with_unformalized_ancestors': sum(1 for r in cur_rows if r['formalized_main_result'] and r['n_unformalized_ancestors'] > 0),
    'exposure_distribution': dict(sorted(Counter(r['exposure'] for r in cur_rows).items())),
    'n_cycles': len(cycles), 'largest_cycle': max((len(c) for c in cycles), default=0),
    'dangling_internal_keys': sum(dangling.values()),
    'headline_count': len(head),
}
json.dump(summary, open(os.path.join(out, 'summary.json'), 'w', encoding='utf-8'), indent=1)
print(json.dumps(summary, indent=1))
print('waves:'); [print(w) for w in wrows]
print('hubs:'); [print(h['internal_cites_in'], h['n_descendants'], h['formalized_main_result'], h['slug'][:80]) for h in hubs[:10]]
print('headlines:'); [print(h['slug'][:70], '| form', h['formalized_main_result'], '| anc', h['n_ancestors'], '| unf_anc', h['n_unformalized_ancestors'], '| exposure', h['exposure']) for h in head]
print('cycles:', [len(c) for c in cycles][:20]); print('withdrawn:', sorted(withdrawn)); print('dangling:', dangling.most_common(8))
