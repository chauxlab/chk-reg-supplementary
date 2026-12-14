#!/usr/bin/env python3
"""Shared functions of the search script. Standard library, PyYAML and curl.
Only search equations, DOIs and PMIDs are sent to external services."""
import csv, datetime, json, subprocess, time
import xml.etree.ElementTree as ET
from pathlib import Path

PUBMED = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = "tool=narrative-review-search"
PREPRINT = ("10.1101/", "10.64898/", "10.21203/", "10.31219/", "10.31234/", "10.26434/", "10.32388/")
TODAY = datetime.date.today().isoformat()
FIELDS = ["pmid", "doi", "layers", "year", "journal", "pub_type", "title", "preprint", "retracted"]

def curl(url, params=(), post=False, retries=4):
    """curl uses the system certificate store; TLS verification stays on."""
    cmd = ["curl", "-s", "-f", "-m", "90"] + ([] if post else ["-G"]) + [url]
    for kv in params: cmd += ["--data-urlencode", kv]
    for i in range(retries):
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode == 0 and r.stdout: return r.stdout
        time.sleep(2 + 2 * i)
    raise RuntimeError("no response from " + url)

def post(endpoint, params):
    return curl(PUBMED + endpoint, [TOOL] + [f"{k}={v}" for k, v in params.items()], post=True)

def esearch(term, retmax, sort):
    d = json.loads(post("esearch.fcgi", {"db": "pubmed", "term": term, "retmax": 10000 if retmax is None else retmax,
                                         "retmode": "json", "sort": sort}))["esearchresult"]
    time.sleep(0.5)
    return int(d["count"]), d["idlist"], d.get("querytranslation", "")

def efetch(pmids):
    out = []
    for i in range(0, len(pmids), 100):
        chunk = pmids[i:i+100]
        out.append(post("efetch.fcgi", {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"})); time.sleep(0.5)
    return out

def parse(xml_bytes):
    root = ET.fromstring(xml_bytes)
    recs = []
    for pa in root.findall("PubmedArticle"):
        mc = pa.find("MedlineCitation"); art = mc.find("Article")
        pmid = mc.findtext("PMID")
        title = "".join(art.find("ArticleTitle").itertext()).strip()
        ab = " ".join("".join(t.itertext()).strip() for t in art.findall("Abstract/AbstractText"))
        authors = []
        for a in art.findall("AuthorList/Author"):
            ln = a.findtext("LastName"); ini = a.findtext("Initials")
            if ln: authors.append(f"{ln}, {ini}" if ini else ln)
            elif a.findtext("CollectiveName"): authors.append(a.findtext("CollectiveName"))
        j = art.find("Journal")
        jt = j.findtext("Title") or ""
        ji = j.find("JournalIssue")
        vol = ji.findtext("Volume"); iss = ji.findtext("Issue")
        year = ji.findtext("PubDate/Year") or (ji.findtext("PubDate/MedlineDate") or "")[:4]
        pages = art.findtext("Pagination/MedlinePgn") or art.findtext("ELocationID") or ""
        doi = None
        for e in art.findall("ELocationID"):
            if e.get("EIdType") == "doi": doi = e.text
        for e in pa.findall("PubmedData/ArticleIdList/ArticleId"):
            if e.get("IdType") == "doi" and not doi: doi = e.text
        pts = [p.text for p in art.findall("PublicationTypeList/PublicationType")]
        recs.append(dict(pmid=pmid, title=title, ab=ab, authors=authors, journal=jt, vol=vol, iss=iss, year=year,
                         pages=pages if "." not in pages[:1] else "", doi=(doi or "").lower() or None, pts=pts))
    return recs

def is_preprint(r):
    return r.get("src") == "PPR" or bool(r["doi"] and r["doi"].startswith(PREPRINT))

def ris(r, layers, slug):
    """RIS record for the reference manager. Abstracts are removed before any file is shared."""
    L = ["TY  - JOUR"] + [f"AU  - {a}" for a in r["authors"]] + [f"TI  - {r['title']}"]
    if r["journal"]: L += [f"T2  - {r['journal']}", f"JO  - {r['journal']}"]
    if r.get("vol"): L.append(f"VL  - {r['vol']}")
    if r.get("iss"): L.append(f"IS  - {r['iss']}")
    if r.get("pages"):
        if "-" in r["pages"]: sp, ep = r["pages"].split("-", 1); L += [f"SP  - {sp}", f"EP  - {ep}"]
        else: L.append(f"SP  - {r['pages']}")
    if r["year"]: L.append(f"PY  - {r['year']}")
    if r["doi"]: L += [f"DO  - {r['doi']}", f"UR  - https://doi.org/{r['doi']}"]
    if r.get("pmid"): L += [f"AN  - {r['pmid']}", f"UR  - https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/"]
    if r["ab"]: L.append(f"AB  - {r['ab']}")
    tag = ",".join(layers)
    note = f"{slug} {TODAY}; layer {tag}"
    if is_preprint(r): note += "; PREPRINT (look for the published version)"
    if "Retracted Publication" in r.get("pts", []): note += "; RETRACTED"
    L += [f"KW  - {slug} layer {tag}", f"N1  - {note}", "ER  - "]
    return "\n".join(L) + "\n"

def row(r, layers):
    return {"pmid": r.get("pmid") or "", "doi": r["doi"] or "", "layers": ";".join(layers), "year": r["year"], "journal": r["journal"],
            "pub_type": ";".join(r.get("pts", [])), "title": r["title"], "preprint": "yes" if is_preprint(r) else "",
            "retracted": "yes" if "Retracted Publication" in r.get("pts", []) else ""}

def write_csv(path, rows, fields):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")

def already_captured(folder):
    """PMIDs and DOIs already present in any candidates-*.csv file."""
    k = {}
    for f in sorted(Path(folder).glob("candidates-*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            for x in (r.get("pmid"), (r.get("doi") or "").lower()):
                if x: k.setdefault(x, f.name)
    return k
