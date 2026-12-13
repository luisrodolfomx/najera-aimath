"""Independent recomputation of Proposition 3.1 (filtering moments) of
OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026, the only numerical inequality
in the proof. Floating point, numpy, on a fine circle grid and on the paper's 64-point grid.

Claims checked (paper (3.6), Table 1, first table of A.2):
    int M(x)^2 2^{8.5 (delta - u(x))} dx  < 2^{0.5168} = 1.43078
    int M(x)^2 2^{8.3 (a v(x) - u(x))} dx < 2^{0.5168}
Also prints the ranges of D, A, E and of the per-coordinate scores, which fix the
constants in notes/why_not.md (Chebyshev block size and pattern count).
Symbols (Greek letters are lost by pdftotext; names inferred from the formulas):
    alpha = 0.51772, gamma = 0.48996, delta = alpha - gamma, rho = 2 gamma - alpha,
    a = delta / rho, eps = 1e-8, lambda = 1.0315.
"""
import numpy as np

r_coef = np.array([0.851, 0.466, 0.325, 0.253, 0.224, -0.314])
s_coef = np.array([1.281, -0.938, 0.731, -0.559, 0.391, 0.110])
lam = 1.0315
alpha, gamma = 0.51772, 0.48996
delta = alpha - gamma           # 0.02776
rho = 2 * gamma - alpha         # 0.46220
a = delta / rho                 # 0.06006


def trig(coef, x):
    return sum(c * np.cos((j + 1) * x) for j, c in enumerate(coef))


def corr(u, v):
    """mean_w u(x + w) v(w) on the circle grid (circular cross-correlation by FFT)."""
    return np.real(np.fft.ifft(np.fft.fft(u) * np.conj(np.fft.fft(v)))) / len(u)


def moments(Npts):
    x = 2 * np.pi * np.arange(Npts) / Npts
    r, s = trig(r_coef, x), trig(s_coef, x)
    F, G = 2.0 ** r, 2.0 ** s
    Zf, Zg = F.mean(), G.mean()
    f, g = F / Zf, G / Zg
    fl = f ** lam; fl /= fl.mean()
    gl = g ** lam; gl /= gl.mean()
    Q = corr(f, g)                                   # (3.1)
    lf, lg = np.log2(f), np.log2(g)
    D = (corr(f * lf, g) + corr(f, g * lg)) / Q - np.log2(Q)   # mean_w K_x log2 K_x
    A = corr(f * np.log2(fl), g) / Q
    E = corr(f, g * np.log2(gl)) / Q
    u = A + E - D
    v = 2 * D - A - E
    M2 = 2 + 2 * np.cos(x)
    X1 = M2 * 2.0 ** (8.5 * (delta - u))
    X2 = M2 * 2.0 ** (8.3 * (a * v - u))
    # per-coordinate score ranges: log2 K_x(w) over all (x, w), log2 f_lambda, log2 g_lambda
    # K_x(w) = f(x+w) g(w) / Q(x): extremes are attained at extremes of f, g, Q
    logK_max = np.log2(f.max() * g.max() / Q.min())
    logK_min = np.log2(f.min() * g.min() / Q.max())
    return dict(x=x, Zf=Zf, Zg=Zg, ZFl=(F ** lam).mean(), ZGl=(G ** lam).mean(),
                T2r=(2.0 ** (2 * trig(r_coef * np.cosh(0.19 * np.arange(1, 7)), x))).mean(),
                T2s=(2.0 ** (2 * trig(s_coef * np.cosh(0.19 * np.arange(1, 7)), x))).mean(),
                I1=X1.mean(), I2=X2.mean(), X1=X1, X2=X2, D=D, A=A, E=E, u=u, v=v, Q=Q,
                r=r, s=s, f=f, g=g, lfl=np.log2(fl), lgl=np.log2(gl),
                logK_min=logK_min, logK_max=logK_max)


if __name__ == "__main__":
    print(f"a = delta/rho = {a:.6f};  2^0.5168 = {2**0.5168:.7f};  2^0.5169 = {2**0.5169:.7f}")
    for N in (64, 1024, 65536, 2 ** 20):
        m = moments(N)
        print(f"N={N:8d}  I1={m['I1']:.7f}  I2={m['I2']:.7f}   (both must be < 1.4307782)")
    m = moments(2 ** 16)
    print(f"\nmargin: 2^0.5168 - max(I1, I2) = {2**0.5168 - max(m['I1'], m['I2']):.6f}  "
          f"({(2**0.5168 - max(m['I1'], m['I2']))/2**0.5168*100:.3f} %)")
    print(f"log2 of integrals: {np.log2(m['I1']):.6f}, {np.log2(m['I2']):.6f}  (paper needs < 0.5168; alpha = 0.51772)")
    print("\nNormalizers (paper A.2 first table: Zf 1.1963625, Zg 1.2877407, Zf,l 1.2110790, Zg,l 1.3038111, T64(2^2r_sigma) 2.4901514, T64(2^2s_sigma) 2.2607200, sigma = 0.19)")
    m64 = moments(64)
    print(f"  ours: Zf {m64['Zf']:.7f}  Zg {m64['Zg']:.7f}  ZF^l {m64['ZFl']:.7f}  ZG^l {m64['ZGl']:.7f}  T64(2^2r_sigma) {m64['T2r']:.7f}  T64(2^2s_sigma) {m64['T2s']:.7f}")
    print("\nTable 1 comparison on the 64-point grid (paper: P^_j, Y^_j, X^_j, X^'_j):")
    paper = {0: (1.7255739, 2.3814527, 1.71479, 1.72487), 8: (1.7051334, 2.2751159, 1.63351, 1.63323),
             16: (1.6235129, 1.9586974, 1.48675, 1.48020), 24: (1.4368999, 1.3596108, 1.29024, 1.29629),
             30: (1.1147571, 0.3140122, 0.82842, 0.81341), 31: (1.0800632, 0.2102374, 0.27604, 0.26987),
             32: (1.0678994, 0.1742636, 0, 0)}
    F, G = 2.0 ** m64['r'], 2.0 ** m64['s']
    Pj = corr(F, G)
    Yj = corr(F * m64['r'], G) + corr(F, G * m64['s'])
    for j, (p, y, x1, x2) in paper.items():
        print(f"  j={j:2d} ours P={Pj[j]:.7f} Y={Yj[j]:.7f} X={m64['X1'][j]:.5f} X'={m64['X2'][j]:.5f} | paper P={p} Y={y} X={x1} X'={x2}")
    print(f"  64-point averages: {m64['X1'].mean():.6f} {m64['X2'].mean():.6f}  (paper (A.3): both < 1.4295)")
    print("\nRanges that fix the hidden constants (used in notes/why_not.md):")
    print(f"  D(x) in [{m['D'].min():.4f}, {m['D'].max():.4f}], mean {m['D'].mean():.4f}   (relative entropy of K_x vs uniform)")
    print(f"  A(x) in [{m['A'].min():.4f}, {m['A'].max():.4f}];  E(x) in [{m['E'].min():.4f}, {m['E'].max():.4f}]")
    print(f"  min(D - A) = {(m['D']-m['A']).min():.4f}, min(D - E) = {(m['D']-m['E']).min():.4f}  (paper (3.3): both >= 0)")
    print(f"  u(x) in [{m['u'].min():.4f}, {m['u'].max():.4f}];  v(x) in [{m['v'].min():.4f}, {m['v'].max():.4f}]")
    print(f"  per-coordinate scores: log2 f_l in [{m['lfl'].min():.3f}, {m['lfl'].max():.3f}], log2 g_l in [{m['lgl'].min():.3f}, {m['lgl'].max():.3f}], log2 K_x(w) in [{m['logK_min']:.3f}, {m['logK_max']:.3f}]")
    print(f"  |r| max {np.abs(m['r']).max():.3f} (paper bound 2.433), |s| max {np.abs(m['s']).max():.3f} (paper bound 4.010)")
    eps = 1e-8
    rngD = m['D'].max() - m['D'].min(); rngA = m['A'].max() - m['A'].min(); rngE = m['E'].max() - m['E'].min()
    grid = (rngD / (eps / 4)) * (rngA / (eps / 4)) * (rngE / (eps / 4))
    print(f"\n  pattern grid per block (step eps/4 = {eps/4:.1e}): about {grid:.2e} = 2^{np.log2(grid):.1f} triples (D_j, A_j, E_j)")
    var_bound = max(abs(m['logK_min']), abs(m['logK_max'])) ** 2
    print(f"  Chebyshev block size for |avg - mean| <= eps on 3 bounded scores with prob >= 1/2: d_j >= 6 sigma^2/eps^2;")
    print(f"     sigma^2 <= {var_bound:.1f} (square of max |score|) gives d_j >= {6*var_bound/eps**2:.1e}; even sigma^2 = 1 gives d_j >= {6/eps**2:.0e}")
