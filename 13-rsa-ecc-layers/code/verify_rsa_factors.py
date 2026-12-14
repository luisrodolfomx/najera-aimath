"""Check claimed RSA-challenge factorizations by multiplication.
Usage: python -I verify_rsa_factors.py WIKITEXT_FILE
Reads the Wikipedia wikitext of 'RSA numbers' (untrusted data), finds the sections RSA-250, RSA-260,
RSA-270, RSA-896, extracts decimal strings of 100+ digits and reports whether two of them multiply to the first.
"""
import re
import sys

text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
for name in ("RSA-250", "RSA-260", "RSA-270", "RSA-896"):
    m = re.search(r"^===\s*" + re.escape(name) + r"\s*===\s*$(.*?)(?=^===\s*RSA-|\Z)", text, re.S | re.M)
    if not m:
        print(name, "section not found")
        continue
    body = m.group(1)
    nums = []
    for s in re.findall(r"\d[\d\s]{98,}\d", body):
        digits = re.sub(r"\s", "", s)
        if len(digits) >= 100:
            nums.append(int(digits))
    # dedupe preserving order
    seen = []
    for v in nums:
        if v not in seen:
            seen.append(v)
    nums = seen
    if not nums:
        print(name, "no long numbers found")
        continue
    print(f"{name}: long numbers found (digits): {[len(str(v)) for v in nums]}")
    ok = False
    for k, modulus in enumerate(nums):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if i != k and j != k and nums[i] * nums[j] == modulus:
                    ok = True
                    print(f"  product check: {len(str(nums[i]))}-digit x {len(str(nums[j]))}-digit = {len(str(modulus))}-digit number ({modulus.bit_length()} bits)  OK")
    if not ok:
        print("  no pair of listed numbers multiplies to another listed number")
    # dates / who in the section (first 600 chars without markup)
    plain = re.sub(r"<ref[^>]*>.*?</ref>|<ref[^>]*/>|\{\{.*?\}\}|\[\[|\]\]|'''", "", body, flags=re.S)
    plain = re.sub(r"\d[\d\s]{98,}\d", "<number>", plain)
    print("  text:", " ".join(plain.split())[:700])
