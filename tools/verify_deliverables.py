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

check(len(data["people"]) == 228 and len(data["sources"]) == 228 and len(data["artifacts"]) == 64
      and len(data["events"]) == 107 and len(data["places"]) == 28 and len(data["chapters"]) == 9,
      "canonical counts match README (228/228/64/107/28/9)")
check(all(f"X{i}" in S for i in range(39, 89)), "follow-up sources X39-X88 present (50 new sources)")
check(all(f"X{i}" in S for i in range(89, 132)), "Justus sources X89-X131 present (43 new sources)")
check(all(f"X{i}" in S for i in range(132, 156)), "Fredi follow-up sources X132-X155 present (24 new sources)")
check(all(f"X{i}" in S for i in range(156, 160)), "Fredi Brazil pass-2 sources X156-X159 present (4 new sources)")
check(all(f"X{i}" in S for i in range(160, 168)), "Fredi Europe pass-2 sources X160-X167 present (8 new sources)")
check("Eugen Schonberger" in S["X132"]["quote"] and "Hanna Berger" in S["X132"]["quote"] and "1809431" in S["X132"]["quote"]
      and "Emissão R.E." in S["X132"]["quote"], "X132 APESP index source carries parents, certificate and R.E. issue-year caveat")
check("Alfred Schõnberger" in S["X147"]["quote"] and "31 Mar 1920" in S["X147"]["quote"] and "1953" in S["X147"]["quote"],
      "X147 Ancestry Rio index source carries Alfred, 31 Mar 1920 and 1953")
check("Klara Koller" in S["X138"]["quote"] and "Emeric Schönberger" in S["X138"]["quote"] and "Alfredo Schönberger" in S["X138"]["quote"],
      "X138 Geni Magda snippet source names Alfredo, Klara and Emeric")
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
                 "Rose Jakubowicz", "Moshe Aaron Goldstein", "Yisrael Baruch Birencholc",
                 "Rafael Friedenthal", "Verona Goitein", "Lajos Friedenthal", "Róza Mandel",
                 "Hermann (Zvi Hirsch) Goitein", "Sarolta (Szoli) Teller", "Baruch Bendit Goitein",
                 "Natália Braun", "Adolf Rubin", "Benedek Goitein", "Ignác Friedenthal",
                 "Adolfine Rubin Taubmann", "Ferenc Justus", "József Justus", "János “Jano” Justus",
                 "Lídia Weiß", "Etelka Billitzer", "Roberto Luiz Justus", "Blanka (Berta) Justus Fürst",
                 "Charlotte (Sarolta) Justus Deutsch", "Paula Justus Fürst", "Miksa Justusz",
                 "Erzsébet “Beila” Jusztusz née Weiss", "Zsuzsanna Jusztusz", "Terezia Jusztusz",
                 "György Jusztusz (1929–1945)", "Fredi (Alfredo) Schönberger",
                 "Eivor Theresia Margareta Nilsson Schönberger", "Klara Koller née Schönberger",
                 "Emeric Schönberger", "Jenő (Eugen / Eugene Joseph) Schonberger",
                 "Janka (Hani / Johanna) Schonberger née Berger", "Magdolna Schönberger",
                 "Sámuel Schönberger", "Johanna Bleier", "Salamon Berger", "Regina Leitmann"]:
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
                   ("e_goldstein_1930_census", "1930 census"), ("e_morton_1940_census", "1940 census"),
                   ("e_lajos_friderika_marriage_1912", "1912 Hőgyész marriage entry no. 34"),
                   ("e_ferenc_birth_1915", "Ferenc 1915 birth"), ("e_jozsef_birth_1918", "József 1918 Pécs birth entry"),
                   ("e_janos_birth_1920", "János 1920 Pécs birth"), ("e_ferenc_etelka_marriage_1940", "1940 Budapest Ferenc–Etelka marriage"),
                   ("e_jozsef_erzsebet_marriage_1938", "1938 Budapest József marriage"),
                   ("e_george_madeleine_marriage_1936", "George–Madeleine 1936 marriage (family-supplied)"),
                   ("e_tolna_deportation_1944", "1944 Tolna deportation"), ("e_lajos_friderica_murdered", "Lajos and Friderica murdered at Auschwitz"),
                   ("e_sisters_auschwitz_1944", "Blanka, Sarolta and Paula murdered"), ("e_miksa_family_1944", "Miksa household murdered"),
                   ("e_rafael_death_1913", "1913 Kecskemét Rafael death entry"), ("e_ignac_marriage_1902", "1902 Kecskemét Ignác marriage"),
                   ("e_adolfine_death_1927", "1927 Budapest Adolfine death"), ("e_benedek_death_1921", "1921 Budapest Benedek Goitein death"),
                   ("e_gabor_arrival_1956", "1956 Bano Gabor arrival"), ("e_ferenc_war_1945", "Ferenc missing vs survived"),
                   ("e_ferenc_death_2003", "Ferenc 2003 death (tree/OFB)"), ("e_jozsef_haifa_1976", "József 1976 Haifa death"),
                   ("e_janos_brazil_1952", "János in Brazil"), ("e_janos_death_2013", "János 2013 São Paulo death"),
                   ("e_lidia_death_2005", "Lídia 2005 death"), ("e_roberto_birth_1955", "Roberto 1955 birth"),
                   ("e_george_death_1995", "George 1995 death and obituary"), ("e_hogyesz_kehillah_1929", "1929 Hőgyész community"),
                   ("e_josef_hodonin_1916", "Josef 1916 Hodonín death")]:
    check(eid in E, "event present: " + label + " (" + eid + ")")
for plid in ("wolfville", "riseberga", "windsor", "pecs", "kecskemet", "sao_paulo", "new_york", "budapest"):
    check(plid in PL and isinstance(PL[plid].get("lat"), (int, float)) and isinstance(PL[plid].get("lng"), (int, float)),
          "new place with coordinates: " + plid)
check("284 souls" in PL["hovgyesz"]["history"] and "Goitein" in PL["hovgyesz"]["history"] and "entry no. 94" in PL["hovgyesz"]["history"]
      and "Auschwitz" in PL["hovgyesz"]["history"], "Hőgyész place panel carries community, Goitein, entry 94 and Auschwitz")
check("frozen-foods" in PL["seattle"]["history"] and "2827 30th Ave W" in PL["seattle"]["history"]
      and "Justus Solid Cedar Homes" in PL["seattle"]["history"], "Seattle place panel carries 1950 census, frozen foods and cedar homes")
for aid in ("a_john_hancock_death_1909", "a_john_hancock_headstone", "a_hancock_kings_county_clipping",
            "a_hancock_ahnfeldt_marriage_1898", "a_steinbock_hancock_marriage_1909", "a_steinbock_remarriage_1918",
            "a_charles_lipscombe_death_1953", "a_sarah_lipscombe_death_1945", "a_winifred_lipscombe_fix_marriage_1926",
            "a_israel_goldstein_gravestone", "a_hannah_goldstein_gravestone", "a_abraham_dora_jakubowitz_gravestone",
            "a_justus_1950_census", "a_george_justus_obituary_1995", "a_justus_birth_1913_entry94",
            "a_justus_marriage_1912_entry34", "a_jozsef_birth_1918_entry124", "a_rafael_friedenthal_death_1913",
            "a_ferenc_etelka_marriage_1940", "a_benedek_goitein_death_1921"):
    check(aid in A, "new artifact present: " + aid)
check("no. 94" in A["a_justus_birth_1913_entry94"]["title"] and "no. 34" in A["a_justus_marriage_1912_entry34"]["title"]
      and "no. 124" in A["a_jozsef_birth_1918_entry124"]["title"] and "no. 1028" in A["a_rafael_friedenthal_death_1913"]["title"]
      and "no. 1644" in A["a_ferenc_etelka_marriage_1940"]["title"] and "no. 1202" in A["a_benedek_goitein_death_1921"]["title"],
      "new artifact titles carry the correct register entry numbers (94/34/124/1028/1644/1202)")
check("frozen foods" in A["a_justus_1950_census"]["transcription"] and "Rengei, Hedwig" in A["a_justus_1950_census"]["transcription"]
      and "Justus Solid Cedar Homes" in A["a_george_justus_obituary_1995"]["transcription"], "Justus census and obituary transcriptions carry key text")
check("Friedenthal Móricz" in A["a_justus_marriage_1912_entry34"]["transcription"] or "Jusztus Móricz" in A["a_justus_marriage_1912_entry34"]["transcription"], "1912 marriage transcription names the groom's parents")
for aid in ("a_justus_1950_census", "a_george_justus_obituary_1995", "a_justus_birth_1913_entry94",
            "a_justus_marriage_1912_entry34", "a_jozsef_birth_1918_entry124", "a_rafael_friedenthal_death_1913",
            "a_ferenc_etelka_marriage_1940", "a_benedek_goitein_death_1921"):
    check(bool(A[aid].get("transcription")) and bool(A[aid].get("context")) and bool(A[aid].get("credit")), f"artifact has transcription/context/credit: {aid}")

# --- Justus / Friedenthal / Goitein integration (25 Dec 2026) ---
gen_expected = {"J_George": 4, "J_Madeleine": 4, "J_Peter": 3, "J_Robert": 3, "J_Marta": 3,
                "J_Lajos": 5, "J_Friderica": 5, "J_Ferenc": 4, "J_Jozsef": 4, "J_Janos": 4,
                "J_Moricz": 6, "J_Nina": 6, "J_Rafael": 6, "J_Verona": 6, "J_Natalia": 6, "J_AdolfRubin": 6,
                "J_LajosFriedenthal": 7, "J_RozaMandel": 7, "J_HermannGoitein": 7, "J_SaroltaTeller": 7, "J_Benedek": 7,
                "J_BaruchGoitein": 8, "J_Ignac": 5, "J_Adolfine": 5, "J_Roberto": 3, "J_Etelka": 4, "J_Lidia": 4}
for pid, g in gen_expected.items():
    check(pid in P and P[pid].get("generation") == g, f"generation correct: {pid} = {g}")
for pid in ("J_George", "J_Ferenc", "J_Jozsef", "J_Janos"):
    par = P[pid]["father"]
    check(P[par]["generation"] == P[pid]["generation"] + 1, f"{pid} father one generation above")
check(P["J_Lajos"]["generation"] == 5 and P["J_Friderica"]["generation"] == 5, "Lajos and Friderica corrected to generation 5")
check(P["J_Moricz"]["generation"] == 6 and P["J_Nina"]["generation"] == 6, "Móricz and Nina corrected to generation 6")
check(P["J_George"]["father"] == "J_Lajos" and P["J_George"]["mother"] == "J_Friderica", "George linked to Lajos and Friderica")
check(P["J_Friderica"]["father"] == "J_Rafael" and P["J_Friderica"]["mother"] == "J_Verona", "Friderica linked to Rafael and Verona")
check(P["J_Verona"]["father"] == "J_HermannGoitein" and P["J_Verona"]["mother"] == "J_SaroltaTeller", "Verona linked to Hermann Goitein and Sarolta Teller")
check(P["J_Rafael"]["father"] == "J_LajosFriedenthal" and P["J_Rafael"]["mother"] == "J_RozaMandel", "Rafael linked to Lajos Friedenthal and Róza Mandel")
check(len(P["J_Moricz"]["children"]) == 11 and len(P["J_Lajos"]["siblings"]) == 10, "Lajos has ten siblings (Móricz and Nina have eleven children)")
check(all(P[x]["father"] == "J_Lajos" and P[x]["mother"] == "J_Friderica" for x in ("J_Ferenc", "J_Jozsef", "J_Janos")), "Ferenc, József and János linked as sons of Lajos and Friderica")
check(P["J_Janos"]["children"][0]["id"] == "J_Roberto" and P["J_Roberto"]["father"] == "J_Janos" and P["J_Roberto"]["mother"] == "J_Lidia", "Roberto linked to János and Lídia")
check(P["J_Roberto"].get("living") is True and P["J_Roberto"]["confidence"] == "lead", "Roberto flagged living and lead confidence")
check(P["J_Ignac"]["father"] == "J_Rafael" and P["J_Ignac"]["mother"] == "J_Natalia", "Ignác linked to Rafael and Natália")
check(P["J_Adolfine"]["father"] == "J_AdolfRubin" and P["J_Adolfine"]["mother"] == "J_Verona", "Adolfine linked to Adolf Rubin and Verona")
check(P["J_Benedek"]["father"] == "J_HermannGoitein" and P["J_Benedek"]["mother"] == "J_SaroltaTeller", "Benedek linked to Hermann Goitein and Sarolta Teller")

def ptext2(pid):
    p = P[pid]
    return " ".join([p.get("summary", ""), p.get("notes", "")] + p.get("story", []) + [json.dumps(p.get("facts", []), ensure_ascii=False)])

check("entry no. 94" in ptext2("J_George") and "cabman" in ptext2("J_George") and "bérkocsis" in ptext2("J_George"), "George birth entry no. 94 and cabman father documented")
check("9 February 1913" in ptext2("J_George") and "not the same man" in ptext2("J_George"), "George separated from same-name cousin György Justus")
check("28 February 1936" in ptext2("J_George") and "family-supplied" in ptext2("J_George"), "George–Madeleine 1936 date labelled family-supplied")
check("2827 30th Ave W" in ptext2("J_George") and "frozen-foods" in ptext2("J_George"), "George 1950 census and frozen-foods business documented")
check("Justus Solid Cedar Homes" in ptext2("J_George") and "Spring Valley Montessori School" in ptext2("J_George"), "George obituary business titles documented")
check("20 September 1889" in ptext2("J_Lajos") and "12 September 1889" in ptext2("J_Lajos"), "Lajos 20 vs 12 September conflict kept")
check("Regina" in ptext2("J_Lajos") and "Mor" in ptext2("J_Lajos"), "Lajos Mor/Regina conflict kept")
check("3 May 1889" in ptext2("J_Friderica") and "1 May 1889" in ptext2("J_Friderica"), "Friderica 3 vs 1 May conflict kept")
check("Rafael Friedenthal" in ptext2("J_Friderica") and "Verona Goitein" in ptext2("J_Friderica"), "Friderica parents Rafael and Verona documented")
check("13 January 1858" in ptext2("J_Moricz") and "24 March 1929" in ptext2("J_Moricz") and "Regina" in ptext2("J_Moricz"), "Móricz OFB dates and Regina conflict")
check("1805" in ptext2("J_HermannGoitein") and "1815" in ptext2("J_SaroltaTeller") and "1854" in ptext2("J_SaroltaTeller"), "Goitein/Teller conflicting dates preserved")
check("Baruch Bendit Goitein" in ptext2("J_HermannGoitein"), "Baruch Bendit Goitein named as Hermann's father (encyclopedia)")
check("probable" in ptext2("J_Verona").lower() and "daughter" in ptext2("J_Verona").lower(), "Verona parentage labelled probable")
check("probable" in ptext2("J_Ignac").lower() and "half-brother" in ptext2("J_Ignac").lower(), "Ignác half-brother link labelled probable")
check("DEGOB" in ptext2("J_Ferenc") and "missing" in ptext2("J_Ferenc") and "survived" in ptext2("J_Ferenc"), "Ferenc missing vs survived conflict kept")
check("21 November 2003" in ptext2("J_Ferenc") and "Haifa" in ptext2("J_Jozsef") and "28 July 1976" in ptext2("J_Jozsef"), "Ferenc 2003 and József 1976 dates kept (tree/OFB only)")
check("probable" in ptext2("J_Janos").lower() and "Roberto" in ptext2("J_Janos") and "Brazil" in ptext2("J_Janos"), "János Brazil and probable Roberto link")
check("probable" in ptext2("J_Roberto").lower() and "nephew" in ptext2("J_Roberto").lower() and "No private" in ptext2("J_Roberto"), "Roberto entry keeps probable link and public-only note")
check("probable" in ptext2("J_Lidia").lower() and "Gyula Weisz" in ptext2("J_Lidia"), "Lídia entry keeps probable mother link and Yad Vashem submitters")
check("Béla" in ptext2("J_Miksa") and "conflict" in ptext2("J_Miksa") and "Beila" in ptext2("J_Miksa"), "Miksa household keeps Béla/Miksa conflict")
check("Béla" in ptext2("J_GyorgyMiksa") and "conflict" in ptext2("J_GyorgyMiksa") and "Mauthausen" in ptext2("J_GyorgyMiksa"), "György (1929–1945) keeps Béla conflict and Mauthausen")
check("not merged" in ptext2("J_Salamon") and "Sándor" in ptext2("J_Salamon"), "Salamon/Sándor same-birth-date lead not merged")
check("not merged" in ptext2("J_Imre") and "1910" in ptext2("J_Imre"), "Imre (1902) separated from nephew Imre (1910)")
check(all("Auschwitz" in ptext2(x) for x in ("J_Blanka", "J_Paula", "J_Sarolta")), "Lajos's three sisters recorded as Auschwitz victims")
check(all("Yad Vashem" in ptext2(x) for x in ("J_Blanka", "J_Paula", "J_ElisabethBeila")), "Yad Vashem records cited for sisters and Beila")
for eid, needle in [("e_george_birth", "entry no. 94"), ("e_lajos_friderika_marriage_1912", "no. 34"),
                    ("e_lajos_friderika_marriage_1912", "1912"), ("e_jozsef_birth_1918", "entry no. 124"),
                    ("e_1950_census", "2827 30th Ave W"), ("e_1950_census", "frozen-foods"),
                    ("e_1950_census", "not naturalized"), ("e_george_death_1995", "Justus Solid Cedar Homes"),
                    ("e_george_death_1995", "28 February 1936"), ("e_roberto_birth_1955", "probable"),
                    ("e_janos_brazil_1952", "Brazil"), ("e_benedek_death_1921", "Teller Sarolta"),
                    ("e_rafael_death_1913", "Mandel Róza"), ("e_adolfine_death_1927", "Goitein Veronika"),
                    ("e_ferenc_etelka_marriage_1940", "Billitzer Etelka"), ("e_sisters_auschwitz_1944", "Blanka"),
                    ("e_tolna_deportation_1944", "4,790")]:
    check(needle in (E.get(eid, {}).get("body", "") + " " + E.get(eid, {}).get("title", "") + " " + str(E.get(eid, {}).get("date", ""))),
          f"event {eid} carries {needle}")
check(E["e_george_madeleine"]["placeId"] == "new_york" and "1948" in E["e_george_madeleine"]["body"], "1948 New York arrival event updated and placed in New York")
check(E["e_george_birth"]["image"] == "assets/docs/justus_birth_1913_hogyesz_entry94.jpg", "George birth event uses entry 94 artifact image")

# --- Fredi / Alfredo Schönberger follow-up (25 Dec 2026) ---
fredi_pids = ("J_Fredi", "J_Eivor", "J_Klara", "J_Emeric")
check(all(pid in P for pid in fredi_pids), "new people present: J_Fredi, J_Eivor, J_Klara, J_Emeric")
check(P["J_Fredi"]["name"] == "Fredi (Alfredo) Schönberger" and P["J_Fredi"]["displayName"] == "Fredi (Alfredo) Schönberger"
      and P["J_Fredi"].get("confidence") == "lead" and P["J_Fredi"].get("confidenceLevel") == "lead",
      "Fredi renamed Fredi (Alfredo) Schönberger with lead/probable confidence")
check(P["J_Fredi"]["birth"].get("date") == "1920-03-31" and P["J_Fredi"]["birth"].get("display") == "31 March 1920"
      and "Oradea" in P["J_Fredi"]["birth"].get("place", "") and not P["J_Fredi"]["death"].get("date")
      and P["J_Fredi"].get("father") == "J_Jeno" and P["J_Fredi"].get("mother") == "J_Janka",
      "Fredi birth 31 March 1920 Oradea, parents J_Jeno/J_Janka, no death date")
check(P["J_Fredi"]["generation"] == 5 and P["J_Fredi"].get("sex") == "M", "Fredi generation 5, male")
check(any(a.lower() == "alfredo" for a in P["J_Fredi"].get("altNames", []))
      and any("Alfredo Schönberger" == a for a in P["J_Fredi"].get("altNames", []))
      and all(x in P["J_Fredi"].get("altNames", []) for x in ("Fredi", "Alfred", "Alfred Schonberger")),
      "Fredi altNames carry Fredi/Alfredo/Alfred")
check("schonberger" in P["J_Fredi"].get("tags", []) and "brazil" in P["J_Fredi"].get("tags", [])
      and "open" not in P["J_Fredi"].get("tags", []), "Fredi tags schonberger/brazil, old open tag removed")

def ftext(pid):
    p = P[pid]
    return " ".join([p.get("summary", ""), p.get("notes", "")] + p.get("story", [])
                    + [f.get("label", "") + " " + f.get("value", "") for f in p.get("facts", [])]).lower()

ft_fredi = ftext("J_Fredi")
for needle in ["also known as", "31 march 1920", "oradea", "eugen schonberger", "hanna berger", "eivor",
               "1953", "belém", "three children, born 1956–1959, living; details withheld",
               "chevra kadisha", "not found", "probable", "not proved",
               "numism", "sociedade numismática", "alive in the 2000s"]:
    check(needle in ft_fredi, "Fredi profile carries: " + needle)
check("eugene, johanna" in ft_fredi and "1961" in ft_fredi and "2062279" in ft_fredi and "3273460" in ft_fredi,
      "Fredi profile carries Madeleine 1961 Rio/APESP records and Alfred APESP id")
for forbidden in ["krister", "curt olof", "suzanne margareta", "1957-10-29", "29 october 1957"]:
    check(forbidden not in ft_fredi, "Fredi profile withholds living child detail: " + forbidden)
for look in ["3272994", "novi sad", "irn509863", "albert schönberger", "546.875", "imre", "ella", "unlinked",
             "camexim", "63.883.748/0001-08", "20/11/1991", "26/01/1996", "inapta", "not a death record",
             "no belém marriage record"]:
    check(look in ft_fredi, "Fredi notes/profile keep caveat or pass-2 fact: " + look)

ev = P["J_Eivor"]
check(ev["sex"] == "F" and ev["living"] is False and ev["generation"] == 5 and ev["line"] == "justus" and ev["confidence"] == "lead",
      "Eivor female, not living, generation 5, justus, lead")
check(ev["birth"]["date"] == "1929-10-29" and ev["birth"]["display"] == "29 October 1929" and "Stockholm" in ev["birth"]["place"]
      and ev["death"]["date"] == "2001-03-20" and ev["death"]["display"] == "20 March 2001" and "Belém" in ev["death"]["place"],
      "Eivor birth 29 Oct 1929 Stockholm, death 20 Mar 2001 Belém")
check(any(s.get("id") == "J_Eivor" for s in P["J_Fredi"].get("spouses", []))
      and any(s.get("id") == "J_Fredi" and s.get("date") == "1953" and "Belém" in s.get("place", "")
              for s in ev.get("spouses", [])), "Fredi–Eivor spouse links reciprocal with 1953 Belém")
check("three children, born 1956–1959, living; details withheld" in ftext("J_Eivor"),
      "Eivor facts withhold living children details")
check("rudolf nilsson" in ftext("J_Eivor") and "renström" in ftext("J_Eivor") and "stockholm" in ftext("J_Eivor")
      and "segerstedt" in ftext("J_Eivor"), "Eivor profile names parents and Segerstedt source")
check("X134" in ev["sources"] and "X137" in ev["sources"] and "X156" in ev["sources"] and "X157" in ev["sources"],
      "Eivor cites APESP rows X134, Segerstedt X137 and Camexim CNPJ X156/X157")
check("camexim" in ftext("J_Eivor") and "26/01/1996" in ftext("J_Eivor") and "not a death record" in ftext("J_Eivor"),
      "Eivor profile records Belém CNPJ partnership and inapta caveat")

for pid, label in (("J_Klara", "Klara"), ("J_Emeric", "Emeric")):
    p = P[pid]
    check(p["generation"] == 5 and p["confidence"] == "lead" and p["father"] == "J_Jeno" and p["mother"] == "J_Janka",
          f"{label} child of J_Jeno/J_Janka, generation 5, lead confidence")
    check(not p["birth"].get("date") and not p["death"].get("date"), f"{label} has no invented dates")
    check("unproved" in ftext(pid) or "unproved" in json.dumps(p.get("facts", []), ensure_ascii=False).lower(),
          f"{label} marks Yizkor identification unproved")
check(P["J_Klara"]["living"] is True and "living" in ftext("J_Klara") and "ella" in ftext("J_Klara")
      and "no dates" in ftext("J_Klara"), "Klara treated as living/private, no dates, Ella unproved")
check(P["J_Emeric"]["living"] is False and "deceased" in ftext("J_Emeric") and "imre" in ftext("J_Emeric"),
      "Emeric marked deceased per tree only, Imre unproved")
check(sorted(x["id"] for x in P["J_Jeno"]["children"]) == sorted(["J_Madeleine", "J_Gabriella", "J_Fredi", "J_Klara", "J_Emeric", "J_Magdolna"])
      and sorted(x["id"] for x in P["J_Janka"]["children"]) == sorted(["J_Madeleine", "J_Gabriella", "J_Fredi", "J_Klara", "J_Emeric", "J_Magdolna"]),
      "Jenő/Janka children: Madeleine, Gabriella, Fredi, Klara, Emeric, Magdolna (Yizkor Imre/Ella not added)")
check(not any(x.get("id") in ("J_SchonbergerImre", "J_SchonbergerElla") or x.get("name", "").startswith("Ella Sch") for x in data["people"]),
      "Yizkor Imre/Ella not added as people")
check(not any(x.get("id") in ("J_Pal", "J_Fridolin", "J_Karolina") for x in data["people"]),
      "unassigned index rows Pal, Fridolin, Karolina not added as people")

# --- Europe pass-2 correction: Jenő b. 1891, Hani/Janka, parents, Magdolna, register readings ---
def ctext(pid):
    p = P[pid]
    return " ".join([p.get("name", ""), p.get("summary", ""), p.get("notes", "")]
                    + p.get("story", [])
                    + [f.get("label", "") + " " + f.get("value", "") for f in p.get("facts", [])]
                    + [str(a) for a in p.get("altNames", [])]).lower()

jen = P["J_Jeno"]
check(jen["birth"].get("date") == "1891-05-18" and jen["birth"].get("display") == "18 May 1891" and "Nagyvárad" in jen["birth"].get("place", ""),
      "Jenő birth 18 May 1891 Nagyvárad")
check(jen["death"].get("date") == "1945-02-09" and jen["death"].get("display") == "9 February 1945" and jen["death"].get("place") == "Wille",
      "Jenő death 9 February 1945 at Wille (YV testimony)")
check(jen.get("father") == "J_Samuel" and jen.get("mother") == "J_JohannaBleier", "Jenő linked to parents Sámuel Schönberger and Johanna Bleier")
check(jen.get("confidence") == "documented" and jen.get("confidenceLevel") == "high", "Jenő confidence documented/high with Hani=Janka caveat kept in facts/notes")
jt = ctext("J_Jeno")
for nd in ["18 may 1891", "sámuel schönberger", "johanna bleier", "hani berger", "kereskedősegéd", "29 march 1914", "entry 141",
           "9 february 1945", "wille", "17492892", "probably", "hani with janka",
           "not a civil death record", "szacsvay u. 10", "templomtér 13", "00062"]:
    check(nd in jt, "Jenő corrected profile carries: " + nd)
check("must not be confused with a different jenő" not in jt and "separate from jenő b. 1891" not in jt,
      "Jenő old 'other Jenő' separation removed")
check(any("Eugen" in a or "Eugene Joseph" in a for a in jen.get("altNames", [])), "Jenő altNames include Eugen/Eugene Joseph")
for pid in ("J_Jeno", "J_Janka", "J_Magdolna", "J_Samuel", "J_JohannaBleier", "J_SalamonBerger", "J_ReginaLeitmann"):
    check(all(sid in S for sid in P[pid].get("sources", [])), f"{pid} sources resolve")
    check(all(sid in S for sid in P[pid].get("sources", [])) and any(sid in P[pid].get("sources", []) for sid in ("X160", "X161", "X162", "X166")),
          f"{pid} cites pass-2 register sources")
check(P["J_Samuel"]["generation"] == 6 and P["J_JohannaBleier"]["generation"] == 6
      and P["J_SalamonBerger"]["generation"] == 6 and P["J_ReginaLeitmann"]["generation"] == 6,
      "new parents generation 6")
check("sámuel" in ftext("J_Samuel") and "30 october 1916" in ftext("J_Samuel")
      and "not merged" in ftext("J_Samuel") and not P["J_Samuel"]["death"].get("date"),
      "Sámuel profile keeps 30 Oct 1916 death index as unmerged lead, no dates asserted")
check("18 may 1891" in ftext("J_Jeno") and "sámuel schönberger" in jt and "johanna bleier" in jt,
      "Jenő profile names his parents from entry 141")
jan = P["J_Janka"]
check(jan["birth"].get("display") == "c. 1890" and "Nagyvárad" in jan["birth"].get("place", "")
      and jan.get("father") == "J_SalamonBerger" and jan.get("mother") == "J_ReginaLeitmann",
      "Janka c. 1890 Oradea, parents Salamon Berger and Regina Leitmann (probable equation)")
check(jan["confidence"] == "documented" and jan["confidenceLevel"] == "medium-high", "Janka confidence medium-high/document kept")
for a in ("Hani", "Hanni", "Johanna", "Janka"):
    check(any(a in x for x in jan.get("altNames", [])), "Janka altNames include " + a)
jant = ctext("J_Janka")
for nd in ["hani", "hanni", "johanna", "janka", "c. 1890", "salamon berger", "regina leitmann",
           "probably refer to one woman", "central open question", "murdered in the shoah", "no date"]:
    check(nd in jant, "Janka corrected profile carries: " + nd)
check("probably" in jant and "not directly proved" in jant and "hani" in jant and "janka" in jant,
      "Janka profile states Hani=Janka equation as probable, not proved")
mag = P["J_Magdolna"]
check(mag["generation"] == 5 and mag["sex"] == "F" and mag["living"] is False and mag["father"] == "J_Jeno" and mag["mother"] == "J_Janka",
      "Magdolna gen 5 female daughter of J_Jeno/J_Janka")
check(mag["birth"].get("date") == "1916-09-02" and mag["birth"].get("display") == "2 September 1916"
      and mag["death"].get("date") == "1916-11-26" and mag["death"].get("display") == "26 November 1916",
      "Magdolna birth 2 Sep 1916 and death 26 Nov 1916")
mg = ftext("J_Magdolna")
check("templomtér 13" in mg and "entry 431" in mg and "registered on 3 october 1916" in mg, "Magdolna profile carries entry 431, Templomtér 13 and registration 3 Oct 1916")
check("death image has not been read" in mg and "not merged with madeleine" in mg and "different child from madeleine" in mg,
      "Magdolna death index and not-Madeleine separation kept")
check("X162" in mag["sources"] and "X163" in mag["sources"], "Magdolna cites entry 431 and death index sources")
for pid, label in (("J_Samuel", "Sámuel"), ("J_JohannaBleier", "Johanna"), ("J_SalamonBerger", "Salamon"), ("J_ReginaLeitmann", "Regina")):
    check(all(sid in S for sid in P[pid].get("sources", [])), f"{label} sources resolve")

gt = ftext("J_Gabriella")
for nd in ["entry 385", "18 april 1918", "szacsvay u. 10", "berger hani", "age 26", "age 27",
           "29 april 1945", "death act no. 1132", "not itself the date of death", "hani, not janka", "yad vashem"]:
    check(nd in gt, "Gabriella corrected profile carries: " + nd)
check("X160" in P["J_Gabriella"]["sources"] and "X161" in P["J_Gabriella"]["sources"] and "X166" in P["J_Gabriella"]["sources"],
      "Gabriella cites entry 141, entry 385 and YV 17492892")
gab = P["J_Gabriella"]
check(gab["father"] == "J_Jeno" and gab["mother"] == "J_Janka" and gab["birth"]["date"] == "1918-04-18", "Gabriella linked J_Jeno/J_Janka, birth 18 Apr 1918")

mt = ftext("J_Madeleine")
for nd in ["2 september 1916", "26 november 1916", "only 1916 magdolna", "no birth entry", "birth record therefore remains missing",
           "hani/janka", "probable", "not directly proved", "2062279", "5349839", "first married name"]:
    check(nd in mt, "Madeleine corrected profile carries: " + nd)
check("X162" in P["J_Madeleine"]["sources"] and "X165" in P["J_Madeleine"]["sources"] and any(f.get("label") == "Birth record (not found)" for f in P["J_Madeleine"]["facts"]),
      "Madeleine cites Magdolna entry 431, 1920 register status and keeps birth-record-not-found fact")
check(any(f.get("label") == "First married name" for f in P["J_Madeleine"]["facts"]) and any(f.get("label") == "Brazil records (1961)" for f in P["J_Madeleine"]["facts"]),
      "Madeleine keeps existing facts alongside pass-2 facts")

frt = ftext("J_Fredi")
for nd in ["00062", "not digitised", "no index entry", "probably", "hani/janka", "18 may 1891", "sámuel schönberger", "johanna bleier", "1940–1952"]:
    check(nd in frt, "Fredi corrected profile carries: " + nd)
check(P["J_Fredi"]["confidence"] == "lead" and "X165" in P["J_Fredi"]["sources"] and "X167" in P["J_Fredi"]["sources"],
      "Fredi confidence stays lead and cites 1920-register/transit sources")
check("1915" in ftext("J_Klara") and "6 january 1915" in ftext("J_Klara") and "not merged" in ftext("J_Klara") and not P["J_Klara"]["birth"].get("date"),
      "Klara 1915 index row noted as possible/unmerged, still no dates")
check("no emeric/imre entry" in ftext("J_Emeric"), "Emeric notes no Emeric/Imre entry in digitised indexes")

fm = ftext("J_Madeleine")
for needle in ["madeleine joan schonberger justus", "2062279", "1961", "5349839", "eugene, johanna", "visit", "open"]:
    check(needle in fm, "Madeleine profile carries 1961 Brazil record: " + needle)
check("X133" in P["J_Madeleine"]["sources"] and "X148" in P["J_Madeleine"]["sources"]
      and any(f.get("label") == "First married name" for f in P["J_Madeleine"]["facts"]),
      "Madeleine cites new 1961 sources and keeps existing facts")
for pid in ("J_Fredi", "J_Jeno", "J_Janka", "J_Gabriella", "J_Madeleine", "J_Eivor", "J_Klara", "J_Emeric"):
    check(all(sid in S for sid in P[pid].get("sources", [])), f"{pid} sources resolve")

fredi_event_ids = ["e_fredi_birth", "e_jeno_marriage_1914", "e_fredi_marriage_1953", "e_alfred_rio_arrival_1953",
                   "e_alfred_resp_1953", "e_madeleine_brazil_1961", "e_eivor_death_2001",
                   "e_snb_article_2002", "e_snb_articles_2004"]
for eid in fredi_event_ids:
    check(eid in E, "Fredi follow-up event present: " + eid)
event_needles = {
    "e_fredi_birth": ["31 March 1920", "Oradea", "BH-F-00032-01509-00062", "not digitised", "Hani Berger", "probable, not proved"],
    "e_jeno_marriage_1914": ["29 March 1914", "entry 141", "Hani Berger", "Schönberger Sámuel", "Bleier Johanna", "Leitmann Regina", "kereskedősegéd", "varrónő"],
    "e_fredi_marriage_1953": ["Vigda 1953", "Belém", "details withheld", "Segerstedt"],
    "e_alfred_rio_arrival_1953": ["Alfred Schõnberger", "31 March 1920", "Orada Romania", "1953", "does not by itself prove"],
    "e_alfred_resp_1953": ["Emissão R.E.", "not an arrival year", "Eugen Schonberger", "Hanna Berger", "1809431"],
    "e_madeleine_brazil_1961": ["2062279", "5349839", "Eugene, Johanna", "visit", "interpretation remains open"],
    "e_eivor_death_2001": ["20 March 2001", "Belém", "Segerstedt", "No Belém civil death"],
    "e_snb_article_2002": ["Alfabeto Glagolítico", "2002", "not proved"],
    "e_snb_articles_2004": ["Boletim 53", "Boletim 54", "four contributions", "not proved"],
}
for eid, needles in event_needles.items():
    body = (E[eid].get("body", "") + " " + E[eid].get("title", "") + " " + str(E[eid].get("date", "")))
    for nd in needles:
        check(nd in body, f"event {eid} carries: {nd}")
check(E["e_gabriella_birth"]["date"] == "18 April 1918" and "entry 385" in E["e_gabriella_birth"]["body"]
      and "Szacsvay u. 10" in E["e_gabriella_birth"]["body"] and "Berger Hani" in E["e_gabriella_birth"]["body"]
      and "29 April 1945" in E["e_gabriella_birth"]["body"] and "death act no. 1132" in E["e_gabriella_birth"]["body"]
      and "X160" in E["e_gabriella_birth"]["sourceIds"] and "X161" in E["e_gabriella_birth"]["sourceIds"]
      and E["e_gabriella_birth"]["image"] == "assets/docs/schonberger_gabriella_1918_entry385.jpg",
      "e_gabriella_birth updated to entry 385 with Hani, Szacsvay 10 and 1945 annotation")
for eid in fredi_event_ids:
    check(E[eid].get("era") in {e["id"] for e in data["eras"]}, f"{eid} assigned to a valid era")
    check(all(sid in S for sid in E[eid].get("sourceIds", [])) and all(pid in P for pid in E[eid].get("personIds", [])),
          f"{eid} event refs resolve")
# Europe pass-2 events and updated existing events
for eid in ("e_magdolna_birth", "e_magdolna_death", "e_jeno_death_1945"):
    check(eid in E, "pass-2 event present: " + eid)
    check(E[eid].get("era") in {e["id"] for e in data["eras"]}, f"{eid} assigned to a valid era")
    check(all(sid in S for sid in E[eid].get("sourceIds", [])) and all(pid in P for pid in E[eid].get("personIds", [])),
          f"{eid} event refs resolve")
pass2_event_needles = {
    "e_magdolna_birth": ["2 September 1916", "3 October 1916", "entry 431", "Templomtér 13", "aged 25", "aged 26", "not Madeleine"],
    "e_magdolna_death": ["26 November 1916", "book BH-F-00032-01509-00072", "p. 234", "image", "unproved", "infant born 2 September 1916"],
    "e_jeno_death_1945": ["9 February 1945", "Wille", "17492892", "Szamuel and Johanna", "Hanni", "deported in 1944", "air attack on the transport", "not a civil death record"],
}
for eid, needles in pass2_event_needles.items():
    body = E[eid].get("body", "") + " " + E[eid].get("title", "") + " " + str(E[eid].get("date", ""))
    for nd in needles:
        check(nd in body, f"event {eid} carries: {nd}")
check(E["e_jeno_marriage_1914"]["confidence"] == "documented" and E["e_jeno_marriage_1914"]["confidenceLevel"] == "high"
      and E["e_gabriella_birth"]["confidenceLevel"] == "high" and E["e_magdolna_birth"]["confidenceLevel"] == "high",
      "read marriage/birth events rated high/documented")
check("entry 431" in E["e_oradea_birth"]["body"] and "2 September 1916" in E["e_oradea_birth"]["body"]
      and "No birth entry" in E["e_oradea_birth"]["body"] and "X162" in E["e_oradea_birth"]["sourceIds"]
      and "X165" in E["e_oradea_birth"]["sourceIds"], "e_oradea_birth notes unfound 2 Oct 1916 entry and 2 Sep Magdolna conflict")
check("Wille" in E["e_deportation"]["body"] and "17492892" in E["e_deportation"]["body"] + " " + " ".join(E["e_deportation"]["sourceIds"]),
      "e_deportation notes Jenő's Yad Vashem death at Wille")
check("BH-F-00032-01509-00062" in E["e_fredi_birth"]["body"] and "X165" in E["e_fredi_birth"]["sourceIds"]
      and E["e_fredi_birth"]["confidenceLevel"] == "medium", "e_fredi_birth notes non-digitised 1920 register and stays probable")
check(E["e_magdolna_death"]["confidence"] == "lead" and E["e_magdolna_death"]["confidenceLevel"] == "lead",
      "Magdolna death event stays lead/index-only")

for plid in ("belem", "rio_de_janeiro"):
    check(plid in PL and isinstance(PL[plid].get("lat"), (int, float)) and isinstance(PL[plid].get("lng"), (int, float)),
          "new place with coordinates: " + plid)
belem_text = PL["belem"]["history"] + " " + PL["belem"]["summary"]
check("Vigda 1953" in belem_text and "20 March 2001" in belem_text and "Guamá" in belem_text
      and "Camexim" in belem_text and "inapta" in belem_text and "not a death record" in belem_text,
      "Belém place panel carries marriage 1953, Eivor death 2001, Camexim CNPJ, inapta caveat and Jewish cemeteries")
check("31 March 1920" in PL["rio_de_janeiro"]["history"] and "1953" in PL["rio_de_janeiro"]["history"]
      and "1961" in PL["rio_de_janeiro"]["history"] and "Sigmund and Irene" in PL["rio_de_janeiro"]["history"],
      "Rio place panel carries Alfred 1953, Madeleine 1961 and excluded namesake")
sp = PL["sao_paulo"]
for nd in ["Alfred Schonberger", "Eivor Schonberger", "Madeleine Joan Schonberger Justus", "Sociedade Numismática", "Chevra Kadisha", "card-issue year"]:
    check(nd in sp["history"] + sp["summary"], "São Paulo place panel carries: " + nd)
od = PL["oradea"]
od_text = od["history"] + " " + od["summary"]
for nd in ["29 March 1914", "entry 141", "2 September 1916", "Templomtér 13", "18 April 1918", "Szacsvay u. 10",
           "9 February 1945", "Wille", "00062", "Klara and Emeric", "Imre and Ella"]:
    check(nd in od_text, "Oradea place panel carries: " + nd)
check("J_Magdolna" in od["personIds"] and "J_Samuel" in od["personIds"] and "J_SalamonBerger" in od["personIds"]
      and "e_magdolna_birth" in od["eventIds"] and "e_magdolna_death" in od["eventIds"] and "e_jeno_death_1945" in od["eventIds"],
      "Oradea place panel links Magdolna, new parents and pass-2 events")
check("Wille" not in PL and len(data["places"]) == 28, "Wille not added as a place; places count stays 28")
for pid in ("J_Fredi", "J_Eivor", "J_Klara", "J_Emeric", "J_Magdolna", "J_Samuel", "J_JohannaBleier", "J_SalamonBerger", "J_ReginaLeitmann"):
    check(any(pid in pl.get("personIds", []) for pl in data["places"]), "new person linked to a place: " + pid)

fredi_aids = ["a_ancestry_rio_alfredo_search", "a_descopera_jeno_marriage_index", "a_descopera_gabriella_birth_index",
              "a_apesp_delegacia_alfred_madeleine", "a_segerstedt_alfredo_eivor", "a_camexim_cnpj_alfred_eivor",
              "a_schonberger_marriage_1914_entry141", "a_gabriella_birth_1918_entry385", "a_magdolna_birth_1916_entry431"]
for aid in fredi_aids:
    check(aid in A, "new Fredi artifact present: " + aid)
    check(os.path.exists(os.path.join(SITE, A[aid]["image"])) and os.path.exists(os.path.join(SITE, A[aid]["thumb"])),
          f"artifact full image and thumb exist: {aid}")
    check(bool(A[aid].get("transcription")) and bool(A[aid].get("context")) and bool(A[aid].get("credit")),
          f"fredi artifact has transcription/context/credit: {aid}")
check("4949749" in A["a_ancestry_rio_alfredo_search"]["context"] and "Sigmund" in A["a_ancestry_rio_alfredo_search"]["context"]
      and "blurred" in A["a_ancestry_rio_alfredo_search"]["context"], "Ancestry artifact explains blurred index search and excluded namesake")
check("bride is not shown" in A["a_descopera_jeno_marriage_index"]["context"] and "candidate" in A["a_descopera_jeno_marriage_index"]["context"]
      and "BH-F-00032-01509-00033" in A["a_descopera_jeno_marriage_index"]["transcription"], "Descoperă Jenő artifact keeps candidate/bride caveat")
check("18 April 1918" in A["a_descopera_gabriella_birth_index"]["title"] and "not been viewed" in A["a_descopera_gabriella_birth_index"]["context"]
      and "BH-F-00032-01509-00060" in A["a_descopera_gabriella_birth_index"]["transcription"], "Descoperă Gabriella artifact keeps index-only caveat")
ap = A["a_apesp_delegacia_alfred_madeleine"]
for nd in ["3273460", "2062279", "Eugen Schonberger", "Hanna Berger", "1809431", "406252", "1953", "1961",
           "Madeleine Joan Schonberger Justus", "null", "not a screenshot", "not an arrival", "Emissão R.E."]:
    check(nd in ap["transcription"] + ap["translation"] + ap["context"], "APESP artifact carries: " + nd)
check("not a screenshot" in ap["context"] and "no fields were added or altered" in ap["context"], "APESP artifact is honestly a rendered table from JSON")
sg = A["a_segerstedt_alfredo_eivor"]
for nd in ["1920-03-31", "2001-03-20", "Vigda 1953", "name and year withheld", "1929-10-29", "Rudolf Wilhelm Nilsson", "Renström"]:
    check(nd in sg["transcription"] + sg["translation"] + sg["context"], "Segerstedt artifact carries: " + nd)
check("redacted" in sg["title"] and "living private people" in sg["context"]
      and not any(x in json.dumps(sg, ensure_ascii=False) for x in ["Krister", "Curt Olof", "Suzanne Margareta"]),
      "Segerstedt artifact redacts living children names/years")
cx = A["a_camexim_cnpj_alfred_eivor"]
for nd in ["CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA", "63.883.748/0001-08", "20/11/1991", "26/01/1996",
           "Inapta", "06/11/2018", "ALFRED SCHONBERGER", "EIVOR TERESIA MARGARETA SCHONBERGER", "not a death record",
           "not a screenshot", "No CPF numbers"]:
    check(nd in cx["transcription"] + cx["translation"] + cx["context"], "Camexim artifact carries: " + nd)
check("X156" in cx["sourceId"] and cx["personIds"] == ["J_Fredi", "J_Eivor"], "Camexim artifact links X156, Fredi and Eivor")
marr = A["a_schonberger_marriage_1914_entry141"]
for nd in ["entry (Folyó szám) 141", "29", "Schönberger Jenő", "kereskedősegéd", "1891. május 18", "Schönberger Sámuel", "Bleier Johanna",
           "Berger Hani", "varrónő", "1890", "Berger Salamon", "Leitmann Regina", "Rómer u. 5", "BH-F-00032-01509-00033"]:
    check(nd in marr["transcription"] + marr["translation"] + marr["context"], "marriage 141 artifact carries: " + nd)
check(marr["sourceId"] == "X160" and "J_Samuel" in marr["personIds"] and "J_ReginaLeitmann" in marr["personIds"]
      and "not a marriage of a separate Jenő to Janka" in marr["context"],
      "marriage 141 artifact links X160 and both parent couples")
gab_a = A["a_gabriella_birth_1918_entry385"]
for nd in ["entry (Folyó szám) 385", "1918. ápr. 18", "Gabriella", "Schönberger Jenő", "kereskedősegéd", "age 26",
           "Berger Hani", "age 27", "Szacsvay u. 10", "29 Aprilie 1945", "Actul de moarte No. 1132", "2 Septembrie 1945",
           "not itself the date of death"]:
    check(nd in gab_a["transcription"] + gab_a["translation"] + gab_a["context"], "Gabriella entry 385 artifact carries: " + nd)
check(gab_a["sourceId"] == "X161" and "Hani (Berger), not Janka" in gab_a["context"], "Gabriella artifact links X161 and flags Hani not Janka")
mag_a = A["a_magdolna_birth_1916_entry431"]
for nd in ["entry (Folyó szám) 431", "1916. okt. 3", "1916. szept. 2", "Magdolna", "Schönberger Jenő", "age 25",
           "Berger Hani", "age 26", "Templomtér 13", "not Madeleine", "26 November 1916", "not read"]:
    check(nd in mag_a["transcription"] + mag_a["translation"] + mag_a["context"], "Magdolna entry 431 artifact carries: " + nd)
check(mag_a["sourceId"] == "X162" and "J_Magdolna" in mag_a["personIds"], "Magdolna artifact links X162 and J_Magdolna")
for sid, needles in {
    "X160": ["entry (Folyó szám) 141", "Schönberger Jenő", "Berger Hani", "Sámuel", "Bleier Johanna", "Salamon", "Leitmann Regina"],
    "X161": ["entry (Folyó szám) 385", "Gabriella", "Berger Hani", "Szacsvay u. 10", "Actul de moarte No. 1132"],
    "X162": ["entry (Folyó szám) 431", "Magdolna", "Templomtér 13", "okt. 3", "szept. 2"],
    "X163": ["Schonberger Magdolna", "26 November 1916", "Schonberger Samuel", "30 October 1916", "images not read"],
    "X164": ["Karolina", "24 March 1912", "Klara", "6 January 1915", "Pal", "21 January 1917", "Fridolin", "20 March 1917", "no second Magdolna"],
    "X165": ["BH-F-00032-01509-00062", "cid 9919014", "0 online", "00098", "FamilySearch"],
    "X166": ["17492892", "18 May 1891", "Szamuel", "Johanna", "Hanni", "9 February 1945", "Wille", "air attack"],
    "X167": ["1940–1952", "no relevant", "Not found"],
}.items():
    for nd in needles:
        check(nd in S[sid]["quote"], f"{sid} source quote carries: {nd}")

# narrative must not carry the superseded statements
chap_text = "\n".join(p for c in data["chapters"] for p in c.get("paragraphs", []))
for stale in ["daughter of Carl Ahnfeldt and Anna Lindquist", "the marriage details remain a lead",
              "No parents for Charles or Sarah are known", "origins of John Hancock and Clarabell Ahnsefeldt",
              "when David arrived and naturalized", "exact date and place of David Morton’s marriage",
              "Who were John Hancock’s parents, where was he born, and when did he die",
              "Did Charles Lipscombe and Sarah Ann Burgess marry in England",
              "George is linked to them by convergence", "a birth record would make it proof",
              "No passenger manifest has been found", "the parents-of-Lajos conflict",
              "When did the Justus family land in New York", "the full name of Sarah Ann Burgess’s father, and the Holocaust victims remembered but not yet named",
              "No record of Fredi has been found", "Fredi is family memory only",
              "Who were Madeleine's other two siblings",
              "their records are not this family's", "another Jenő Schönberger in Oradea",
              "must not be confused with a different Jenő", "card images and register pages are unread"]:
    check(stale not in chap_text, "stale statement removed from chapters: " + stale[:55])
for chid, needle in [("ch1", "Riseberga"), ("ch1", "Thomas Tyley Hancock"), ("ch1", "Anna Anderson"),
                     ("ch2", "28 February 1936"), ("ch2", "family-supplied"),
                     ("ch3", "Blanka"), ("ch3", "Sarolta Deutsch"), ("ch3", "Paula Fürst"), ("ch3", "4,790"),
                     ("ch4", "entry no. 94"), ("ch4", "bérkocsis"), ("ch4", "Goitein Verona"), ("ch4", "3 November 1912"),
                     ("ch4", "20 September 1889"), ("ch4", "3 May 1889"), ("ch4", "28 February 1936"),
                     ("ch4", "2827 30th Avenue W"), ("ch4", "frozen-foods"), ("ch4", "Roberto Justus"), ("ch4", "probable"),
                     ("ch5", "S.S. Finland"), ("ch5", "Windsor"), ("ch5", "first cousins"),
                     ("ch7", "Mordechai David"), ("ch7", "284 souls"), ("ch7", "Kecskemét"), ("ch7", "Goitein"),
                     ("ch8", "unlinked leads"), ("ch8", "entry 94"), ("ch8", "entry 34"), ("ch8", "9 February 1913"),
                     ("ch2", "Alfredo (Alfred) Schönberger"), ("ch2", "18 April 1918"), ("ch2", "Klara Koller"), ("ch2", "Emeric"),
                     ("ch4", "Fredi"), ("ch4", "Alfredo Schönberger"), ("ch4", "Eivor Theresia Margareta Nilsson"),
                     ("ch4", "Eugen Schonberger"), ("ch4", "Hanna Berger"), ("ch4", "Eugene, Johanna"),
                     ("ch4", "Sociedade Numismática"), ("ch4", "not directly proved"), ("ch4", "three children born 1956–1959"),
                     ("ch7", "Belém and São Paulo"), ("ch7", "Belém in 1953"), ("ch7", "1961"),
                     ("ch8", "The 1914 marriage entry 141"), ("ch8", "downloaded and read three Oradea register images"),
                     ("ch8", "Klara Koller"), ("ch8", "Yizkor"), ("ch8", "3272994"), ("ch8", "Novi Sad"), ("ch8", "1956–1959"),
                     ("ch2", "entry 141"), ("ch2", "Magdolna"), ("ch2", "Templomtér 13"), ("ch2", "Szacsvay u. 10"),
                     ("ch2", "BH-F-00032-01509-00062"), ("ch2", "Hani"), ("ch2", "Janka"),
                     ("ch3", "Hani"), ("ch3", "Wille"), ("ch3", "9 February 1945"), ("ch3", "17492892"),
                     ("ch4", "BH-F-00032-01509-00062"), ("ch4", "Sámuel Schönberger"), ("ch4", "Johanna Bleier"), ("ch4", "Hani Berger"),
                     ("ch7", "entry 141"), ("ch7", "Templomtér 13"), ("ch7", "Szacsvay u. 10"), ("ch7", "Wille"), ("ch7", "9 February 1945"),
                     ("ch8", "Berger Hani"), ("ch8", "Sámuel Schönberger"), ("ch8", "no longer supported"),
                     ("ch8", "catalogued but not digitised"), ("ch8", "Magdolna"),
                     ("ch8", "Hani/Hanni Berger"), ("ch8", "Where is Madeleine's own birth record"),
                     ("ch8", "Is Hani/Hanni Berger of the Oradea civil registers")]:
    check(needle in "\n".join(C[chid].get("paragraphs", [])), f"{chid} carries new evidence: {needle}")
check("Who were Madeleine's other two siblings" not in "\n".join(C["ch8"].get("paragraphs", []))
      and "Klara Koller née Schönberger and Emeric Schönberger are named only" in "\n".join(C["ch8"].get("paragraphs", [])),
      "chapter 8 replaces the unnamed-siblings question with the narrower Klara/Emeric vs Yizkor question")
check("The 2026 Fredi follow-up began with official state-archive indices" in "\n".join(C["ch8"].get("paragraphs", []))
      and "card images and register pages are unread" not in "\n".join(C["ch8"].get("paragraphs", []))
      and "reading the image corrected that inference" in "\n".join(C["ch8"].get("paragraphs", [])),
      "chapter 8 explains how reading the register images corrected the index-only two-Jenős separation")
check("The earlier separation of a second Jenő Schönberger" in "\n".join(C["ch8"].get("paragraphs", []))
      and "probably Madeleine's and Fredi's father" in "\n".join(C["ch8"].get("paragraphs", [])),
      "chapter 8 replaces the old other-Jenő warning with the probable b. 1891 identification")
check("The earlier separation of a second Jenő Schönberger (b. 18 May 1891, wife Hani/Hanni née Berger) from Madeleine's father is no longer supported" in "\n".join(C["ch8"].get("paragraphs", [])),
      "chapter 8 states the old two-Jenős separation is no longer supported")
check("Hani = Janka is not directly proved" in "\n".join(C["ch2"].get("paragraphs", []))
      and "Hani = Janka is not directly proved" in "\n".join(C["ch4"].get("paragraphs", []))
      and "the equation is unproved" in "\n".join(C["ch7"].get("paragraphs", [])),
      "chapters 2, 4 and 7 keep Hani = Janka probable, not proved")
check("Alfred Schonberger (id 3272994" in "\n".join(C["ch8"].get("paragraphs", []))
      and "Alfred Schonberger born 20 February 1930 at Novi Sad" in "\n".join(C["ch8"].get("paragraphs", []))
      and "Schönberger Imre" in "\n".join(C["ch8"].get("paragraphs", []))
      and "remain unlinked candidates" in "\n".join(C["ch8"].get("paragraphs", [])),
      "chapter 8 carries lookalike warnings and unlinked Yizkor Imre/Ella")
check("Klara Koller" in "\n".join(C["ch2"].get("paragraphs", [])) and "No record of Fredi has been found" not in chap_text,
      "chapter 2 replaces the stale Fredi sentence")
for chid in ("ch2", "ch4", "ch7", "ch8"):
    check(all(pid in P for pid in C[chid].get("personIds", [])), f"{chid} personIds resolve")
    check("J_Fredi" in C[chid].get("personIds", []) and "X132" in C[chid].get("sourceIds", []), f"{chid} links J_Fredi and X132")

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
    check(len(doc) == 66, f"PDF page count 66 (got {len(doc)})")
    check("Hancocks" in text and "Mortons" in text, "PDF contains cover title")
    check("Madeleine" in text and "Sidney" in text and "Boyer" in text, "PDF contains core family names")
    check("Częstochowa" in text and "Goldie Jakubowitz Morton" in text and "Clara B. Steinbock" in text, "PDF contains the 25 Dec Goldstein/Ahnfeldt additions")
    for kw in ["John A. Hancock", "Thomas Tyley Hancock", "Riseberga", "Anna Anderson", "Charles Bromes Lipscombe",
               "S.S. Finland", "Mordka", "Windsor", "Yisrael bar Moshe Aharon", "Mordechai David",
               "Winifred Geraldine Lipscombe", "Sarah Ann Burgess"]:
        check(kw in text, "PDF contains follow-up text: " + kw)
    for kw in ["Hőgyész", "Goitein", "Friedenthal", "Jusztus Lajos", "entry no. 94", "entry no. 34",
               "Jusztus Móricz", "Guthmann Nina", "Rafael Friedenthal", "Róza Mandel", "Verona Goitein",
               "Hermann (Zvi Hirsch", "Ármin) Goitein", "Sarolta Teller", "Baruch Bendit Goitein",
               "Blanka", "Sarolta Deutsch", "Paula Fürst", "Erzsébet (Beila) Weiss", "Terezia",
               "Auschwitz", "Mauthausen", "Stutthof", "DEGOB", "2827 30th Avenue W", "frozen-foods",
               "Justus Solid Cedar Homes", "Spring Valley Montessori School", "28 February 1936",
               "Roberto Justus", "Cemitério Israelita do Butantã", "entry 94", "entry 34", "9 February 1913"]:
        check(kw in text, "PDF contains Justus follow-up text: " + kw)
    for kw in ["Fredi (Alfredo) Schönberger", "Eivor", "Belém", "Eugen Schonberger", "Hanna Berger",
               "Alfred Schonberger", "1809431", "Klara Koller", "Emeric", "Descoperă", "Segerstedt",
               "Sociedade Numismática", "Chevra Kadisha", "probable, not proved", "31 March 1920",
               "Eugene, Johanna", "1953", "1961", "3272994", "Novi Sad",
               "Camexim", "63.883.748/0001-08", "inapta"]:
        check(kw in text, "PDF contains Fredi follow-up text: " + kw)
    for kw in ["entry 141", "entry 385", "entry 431", "Hani Berger", "Magdolna", "Szacsvay",
               "Templomtér", "Wille", "17492892", "Sámuel", "Bleier", "Leitmann",
               "BH-F-00032-01509-00062", "no longer supported"]:
        check(kw in text, "PDF contains Europe pass-2 correction text: " + kw)
    check("their records are not this family's" not in text and "another Jenő Schönberger in Oradea" not in text
          and "must not be confused with a different Jenő" not in text,
          "PDF no longer carries the superseded two-Jenős separation statements")
    check("No record of Fredi has been found" not in text and "Fredi is family memory only" not in text
          and "Who were Madeleine's other two siblings" not in text,
          "PDF narrative no longer carries superseded Fredi statements")
    check("the marriage details remain a lead" not in text and "No parents for Charles or Sarah are known" not in text
          and "the origins of John Hancock and Clarabell Ahnsefeldt" not in text,
          "PDF narrative no longer carries superseded statements")
    check("George is linked to them by convergence" not in text and "No passenger manifest has been found" not in text
          and "a birth record would make it proof" not in text and "When did the Justus family land in New York" not in text,
          "PDF narrative no longer carries superseded Justus statements")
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
    check(inni == 228 and fam == 87, f"{fn}: {inni} individuals, {fam} families")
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
             "research/morton/followup_dec25.md", "research/morton/followup_findings.json",
             "research/justus/dossier.md", "research/justus/hungary_followup.md", "research/justus/hungary_followup_findings.json",
             "research/justus/america_followup.md", "research/justus/america_followup_findings.json",
             "research/schonberger/fredi_brazil_followup.md", "research/schonberger/fredi_brazil_followup_findings.json",
             "research/schonberger/fredi_europe_followup.md", "research/schonberger/fredi_europe_followup_findings.json",
             "research/schonberger/fredi_brazil_pass2.md", "research/schonberger/fredi_brazil_pass2_findings.json",
             "research/schonberger/fredi_europe_pass2.md", "research/schonberger/fredi_europe_pass2_findings.json",
             "research/story_chapters.json", "site/assets/docs/justus_1950_census_seattle_household.jpg"]:
    check(prefix + need in names, "zip contains " + need)
for _pass2_rel in ("research/schonberger/fredi_europe_pass2.md", "research/schonberger/fredi_europe_pass2_findings.json"):
    if os.path.exists(os.path.join(ROOT, _pass2_rel)):
        check(prefix + _pass2_rel in names, "zip contains present Europe pass-2 file " + _pass2_rel)
check(not any(n.startswith(prefix + "research/justus/evidence_") for n in names), "zip excludes bulky Justus evidence folders")
check(not any(n.startswith(prefix + "research/schonberger/evidence_") or n.startswith(prefix + "research/schonberger/search_log/") for n in names),
      "zip excludes bulky Schonberger evidence and search-log folders")
check(not any("reg_000" in n or "/evidence_fredi_europe_pass2/" in n for n in names),
      "zip excludes the huge Europe pass-2 register PDFs and evidence crops")
check(not any("/work/" in n or "/captures/" in n or "/__pycache__/" in n or "/node_modules/" in n for n in names),
      "zip excludes work/captures/caches/node_modules")
for newimg in ["site/assets/docs/john_a_hancock_death_certificate_1909.jpg",
               "site/assets/docs/john_hancock_kings_county_clipping_1909.jpg",
               "site/assets/docs/charles_bromes_lipscombe_death_certificate_1953.jpg",
               "site/assets/docs/sarah_ann_lipscombe_death_certificate_1945.jpg",
               "site/assets/docs/winifred_lipscombe_fix_marriage_1926.jpg",
               "site/assets/photos/israel_goldstein_gravestone.jpg",
               "site/assets/photos/hannah_goldstein_gravestone.jpg",
               "site/assets/photos/abraham_dora_jakubowitz_gravestone.jpg",
               "site/assets/docs/justus_1950_census_seattle_household.jpg",
               "site/assets/docs/justus_1950_census_seattle_full.jpg",
               "site/assets/docs/george_r_justus_obituary_1995.jpg",
               "site/assets/docs/justus_birth_1913_hogyesz_entry94.jpg",
               "site/assets/docs/justus_marriage_1912_hogyesz_entry34.jpg",
               "site/assets/docs/justus_birth_1918_pecs_entry124.jpg",
               "site/assets/docs/rafael_friedenthal_death_1913_kecskemet.jpg",
               "site/assets/docs/justus_ferenc_marriage_1940_budapest.jpg",
               "site/assets/docs/benedek_goitein_death_1921_budapest.jpg",
               "site/assets/docs/ancestry_rio_alfredo_schonberger_search_2026-12-25.jpg",
               "site/assets/docs/descopera_oradea_marriages_1913-1914_jeno_index.jpg",
               "site/assets/docs/descopera_oradea_births_1916-1918_gabriella_index.jpg",
               "site/assets/docs/apesp_delegacia_alfred_3273460_madeleine_2062279.png",
               "site/assets/docs/segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg",
               "site/assets/docs/camexim_cnpj_alfred_eivor_belem_2026-12-25.png",
               "site/assets/thumbs/apesp_delegacia_alfred_3273460_madeleine_2062279.jpg",
               "site/assets/thumbs/segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg",
               "site/assets/thumbs/camexim_cnpj_alfred_eivor_belem_2026-12-25.jpg",
               "site/assets/docs/schonberger_marriage_1914_entry141.jpg",
               "site/assets/docs/schonberger_gabriella_1918_entry385.jpg",
               "site/assets/docs/schonberger_magdolna_1916_entry431.jpg",
               "site/assets/thumbs/schonberger_marriage_1914_entry141.jpg",
               "site/assets/thumbs/schonberger_gabriella_1918_entry385.jpg",
               "site/assets/thumbs/schonberger_magdolna_1916_entry431.jpg"]:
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
            "morton/followup_dec25.md", "morton/followup_findings.json",
            "justus/hungary_followup.md", "justus/hungary_followup_findings.json",
            "justus/america_followup.md", "justus/america_followup_findings.json", "justus/facts.json",
            "schonberger/fredi_brazil_followup.md", "schonberger/fredi_brazil_followup_findings.json",
            "schonberger/fredi_europe_followup.md", "schonberger/fredi_europe_followup_findings.json",
            "schonberger/fredi_brazil_pass2.md", "schonberger/fredi_brazil_pass2_findings.json",
            "schonberger/fredi_europe_pass2.md", "schonberger/fredi_europe_pass2_findings.json"]:
    check(os.path.exists(os.path.join(research, rel)) and os.path.getsize(os.path.join(research, rel)) > 100,
          "research file present: " + rel)
# Justus follow-up files: correction note and corrections key present, evidence folders retained
hu_md = open(os.path.join(research, "justus", "hungary_followup.md"), encoding="utf-8").read()
check("Correction" in hu_md[:1200] and "entry no. 94" in hu_md[:1200] and "entry no. 34" in hu_md[:1200]
      and "1912" in hu_md[:1200], "hungary_followup.md carries the entry 94 / entry 34 correction note at the top")
hu_js = json.load(open(os.path.join(research, "justus", "hungary_followup_findings.json"), encoding="utf-8"))
am_js = json.load(open(os.path.join(research, "justus", "america_followup_findings.json"), encoding="utf-8"))
check("corrections" in hu_js and "94" in json.dumps(hu_js["corrections"]) and "corrections" not in json.dumps(am_js.get("corrections", {})),
      "hungary_followup_findings.json carries the corrections key")
check(len(hu_js.get("sources", [])) >= 40 and len(am_js.get("sources", [])) >= 20, "Justus findings JSON files retain their sources")
do_md = open(os.path.join(research, "justus", "dossier.md"), encoding="utf-8").read()
check("Superseded in part" in do_md[:900] and "hungary_followup.md" in do_md[:900] and "america_followup.md" in do_md[:900],
      "justus/dossier.md top note points to both follow-ups")
for ev in ("research/justus/evidence_america/HU_civil_birth_1913_Gyorgy_Jusztus_Hogyesz_entry94_full.jpg",
           "research/justus/evidence_america/HU_civil_marriage_1912_Lajos_Jusztus_Friderika_Friedenthal_Hogyesz_entry34_full.jpg",
           "research/justus/evidence_hungary/crops/1913_birth_Hogyesz_e45_dates.jpg"):
    check(os.path.exists(os.path.join(ROOT, ev)), "Justus underlying evidence preserved: " + ev.split("/")[-1])
# Fredi / Alfredo follow-up evidence, dossier note and JSON sources
br_js = json.load(open(os.path.join(research, "schonberger", "fredi_brazil_followup_findings.json"), encoding="utf-8"))
eu_js = json.load(open(os.path.join(research, "schonberger", "fredi_europe_followup_findings.json"), encoding="utf-8"))
check(len(br_js.get("sources", [])) >= 14 and len(eu_js.get("sources", [])) >= 12,
      "Fredi follow-up findings JSON files retain their sources")
br2_js = json.load(open(os.path.join(research, "schonberger", "fredi_brazil_pass2_findings.json"), encoding="utf-8"))
check(len(br2_js.get("sources", [])) >= 10 and "63.883.748/0001-08" in json.dumps(br2_js, ensure_ascii=False),
      "Fredi Brazil pass-2 findings JSON retains sources and the Camexim CNPJ")
sb_dos = open(os.path.join(research, "schonberger", "dossier.md"), encoding="utf-8").read()
check("Superseded in part" in sb_dos[:2200] and "fredi_brazil_followup.md" in sb_dos[:2200]
      and "fredi_europe_followup.md" in sb_dos[:2200] and "baseline text is kept unchanged" in sb_dos[:5200]
      and "fredi_brazil_pass2.md" in sb_dos[:2200] and "fredi_europe_pass2.md" in sb_dos[:2200]
      and "two Jenős" in sb_dos[:2200] and "Hani Berger" in sb_dos[:2200],
      "schonberger/dossier.md top note points to the Fredi follow-ups and the Europe pass-2 correction without deleting baseline")
if os.path.exists(os.path.join(research, "schonberger", "fredi_europe_pass2.md")):
    ep2 = open(os.path.join(research, "schonberger", "fredi_europe_pass2.md"), encoding="utf-8").read()
    check(len(ep2) > 500, "Europe pass-2 report present and non-empty")
    ep2js = os.path.join(research, "schonberger", "fredi_europe_pass2_findings.json")
    check(os.path.exists(ep2js) and os.path.getsize(ep2js) > 200, "Europe pass-2 findings JSON present")
for ev in ("research/schonberger/evidence_fredi_europe/ancestry_alfredo.png",
           "research/schonberger/evidence_fredi_europe/descopera_jeno_marriage.png",
           "research/schonberger/evidence_fredi_europe/descopera_gabriella.png",
           "research/schonberger/evidence_fredi_brazil/apesp_delegacia_Alfred_Schonberger_Eugen_Hanna_3273460.json",
           "research/schonberger/evidence_fredi_brazil/apesp_delegacia_Eivor_Schonberger_rows.json",
           "research/schonberger/evidence_fredi_brazil/segerstedt_live_ps01_275_redacted_2026-12-25.png",
           "research/schonberger/evidence_fredi_brazil/apesp_delegacia_render_alfred_3273460_madeleine_2062279_2026-12-25.png",
           "research/schonberger/evidence_fredi_brazil_pass2/camexim_cnpj_search_excerpts.txt",
           "research/schonberger/evidence_fredi_brazil_pass2/camexim_cnpj_render_alfred_eivor_2026-12-25.png",
           "research/schonberger/evidence_fredi_europe_pass2/page_readings_pass2.md",
           "research/schonberger/evidence_fredi_europe_pass2/marriage_entry141_crop_p005.png",
           "research/schonberger/evidence_fredi_europe_pass2/gabriella_entry385_full_p017.png",
           "research/schonberger/evidence_fredi_europe_pass2/magdolna_entry431_full_p034.png",
           "research/schonberger/evidence_fredi_europe_pass2/oradea_birth_books_online_status.tsv"):
    check(os.path.exists(os.path.join(ROOT, ev)), "Fredi underlying evidence preserved: " + ev.split("/")[-1])
# privacy: the three living children of Alfredo and Eivor are never named or dated
all_data_text = json.dumps(data, ensure_ascii=False)
for prohibited in ["Krister", "Curt Olof", "Suzanne Margareta", "Suzanne Schönberger", "1957-10-29", "29 October 1957"]:
    check(prohibited not in all_data_text, "archive data withholds Alfredo/Eivor child detail: " + prohibited)
check(all(not any(p.get("name", "").startswith(x) for x in ["Krister", "Curt", "Suzanne Margareta"]) for p in data["people"]),
      "Alfredo/Eivor's three living children are not added as people")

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
