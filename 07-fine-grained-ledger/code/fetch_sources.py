# -*- coding: utf-8 -*-
"""Download the primary sources for article 7 into ../downloads/ (untrusted data).
Run:  python code/fetch_sources.py [group ...]
Groups: openai anthropic refs arxiv all. Writes downloads/MANIFEST.tsv (url, status, bytes, sha256, path).
Nothing downloaded is executed; read the files with `python -I`.
"""
import hashlib, os, sys, time, json
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
DL = os.path.join(os.path.dirname(HERE), "downloads")
UA = {"User-Agent": "ledger-article-7 fetch script (python-requests)"}

OPENAI_RAW = "https://raw.githubusercontent.com/openai/math/main/"
OPENAI_API = "https://api.github.com/repos/openai/math/"
ANTH_RAW = "https://raw.githubusercontent.com/anthropics/formal-math/main/"
ANTH_API = "https://api.github.com/repos/anthropics/formal-math/"
ETH_DIR = "preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/"

GROUPS = {
    "openai": [
        (OPENAI_RAW + "CONTENTS.md", "openai/CONTENTS.md"),
        (OPENAI_RAW + "history.md", "openai/history.md"),
        (OPENAI_RAW + "README.md", "openai/README.md"),
        (OPENAI_RAW + "lean/docs/378.md", "openai/lean_docs_378.md"),
        (OPENAI_RAW + "lean/formalization.yaml", "openai/formalization.yaml"),
        (OPENAI_RAW + "lean/ComparatorChallenges/SubexponentialSAT.lean", "openai/SubexponentialSAT.lean"),
        (OPENAI_RAW + ETH_DIR + "README.md", "openai/eth_README.md"),
        (OPENAI_RAW + ETH_DIR + "paper.pdf", "openai/eth_paper.pdf"),
        (OPENAI_API + "contents/" + ETH_DIR.rstrip("/"), "openai/api_contents_eth.json"),
        (OPENAI_API + "commits?path=" + ETH_DIR.rstrip("/") + "&per_page=20", "openai/api_commits_eth.json"),
        (OPENAI_API + "commits?path=lean/docs/378.md&per_page=20", "openai/api_commits_378md.json"),
        (OPENAI_API + "commits?per_page=1", "openai/api_commits_head.json"),
    ],
    "anthropic": [
        (ANTH_RAW + "README.md", "anthropic/README.md"),
        (ANTH_RAW + "eth/README.md", "anthropic/eth_README.md"),
        (ANTH_RAW + "eth/MainResults.lean", "anthropic/eth_MainResults.lean"),
        (ANTH_RAW + "eth/Statement.lean", "anthropic/eth_Statement.lean"),
        (ANTH_RAW + "eth/Challenge.lean", "anthropic/eth_Challenge.lean"),
        (ANTH_API + "contents/eth", "anthropic/api_contents_eth.json"),
        (ANTH_API + "commits?path=eth&per_page=30", "anthropic/api_commits_eth.json"),
        (ANTH_API + "commits?per_page=1", "anthropic/api_commits_head.json"),
        (ANTH_API + "contents/.github/workflows", "anthropic/api_contents_workflows.json"),
    ],
    "refs": [
        # Crossref metadata for the classical references (DOI, title, container, pages)
        ("https://api.crossref.org/works/10.1006/jcss.2000.1727", "refs/crossref_IP2001.json"),
        ("https://api.crossref.org/works/10.1006/jcss.2001.1774", "refs/crossref_IPZ2001.json"),
        ("https://api.crossref.org/works/10.1016/0925-7721(95)00022-2", "refs/crossref_GO1995.json"),
        ("https://api.crossref.org/works/10.1145/3186893", "refs/crossref_VWW2018.json"),
        ("https://api.crossref.org/works/10.1016/j.tcs.2005.09.023", "refs/crossref_Williams2005.json"),
        ("https://api.crossref.org/works/10.1137/15M1053128", "refs/crossref_BI2018.json"),
        ("https://api.crossref.org/works/10.1145/2746539.2746612", "refs/crossref_BI2015.json"),
        ("https://api.crossref.org/works/10.1109/FOCS.2015.14", "refs/crossref_ABV2015.json"),
        ("https://api.crossref.org/works/10.1109/FOCS.2014.76", "refs/crossref_Bringmann2014.json"),
        ("https://api.crossref.org/works/10.1145/2925416", "refs/crossref_Cygan2016.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611973075.86", "refs/crossref_PW2010.json"),
        ("https://api.crossref.org/works/10.1016/j.jcss.2006.04.007", "refs/crossref_CHKX2006.json"),
        ("https://api.crossref.org/works/10.1016/S0022-0000(03)00074-6", "refs/crossref_CJ2003.json"),
        ("https://api.crossref.org/works/10.1145/3170442", "refs/crossref_LMS2018_treewidth.json"),
        ("https://api.crossref.org/works/10.1137/16M1104834", "refs/crossref_LMS2018_slightly.json"),
        ("https://api.crossref.org/works/10.4086/toc.2010.v006a005", "refs/crossref_Marx2010.json"),
        ("https://api.crossref.org/works/10.1145/2488608.2488673", "refs/crossref_RV2013.json"),
        ("https://api.crossref.org/works/10.1145/1806689.1806772", "refs/crossref_Patrascu2010.json"),
        ("https://api.crossref.org/works/10.1109/FOCS.2014.53", "refs/crossref_AV2014.json"),
        ("https://api.crossref.org/works/10.1109/FOCS.2015.15", "refs/crossref_BK2015.json"),
        ("https://api.crossref.org/works/10.1007/978-3-642-11269-0_6", "refs/crossref_CIP2009.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611973730.9", "refs/crossref_AGV2015.json"),
        ("https://api.crossref.org/works/10.1145/2746539.2746594", "refs/crossref_AVY2015.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611973730.17", "refs/crossref_AWY2015.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611974331.ch87", "refs/crossref_CW2016.json"),
        ("https://api.crossref.org/works/10.1145/2591796.2591811", "refs/crossref_Williams2014APSP.json"),
        ("https://api.crossref.org/works/10.1137/15M1024524", "refs/crossref_Williams2018APSP.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611974331.ch90", "refs/crossref_AVW2016radius.json"),
        ("https://api.crossref.org/works/10.1109/FOCS.2016.56", "refs/crossref_BI2016regex.json"),
        ("https://api.crossref.org/works/10.1145/3188745.3188950", "refs/crossref_BRSVW2018.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611974331.ch89", "refs/crossref_KPP2016.json"),
        ("https://api.crossref.org/works/10.1145/3450524", "refs/crossref_ABHS2022.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611975482.3", "refs/crossref_ABHS2019.json"),
        ("https://api.crossref.org/works/10.1109/FOCS.2015.16", "refs/crossref_AW2015hamming.json"),
        ("https://api.crossref.org/works/10.1145/2897518.2897653", "refs/crossref_CPP2016cliquecover.json"),
        ("https://api.crossref.org/works/10.1145/3051094", "refs/crossref_GIKW2018.json"),
        ("https://api.crossref.org/works/10.1137/1.9781611973402.100", "refs/crossref_WY2014OV.json"),
        ("https://api.crossref.org/works/10.1137/090752286", "refs/crossref_VWW2013subgraphs.json"),
        ("https://api.crossref.org/works/10.1016/j.ipl.2003.10.004", "refs/crossref_EG2004.json"),
        ("https://api.crossref.org/works/10.1145/1250790.1250853", "refs/crossref_Chen2007.json"),
        # VW ICM 2018 survey and LMS 2011 survey (open copies)
        ("https://people.csail.mit.edu/virgi/eccentri.pdf", "refs/VW_ICM2018_eccentri.pdf"),
        ("https://www.cs.bme.hu/~dmarx/papers/survey-eth-beatcs.pdf", "refs/LMS2011_beatcs.pdf"),
    ],
    "arxiv": [
        ("https://export.arxiv.org/api/query?id_list=" + ",".join([
            "1412.0348", "1501.07053", "1404.1448", "1112.2275", "1402.0054", "1502.01063",
            "1010.3763", "1501.03201", "1409.4812", "1611.00918", "1511.06022", "1711.10425",
            "1807.03404", "1512.08147", "1704.01284", "1607.00277", "2610.06783", "2611.09764",
            "2612.05587", "2611.02650", "2611.05082", "2611.00517", "2610.41622", "2611.26080",
            "1210.3736", "1311.3836", "1509.08109", "1507.05106", "1706.01555"]) + "&max_results=40",
         "refs/arxiv_batch1.xml"),
    ],
}

ARXIV_PDFS = ["1412.0348", "1501.07053", "1404.1448", "1112.2275", "1402.0054", "1502.01063",
              "1010.3763", "1007.5450", "1407.6756", "1704.04546", "1511.07070", "1312.6680",
              "1404.0799", "1209.4403", "1808.08494", "2008.05106", "1504.01431", "1507.05106",
              "2610.06783", "2611.09764", "2612.05587", "2611.02650", "2611.05082", "1409.4812"]
GROUPS["pdfs"] = [("https://arxiv.org/pdf/" + a, "refs/pdf/arxiv_" + a + ".pdf") for a in ARXIV_PDFS] + [
    ("https://people.csail.mit.edu/rrw/2-csp-final.pdf", "refs/pdf/williams2005.pdf"),
    ("https://theoryofcomputing.org/articles/v006a005/v006a005.pdf", "refs/pdf/marx2010.pdf"),
    ("https://people.csail.mit.edu/virgi/tria-mmult-jacm.pdf", "refs/pdf/vww_jacm.pdf"),
    ("https://people.csail.mit.edu/virgi/diam.pdf", "refs/pdf/rv2013.pdf"),
]
CR = "https://api.crossref.org/works?rows=2&query.bibliographic="
GROUPS["crossref_queries"] = [
    (CR + "Abboud+Grandoni+Vassilevska+Williams+Subcubic+equivalences+between+graph+centrality+problems+APSP+and+diameter", "refs/crq_AGV2015.json"),
    (CR + "Abboud+Vassilevska+Williams+Wang+Approximation+and+fixed+parameter+subquadratic+algorithms+for+radius+and+diameter+in+sparse+graphs", "refs/crq_AVW2016.json"),
    (CR + "Cygan+Pilipczuk+Pilipczuk+Known+algorithms+for+Edge+Clique+Cover+are+probably+optimal", "refs/crq_CPP2016.json"),
    (CR + "Eisenbrand+Grandoni+On+the+complexity+of+fixed+parameter+clique+and+dominating+set", "refs/crq_EG2004.json"),
    (CR + "Alman+Williams+Probabilistic+polynomials+and+Hamming+nearest+neighbors", "refs/crq_AW2015.json"),
    (CR + "Lokshtanov+Marx+Saurabh+Lower+bounds+based+on+the+Exponential+Time+Hypothesis+Bulletin+EATCS", "refs/crq_LMS2011.json"),
    (CR + "Carmosino+Gao+Impagliazzo+Mihajlin+Paturi+Schneider+Nondeterministic+extensions+of+the+Strong+Exponential+Time+Hypothesis", "refs/crq_CGIMPS2016.json"),
    (CR + "Lincoln+Vassilevska+Williams+Williams+Tight+hardness+for+shortest+cycles+and+paths+in+sparse+graphs", "refs/crq_LVW2018.json"),
    (CR + "Baran+Demaine+Patrascu+Subquadratic+algorithms+for+3SUM", "refs/crq_BDP2008.json"),
    (CR + "Masek+Paterson+A+faster+algorithm+computing+string+edit+distances", "refs/crq_MP1980.json"),
    (CR + "Buchin+Buchin+Meulemans+Mulzer+Four+Soviets+walk+the+dog", "refs/crq_BBMM.json"),
    (CR + "Chan+More+logarithmic-factor+speedups+for+3SUM+(median,+)-convolution+and+some+geometric+3SUM-hard+problems", "refs/crq_Chan2020.json"),
    (CR + "Gronlund+Pettie+Threesomes+degenerates+and+love+triangles", "refs/crq_GP2018.json"),
    (CR + "Bjorklund+Determinant+sums+for+undirected+Hamiltonicity", "refs/crq_Bjorklund2014.json"),
    (CR + "Horowitz+Sahni+Computing+partitions+with+applications+to+the+knapsack+problem", "refs/crq_HS1974.json"),
    (CR + "Chen+Kanj+Xia+Improved+upper+bounds+for+vertex+cover", "refs/crq_CKX2010.json"),
    (CR + "Nesetril+Poljak+On+the+complexity+of+the+subgraph+problem", "refs/crq_NP1985.json"),
    (CR + "Roditty+Zwick+Replacement+paths+and+k+simple+shortest+paths+in+unweighted+directed+graphs", "refs/crq_RZ2012.json"),
    (CR + "Patrascu+Williams+On+the+possibility+of+faster+SAT+algorithms", "refs/crq_PW2010.json"),
    (CR + "Lokshtanov+Marx+Saurabh+Known+algorithms+on+graphs+of+bounded+treewidth+are+probably+optimal", "refs/crq_LMStw.json"),
    (CR + "Bjorklund+Husfeldt+Koivisto+Set+partitioning+via+inclusion-exclusion", "refs/crq_BHK2009.json"),
    (CR + "Grabowski+New+tabulation+and+sparse+dynamic+programming+based+techniques+for+sequence+similarity+problems", "refs/crq_Grabowski2016.json"),
    (CR + "Bille+Farach-Colton+Fast+and+compact+regular+expression+matching", "refs/crq_BFC2008.json"),
    (CR + "Impagliazzo+Paturi+Zane+Which+problems+have+strongly+exponential+complexity", "refs/crq_IPZ.json"),
    (CR + "Dinur+Mildly+exponential+reduction+from+gap+3SAT+to+polynomial-gap+label-cover", "refs/crq_Dinur2016.json"),
    (CR + "Dell+Husfeldt+Marx+Taslaman+Wahlen+Exponential+time+complexity+of+the+permanent+and+the+Tutte+polynomial", "refs/crq_DHMTW2014.json"),
    (CR + "Abboud+Backurs+Vassilevska+Williams+If+the+current+clique+algorithms+are+optimal+so+is+Valiant's+parser", "refs/crq_ABV2015clique.json"),
    (CR + "Vassilevska+Williams+On+some+fine-grained+questions+in+algorithms+and+complexity+ICM", "refs/crq_VW_ICM.json"),
    (CR + "Calabro+Impagliazzo+Paturi+A+duality+between+clause+width+and+clause+density+for+SAT", "refs/crq_CIP2006.json"),
    (CR + "Fomin+Kratsch+Woeginger+Exact+(exponential)+algorithms+for+the+dominating+set+problem", "refs/crq_FKW2004.json"),
]

GROUPS["more"] = [
    ("https://cs.ucsb.edu/~daniello/papers/surveyETH.pdf", "refs/pdf/lms2011_survey.pdf"),
    ("https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturi_2001_jcss.pdf", "refs/pdf/ip2001.pdf"),
    ("https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturiZane_2001_jcss.pdf", "refs/pdf/ipz2001.pdf"),
    ("https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoPaturi_2009_iwpec.pdf", "refs/pdf/cip2009.pdf"),
    ("https://raw.githubusercontent.com/anthropics/formal-math/main/3sum-apsp/README.md", "anthropic/3sum_apsp_README.md"),
    ("https://api.github.com/repos/anthropics/formal-math/commits?path=3sum-apsp&per_page=5", "anthropic/api_commits_3sum.json"),
]

GROUPS["pw2010"] = [
    ("https://khoury.northeastern.edu/~viola/classes/papers/PatrascuWilliamsSODA.pdf", "refs/pdf/pw2010.pdf"),
]


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def fetch(url, rel, manifest, retries=1):
    path = os.path.join(DL, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for attempt in range(retries + 1):
        try:
            r = requests.get(url, headers=UA, timeout=60)
        except Exception as e:  # network error
            manifest.append((url, "ERR " + type(e).__name__, 0, "", rel))
            print("ERR", url, e)
            return
        if r.status_code == 429 and attempt < retries:
            print("429, waiting 30 s:", url)
            time.sleep(30)
            continue
        break
    if r.status_code == 200:
        with open(path, "wb") as f:
            f.write(r.content)
        manifest.append((url, r.status_code, len(r.content), sha256(r.content), rel))
        print(r.status_code, len(r.content), rel)
    else:
        manifest.append((url, r.status_code, len(r.content), "", rel))
        print(r.status_code, "FAILED", url)
    time.sleep(0.7)


def main(groups):
    manifest = []
    for g in groups:
        for url, rel in GROUPS[g]:
            fetch(url, rel, manifest)
    mpath = os.path.join(DL, "MANIFEST.tsv")
    new = not os.path.exists(mpath)
    with open(mpath, "a", encoding="utf-8") as f:
        if new:
            f.write("fetched_utc\turl\tstatus\tbytes\tsha256\tpath\n")
        ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        for row in manifest:
            f.write(ts + "\t" + "\t".join(str(x) for x in row) + "\n")


if __name__ == "__main__":
    args = sys.argv[1:] or ["all"]
    if args == ["all"]:
        args = list(GROUPS)
    main(args)
