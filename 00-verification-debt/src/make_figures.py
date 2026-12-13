#!/usr/bin/env python
"""Figures for the paper. Usage: python -I src/make_figures.py data/processed figures"""
import sys, os, csv, json, datetime as dt
from collections import Counter, defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

inp, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
BLUE, ORANGE, AQUA, GRAY, INK, INK2 = '#257de0', '#f47230', '#00b894', '#c8c8c8', '#191919', '#666666'
plt.rcParams.update({'font.size': 8.5, 'axes.edgecolor': '#bdbdbd', 'axes.linewidth': 0.6, 'xtick.color': INK2, 'ytick.color': INK2,
                     'axes.labelcolor': INK, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False,
                     'grid.color': '#e6e6e6', 'grid.linewidth': 0.5, 'pdf.fonttype': 42})
def save(fig, name):
    fig.savefig(os.path.join(out, name + '.pdf'), bbox_inches='tight'); fig.savefig(os.path.join(out, name + '.png'), dpi=300, bbox_inches='tight'); plt.close(fig)
def d(s): return dt.datetime.strptime(s[:10], '%Y-%m-%d')

rows = list(csv.DictReader(open(os.path.join(inp, 'manuscripts.csv'), encoding='utf-8')))
cur = [r for r in rows if r['status'] == 'current']
waves = list(csv.DictReader(open(os.path.join(inp, 'waves.csv'), encoding='utf-8')))
heads = json.load(open(os.path.join(inp, 'headline_results.json'), encoding='utf-8'))
edges = list(csv.DictReader(open(os.path.join(inp, 'edges.csv'), encoding='utf-8')))
title_of = {r['slug']: r['title'] for r in rows}; fam_of = {r['slug']: r['family_id'] for r in rows}
form = {r['slug']: r['formalized_main_result'] == '1' for r in rows}; date_of = {r['slug']: d(r['slug_date']) for r in rows if r['slug_date']}

# ---------- Figure 1: cross-lab timeline ----------
fig, ax = plt.subplots(figsize=(7.6, 3.3))
oa = [('2026-10-06', 722, 'R1: 722 manuscripts'), ('2026-10-26', 2, 'R2: ETH false; Kakeya'), ('2026-11-24', 10, 'R3: VP≠VNP; ω=9/4; LP'),
      ('2026-12-04', 6, 'R4: exotic S⁴'), ('2026-12-12', 12, 'R5: RH; abc; Schanuel')]
an = [('2026-10-06', '3SUM/APSP*'), ('2026-10-27', 'ETH false'), ('2026-11-23', 'VP≠VNP'), ('2026-11-30', 'lattices'), ('2026-12-02', 'ISP negative')]
al = [('2026-11-20', 'RH/GRH: 17.4 M lines Lean'), ('2026-11-25', 'compact rewrite'), ('2026-12-07', '41 statements only')]
y = {'OpenAI': 2, 'Anthropic': 1, 'Alpöge': 0}
offs_oa = [20, 12, 12, 26, 12]; oa[2] = (oa[2][0], oa[2][1], 'R3: VP≠VNP; ω=9/4; LP'); oa[3] = (oa[3][0], oa[3][1], 'R4: exotic S⁴'); oa[4] = (oa[4][0], oa[4][1], 'R5: RH; abc;\nSchanuel')
for (s, n, lab), off in zip(oa, offs_oa):
    ax.scatter(d(s), y['OpenAI'], s=18 + 1.6 * n ** 0.5 * 4, color=BLUE, zorder=3, edgecolor='white', linewidth=1)
    ax.annotate(lab, (d(s), y['OpenAI']), xytext=(0, off), textcoords='offset points', ha='center', fontsize=6.8, color=INK)
an = [('2026-10-06', '3SUM/APSP*'), ('2026-10-27', 'ETH false'), ('2026-11-23', 'VP≠VNP'), ('2026-11-30', 'lattices'), ('2026-12-02', 'ISP\nnegative')]
offs_an = [-14, -14, -14, -14, 12]
for (s, lab), off in zip(an, offs_an):
    ax.scatter(d(s), y['Anthropic'], s=34, color=ORANGE, zorder=3, edgecolor='white', linewidth=1)
    ax.annotate(lab, (d(s), y['Anthropic']), xytext=(0, off), textcoords='offset points', ha='center', fontsize=6.8, color=INK, va='bottom' if off > 0 else 'top')
al = [('2026-11-20', 'RH/GRH\n17.4 M lines'), ('2026-11-25', 'compact\nrewrite'), ('2026-12-07', '41 statements\nonly')]
offs_al = [-14, 12, -14]
for (s, lab), off in zip(al, offs_al):
    ax.scatter(d(s), y['Alpöge'], s=34, color=AQUA, zorder=3, edgecolor='white', linewidth=1)
    ax.annotate(lab, (d(s), y['Alpöge']), xytext=(0, off), textcoords='offset points', ha='center', fontsize=6.8, color=INK, va='bottom' if off > 0 else 'top')
for s, lab, yy in [('2026-10-26', 'ETH: labs 1 day apart', 2.72), ('2026-11-23', 'VP≠VNP: same day', 2.72), ('2026-11-20', 'RH: Alpöge → OpenAI, 22 days', 1.55)]:
    ax.axvline(d(s), color=GRAY, linewidth=0.6, linestyle=(0, (2, 3)), zorder=1)
    ax.annotate(lab, (d(s), yy), xytext=(-3 if 'RH' in lab else 3, 0), textcoords='offset points', fontsize=6.3, color=INK2, va='center', ha='right' if 'RH' in lab else 'left')
ax.set_yticks([0, 1, 2]); ax.set_yticklabels(['Alpöge + Claude\n(formal-only)', 'Anthropic formal-math\n(formal-first)', 'OpenAI openai/math\n(informal + partial Lean)'])
ax.set_ylim(-0.75, 2.95); ax.set_xlim(d('2026-09-28'), d('2026-12-20'))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b')); ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0, interval=2))
ax.grid(axis='x'); ax.spines['left'].set_visible(False); ax.tick_params(axis='y', length=0)
ax.text(d('2026-09-28'), -0.7, '* formalization of a human preprint. Marker area for OpenAI scales with manuscripts released.', fontsize=6.3, color=INK2)
save(fig, 'fig1_timeline')

# ---------- Figure 2: exposure distribution ----------
exp = Counter(min(int(r['exposure']), 6) for r in cur)
cats = [0, 1, 2, 3, 4, 5, 6]; vals = [exp.get(c, 0) for c in cats]
fig, ax = plt.subplots(figsize=(6.0, 3.0))
cols = [BLUE] + [ORANGE] * 6
b = ax.bar(range(7), vals, color=cols, width=0.72, edgecolor='white', linewidth=1)
for i, v in enumerate(vals): ax.text(i, v + 6, str(v), ha='center', fontsize=8, color=INK)
ax.set_xticks(range(7)); ax.set_xticklabels(['0\nverified\nin Lean', '1\nunverified,\nno unverified\ndependency', '2', '3', '4', '5', '6 or\nmore'], fontsize=7)
ax.set_ylabel('Manuscripts'); ax.set_xlabel('Exposure: unverified manuscripts in {self} ∪ transitive dependencies')
ax.set_ylim(0, max(vals) * 1.15); ax.grid(axis='y'); ax.set_axisbelow(True)
ax.text(3.4, max(vals) * 0.78, f'{sum(vals[2:])} manuscripts (exposure ≥ 2) rest on at least\none other unverified corpus manuscript', fontsize=7.6, color=INK)
save(fig, 'fig2_exposure')

# ---------- Figure 3: waves, small multiples ----------
fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.5))
short_lab = {'R1': '6 Oct', 'R2': '26 Oct', 'R3': '24 Nov', 'R4': '4 Dec', 'R5': '12 Dec'}
labs = [w['wave'] + '\n' + short_lab[w['wave']] for w in waves]
x = range(len(waves))
for ax, key, ttl, fmt in [(axs[0], 'n_manuscripts', 'Manuscripts released (log scale)', '{:d}'), (axs[1], 'share_formalized', 'Share with main result in Lean', '{:.0%}'),
                           (axs[2], 'mean_ancestors', 'Mean transitive dependencies\non earlier corpus manuscripts', '{:.1f}')]:
    v = [float(w[key]) for w in waves]
    ax.bar(x, v, color=BLUE, width=0.68, edgecolor='white')
    for i, val in enumerate(v):
        ax.text(i, val * (1.12 if key == 'n_manuscripts' else 1) + (0 if key == 'n_manuscripts' else max(v) * 0.03), fmt.format(int(val) if key == 'n_manuscripts' else val), ha='center', fontsize=7.4, color=INK)
    ax.set_xticks(list(x)); ax.set_xticklabels(labs, fontsize=6.6); ax.set_title(ttl, fontsize=8, loc='left'); ax.grid(axis='y'); ax.set_axisbelow(True)
    if key == 'n_manuscripts': ax.set_yscale('log'); ax.set_ylim(1, 3000)
    elif key == 'share_formalized': ax.set_ylim(0, 1.18); ax.set_yticks([0, .5, 1]); ax.set_yticklabels(['0%', '50%', '100%'])
    else: ax.set_ylim(0, max(v) * 1.2)
fig.tight_layout(w_pad=1.5); save(fig, 'fig3_waves')

# ---------- Figure 4: ancestry of the 12 Dec headline results ----------
targets = ['The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026', 'The-abc-conjecture-December-11-2026', 'Schanuels-conjecture-December-11-2026']
nodes = set(targets)
for h in heads:
    if h['slug'] in targets: nodes |= {a['slug'] for a in h['ancestors']}
E = [(e['source'], e['target']) for e in edges if e['source'] in nodes and e['target'] in nodes]
by_date = defaultdict(list)
for n in sorted(nodes): by_date[date_of[n]].append(n)
pos = {}
for dd, ns in by_date.items():
    ns.sort(key=lambda s: (fam_of.get(s, ''), s))
    k = len(ns)
    for i, n in enumerate(ns): pos[n] = (dd, (i - (k - 1) / 2) * (1.0 if k > 1 else 0))
fig, ax = plt.subplots(figsize=(7.2, 4.2))
for s, t in E:
    (x1, y1), (x2, y2) = pos[s], pos[t]
    ax.plot([x1, x2], [y1, y2], color='#b0b0b0', linewidth=0.55, alpha=0.6, zorder=1)
for n, (xx, yy) in pos.items():
    big = n in targets
    ax.scatter(xx, yy, s=70 if big else 30, color=BLUE if form[n] else ORANGE, zorder=3, edgecolor='white', linewidth=1.1, marker='D' if big else 'o')
short = {'The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026': 'Extended RH (RH)', 'The-abc-conjecture-December-11-2026': 'abc conjecture', 'Schanuels-conjecture-December-11-2026': "Schanuel's conjecture",
         'Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026': 'Euclidean geometry of tensors', 'The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026': 'ω = 9/4',
         'Arithmetic-tensor-geometry-December-11-2026': 'Arithmetic tensor geometry', 'The-Quasi-Riemann-Hypothesis-October-5-2026': 'Quasi-RH (not in Lean)', 'Integer-multiplication-below-n-log-n-September-23-2026': 'Integer mult. < n log n (not in Lean)',
         'Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026': 'Sparsest cut hardness (not in Lean)', 'Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026': 'Permanent lower bounds',
         'Monodromy-and-algebraic-relations-among-periods-December-11-2026': 'Monodromy & periods'}
place = {'The-Quasi-Riemann-Hypothesis-October-5-2026': (0, -9, 'center', 'top'), 'Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026': (-6, 0, 'right', 'center'),
         'Monodromy-and-algebraic-relations-among-periods-December-11-2026': (6, 0, 'left', 'center'), 'Arithmetic-tensor-geometry-December-11-2026': (6, 0, 'left', 'center'),
         'Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026': (-6, 0, 'right', 'center'), 'The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026': (-6, 0, 'right', 'center')}
for n, lab in short.items():
    if n in pos:
        xx, yy = pos[n]; dx, dy, ha, va = place.get(n, (6 if n in targets else -6, 0, 'left' if n in targets else 'right', 'center'))
        ax.annotate(lab, (xx, yy), xytext=(dx, dy), textcoords='offset points', fontsize=6.6, ha=ha, va=va, color=INK)
ax.set_yticks([]); ax.spines['left'].set_visible(False)
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b')); ax.set_xlim(d('2026-09-18'), d('2026-12-24')); ax.grid(axis='x')
ax.set_xlabel('Manuscript date (edition)'); 
ax.scatter([], [], color=BLUE, label='main result formalized in Lean'); ax.scatter([], [], color=ORANGE, label='no Lean formalization'); ax.scatter([], [], color=INK, marker='D', label='12 Dec headline result')
ax.legend(loc='upper left', fontsize=7, frameon=False)
ax.set_title(f'Transitive dependencies of the 12 Dec 2026 headline results inside the corpus: {len(nodes)} manuscripts, {len(E)} internal citations', fontsize=8.5, loc='left')
save(fig, 'fig4_ancestry')

# ---------- Figure 5: unverified hubs ----------
unf = sorted([r for r in cur if r['formalized_main_result'] == '0' and int(r['n_descendants']) > 0], key=lambda r: -int(r['n_descendants']))[:10]
fams = {r['family_id']: r for r in csv.DictReader(open(os.path.join(inp, 'families.csv'), encoding='utf-8'))}
fig, ax = plt.subplots(figsize=(7.0, 3.1))
labels = [(r['title'][:58] + ('…' if len(r['title']) > 58 else '')) + f"  [family {r['family_id']}]" for r in unf][::-1]
vals = [int(r['n_descendants']) for r in unf][::-1]
ax.barh(range(len(vals)), vals, color=ORANGE, height=0.7, edgecolor='white')
for i, v in enumerate(vals): ax.text(v + 0.4, i, str(v), va='center', fontsize=7.5, color=INK)
ax.set_yticks(range(len(vals))); ax.set_yticklabels(labels, fontsize=6.8); ax.set_xlabel('Current manuscripts that depend on it (transitively)')
ax.grid(axis='x'); ax.set_axisbelow(True); ax.set_xlim(0, max(vals) * 1.12)
save(fig, 'fig5_hubs')
print('figures written:', sorted(os.listdir(out)))
