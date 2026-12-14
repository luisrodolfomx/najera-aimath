"""Independent verifier for MBN-cert/0.1 primality certificates (article 17).

Imports nothing from the generator.  Trust base: Python integers (pow, gcd,
isqrt) and the two theorems quoted below.

Pocklington (1914), in the form used here.  Let n > 2 be odd, n - 1 = F R
with gcd(F, R) = 1 and F = prod q^e completely factored.  If for every prime
q | F there is an a with a^(n-1) = 1 (mod n) and gcd(a^((n-1)/q) - 1, n) = 1,
then every prime divisor p of n satisfies p = 1 (mod F).  Hence if
(F + 1)^2 > n, n is prime: a composite n would have a prime divisor
p <= sqrt(n), but p >= F + 1 > sqrt(n).

Trial division.  n < 2^40 with no divisor d, 2 <= d <= isqrt(n), is prime.

Run:  python verify_mbn.py cert.json [cert2.json ...]
Exit code 0 if every certificate verifies, 1 otherwise.
"""
import json
import math
import sys
import time

TRIAL_LIMIT = 1 << 40


class Reject(Exception):
    pass


def check_trial(step):
    n = int(step["n"])
    if n < 2 or n >= TRIAL_LIMIT:
        raise Reject(f"step {step['id']}: trial division rule only for 2 <= n < 2^40, got {n.bit_length()} bits")
    r = math.isqrt(n)
    d = 2
    while d <= r:
        if n % d == 0:
            raise Reject(f"step {step['id']}: n = {n} has divisor {d}")
        d += 1 if d == 2 else 2
    return n


def check_pocklington(step, proved):
    n = int(step["n"])
    F = int(step["F"])
    R = int(step["R"])
    if n <= 2 or n % 2 == 0:
        raise Reject(f"step {step['id']}: n must be odd and > 2")
    if F * R != n - 1:
        raise Reject(f"step {step['id']}: F * R != n - 1")
    if math.gcd(F, R) != 1:
        raise Reject(f"step {step['id']}: gcd(F, R) != 1")
    prod = 1
    primes = []
    for fac in step["factors"]:
        q = int(fac["q"])
        e = int(fac["e"])
        if e < 1:
            raise Reject(f"step {step['id']}: exponent < 1")
        ref = fac["step"]
        if ref not in proved or proved[ref] != q:
            raise Reject(f"step {step['id']}: factor {q} not proved by an earlier step")
        prod *= q ** e
        primes.append(q)
    if prod != F:
        raise Reject(f"step {step['id']}: product of factors != F")
    if (F + 1) ** 2 <= n:
        raise Reject(f"step {step['id']}: (F+1)^2 <= n, Pocklington does not conclude")
    witnesses = {int(w["q"]): int(w["a"]) for w in step["witnesses"]}
    for q in primes:
        if q not in witnesses:
            raise Reject(f"step {step['id']}: no witness for prime {q}")
        a = witnesses[q]
        if not (1 < a < n - 1):
            raise Reject(f"step {step['id']}: witness out of range")
        if pow(a, n - 1, n) != 1:
            raise Reject(f"step {step['id']}: a^(n-1) != 1 mod n")
        if math.gcd(pow(a, (n - 1) // q, n) - 1, n) != 1:
            raise Reject(f"step {step['id']}: gcd(a^((n-1)/q) - 1, n) != 1")
    return n


def verify(cert):
    """Return (n, depth, seconds).  Raise Reject with the reason otherwise."""
    t0 = time.perf_counter()
    if cert.get("format") != "MBN-cert/0.1":
        raise Reject("unknown format")
    steps = cert["steps"]
    proved = {}
    for i, step in enumerate(steps):
        if step.get("id") != i:
            raise Reject(f"step ids must be 0, 1, 2, ... in order (got {step.get('id')} at {i})")
        rule = step.get("rule")
        if rule == "trial_division":
            n = check_trial(step)
        elif rule == "pocklington":
            n = check_pocklington(step, proved)
        else:
            raise Reject(f"step {i}: unknown rule {rule!r}")
        proved[i] = n
    concl = cert["conclusion"]
    root = concl["root_step"]
    n = int(concl["n"])
    if concl.get("type") != "prime" or root not in proved or proved[root] != n:
        raise Reject("conclusion does not match the proved steps")
    if int(cert["claim"]["n"]) != n:
        raise Reject("claim and conclusion name different integers")
    return n, len(steps), time.perf_counter() - t0


def main(paths):
    ok = True
    for path in paths:
        with open(path, encoding="utf-8") as f:
            cert = json.load(f)
        try:
            n, depth, sec = verify(cert)
            print(f"{path}: VERIFIED prime of {n.bit_length()} bits, {depth} steps, {sec*1000:.2f} ms")
        except Reject as e:
            ok = False
            print(f"{path}: REJECTED: {e}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
