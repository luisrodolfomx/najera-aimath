"""Convert an OEIS b-file (downloaded data) to JSON; standard library only.

    python -I parse_oeis_bfile.py ../downloads/oeis/b005420.txt results/oeis_a005420.json
"""
import json
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
table = {}
for line in open(src, encoding="utf-8", errors="replace"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    m = re.fullmatch(r"(\d+)\s+(\d+)", line)
    if not m:
        raise ValueError("unexpected line %r" % line)
    table[int(m.group(1))] = m.group(2)  # keep the value as a decimal string
json.dump(table, open(dst, "w", encoding="utf-8"))
print(len(table), "terms, n from", min(table), "to", max(table), "written", dst)
