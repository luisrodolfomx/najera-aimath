"""Tampering tests for verify_mbn.py (article 17).

Loads a certificate, applies one alteration at a time and requires rejection.
Run:  python test_tamper.py ../certs/maurer_512_seed1.json
"""
import copy
import json
import sys

import verify_mbn


def mutations(cert):
    root = cert["conclusion"]["root_step"]
    top = cert["steps"][root]
    # 1. the claimed n changed by 2 (still odd)
    c = copy.deepcopy(cert)
    c["claim"]["n"] = str(int(c["claim"]["n"]) + 2)
    c["conclusion"]["n"] = c["claim"]["n"]
    c["steps"][root]["n"] = c["claim"]["n"]
    yield "n + 2 at the top step", c
    # 2. witness a out of range (a = 1 and a = n - 1 are excluded by the format)
    c = copy.deepcopy(cert)
    c["steps"][root]["witnesses"][0]["a"] = "1"
    yield "witness a = 1", c
    # 2b. composite n = 2 R q + 1 with R < q: by Pocklington no base can pass both checks
    q = 101
    R, n = 1, 203            # 203 = 7 * 29
    c = copy.deepcopy(cert)
    c["steps"] = [{"id": 0, "n": str(q), "bits": q.bit_length(), "rule": "trial_division", "bound": 10},
                  {"id": 1, "n": str(n), "bits": n.bit_length(), "rule": "pocklington", "F": str(q),
                   "R": str(2 * R), "factors": [{"q": str(q), "e": 1, "step": 0}],
                   "witnesses": [{"q": str(q), "a": "2"}]}]
    c["claim"] = {"statement": "n is prime", "n": str(n), "bits": n.bit_length()}
    c["conclusion"] = {"type": "prime", "n": str(n), "root_step": 1, "depth": 2}
    yield "203 = 7 * 29 as 2 * 1 * 101 + 1 with base 2", c
    # 3. R changed so that F R != n - 1
    c = copy.deepcopy(cert)
    c["steps"][root]["R"] = str(int(top["R"]) + 2)
    yield "R + 2", c
    # 4. factor q replaced by a different proved prime (the one below it)
    c = copy.deepcopy(cert)
    q_step = top["factors"][0]["step"]
    if q_step >= 1:
        c["steps"][root]["factors"][0]["step"] = q_step - 1
        yield "factor points at the wrong step", c
    # 5. a composite n with a Fermat liar: n = 561 = 3 * 11 * 17, F = 5? no: make F R = 560 with F = 7 (not a factor); a = 2
    c = copy.deepcopy(cert)
    c["steps"] = [{"id": 0, "n": "7", "bits": 3, "rule": "trial_division", "bound": 2},
                  {"id": 1, "n": "561", "bits": 10, "rule": "pocklington", "F": "7", "R": "80",
                   "factors": [{"q": "7", "e": 1, "step": 0}],
                   "witnesses": [{"q": "7", "a": "2"}]}]
    c["claim"] = {"statement": "n is prime", "n": "561", "bits": 10}
    c["conclusion"] = {"type": "prime", "n": "561", "root_step": 1, "depth": 2}
    yield "Carmichael number 561 with F = 7 (F too small, and a^(n-1) = 1)", c
    # 6. a step removed from the chain (ids renumbered) so the top factor is unproved
    c = copy.deepcopy(cert)
    del c["steps"][0]
    for i, s in enumerate(c["steps"]):
        s["id"] = i
        if s["rule"] == "pocklington":
            for f in s["factors"]:
                f["step"] -= 1
    c["conclusion"]["root_step"] -= 1
    yield "bottom step deleted", c
    # 7. the base case claims a composite by trial division
    c = copy.deepcopy(cert)
    base = c["steps"][0]
    base["n"] = str(int(base["n"]) * 3)
    yield "base prime replaced by three times itself", c
    # 8. a product of two primes p1 p2 with p_i = 1 mod F, F = 3 with (F+1)^2 <= n: n = 7 * 13 = 91
    c = copy.deepcopy(cert)
    c["steps"] = [{"id": 0, "n": "3", "bits": 2, "rule": "trial_division", "bound": 1},
                  {"id": 1, "n": "91", "bits": 7, "rule": "pocklington", "F": "3", "R": "30",
                   "factors": [{"q": "3", "e": 1, "step": 0}],
                   "witnesses": [{"q": "3", "a": "2"}]}]
    c["claim"] = {"statement": "n is prime", "n": "91", "bits": 7}
    c["conclusion"] = {"type": "prime", "n": "91", "root_step": 1, "depth": 2}
    yield "91 = 7 * 13 with F = 3", c
    # 9. conclusion names a different integer than the proved root
    c = copy.deepcopy(cert)
    c["conclusion"]["n"] = str(int(c["conclusion"]["n"]) + 2)
    yield "conclusion n + 2", c


def main(path):
    with open(path, encoding="utf-8") as f:
        cert = json.load(f)
    n, depth, sec = verify_mbn.verify(cert)
    print(f"original: VERIFIED {n.bit_length()} bits, {depth} steps")
    # Not a tampering test: for a true prime n = 2Rq + 1 a proportion 1 - 1/q of the bases are
    # witnesses, so replacing a by a + 1 yields another valid certificate; the verifier must accept it.
    c = copy.deepcopy(cert)
    root = c["conclusion"]["root_step"]
    c["steps"][root]["witnesses"][0]["a"] = str(int(c["steps"][root]["witnesses"][0]["a"]) + 1)
    verify_mbn.verify(c)
    print("  witness a + 1: still VERIFIED (expected: any base but a 1/q fraction certifies a true prime)")
    failures = 0
    count = 0
    for name, c in mutations(cert):
        count += 1
        try:
            verify_mbn.verify(c)
            print(f"  {name}: ACCEPTED (test failure)")
            failures += 1
        except verify_mbn.Reject as e:
            print(f"  {name}: rejected: {e}")
    print(f"{count} tampering tests, {failures} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
