"""Verify bibliographic data through the CrossRef REST API.

Usage: python verify_dois.py OUTDIR
Writes one JSON file per DOI into OUTDIR (downloaded data, kept apart from code)
and prints a compact line per reference: DOI | year | container | volume(issue) | pages | title | authors.
Queries by DOI where the DOI is known; otherwise a bibliographic query (first hit, marked QUERY).
No third-party libraries; standard library only.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

DOIS = [
    "10.1017/S0305004100049252",   # Pollard 1974 p-1
    "10.2307/2007633",             # Williams 1982 p+1 (JSTOR DOI per Wikipedia)
    "10.1090/S0025-5718-1982-0658227-7",  # Williams 1982 AMS DOI (guess)
    "10.2307/1971363",             # Lenstra 1987 ECM
    "10.2307/2006496",             # Pollard 1978 rho for logs
    "10.1016/S0022-0000(76)80043-8",  # Miller 1976
    "10.1007/s00145-006-0433-6",   # Coron-May 2007
    "10.1090/S0025-5718-1990-1023756-8",  # Bach 1990
    "10.1090/S0894-0347-1989-1002631-0",  # Hafner-McCurley 1989
    "10.1007/3-540-44448-3_18",    # Hamdy-Moller 2000
    "10.1007/978-3-030-34578-5_9", # CSI-FiSh (guess)
    "10.1007/978-3-030-03332-3_15", # CSIDH (guess)
    "10.1007/978-3-031-31368-4_13", # SCALLOP
    "10.1007/978-3-030-45724-2_17", # Bonnetain-Schrottenloher
    "10.1007/978-3-030-45724-2_16", # Peikert (guess)
    "10.1007/978-3-031-30589-4_15", # Castryck-Decru 2023
    "10.1007/978-3-030-56880-1_3", # Boudot et al. 2020 (guess)
    "10.1515/jmc-2012-0016",       # Childs-Jao-Soukharev 2014
    "10.1016/j.jnt.2008.11.006",   # Jao-Miller-Venkatesan 2009
    "10.1137/S0097539703436345",   # Kuperberg 2005
    "10.1137/S0097539795293172",   # Shor 1997
    "10.1090/S0025-5718-2010-02373-7",  # Sutherland 2011 HCP CRT
    "10.1090/S0025-5718-07-01980-1",    # Broker-Stevenhagen 2007
    "10.1145/1060590.1060660",     # Hallgren STOC 2005
    "10.1007/BFb0091534",          # Lenstra-Lenstra NFS book 1993
    "10.2307/1968235",             # Lehmer 1930 (guess)
    "10.1090/S0025-5718-1993-1199989-X",  # Atkin-Morain 1993
    "10.1090/S0025-5718-06-01890-4",      # Morain 2007
    "10.1090/mcom/3281",           # Grenie-Molteni 2018 (guess)
    "10.1090/S0025-5718-08-02200-X",  # Enge 2009 (guess)
    "10.6028/NIST.FIPS.186-5",     # FIPS 186-5
    "10.1007/11593447_2",          # Jao-Miller-Venkatesan Asiacrypt 2005 (guess)
    "10.1007/3-540-69053-0_18",    # Shoup 1997 generic lower bounds (guess)
    "10.1090/S0025-5718-96-00752-2",  # Bach-Sorenson 1996 (guess)
    "10.1090/S0025-5718-07-02017-1",  # Belabas-Diaz y Diaz-Friedman 2008 (guess)
    "10.3934/amc.2021055",         # Biasse-Erukulangara 2021
    "10.1109/FOCS52979.2021.00109", # Wesolowski FOCS 2021 (guess)
]

QUERIES = [
    "Wesolowski The supersingular isogeny path and endomorphism ring problems are equivalent FOCS 2021",
    "Wesolowski Orientations and the supersingular endomorphism ring problem Eurocrypt 2022",
    "Bisson Computing endomorphism rings of elliptic curves under the GRH Journal of Mathematical Cryptology 2012",
    "Miller Riemann's hypothesis and tests for primality Journal of Computer and System Sciences 1976",
    "Beullens Kleinjung Vercauteren CSI-FiSh efficient isogeny based signatures through class group computations",
    "Castryck Lange Martindale Panny Renes CSIDH an efficient post-quantum commutative group action",
    "Peikert He gives C-sieves on the CSIDH",
    "Boudot Gaudry Guillevic Heninger Thome Zimmermann comparing the difficulty of factorization and discrete logarithm 240-digit experiment",
    "Lehmer An extended theory of Lucas functions Annals of Mathematics 1930",
    "Lucas Theorie des fonctions numeriques simplement periodiques American Journal of Mathematics 1878",
    "Grenie Molteni Explicit bounds for generators of the class group Mathematics of Computation",
    "Enge The complexity of class polynomial computation via floating point approximations",
    "Jao Miller Venkatesan Do all elliptic curves of the same order have the same difficulty of discrete log",
    "Buchmann A subexponential algorithm for the determination of class groups and regulators of algebraic number fields",
    "Bach Sorenson Explicit bounds for primes in residue classes Mathematics of Computation 1996",
    "Belabas Diaz y Diaz Friedman Small generators of the ideal class group",
    "Shoup Lower bounds for discrete logarithms and related problems Eurocrypt 1997",
    "Castagnos Laguillaumie Linearly homomorphic encryption from DDH CT-RSA 2015",
    "Wesolowski Efficient verifiable delay functions Eurocrypt 2019",
    "Biasse Erukulangara A proof of the conjectured run time of the Hafner-McCurley class group algorithm",
]

UA = "research-bibliography-check/1.0 (mailto:noreply@example.org)"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            if attempt == 0:
                time.sleep(3)
            else:
                return {"error": str(e)}


def fmt(item, tag=""):
    if "error" in item:
        return f"{tag}ERROR {item['error']}"
    title = " ".join(item.get("title") or ["?"])
    auth = "; ".join(
        f"{a.get('family','?')}, {a.get('given','')}".strip() for a in item.get("author", [])
    ) or "?"
    cont = " ".join(item.get("container-title") or item.get("short-container-title") or ["?"])
    year = "?"
    for k in ("published-print", "published-online", "issued", "created"):
        dp = item.get(k, {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            year = dp[0][0]
            break
    vol = item.get("volume", "")
    iss = item.get("issue", "")
    page = item.get("page", "")
    return f"{tag}{item.get('DOI','?')} | {year} | {cont} | {vol}({iss}) | {page} | {title} | {auth}"


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for doi in DOIS:
        data = get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe=""))
        item = data.get("message", data)
        safe = doi.replace("/", "_")
        with open(os.path.join(outdir, safe + ".json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        print(fmt(item))
        time.sleep(0.5)
    for q in QUERIES:
        data = get("https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(q))
        items = data.get("message", {}).get("items", []) if "error" not in data else []
        with open(os.path.join(outdir, "query_" + q[:40].replace(" ", "_") + ".json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        print(f"QUERY: {q}")
        if not items:
            print("  " + fmt(data))
        for it in items[:3]:
            print("  " + fmt(it))
        time.sleep(0.5)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "crossref_out")
