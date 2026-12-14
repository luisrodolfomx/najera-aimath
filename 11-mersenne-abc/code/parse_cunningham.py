"""Parse the base-2 tables of the Cunningham Project main-table file into JSON.

Standard library only; run it under ``python -I`` because the input file is
downloaded data:

    python -I parse_cunningham.py ../downloads/cun/pmain1126a.txt results/cunningham_base2.json

Tables used (names as printed in the file):
  "Table 2-"        2^n-1, n odd           -> factors of Phi_n(2)
  "Table 2+(odd)"   2^n+1, n odd           -> factors of Phi_{2n}(2)
  "Table 2LM"       2^n+1, n = 4k-2 (L, M) -> factors of Phi_{2n}(2) = L*M lines together
  "Table 2+(4k)"    2^n+1, n = 4k          -> factors of Phi_{2n}(2)

Notation (see notat.txt and the Cunningham book): algebraic factors are listed
in parentheses and omitted; "7*" marks an intrinsic prime (one dividing n);
"P166" is a 166-digit prime whose value is not printed; "C311" is a 311-digit
composite cofactor (the factorization is incomplete).  Long numbers are wrapped
with a trailing backslash.  Continuation lines begin with spaces and a dot.
"""
import json
import re
import sys


def parse(path):
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    tables = {}
    current = None
    entries = None
    pending_key = None
    buf = ""

    def flush():
        nonlocal buf, pending_key
        if pending_key is None:
            return
        entries.setdefault(pending_key, []).append(buf)
        buf = ""
        pending_key = None

    for raw in lines:
        if raw.startswith("    Table "):
            flush()
            current = raw.strip()
            entries = {}
            tables[current] = entries
            continue
        if current is None or not current.startswith("Table 2"):
            continue
        if not raw.strip() or raw.strip().startswith("n  "):
            continue
        # footer formulas such as "2^2h+1=L.M, L=2^h-2^k+1, ..." end a table
        if "=" in raw:
            flush()
            continue
        # a new entry starts with the exponent at the left margin, e.g. " 1481 ", "   10L ", "     M  41"
        m = re.match(r"^\s{0,5}(\d+)(L|M)?\s+(.*)$", raw)
        mM = re.match(r"^\s+M\s+(.*)$", raw)
        if m and len(raw) - len(raw.lstrip()) <= 5:
            flush()
            pending_key = m.group(1) + (m.group(2) or "")
            buf = m.group(3)
        elif mM and current.startswith("Table 2LM"):
            flush()
            # the M line belongs to the last L exponent
            last = [k for k in entries if k.endswith("L")][-1]
            pending_key = last[:-1] + "M"
            buf = mM.group(1)
        else:
            buf += raw.strip()
    flush()

    out = {}
    for tname, ents in tables.items():
        if not tname.startswith("Table 2"):
            continue
        parsed = {}
        for key, chunks in ents.items():
            text = "".join(chunks)
            # join wrapped numbers: "...\\" + next chunk
            text = text.replace("\\", "")
            text = re.sub(r"\([^)]*\)", "", text)  # drop algebraic references
            text = text.replace(" ", "")
            toks = [t for t in text.split(".") if t]
            factors, big_prime_digits, composite_digits, intrinsic = [], [], [], []
            for t in toks:
                if re.fullmatch(r"\d+\*?", t):
                    if t.endswith("*"):
                        intrinsic.append(int(t[:-1]))
                        factors.append(int(t[:-1]))
                    else:
                        factors.append(int(t))
                elif re.fullmatch(r"P\d+", t):
                    big_prime_digits.append(int(t[1:]))
                elif re.fullmatch(r"C\d+", t):
                    composite_digits.append(int(t[1:]))
                else:
                    raise ValueError("unexpected token %r in %s entry %s" % (t, tname, key))
            parsed[key] = {
                "factors": factors,
                "intrinsic": intrinsic,
                "P_digits": big_prime_digits,
                "C_digits": composite_digits,
            }
        out[tname] = parsed
    return out


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    data = parse(src)
    for t, e in data.items():
        print(t, len(e), "entries")
    json.dump(data, open(dst, "w", encoding="utf-8"), indent=0)
    print("written", dst)
