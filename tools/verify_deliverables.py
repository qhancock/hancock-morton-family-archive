# -*- coding: utf-8 -*-
"""Independent release checks for the Hancock-Morton family archive."""
import collections
import hashlib
import json
import os
import re
import sys
import zipfile

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site")
ZIP = os.path.join(ROOT, "Hancock_Morton_Christmas_Archive.zip")
PDF = os.path.join(ROOT, "Hancock_Morton_Family_History.pdf")
failures = []
notes = []


def check(cond, msg):
    if cond:
        notes.append("PASS " + msg)
    else:
        failures.append("FAIL " + msg)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


data = json.load(open(os.path.join(SITE, "data", "family.json"), encoding="utf-8"))
P = {p["id"]: p for p in data["people"]}
S = {s["id"]: s for s in data["sources"]}
A = {a["id"]: a for a in data["artifacts"]}
E = {e["id"]: e for e in data["events"]}
PL = {p["id"]: p for p in data["places"]}
C = {c["id"]: c for c in data["chapters"]}

# --- data uniqueness / references ---
for name, coll, key in [("people", data["people"], "id"), ("sources", data["sources"], "id"),
                        ("artifacts", data["artifacts"], "id"), ("events", data["events"], "id"),
                        ("places", data["places"], "id"), ("chapters", data["chapters"], "id")]:
    dups = [k for k, v in collections.Counter(x[key] for x in coll).items() if v > 1]
    check(not dups, f"unique {name} ids ({len(coll)} rows)")

errs = []
for p in data["people"]:
    for rel in ("father", "mother"):
        if p.get(rel) and p[rel] not in P:
            errs.append(("person", p["id"], rel, p[rel]))
    for rel in ("spouses", "children", "siblings"):
        for x in p.get(rel) or []:
            if isinstance(x, dict) and x.get("id") and x["id"] not in P:
                # J_Krausz_unknown is a documented name-only placeholder for Madeleine's first husband.
                if x["id"] == "J_Krausz_unknown":
                    continue
                errs.append(("person", p["id"], rel, x["id"]))
    for sid in p.get("sources") or []:
        if sid not in S:
            errs.append(("person-source", p["id"], sid))
    pt = p.get("portrait")
    src = pt.get("src") if isinstance(pt, dict) else pt
    if src and not os.path.exists(os.path.join(SITE, src)):
        errs.append(("portrait", p["id"], src))
for a in data["artifacts"]:
    if a.get("sourceId") and a["sourceId"] not in S:
        errs.append(("artifact-source", a["id"], a["sourceId"]))
    for pid in a.get("personIds") or []:
        if pid not in P:
            errs.append(("artifact-person", a["id"], pid))
    for k in ("image", "thumb"):
        if a.get(k) and not os.path.exists(os.path.join(SITE, a[k])):
            errs.append(("artifact-img", a["id"], k, a[k]))
for e in data["events"]:
    if e.get("placeId") and e["placeId"] not in PL:
        errs.append(("event-place", e["id"], e["placeId"]))
    for pid in e.get("personIds") or []:
        if pid not in P:
            errs.append(("event-person", e["id"], pid))
    for sid in e.get("sourceIds") or []:
        if sid not in S:
            errs.append(("event-source", e["id"], sid))
    if e.get("image") and not os.path.exists(os.path.join(SITE, e["image"])):
        errs.append(("event-img", e["id"], e["image"]))
for pl in data["places"]:
    for pid in pl.get("personIds") or []:
        if pid not in P:
            errs.append(("place-person", pl["id"], pid))
    for eid in pl.get("eventIds") or []:
        if eid not in E:
            errs.append(("place-event", pl["id"], eid))
    if pl.get("image") and not os.path.exists(os.path.join(SITE, pl["image"])):
        errs.append(("place-img", pl["id"], pl["image"]))
    if not isinstance(pl.get("lat"), (int, float)) or not isinstance(pl.get("lng"), (int, float)):
        errs.append(("place-coords", pl["id"], pl.get("lat"), pl.get("lng")))
for c in data["chapters"]:
    for pid in c.get("personIds") or []:
        if pid not in P:
            errs.append(("chapter-person", c["id"], pid))
    for sid in c.get("sourceIds") or []:
        if sid not in S:
            errs.append(("chapter-source", c["id"], sid))
    if c.get("image") and not os.path.exists(os.path.join(SITE, c["image"])):
        errs.append(("chapter-img", c["id"], c["image"]))
for dl in data["downloads"]:
    if not dl["href"].startswith(("http", "data:")) and not os.path.exists(os.path.join(SITE, dl["href"])):
        errs.append(("download", dl["href"]))
check(not errs, "all person/source/asset links resolve")
if errs:
    for x in errs[:20]:
        notes.append("  " + repr(x))

rec = []
for p in data["people"]:
    for rel in ("father", "mother"):
        par = p.get(rel)
        if par:
            kids = [x.get("id") if isinstance(x, dict) else x for x in (P[par].get("children") or [])]
            if p["id"] not in kids:
                rec.append((p["id"], "missing from parent children", par, rel))
    for x in p.get("children") or []:
        cid = x.get("id") if isinstance(x, dict) else x
        if cid and p["id"] not in (P[cid].get("father"), P[cid].get("mother")):
            rec.append((p["id"], "child lacks parent link", cid))
check(not rec, "parent/child links reciprocal")
if rec:
    for x in rec[:20]:
        notes.append("  " + repr(x))

check(len(data["people"]) == 188 and len(data["sources"]) == 149 and len(data["artifacts"]) == 47
      and len(data["events"]) == 69 and len(data["places"]) == 21 and len(data["chapters"]) == 9,
      "canonical counts match README (188/149/47/69/21/9)")
check(all(f"X{i}" in S for i in range(39, 89)), "follow-up sources X39-X88 present (50 new sources)")
check(data["meta"]["rootId"] in P and P[data["meta"]["rootId"]]["name"] == "Quinn Morton Hancock",
      "root person is Quinn Morton Hancock")
check(all(p.get("confidence") in {"documented", "family-reported", "family", "lead", "open", "unknown", "unknown-open"} for p in data["people"]),
      "every person carries a recognized confidence label")

# names every family member gave us
all_names = " ".join(p.get("name", "") + " " + p.get("displayName", "") for p in data["people"])
for required in ["Quinn Morton Hancock", "Tate Morton Hancock", "Sydney Nicole Hancock", "Gregory Robert Hancock",
                 "Goldie Melissa Morton", "Robert Sidney Hancock", "Marta Justus", "Madeleine", "Carl Bernard Morton",
                 "Sharon Cecilia Boyer", "Sidney A. Hancock", "Clarabell", "Violet May Lipscombe",
                 "Dr. David G. Morton", "Goldie Jakubowitz Morton", "Israel Goldstein", "Hannah Jacobs Goldstein",
                 "Abraham Jakubowitz", "Dora Zyslja Birencholc", "Clara B. (Clarabell) Ahnfeldt", "Marian Morton", "Hannah Morton",
                 "John A. Hancock", "Thomas Tyley Hancock", "Maria Catherine Salsman", "Carl Ahnfeldt",
                 "Anna Anderson (Andersson)", "Charles Bromes Lipscombe", "Sarah Ann Burgess",
                 "Frederick George Lipscomb", "Mary Ann Wild Law", "William Burgess", "Edith Short",
                 "Winifred Geraldine Lipscombe", "Florence Maud Lipscombe", "Mordechai David Jakubowicz",
                 "Rose Jakubowicz", "Moshe Aaron Goldstein", "Yisrael Baruch Birencholc"]:
    check(required.lower() in all_names.lower(), f"dataset names {required}")

# follow-up key facts kept honest and visible
def ptext(pid):
    p = P[pid]
    return " ".join([p.get("summary", ""), p.get("notes", "")] + p.get("story", []))
check("Riseberga" in ptext("H_Clarabell") and "probable" in ptext("H_Clarabell").lower(), "Clara Ahnfeldt birth at Riseberga labelled probable")
check("Anna Anderson" in json.dumps(P["H_Clarabell"], ensure_ascii=False) and "not Anna Lindquist" in json.dumps(P["H_Clarabell"], ensure_ascii=False), "Clara's parents Carl Ahnfeldt and Anna Anderson (not Lindquist)")
check("medium-high" in json.dumps(P["H_John"].get("facts", []), ensure_ascii=False).lower() and "Nova Scotia" in ptext("H_John"), "John A. Hancock Nova Scotia parentage medium-high")
check("Boston" in ptext("H_John") and "Nova Scotia" in ptext("H_John"), "John A. Hancock Boston/Massachusetts vs Nova Scotia conflict kept")
check("medium-high" in ptext("M_HannahG").lower() and "first cousins" in ptext("M_David").lower(), "Hannah-Abraham sibling link / cousin marriage labelled probable")
check("unlinked" in ptext("M_Dora").lower() or "unlinked" in ptext("M_HannahG").lower(), "Holocaust candidates described as unlinked leads only")
check("unconfirmed" in ptext("M_David").lower() and "Mordka" in ptext("M_David"), "David arrival as Mordka and unconfirmed Canadian father candidate")
check("Michigan" in ptext("M_Goldie") and "Toronto" in ptext("M_Goldie"), "Goldie Toronto vs Michigan birthplace conflict kept")
check("S. E. Bacon" in ptext("H_FlorenceMaud") and "Leo Fix" in ptext("H_Winifred"), "Lipscombe sisters' marriages in people data")
for eid, label in [("e_john_hancock_death", "John A. Hancock 1909 murder/burial"),
                   ("e_clara_birth", "Clara 1876 birth"), ("e_1898_hancock_marriage", "1898 Butte marriage"),
                   ("e_clara_steinbock_marriage_1909", "1909 Helena Steinbock marriage"),
                   ("e_clara_steinbock_remarriage_1918", "1918 Bellingham remarriage"),
                   ("e_lipscombe_marriage_1890", "1890 Lipscombe marriage"),
                   ("e_lipscombe_1907_arrival", "1907 Portland arrival"),
                   ("e_winifred_fix_marriage", "1926 Winifred marriage"),
                   ("e_sarah_lipscombe_death", "1945 Sarah death"), ("e_charles_lipscombe_death", "1953 Charles death"),
                   ("e_israel_goldstein_birth", "1873 Israel birth"), ("e_goldstein_arrival_1921", "1921 S.S. Finland arrival"),
                   ("e_david_naturalization_1926", "1926 naturalization declaration"),
                   ("e_david_goldie_marriage_1932", "1932 Windsor marriage"),
                   ("e_goldstein_1930_census", "1930 census"), ("e_morton_1940_census", "1940 census")]:
    check(eid in E, "event present: " + label + " (" + eid + ")")
for plid in ("wolfville", "riseberga", "windsor"):
    check(plid in PL and isinstance(PL[plid].get("lat"), (int, float)) and isinstance(PL[plid].get("lng"), (int, float)),
          "new place with coordinates: " + plid)
for aid in ("a_john_hancock_death_1909", "a_john_hancock_headstone", "a_hancock_kings_county_clipping",
            "a_hancock_ahnfeldt_marriage_1898", "a_steinbock_hancock_marriage_1909", "a_steinbock_remarriage_1918",
            "a_charles_lipscombe_death_1953", "a_sarah_lipscombe_death_1945", "a_winifred_lipscombe_fix_marriage_1926",
            "a_israel_goldstein_gravestone", "a_hannah_goldstein_gravestone", "a_abraham_dora_jakubowitz_gravestone"):
    check(aid in A, "new artifact present: " + aid)

# narrative must not carry the superseded statements
chap_text = "\n".join(p for c in data["chapters"] for p in c.get("paragraphs", []))
for stale in ["daughter of Carl Ahnfeldt and Anna Lindquist", "the marriage details remain a lead",
              "No parents for Charles or Sarah are known", "origins of John Hancock and Clarabell Ahnsefeldt",
              "when David arrived and naturalized", "exact date and place of David Morton’s marriage",
              "Who were John Hancock’s parents, where was he born, and when did he die",
              "Did Charles Lipscombe and Sarah Ann Burgess marry in England"]:
    check(stale not in chap_text, "stale statement removed from chapters: " + stale[:55])
for chid, needle in [("ch1", "Riseberga"), ("ch1", "Thomas Tyley Hancock"), ("ch1", "Anna Anderson"),
                     ("ch5", "S.S. Finland"), ("ch5", "Windsor"), ("ch5", "first cousins"),
                     ("ch7", "Mordechai David"), ("ch8", "unlinked leads")]:
    check(needle in "\n".join(C[chid].get("paragraphs", [])), f"{chid} carries new evidence: {needle}")

# --- built HTML checks ---
for fn in ("index.html", "book.html"):
    html = open(os.path.join(SITE, fn), encoding="utf-8").read()
    check(len(html) > 100000, f"{fn} built and substantial ({len(html)//1024} KB)")
    # runtime network calls must not exist: allow source hyperlinks but no fetch/XHR/websocket/CDN script/link
    bad = []
    for pat in [r"<script[^>]+src=[\"']https?://", r"<link[^>]+href=[\"']https?://", r"\bfetch\s*\(", r"XMLHttpRequest", r"WebSocket\s*\("]:
        if re.search(pat, html, re.I):
            bad.append(pat)
    check(not bad, f"{fn} has no runtime network calls or remote script/style dependencies")
    local_refs = set(re.findall(r"(?:src|href)=[\"']([^\"'#]+?)[\"']", html))
    local_refs = {r for r in local_refs if not re.match(r"^(https?:|data:|mailto:|javascript:)", r) and "${" not in r}
    missing = [r for r in sorted(local_refs) if not os.path.exists(os.path.join(SITE, r.split("?")[0])) and r not in ("index.html", "book.html")]
    # links to hashes / same-doc anchors and downloads with ids are not in href captures
    check(not missing, f"{fn} local src/href targets exist ({len(local_refs)} refs)")
    if missing:
        notes.append("  missing: " + repr(missing[:15]))
    check("http://" not in html.split("<style")[0] if "<style" in html else True, f"{fn} head has no remote dependencies")

# --- PDF ---
try:
    import fitz  # type: ignore
    doc = fitz.open(PDF)
    text = "\n".join(page.get_text() for page in doc)
    check(len(doc) == 78, f"PDF page count 78 (got {len(doc)})")
    check("Hancocks" in text and "Mortons" in text, "PDF contains cover title")
    check("Madeleine" in text and "Sidney" in text and "Boyer" in text, "PDF contains core family names")
    check("Częstochowa" in text and "Goldie Jakubowitz Morton" in text and "Clara B. Steinbock" in text, "PDF contains the 25 Dec Goldstein/Ahnfeldt additions")
    for kw in ["John A. Hancock", "Thomas Tyley Hancock", "Riseberga", "Anna Anderson", "Charles Bromes Lipscombe",
               "S.S. Finland", "Mordka", "Windsor", "Yisrael bar Moshe Aharon", "Mordechai David",
               "Winifred Geraldine Lipscombe", "Sarah Ann Burgess"]:
        check(kw in text, "PDF contains follow-up text: " + kw)
    check("the marriage details remain a lead" not in text and "No parents for Charles or Sarah are known" not in text
          and "the origins of John Hancock and Clarabell Ahnsefeldt" not in text,
          "PDF narrative no longer carries superseded statements")
    check(doc.metadata.get("title"), "PDF has title metadata")
    img_pages = sum(1 for page in doc if page.get_images(full=True))
    check(img_pages >= 8, f"PDF carries embedded images on {img_pages} pages")
except Exception as ex:
    failures.append("FAIL PDF check: " + repr(ex))

# --- GEDCOM ---
for fn in ("family.ged", os.path.join("site", "family.ged")):
    g = open(os.path.join(ROOT, fn), encoding="utf-8").read()
    inni = len(re.findall(r"^0 @[^@]+@ INDI$", g, re.M))
    fam = len(re.findall(r"^0 @[^@]+@ FAM$", g, re.M))
    check(inni == 188 and fam == 76, f"{fn}: {inni} individuals, {fam} families")
    check("Quinn Morton /Hancock/" in g or "Quinn Morton Hancock" in g, f"{fn} contains root person")
check(sha(os.path.join(ROOT, "family.ged")) == sha(os.path.join(SITE, "family.ged")), "GEDCOM root/site copies identical")
check(sha(PDF) == sha(os.path.join(SITE, "Hancock_Morton_Family_History.pdf")), "PDF root/site copies identical")

# --- zip ---
z = zipfile.ZipFile(ZIP)
names = z.namelist()
prefix = "Hancock_Morton_Christmas_Archive/"
check(len(names) == len(set(names)), f"zip has no duplicate entries ({len(names)})")
mism = []
missing = []
for name in names:
    rel = name[len(prefix):] if name.startswith(prefix) else name
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    if not os.path.exists(p):
        missing.append(rel)
    elif hashlib.sha256(z.read(name)).hexdigest() != sha(p):
        mism.append(rel)
check(not missing, "every zip entry exists on disk")
check(not mism, "every zip entry matches current disk file")
for need in ["README.md", "Hancock_Morton_Family_History.pdf", "family.ged", "site/index.html", "site/book.html",
             "site/Hancock_Morton_Family_History.pdf", "site/family.ged", "site/qa/qa.cjs",
             "site/screenshots/qa-report.json", "research/story_draft.md", "research/deep-ancestry/dossier.md",
             "research/hancock2/followup_dec25.md", "research/hancock2/followup_findings.json",
             "research/hancock2/lipscombe_followup.md", "research/hancock2/lipscombe_followup_findings.json",
             "research/morton/followup_dec25.md", "research/morton/followup_findings.json"]:
    check(prefix + need in names, "zip contains " + need)
check(not any("/work/" in n or "/captures/" in n or "/__pycache__/" in n or "/node_modules/" in n for n in names),
      "zip excludes work/captures/caches/node_modules")
for newimg in ["site/assets/docs/john_a_hancock_death_certificate_1909.jpg",
               "site/assets/docs/john_hancock_kings_county_clipping_1909.jpg",
               "site/assets/docs/charles_bromes_lipscombe_death_certificate_1953.jpg",
               "site/assets/docs/sarah_ann_lipscombe_death_certificate_1945.jpg",
               "site/assets/docs/winifred_lipscombe_fix_marriage_1926.jpg",
               "site/assets/photos/israel_goldstein_gravestone.jpg",
               "site/assets/photos/hannah_goldstein_gravestone.jpg",
               "site/assets/photos/abraham_dora_jakubowitz_gravestone.jpg"]:
    check(prefix + newimg in names, "zip contains new artifact image: " + newimg.split("/")[-1])

# --- QA report ---
rep = json.load(open(os.path.join(SITE, "screenshots", "qa-report.json"), encoding="utf-8"))
check(rep.get("ok") is True and not rep.get("failures"), "QA report ok with no failures")
check(len(rep.get("checks", [])) == 95 and all(c.get("pass") or c.get("ok") for c in rep["checks"]), "QA report 95/95 checks")
check(all(not (c.get("console") or c.get("pageerror") or c.get("requestfailed") or c.get("httpErrors")) for c in rep["consoleIssues"]),
      "QA report zero console/page/network errors")

# --- dossier / source depth ---
research = os.path.join(ROOT, "research")
for rel in ["hancock/dossier.md", "hancock2/dossier.md", "hancock2/clara_addendum.md", "justus/dossier.md", "schonberger/dossier.md",
            "morton/dossier.md", "morton/goldstein_addendum.md", "boyer/dossier.md", "deep-ancestry/dossier.md", "deep-ancestry/facts.json",
            "story_draft.md", "story_chapters.json", "editorial_brief.md",
            "hancock2/followup_dec25.md", "hancock2/followup_findings.json",
            "hancock2/lipscombe_followup.md", "hancock2/lipscombe_followup_findings.json",
            "morton/followup_dec25.md", "morton/followup_findings.json"]:
    check(os.path.exists(os.path.join(research, rel)) and os.path.getsize(os.path.join(research, rel)) > 100,
          "research file present: " + rel)

# --- living-person privacy scan ---
priv = []
for p in data["people"]:
    if p.get("living"):
        blob = json.dumps(p, ensure_ascii=False)
        if re.search(r"\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b", blob) or "@" in blob:
            priv.append(p["id"])
check(not priv, "no phone numbers or e-mail addresses on living people")
living_count = sum(1 for p in data["people"] if p.get("living"))
notes.append(f"INFO living people: {living_count}; confidence mix: {dict(collections.Counter(p.get('confidence') for p in data['people']))}")
notes.append(f"INFO generations: {dict(sorted(collections.Counter(p.get('generation') for p in data['people']).items(), key=lambda kv: (kv[0] is None, kv[0])))}")

print("\n".join(notes))
print("\nFAILURES:", len(failures))
for f in failures:
    print(f)
sys.exit(1 if failures else 0)
