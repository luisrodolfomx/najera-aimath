"""Reference meet-in-the-middle for Subset Sum (Horowitz and Sahni, 1974).

Time and space 2^(n/2) * poly(n). Deterministic. Exact.
Also exposes `distinct_sums`, the list of distinct subset sums of a block,
which is the object the OpenAI manuscript measures with its deficiency
d(V) = |V| - log2 |Sigma(V)|  (Section 2.2 of the paper).
"""
from bisect import bisect_left


def subset_sums(a):
    """All 2^len(a) subset sums, as a list (with repetitions)."""
    sums = [0]
    for x in a:
        sums = sums + [s + x for s in sums]
    return sums


def distinct_sums(a, cap=None):
    """Sorted list of distinct subset sums of a. Merge-with-translate, dedup.

    If cap is given and a merge exceeds cap distinct values, return None
    (this is the CONTINUE outcome of the paper's Proposition 2.4)."""
    sums = [0]
    for x in a:
        merged = []
        i = j = 0
        shifted = [s + x for s in sums]
        while i < len(sums) or j < len(shifted):
            if j >= len(shifted) or (i < len(sums) and sums[i] < shifted[j]):
                v = sums[i]; i += 1
            elif i >= len(sums) or shifted[j] < sums[i]:
                v = shifted[j]; j += 1
            else:
                v = sums[i]; i += 1; j += 1
            if not merged or merged[-1] != v:
                merged.append(v)
        if cap is not None and len(merged) > cap:
            return None
        sums = merged
    return sums


def mitm(a, t):
    """Decide whether some subset of a sums to t. Returns (answer, witness_mask)."""
    n = len(a)
    h = n // 2
    left, right = a[:h], a[h:]
    # left sums with masks
    ls = [(0, 0)]
    for idx, x in enumerate(left):
        ls = ls + [(s + x, m | (1 << idx)) for s, m in ls]
    rs = [(0, 0)]
    for idx, x in enumerate(right):
        rs = rs + [(s + x, m | (1 << (h + idx))) for s, m in rs]
    rs.sort()
    rsums = [s for s, _ in rs]
    for s, m in ls:
        need = t - s
        if need < 0:
            continue
        k = bisect_left(rsums, need)
        if k < len(rsums) and rsums[k] == need:
            return True, m | rs[k][1]
    return False, None


def mitm_many_targets(a, lo, hi):
    """Return the set of targets t in [lo, hi] that are subset sums of a.

    One sort, one binary search per left sum: this is how a fair baseline
    handles the O(n^2) transformed targets of the paper's isolation step."""
    n = len(a)
    h = n // 2
    left = subset_sums(a[:h])
    right = sorted(set(subset_sums(a[h:])))
    hits = set()
    for s in left:
        k = bisect_left(right, lo - s)
        while k < len(right) and right[k] + s <= hi:
            hits.add(right[k] + s)
            k += 1
    return hits


if __name__ == "__main__":
    import random, time
    rng = random.Random(1)
    for n in (16, 20, 24, 28, 32):
        a = [rng.getrandbits(n) | 1 for _ in range(n)]
        t = sum(x for x in a if rng.random() < 0.5)
        t0 = time.perf_counter()
        ans, w = mitm(a, t)
        dt = time.perf_counter() - t0
        assert ans and sum(a[i] for i in range(n) if w >> i & 1) == t
        print(f"n={n} mitm YES in {dt:.3f}s")
