#!/usr/bin/env python3
"""Searches of the narrative critical review. Equations in equations.yaml, next to this file.
Usage: python3 search.py {pubmed|europepmc|citations|targeted|notices}
Order used in the review: pubmed, europepmc, citations, targeted, notices. Output goes to ../records/.
The notices step checks the DOIs of ../selection/S1_core-studies.csv in PubMed and Crossref.
The citations step reads OPENALEX_API_KEY from the environment if present (it is never printed).
Note: databases change over time, so a new run does not reproduce the published counts."""
import csv, html, json, os, re, sys, time
import xml.etree.ElementTree as ET
from pathlib import Path
import yaml
from common import *

EP = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
SLUG = "chk-reg"
LOG = ["date", "step", "id", "description", "total", "retrieved", "query"]

def fetch(pmids):
    recs = []
    for x in efetch(pmids): recs += parse(x)
    return recs

def log_run(out, step, counts):
    """Cumulative log of every search run, with its literal equation and counts."""
    f = out / "search-log.csv"
    rows = list(csv.DictReader(open(f, encoding="utf-8"))) if f.exists() else []
    q = counts.get("queries") or {"seeds": {"total": counts.get("unique_references", ""), "retrieved": counts.get("new_records", ""),
                                            "query": ";".join(s["doi"] for s in counts.get("seeds", []))}}
    for k, v in q.items():
        rows.append({"date": TODAY, "step": step, "id": k, "description": v.get("description", ""), "total": v.get("total", ""),
                     "retrieved": v.get("retrieved", ""), "query": v.get("query", "")})
    write_csv(f, rows, LOG)

def save(out, name, pairs, counts):
    """pairs: list of (record, layers). Writes candidates-<name>.csv/.ris and counts-<name>.json."""
    write_csv(out / f"candidates-{name}.csv", [row(r, l) for r, l in pairs], FIELDS)
    (out / f"candidates-{name}.ris").write_text("\n".join(ris(r, l, SLUG) for r, l in pairs), encoding="utf-8")
    counts.update(date=TODAY, new_records=len(pairs))
    write_json(out / f"counts-{name}.json", counts)
    log_run(out, name, counts)
    print(name, "->", len(pairs), "records")
    for k, v in counts.get("queries", {}).items(): print(" ", k, "found", v["total"], "retrieved", v["retrieved"])

def deduplicate(recs, layers_of):
    seen, uni = {}, []
    for r in recs:
        layers = layers_of(r); d = r["doi"]
        if d and d in seen: seen[d][1][:] = sorted(set(seen[d][1] + layers)); continue
        pair = (r, list(layers)); uni.append(pair)
        if d: seen[d] = pair
    return uni

def pubmed(out, cfg, name="pubmed", key="pubmed", only_new=False):
    known = already_captured(out) if only_new else {}
    q, pool = {}, {}
    for e in cfg[key]:
        n, ids, _ = esearch(e["query"], e.get("cap"), "relevance")
        q[e["id"]] = {"description": e.get("description", ""), "total": n, "retrieved": len(ids), "query": e["query"]}
        for p in ids: pool.setdefault(p, []).append(e["id"])
    uni = deduplicate(fetch(list(pool)), lambda r: pool[r["pmid"]])
    if only_new:
        uni = [(r, l) for r, l in uni if r["pmid"] not in known and (r["doi"] or "-") not in known]
    save(out, name, uni, {"queries": q, "unique_pmids": len(pool)})

def targeted(out, cfg):
    (out / "candidates-targeted.csv").unlink(missing_ok=True)
    pubmed(out, cfg, name="targeted", key="targeted", only_new=True)

def clean(t):
    return re.sub(r"<[^>]+>", "", html.unescape(html.unescape(t or ""))).strip()

def europepmc(out, cfg):
    (out / "candidates-europepmc.csv").unlink(missing_ok=True)
    known = already_captured(out); q, pool = {}, {}
    for e in cfg["europepmc"]:
        res, cursor, hit, cap = [], "*", 0, e.get("cap")
        while True:
            d = json.loads(curl(EP, [f"query={e['query']}", "format=json", "resultType=core", "pageSize=100", f"cursorMark={cursor}"]))
            hit = d["hitCount"]; page = d.get("resultList", {}).get("result", []); res += page
            nxt = d.get("nextCursorMark")
            if cap and len(res) >= cap: res = res[:cap]; break
            if not page or not nxt or nxt == cursor or len(res) >= hit: break
            cursor = nxt; time.sleep(0.4)
        q[e["id"]] = {"description": e.get("description", ""), "total": hit, "retrieved": len(res), "query": e["query"]}
        for x in res:
            ji = x.get("journalInfo") or {}
            au = [f"{a['lastName']}, {a.get('initials', '')}".rstrip(", ") if a.get("lastName") else a.get("collectiveName", "")
                  for a in (x.get("authorList") or {}).get("author", []) or []]
            r = dict(src=x.get("source"), pmid=x.get("pmid"), doi=(x.get("doi") or "").lower() or None, title=clean(x.get("title")),
                     ab=clean(x.get("abstractText")), authors=[a for a in au if a], journal=(ji.get("journal") or {}).get("title") or "",
                     vol=ji.get("volume"), iss=ji.get("issue"), year=str(x.get("pubYear") or ""), pages=x.get("pageInfo") or "",
                     pts=(x.get("pubTypeList") or {}).get("pubType", []))
            key = r["doi"] or f"{x.get('source')}:{x.get('id')}"
            pool.setdefault(key, (r, []))[1].append(e["id"])
    new = [(r, l) for r, l in pool.values() if (r["pmid"] or "-") not in known and (r["doi"] or "-") not in known]
    save(out, "europepmc", new, {"queries": q, "unique_in_source": len(pool)})

def citations(out, cfg):
    (out / "candidates-citations.csv").unlink(missing_ok=True)
    known = already_captured(out); k = os.environ.get("OPENALEX_API_KEY")
    def oa(params):
        return json.loads(curl("https://api.openalex.org/works", [f"{a}={b}" for a, b in params.items()] + ([f"api_key={k}"] if k else [])))["results"]
    refs, seeds = {}, []
    for s in cfg["seeds"]:
        w = oa({"filter": f"doi:https://doi.org/{s}", "select": "id,referenced_works"})
        seeds.append({"doi": s, "found": bool(w), "references": len(w[0]["referenced_works"]) if w else 0})
        if w:
            for r in w[0]["referenced_works"]: refs.setdefault(r.split("/")[-1], []).append(s)
    ids, pmids = list(refs), []
    for i in range(0, len(ids), 50):
        for w in oa({"filter": "openalex:" + "|".join(ids[i:i + 50]), "per-page": 50, "select": "id,ids"}):
            p = ((w.get("ids") or {}).get("pmid") or "").rstrip("/").split("/")[-1]
            if p and p not in known: pmids.append(p)
        time.sleep(0.3)
    new = [(r, l) for r, l in deduplicate(fetch(pmids), lambda r: ["T"]) if (r["doi"] or "-") not in known]
    save(out, "citations", new, {"seeds": seeds, "unique_references": len(ids)})

def core_dois(root):
    rows = csv.DictReader(open(root / "selection" / "S1_core-studies.csv", encoding="utf-8"))
    return sorted({r["doi"].strip().rstrip(".,;").lower() for r in rows if r["doi"].strip()})

def notices(out, cfg):
    """Errata and retraction notices. PubMed and Crossref do not see the same items, so both are queried. Only the DOI is sent."""
    dois = core_dois(out.parent)
    rows, failed = [], []
    types = ("RetractionIn", "PartialRetractionIn", "ExpressionOfConcernIn", "ErratumIn", "CorrectionIn", "RepublishedIn")
    for doi in dois:
        try:
            for it in json.loads(curl("https://api.crossref.org/works", [f"filter=updates:{doi}"]))["message"]["items"]:
                for u in it.get("update-to", []):
                    if u.get("DOI", "").lower() == doi:
                        rows.append({"doi": doi, "source": "crossref", "notice": u.get("type", ""), "detail": it.get("DOI", "")})
            n, ids, _ = esearch(f"{doi}[AID]", 5, "relevance")
            if len(ids) != 1: failed.append(f"{doi} (no single PubMed record)"); continue
            for x in efetch(ids):
                for c in ET.fromstring(x).iter("CommentsCorrections"):
                    if c.get("RefType") in types:
                        rows.append({"doi": doi, "source": "pubmed", "notice": c.get("RefType"), "detail": c.findtext("PMID") or c.findtext("RefSource") or ""})
        except Exception as e:
            failed.append(f"{doi} ({type(e).__name__})")
        time.sleep(0.3)
    write_csv(out / "editorial-notices.csv", rows, ["doi", "source", "notice", "detail"])
    write_json(out / "counts-notices.json", {"date": TODAY, "dois_checked": len(dois), "with_notices": len({f["doi"] for f in rows}), "incomplete": failed})
    print(len(dois), "DOIs |", len({f["doi"] for f in rows}), "with notices |", len(failed), "incomplete:", failed)
    print("Records without a DOI are not checked here.")

if __name__ == "__main__":
    steps = {"pubmed": pubmed, "europepmc": europepmc, "citations": citations, "targeted": targeted, "notices": notices}
    if len(sys.argv) != 2 or sys.argv[1] not in steps: sys.exit(__doc__)
    here = Path(__file__).resolve().parent
    out = here.parent / "records"; out.mkdir(exist_ok=True)
    cfg = yaml.safe_load((here / "equations.yaml").read_text(encoding="utf-8"))
    steps[sys.argv[1]](out, cfg)
