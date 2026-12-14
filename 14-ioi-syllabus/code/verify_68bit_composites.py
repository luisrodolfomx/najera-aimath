# Checks the two 68-bit composites of Najera (2026, article 1, section 5.4) against KACTL's seven Miller-Rabin bases.
# Run: python verify_68bit_composites.py   (needs sympy; runs in under a second)
from sympy import isprime, factorint
BASES = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]        # KACTL, content/number-theory/MillerRabin.h
def sprp(n, a):                                                    # strong probable prime test, one base; n - 1 = d * 2**s
    s = ((n - 1) & (1 - n)).bit_length() - 1; d = (n - 1) >> s; x = pow(a % n, d, n)
    return x in (1, n - 1) or any((x := x * x % n) == n - 1 for _ in range(s - 1))
for n in (167105712197478214621, 168363822707353230301):
    p, q = sorted(factorint(n))
    print(n, "=", p, "*", q, "| bits", n.bit_length(), "| above 7e18", n > 7 * 10**18, "| q == 2p-1", q == 2 * p - 1, "| p, q prime", isprime(p) and isprime(q),
          "| passes 7 bases", all(sprp(n, a) for a in BASES), "| isprime", isprime(n), "| first prime witness", next(a for a in range(2, 50) if isprime(a) and not sprp(n, a)))
