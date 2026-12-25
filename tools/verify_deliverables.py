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

check(len(data["people"]) == 220 and len(data["sources"]) == 192 and len(data["artifacts"]) == 55
      and len(data["events"]) == 95 and len(data["places"]) == 26 and len(data["chapters"]) == 9,
      "canonical counts match README (220/192/55/95/26/9)")
check(all(f"X{i}" in S for i in range(39, 89)), "follow-up sources X39-X88 present (50 new sources)")
check(all(f"X{i}" in S for i in range(89, 132)), "Justus sources X89-X131 present (43 new sources)")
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
                 "György Jusztusz (1929–1945)"]:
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

# narrative must not carry the superseded statements
chap_text = "\n".join(p for c in data["chapters"] for p in c.get("paragraphs", []))
for stale in ["daughter of Carl Ahnfeldt and Anna Lindquist", "the marriage details remain a lead",
              "No parents for Charles or Sarah are known", "origins of John Hancock and Clarabell Ahnsefeldt",
              "when David arrived and naturalized", "exact date and place of David Morton’s marriage",
              "Who were John Hancock’s parents, where was he born, and when did he die",
              "Did Charles Lipscombe and Sarah Ann Burgess marry in England",
              "George is linked to them by convergence", "a birth record would make it proof",
              "No passenger manifest has been found", "the parents-of-Lajos conflict",
              "When did the Justus family land in New York", "the full name of Sarah Ann Burgess’s father, and the Holocaust victims remembered but not yet named"]:
    check(stale not in chap_text, "stale statement removed from chapters: " + stale[:55])
for chid, needle in [("ch1", "Riseberga"), ("ch1", "Thomas Tyley Hancock"), ("ch1", "Anna Anderson"),
                     ("ch2", "28 February 1936"), ("ch2", "family-supplied"),
                     ("ch3", "Blanka"), ("ch3", "Sarolta Deutsch"), ("ch3", "Paula Fürst"), ("ch3", "4,790"),
                     ("ch4", "entry no. 94"), ("ch4", "bérkocsis"), ("ch4", "Goitein Verona"), ("ch4", "3 November 1912"),
                     ("ch4", "20 September 1889"), ("ch4", "3 May 1889"), ("ch4", "28 February 1936"),
                     ("ch4", "2827 30th Avenue W"), ("ch4", "frozen-foods"), ("ch4", "Roberto Justus"), ("ch4", "probable"),
                     ("ch5", "S.S. Finland"), ("ch5", "Windsor"), ("ch5", "first cousins"),
                     ("ch7", "Mordechai David"), ("ch7", "284 souls"), ("ch7", "Kecskemét"), ("ch7", "Goitein"),
                     ("ch8", "unlinked leads"), ("ch8", "entry 94"), ("ch8", "entry 34"), ("ch8", "9 February 1913")]:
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
    check(len(doc) == 80, f"PDF page count 80 (got {len(doc)})")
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
    check(inni == 220 and fam == 84, f"{fn}: {inni} individuals, {fam} families")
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
             "research/story_chapters.json", "site/assets/docs/justus_1950_census_seattle_household.jpg"]:
    check(prefix + need in names, "zip contains " + need)
check(not any(n.startswith(prefix + "research/justus/evidence_") for n in names), "zip excludes bulky Justus evidence folders")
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
               "site/assets/docs/benedek_goitein_death_1921_budapest.jpg"]:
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
            "justus/america_followup.md", "justus/america_followup_findings.json", "justus/facts.json"]:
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
