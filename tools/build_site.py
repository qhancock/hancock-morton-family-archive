#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_site.py — assemble the self-contained Hancock–Morton family archive.

    python tools/build_site.py

Reads the single source of truth at site/data/family.json, normalises it into
the internal schema used by the shipped front end and printable book, and writes:

    site/index.html   interactive archive (inline fonts, CSS, JS, data; relative assets; works over file://)
    site/book.html    print-ready book edition generated from the same data

No network access is needed at build time or at runtime. The source JSON is
never modified. The normaliser accepts both the full research dataset schema
(title / "01" chapter numbers / dict or string relations) and the original
compact seed schema. Edit or replace family.json, then run this script again.
"""
from __future__ import annotations

import copy
import html
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SRC = SITE / "src"
DATA_PATH = SITE / "data" / "family.json"

# The house palette for the four lines. Line names and blurbs come from the data;
# only the colours are tuned here so labels on the fan chart stay readable.
LINE_PALETTE = {
    "hancock": {"color": "#7898b1", "deep": "#2f4d64", "soft": "#dfe8ef", "label": "Hancock"},
    "justus":  {"color": "#cb946a", "deep": "#7b4829", "soft": "#f2e2d4", "label": "Justus"},
    "morton":  {"color": "#86a28b", "deep": "#33523d", "soft": "#e0e9e1", "label": "Morton"},
    "boyer":   {"color": "#b28698", "deep": "#613d4f", "soft": "#eddfe6", "label": "Boyer & Nunnold"},
}

# Human-readable evidence groups for the source register.
SOURCE_TYPE_GROUPS = [
    ("Civil & public records", {
        "civil record", "civil registration index", "federal record", "legislative record",
        "census index", "recordindex", "record index", "citydirectory", "city directory"}),
    ("Obituaries", {"obituary", "newspaper obituary"}),
    ("Cemetery memorials", {"cemeterymemorial", "cemetery memorial", "find a grave"}),
    ("Holocaust testimony & memorial books", {
        "holocaust testimony", "yizkor book necrology", "yizkor book translation"}),
    ("Public & community trees", {
        "wikitree", "familysearchpublictree", "public family tree", "communitytree",
        "user-contributed tree", "nostalgia/communitytree", "shared tree"}),
    ("Secondary & reference", {
        "blog", "biographical article", "institutional history", "dictionary",
        "organizational tribute", "secondary source", "reference"}),
    ("Family archive & photographs", {"family memorial & photo archive", "family record"}),
    ("Project dossier & method", {"projectdossier", "research brief"}),
    ("Film & community", {"family documentary", "school announcement"}),
    ("Transcriptions", {"transcription"}),
    ("Community & forum", {"forum", "user forum post", "derivative index"}),
]
SOURCE_TYPE_ORDER = [name for name, _ in SOURCE_TYPE_GROUPS]
_TYPE_LOOKUP = {}
for _name, _vals in SOURCE_TYPE_GROUPS:
    for _v in _vals:
        _TYPE_LOOKUP[_v] = _name

TOKEN_RE = re.compile(r"\[\[(.+?)\]\]")
ROLE_ORDER = {"father": 0, "mother": 1, "parents": 2, "spouse": 3, "partner": 4, "child": 5, "sibling": 6}


def fail(msg: str):
    print("BUILD ERROR: " + msg, file=sys.stderr)
    sys.exit(1)


def warn(msg: str):
    print("  ! " + msg, file=sys.stderr)


def read_text(path: Path) -> str:
    if not path.exists():
        fail(f"missing file: {path}")
    return path.read_text(encoding="utf-8")


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:  # noqa: BLE001
        fail(f"invalid JSON in {path}: {exc}")


# ───────────────────────────── normalisation ─────────────────────────────

def _as_list(v):
    if v is None:
        return []
    if isinstance(v, list):
        return v
    if isinstance(v, tuple):
        return list(v)
    return [v]


def _rel_entries(v, by_id):
    """Children/siblings may be dicts or plain ids; return a consistent list of dicts."""
    out = []
    for item in _as_list(v):
        if isinstance(item, str):
            other = by_id.get(item)
            out.append({"id": item, "name": other["displayName"] if other else item, "note": "", "confidence": "family"})
        elif isinstance(item, dict):
            rid = item.get("id") or item.get("personId")
            other = by_id.get(rid) if isinstance(rid, str) else None
            out.append({
                "id": rid,
                "name": item.get("name") or (other["displayName"] if other else (rid or "Unnamed")),
                "note": item.get("note") or "",
                "confidence": item.get("confidence") or item.get("confidenceLevel") or "family",
            })
    return out


def _spouse_entries(v, by_id):
    out = []
    for item in _as_list(v):
        if isinstance(item, str):
            other = by_id.get(item)
            out.append({"id": item, "name": other["displayName"] if other else item, "date": "", "place": "",
                        "status": "", "note": "", "confidence": "family"})
        elif isinstance(item, dict):
            rid = item.get("id") or item.get("personId")
            other = by_id.get(rid) if isinstance(rid, str) else None
            out.append({
                "id": rid,
                "name": item.get("name") or (other["displayName"] if other else (rid or "Partner")),
                "date": item.get("date") or "", "place": item.get("place") or "",
                "status": item.get("status") or "", "note": item.get("note") or "",
                "confidence": item.get("confidence") or item.get("confidenceLevel") or "family",
            })
    return out


def _portrait(v, display_name):
    if not v:
        return None
    if isinstance(v, str):
        return {"src": v, "alt": f"Portrait of {display_name}", "credit": ""}
    if isinstance(v, dict):
        src = v.get("src") or v.get("image")
        if not src:
            return None
        return {"src": src, "alt": v.get("alt") or f"Portrait of {display_name}", "credit": v.get("credit") or ""}
    return None


def source_group(raw_type: str) -> str:
    return _TYPE_LOOKUP.get(str(raw_type or "").strip().lower(), "Secondary & reference")


def reliability_band(raw: str) -> str:
    r = str(raw or "").strip().lower()
    if r == "primary" or any(k in r for k in ("with scan", "well-sourced", "near-contemporary")):
        return "rel-high"
    if any(k in r for k in ("lead only", "not reviewed", "probable sibling", "unverified", "secondary")):
        return "rel-low"
    if r in ("", "cited source", "family-curated; photographs and stories"):
        return "rel-med"
    return "rel-med"


def normalize(raw: dict) -> dict:
    raw = copy.deepcopy(raw)
    meta_raw = raw.get("meta") or {}
    people_raw = raw.get("people") or []
    by_raw = {p.get("id"): p for p in people_raw if isinstance(p, dict) and p.get("id")}
    root = meta_raw.get("rootPersonId") or meta_raw.get("rootId") or (people_raw[0]["id"] if people_raw else None)
    if root not in by_raw:
        raise ValueError(f"rootPersonId '{root}' is not a person id")

    # lines
    lines = []
    for l in raw.get("lines") or []:
        lid = l.get("id") or ""
        pal = LINE_PALETTE.get(lid, {})
        name = l.get("name") or pal.get("label") or lid.title()
        lines.append({
            "id": lid,
            "name": name,
            "label": pal.get("label") or name,
            "shortName": l.get("shortName") or name,
            "surnames": l.get("surnames") or "",
            "color": pal.get("color") or l.get("color") or "#b08a4a",
            "deep": pal.get("deep") or l.get("deep") or "#6b5329",
            "soft": pal.get("soft") or l.get("soft") or "#f2e6cf",
            "blurb": l.get("blurb") or l.get("description") or "",
        })
    line_ids = [l["id"] for l in lines] or ["hancock"]
    for l in lines:
        if l["id"] != "boyer" and l["id"] == "boyer":
            l["label"] = l["name"]

    # sources
    sources = []
    for i, s in enumerate(raw.get("sources") or [], 1):
        sid = s.get("id") or f"S{i:02d}"
        raw_type = s.get("type") or ""
        raw_rel = s.get("reliability") or ""
        sources.append({
            "id": sid,
            "shortTitle": s.get("shortTitle") or s.get("title") or f"Source {i}",
            "fullTitle": s.get("fullTitle") or s.get("title") or s.get("shortTitle") or f"Source {i}",
            "publisher": s.get("publisher") or "",
            "date": s.get("date") or "",
            "url": s.get("url") or None,
            "file": s.get("file") or None,
            "type": source_group(raw_type),
            "rawType": raw_type,
            "quote": s.get("quote") or "",
            "reliability": raw_rel,
            "reliabilityBand": reliability_band(raw_rel),
            "accessed": s.get("accessed") or "",
            "note": s.get("note") or "",
        })
    source_ids = {s["id"] for s in sources}

    # ancestor tree: Ahnentafel numbers from the root through father/mother links
    ahn = {root: 1}
    queue = [(root, 1)]
    while queue:
        pid, n = queue.pop(0)
        rp = by_raw.get(pid) or {}
        for off, key in ((0, "father"), (1, "mother")):
            par = rp.get(key)
            if par in by_raw and par not in ahn:
                ahn[par] = n * 2 + off
                queue.append((par, n * 2 + off))
    depth_of = {pid: n.bit_length() - 1 for pid, n in ahn.items()}
    max_depth = max(depth_of.values()) if depth_of else 0

    def infer_line(rp, pid):
        rl = rp.get("line")
        if rl in line_ids:
            return rl
        if pid == root:
            return line_ids[0]
        # parents
        for key in ("father", "mother"):
            other = by_raw.get(rp.get(key))
            if other and other.get("line") in line_ids:
                return other["line"]
        # children / siblings / spouses
        for key in ("children", "siblings", "spouses"):
            for item in _as_list(rp.get(key)):
                oid = item.get("id") if isinstance(item, dict) else item
                other = by_raw.get(oid)
                if other and other.get("line") in line_ids:
                    return other["line"]
        # anyone who names this person as parent/spouse/sibling
        for other in people_raw:
            if other.get("father") == pid or other.get("mother") == pid:
                if other.get("line") in line_ids:
                    return other["line"]
            for key in ("spouses", "children", "siblings"):
                for item in _as_list(other.get(key)):
                    oid = item.get("id") if isinstance(item, dict) else item
                    if oid == pid and other.get("line") in line_ids:
                        return other["line"]
        return line_ids[0]

    # people
    people = []
    valid_conf = {"documented", "family", "lead", "unknown"}
    for rp in people_raw:
        pid = rp.get("id")
        if not pid:
            continue
        display = rp.get("displayName") or rp.get("name") or pid
        b = rp.get("birth") or {}
        d = rp.get("death") or {}
        birth = {
            "date": b.get("date") or None,
            "display": b.get("display") or "",
            "place": b.get("place") or rp.get("birthPlace") or "",
            "placeId": b.get("placeId"),
            "note": b.get("note") or "",
        }
        death = {
            "date": d.get("date") or None,
            "display": d.get("display") or "",
            "place": d.get("place") or rp.get("deathPlace") or "",
            "placeId": d.get("placeId"),
            "note": d.get("note") or "",
        }
        story = rp.get("story")
        if isinstance(story, str):
            story = [story]
        elif not isinstance(story, list):
            story = []
        story = [str(x) for x in story if x]
        facts = []
        for f in rp.get("facts") or []:
            if isinstance(f, dict):
                facts.append({"label": f.get("label") or "", "value": f.get("value") or "", "confidence": f.get("confidence") or ""})
            else:
                facts.append({"label": "", "value": str(f), "confidence": ""})
        raw_conf = rp.get("confidence") or "documented"
        conf = raw_conf if raw_conf in valid_conf else "lead"
        parent_notes = []
        for pn in rp.get("parentNotes") or []:
            if isinstance(pn, dict):
                parent_notes.append({
                    "role": pn.get("role") or "Parent", "name": pn.get("name") or "Not yet identified",
                    "note": pn.get("note") or "", "confidence": pn.get("confidence") or "unknown",
                })
        sources_ref = [s for s in (rp.get("sources") or []) if s in source_ids]
        people.append({
            "id": pid,
            "name": rp.get("name") or display,
            "displayName": display,
            "given": rp.get("given") or "",
            "surname": rp.get("surname") or "",
            "altNames": [str(x) for x in (rp.get("altNames") or []) if x],
            "sex": rp.get("sex") or "U",
            "living": rp.get("living") if isinstance(rp.get("living"), bool) else None,
            "generation": depth_of.get(pid, -1),
            "line": infer_line(rp, pid),
            "rawLine": rp.get("line") or "",
            "birth": birth,
            "death": death,
            "confidence": conf,
            "confidenceLevel": rp.get("confidenceLevel") or "",
            "confidenceNote": rp.get("confidenceNote") or rp.get("notes") or "",
            "notes": rp.get("notes") or "",
            "summary": rp.get("summary") or "",
            "story": story,
            "facts": facts,
            "father": rp.get("father") if rp.get("father") in by_raw else None,
            "mother": rp.get("mother") if rp.get("mother") in by_raw else None,
            "parentNotes": parent_notes,
            "spouses": _spouse_entries(rp.get("spouses"), by_raw),
            "children": _rel_entries(rp.get("children"), by_raw),
            "siblings": _rel_entries(rp.get("siblings"), by_raw),
            "sources": sources_ref,
            "portrait": _portrait(rp.get("portrait"), display),
            "tags": [str(x) for x in (rp.get("tags") or []) if x],
        })
    people_ids = {p["id"] for p in people}
    by_id = {p["id"]: p for p in people}

    # artifacts
    artifacts = []
    for a in raw.get("artifacts") or []:
        raw_kind = a.get("kind") or "Photograph"
        if raw_kind == "Photograph":
            kind, subtype = "Photograph", (a.get("subtype") or "")
        elif raw_kind in ("Document", "Record", "Testimony", "Film"):
            kind, subtype = "Document", (a.get("subtype") or raw_kind)
        else:
            kind, subtype = "Document", (a.get("subtype") or raw_kind)
        sid = a.get("sourceId")
        artifacts.append({
            "id": a.get("id") or "",
            "title": a.get("title") or "Untitled",
            "date": a.get("date") or "",
            "place": a.get("place") or "",
            "placeId": a.get("placeId"),
            "kind": kind,
            "subtype": subtype,
            "rawKind": raw_kind,
            "image": a.get("image") or "",
            "thumb": a.get("thumb") or a.get("image") or "",
            "personIds": [x for x in (a.get("personIds") or []) if x in people_ids],
            "lineIds": [x for x in (a.get("lineIds") or []) if x in line_ids],
            "sourceId": sid if sid in source_ids else None,
            "language": a.get("language") or ("English" if kind == "Document" else ""),
            "transcription": a.get("transcription") or "",
            "translation": a.get("translation") or "",
            "context": a.get("context") or "",
            "credit": a.get("credit") or "",
            "featured": bool(a.get("featured")),
            "tags": [str(x) for x in (a.get("tags") or []) if x],
        })

    # events
    events = []
    for e in raw.get("events") or []:
        plid = e.get("placeId")
        raw_conf = e.get("confidence") or "documented"
        events.append({
            "id": e.get("id") or "",
            "year": e.get("year"),
            "sortDate": ("%04d" % int(e.get("year"))) if isinstance(e.get("year"), (int, float)) or (isinstance(e.get("year"), str) and e.get("year").strip().isdigit()) else (e.get("sortDate") or e.get("date") or str(e.get("year") or "")),
            "date": e.get("date") or (str(e.get("year")) if e.get("year") else ""),
            "title": e.get("title") or "",
            "body": e.get("body") or "",
            "placeId": plid if plid in {p.get("id") for p in raw.get("places") or []} else None,
            "placeText": e.get("placeText") or "",
            "personIds": [x for x in (e.get("personIds") or []) if x in people_ids],
            "sourceIds": [x for x in (e.get("sourceIds") or []) if x in source_ids],
            "line": e.get("line") if e.get("line") in line_ids else None,
            "era": e.get("era") or "",
            "image": e.get("image") or None,
            "confidence": raw_conf if raw_conf in valid_conf else "documented",
            "confidenceLevel": e.get("confidenceLevel") or "",
        })

    # places
    places = []
    for pl in raw.get("places") or []:
        places.append({
            "id": pl.get("id") or "",
            "name": pl.get("name") or "",
            "modernName": pl.get("modernName") or pl.get("modern") or "",
            "historicNames": pl.get("historicNames") or "",
            "country": pl.get("country") or "",
            "region": pl.get("region") or "",
            "lat": float(pl.get("lat", 0) or 0), "lng": float(pl.get("lng", 0) or 0),
            "dates": pl.get("dates") or "",
            "summary": pl.get("summary") or "",
            "history": [str(x) for x in _as_list(pl.get("history")) if x],
            "tone": pl.get("tone") or "neutral",
            "image": pl.get("image") or None,
            "labelOffset": pl.get("labelOffset") if isinstance(pl.get("labelOffset"), list) and len(pl.get("labelOffset")) == 2 else [0, 0],
            "personIds": [x for x in (pl.get("personIds") or []) if x in people_ids],
            "eventIds": [x for x in (pl.get("eventIds") or []) if x in {ev["id"] for ev in events}],
        })
    place_ids = {p["id"] for p in places}
    for e in events:
        if e["placeId"] not in place_ids:
            e["placeId"] = None
    # make place links consistent with the event table as well
    for pl in places:
        linked_events = [e for e in events if e["placeId"] == pl["id"]]
        ids = list(pl["eventIds"])
        for e in linked_events:
            if e["id"] not in ids:
                ids.append(e["id"])
        pl["eventIds"] = ids
        pids = list(pl["personIds"])
        for e in linked_events:
            for pid in e["personIds"]:
                if pid not in pids:
                    pids.append(pid)
        pl["personIds"] = pids

    # eras
    eras = []
    for er in raw.get("eras") or []:
        eras.append({
            "id": er.get("id") or "", "number": er.get("number") or "", "label": er.get("label") or "",
            "range": er.get("range") or "", "intro": er.get("intro") or "",
        })
    era_ids = {e["id"] for e in eras}
    if era_ids:
        for e in events:
            if e["era"] not in era_ids:
                e["era"] = eras[0]["id"]
    else:
        era_ids = {"all"}
        eras = [{"id": "all", "number": "I", "label": "The family in time", "range": "", "intro": ""}]
        for e in events:
            e["era"] = "all"

    # chapters
    chapters = []
    for i, ch in enumerate(raw.get("chapters") or []):
        num = ch.get("number", i)
        try:
            num = int(str(num).strip())
        except Exception:  # noqa: BLE001
            num = i
        paras = ch.get("paragraphs") or []
        paras = [p if isinstance(p, str) else (p.get("text") if isinstance(p, dict) else str(p)) for p in paras]
        pq = ch.get("pullQuote")
        if isinstance(pq, dict):
            pq = pq.get("text") or ""
        chapters.append({
            "id": ch.get("id") or f"chapter-{i + 1}",
            "number": num,
            "cover": bool(ch.get("cover")),
            "kicker": ch.get("kicker") or "",
            "title": ch.get("title") or "",
            "subtitle": ch.get("subtitle") or "",
            "paragraphs": paras,
            "image": ch.get("image") or None,
            "imagePosition": ch.get("imagePosition") or "center",
            "caption": ch.get("caption") or "",
            "imageCredit": ch.get("imageCredit") or "",
            "pullQuote": pq or "",
            "pullQuoteAttribution": ch.get("pullQuoteAttribution") or "",
            "personIds": [x for x in (ch.get("personIds") or []) if x in people_ids],
            "sourceIds": [x for x in (ch.get("sourceIds") or []) if x in source_ids],
        })

    # downloads
    downloads = []
    for d in raw.get("downloads") or []:
        href = d.get("href") or ""
        kind = d.get("kind")
        if not kind:
            if href.endswith(".json"):
                kind = "data"
            elif href.endswith(".html") or href.endswith(".pdf"):
                kind = "book" if "book" in href or "pdf" in href.lower() else "document"
            else:
                kind = "document"
        downloads.append({"label": d.get("label") or "Download", "href": href, "description": d.get("description") or "", "kind": kind})

    meta = {
        "title": meta_raw.get("title") or "The Hancocks & Mortons",
        "fullTitle": meta_raw.get("fullTitle") or meta_raw.get("title") or "The Hancocks & Mortons",
        "subtitle": meta_raw.get("subtitle") or "",
        "edition": meta_raw.get("edition") or "Family Edition",
        "compiled": meta_raw.get("compiled") or meta_raw.get("asOf") or "25 December 2026",
        "asOf": meta_raw.get("asOf") or meta_raw.get("compiled") or "25 December 2026",
        "rootPersonId": root,
        "description": meta_raw.get("description") or meta_raw.get("subtitle") or "",
        "credits": meta_raw.get("credits") or "",
        "license": meta_raw.get("license") or "Private family edition. Please share with care.",
        "dedication": meta_raw.get("dedication") or "",
        "maxGenerations": max_depth,
        "defaultGenerations": min(7, max_depth) if max_depth else 7,
    }
    meta["stats"] = {
        "generations": max_depth, "people": len(people), "places": len(places), "sources": len(sources),
        "artifacts": len(artifacts), "events": len(events), "chapters": len(chapters),
    }
    return {
        "meta": meta, "lines": lines, "people": people, "sources": sources, "artifacts": artifacts,
        "events": events, "places": places, "eras": eras, "chapters": chapters, "downloads": downloads,
    }


# ───────────────────────────── validation ─────────────────────────────

def validate(data: dict):
    errors = []
    people, sources, artifacts, events, places, chapters = (
        data["people"], data["sources"], data["artifacts"], data["events"], data["places"], data["chapters"])
    people_ids = {p["id"] for p in people}
    source_ids = {s["id"] for s in sources}
    place_ids = {p["id"] for p in places}
    event_ids = {e["id"] for e in events}
    era_ids = {e["id"] for e in data["eras"]}
    root = data["meta"]["rootPersonId"]

    def check_rel(rel: str, label: str):
        if not rel or re.match(r"^(https?:)?//", rel) or rel.startswith("data:"):
            return
        if not (SITE / rel).exists():
            errors.append(f"{label}: file not found: site/{rel}")

    def unique(rows, name):
        ids = [r.get("id") for r in rows]
        if len(ids) != len(set(ids)):
            errors.append(f"duplicate ids in {name}")
        if any(not i for i in ids):
            errors.append(f"missing id in {name}")

    for coll, name in ((people, "people"), (sources, "sources"), (artifacts, "artifacts"), (events, "events"), (places, "places"), (chapters, "chapters")):
        unique(coll, name)
    if root not in people_ids:
        errors.append(f"root person '{root}' not found")
    # every ancestor of the root must exist; non-ancestors allowed
    for p in people:
        for rel in ("father", "mother"):
            if p.get(rel) and p[rel] not in people_ids:
                errors.append(f"person {p['id']}: {rel} '{p[rel]}' is not a person")
        for s in p.get("sources", []):
            if s not in source_ids:
                errors.append(f"person {p['id']}: source '{s}' not found")
        if p.get("portrait"):
            check_rel(p["portrait"].get("src"), f"portrait of {p['id']}")
        check_rel((p.get("birth") or {}).get("image"), f"birth image of {p['id']}")  # tolerated if ever present
    for s in sources:
        check_rel(s.get("file"), f"source {s['id']} file")
    for a in artifacts:
        check_rel(a.get("image"), f"artifact {a['id']} image")
        check_rel(a.get("thumb"), f"artifact {a['id']} thumb")
        for pid in a.get("personIds", []):
            if pid not in people_ids:
                errors.append(f"artifact {a['id']}: person '{pid}' not found")
        if a.get("sourceId") and a["sourceId"] not in source_ids:
            errors.append(f"artifact {a['id']}: source '{a['sourceId']}' not found")
    for e in events:
        if e.get("placeId") and e["placeId"] not in place_ids:
            errors.append(f"event {e['id']}: place '{e['placeId']}' not found")
        if e.get("era") and e["era"] not in era_ids:
            errors.append(f"event {e['id']}: era '{e['era']}' not found")
        for pid in e.get("personIds", []):
            if pid not in people_ids:
                errors.append(f"event {e['id']}: person '{pid}' not found")
        for sid in e.get("sourceIds", []):
            if sid not in source_ids:
                errors.append(f"event {e['id']}: source '{sid}' not found")
        check_rel(e.get("image"), f"event {e['id']} image")
    for pl in places:
        try:
            lat, lng = float(pl["lat"]), float(pl["lng"])
            if not (-90 <= lat <= 90 and -180 <= lng <= 180):
                errors.append(f"place {pl['id']}: coordinates out of range")
        except Exception:  # noqa: BLE001
            errors.append(f"place {pl['id']}: invalid coordinates")
        for pid in pl.get("personIds", []):
            if pid not in people_ids:
                errors.append(f"place {pl['id']}: person '{pid}' not found")
        for eid in pl.get("eventIds", []):
            if eid not in event_ids:
                errors.append(f"place {pl['id']}: event '{eid}' not found")
        check_rel(pl.get("image"), f"place {pl['id']} image")
    for ch in chapters:
        for sid in ch.get("sourceIds", []):
            if sid not in source_ids:
                errors.append(f"chapter {ch['id']}: source '{sid}' not found")
        for pid in ch.get("personIds", []):
            if pid not in people_ids:
                errors.append(f"chapter {ch['id']}: person '{pid}' not found")
        check_rel(ch.get("image"), f"chapter {ch['id']} image")
        for para in ch.get("paragraphs", []):
            for tok in TOKEN_RE.findall(para):
                if tok.startswith("p:"):
                    if tok[2:].split("|")[0] not in people_ids:
                        errors.append(f"chapter {ch['id']}: unknown person token [[{tok}]]")
                elif tok.startswith("place:"):
                    if tok[6:].split("|")[0] not in place_ids:
                        errors.append(f"chapter {ch['id']}: unknown place token [[{tok}]]")
                elif tok not in source_ids:
                    errors.append(f"chapter {ch['id']}: unknown token [[{tok}]]")
    for d in data.get("downloads", []):
        href = d.get("href") or ""
        if href.startswith("http") or href in ("book.html", "data/family.json"):
            continue
        check_rel(href, f"download '{d.get('label')}'")
    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)


# ───────────────────────────── index.html ─────────────────────────────

def js_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def concat_sorted(folder: Path, pattern: str) -> str:
    files = sorted(folder.glob(pattern))
    if not files:
        fail(f"no files matched {folder}/{pattern}")
    return "\n".join(f"/* ── {p.name} ── */\n" + p.read_text(encoding="utf-8") for p in files)


def build_index(data: dict, fonts_css: str, styles_css: str, app_js: str, world) -> str:
    template = read_text(SRC / "template.html")
    markers = ["/*__FONTS_CSS__*/", "/*__STYLE_CSS__*/", "/*__WORLD_JSON__*/", "/*__DATA_JSON__*/", "/*__APP_JS__*/"]
    for m in markers:
        if m not in template:
            fail(f"template.html is missing marker {m}")
    out = template
    out = out.replace("/*__FONTS_CSS__*/", fonts_css)
    out = out.replace("/*__STYLE_CSS__*/", styles_css)
    out = out.replace("/*__WORLD_JSON__*/", js_json(world))
    out = out.replace("/*__DATA_JSON__*/", js_json(data))
    out = out.replace("/*__APP_JS__*/", app_js.replace("</script", "<\\/script"))
    leftover = sorted(set(re.findall(r"/\*__[A-Z_]+__\*/", out)))
    if leftover:
        fail("unreplaced markers in index: " + ", ".join(leftover))
    return out


# ───────────────────────────── book.html ─────────────────────────────

def esc(v) -> str:
    return html.escape("" if v is None else str(v), quote=True)


def fmt_inline(segment: str) -> str:
    s = esc(segment)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s


class BookRenderer:
    def __init__(self, data: dict):
        self.data = data
        self.sources = {s["id"]: s for s in data["sources"]}
        self.people = {p["id"]: p for p in data["people"]}
        self.places = {p["id"]: p for p in data["places"]}
        self.source_num = {s["id"]: i + 1 for i, s in enumerate(data["sources"])}
        self.lines = {l["id"]: l for l in data["lines"]}
        self.meta = data["meta"]

    def rich(self, text: str) -> str:
        raw = "" if text is None else str(text)
        out, last = [], 0
        for m in TOKEN_RE.finditer(raw):
            out.append(fmt_inline(raw[last:m.start()]))
            tok = m.group(1)
            if re.fullmatch(r"S\d+", tok) and tok in self.sources:
                n = self.source_num[tok]
                out.append(f'<sup class="b-cite"><a href="#source-{esc(tok)}" title="{esc(self.sources[tok]["shortTitle"])}">{n}</a></sup>')
            elif tok.startswith("p:"):
                parts = tok[2:].split("|")
                pid = parts[0]
                label = "|".join(parts[1:]) or (self.people[pid]["displayName"] if pid in self.people else pid)
                out.append(f'<span class="b-person">{esc(label)}</span>')
            elif tok.startswith("place:"):
                parts = tok[6:].split("|")
                plid = parts[0]
                label = "|".join(parts[1:]) or (self.places[plid]["name"] if plid in self.places else plid)
                out.append(f'<span class="b-place">{esc(label)}</span>')
            else:
                out.append(esc(tok))
            last = m.end()
        out.append(fmt_inline(raw[last:]))
        return "".join(out)

    @staticmethod
    def life(p: dict) -> str:
        b = p.get("birth") or {}
        d = p.get("death") or {}
        btxt, dtxt = b.get("display") or "", d.get("display") or ""
        if p.get("living") is True:
            return f"Born {btxt}" if b.get("date") else (btxt if btxt and btxt.lower() != "living" else "Living")
        if b.get("date") and d.get("date"):
            return f"{btxt} – {dtxt}"
        if b.get("date"):
            return btxt + (f" – {dtxt}" if dtxt else "")
        if d.get("date"):
            return f"Died {dtxt}"
        return btxt or dtxt or "Dates not yet found"

    def figure(self, ch: dict, cover=False) -> str:
        if not ch.get("image"):
            return ""
        cls = "b-figure"
        if re.search(r"/docs/|\.svg$", ch["image"]):
            cls += " is-contain"
        elif re.search(r"portrait|marta_nano_1948|marta_justus_foldi|sharon_morton", ch["image"]):
            cls += " is-portrait"
        if cover:
            cls += " is-cover"
        caption = ch.get("caption") or ""
        credit = ch.get("imageCredit") or ""
        pos = ch.get("imagePosition") or "center"
        cap = esc(caption)
        if credit:
            cap += f' <span class="b-credit">{esc(credit)}</span>'
        return (f'<figure class="{cls}"><img src="{esc(ch["image"])}" alt="{esc(caption or ch["title"])}" style="object-position:{esc(pos)}">'
                f'<figcaption>{cap}</figcaption></figure>')

    def chapter(self, ch: dict, idx: int) -> str:
        if ch.get("cover"):
            out = ['<section class="book-chapter is-cover" id="chapter-' + esc(ch["id"]) + '"><div class="b-cover">']
            out.append('<div class="b-flourish">✦</div>')
            out.append('<h1 class="b-cover-title">For the Hancocks<br><em>&amp; the Mortons</em></h1>')
            out.append(f'<p class="b-cover-sub">{esc(ch.get("subtitle"))}</p>')
            out.append(self.figure(ch, cover=True))
            out.append('<div class="b-cover-letter">' + "".join(f'<p>{self.rich(p)}</p>' for p in ch.get("paragraphs", [])) + '</div>')
            out.append('</div></section>')
            return "".join(out)
        out = [f'<section class="book-chapter" id="chapter-{esc(ch["id"])}">']
        out.append('<header class="b-ch-head">')
        out.append(f'<div class="b-ch-ghost" aria-hidden="true">{ch.get("number", 0):02d}</div>')
        out.append(f'<h1>{esc(ch.get("title"))}</h1>')
        if ch.get("subtitle"):
            out.append(f'<p class="b-subtitle">{esc(ch["subtitle"])}</p>')
        out.append('</header>')
        out.append(self.figure(ch))
        out.append('<div class="b-body">')
        paras = ch.get("paragraphs", [])
        for i, para in enumerate(paras):
            cls = ' class="b-dropcap"' if i == 0 else ""
            out.append(f"<p{cls}>{self.rich(para)}</p>")
        out.append('</div>')
        src_ids = set(ch.get("sourceIds", []))
        for para in paras:
            for tok in TOKEN_RE.findall(para):
                if tok in self.sources:
                    src_ids.add(tok)
        if src_ids:
            ordered = sorted(src_ids, key=lambda x: self.source_num.get(x, 999))
            out.append('<p class="b-ch-sources"><strong>Sources cited:</strong> ' + "; ".join(
                f'<a href="#source-{esc(sid)}">{self.source_num.get(sid, "?")}. {esc(self.sources[sid]["shortTitle"])}</a>'
                for sid in ordered if sid in self.sources) + '.</p>')
        out.append('</section>')
        return "".join(out)

    def front_matter(self) -> str:
        items = []
        for ch in self.data["chapters"]:
            num = "✦" if ch.get("cover") else f'{ch.get("number", 0):02d}'
            label = "For the Hancocks & the Mortons" if ch.get("cover") else ch.get("title")
            items.append(
                f'<li><a href="#chapter-{esc(ch["id"])}"><span class="b-toc-num">{num}</span>'
                f'<span class="b-toc-text"><span class="b-toc-title">{esc(label)}</span></span></a></li>')
        return (
            '<section class="book-front" id="contents">'
            '<h2 class="b-front-title">Contents</h2>'
            f'<ol class="b-toc">{"".join(items)}</ol>'
            '</section>')

    def appendix_people(self) -> str:
        root = self.meta["rootPersonId"]
        by_id = self.people
        ahn = {root: 1}
        queue = [(root, 1)]
        while queue:
            pid, n = queue.pop(0)
            p = by_id.get(pid)
            if not p:
                continue
            if p.get("father") in by_id and p["father"] not in ahn:
                ahn[p["father"]] = n * 2
                queue.append((p["father"], n * 2))
            if p.get("mother") in by_id and p["mother"] not in ahn:
                ahn[p["mother"]] = n * 2 + 1
                queue.append((p["mother"], n * 2 + 1))
        order = sorted(
            self.data["people"],
            key=lambda x: (0 if x["id"] == root else 1, 0 if x["id"] in ahn else 1,
                           (x["id"] in ahn) and -(ahn[x["id"]]), x.get("generation", 99) if x.get("generation", 0) >= 0 else 99,
                           ahn.get(x["id"], 99999), x["displayName"]))
        # Simpler, predictable order: tree by Ahnentafel, then collateral family alphabetically.
        order = sorted(self.data["people"], key=lambda x: (0 if x["id"] in ahn else 1,
                                                           ahn.get(x["id"], 0) if x["id"] in ahn else 0,
                                                           x["displayName"]))
        rows = []
        for p in order:
            l = self.lines.get(p.get("line"), {})
            weight = str(p.get("confidence", "")).title()
            if p.get("confidenceLevel"):
                weight += f' <span class="b-conf-level">{esc(p["confidenceLevel"])}</span>'
            rows.append(
                f'<tr><td class="b-num">{ahn.get(p["id"], "—")}</td>'
                f'<td>{esc(p.get("generation", "")) if p.get("generation", -1) >= 0 else "—"}</td>'
                f'<td class="b-name">{esc(p["displayName"])}</td>'
                f'<td>{esc(self.life(p))}</td>'
                f'<td><span class="b-line-dot" style="background:{esc(l.get("color", "#b08a4a"))}"></span>{esc(l.get("name", ""))}</td>'
                f'<td>{weight}</td></tr>')
        n = len(self.data["people"])
        n_anc = len(ahn)
        return (
            '<section class="book-front book-appendix" id="ahnentafel">'
            '<h2 class="b-front-title">People</h2>'
            f'<p class="b-lead">{n} people. The first {n_anc} are direct ancestors in Ahnentafel order.</p>'
            '<table class="b-table"><thead><tr><th>Ahn.</th><th>Gen.</th><th>Person</th><th>Dates</th><th>Line</th><th>Confidence</th></tr></thead><tbody>'
            + "".join(rows) + '</tbody></table>'
            '</section>')

    def appendix_sources(self) -> str:
        present = {s.get("type") for s in self.data["sources"]}
        types = [t for t in SOURCE_TYPE_ORDER if t in present] + sorted(t for t in present if t not in SOURCE_TYPE_ORDER)
        blocks = []
        for t in types:
            for s in [x for x in self.data["sources"] if x.get("type") == t]:
                n = self.source_num[s["id"]]
                links = []
                if s.get("url"):
                    links.append(f'<a href="{esc(s["url"])}">{esc(s["url"])}</a>')
                if s.get("file"):
                    links.append(f'<span class="b-onfile">On file: {esc(s["file"])}</span>')
                if not links:
                    links.append('<span class="b-onfile">No public link.</span>')
                note = f'<p class="b-src-note">{esc(s["note"])}</p>' if s.get("note") else ""
                eff = f' · {s["date"]}' if s.get("date") else ""
                blocks.append(
                    f'<div class="b-source" id="source-{esc(s["id"])}">'
                    f'<p class="b-source-head"><span class="b-source-num">{n:02d}</span><strong>{esc(s["shortTitle"])}</strong>'
                    f'<span class="b-rel">{esc(s["reliability"])}</span></p>'
                    f'<p class="b-source-meta">{esc(s["fullTitle"])}. {esc(s["publisher"])}{esc(eff)}</p>'
                    f'<blockquote>“{esc(s["quote"])}”</blockquote>{note}'
                    f'<p class="b-source-links">{" · ".join(links)}</p></div>')
        return (
            '<section class="book-front book-appendix" id="sources">'
            '<h2 class="b-front-title">Sources</h2>'
            '<div class="b-weights">'
            '<div><strong>Documented</strong>: a record or testimony states it.</div>'
            '<div><strong>Family-reported</strong>: family memory.</div>'
            '<div><strong>Lead</strong>: a clue, not proof.</div>'
            '<div><strong>Unknown</strong>: no source found.</div>'
            '</div>'
            + "".join(blocks) + '</section>')

    def render(self) -> str:
        chapters_html = "".join(self.chapter(ch, i) for i, ch in enumerate(self.data["chapters"]))
        title = f'{self.meta["fullTitle"]} — Printable Edition'
        toolbar = (
            '<div class="book-toolbar no-print">'
            '<a href="index.html">← Back to the archive</a>'
            f'<span class="book-toolbar-title">{esc(self.meta["fullTitle"])}</span>'
            '<button type="button" id="printBtn">Print / Save as PDF</button>'
            '</div>')
        colophon = ''
        script = '<script>document.getElementById("printBtn").addEventListener("click",function(){window.print();});</script>'
        return (
            '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{esc(title)}</title>\n'
            '<style>\n/*__FONTS__*/\n/*__BOOK_CSS__*/\n</style>\n</head>\n<body class="book-body">\n'
            + toolbar + '<main class="book">' + chapters_html + self.front_matter() + self.appendix_people()
            + self.appendix_sources() + colophon + '</main>' + script + '\n</body>\n</html>\n')


def build_book(data: dict, fonts_css: str) -> str:
    book_css = read_text(SRC / "book.css")
    out = BookRenderer(data).render()
    return out.replace("/*__FONTS__*/", fonts_css).replace("/*__BOOK_CSS__*/", book_css)


# ───────────────────────────── main ─────────────────────────────

def main():
    raw = load_json(DATA_PATH)
    try:
        data = normalize(raw)
    except Exception as exc:  # noqa: BLE001
        fail(str(exc))
    validate(data)
    fonts_css = read_text(SITE / "assets" / "fonts" / "fonts.css")
    styles_css = concat_sorted(SRC / "styles", "*.css")
    app_js = concat_sorted(SRC / "js", "*.js")
    world = load_json(SRC / "world-paths.json")
    index_html = build_index(data, fonts_css, styles_css, app_js, world)
    (SITE / "index.html").write_text(index_html, encoding="utf-8", newline="\n")
    book_html = build_book(data, fonts_css)
    (SITE / "book.html").write_text(book_html, encoding="utf-8", newline="\n")
    meta = data["meta"]
    st = meta["stats"]
    print(f"Built site/index.html ({len(index_html.encode('utf-8')) // 1024} KB) and site/book.html ({len(book_html.encode('utf-8')) // 1024} KB)")
    print(f"  {st['people']} people · {st['sources']} sources · {st['artifacts']} artifacts · {st['events']} events · {st['places']} places · {st['chapters']} chapters · {st['generations']} ancestor generations")
    print("  open site/index.html directly (file://) — no server or network needed")


if __name__ == "__main__":
    main()
