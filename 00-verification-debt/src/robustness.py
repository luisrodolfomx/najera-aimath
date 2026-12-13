#!/usr/bin/env python
"""Robustness and sensitivity analyses for the provenance dataset of Corpus A.

Usage: python src/robustness.py data/processed
Reads manuscripts.csv, edges.csv, families.csv and, if present, edges_augmented.csv (from citation_audit.py).
Writes robustness.json and prints the tables used in the article. numpy and scipy only.

Analyses: (A) exposure under three formalization denominators; (B) exposure with strongly connected
components collapsed; (C) permutation null models for the placement of formalization (10,000 draws, two nulls);
(D) bootstrap confidence intervals for wave-level means and Wilson intervals for shares; (E) association between
in-degree and formalization (Spearman, Mann-Whitney, Fisher 2x2, logistic regression by Newton-Raphson);
(F) sensitivity to the URL-only citations missed by the OAI-key parser.
"""
import sys, os, csv, json, math
import numpy as np
from scipy import stats

proc = sys.argv[1]
SEED = 20261213; NPERM = 10000; NBOOT = 10000
M = [r for r in csv.DictReader(open(os.path.join(proc, 'manuscripts.csv'), encoding='utf-8')) if r['status'] == 'current']
F = {r['family_id']: r for r in csv.DictReader(open(os.path.join(proc, 'families.csv'), encoding='utf-8'))}
E = list(csv.DictReader(open(os.path.join(proc, 'edges.csv'), encoding='utf-8')))
n = len(M); idx = {r['slug']: i for i, r in enumerate(M)}
wave = np.array([r['wave'] for r in M]); fam = np.array([r['family_id'] for r in M])
indeg = np.array([int(r['internal_cites_in']) for r in M]); ndesc = np.array([int(r['n_descendants']) for r in M])
famsize = np.array([int(F[r['family_id']]['n_manuscripts']) for r in M])
f1 = np.array([int(r['formalized_main_result']) for r in M])            # D1: catalogued main result
f2 = np.array([int(r['family_has_lean']) for r in M])                   # D2: family has a Lean documentation page
fam_any = {fid: any(int(r['formalized_main_result']) for r in M if r['family_id'] == fid) for fid in set(fam)}
f3 = np.array([int(fam_any[r['family_id']]) for r in M])                # D3: family has at least one catalogued manuscript

def ancestor_matrix(edges):
    out = [[] for _ in range(n)]
    for e in edges:
        if e['source'] in idx and e['target'] in idx: out[idx[e['source']]].append(idx[e['target']])
    A = np.zeros((n, n), dtype=bool)
    for i in range(n):
        seen = set(); stack = list(out[i])
        while stack:
            x = stack.pop()
            if x in seen: continue
            seen.add(x); stack.extend(out[x])
        seen.discard(i)
        for j in seen: A[i, j] = True
    return A
A = ancestor_matrix(E)
def exposure(A, f):
    u = A @ (1 - f)                     # unformalized ancestors
    return (1 - f) * (1 + u), u
def dist(ex):
    return {'exp0': int((ex == 0).sum()), 'exp1': int((ex == 1).sum()), 'exp2plus': int((ex >= 2).sum()), 'max': int(ex.max()),
            'mean_all': round(float(ex.mean()), 3), 'mean_unformalized': round(float(ex[ex > 0].mean()), 3) if (ex > 0).any() else None}
R = {'n_current': n, 'seed': SEED, 'nperm': NPERM, 'nboot': NBOOT}
ex1, u1 = exposure(A, f1)
assert dist(ex1)['exp0'] == 197 and dist(ex1)['exp2plus'] == 227 and dist(ex1)['max'] == 21, dist(ex1)   # reproduces summary.json
unknown = [r['slug'] for r in M if r['wave'] == 'unknown']; R['unknown_wave'] = unknown

# ---------- (A) denominators ----------
den = {}
for name, f in [('D1_catalogued_main_result', f1), ('D2_family_lean_doc', f2), ('D3_family_any_catalogued', f3)]:
    ex, u = exposure(A, f)
    d = dist(ex); d.update({'n_formalized': int(f.sum()), 'share': round(float(f.mean()), 3),
                            'unformalized_with_unformalized_ancestor': int(((f == 0) & (u > 0)).sum()),
                            'formalized_with_unformalized_ancestor': int(((f == 1) & (u > 0)).sum())})
    den[name] = d
den['manuscripts_in_lean_doc_family_without_own_formalization'] = int(((f2 == 1) & (f1 == 0)).sum())
den['families_lean_doc_without_catalogued_manuscript'] = sum(1 for fid, r in F.items() if r['lean_doc'] == '1' and int(r['n_formalized_manuscripts']) == 0)
den['families_catalogued_without_lean_doc'] = sum(1 for fid, r in F.items() if r['lean_doc'] == '0' and int(r['n_formalized_manuscripts']) > 0)
R['denominators'] = den

# ---------- (B) SCC collapse ----------
same_scc = A & A.T                      # i and j mutually reachable
A_c = A & ~same_scc
exc, uc = exposure(A_c, f1)
R['scc_collapse'] = {'nodes_in_cycles': int(same_scc.any(axis=1).sum()), 'baseline': dist(ex1), 'collapsed': dist(exc),
                     'manuscripts_whose_exposure_changes': int((exc != ex1).sum()),
                     'unformalized_with_unformalized_ancestor_collapsed': int(((f1 == 0) & (uc > 0)).sum()),
                     'formalized_with_unformalized_ancestor_collapsed': int(((f1 == 1) & (uc > 0)).sum()),
                     'cycles_with_mixed_status': None}
# cycles with mixed formalization status
seen = set(); mixed = 0; ncyc = 0
for i in range(n):
    if i in seen or not same_scc[i].any(): continue
    comp = set(np.flatnonzero(same_scc[i])) | {i}; seen |= comp; ncyc += 1
    if len({int(f1[j]) for j in comp}) > 1: mixed += 1
R['scc_collapse']['n_cycles'] = ncyc; R['scc_collapse']['cycles_with_mixed_status'] = mixed

# ---------- (C) permutation null models ----------
rng = np.random.default_rng(SEED)
def stats_of(fmat):                     # fmat: n x B matrix of permuted labels
    U = A.astype(np.int32) @ (1 - fmat)
    EX = (1 - fmat) * (1 + U)
    T1 = EX.mean(axis=0)                                 # mean exposure, all manuscripts
    T2 = ((fmat == 0) & (U > 0)).sum(axis=0)             # unformalized resting on an unformalized ancestor
    T4 = ((fmat == 1) & (U > 0)).sum(axis=0)             # formalized citing an unformalized ancestor
    return T1, T2, T4
obs = {'T1_mean_exposure': float(ex1.mean()), 'T2_unformalized_on_unformalized': int(((f1 == 0) & (u1 > 0)).sum()), 'T4_formalized_on_unformalized': int(((f1 == 1) & (u1 > 0)).sum())}
def run_null(kind):
    T1s, T2s, T4s = [], [], []
    for start in range(0, NPERM, 500):
        B = min(500, NPERM - start); fmat = np.empty((n, B), dtype=np.int32)
        for b in range(B):
            if kind == 'unrestricted': fmat[:, b] = rng.permutation(f1)
            else:
                v = f1.copy()
                for w in np.unique(wave):
                    ii = np.flatnonzero(wave == w); v[ii] = rng.permutation(f1[ii])
                fmat[:, b] = v
        a, b_, c = stats_of(fmat); T1s.append(a); T2s.append(b_); T4s.append(c)
    out = {}
    for name, arr, o in [('T1_mean_exposure', np.concatenate(T1s), obs['T1_mean_exposure']), ('T2_unformalized_on_unformalized', np.concatenate(T2s), obs['T2_unformalized_on_unformalized']),
                         ('T4_formalized_on_unformalized', np.concatenate(T4s), obs['T4_formalized_on_unformalized'])]:
        mu, sd = arr.mean(), arr.std(ddof=1)
        p_two = (1 + np.sum(np.abs(arr - mu) >= abs(o - mu))) / (NPERM + 1)
        p_low = (1 + np.sum(arr <= o)) / (NPERM + 1); p_high = (1 + np.sum(arr >= o)) / (NPERM + 1)
        out[name] = {'observed': round(float(o), 3), 'null_mean': round(float(mu), 3), 'null_sd': round(float(sd), 3),
                     'null_q025': round(float(np.quantile(arr, 0.025)), 3), 'null_q975': round(float(np.quantile(arr, 0.975)), 3),
                     'z': round(float((o - mu) / sd), 2) if sd > 0 else None, 'p_two_sided': round(float(p_two), 5), 'p_obs_le_null': round(float(p_low), 5), 'p_obs_ge_null': round(float(p_high), 5),
                     'ratio_obs_over_null': round(float(o / mu), 3) if mu else None}
    return out
R['permutation'] = {'observed': obs, 'unrestricted': run_null('unrestricted'), 'within_wave': run_null('within_wave')}

# ---------- (D) bootstrap and Wilson intervals by wave ----------
nanc = np.array([int(r['n_ancestors']) for r in M]); nunf = np.array([int(r['n_unformalized_ancestors']) for r in M])
def wilson(k, m, z=1.96):
    if m == 0: return (None, None)
    p = k / m; d = 1 + z * z / m; c = p + z * z / (2 * m); h = z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m))
    return (round((c - h) / d, 3), round((c + h) / d, 3))
waves = {}
for w in ['R1', 'R2', 'R3', 'R4', 'R5']:
    ii = np.flatnonzero(wave == w); x = nanc[ii]; m = len(ii)
    boots = np.array([rng.choice(x, size=m, replace=True).mean() for _ in range(NBOOT)]) if m > 1 else np.array([x.mean()])
    waves[w] = {'n': int(m), 'mean_ancestors': round(float(x.mean()), 2), 'ci95_bootstrap': [round(float(np.quantile(boots, .025)), 2), round(float(np.quantile(boots, .975)), 2)],
                'median_ancestors': float(np.median(x)), 'n_formalized': int(f1[ii].sum()), 'share_formalized': round(float(f1[ii].mean()), 3), 'wilson95_formalized': wilson(int(f1[ii].sum()), m),
                'share_citing': round(float((np.array([int(r['internal_refs_out']) for r in M])[ii] > 0).mean()), 3),
                'share_with_unformalized_dependency': round(float((nunf[ii] > 0).mean()), 3), 'wilson95_unf_dep': wilson(int((nunf[ii] > 0).sum()), m)}
citing = nanc[nanc > 0]
boots = np.array([rng.choice(citing, size=len(citing), replace=True).mean() for _ in range(NBOOT)])
waves['all_citing'] = {'n': int(len(citing)), 'mean_ancestors': round(float(citing.mean()), 2), 'ci95_bootstrap': [round(float(np.quantile(boots, .025)), 2), round(float(np.quantile(boots, .975)), 2)]}
R['waves'] = waves

# ---------- (E) hubs and formalization ----------
def fisher(mask, label):
    a = int((mask & (f1 == 1)).sum()); b = int((mask & (f1 == 0)).sum()); c = int((~mask & (f1 == 1)).sum()); d = int((~mask & (f1 == 0)).sum())
    orr, p = stats.fisher_exact([[a, b], [c, d]])
    return {'label': label, 'table_[[in_formalized,in_unformalized],[out_formalized,out_unformalized]]': [[a, b], [c, d]], 'share_formalized_in': round(a / (a + b), 3) if a + b else None,
            'share_formalized_out': round(c / (c + d), 3), 'odds_ratio': round(float(orr), 3) if np.isfinite(orr) else None, 'p_fisher_two_sided': float(f'{p:.3g}')}
rho, p = stats.spearmanr(indeg, f1); rho_d, p_d = stats.spearmanr(ndesc, f1)
r1 = wave == 'R1'; rho1, p1 = stats.spearmanr(indeg[r1], f1[r1]); rho1d, p1d = stats.spearmanr(ndesc[r1], f1[r1])
mw = stats.mannwhitneyu(indeg[f1 == 1], indeg[f1 == 0], alternative='two-sided')
top15 = np.zeros(n, dtype=bool); top15[np.argsort(-indeg, kind='stable')[:15]] = True
hubs = {'spearman_indegree_formalized_all': {'rho': round(float(rho), 3), 'p': float(f'{p:.3g}')}, 'spearman_descendants_formalized_all': {'rho': round(float(rho_d), 3), 'p': float(f'{p_d:.3g}')},
        'spearman_indegree_formalized_R1': {'rho': round(float(rho1), 3), 'p': float(f'{p1:.3g}')}, 'spearman_descendants_formalized_R1': {'rho': round(float(rho1d), 3), 'p': float(f'{p1d:.3g}')},
        'mannwhitney_indegree_formalized_vs_unformalized': {'U': float(mw.statistic), 'p': float(f'{mw.pvalue:.3g}'), 'mean_indegree_formalized': round(float(indeg[f1 == 1].mean()), 3), 'mean_indegree_unformalized': round(float(indeg[f1 == 0].mean()), 3),
                                                            'median_formalized': float(np.median(indeg[f1 == 1])), 'median_unformalized': float(np.median(indeg[f1 == 0]))},
        'fisher': [fisher(indeg >= 5, 'in-degree >= 5'), fisher(top15, 'top 15 by in-degree'), fisher(indeg >= 1, 'cited at least once'), fisher(ndesc >= 10, 'descendants >= 10'),
                   fisher((indeg >= 5) & r1, 'in-degree >= 5, within R1 (out = other R1)')]}
# within R1 the 'out' group of the last Fisher should be R1 only; recompute properly
def fisher_sub(mask, sub, label):
    a = int((mask & sub & (f1 == 1)).sum()); b = int((mask & sub & (f1 == 0)).sum()); c = int((~mask & sub & (f1 == 1)).sum()); d = int((~mask & sub & (f1 == 0)).sum())
    orr, p = stats.fisher_exact([[a, b], [c, d]])
    return {'label': label, 'table_[[in_formalized,in_unformalized],[out_formalized,out_unformalized]]': [[a, b], [c, d]], 'share_formalized_in': round(a / (a + b), 3) if a + b else None,
            'share_formalized_out': round(c / (c + d), 3), 'odds_ratio': round(float(orr), 3) if np.isfinite(orr) else None, 'p_fisher_two_sided': float(f'{p:.3g}')}
hubs['fisher'][-1] = fisher_sub(indeg >= 5, r1, 'in-degree >= 5 within R1')
hubs['fisher'].append(fisher_sub(indeg >= 1, r1, 'cited at least once within R1'))

def logit(X, y, names, maxit=100):
    beta = np.zeros(X.shape[1])
    for _ in range(maxit):
        eta = X @ beta; p = 1 / (1 + np.exp(-eta)); W = p * (1 - p)
        g = X.T @ (y - p); H = (X * W[:, None]).T @ X
        step = np.linalg.solve(H, g); beta += step
        if np.max(np.abs(step)) < 1e-10: break
    eta = X @ beta; p = 1 / (1 + np.exp(-eta)); W = p * (1 - p); H = (X * W[:, None]).T @ X
    cov = np.linalg.inv(H); se = np.sqrt(np.diag(cov)); z = beta / se; pv = 2 * stats.norm.sf(np.abs(z))
    ll = float(np.sum(y * np.log(p) + (1 - y) * np.log(1 - p))); p0 = y.mean(); ll0 = float(len(y) * (p0 * np.log(p0) + (1 - p0) * np.log(1 - p0)))
    lr = 2 * (ll - ll0); lr_p = stats.chi2.sf(lr, X.shape[1] - 1)
    return {'n': int(len(y)), 'coefficients': {nm: {'beta': round(float(b), 3), 'se': round(float(s), 3), 'odds_ratio': round(float(np.exp(b)), 3), 'or_ci95': [round(float(np.exp(b - 1.96 * s)), 3), round(float(np.exp(b + 1.96 * s)), 3)], 'z': round(float(zz), 2), 'p': float(f'{pp:.3g}')}
                                         for nm, b, s, zz, pp in zip(names, beta, se, z, pv)},
            'loglik': round(ll, 2), 'loglik_null': round(ll0, 2), 'LR_chi2': round(float(lr), 2), 'LR_df': int(X.shape[1] - 1), 'LR_p': float(f'{lr_p:.3g}'), 'mcfadden_r2': round(float(1 - ll / ll0), 3)}
late = (wave != 'R1') & (wave != 'unknown')
X_all = np.column_stack([np.ones(n), np.log1p(indeg), late.astype(float), np.log(famsize)])
X_all_d = np.column_stack([np.ones(n), np.log1p(ndesc), late.astype(float), np.log(famsize)])
X_r1 = np.column_stack([np.ones(r1.sum()), np.log1p(indeg[r1]), np.log(famsize[r1])])
hubs['logit_all_indegree'] = logit(X_all, f1.astype(float), ['intercept', 'log(1+in-degree)', 'late wave (R2-R5)', 'log(family size)'])
hubs['logit_all_descendants'] = logit(X_all_d, f1.astype(float), ['intercept', 'log(1+descendants)', 'late wave (R2-R5)', 'log(family size)'])
hubs['logit_R1_indegree'] = logit(X_r1, f1[r1].astype(float), ['intercept', 'log(1+in-degree)', 'log(family size)'])
hubs['share_formalized_by_indegree_band'] = {band: {'n': int(mask.sum()), 'formalized': int(f1[mask].sum()), 'share': round(float(f1[mask].mean()), 3)}
                                            for band, mask in [('0', indeg == 0), ('1', indeg == 1), ('2-4', (indeg >= 2) & (indeg <= 4)), ('5+', indeg >= 5)]}
R['hubs'] = hubs

# ---------- (F) augmented edges (URL-only citations) ----------
aug_path = os.path.join(proc, 'edges_augmented.csv')
if os.path.exists(aug_path):
    EA = list(csv.DictReader(open(aug_path, encoding='utf-8')))
    AA = ancestor_matrix(EA); exa, ua = exposure(AA, f1)
    out_aug = np.zeros(n, dtype=int)
    for e in EA:
        if e['source'] in idx: out_aug[idx[e['source']]] += 1
    wav = {}
    for w in ['R1', 'R2', 'R3', 'R4', 'R5']:
        ii = np.flatnonzero(wave == w); anc_a = AA[ii].sum(axis=1)
        wav[w] = {'n': int(len(ii)), 'share_citing': round(float((out_aug[ii] > 0).mean()), 3), 'mean_ancestors': round(float(anc_a.mean()), 2), 'max_ancestors': int(anc_a.max()),
                  'share_with_unformalized_dependency': round(float((ua[ii] > 0).mean()), 3)}
    R['augmented'] = {'edges': len(EA), 'new_edges': sum(1 for e in EA if e['detector'] == 'url_only'), 'baseline': dist(ex1), 'augmented': dist(exa),
                      'manuscripts_whose_exposure_changes': int((exa != ex1).sum()), 'changed_slugs': [M[i]['slug'] for i in np.flatnonzero(exa != ex1)],
                      'changed_exposures': [[int(ex1[i]), int(exa[i])] for i in np.flatnonzero(exa != ex1)],
                      'unformalized_with_unformalized_ancestor': int(((f1 == 0) & (ua > 0)).sum()), 'cross_family_edges': sum(1 for e in EA if fam[idx[e['source']]] != fam[idx[e['target']]] if e['source'] in idx and e['target'] in idx),
                      'waves': wav}

# ---------- (G) extras ----------
import re, datetime as dt
MONTHS = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
def sdate(s):
    m = re.search(r'-(January|February|March|April|May|June|July|August|September|October|November|December)-(\d{1,2})-(\d{4})$', s)
    return dt.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2))) if m else None
later = same = 0
for e in E:
    a, b = sdate(e['source']), sdate(e['target'])
    if a and b:
        if b > a: later += 1
        elif b == a: same += 1
R['extras'] = {'edges_target_dated_after_source': later, 'edges_same_date': same, 'edges_total': len(E),
               'never_cited': int((indeg == 0).sum()), 'cited_once': int((indeg == 1).sum()), 'max_indegree': int(indeg.max()),
               'unformalized_never_cited': int(((indeg == 0) & (f1 == 0)).sum())}
json.dump(R, open(os.path.join(proc, 'robustness.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(json.dumps(R, indent=1, ensure_ascii=False))
