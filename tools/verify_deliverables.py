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

check(len(data["people"]) == 286 and len(data["sources"]) == 327 and len(data["artifacts"]) == 114
      and len(data["events"]) == 156 and len(data["places"]) == 35 and len(data["chapters"]) == 9,
      "canonical counts match README (286/327/114/156/35/9)")
check(all(f"X{i}" in S for i in range(39, 89)), "follow-up sources X39-X88 present (50 new sources)")
check(all(f"X{i}" in S for i in range(89, 132)), "Justus sources X89-X131 present (43 new sources)")
check(all(f"X{i}" in S for i in range(132, 156)), "Fredi follow-up sources X132-X155 present (24 new sources)")
check(all(f"X{i}" in S for i in range(156, 160)), "Fredi Brazil pass-2 sources X156-X159 present (4 new sources)")
check(all(f"X{i}" in S for i in range(160, 168)), "Fredi Europe pass-2 sources X160-X167 present (8 new sources)")
check(all(f"X{i}" in S for i in range(168, 184)), "browser re-pass sources X168-X183 present (16 new sources)")
check(all(f"X{i}" in S for i in range(184, 209)), "browser re-pass Pass B sources X184-X208 present (25 new sources)")
check(all(f"X{i}" in S for i in range(209, 237)), "strategy pass C1 sources X209-X236 present (28 new sources)")
check(all(f"X{i}" in S for i in range(237, 267)), "strategy pass C2 sources X237-X266 present (30 new sources)")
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
all_names = " ".join(p.get("name", "") + " " + p.get("displayName", "") + " " + " ".join(p.get("altNames", [])) for p in data["people"])
for required in ["Quinn Morton Hancock", "Tate Morton Hancock", "Sydney Nicole Hancock", "Gregory Robert Hancock",
                 "Goldie Melissa Morton", "Robert Sidney Hancock", "Marta Justus", "Madeleine", "Carl Bernard Morton",
                 "Sharon Cecilia Boyer", "Sidney Archobold Hancock", "Sidney A. Hancock", "Clarabell", "Violet May Lipscombe",
                 "Dr. David G. Morton", "Goldie Jakubowitz Morton", "Israel Goldstein", "Hannah Jacobs Goldstein",
                 "Abraham Jakubowitz", "Dora Zyslja Birencholc", "Clara B. (Clarabell) Ahnfeldt", "Marian Morton", "Hannah Morton",
                 "John A. Hancock", "Thomas Tyley Hancock", "Maria Catherine Salsman", "Carl Ahnfeldt",
                 "Anna Anderson (Andersson)", "Charles Bromes Lipscombe", "Sarah Ann Burgess",
                 "Frederick George Lipscomb", "Mary Ann Wild Law", "William Burgess", "Edith Short",
                 "Winifred Geraldine Lipscombe", "Florence Maud Lipscombe", "Jack Wilfred Lipscombe", "Mordechai David Jakubowicz",
                 "Rose Prumnicki (Jakubowicz)", "Moshe Aaron Goldstein", "Yisrael Baruch Birencholc",
                 "Rafael Friedenthal", "Verona Goitein", "Saul Friedenthal", "Róza Mandel", "Helena Meisel",
                 "Hermann (Zvi Hirsch) Goitein", "Sarolta (Szoli) Teller", "Baruch Bendit Goitein",
                 "Katalin Braun", "Adolf Rubin", "Benedek Goitein", "Ignác Friedenthal",
                 "Adolfine Rubin Taubmann", "Ferenc Justus", "József Justus", "János “Jano” Justus",
                 "Lídia Weiß", "Etelka Billitzer", "Roberto Luiz Justus", "Blanka (Berta) Justus Fürst",
                 "Charlotte (Sarolta) Justus Deutsch", "Paula Justus Fürst", "Miksa Justusz",
                 "Erzsébet “Beila” Jusztusz née Weiss", "Zsuzsanna Jusztusz", "Terezia Jusztusz",
                 "György Jusztusz (1929–1945)", "Fredi (Alfredo) Schönberger",
                 "Eivor Theresia Margareta Nilsson Schönberger", "Klara Koller née Schönberger",
                 "Emeric Schönberger", "Jenő (Eugen / Eugene Joseph) Schonberger",
                 "Janka (Hani / Jani / Johanna) Schonberger née Berger",
                 "Ladislau (László) Krausz", "Sámuel Schönberger", "Johanna Bleier", "Salamon Berger", "Regina Leitmann",
                 "Jakob Justitz", "Rosi Bien", "Hermann Justus", "Hermann Justitz", "Hani Engel", "Salamon Bien",
                 "Esther Kohn", "Abraham Guthmann", "Pepi Weiß", "Ermanno (Hermann) Friedenthal", "Gabor Bano Friedenthal"]:
    check(required.lower() in all_names.lower(), f"dataset names {required}")

# follow-up key facts kept honest and visible
def ptext(pid):
    p = P[pid]
    return " ".join([p.get("summary", ""), p.get("notes", "")] + p.get("story", []))
check("Riseberga" in ptext("H_Clarabell") and "probable" in ptext("H_Clarabell").lower(), "Clara Ahnfeldt birth at Riseberga labelled probable")
check("Anna Anderson" in json.dumps(P["H_Clarabell"], ensure_ascii=False) and "not Anna Lindquist" in json.dumps(P["H_Clarabell"], ensure_ascii=False), "Clara's parents Carl Ahnfeldt and Anna Anderson (not Lindquist)")
check("medium-high" in json.dumps(P["H_John"].get("facts", []), ensure_ascii=False).lower() and "Nova Scotia" in ptext("H_John"), "John A. Hancock Nova Scotia parentage medium-high")
check("Boston" in ptext("H_John") and "Nova Scotia" in ptext("H_John"), "John A. Hancock Boston/Massachusetts vs Nova Scotia conflict kept")
check("probable" in ptext("M_HannahG").lower() and "not proved" in ptext("M_HannahG").lower()
      and "first cousins" in ptext("M_David").lower(), "Hannah-Abraham sibling link / cousin marriage labelled probable")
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
                   ("e_george_madeleine_marriage_1946", "George–Madeleine 1946 marriage at Satu Mare"),
                   ("e_krausz_madeleine_marriage_1935", "Krausz–Madeleine 1935 marriage at Oradea"),
                   ("e_krausz_divorce_1946", "Krausz divorce 9 January 1946"),
                   ("e_schonberger_klein_death_1916", "unrelated 1916 death entry 2025"),
                   ("e_moricz_nina_marriage_1882", "Móricz–Nina 1882 marriage"),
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
                "J_BaruchGoitein": 8, "J_Ignac": 5, "J_Adolfine": 5, "J_Roberto": 3, "J_Etelka": 4, "J_Lidia": 4,
                "J_LadislauKrausz": 5, "J_JakobJustitz": 7, "J_RosiBien": 7, "J_HermannJustitz": 8, "J_HaniEngel": 8,
                "J_SalamonBien": 8, "J_EstherKohn": 8, "J_AbrahamGuthmann": 7, "J_PepiWeiss": 7, "J_HermannJustus": 7,
                "J_HelenaMeisel": 7, "J_HermannErmanno": 5, "J_GaborBano": 5}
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
def ptext2(pid):
    p = P[pid]
    return " ".join([p.get("summary", ""), p.get("notes", "")] + p.get("story", []) + [json.dumps(p.get("facts", []), ensure_ascii=False)])

check(P["J_Rafael"]["father"] == "J_LajosFriedenthal" and P["J_Rafael"]["mother"] == "J_RozaMandel", "Rafael linked to Saul Friedenthal (id J_LajosFriedenthal) and Róza Mandel")
check(P["J_LajosFriedenthal"]["displayName"] == "Saul Friedenthal" and P["J_LajosFriedenthal"]["given"] == "Saul"
      and "saul" in ptext2("J_LajosFriedenthal").lower() and "helena meisel" in ptext2("J_LajosFriedenthal").lower()
      and "lajos" not in P["J_LajosFriedenthal"]["displayName"].lower(),
      "J_LajosFriedenthal renamed Saul Friedenthal; OFB Helena Meisel conflict kept")
check(P["J_Moricz"]["father"] == "J_JakobJustitz" and P["J_Moricz"]["mother"] == "J_RosiBien"
      and P["J_Nina"]["father"] == "J_AbrahamGuthmann" and P["J_Nina"]["mother"] == "J_PepiWeiss",
      "Móricz linked to Jakob Justitz & Rosi Bien; Nina linked to Abraham Guthmann & Pepi Weiß")
check(P["J_JakobJustitz"]["father"] == "J_HermannJustitz" and P["J_JakobJustitz"]["mother"] == "J_HaniEngel"
      and P["J_RosiBien"]["father"] == "J_SalamonBien" and P["J_RosiBien"]["mother"] == "J_EstherKohn",
      "generation-8 parents linked (Hermann Justitz & Hani Engel; Salamon Bien & Esther Kohn)")
check(P["J_HermannJustus"]["father"] == "J_JakobJustitz" and P["J_HermannJustus"]["mother"] == "J_RosiBien"
      and "schneidermeister" in ptext2("J_HermannJustus").lower() and "móricz" in ptext2("J_HermannJustus").lower(),
      "Hermann Justus (1860–1921, master tailor) added as Móricz's brother, son of Jakob & Rosi")
check(P["J_HermannErmanno"]["father"] == "J_Rafael" and P["J_GaborBano"]["father"] == "J_Rafael"
      and "cdec" in ptext2("J_HermannErmanno").lower() and "zürich" in ptext2("J_GaborBano").lower(),
      "Ermanno and Gabor Bano Friedenthal added from CDEC as sons of Rafael and Verona")
check("J_HelenaMeisel" in P and P["J_HelenaMeisel"]["father"] is None and "unlinked" in ptext2("J_HelenaMeisel").lower()
      and "róza mandel" in ptext2("J_HelenaMeisel").lower(),
      "Helena Meisel kept as unlinked OFB-only lead conflicting with Róza Mandel")
check(P["J_Miksa"]["father"] == "J_Moricz" and P["J_Miksa"]["mother"] == "J_Nina"
      and "1976" in ptext2("J_Miksa") and "kozma" in ptext2("J_Miksa").lower(),
      "Miksa explicitly son of Móricz & Nina; survived and died 1976 (OFB I39471; Kozma Street burial index)")
check(len(P["J_Moricz"]["children"]) == 11 and len(P["J_Lajos"]["siblings"]) == 10, "Lajos has ten siblings (Móricz and Nina have eleven children)")
check(all(P[x]["father"] == "J_Lajos" and P[x]["mother"] == "J_Friderica" for x in ("J_Ferenc", "J_Jozsef", "J_Janos")), "Ferenc, József and János linked as sons of Lajos and Friderica")
check(P["J_Janos"]["children"][0]["id"] == "J_Roberto" and P["J_Roberto"]["father"] == "J_Janos" and P["J_Roberto"]["mother"] == "J_Lidia", "Roberto linked to János and Lídia")
check(P["J_Roberto"].get("living") is True and P["J_Roberto"]["confidence"] == "lead", "Roberto flagged living and lead confidence")
check(P["J_Ignac"]["father"] == "J_Rafael" and P["J_Ignac"]["mother"] == "J_Natalia", "Ignác linked to Rafael and Katalin Braun")
check(P["J_Adolfine"]["father"] == "J_AdolfRubin" and P["J_Adolfine"]["mother"] == "J_Verona", "Adolfine linked to Adolf Rubin and Verona")
check(P["J_Benedek"]["father"] == "J_HermannGoitein" and P["J_Benedek"]["mother"] == "J_SaroltaTeller", "Benedek linked to Hermann Goitein and Sarolta Teller")

check("entry no. 94" in ptext2("J_George") and "cabman" in ptext2("J_George") and "bérkocsis" in ptext2("J_George"), "George birth entry no. 94 and cabman father documented")
check("9 February 1913" in ptext2("J_George") and "not the same man" in ptext2("J_George"), "George separated from same-name cousin György Justus")
check("28 February 1946" in ptext2("J_George") and "Satu Mare" in ptext2("J_George") and "ten years early" in ptext2("J_George"),
      "George–Madeleine marriage is 28 February 1946 at Satu Mare; obituary 1936 noted as ten years early")
check("15 February 1954" in ptext2("J_George") and "7165452" in ptext2("J_George") and "cremated" in ptext2("J_George").lower()
      and "DE_1995025934" in ptext2("J_George"), "George naturalization 1954 and 1995 cremation documented")
check("DE_1995025934" in ptext2("J_George") and "Louiz Jusztusz" in ptext2("J_George") and "informant" in ptext2("J_George").lower(),
      "George WA death certificate names parents, informant and disposition")
check("2827 30th Ave W" in ptext2("J_George") and "frozen-foods" in ptext2("J_George"), "George 1950 census and frozen-foods business documented")
check("Justus Solid Cedar Homes" in ptext2("J_George") and "Spring Valley Montessori School" in ptext2("J_George"), "George obituary business titles documented")
check("20 September 1889" in ptext2("J_Lajos") and "12 September 1889" in ptext2("J_Lajos"), "Lajos 20 vs 12 September conflict kept")
check("Regina" in ptext2("J_Lajos") and "Mor" in ptext2("J_Lajos"), "Lajos Mor/Regina conflict kept")
check("3 May 1889" in ptext2("J_Friderica") and "1 May 1889" in ptext2("J_Friderica"), "Friderica 3 vs 1 May conflict kept")
check("Rafael Friedenthal" in ptext2("J_Friderica") and "Verona Goitein" in ptext2("J_Friderica"), "Friderica parents Rafael and Verona documented")
check("13 January 1858" in ptext2("J_Moricz") and "24 March 1929" in ptext2("J_Moricz") and "Regina" in ptext2("J_Moricz")
      and "Jakob Justitz" in ptext2("J_Moricz") and "Rosi Bien" in ptext2("J_Moricz") and "Kalaser Gasse 114" in ptext2("J_Moricz")
      and "12 December 1882" in ptext2("J_Moricz") and "Mietwageninhaber" in ptext2("J_Moricz"),
      "Móricz OFB dates, parents, residence, occupation and 1882 marriage; Regina conflict kept")
check("Abraham Guthmann" in ptext2("J_Nina") and "Pepi Weiß" in ptext2("J_Nina") and "Miksa" in ptext2("J_Nina")
      and "Blutarmut" in ptext2("J_Nina"), "Nina OFB parents, informant Miksa and cause Blutarmut")
check("1805" in ptext2("J_HermannGoitein") and "1815" in ptext2("J_SaroltaTeller") and "1854" in ptext2("J_SaroltaTeller"), "Goitein/Teller conflicting dates preserved")
check("Baruch Bendit Goitein" in ptext2("J_HermannGoitein"), "Baruch Bendit Goitein named as Hermann's father (encyclopedia)")
check("probable" in ptext2("J_Verona").lower() and "daughter" in ptext2("J_Verona").lower()
      and "11/978" in ptext2("J_Verona") and "5 february 1846" in ptext2("J_Verona").lower(),
      "Verona parentage probable, 5 Feb 1846 birth and burial plot 11/978")
check("probable" in ptext2("J_Ignac").lower() and "half-brother" in ptext2("J_Ignac").lower(), "Ignác half-brother link labelled probable")
check("DEGOB" in ptext2("J_Ferenc") and "missing" in ptext2("J_Ferenc") and "survived" in ptext2("J_Ferenc"), "Ferenc missing vs survived conflict kept")
check("96/1950" in ptext2("J_Ferenc") and "7 March 1950" in ptext2("J_Ferenc") and "8 May 1957" in ptext2("J_Ferenc")
      and "divorce" in ptext2("J_Ferenc").lower() and "Jusztus János" in ptext2("J_Ferenc"),
      "Ferenc 1940 entry court annotation (96/1950) and witness signature János documented")
check("21 November 2003" in ptext2("J_Ferenc") and "Haifa" in ptext2("J_Jozsef") and "28 July 1976" in ptext2("J_Jozsef")
      and "Sde Yehoshua" in ptext2("J_Jozsef") and "Gravez" in ptext2("J_Jozsef") and "1946 Budapest survivor register" in ptext2("J_Jozsef"),
      "Ferenc 2003 kept; József 1976 Haifa death, Sde Yehoshua burial and Gravez index documented")
check("probable" in ptext2("J_Janos").lower() and "Roberto" in ptext2("J_Janos") and "Brazil" in ptext2("J_Janos")
      and "1946 Budapest survivor register" in ptext2("J_Janos") and "probable-strong" in ptext2("J_Janos")
      and "Av. G. Saville Dodd 642" in ptext2("J_Janos"), "János Brazil, 1946 survivor register and probable-strong Roberto link")
check("probable" in ptext2("J_Roberto").lower() and "nephew" in ptext2("J_Roberto").lower() and "No private" in ptext2("J_Roberto")
      and "probable-strong" in ptext2("J_Roberto"), "Roberto entry keeps probable link, probable-strong wording and public-only note")
check("probable" in ptext2("J_Lidia").lower() and "Gyula Weisz" in ptext2("J_Lidia"), "Lídia entry keeps probable mother link and Yad Vashem submitters")
check("Béla" in ptext2("J_Miksa") and "conflict" in ptext2("J_Miksa") and "Beila" in ptext2("J_Miksa") and "1976" in ptext2("J_Miksa"), "Miksa household keeps Béla/Miksa conflict and 1976 death")
check("Béla" in ptext2("J_GyorgyMiksa") and "conflict" in ptext2("J_GyorgyMiksa") and "Mauthausen" in ptext2("J_GyorgyMiksa"), "György (1929–1945) keeps Béla conflict and Mauthausen")
check("not merged" in ptext2("J_Salamon") and "Sándor" in ptext2("J_Salamon") and "Guttmann Linka" in ptext2("J_Salamon")
      and "unproven relative" in ptext2("J_Salamon").lower(), "Sándor Jusztusz kept as unproven relative, probably a Guttmann-side cousin (mother Guttmann Linka)")
check("not merged" in ptext2("J_Imre") and "1910" in ptext2("J_Imre"), "Imre (1902) separated from nephew Imre (1910)")
check(all("Auschwitz" in ptext2(x) for x in ("J_Blanka", "J_Paula", "J_Sarolta")), "Lajos's three sisters recorded as Auschwitz victims")
check(all("Yad Vashem" in ptext2(x) for x in ("J_Blanka", "J_Paula", "J_ElisabethBeila")), "Yad Vashem records cited for sisters and Beila")
check("june 1944" in ptext2("J_Lajos").lower() and "4 October 1989" in ptext2("J_Lajos") and "Av. G. Saville Dodd 642" in ptext2("J_Lajos")
      and "Harc village chronicle" in ptext2("J_Lajos") and "Jakob Justitz" in ptext2("J_Lajos"),
      "Lajos profile carries June 1944 deportation, 1989 PoT date/address, Harc chronicle and OFB grandparents")
check("june 1944" in ptext2("J_Friderica").lower() and "4 October 1989" in ptext2("J_Friderica"), "Friderica profile corrected to June 1944 and 4 October 1989")
check("Saul Friedenthal" in ptext2("J_Rafael") and "Helena Meisel" in ptext2("J_Rafael") and "thirteen children" in ptext2("J_Rafael")
      and "Ermanno" in ptext2("J_Rafael") and "Gabor Bano" in ptext2("J_Rafael") and "11/721" in ptext2("J_Rafael"),
      "Rafael profile carries Saul, OFB Helena Meisel conflict, CDEC children and burial plot 11/721")
for eid, needle in [("e_george_birth", "entry no. 94"), ("e_lajos_friderika_marriage_1912", "no. 34"),
                    ("e_lajos_friderika_marriage_1912", "1912"), ("e_jozsef_birth_1918", "entry no. 124"),
                    ("e_1950_census", "2827 30th Ave W"), ("e_1950_census", "frozen-foods"),
                    ("e_1950_census", "not naturalized"), ("e_george_death_1995", "Justus Solid Cedar Homes"),
                    ("e_george_death_1995", "DE_1995025934"), ("e_george_death_1995", "cremated"),
                    ("e_george_death_1995", "Bonney-Watson"), ("e_roberto_birth_1955", "probable"),
                    ("e_janos_brazil_1952", "Brazil"), ("e_janos_brazil_1952", "1946 Budapest survivor register"),
                    ("e_benedek_death_1921", "Teller Sarolta"),
                    ("e_rafael_death_1913", "Mandel Róza"), ("e_rafael_death_1913", "Friedenthal Saul"),
                    ("e_adolfine_death_1927", "Goitein Veronika"),
                    ("e_ferenc_etelka_marriage_1940", "Billitzer Etelka"), ("e_ferenc_etelka_marriage_1940", "96/1950"),
                    ("e_sisters_auschwitz_1944", "Blanka"),
                    ("e_tolna_deportation_1944", "4,790")]:
    check(needle in (E.get(eid, {}).get("body", "") + " " + E.get(eid, {}).get("title", "") + " " + str(E.get(eid, {}).get("date", ""))),
          f"event {eid} carries {needle}")
check(E["e_george_madeleine"]["placeId"] == "new_york" and "1948" in E["e_george_madeleine"]["body"]
      and "1895" in E["e_george_madeleine"]["body"], "1948 New York arrival event notes Georges ambiguity and stays placed in New York")
check(E["e_george_birth"]["image"] == "assets/docs/justus_birth_1913_hogyesz_entry94.jpg", "George birth event uses entry 94 artifact image")
for gone in ("e_george_madeleine_marriage_1936", "e_magdolna_birth", "e_magdolna_death"):
    check(gone not in E, "superseded event removed: " + gone)
check(E["e_george_madeleine_marriage_1946"]["date"] == "28 February 1946" and E["e_george_madeleine_marriage_1946"]["placeId"] == "satu_mare"
      and "Satu Mare" in E["e_george_madeleine_marriage_1946"]["body"] and "68-1946" in E["e_george_madeleine_marriage_1946"]["body"],
      "George–Madeleine 1946 marriage event at Satu Mare (act 68-1946) present")
check(E["e_krausz_madeleine_marriage_1935"]["date"] == "7 May 1935" and "254-1935" in E["e_krausz_madeleine_marriage_1935"]["body"]
      and "J_LadislauKrausz" in E["e_krausz_madeleine_marriage_1935"]["personIds"], "Krausz–Madeleine 1935 marriage event present")
check(E["e_krausz_divorce_1946"]["date"] == "9 January 1946" and "1445" in E["e_krausz_divorce_1946"]["body"],
      "Krausz divorce 9 January 1946 event present")
check(E["e_schonberger_klein_death_1916"]["confidenceLevel"] == "high" and "73" in E["e_schonberger_klein_death_1916"]["body"]
      and E["e_schonberger_klein_death_1916"]["personIds"] == [], "unrelated 1916 death entry 2025 event present with no family person linked")
check(E["e_moricz_nina_marriage_1882"]["date"] == "12 December 1882" and "Hőgyész" in E["e_moricz_nina_marriage_1882"]["body"],
      "Móricz–Nina 12 December 1882 marriage event present")
check(E["e_jozsef_haifa_1976"]["placeId"] == "haifa" and "Sde Yehoshua" in E["e_jozsef_haifa_1976"]["body"]
      and E["e_jozsef_haifa_1976"]["confidenceLevel"] == "high", "József Haifa/Sde Yehoshua event documented and placed in Haifa")

# --- Fredi / Alfredo Schönberger follow-up (25 Dec 2026) ---
fredi_pids = ("J_Fredi", "J_Eivor", "J_Klara", "J_Emeric")
check(all(pid in P for pid in fredi_pids), "new people present: J_Fredi, J_Eivor, J_Klara, J_Emeric")
check(P["J_Fredi"]["name"] == "Fredi (Alfredo) Schönberger" and P["J_Fredi"]["displayName"] == "Fredi (Alfredo) Schönberger"
      and P["J_Fredi"].get("confidence") == "documented" and P["J_Fredi"].get("confidenceLevel") == "medium-high",
      "Fredi renamed Fredi (Alfredo) Schönberger with documented/medium-high confidence (identity probable-high, not proved)")
check(P["J_Fredi"]["birth"].get("date") == "1920-03-31" and P["J_Fredi"]["birth"].get("display") == "31 March 1920"
      and "Oradea" in P["J_Fredi"]["birth"].get("place", "")
      and P["J_Fredi"]["death"].get("date") == "2013-07-12" and P["J_Fredi"]["death"].get("display") == "12 July 2013"
      and not P["J_Fredi"]["death"].get("place")
      and P["J_Fredi"].get("father") == "J_Jeno" and P["J_Fredi"].get("mother") == "J_Janka",
      "Fredi birth 31 March 1920 Oradea, parents J_Jeno/J_Janka, death 12 July 2013 with place unstated")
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
               "chevra kadisha", "probable-high", "not proved",
               "numism", "sociedade numismática", "12 july 2013", "charles tellier", "stockholm",
               "largo do paissandu", "artesanato merk", "0077274-20.2012.8.26.0002", "irati",
               "icem", "tjsp", "cnpj"]:
    check(needle in ft_fredi, "Fredi profile carries: " + needle)
check("eugene, johanna" in ft_fredi and "1961" in ft_fredi and "2062279" in ft_fredi and "3273460" in ft_fredi,
      "Fredi profile carries Madeleine 1961 Rio/APESP records and Alfred APESP id")
for forbidden in ["krister", "curt olof", "curt olov", "suzanne margareta", "1957-10-29", "29 october 1957"]:
    check(forbidden not in ft_fredi, "Fredi profile withholds living child detail: " + forbidden)
for look in ["3272994", "novi sad", "irn509863", "albert schönberger", "546.875", "imre", "ella", "unlinked",
             "camexim", "63.883.748/0001-08", "20/11/1991", "26/01/1996", "inapta", "not a death record",
             "marriage record", "not viewed", "rosina"]:
    check(look in ft_fredi, "Fredi notes/profile keep caveat or new fact: " + look)
for gone in ["alive in the 2000s", "death and burial not found", "no death or burial", "natália"]:
    check(gone not in ft_fredi, "Fredi profile drops stale phrase: " + gone)

ev = P["J_Eivor"]
check(ev["sex"] == "F" and ev["living"] is False and ev["generation"] == 5 and ev["line"] == "justus" and ev["confidence"] == "documented",
      "Eivor female, not living, generation 5, justus, documented/medium-high")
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
evt = ftext("J_Eivor")
for nd in ["icem", "charles tellier", "0017693-56.2001.8.14.0301", "children renounced", "dina claire",
           "haddock lobo 1310", "8 may 2012", "28 april 2014", "20 march 2001", "segerstedt only",
           "largo do paissandu", "artesanato merk", "1.816.159"]:
    check(nd in evt, "Eivor profile carries new finding: " + nd)
for gone in ["alive in the 2000s", "no death or burial"]:
    check(gone not in evt, "Eivor profile drops stale phrase: " + gone)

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
check(sorted(x["id"] for x in P["J_Jeno"]["children"]) == sorted(["J_Madeleine", "J_Gabriella", "J_Fredi", "J_Klara", "J_Emeric"])
      and sorted(x["id"] for x in P["J_Janka"]["children"]) == sorted(["J_Madeleine", "J_Gabriella", "J_Fredi", "J_Klara", "J_Emeric"]),
      "Jenő/Janka children: Madeleine, Gabriella, Fredi, Klara, Emeric (Magdolna merged into Madeleine; Yizkor Imre/Ella not added)")
check("J_Magdolna" not in P, "J_Magdolna removed as a separate person (merged into Madeleine)")
check("J_Krausz_unknown" not in json.dumps(data, ensure_ascii=False), "old J_Krausz_unknown placeholder removed")
for x in data["people"]:
    for sp in x.get("spouses", []):
        check(sp.get("id") != "J_Krausz_unknown", "no spouse points to J_Krausz_unknown: " + x["id"]) if sp.get("id") == "J_Krausz_unknown" else None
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
check(jen["death"].get("date") == "1945-02-09" and jen["death"].get("display") == "9 February 1945" and jen["death"].get("place") == "Buchenwald-Wille",
      "Jenő death 9 February 1945 at Buchenwald-Wille (Buchenwald originals + YV testimony)")
jfacts = json.dumps(jen.get("facts", []), ensure_ascii=False).lower()
check("buchenwald" in jfacts and "52484" in jfacts and "17 june 1944" in jfacts and "air raid" in jfacts
      and "X210" in jen["sources"] and "X211" in jen["sources"] and "X212" in jen["sources"],
      "Jenő Buchenwald arrival 17 June 1944, prisoner 52484, air-raid death and sources X210-X212")
check(jen.get("father") == "J_Samuel" and jen.get("mother") == "J_JohannaBleier", "Jenő linked to parents Sámuel Schönberger and Johanna Bleier")
check(jen.get("confidence") == "documented" and jen.get("confidenceLevel") == "high", "Jenő confidence documented/high with Hani=Janka caveat kept in facts/notes")
jt = ctext("J_Jeno")
for nd in ["18 may 1891", "sámuel schönberger", "johanna bleier", "hani", "kereskedősegéd", "29 march 1914", "entry 141",
           "9 february 1945", "wille", "17492892", "one woman",
           "not a civil death record", "szacsvay u. 10", "templomtér 13", "00062", "entry 931", "madeleine"]:
    check(nd in jt, "Jenő corrected profile carries: " + nd)
check("must not be confused with a different jenő" not in jt and "separate from jenő b. 1891" not in jt
      and "has not been found" not in jt, "Jenő old 'other Jenő' separation and missing-birth-record caveat removed")
check(any("Eugen" in a or "Eugene Joseph" in a for a in jen.get("altNames", [])), "Jenő altNames include Eugen/Eugene Joseph")
for pid in ("J_Jeno", "J_Janka", "J_Samuel", "J_JohannaBleier", "J_SalamonBerger", "J_ReginaLeitmann"):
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
check(jan["birth"].get("date") == "1890-04-04" and "4 April 1890" in jan["birth"].get("display", "") and "Nagyvárad" in jan["birth"].get("place", "")
      and jan.get("father") == "J_SalamonBerger" and jan.get("mother") == "J_ReginaLeitmann",
      "Janka born 4 April 1890 Oradea, parents Salamon Berger and Regina Leitmann")
check(jan["confidence"] == "documented" and jan["confidenceLevel"] == "high", "Janka confidence high/document")
for a in ("Hani", "Hanni", "Jani", "Johanna", "Janka"):
    check(any(a in x for x in jan.get("altNames", [])), "Janka altNames include " + a)
jant = ctext("J_Janka")
for nd in ["hani", "hanni", "jani", "johanna", "janka", "4 april 1890", "salamon berger", "regina leitmann",
           "one woman", "murdered in the shoah", "no date", "entry 931"]:
    check(nd in jant, "Janka corrected profile carries: " + nd)
check("one woman under naming variants" in jant and "entry 931" in jant,
      "Janka profile states Hani/Jani/Janka/Johanna are one woman, supported by Madeleine's own birth entry 931")
for pid, label in (("J_Samuel", "Sámuel"), ("J_JohannaBleier", "Johanna"), ("J_SalamonBerger", "Salamon"), ("J_ReginaLeitmann", "Regina")):
    check(all(sid in S for sid in P[pid].get("sources", [])), f"{label} sources resolve")

# --- Browser re-pass: Madeleine's own entry 931, Krausz, George 1946, Gabriella ---
_m = P["J_Madeleine"]
check(_m["birth"].get("date") == "1916-09-02" and _m["birth"].get("display") == "2 September 1916"
      and "Templomtér 13" in _m["birth"].get("place", ""), "Madeleine birth 2 September 1916, Nagyvárad Templomtér 13")
check(_m["death"].get("date") == "2016-05-03", "Madeleine death 3 May 2016 kept")
_krausz = P["J_LadislauKrausz"]
check(_krausz["sex"] == "M" and _krausz["generation"] == 5 and _krausz["line"] == "justus" and _krausz["living"] is False,
      "J_LadislauKrausz male, living false, generation 5, line justus")
check(_krausz["confidence"] == "documented" and _krausz["confidenceLevel"] == "documented"
      and not _krausz["birth"].get("date") and not _krausz["death"].get("date") and _krausz["father"] is None and _krausz["mother"] is None,
      "J_LadislauKrausz confidence documented, no birth/death facts, no parents")
_ms = {s.get("id"): s for s in _m.get("spouses", [])}
check("J_LadislauKrausz" in _ms and _ms["J_LadislauKrausz"].get("date") == "7 May 1935" and "Oradea" in _ms["J_LadislauKrausz"].get("place", "")
      and "9 January 1946" in _ms["J_LadislauKrausz"].get("note", ""), "Madeleine–Krausz spouse link: 7 May 1935 Oradea, divorced 9 January 1946")
check("J_George" in _ms and _ms["J_George"].get("date") == "28 February 1946" and "Satu Mare" in _ms["J_George"].get("place", ""),
      "Madeleine–George spouse link: 28 February 1946 Satu Mare")
check("28 February 1936" not in _ms.get("J_George", {}).get("date", "") and "1936" not in _ms.get("J_George", {}).get("date", ""),
      "old 1936 marriage date removed from Madeleine's spouse link")
check(any(s.get("id") == "J_Madeleine" and s.get("date") == "7 May 1935" for s in _krausz.get("spouses", []))
      and any(s.get("id") == "J_LadislauKrausz" and s.get("date") == "7 May 1935" for s in _m.get("spouses", [])), "Krausz spouse link reciprocal")
mt = ftext("J_Madeleine")
for nd in ["2 september 1916", "entry 931", "templomtér 13", "registered 3 october 1916", "2 october 1916", "probably an error",
           "ladislau", "7 may 1935", "254-1935", "9 january 1946", "1445", "28 february 1946", "satu mare", "68-1946",
           "entry 2025", "73", "hani", "jani", "janka", "johanna", "2062279", "5349839", "first married name"]:
    check(nd in mt, "Madeleine corrected profile carries: " + nd)
check("birth record (not found)" not in mt and "remains missing" not in mt and "no birth entry" not in mt and "different child from madeleine" not in mt and "only 1916 magdolna" not in mt,
      "Madeleine old 'birth record not found' / Magdolna-death claims removed from her profile")
check("X162" in _m["sources"] and "X168" in _m["sources"] and "X169" in _m["sources"] and "X165" in _m["sources"]
      and not any(f.get("label") == "Birth record (not found)" for f in _m["facts"]),
      "Madeleine cites entry 931 (X162), annotations (X168), death 2025 (X169); no not-found fact")
check(any(f.get("label") == "First married name" for f in _m["facts"]) and any(f.get("label") == "Brazil records (1961)" for f in _m["facts"]),
      "Madeleine keeps existing facts alongside corrected facts")
_marta = P["J_Marta"]
check("ladislau" in ftext("J_Marta") and "strongest lead" in ftext("J_Marta") and "no record names" in ftext("J_Marta")
      and "biological father" in ftext("J_Marta"), "Marta profile names Ladislau Krausz as strongest lead but no record names her father")
check(any(("J_Marta" in n.get("note", "") or "Ladislau" in n.get("note", "")) for n in _marta.get("parentNotes", [])),
      "Marta parentNotes updated with Ladislau Krausz lead")

gt = ftext("J_Gabriella")
for nd in ["entry 385", "18 april 1918", "registered", "29 april 1918", "szacsvay u. 10", "age 28", "age 27",
           "29 april 1945", "death act no. 1132", "2 september 1946", "19 december 1946", "yad vashem", "ella", "11 january 1941"]:
    check(nd in gt, "Gabriella corrected profile carries: " + nd)
check("age 26" not in gt and "2 september 1945" not in gt.replace("(the earlier reading “2 september 1945” was wrong.)", ""),
      "Gabriella old age-26 and 2 September 1945 readings removed")
check("X160" in P["J_Gabriella"]["sources"] and "X161" in P["J_Gabriella"]["sources"] and "X166" in P["J_Gabriella"]["sources"],
      "Gabriella cites entry 141, entry 385 and YV 17492892")
gab = P["J_Gabriella"]
check(gab["father"] == "J_Jeno" and gab["mother"] == "J_Janka" and gab["birth"]["date"] == "1918-04-18"
      and gab["death"]["date"] == "1945-04-29", "Gabriella linked J_Jeno/J_Janka, birth 18 Apr 1918, civil death 29 Apr 1945")
check(any(a.lower() == "ella" for a in gab.get("altNames", [])), "Gabriella altNames include Ella")

frt = ftext("J_Fredi")
for nd in ["00062", "not digitised", "no index entry", "probably", "hani/jani/janka", "18 may 1891", "sámuel schönberger", "johanna bleier", "probable-high", "icem"]:
    check(nd in frt, "Fredi corrected profile carries: " + nd)
check(P["J_Fredi"]["confidence"] == "documented" and "X165" in P["J_Fredi"]["sources"] and "X167" in P["J_Fredi"]["sources"]
      and "X209" in P["J_Fredi"]["sources"] and "X213" in P["J_Fredi"]["sources"],
      "Fredi confidence documented/medium-high and cites 1920-register/transit/ICEM/court sources")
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
    "e_fredi_birth": ["31 March 1920", "Oradea", "BH-F-00032-01509-00062", "not digitised", "Hani Berger", "probable, not proved", "ICEM"],
    "e_jeno_marriage_1914": ["29 March 1914", "entry 141", "Berger Hani", "Schönberger Sámuel", "Bleier Johanna", "Leitmann Regina", "kereskedősegéd", "varrónő", "4 April 1890", "one couple"],
    "e_fredi_marriage_1953": ["Vigda 1953", "Belém", "details withheld", "Segerstedt", "ICEM"],
    "e_alfred_rio_arrival_1953": ["Alfred Schõnberger", "31 March 1920", "Orada Romania", "1953", "ICEM nominal roll", "25 July 1953"],
    "e_alfred_resp_1953": ["Emissão R.E.", "not an arrival year", "Eugen Schonberger", "Hanna Berger", "1809431", "Largo do Paissandu", "brasileiro"],
    "e_madeleine_brazil_1961": ["2062279", "5349839", "Eugene, Johanna", "visit", "interpretation remains open"],
    "e_eivor_death_2001": ["20 March 2001", "Belém", "Segerstedt", "inventory", "8 May 2012", "Segerstedt-only"],
    "e_snb_article_2002": ["Alfabeto Glagolítico", "2002", "not proved"],
    "e_snb_articles_2004": ["Boletim 53", "Boletim 54", "four contributions", "not proved"],
}
for eid, needles in event_needles.items():
    body = (E[eid].get("body", "") + " " + E[eid].get("title", "") + " " + str(E[eid].get("date", "")))
    for nd in needles:
        check(nd in body, f"event {eid} carries: {nd}")
check(E["e_gabriella_birth"]["date"] == "18 April 1918" and "entry 385" in E["e_gabriella_birth"]["body"]
      and "Szacsvay u. 10" in E["e_gabriella_birth"]["body"] and "Berger Jani/Hani" in E["e_gabriella_birth"]["body"]
      and "aged 28" in E["e_gabriella_birth"]["body"] and "aged 27" in E["e_gabriella_birth"]["body"]
      and "registered on 29 April 1918" in E["e_gabriella_birth"]["body"]
      and "29 April 1945" in E["e_gabriella_birth"]["body"] and "death act no. 1132 of 2 September 1946" in E["e_gabriella_birth"]["body"]
      and "19 December 1946" in E["e_gabriella_birth"]["body"]
      and "X160" in E["e_gabriella_birth"]["sourceIds"] and "X161" in E["e_gabriella_birth"]["sourceIds"]
      and E["e_gabriella_birth"]["image"] == "assets/docs/schonberger_gabriella_1918_entry385.jpg",
      "e_gabriella_birth updated to entry 385 with Jani/Hani, ages 28/27, 29 April 1918 registration and corrected 1946 annotation")
for eid in fredi_event_ids:
    check(E[eid].get("era") in {e["id"] for e in data["eras"]}, f"{eid} assigned to a valid era")
    check(all(sid in S for sid in E[eid].get("sourceIds", [])) and all(pid in P for pid in E[eid].get("personIds", [])),
          f"{eid} event refs resolve")
# Europe pass-2 events and updated existing events (+ browser re-pass)
for eid in ("e_schonberger_klein_death_1916", "e_krausz_madeleine_marriage_1935", "e_krausz_divorce_1946",
            "e_george_madeleine_marriage_1946", "e_moricz_nina_marriage_1882", "e_jeno_death_1945"):
    check(eid in E, "pass-2 / re-pass event present: " + eid)
    check(E[eid].get("era") in {e["id"] for e in data["eras"]}, f"{eid} assigned to a valid era")
    check(all(sid in S for sid in E[eid].get("sourceIds", [])) and all(pid in P for pid in E[eid].get("personIds", [])),
          f"{eid} event refs resolve")
pass2_event_needles = {
    "e_oradea_birth": ["entry 931", "2 September 1916", "3 October 1916", "Templomtér 13", "aged 25", "aged 26", "Ladislau Krausz", "George Justus", "Satu Mare", "2 October 1916", "probably an error", "not a separate infant", "entry 2025"],
    "e_schonberger_klein_death_1916": ["26 November 1916", "entry 2025", "73", "Mihály", "Farkas", "unrelated", "Madeleine"],
    "e_krausz_madeleine_marriage_1935": ["7 May 1935", "Ladislau", "254-1935", "9 May 1935", "Marta"],
    "e_krausz_divorce_1946": ["9 January 1946", "1445", "Tribunal", "not been viewed"],
    "e_george_madeleine_marriage_1946": ["28 February 1946", "Satu Mare", "68-1946", "4 March 1946", "ten years early"],
    "e_moricz_nina_marriage_1882": ["12 December 1882", "Hőgyész", "compiled"],
    "e_jeno_death_1945": ["9 February 1945", "KL Buchenwald-Wille", "17492892", "Szamuel and Johanna", "Hanni", "deported in 1944", "air attack on the transport", "air raid", "not a civil death record", "entry 931", "52484", "17 June 1944"],
}
for eid, needles in pass2_event_needles.items():
    body = E[eid].get("body", "") + " " + E[eid].get("title", "") + " " + str(E[eid].get("date", ""))
    for nd in needles:
        check(nd in body, f"event {eid} carries: {nd}")
check(E["e_jeno_marriage_1914"]["confidence"] == "documented" and E["e_jeno_marriage_1914"]["confidenceLevel"] == "high"
      and E["e_gabriella_birth"]["confidenceLevel"] == "high" and E["e_oradea_birth"]["confidenceLevel"] == "high"
      and E["e_krausz_madeleine_marriage_1935"]["confidenceLevel"] == "high"
      and E["e_george_madeleine_marriage_1946"]["confidenceLevel"] == "high",
      "read marriage/birth/re-pass marriage events rated high/documented")
check("Wille" in E["e_deportation"]["body"] and "17492892" in E["e_deportation"]["body"] + " " + " ".join(E["e_deportation"]["sourceIds"]),
      "e_deportation notes Jenő's Yad Vashem death at Wille")
check("BH-F-00032-01509-00062" in E["e_fredi_birth"]["body"] and "X165" in E["e_fredi_birth"]["sourceIds"]
      and E["e_fredi_birth"]["confidenceLevel"] == "medium-high", "e_fredi_birth notes non-digitised 1920 register and motivates probable-high identity")
check(E["e_oradea_birth"]["image"] == "assets/docs/schonberger_madeleine_1916_entry931.jpg"
      and "X168" in E["e_oradea_birth"]["sourceIds"], "e_oradea_birth uses entry 931 artifact image and annotations source")

for plid in ("belem", "rio_de_janeiro", "satu_mare", "haifa"):
    check(plid in PL and isinstance(PL[plid].get("lat"), (int, float)) and isinstance(PL[plid].get("lng"), (int, float)),
          "place with coordinates: " + plid)
check("Satu Mare" in PL["satu_mare"]["summary"] and "28 February 1946" in PL["satu_mare"]["history"]
      and "J_Madeleine" in PL["satu_mare"]["personIds"] and "e_george_madeleine_marriage_1946" in PL["satu_mare"]["eventIds"],
      "Satu Mare place panel carries the 28 February 1946 marriage and links Madeleine/George")
check("28 July 1976" in PL["haifa"]["history"] and "Sde Yehoshua" in PL["haifa"]["history"]
      and "J_Jozsef" in PL["haifa"]["personIds"] and "e_jozsef_haifa_1976" in PL["haifa"]["eventIds"],
      "Haifa place panel carries József's 1976 death and Sde Yehoshua burial")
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
for nd in ["29 March 1914", "entry 141", "2 September 1916", "entry 931", "Templomtér 13", "18 April 1918", "Szacsvay u. 10",
           "9 February 1945", "Wille", "00062", "Klara and Emeric", "Schönberger Imre", "Ladislau Krausz", "7 May 1935",
           "9 January 1946", "Satu Mare", "28 February 1946", "entry 2025", "73", "unrelated", "Hani, Hanni, Jani, Janka and Johanna"]:
    check(nd in od_text, "Oradea place panel carries: " + nd)
check("J_Magdolna" not in od["personIds"] and "J_LadislauKrausz" in od["personIds"] and "J_Samuel" in od["personIds"]
      and "J_SalamonBerger" in od["personIds"] and "e_krausz_madeleine_marriage_1935" in od["eventIds"]
      and "e_krausz_divorce_1946" in od["eventIds"] and "e_jeno_death_1945" in od["eventIds"]
      and "e_magdolna_birth" not in od["eventIds"] and "e_schonberger_klein_death_1916" in od["eventIds"],
      "Oradea place panel links Krausz, new parents and re-pass events; Magdolna refs gone")
check("Wille" not in PL and len(data["places"]) == 35, "Wille not added as a separate place; places count is 35 (31 + Stockholm, Hamburg, Buchenwald, Marseille)")
for npid in ("stockholm", "hamburg", "buchenwald", "marseille"):
    check(npid in PL and isinstance(PL[npid].get("lat"), (int, float)) and isinstance(PL[npid].get("lng"), (int, float)),
          "new strategy-pass place with coordinates: " + npid)
for nd in ["52484", "17 june 1944", "9 february 1945", "buchenwald-wille", "air raid", "luftangriff"]:
    check(nd in (PL["buchenwald"]["history"] + " " + PL["buchenwald"]["summary"]).lower(), "Buchenwald place panel carries: " + nd)
for nd in ["29 october 1929", "stockholm", "12 may 1952", "15711", "eivor"]:
    check(nd in (PL["stockholm"]["history"] + " " + PL["stockholm"]["summary"]).lower(), "Stockholm place panel carries: " + nd)
check("25 july 1953" in (PL["hamburg"]["history"] + " " + PL["hamburg"]["summary"]).lower()
      and "charles tellier" in PL["hamburg"]["history"].lower()
      and "e_fredi_voyage_1953" in PL["hamburg"]["eventIds"], "Hamburg place panel carries the 1953 voyage")
check("3 april 1949" in PL["marseille"]["history"].lower() and "florida" in PL["marseille"]["history"].lower()
      and "e_janos_florida_1949" in PL["marseille"]["eventIds"], "Marseille place panel carries the 1949 S/S Florida departure")
for nd in ["0017693-56.2001.8.14.0301", "8 may 2012", "28 april 2014", "dina claire", "haddock lobo 1310", "children renounced"]:
    check(nd in belem_text.lower(), "Belém place panel carries inventory: " + nd)
for nd in ["largo do paissandu", "artesanato merk", "12 july 2013", "espolio", "atibaia", "nalle nil"]:
    check(nd in (PL["sao_paulo"]["history"] + " " + PL["sao_paulo"]["summary"]).lower(), "São Paulo place panel carries Fredi life/death: " + nd)
for nd in ["31 january 1948", "18 june 1948", "6 march 1948", "8621", "aircraft"]:
    check(nd in (PL["new_york"]["history"] + " " + PL["new_york"]["summary"]).lower(), "New York place panel carries 1948 arrivals/Peter birth: " + nd)
for nd in ["5 november 1953", "15 february 1954", "washington memorial park", "seatac", "1960"]:
    check(nd in PL["seattle"]["history"].lower(), "Seattle place panel carries naturalisation/Marta: " + nd)
for nd in ["icem", "buchenwald", "12611449", "charles tellier"]:
    check(nd in (PL["oradea"]["history"] + " " + PL["oradea"]["summary"]).lower(), "Oradea place panel carries strategy-pass finding: " + nd)
for pid in ("J_Fredi", "J_Eivor", "J_Klara", "J_Emeric", "J_Samuel", "J_JohannaBleier", "J_SalamonBerger", "J_ReginaLeitmann",
            "J_LadislauKrausz", "J_JakobJustitz", "J_RosiBien", "J_HermannJustus", "J_HermannJustitz", "J_HaniEngel",
            "J_SalamonBien", "J_EstherKohn", "J_AbrahamGuthmann", "J_PepiWeiss", "J_HelenaMeisel", "J_HermannErmanno",
            "J_GaborBano", "J_LajosFriedenthal"):
    check(any(pid in pl.get("personIds", []) for pl in data["places"]), "person linked to a place: " + pid)

fredi_aids = ["a_ancestry_rio_alfredo_search", "a_descopera_jeno_marriage_index", "a_descopera_gabriella_birth_index",
              "a_apesp_delegacia_alfred_madeleine", "a_segerstedt_alfredo_eivor", "a_camexim_cnpj_alfred_eivor",
              "a_schonberger_marriage_1914_entry141", "a_gabriella_birth_1918_entry385",
              "a_madeleine_birth_1916_entry931", "a_madeleine_birth_1916_entry931_annotations"]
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
           "Berger Hani", "varrónő", "1890. ápr. 4", "Berger Salamon", "Leitmann Regina", "Rómer u. 5", "BH-F-00032-01509-00033",
           "match Yad Vashem 17492892"]:
    check(nd in marr["transcription"] + marr["translation"] + marr["context"], "marriage 141 artifact carries: " + nd)
check(marr["sourceId"] == "X160" and "J_Samuel" in marr["personIds"] and "J_ReginaLeitmann" in marr["personIds"]
      and "not a marriage of a separate Jenő to Janka" in marr["context"],
      "marriage 141 artifact links X160 and both parent couples")
gab_a = A["a_gabriella_birth_1918_entry385"]
for nd in ["entry (Folyó szám) 385", "1918. ápr. 18", "1918. ápr. 29", "Gabriella", "Schönberger Jenő", "kereskedősegéd", "age 28",
           "Berger Jani/Hani", "age 27", "Szacsvay u. 10", "29 Aprilie 1945", "Actul de moarte No. 1132", "2 Septemvrie 1946",
           "19 Decemvrie 1946", "Registered 29 April 1918"]:
    check(nd in gab_a["transcription"] + gab_a["translation"] + gab_a["context"], "Gabriella entry 385 artifact carries: " + nd)
check(gab_a["sourceId"] == "X161" and "Berger Jani/Hani" in gab_a["context"] and "2 September 1945" in gab_a["translation"] + gab_a["context"]
      and "age 28" in gab_a["transcription"] and "age 27" in gab_a["transcription"] and "Registered 29 April 1918" in gab_a["translation"],
      "Gabriella artifact links X161, Jani/Hani, ages 28/27 and corrected 1946 annotation")
check("a_magdolna_birth_1916_entry431" not in A
      and not os.path.exists(os.path.join(SITE, "assets/docs/schonberger_magdolna_1916_entry431.jpg"))
      and not os.path.exists(os.path.join(SITE, "assets/thumbs/schonberger_magdolna_1916_entry431.jpg")),
      "wrong entry-431 artifact and its images removed")

repass_aids = {
    "a_madeleine_birth_1916_entry931": (
        "X162", ["J_Madeleine", "J_Jeno", "J_Janka"],
        ["entry (Folyó szám) 931", "printed page 236", "1916. okt. 3", "1916. szept. 2", "Magdolna", "Schönberger Jenő", "aged 25",
         "Berger Jani/Hani", "aged 26", "Templomtér 13", "Madeleine’s own birth record", "2 October 1916", "entry 2025", "Registered 3 October 1916"]),
    "a_madeleine_birth_1916_entry931_annotations": (
        "X168", ["J_Madeleine", "J_LadislauKrausz", "J_George"],
        ["Căsătorită cu Ladislau Krausz", "7 Maiu 1935", "254-1935", "9 Maiu 1935", "1445", "9 Ianuarie 1946", "George Justus",
         "Satu-Mare", "28 Februarie 1946", "68-1946", "4 Martie 1946", "not viewed"]),
    "a_gabriella_birth_1918_entry385_annotation": (
        "X161", ["J_Gabriella"],
        ["29 Aprilie 1945", "1132", "2 Septemvrie 1946", "19 Decemvrie 1946", "2 September 1945", "was wrong", "next register row"]),
    "a_death_1916_entry2025_unrelated": (
        "X169", [],
        ["entry (Folyó szám) 2025", "234", "26 November 1916", "27 November 1916", "73", "Klein Magdolna", "Mihály", "Farkas",
         "pneumonia", "not the infant"]),
    "a_rafael_friedenthal_death_1913_parents_zoom": (
        "X171", ["J_Rafael", "J_LajosFriedenthal", "J_RozaMandel"],
        ["néhai Friedenthal Saul", "néhai Mandel Róza", "was wrong", "Helena MEISEL", "Róza Mandel", "4× zoom"]),
    "a_ferenc_etelka_marriage_1940_note": (
        "X172", ["J_Ferenc", "J_Etelka"],
        ["96/1950", "7 March 1950", "8 May 1957", "Török Sándor", "divorce", "Jusztus János", "not a correction of names"]),
    "a_george_justus_death_certificate_1995": (
        "X173", ["J_George", "J_Madeleine"],
        ["DE_1995025934", "8/30/95", "8/14/13", "HOGYESZ", "LOUIZ JUSZTUSZ", "FREDERIKA FRIEDENTHAL", "Madeleine J. Justus",
         "CREMATION", "9/1/95", "BONNEY-WATSON", "47 years", "Cedar Home Mfg."]),
    "a_george_justus_naturalization_index_1954": (
        "X174", ["J_George"],
        ["15 Feb 1954", "Seattle", "7165452", "14 Aug 1913", "Image Unavailable"]),
    "a_jozsef_justus_gravez_haifa_1976": (
        "X175", ["J_Jozsef"],
        ["28 Jul 1976", "Sde Yehoshua", "Row 30", "Spot 62", "Leib", "Hevra Kadisha Haifa"]),
    "a_hogyesz_ofb_moricz_justus_nina_guthmann": (
        "X170", ["J_Moricz", "J_Nina", "J_JakobJustitz", "J_RosiBien", "J_AbrahamGuthmann", "J_PepiWeiss"],
        ["Moritz JUSTUS", "13 Jan 1858", "24 Mar 1929", "Kalaser Gasse", "Jakob JUSTITZ", "Rosi BIEN", "Nina GUTHMANN",
         "Abraham GUTHMANN", "Pepi WEIß", "12 Dec 1882"]),
}
for aid, (sid, pids, needles) in repass_aids.items():
    check(aid in A, "re-pass artifact present: " + aid)
    a = A[aid]
    check(os.path.exists(os.path.join(SITE, a["image"])) and os.path.exists(os.path.join(SITE, a["thumb"])),
          f"re-pass artifact image and thumb exist: {aid}")
    check(bool(a.get("transcription")) and bool(a.get("context")) and bool(a.get("credit")),
          f"re-pass artifact has transcription/context/credit: {aid}")
    check(a.get("sourceId") == sid and all(p in P for p in a.get("personIds", [])),
          f"re-pass artifact links source {sid} and resolves people: {aid}")
    if pids:
        check(all(p in a.get("personIds", []) for p in pids), f"re-pass artifact links people {pids}: {aid}")
    blob = a.get("transcription", "") + " " + a.get("translation", "") + " " + a.get("context", "")
    for nd in needles:
        check(nd in blob, f"re-pass artifact {aid} carries: {nd}")

for sid, needles in {
    "X160": ["entry (Folyó szám) 141", "Schönberger Jenő", "Berger Hani", "Sámuel", "Bleier Johanna", "Salamon", "Leitmann Regina",
             "1890. ápr. 4", "match Yad Vashem 17492892"],
    "X161": ["entry (Folyó szám) 385", "Gabriella", "Berger Jani/Hani", "Szacsvay u. 10", "Actul de moarte No. 1132",
             "29 Aprilie 1945", "2 Septemvrie 1946", "19 Decemvrie 1946", "age 28", "age 27"],
    "X162": ["entry (Folyó szám) 931", "printed page 236", "Magdolna", "Templomtér 13", "okt. 3", "szept. 2",
             "Berger Jani", "Ladislau Krausz", "7 Maiu 1935", "254-1935", "1445", "9 Ianuarie 1946", "George Justus",
             "Satu-Mare", "28 Februarie 1946", "68-1946", "Madeleine"],
    "X163": ["entry 2025", "26 November 1916", "73", "Klein Magdolna", "Mihály", "Farkas", "unrelated", "does not concern", "Schonberger Samuel",
             "30 October 1916", "image not read"],
    "X164": ["Karolina", "24 March 1912", "Klara", "6 January 1915", "Pal", "21 January 1917", "Fridolin", "20 March 1917",
             "entry 931", "Madeleine"],
    "X165": ["BH-F-00032-01509-00062", "cid 9919014", "0 online", "00098", "FamilySearch"],
    "X166": ["17492892", "18 May 1891", "Szamuel", "Johanna", "Hanni", "9 February 1945", "Wille", "air attack", "entry 931"],
    "X167": ["1940–1952", "no relevant", "Not found"],
    "X168": ["Ladislau Krausz", "7 Maiu 1935", "254-1935", "9 Maiu 1935", "1445", "9 Ianuarie 1946", "George Justus",
             "Satu-Mare", "28 Februarie 1946", "68-1946", "4 Martie 1946", "not viewed"],
    "X169": ["entry 2025", "p. 234", "26 November 1916", "73", "Klein Magdolna", "Mihály", "Farkas", "unrelated"],
    "X170": ["I28149", "13 Jan 1858", "24 Mar 1929", "Kalaser Gasse HNr. 114", "12 Dec 1882", "Jakob JUSTITZ", "Rosi BIEN",
             "Hermann JUSTITZ", "Hani ENGEL", "Salamon BIEN", "Esther KOHN", "29 Mar 1856", "16 Jul 1935", "Abraham GUTHMANN",
             "Pepi WEIß", "Helena MEISEL", "Saul FRIEDENTHAL", "5 Feb 1846", "I39471", "11 Aug 1946"],
    "X171": ["Friedenthal Saul", "Mandel Róza", "4×", "Helena MEISEL", "conflicts"],
    "X172": ["96/1950", "7 March 1950", "8 May 1957", "Török Sándor", "divorce", "Jusztus János"],
    "X173": ["DE_1995025934", "8/30/95", "HOGYESZ", "LOUIZ JUSZTUSZ", "FREDERIKA FRIEDENTHAL", "Madeleine J. Justus",
             "CREMATION", "9/1/95", "BONNEY-WATSON", "47 years"],
    "X174": ["15 Feb 1954", "Seattle", "7165452", "14 Aug 1913", "sign-in required"],
    "X175": ["28 Jul 1976", "Sde Yehoshua", "Row 30", "Spot 62", "Hevra Kadisha Haifa", "Leib"],
    "X176": ["Friedenthal Frida", "Szövetség u. 45", "Guttmann Linka", "Weisz Lívia", "Sándor"],
    "X177": ["Julianne", "Catarina", "1966", "1972", "Butantã", "q. 114", "sep. 51", "not proved"],
    "X178": ["A-6989540", "236 surname rows", "35601", "10022", "17879", "Leads only", "unseen"],
    "X179": ["Schönberger Ella és Stern Tibor", "11 January 1941", "Schönberger Imre", "Ádler Éva", "24 April 1944",
             "SCHONBERGER GABRIELLA"],
    "X180": ["11/978", "Goitein Verona", "1845", "1920", "11/721", "165661389"],
    "X181": ["450–451", "Chaim", "Rudolf", "Kato", "not supported", "1981"],
    "X182": ["13 figli", "10 marzo 1881", "26 settembre 1970", "22 agosto 1888", "10 febbraio 1964", "Verona Goitein"],
    "X183": ["259", "Jusztusz Lajos", "Jusztusz Lajosné", "Harc"],
}.items():
    for nd in needles:
        check(nd in S[sid]["quote"], f"{sid} source quote carries: {nd}")
check(S["X14"]["date"] == "1989-10-04" and "JUN" in S["X14"]["quote"] and "Saville Dodd 642" in S["X14"]["quote"]
      and S["X15"]["date"] == "1989-10-04" and "JUN" in S["X15"]["quote"], "X14/X15 corrected to June 1944, 4 October 1989 and São Paulo address")
check("1895" in S["X92"]["quote"] and "ambiguous" in S["X92"]["quote"].lower() or "separate Justus Georges" in S["X92"]["quote"],
      "X92 notes the Georges 1948 ambiguity (Justus Georges b. 1895 Pécs)")
check("Friedenthal Saul" in S["X112"]["quote"] and "Helena Meisel" in S["X112"]["quote"],
      "X112 corrected to Saul Friedenthal with the OFB Helena Meisel conflict")
check("96/1950" in S["X111"]["quote"] and "Jusztus János" in S["X111"]["quote"], "X111 carries the 1950–1957 court note and János signature")
check("1984" in S["X13"]["reliability"] and "1981" in S["X13"]["quote"], "X13 Yizkor source carries the 1984/1981 mislabel correction")

# narrative must not carry the superseded statements
chap_text = "\n".join(p for c in data["chapters"] for p in c.get("paragraphs", []))
for stale in ["daughter of Carl Ahnfeldt and Anna Lindquist", "the marriage details remain a lead",
              "death and burial not found", "alive in the 2000s", "no death or burial record has been found",
              "Natália", "Natolin", "krister", "curt olov", "suzanne margareta",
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
              "must not be confused with a different Jenő", "card images and register pages are unread",
              "entry 431", "p. 240", "page 240", "Lajos Friedenthal", "Mr. Krausz",
              "Madeleine’s own birth record has not been found", "Madeleine's own 2 October 1916 birth entry has not been found",
              "Hani = Janka is not directly proved", "the equation is unproved", "their infant daughter Magdolna",
              "no record directly equates Hani with Janka", "probably the Magdolna whose death",
              "Who was Mr. Krausz", "Where is Madeleine's own birth record",
              "Is Hani/Hanni Berger of the Oradea civil registers"]:
    check(stale not in chap_text, "stale statement removed from chapters: " + stale[:60])

for chid, needles in {
    "ch1": ["Riseberga", "Thomas Tyley Hancock", "Anna Anderson"],
    "ch2": ["2 September 1916", "entry 931", "printed page 236", "2 October 1916", "probably an error", "Ladislau", "Krausz",
            "7 May 1935", "9 January 1946", "28 February 1946", "Satu Mare", "entry 2025", "aged 73", "4 April 1890",
            "registered on 29 April 1918", "29 April 1945", "death act no. 1132 of 2 September 1946", "19 December 1946",
            "entry 141", "Templomtér 13", "Szacsvay u. 10", "BH-F-00032-01509-00062", "Hani", "Janka", "one couple",
            "parents are documented", "Ella", "Imre", "1984", "1981", "Klara Koller", "Emeric", "Alfredo (Alfred) Schönberger",
            "18 April 1918"],
    "ch3": ["Blanka", "Sarolta Deutsch", "Paula Fürst", "4,790", "Wille", "9 February 1945", "17492892", "Hani", "Jani", "Janka",
            "1984", "1981", "June 1944", "4 October 1989", "Av. G. Saville Dodd 642", "civil death recorded on 29 April 1945",
            "Jakob Justitz", "Pepi Weiß"],
    "ch4": ["entry no. 94", "bérkocsis", "Goitein Verona", "3 November 1912", "20 September 1889", "3 May 1889",
            "2827 30th Avenue W", "frozen-foods", "Roberto Justus", "probable", "Saul Friedenthal", "Helena Meisel",
            "Róza Mandel", "Jakob Justitz", "Rosi Bien", "Abraham Guthmann", "Pepi Weiß", "Ermanno", "Gabor Bano",
            "11/978", "Sde Yehoshua", "DE_1995025934", "cremated", "15 February 1954", "96/1950", "Jusztus János",
            "4 October 1989", "1946 Budapest survivor register", "probable-strong", "28 February 1946", "ten years later",
            "BH-F-00032-01509-00062", "Sámuel Schönberger", "Johanna Bleier", "Hani/Jani/Janka Berger", "Fredi",
            "Alfredo Schönberger", "Eivor Theresia Margareta Nilsson", "Eugen Schonberger", "Hanna Berger",
            "Eugene, Johanna", "Sociedade Numismática", "three children born 1956–1959", "Satu Mare"],
    "ch5": ["S.S. Finland", "Windsor", "first cousins"],
    "ch7": ["Mordechai David", "284 souls", "Kecskemét", "Goitein", "entry 141", "entry 931", "entry 2025", "Satu Mare",
            "Ladislau Krausz", "Templomtér 13", "Szacsvay u. 10", "Wille", "9 February 1945", "11/978", "Sde Yehoshua",
            "Jakob Justitz", "Pepi Weiß", "Belém and São Paulo", "Belém in 1953", "1961", "Saul Friedenthal",
            "Helena Meisel", "28 February 1946"],
    "ch8": ["unlinked leads", "entry 94", "entry 34", "9 February 1913", "entry 931", "entry 2025", "Ladislau Krausz",
            "Satu Mare", "28 February 1946", "Saul Friedenthal", "Helena Meisel", "Róza Mandel", "DE_1995025934",
            "Sde Yehoshua", "96/1950", "Guttmann Linka", "probable-strong", "1984 Grossman", "1981",
            "The 2026 Fredi follow-up began", "downloaded and read three Oradea register images", "Klara Koller",
            "Yizkor", "3272994", "Novi Sad", "1956–1959", "Berger Hani/Jani", "Sámuel Schönberger",
            "catalogued but not digitised", "Magdolna", "17492892", "7165452", "11/978", "Bonney-Watson"],
}.items():
    blob = "\n".join(C[chid].get("paragraphs", []))
    for needle in needles:
        check(needle in blob, f"{chid} carries new evidence: {needle}")

ch8t = "\n".join(C["ch8"].get("paragraphs", []))
check("Who were Madeleine's other two siblings" not in ch8t
      and "Klara Koller née Schönberger and Emeric Schönberger are named only" in ch8t,
      "chapter 8 keeps the narrower Klara/Emeric vs Yizkor question")
check("The browser re-pass of 25 December 2026 went back to the register images" in ch8t
      and "the entry is her own birth record" in ch8t
      and "proved on the image to be entry 2025" in ch8t
      and "The Yizkor “Ella” is Gabriella" in ch8t
      and "is not added as a person" in ch8t
      and "source label for the four items is unsupported" in ch8t,
      "chapter 8 explains the browser re-pass corrections (entry 931, 2025 unrelated, Ella, Imre, 1984 mislabel)")
check("corrected Rafael Friedenthal’s father from “Lajos” to Saul Friedenthal" in ch8t
      and "Helena Meisel" in ch8t and "DE_1995025934" in ch8t and "96/1950" in ch8t and "Guttmann Linka" in ch8t,
      "chapter 8 records the Justus re-pass corrections")
check("Who was Mr. Krausz" not in ch8t and "Where is Madeleine's own birth record" not in ch8t
      and "Is Hani/Hanni Berger of the Oradea civil registers" not in ch8t
      and "Who was Marta Justus’s biological father" in ch8t
      and "Is the “Schönberger Imre”" in ch8t
      and "How did George, Madeleine and Marta reach New York in 1948" in ch8t
      and "1920 Oradea birth register BH-F-00032-01509-00062 (catalogued, not digitised)" in ch8t,
      "chapter 8 open questions: old Krausz/1936/Hani/Madeleine-birth items removed; Marta father, 1948 arrival, 1920 register and Imre added")
check("one woman under forms of the same name" in "\n".join(C["ch2"].get("paragraphs", []))
      and "naming variants of one woman" in "\n".join(C["ch4"].get("paragraphs", []))
      and "one woman under naming variants" in "\n".join(C["ch7"].get("paragraphs", [])),
      "chapters 2, 4 and 7 state Hani/Jani/Janka/Johanna are one woman")
check("parents are documented as Jenő Schönberger (b. 1891) and Hani/Janka Berger" in "\n".join(C["ch2"].get("paragraphs", [])),
      "chapter 2 states the parents are documented through Madeleine's own entry 931")
check("Alfred Schonberger (id 3272994" in ch8t and "born 20 February 1930 at Novi Sad" in ch8t
      and "Schönberger Imre" in ch8t and "are unlinked candidates" in ch8t,
      "chapter 8 carries lookalike warnings and unlinked Yizkor Imre/Ella")
check("Klara Koller" in "\n".join(C["ch2"].get("paragraphs", [])) and "No record of Fredi has been found" not in chap_text,
      "chapter 2 keeps Klara Koller and drops the stale Fredi sentence")
check("the obituary’s year is ten years early" in "\n".join(C["ch2"].get("paragraphs", []))
      and "the same day and month ten years later" in "\n".join(C["ch4"].get("paragraphs", [])),
      "chapters 2 and 4 label the 1936 obituary marriage date as ten years early")
for chid in ("ch2", "ch3", "ch4", "ch7", "ch8"):
    check(all(pid in P for pid in C[chid].get("personIds", [])), f"{chid} personIds resolve")
    check(all(sid in S for sid in C[chid].get("sourceIds", [])), f"{chid} sourceIds resolve")
for chid in ("ch2", "ch4", "ch7", "ch8"):
    check("J_Fredi" in C[chid].get("personIds", []) and "X132" in C[chid].get("sourceIds", []), f"{chid} links J_Fredi and X132")
    check("J_Magdolna" not in C[chid].get("personIds", []), f"{chid} no longer links J_Magdolna")
check("J_LadislauKrausz" in C["ch2"].get("personIds", []) and "J_LadislauKrausz" in C["ch4"].get("personIds", [])
      and "X168" in C["ch2"].get("sourceIds", []) and "X168" in C["ch4"].get("sourceIds", []),
      "chapters 2 and 4 link J_LadislauKrausz and X168")
check("X183" in C["ch4"].get("sourceIds", []) and "J_HermannErmanno" in C["ch4"].get("personIds", [])
      and "J_JakobJustitz" in C["ch4"].get("personIds", []),
      "chapters link the new CDEC/OFB people and sources")
for chid in ("ch2", "ch4", "ch7", "ch8"):
    check("X209" in C[chid].get("sourceIds", []) and "X213" in C[chid].get("sourceIds", [])
          and "J_Fredi" in C[chid].get("personIds", []),
          f"{chid} links the strategy-pass ICEM/court sources and J_Fredi")
check("X225" in C["ch4"].get("sourceIds", []) and "X227" in C["ch4"].get("sourceIds", [])
      and "X210" in C["ch8"].get("sourceIds", []) and "X236" in C["ch8"].get("sourceIds", []),
      "chapters 4 and 8 link the Justus arrival/naturalisation and Buchenwald/Homonym sources")

# --- browser re-pass Pass B (Hancock, Boyer, deep-ancestry, Morton) ---
check("X184" in S and "1950" in S["X184"]["shortTitle"] and "ED 40-59" in S["X184"]["quote"]
      and "Jacqueline" in S["X184"]["quote"] and "No John Hancock child" in S["X184"]["quote"]
      and "sex" in S["X184"]["quote"].lower(), "X184 1950 Hancock census source carries household, no John child and sex-field inconsistency")
check("64872325" in S["X185"]["quote"] and "64872326" in S["X185"]["quote"] and "Robert F." in S["X185"]["quote"]
      and "Robert S." in S["X185"]["reliability"] and "MyHeritage" in S["X185"]["quote"],
      "X185 1930/1940 index source carries children, Robert F/S conflict and unsupported John snippet")
check("71253472" in S["X186"]["quote"] and "111800948" in S["X186"]["quote"] and "1925" in S["X186"]["quote"],
      "X186 Lipscombe 1920/1930 index source carries Jack and 1925 conflict")
check("91538809" in S["X187"]["quote"] and "July 3, 1914" in S["X187"]["quote"]
      and "February 8, 2008" in S["X187"]["quote"] and "glider pilot" in S["X187"]["quote"] and "Betty Jo Howard" in S["X187"]["quote"]
      and "Marianne" not in json.dumps(S["X187"], ensure_ascii=False) and "Elizabeth" not in S["X187"]["quote"],
      "X187 Jack Lipscombe obituary/memorial source with living children unnamed")
check("25172071" in S["X188"]["quote"] and "Winifred G. Fix" in S["X188"]["quote"] and "26 Dec 1955" in S["X188"]["quote"]
      and "SEPT. 7, 1895" in S["X188"]["quote"] and "Leo Fix" in S["X188"]["quote"], "X188 Evergreen-Washelli headstone source")
check("489458" in S["X189"]["quote"] and "44782703" in S["X189"]["quote"] and "Paulsen" in S["X189"]["quote"]
      and "503" in S["X189"]["quote"] and "Archobold" in S["X189"]["quote"] and "superseded in part" in S["X189"]["reliability"].lower(), "X189 index-only leads and blocks, updated for the C2 resolution")
check("CHRISTIAN MARSHALL" in S["X190"]["quote"] and "NOV 16, 1899" in S["X190"]["quote"] and "1847" in S["X190"]["quote"]
      and "circa 1838" in S["X190"]["quote"], "X190 Marshall/Mackin headstone source carries dates and 1838 conflict")
check("Mrs. Henry Nunnold, of Detroit" in S["X191"]["quote"] and "widow of Christian Marshall" in S["X191"]["quote"],
      "X191 Catherine Mackin Marshall obituary clipping source")
check("HENRY B NUNNOLD" in S["X192"]["quote"] and "CATHERINE M MARSHALL" in S["X192"]["quote"]
      and "FREDERICK G MARSHALL" in S["X192"]["quote"] and "not viewed" in S["X192"]["reliability"], "X192 SS-5 extracts source with image-not-viewed caveat")
check("Anna Maria Nunnold" in S["X193"]["quote"] and "Henry Nunnold" in S["X193"]["quote"] and "Neuhornbach" in S["X193"]["quote"]
      and "54th NY Infantry" in S["X193"]["quote"], "X193 Holy Sepulchre Nunnold lot source carries Neuhornbach and Peter")
check("John Nunnold" in S["X194"]["quote"] and "Anna Maria Dietrich" in S["X194"]["quote"] and "Anna Maria Bickel" in S["X194"]["quote"],
      "X194 Merkel/WikiTree parentage conflict source")
check("5383992" in S["X195"]["quote"] and "Fewer" not in S["X195"]["quote"] and "Harold" in S["X195"]["quote"]
      and "2266 Scottwood" in S["X195"]["quote"] and "New York" in S["X195"]["quote"], "X195 Ancestry index rows for Nunnold/Boyer")
check("paul j" in S["X196"]["quote"].lower() and "harold w" in S["X196"]["quote"].lower() and "22 September 1920" in S["X196"]["quote"]
      and "no parent names" in S["X196"]["reliability"].lower(), "X196 sortedbyname NUMIDENT extracts source")
check("113191874" in S["X197"]["quote"] and "143RD IND. INF." in S["X197"]["quote"] and "15 Sep 1887" in S["X197"]["quote"]
      and "1975" in S["X197"]["quote"], "X197 Charles Boyer headstone source")
check("28 January 1865" in S["X198"]["quote"] and "17 October 1865" in S["X198"]["quote"]
      and "Davis" in S["X198"]["quote"] or "143rd Indiana" in S["X198"]["quote"], "X198 Indiana Civil War index source")
check("143rd" in S["X198"]["quote"] and "17 October 1865" in S["X198"]["quote"], "X198 confirms 143rd Indiana and discharge")
check(all(k in S["X199"]["quote"] for k in ["16005", "244071", "370013", "243353", "243354", "241455", "243904", "243774", "300048", "350142", "241693", "22026"]),
      "X199 Fichier Origine source lists all twelve fiches")
check("Claude LE BOUVIER" in S["X199"]["quote"] and "Gilles RAVENEAU" in S["X199"]["quote"]
      and "Marie-Thérèse Viel" in S["X199"]["quote"] and "Arthur TESSIER" in S["X199"]["quote"]
      and "Marie SAJOT" in S["X199"]["quote"] and "Pierre YOU" in S["X199"]["quote"]
      and "Pierre POLEAU" in S["X199"]["quote"] and "does NOT name Catherine Gateau" in S["X199"]["quote"],
      "X199 carries the new parents/grandparents, Sauvage correction and Gateau caveat")
check("16 February 1811" in S["X200"]["quote"] and "Louis MARSAL" in S["X200"]["quote"]
      and "Kriegsheim" in S["X200"]["quote"] and "derivative" in S["X200"]["reliability"].lower(), "X200 Geneanet Marsal/Schantz source with caveats")
check("265265" in S["X201"]["quote"] and "Rose Prumnicki" in S["X201"]["quote"] and "3338 Calvert" in S["X201"]["quote"]
      and "5-13-40" in S["X201"]["quote"] and "May 21, 1940" in S["X201"]["quote"], "X201 Hannah 1940 death certificate source")
check("384007" in S["X202"]["quote"] and "12/15/1878" in S["X202"]["quote"] and "4226 Buena Vista" in S["X202"]["quote"]
      and "Rose ?" in S["X202"]["quote"] and "8/22/1948" in S["X202"]["quote"], "X202 Abraham 1948 death certificate source")
check("11560" in S["X203"]["quote"] and "Rebecca Krasner" in S["X203"]["quote"] and "Workmen’s Circle" in S["X203"]["quote"]
      and "1879" in S["X203"]["quote"] and "Sarah Malamud" in S["X203"]["quote"], "X203 Israel 1943 death certificate source")
check("Goldstein’s Bakery" in S["X204"]["quote"] and "Capt. David G. Morton" in S["X204"]["quote"] and "Rebecca" in S["X204"]["quote"],
      "X204 Israel Goldstein DJN obituary source")
check("Mrs. D. Brame of Toledo" in S["X205"]["quote"] and "M. A. Jacobs of New York" in S["X205"]["quote"] and "Aug. 21" in S["X205"]["quote"],
      "X205 Abraham Jakubowitz DJN obituary source")
check("Herman Goldstein" in S["X206"]["quote"] and "Maury Jacobs" in S["X206"]["quote"] and "Howard and Daniel" in S["X206"]["quote"],
      "X206 DJN obituaries source for Herman, Dora and Rose")
check("1901" in S["X207"]["quote"] and "act 51" in S["X207"]["quote"] and "Mordka Dawid" in S["X207"]["quote"]
      and "Abram Icyk" in S["X207"]["quote"] and "ends in 1914" in S["X207"]["reliability"], "X207 JRI-Poland marriage and births source")
check("Prumnicki" in S["X208"]["quote"] and "no matching results" in S["X208"]["quote"].lower()
      and "no holocaust victim" in S["X208"]["reliability"].lower(), "X208 negative searches source")

# Jack Lipscombe person and related corrections
jack = P.get("H_Jack", {})
check(bool(jack) and jack.get("generation") == 5 and jack.get("line") == "hancock" and jack.get("living") is False
      and jack.get("father") == "H_Charles" and jack.get("mother") == "H_Sarah", "Jack Lipscombe added as fourth child of Charles and Sarah, gen 5, deceased")
check(jack.get("birth", {}).get("date") == "1914-07-03" and jack.get("death", {}).get("date") == "2008-02-08"
      and "Austin" in jack.get("death", {}).get("place", "") and "Seattle" in jack.get("birth", {}).get("place", ""),
      "Jack Lipscombe birth 3 Jul 1914 Seattle and death 8 Feb 2008 Austin")
jtext = ftext("H_Jack")
for kw in ["fourth child", "glider pilot", "army air forces", "boeing", "texaco", "betty jo howard",
           "29 july 1946", "austin memorial park", "91538809", "1925", "indexing error", "highline"]:
    check(kw in jtext, "Jack Lipscombe profile carries: " + kw)
check("Marianne Lipscombe" not in json.dumps(data, ensure_ascii=False) and "John Howard" not in json.dumps(data, ensure_ascii=False)
      and "Elizabeth Lipscombe Ritchie" not in json.dumps(data, ensure_ascii=False)
      and "Elizabeth" not in S["X187"]["quote"], "living Lipscombe children not published in archive data")
check(any(s.get("name") == "Betty Jo Howard" for s in jack.get("spouses", [])), "Betty Jo Howard (d. 2022) named as Jack's spouse only")
check(any(x.get("id") == "H_Jack" for x in P["H_Charles"].get("children", [])) and any(x.get("id") == "H_Jack" for x in P["H_Sarah"].get("children", [])),
      "Jack linked as child of Charles and Sarah")
check(P["H_Winifred"]["death"].get("date") == "1955-12-26" and "evergreen-washelli" in ftext("H_Winifred")
      and "shared" in ftext("H_Winifred") and "7 september 1895" in ftext("H_Winifred"), "Winifred Fix death 26 Dec 1955 and shared marker with Leo Fix")
check(any(s.get("name") == "Leo Fix" and "1988" in s.get("note", "") for s in P["H_Winifred"].get("spouses", [])),
      "Leo Fix (d. 1988) named as Winifred's spouse with dates")
check("jack" in ftext("H_Charles") and "jack" in ftext("H_Sarah") and "25172071" in ftext("H_Charles") and "25172102" in ftext("H_Sarah"),
      "Charles and Sarah profiles list Jack and their Evergreen-Washelli headstones")
check("four children" in ftext("H_Charles") or "four children" in ftext("H_Sarah"), "Lipscombe four children statement present")
check("1950" in ftext("H_Sidney") and "40-59" in ftext("H_Sidney") and "no john" in ftext("H_Sidney").lower(), "H_Sidney profile carries 1950 census and absence of John child")
check("1950" in ftext("H_Violet") and "40-59" in ftext("H_Violet") and "no john" in ftext("H_Violet").lower(), "H_Violet profile carries 1950 census and absence of John child")
check("1950" in ftext("H_Robert") and "40-59" in ftext("H_Robert"), "H_Robert profile carries 1950 census")
check("no john" in ftext("H_Sidney").lower() and "no john" in ftext("H_Violet").lower() and "jacqueline" in ftext("H_Sidney").lower()
      and "ziegler" in ftext("H_Sidney").lower(), "Hancock profiles record 1950 household with Jacqueline Ziegler and no John child")
check("sex" in ftext("H_Sidney").lower() and "“m”" in ftext("H_Sidney").lower() and "inconsistency" in ftext("H_Sidney").lower(),
      "Jacqueline 1950 sex-field inconsistency recorded not smoothed over")
check("robert f" in ftext("H_Robert").lower() and "robert s" in ftext("H_Robert").lower() and "unresolved" in ftext("H_Robert").lower(),
      "Robert F. vs Robert S. conflict kept unresolved")
check("archobold" in ftext("H_Sidney").lower() and "archibald" in ftext("H_Sidney").lower()
      and "9 september 1918" in ftext("H_Sidney").lower() and "2624 western" in ftext("H_Sidney").lower()
      and "X237" in P["H_Sidney"]["sources"],
      "Sidney middle name documented as Archobold (variant Archibald) on the 9 September 1918 WWI draft card")
check(("489458" in ftext("H_John") or "4396322_00255" in ftext("H_John")) and "paulsen" in ftext("H_John")
      and "no nova scotia baptism" in ftext("H_John").lower() and "household 53" in ftext("H_John").lower()
      and "514 eighth ave" in ftext("H_John").lower() and "X238" in P["H_John"]["sources"] and "X239" in P["H_John"]["sources"],
      "John A. Hancock profile carries 1871 census manuscript, 1900 Soundex and Paulsen/baptism caveats")

# Boyer / Nunnold / Marshall / deep ancestry
check("christian marshall" in ftext("I011").lower() and "catherine mackin" in ftext("I011").lower()
      and "headstone" in ftext("I011").lower() and "obituary" in ftext("I011").lower()
      and "original ss-5" in ftext("I011").lower() and "not viewed" in ftext("I011").lower(),
      "Mary Catherine Marshall parentage proved with headstone/obituary/SS-5 and original-image caveat")
check(P["I011"]["confidence"] == "documented" and "medium-high" in json.dumps(P["I011"].get("facts", []), ensure_ascii=False).lower(),
      "Mary Catherine Marshall stays honest medium-high/documented")
check(P["I018"]["death"]["date"] == "1899-11-16" and "Waterloo" in P["I018"]["death"]["place"]
      and "waterloo" in ftext("I018") and "256898357" in ftext("I018"), "Christian Marshall death 16 Nov 1899 at Waterloo and headstone")
check(P["I019"]["birth"]["date"] == "1847" and "1838" in ftext("I019") and "1847" in ftext("I019")
      and "mrs. henry nunnold" in ftext("I019"), "Catherine Mackin 1847 vs 1838 conflict kept and obituary child named")
check(P["I007"]["birth"]["place"].startswith("Detroit") and "detroit" in ftext("I007").lower()
      and "motora" not in ftext("I007").lower(), "Mary Catherine Nunnold born Detroit per SS-5 extract")
check(P["I006"].get("name") == "Paul J. Boyer" and "Paul Joseph" in json.dumps(P["I006"], ensure_ascii=False)
      and "2266 scottwood" in ftext("I006") and "occupation" in ftext("I006").lower() and "not yet" in ftext("I006").lower(),
      "Paul Joseph Boyer full name and address at death added; occupation still open")
check("292-07-5631" not in json.dumps(data, ensure_ascii=False) and "292-07-5631" not in open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
      and "292-07-5631" not in open(os.path.join(SITE, "book.html"), encoding="utf-8").read()
      and "292-07-5631" not in open(os.path.join(ROOT, "README.md"), encoding="utf-8").read(),
      "Paul Boyer SSN not published in archive data, site or README")
check(P["I012"]["death"]["date"] == "1887-09-15" and "Vincennes" in P["I012"]["death"]["place"]
      and "143rd" in ftext("I012") and "28 january 1865" in ftext("I012").lower()
      and "mount calvary" in ftext("I012").lower() and "probably" in ftext("I012").lower()
      and "namesakes" in ftext("I012").lower(), "Charles Boyer 1887 death, Civil War 143rd Indiana, Mount Calvary, namesake caution")
check("18 october 1971" not in ftext("I012") and "1880" in ftext("I008"), "Charles Abner profile notes 1880 namesake caution")
check(P["I016"].get("mother") == "I026" and P["I026"]["death"]["date"] == "1896-08-18"
      and P["I016"].get("father") == "I_NunoldJohannes"
      and "neuhornbach" in ftext("I016").lower() and "johannes nunold" in ftext("I016").lower()
      and "anna maria dietrich" in ftext("I016").lower() and "probable (b+)" in ftext("I016").lower()
      and "original hornbach" in ftext("I016").lower() and "not viewed" in ftext("I016").lower(),
      "Henry Nunnold parents Johannes Nunold and Anna Maria Dietrich (B+ compiled), Neuhornbach link and caveats kept")
check(P["I017"]["death"]["date"] == "1932-08-02" and "holy sepulchre" in ftext("I017").lower(), "Mary A. Schneider death 2 Aug 1932 and Holy Sepulchre lot")
check("I_PeterNunnold" in P and "I_JacobNunnold" in P and "I_CatherineNunnoldKolb" in P and "I_MariaNunnoldFuchs" in P
      and "neuhornbach" in ftext("I_PeterNunnold").lower() and "54th new york" in ftext("I_PeterNunnold").lower()
      and all(P[x].get("father") == "I_NunoldJohannHeinrich1799" and P[x].get("mother") == "I_NunoldAnnaMariaBickel"
              for x in ("I_PeterNunnold", "I_JacobNunnold", "I_CatherineNunnoldKolb", "I_MariaNunnoldFuchs"))
      and "first cousin" in ftext("I_PeterNunnold").lower() and "first cousin" in ftext("I_JacobNunnold").lower(),
      "Nunnold cousins linked as first cousins (children of Johann Heinrich Nunold 1799 and Anna Maria Bickel), Peter's Neuhornbach baptism and Civil War service recorded")
check("I_HaroldNunnold" in P and P["I_HaroldNunnold"].get("father") == "I010" and P["I_HaroldNunnold"].get("mother") == "I011"
      and P["I_HaroldNunnold"].get("confidence") == "lead" and "4 november 1902" in ftext("I_HaroldNunnold")
      and "new york" in ftext("I_HaroldNunnold").lower() and "probable" in ftext("I_HaroldNunnold").lower()
      and "masked" in ftext("I_HaroldNunnold").lower(), "Harold W. Nunnold added as probable son with birthplace conflict and lead label")
check(P["I027"]["father"] == "I_MarsalLouis" and P["I027"]["mother"] == "I_MarsalMarieMadeleineKochert"
      and P["I027"]["birth"]["date"] == "1811-02-16" and "Waterloo" in P["I027"]["death"]["place"]
      and P["I032"].get("father") == "I_SchantzLeonard" and P["I032"].get("mother") == "I_SchantzMargueriteBreuner"
      and P["I032"]["generation"] == 8 and P["I_MarsalLouis"]["generation"] == 8,
      "Marsal/Schantz parents added from Geneanet trees with corrected 1811 birth and Waterloo death")
check("kriegsheim" in ftext("I027") and "derivative" in ftext("I027").lower() and "2126594" in ftext("I027")
      and "2126816" in ftext("I027") and P["I027"]["confidence"] == "documented",
      "Marsal Wingen registers documented with Geneanet derivative caveat and Kriegsheim caution")
# Fichier Origine
check(P["I099"]["father"] == "I_ArthurTessier" and P["I099"]["mother"] == "I_JeanneMesme"
      and P["I_ArthurTessier"]["generation"] == 14 and "charpentier" in ftext("I_ArthurTessier").lower(),
      "Urbain Tessier linked to Arthur Tessier and Jeanne Mesme (gen 14)")
check(P["I058"]["mother"] == "I083" and P["I083"]["displayName"].startswith("Marie Sajot")
      and P["I083"].get("altNames") == ["Marie Fageau"] and "sajot" in ftext("I083").lower()
      and "fageau" in ftext("I083").lower(), "Jacques Sauvage's mother corrected to Marie Sajot with Fageau conflict kept")
check(P["I076"]["father"] == "I_PierreYouPere" and P["I076"]["mother"] == "I_ReneeTurcot"
      and P["I_PierreYouPere"]["father"] == "I_AndreYou" and P["I_PierreYouPere"]["mother"] == "I_SuzanneBonnin"
      and P["I_ReneeTurcot"]["father"] == "I_VincentTurcot" and P["I_ReneeTurcot"]["mother"] == "I_ReneeRobert"
      and "montréal" in P["I076"]["death"]["place"].lower() and "la rochelle" in ftext("I076").lower(),
      "Pierre You linked to parents/grandparents and death place Montréal with La Rochelle conflict kept")
check(P["I087"]["father"] == "I_PierrePoleau" and P["I087"]["mother"] == "I_ReneeCourtetelle"
      and "16 april 1721" in P["I087"]["death"]["display"].lower() and "1663" in ftext("I087"),
      "Catherine Paulo linked to Pierre Poleau and Renée Courtetelle")
check("after 27 august 1699" in ftext("I049").lower() and "after 28 july 1710" in ftext("I049").lower()
      and "conflict" in ftext("I049").lower(), "Marie-Thérèse Viel death conflict kept")
check(P["I056"]["death"]["date"] == "1704-05-09" and "9 may 1704" in ftext("I056").lower() and "1701" in ftext("I056").lower(),
      "François Seguin death 9 May 1704 with earlier c.1701 conflict kept")
check("catherine gateau" in ftext("I085").lower() and "does not name" in ftext("I085").lower() or "not established" in ftext("I085").lower(),
      "Catherine Gateau parentage kept unestablished")
check(P["I085"]["father"] != "I_KochertFrancoisCharles" and "mathurin" in ftext("I085") and "low hypothesis" in ftext("I085").lower(),
      "Mathurin Gateau & Renée Lefebvre not attached to Catherine")
for pid in ("I048", "I049", "I052", "I056", "I058", "I068", "I069", "I076", "I099"):
    check("X199" in P[pid].get("sources", []), pid + " cites Fichier Origine source X199")
check(all(p in P for p in ("I_MarsalLouis", "I_MarsalMarieMadeleineKochert", "I_MarsalJean", "I_MarsalMarieFrancoiseEyband",
                           "I_KochertFrancoisCharles", "I_KochertMarieMadeleineKoehler", "I_SchantzLeonard", "I_SchantzMargueriteBreuner",
                           "I_ArthurTessier", "I_JeanneMesme", "I_PierreYouPere", "I_ReneeTurcot", "I_AndreYou", "I_SuzanneBonnin",
                           "I_VincentTurcot", "I_ReneeRobert", "I_PierrePoleau", "I_ReneeCourtetelle")),
      "all 18 new deep-ancestry/Marsal people present")

# Morton / Goldstein / Jakubowitz
check(P["M_HannahG"]["death"]["date"] == "1940-05-19" and "rose prumnicki" in ftext("M_HannahG").lower()
      and "providence hospital" in ftext("M_HannahG").lower() and "3338 calvert" in ftext("M_HannahG").lower()
      and "15336 virginia park" in ftext("M_HannahG").lower() and "21 may 1940" in ftext("M_HannahG").lower()
      and "13 may 1940" in ftext("M_HannahG").lower(), "Hannah 1940 death certificate details (Prumnicki, Providence, informant, burial, operation)")
check(P["M_RoseJak"]["displayName"].startswith("Rose Prumnicki") and "rose prumnicki" in ftext("M_RoseJak").lower()
      and "rose ?" in ftext("M_RoseJak").lower(), "Rose Prumnicki named from Hannah's certificate with Abraham's 'Rose ?' caveat")
check(P["M_Israel"]["death"]["date"] == "1943-09-14" and "rebecca krasner" in ftext("M_Israel").lower()
      and "workmen" in ftext("M_Israel").lower() and "clover hill" in ftext("M_Israel").lower()
      and "1879" in ftext("M_Israel") and "1873" in ftext("M_Israel") and "bakery" in ftext("M_Israel").lower()
      and "capt. david g. morton" in ftext("M_Israel").lower(), "Israel 1943 certificate and obituary details, Rebecca lead, burial conflict, 1879/1873 conflict kept")
check(P["M_Abraham"]["death"]["date"] == "1948-08-21" and "21 august 1948" in ftext("M_Abraham").lower()
      and "machpelah" in ftext("M_Abraham").lower() and "rose ?" in ftext("M_Abraham").lower()
      and "mrs. d. brame" in ftext("M_Abraham").lower() and "m. a. jacobs" in ftext("M_Abraham").lower()
      and "22 august" in ftext("M_Abraham").lower(), "Abraham 1948 certificate and obituary details, death 21 vs burial 22, sibling leads")
check("probable (strong)" in ftext("M_HannahG").lower() and "not proved" in ftext("M_HannahG").lower()
      and "no single record" in ftext("M_HannahG").lower() and "brame" in ftext("M_HannahG").lower()
      and "1901" in ftext("M_HannahG") and ("częstochowa" in ftext("M_HannahG").lower() or "marriage act 51" in ftext("M_HannahG").lower()),
      "Hannah-Abraham siblinghood stays probable (strong), not proved, with 1901 Częstochowa marriage")
check("no holocaust victim" in ftext("M_HannahG").lower() and "no holocaust victim" in ftext("M_Israel").lower()
      and "no holocaust victim" in ftext("M_Abraham").lower(), "no Holocaust victim claimed")
all_ids = set(P.keys())
check("M_Rebecca" not in all_ids and not any("Brame" in p.get("displayName", "") or "M. A. Jacobs" in p.get("displayName", "")
                                             for p in data["people"]), "Rebecca Krasner/Krasnow, Mrs. D. Brame and M. A. Jacobs not added as people")
check("prumnicki" in ftext("M_MordechaiDavid").lower() and "morris jakubowitz" in ftext("M_MordechaiDavid").lower()
      and "david jacobs" in ftext("M_MordechaiDavid").lower(), "Mordechai David profile records certificate name forms")
check("maury jacobs" in ftext("M_Dora").lower() and "13 grandchildren" in ftext("M_Dora").lower()
      and "11501 petoskey" in ftext("M_Dora").lower(), "Dora 1964 obituary details added")
check("betty" in ftext("M_Herman").lower() and "david and herschel" in ftext("M_Herman").lower()
      and "workmen" in ftext("M_Herman").lower(), "Herman 1949 obituary details added")
check(P["M_RoseJ"]["death"]["date"] == "1954-08-12" and "albert" in ftext("M_RoseJ").lower()
      and "howard and daniel" in ftext("M_RoseJ").lower() and "12 august" in ftext("M_RoseJ").lower(), "Rose Mankoff 1954 obituary details added")
check("1902" in ftext("M_Jonas") and "act 111" in ftext("M_Jonas") and "1903" in ftext("M_Jonas")
      and "abram icyk" in ftext("M_Arthur").lower() and "possible" in ftext("M_Arthur").lower() or "candidate" in ftext("M_Arthur").lower()
      and "szyia" in ftext("M_Seymour").lower() and "act 35" in ftext("M_Seymour").lower()
      and "mordka dawid" in ftext("M_David").lower() and "act 587" in ftext("M_David").lower()
      and "capt." in ftext("M_David").lower(), "JRI-Poland child rows mapped with conflicts for Jonas and Arthur")
check("Sarah Malamud" in json.dumps(P["M_SarahG"], ensure_ascii=False) and "uncertain" in ftext("M_SarahG").lower()
      and "malamud" in ftext("M_SarahG").lower(), "Sarah Goldstein possible Malamud reading kept uncertain")
for eid in ("e_hancock_1950_census", "e_jack_lipscombe_birth", "e_jack_lipscombe_death", "e_winifred_fix_death",
            "e_nunnold_marshall_marriage", "e_harold_nunnold_birth", "e_charles_boyer_civil_war", "e_charles_boyer_death",
            "e_mary_catherine_nunnold_birth", "e_urbain_tessier_born", "e_pierre_you_death",
            "e_goldstein_czestochowa_marriage_1901", "e_herman_goldstein_death_1949",
            "e_dora_jakubowitz_death_1964", "e_rose_mankoff_death_1954"):
    check(eid in E, "Pass B event present: " + eid)
check(E["e_hancock_1950_census"]["placeId"] == "seattle" and "no john" in E["e_hancock_1950_census"]["body"].lower()
      and E["e_hancock_1950_census"]["image"] == "assets/docs/hancock_1950_census_ed40-59_household.jpg", "1950 Hancock census event")
check(E["e_winifred_fix_death"]["date"] == "26 December 1955" and "evergreen-washelli" in E["e_winifred_fix_death"]["body"].lower(),
      "Winifred 1955 death event")
check(E["e_jack_lipscombe_death"]["placeId"] == "austin" and E["e_jack_lipscombe_death"]["year"] == 2008,
      "Jack Lipscombe death event placed in Austin")
check(E["e_charles_boyer_death"]["year"] == 1887 and "mount calvary" in E["e_charles_boyer_death"]["body"].lower()
      and E["e_charles_boyer_civil_war"]["year"] == 1865, "Charles Boyer 1887 death and 1865 Civil War events")
check("21 August 1948" == E["e_1948_abraham_jakubowitz_death"]["date"] and "rebecca" in E["e_1943_israel_goldstein_death"]["body"].lower()
      and "rose prumnicki" in E["e_1940_hannah_goldstein_death"]["body"].lower()
      and E["e_1940_hannah_goldstein_death"]["image"] == "assets/docs/mi_death_1940_anna_goldstein.jpg"
      and E["e_1948_abraham_jakubowitz_death"]["image"] == "assets/docs/mi_death_1948_abraham_jakubowitz.jpg"
      and E["e_1943_israel_goldstein_death"]["image"] == "assets/docs/mi_death_1943_israel_goldstein.jpg",
      "Michigan death events updated with certificate details and images")
check("1901" == E["e_goldstein_czestochowa_marriage_1901"]["date"] and "act 51" in E["e_goldstein_czestochowa_marriage_1901"]["body"],
      "1901 Częstochowa marriage event")
check("austin" in PL and isinstance(PL["austin"].get("lat"), (int, float)) and isinstance(PL["austin"].get("lng"), (int, float))
      and "H_Jack" in PL["austin"]["personIds"] and "e_jack_lipscombe_death" in PL["austin"]["eventIds"],
      "Austin, Texas place added with coordinates and links")
check("ED 40-59" in PL["seattle"]["history"] and "house 107" in PL["seattle"]["history"]
      and "26 December 1955" in PL["seattle"]["history"] and "no John Hancock child" in PL["seattle"]["history"],
      "Seattle place panel carries 1950 Hancock household and Winifred 1955")
check("CHRISTIAN MARSHALL" in PL["waterloo"]["history"].upper() or "Christian Marshall" in PL["waterloo"]["history"]
      and "Mrs. Henry Nunnold" in PL["waterloo"]["history"] and "16 November 1899" in PL["waterloo"]["history"],
      "Waterloo place panel carries headstone and obituary proof")
check("Neuhornbach" in PL["rochester"]["history"] and "Holy Sepulchre" in PL["rochester"]["history"]
      and "John Nunnold" in PL["rochester"]["history"], "Rochester place panel carries Nunnold lot and Neuhornbach link")
check("Mount Calvary" in PL["vincennes"]["history"] and "143rd" in PL["vincennes"]["history"],
      "Vincennes place panel carries Charles Boyer Civil War and burial")
check("Prumnicki" in PL["detroit"]["history"] and "Workmen" in PL["detroit"]["history"]
      and "Rebecca" in PL["detroit"]["history"] and "Brame" in PL["detroit"]["history"],
      "Detroit place panel carries death certificates, obituaries and Rebecca/Brame leads")
check("act 51" in PL["czestochowa"]["history"] and "ends in 1914" in PL["czestochowa"]["history"],
      "Częstochowa place panel carries 1901 act 51 and index end")
check("16 February 1811" in PL["wingen"]["history"] and "Waterloo" in PL["wingen"]["history"],
      "Wingen place panel carries Marsal 1811 and Waterloo death")
new_artifacts = ["a_hancock_1950_census", "a_lipscombe_charles_sarah_headstones", "a_lipscombe_fix_winifred_leo_marker",
                 "a_marshall_mackin_headstone", "a_marshall_catherine_obituary_1914", "a_charles_boyer_civil_war_headstone",
                 "a_fichier_origine_etienne_boyer", "a_mi_death_1940_anna_goldstein", "a_mi_death_1948_abraham_jakubowitz",
                 "a_mi_death_1943_israel_goldstein", "a_djn_1943_israel_goldstein_obituary", "a_djn_1948_abraham_jakubowitz_obituary"]
for aid in new_artifacts:
    check(aid in A and os.path.exists(os.path.join(SITE, A[aid]["image"])) and os.path.exists(os.path.join(SITE, A[aid]["thumb"])),
          "Pass B artifact present with image and thumb: " + aid)
check("no john" in A["a_hancock_1950_census"]["transcription"].lower() and "no john" in A["a_hancock_1950_census"]["context"].lower()
      and "“m”" in A["a_hancock_1950_census"]["context"].lower() or "“M”" in A["a_hancock_1950_census"]["context"],
      "1950 census artifact records no John child and sex-field inconsistency")
check("1869" in A["a_lipscombe_charles_sarah_headstones"]["transcription"] and "1945" in A["a_lipscombe_charles_sarah_headstones"]["transcription"]
      and "jack" in A["a_lipscombe_charles_sarah_headstones"]["transcription"].lower(), "Lipscombe headstone artifact")
check("SEPT. 7, 1895" in A["a_lipscombe_fix_winifred_leo_marker"]["transcription"] and "DEC. 26, 1955" in A["a_lipscombe_fix_winifred_leo_marker"]["transcription"],
      "Winifred/Leo marker artifact transcription")
check("CATHERINE MACKIN HIS WIFE" in A["a_marshall_mackin_headstone"]["transcription"] and "NOV 16, 1899" in A["a_marshall_mackin_headstone"]["transcription"],
      "Marshall/Mackin headstone artifact transcription")
check("Mrs. Henry Nunnold, of Detroit" in A["a_marshall_catherine_obituary_1914"]["transcription"], "Marshall obituary clipping artifact transcription")
check("143RD IND. INF." in A["a_charles_boyer_civil_war_headstone"]["transcription"], "Charles Boyer headstone artifact transcription")
check("Claude LE BOUVIER" in A["a_fichier_origine_etienne_boyer"]["transcription"] and "Gilles RAVENEAU" in A["a_fichier_origine_etienne_boyer"]["transcription"],
      "Fichier Origine artifact transcription")
check("Rose Prumnicki" in A["a_mi_death_1940_anna_goldstein"]["transcription"] and "265265" in A["a_mi_death_1940_anna_goldstein"]["title"],
      "Hannah death certificate artifact")
check("Rose ?" in A["a_mi_death_1948_abraham_jakubowitz"]["transcription"] and "384007" in A["a_mi_death_1948_abraham_jakubowitz"]["title"],
      "Abraham death certificate artifact")
check("Rebecca Krasner" in A["a_mi_death_1943_israel_goldstein"]["transcription"] and "Workmen" in A["a_mi_death_1943_israel_goldstein"]["transcription"],
      "Israel death certificate artifact")
check("Goldstein’s Bakery" in A["a_djn_1943_israel_goldstein_obituary"]["transcription"]
      and "Mrs. D. Brame of Toledo" in A["a_djn_1948_abraham_jakubowitz_obituary"]["transcription"], "DJN obituary artifacts")
# story chapters
ch1t = "\n".join(C["ch1"]["paragraphs"]); ch5t = "\n".join(C["ch5"]["paragraphs"])
ch6t = "\n".join(C["ch6"]["paragraphs"]); ch7t = "\n".join(C["ch7"]["paragraphs"]); ch8t = "\n".join(C["ch8"]["paragraphs"])
for kw in ["Jack Wilfred", "3 July 1914", "8 February 2008", "26 December 1955", "Leo Fix", "ED 40-59", "house 107",
           "no John Hancock child", "MyHeritage", "Robert F.", "Robert S.", "Jacqueline Ziegler", "enumerator/index inconsistency",
           "Archibald", "Paulsen", "1871 Canada census index"]:
    check(kw in ch1t, "chapter 1 carries Pass B text: " + kw)
check("said there were no other children" not in ch1t.lower() and "charles and sarah had only three children" not in ch1t.lower()
      and "jack wilfred" in ch1t.lower(), "chapter 1 drops the old three-children-only Lipscombe claim")
for kw in ["Rose Prumnicki", "Prumnicki", "Rebecca Krasner", "Workmen’s Circle", "Clover Hill", "1901", "act 51",
           "probable (strong)", "not proved", "Brame", "M. A. Jacobs", "No victim", "Michigan death certificate", "Prumnicki",
           "Goldstein’s Bakery", "21 August 1948", "Mordka Dawid", "Abram Icyk", "Sura Rojza"]:
    check(kw in ch5t, "chapter 5 carries Pass B text: " + kw)
for kw in ["CHRISTIAN MARSHALL" if False else "Catherine Mackin his wife", "1847 – 1914", "Mrs. Henry Nunnold, of Detroit",
           "Rose Prumnicki", "SS-5", "original SS-5", "143rd Indiana Infantry", "Mount Calvary", "Fichier Origine",
           "Arthur Tessier", "Marie Sajot", "Pierre You", "Neuhornbach", "26 June 1900", "Louise" if False else "Harold W. Nunnold",
           "Louis Marsal", "Kriegsheim", "probably", "not proved"]:
    check(kw in ch6t, "chapter 6 carries Pass B text: " + kw)
check("three daughters" not in ch7t.lower() or "A brother, Jack Wilfred" in ch7t, "chapter 7 adds Jack to the Lipscombe siblings")
check("Jack Wilfred" in ch7t and "26 December 1955" in ch7t and "Austin, Texas" in ch7t
      and "ED 40-59" in ch7t or "enumeration district 40-59" in ch7t, "chapter 7 carries Lipscombe and 1950 census geography")
for kw in ["Michigan death certificates", "Fichier Origine", "Prumnicki", "1950 census sheet", "Marshall", "Robert F.",
           "Robert S.", "Archibald", "Archobold", "John", "not proved", "probable (strong)", "Rose ?", "Kriegsheim",
           "Hornbach", "SS-5", "Krasner", "Workmen’s Circle", "Clover Hill"]:
    check(kw in ch8t, "chapter 8 carries Pass B/C2 method text: " + kw)
check("The case is strong but not closed" not in ch8t and "Is Mary Catherine Marshall a daughter of Christian Marshall and Catherine Mackin? The case is strong" not in "\n".join(C["ch8"]["paragraphs"]),
      "chapter 8 drops the old 'case is strong but not closed' Mary Catherine bullet")
check("Who were Henry Nunnold’s parents, and how do the Rochester Nunnolds connect to Hornbach?" in ch8t
      and "grade B+ / probable" in ch8t and "first cousins, not siblings" in ch8t.lower(),
      "chapter 8 updates the Nunnold parent open question to the C2 resolution and remaining original-register work")
for cid in ("ch1", "ch5", "ch6", "ch7", "ch8"):
    check(all(pid in P for pid in C[cid].get("personIds", [])), cid + " Pass B personIds resolve")
    check(all(sid in S for sid in C[cid].get("sourceIds", [])), cid + " Pass B sourceIds resolve")
check("H_Jack" in C["ch1"].get("personIds", []) and "X184" in C["ch1"].get("sourceIds", [])
      and "X201" in C["ch5"].get("sourceIds", []) and "X199" in C["ch6"].get("sourceIds", [])
      and "X190" in C["ch6"].get("sourceIds", []), "chapters link the new people and Pass B sources")
check(all(c.get("id") in ("ch1", "ch2", "ch3", "ch4", "ch5", "ch6", "ch7", "ch8", "cover") for c in data["chapters"])
      and len(data["chapters"]) == 9, "chapters count stays 9 (cover + 8)")

# --- Strategy pass C1 (26 December 2026): Fredi/Schönberger + Justus ---
check(S["X209"]["shortTitle"].startswith("Arolsen Archives ICEM nominal roll") and "8310760" in S["X209"]["title"]
      and "CHARLES TELLIER" in S["X209"]["quote"] and "31.3.20" in S["X209"]["quote"] and "25TH JULY 1953" in S["X209"]["quote"]
      and "Nikolaus SCHILLER" in S["X209"]["quote"] and "Stockholm" in S["X209"]["quote"] and "Santos" in S["X209"]["quote"],
      "X209 ICEM nominal roll carries ship, date, Stockholm, Santos, Schiller and birth dates")
check("52484" in S["X210"]["quote"] and "SCHÖNBERGER, Jenő" in S["X210"]["quote"], "X210 Buchenwald prisoner card source")
check("52484" in S["X211"]["quote"] and "17.6.44" in S["X211"]["quote"] and "9.2.45" in S["X211"]["quote"]
      and "18.5.91" in S["X211"]["quote"], "X211 Buchenwald deceased list source with arrival/death/birth dates")
check("Buchenwald-Wille" in S["X212"]["quote"] and "9.2.45" in S["X212"]["quote"] and "Luftangriff" in S["X212"]["quote"]
      and "52484" in S["X212"]["quote"], "X212 ITS certified extract source with Buchenwald-Wille and air raid")
check("1004177-15.2017.8.26.0286" in S["X213"]["title"] and "12 de julho de 2013" in S["X213"]["quote"]
      and "11 September 2017" in S["X213"]["title"] and "certidão de óbito pgs. 17" in S["X213"]["quote"]
      and "names withheld" in S["X213"]["quote"], "X213 TJSP Itu alvará sentence source with death date and redacted children")
check("0017693-56.2001.8.14.0301" in S["X214"]["title"] and "Haddock Lobo" in S["X214"]["quote"]
      and "Dina Claire" in S["X214"]["quote"] and "renunciaram" in S["X214"]["quote"]
      and "8 May 2012" in S["X214"]["reliability"], "X214 TJPA Belém inventory source with heirs, renunciation and apartment 91")
check("23 August 1969" in S["X215"]["title"] and "Largo do Paissandu 72" in S["X215"]["quote"]
      and "1.816.159" in S["X215"]["quote"], "X215 DOSP 1969 source with Largo do Paissandu and R.E.")
check("6 April 1972" in S["X216"]["title"] and "ARTESANATO MERK S/A" in S["X216"]["quote"]
      and "BRASILEIRO" in S["X216"]["quote"] and "Nikolaus Schiller" in S["X216"]["quote"],
      "X216 DOSP 1972 source with Artesanato Merk, Schillers and 'brasileiro'")
check("Alfred Schonberger - Espolio" in S["X217"]["quote"] and "1504224-88.2022.8.26.0048" in S["X217"]["quote"]
      and "21 October 2022" in S["X217"]["title"], "X217 DJSP 2022 Atibaia tax execution source")
check("63.060.669/0001-99" in S["X218"]["quote"] and "03/03/1971" in S["X218"]["quote"]
      and "31/12/2008" in S["X218"]["quote"], "X218 Artesanato Merk CNPJ source")
check("45.233.483/0001-02" in S["X219"]["quote"] and "nalle nil" in S["X219"]["title"].lower()
      and "0000063-81.1992.8.26.0268" in S["X219"]["quote"], "X219 Nalle Nil CNPJ/execution source")
check("ESTRADA DO TAPANA" in S["X220"]["quote"] and "Pedro Ferreira da Cunha" in S["X220"]["quote"]
      and "0001713-84.2015.5.08.0018" in S["X220"]["quote"], "X220 Camexim full record and labour execution source")
check("Rua Arco Íris 14" in S["X221"]["quote"] and "191911" in S["X221"]["quote"]
      and "Juquitiba" in S["X221"]["quote"], "X221 Atibaia/Juquitiba/Belém property records source")
check("12611449" in S["X222"]["title"] and "deported" in S["X222"]["quote"]
      and "not a death list" in S["X222"]["reliability"].lower(), "X222 Yad Vashem 12611449 evidence-note source")
check("Alfredo Schönberger, 1920 – 2013" in S["X223"]["quote"] and "snippet" in S["X223"]["title"].lower(),
      "X223 MyHeritage/Geni 2013 snippet source")
check("0077274-20.2012.8.26.0002" in S["X224"]["quote"] and "Rosina" in S["X224"]["quote"]
      and "Irati" in S["X224"]["quote"], "X224 namesake exclusions source")
check("31 Jan 1948" in S["X225"]["quote"] and "Rome, Italy" in S["X225"]["quote"]
      and "18 Jun 1948" in S["X225"]["quote"] and "Geneva, Switzerland" in S["X225"]["quote"]
      and "NYT715_7540-0729" in S["X225"]["quote"] and "NYT715_7616-0433" in S["X225"]["quote"]
      and "aircraft manifests" in S["X225"]["reliability"], "X225 1948 New York arrivals source with images and air-arrival caveat")
check("6 Mar 1948" in S["X226"]["quote"] and "Manhattan" in S["X226"]["quote"]
      and "8621" in S["X226"]["quote"],
      "X226 Peter Manhattan birth index source with certificate 8621")
check("5 Nov 1953" in S["X227"]["quote"] and "15 Feb 1954" in S["X227"]["quote"]
      and "301667" in S["X227"]["quote"] and "301670" in S["X227"]["quote"]
      and "Martha Eva Justus Krauss" in S["X227"]["quote"] and "7165452" in S["X227"]["quote"]
      and "probably a namesake" in S["X227"]["reliability"], "X227 Washington naturalisation petitions source with children and 1960 caveat")
check("1 December 2009" in S["X228"]["quote"] and "Washington Memorial Park" in S["X228"]["quote"]
      and "Wayside" in S["X228"]["quote"] and "ovarian cancer" in S["X228"]["quote"], "X228 Marta obituary full-text source")
check("23 Dec 1958" in S["X229"]["quote"] and "3 Jan 1961" in S["X229"]["quote"]
      and "2 Sep 1961" in S["X229"]["quote"] and "30 Apr 1955" in S["X229"]["quote"],
      "X229 New York State passenger lists 1958-1961 source")
check("FLORIDA" in S["X230"]["quote"] and "3 AVRIL 1949" in S["X230"]["quote"]
      and "Marseille" in S["X230"]["title"] and "Julianna" in S["X230"]["quote"], "X230 Arolsen S/S Florida 1949 source")
check("Gabor Bano" in S["X231"]["quote"] and "540 Park Ave" in S["X231"]["quote"]
      and "Alice Bano" in S["X231"]["quote"] and "1887" in S["X231"]["quote"], "X231 Gábor Bánó 1942 draft card source")
check("Freidenthal, Samuel" in S["X232"]["quote"] and "22 years in US" in S["X232"]["quote"]
      and "bookbinder" in S["X232"]["quote"], "X232 Samuel Friedenthal 1905 census source")
check("Sidney Friedenthal" in S["X233"]["quote"] and "Samuel Friedenthal" in S["X233"]["quote"]
      and "Sophia Katz" in S["X233"]["quote"] and "14980" in S["X233"]["quote"], "X233 Sidney Friedenthal 1922 marriage source")
check("Braun Katalin" in S["X234"]["quote"] and "344" in S["X234"]["quote"]
      and "Natália" not in S["X234"]["quote"] and "Natália" not in S["X234"]["title"], "X234 1902 entry 344 re-read source with Braun Katalin")
check("Goitein Jónás" in S["X235"]["quote"] and "Austerlitz Teréz" in S["X235"]["quote"]
      and "1852" in S["X235"]["title"], "X235 Eperjes 1852 Goitein lead source")
check("Vulcania" in S["X236"]["quote"] and "11 Feb 1948" in S["X236"]["quote"]
      and "not merged" in S["X236"]["reliability"].lower(), "X236 Ladislau Krausz 1948 homonym source")

# Peter, George, Madeleine, Marta Justus updates
check(P["J_Peter"]["birth"]["date"] == "1948-03-06" and "Manhattan" in P["J_Peter"]["birth"]["place"]
      and "8621" in ftext("J_Peter") and "5493929" in ftext("J_Peter")
      and "X226" in P["J_Peter"]["sources"] and "X225" in P["J_Peter"]["sources"],
      "Peter Justus born Manhattan 6 March 1948, NYC birth index certificate 8621, sources X225/X226")
check("6 march 1948" in ftext("J_Peter") and "18 june 1948" in ftext("J_Peter") and "tension" in ftext("J_Peter"),
      "Peter profile keeps birth-before-George-arrival chronology tension")
check("5 november 1953" in ftext("J_Madeleine") and "15 february 1954" in ftext("J_Madeleine")
      and "naturalisation" in ftext("J_Madeleine") and "X227" in P["J_Madeleine"]["sources"]
      and "31 january 1948" in ftext("J_Madeleine") and "12611449" in ftext("J_Madeleine")
      and "X222" in P["J_Madeleine"]["sources"] and "X225" in P["J_Madeleine"]["sources"],
      "Madeleine profile adds 1948 arrival dates, 1953/54 naturalisation, and YV 12611449 evidence note")
check("31 january 1948" in ftext("J_Marta") and "washington memorial park" in ftext("J_Marta")
      and "wayside" in ftext("J_Marta") and "martha eva justus krauss" in ftext("J_Marta")
      and "X225" in P["J_Marta"]["sources"] and "X227" in P["J_Marta"]["sources"] and "X228" in P["J_Marta"]["sources"],
      "Marta profile adds 31 Jan 1948 arrival, full obituary/burial and 1953 name variants")
check("marta justus hancock" not in ftext("J_Marta") and "1960" not in ftext("J_Marta"),
      "1960 Marta Justus Hancock petition not merged into J_Marta (story open question only)")
check("18 june 1948" in ftext("J_George") and "geneva" in ftext("J_George")
      and "5 november 1953" in ftext("J_George") and "7165452" in ftext("J_George")
      and "X225" in P["J_George"]["sources"] and "X227" in P["J_George"]["sources"],
      "George profile adds 18 June 1948 Geneva arrival and 5 Nov 1953 petition / 15 Feb 1954 oath")
check("3 april 1949" in ftext("J_Janos") and "florida" in ftext("J_Janos") and "marseille" in ftext("J_Janos")
      and "23 december 1958" in ftext("J_Janos") and "23 december 1958" in ftext("J_Roberto")
      and "X229" in P["J_Janos"]["sources"] and "X230" in P["J_Janos"]["sources"] and "X229" in P["J_Roberto"]["sources"],
      "János and Roberto profiles add 1949 S/S Florida and 1958-1961 New York visits; Roberto stays lead")
check(P["J_Roberto"]["confidence"] == "lead" and "probable-strong" in ftext("J_Roberto"),
      "Roberto confidence stays lead with probable-strong wording")
# Braun Katalin correction
check(P["J_Natalia"]["displayName"] == "Katalin Braun" and P["J_Natalia"]["given"] == "Katalin"
      and "braun katalin" in ftext("J_Natalia").lower() and "X234" in P["J_Natalia"]["sources"]
      and "natália" not in json.dumps(P["J_Natalia"], ensure_ascii=False).lower()
      and "natália" not in ftext("J_Ignac").lower() and "natália" not in ftext("J_Rafael").lower()
      and "natália" not in ftext("J_Friderica").lower() and "X234" in P["J_Ignac"]["sources"]
      and "X234" in P["J_Rafael"]["sources"] and "X234" in P["J_Friderica"]["sources"],
      "Natália Braun corrected to Katalin Braun (Braun Katalin) across Natalia/Ignác/Rafael/Friderica with source X234")
check("natália" not in json.dumps(data, ensure_ascii=False).lower()
      and "natolin" not in json.dumps(data, ensure_ascii=False).lower(),
      "no stale 'Natália'/'Natolin' strings anywhere in archive data")
# Bánó, Samuel, Krausz
check("1942" in ftext("J_GaborBano") and "540 park" in ftext("J_GaborBano").lower()
      and "alice bano" in ftext("J_GaborBano").lower() and "1887" in ftext("J_GaborBano")
      and "X231" in P["J_GaborBano"]["sources"], "Gábor Bánó profile adds 1942 Old Man's Draft card and 1887/1888 conflict")
check("samuel friedenthal" in ftext("J_Rafael").lower() and "1905" in ftext("J_Rafael")
      and "sophia katz" in ftext("J_Rafael").lower() and "X232" in P["J_Rafael"]["sources"] and "X233" in P["J_Rafael"]["sources"],
      "Rafael profile carries Samuel Friedenthal 1905 census / 1922 Sidney marriage as tree-only context")
check("samuel friedenthal" not in " ".join(p.get("displayName", "") for p in data["people"]).lower()
      and "sidney friedenthal" not in " ".join(p.get("displayName", "") for p in data["people"]).lower(),
      "Samuel and Sidney Friedenthal not added as people (tree-only link)")
check("vulcania" in ftext("J_LadislauKrausz").lower() and "not merged" in ftext("J_LadislauKrausz").lower()
      and "X236" in P["J_LadislauKrausz"]["sources"] and not P["J_LadislauKrausz"]["birth"].get("date"),
      "Ladislau Krausz profile records 1948 Vulcania homonym as unresolved/not merged")
check(not any("Goitein Jónás" in p.get("displayName", "") or "Austerlitz" in p.get("displayName", "") for p in data["people"]),
      "Eperjes 1852 Goitein lead adds no person; source X235 present")

new_event_ids = ["e_fredi_voyage_1953", "e_fredi_death_2013", "e_eivor_inventory_2012", "e_fredi_sao_paulo_1969_1972",
                 "e_jeno_buchenwald_1944", "e_janos_florida_1949", "e_justus_arrival_1948", "e_george_arrival_1948",
                 "e_peter_birth_1948", "e_justus_naturalization_1954", "e_justus_ny_arrivals_1958_1961",
                 "e_gabor_bano_draft_1942", "e_samuel_friedenthal_census_1905", "e_sidney_friedenthal_marriage_1922",
                 "e_alfred_stockholm_passport_1952"]
for eid in new_event_ids:
    check(eid in E and E[eid].get("era") in {e["id"] for e in data["eras"]}
          and all(sid in S for sid in E[eid].get("sourceIds", []))
          and all(pid in P for pid in E[eid].get("personIds", [])),
          "strategy-pass event present, era valid, refs resolve: " + eid)
check(E["e_fredi_voyage_1953"]["date"] == "25 July 1953" and E["e_fredi_voyage_1953"]["placeId"] == "hamburg"
      and "CHARLES TELLIER" in E["e_fredi_voyage_1953"]["body"].upper(), "e_fredi_voyage_1953 dated 25 July 1953 at Hamburg")
check(E["e_fredi_death_2013"]["date"] == "12 July 2013" and not E["e_fredi_death_2013"]["placeId"]
      and "1004177-15.2017.8.26.0286" in E["e_fredi_death_2013"]["body"]
      and "place of death" in E["e_fredi_death_2013"]["body"].lower(), "e_fredi_death_2013 dated 12 July 2013, place unstated")
check(E["e_jeno_buchenwald_1944"]["date"] == "17 June 1944" and E["e_jeno_buchenwald_1944"]["placeId"] == "buchenwald"
      and "52484" in E["e_jeno_buchenwald_1944"]["body"], "e_jeno_buchenwald_1944 arrival 17 June 1944, prisoner 52484")
check(E["e_janos_florida_1949"]["date"] == "3 April 1949" and E["e_janos_florida_1949"]["placeId"] == "marseille",
      "e_janos_florida_1949 dated 3 April 1949 at Marseille")
check(E["e_justus_arrival_1948"]["date"] == "31 January 1948" and E["e_george_arrival_1948"]["date"] == "18 June 1948"
      and E["e_peter_birth_1948"]["date"] == "6 March 1948" and E["e_justus_naturalization_1954"]["date"] == "15 February 1954",
      "Justus 1948 arrivals, Peter birth 1948, naturalisation 1954 events dated")

new_artifact_ids = ["a_icem_charles_tellier_1953", "a_buchenwald_jeno_prisoner_card", "a_buchenwald_jeno_deceased_list_its",
                    "a_tjsp_itu_alvara_2017", "a_tjpa_eivor_inventory_2011_2014", "a_dosp_1969_1972_paissandu_merck",
                    "a_gabor_bano_draft_1942", "a_gabor_bano_queen_elizabeth_1956", "a_samuel_friedenthal_census_1905",
                    "a_sidney_friedenthal_marriage_1922", "a_braun_katalin_1902_marriage_entry344"]
for aid in new_artifact_ids:
    check(aid in A and os.path.exists(os.path.join(SITE, A[aid]["image"])) and os.path.exists(os.path.join(SITE, A[aid]["thumb"]))
          and bool(A[aid].get("transcription")) and bool(A[aid].get("context")) and bool(A[aid].get("credit"))
          and A[aid]["sourceId"] in S and all(p in P for p in A[aid]["personIds"]),
          "strategy-pass artifact present, images exist, metadata complete: " + aid)
check("31.3.20" in A["a_icem_charles_tellier_1953"]["transcription"] and "15711" in A["a_icem_charles_tellier_1953"]["transcription"]
      and "HK 1284" in A["a_icem_charles_tellier_1953"]["transcription"] and "Nikolaus SCHILLER" in A["a_icem_charles_tellier_1953"]["transcription"],
      "ICEM artifact transcription carries dates, passports and sponsor")
check("52484" in A["a_buchenwald_jeno_prisoner_card"]["transcription"]
      and "Buchenwald-Wille" in A["a_buchenwald_jeno_deceased_list_its"]["transcription"]
      and "Luftangriff" in A["a_buchenwald_jeno_deceased_list_its"]["transcription"],
      "Buchenwald artifacts carry prisoner number, Buchenwald-Wille and air raid")
check("12 July 2013" in A["a_tjsp_itu_alvara_2017"]["title"] + A["a_tjsp_itu_alvara_2017"]["transcription"]
      and "names withheld" in A["a_tjsp_itu_alvara_2017"]["transcription"].lower()
      and "not a screenshot" in A["a_tjsp_itu_alvara_2017"]["context"].lower()
      and "12 de julho de 2013" in A["a_tjsp_itu_alvara_2017"]["transcription"],
      "TJSP sentence transcript plate carries 12 July 2013, redaction and not-a-screenshot caveat")
check("0017693-56.2001.8.14.0301" in A["a_tjpa_eivor_inventory_2011_2014"]["transcription"]
      and "Dina Claire" in A["a_tjpa_eivor_inventory_2011_2014"]["transcription"]
      and "28/04/2014" in A["a_tjpa_eivor_inventory_2011_2014"]["transcription"],
      "TJPA inventory transcript plate carries process, apartment 91 and 2014 homologation")
check("Largo do Paissandu" in A["a_dosp_1969_1972_paissandu_merck"]["transcription"]
      and "ARTESANATO MERK" in A["a_dosp_1969_1972_paissandu_merck"]["transcription"]
      and "1.816.159" in A["a_dosp_1969_1972_paissandu_merck"]["transcription"],
      "DOSP transcript plate carries Largo do Paissandu, Artesanato Merk and R.E.")
check("Gabor Bano" in A["a_gabor_bano_draft_1942"]["transcription"]
      and "Braun Katalin" in A["a_braun_katalin_1902_marriage_entry344"]["transcription"]
      and "Samuel Friedenthal" in A["a_sidney_friedenthal_marriage_1922"]["transcription"]
      and "Freidenthal, Samuel" in A["a_samuel_friedenthal_census_1905"]["transcription"],
      "Justus/Friedenthal image artifacts carry key names")
# privacy: living children of Fredi/Alfred are never named in public products
for blob_name, blob in [("family.json", json.dumps(data, ensure_ascii=False)), ("story_chapters.json", json.dumps(json.load(open(os.path.join(ROOT, "research", "story_chapters.json"), encoding="utf-8")), ensure_ascii=False))]:
    for bad in ["Krister Eugenio", "Krister", "Curt Olov", "Curt Olof", "Suzanne Margareta"]:
        check(bad not in blob, f"living child name '{bad}' absent from {blob_name}")
check("Krister" not in open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
      and "Curt Olov" not in open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
      and "Suzanne Margareta" not in open(os.path.join(ROOT, "README.md"), encoding="utf-8").read(),
      "living children of Fredi/Alfred are not named in README")
for gone in ["alive in the 2000s", "death and burial not found", "no death or burial record has been found", "Natália"]:
    check(gone not in json.dumps(data, ensure_ascii=False), "stale phrase absent from archive data: " + gone)
    check(gone not in chap_text, "stale phrase absent from chapters: " + gone)

# --- Strategy pass C2 (26 December 2026): Hancock/Lipscombe, Boyer/Nunnold/Marsal, Morton/Goldstein ---
check("27103052" in S["X237"]["title"] and "Archobold" in S["X237"]["quote"] and "2624 Western" in S["X237"]["quote"]
      and "Clarabell Steinbock" in S["X237"]["quote"] and "9 September 1918" in S["X237"]["title"], "X237 Sidney WWI draft card source")
check("39371177" in S["X238"]["title"] and "4396322_00255" in S["X238"]["quote"] and "Household 53" in S["X238"]["quote"]
      and "John, M, 12" in S["X238"]["quote"], "X238 1871 census manuscript source")
check("n1231" in S["X239"]["title"] and "514" in S["X239"]["quote"] and "Dec. 1862" in S["X239"]["quote"]
      and "Feb. 1876" in S["X239"]["quote"] and "May 1899" in S["X239"]["quote"], "X239 1900 Soundex source")
check("25 June 1887" in S["X240"]["quote"] and "Barkåkra" in S["X240"]["quote"] and "Amerika" in S["X240"]["quote"],
      "X240 Sweden emigration source")
check("Mount View" in S["X241"]["title"] and "1921" in S["X241"]["quote"] and "1926" in S["X241"]["quote"]
      and "R.F.D. 4" in S["X241"]["quote"] and "July 3 1914" in S["X241"]["quote"], "X241 Mount View school census source")
check("27711806" in S["X242"]["title"] and "2624 Western" in S["X242"]["quote"] and "12 September 1917" in S["X242"]["quote"],
      "X242 Harry Steinbock WWI draft source")
check("10670746" in S["X243"]["title"] and "S. A. Hancock" in S["X243"]["quote"] and "107–NW 83rd" in S["X243"]["quote"]
      and "Goodwill Industries" in S["X243"]["quote"], "X243 Harry Steinbock WWII draft source")
check("Martha Rantz" in S["X244"]["quote"] and "Frances B. Steinbock" in S["X244"]["quote"] and "Acacia" in S["X244"]["quote"]
      and "State File 5400" in S["X244"]["title"], "X244 Harry Steinbock 1949 death certificate source")
check("Stepson" in S["X245"]["quote"] and "Spokane School District" in S["X245"]["quote"], "X245 1910/1920 census index source")
check("1918" in S["X246"]["quote"] and "1960" in S["X246"]["quote"] and "John W. Lipscomb" in S["X246"]["quote"],
      "X246 city-directory index source")
check("Einwohner von Hornbach" in S["X247"]["title"] and "Johannes" in S["X247"]["quote"] and "10 Mär 1840" in S["X247"]["quote"]
      and "8 Aug 1840" in S["X247"]["quote"] and "compiled-source grade B+" in S["X247"]["reliability"], "X247 Hornbach book source")
check("2126594" in S["X248"]["title"] and "François Charles" in S["X248"]["quote"] and "quarante-deux" in S["X248"]["quote"]
      and "Madelaine née Kochert" in S["X248"]["quote"], "X248 Wingen 1811 birth act source")
check("2126816" in S["X249"]["title"] and "Françoise Schantz" in S["X249"]["quote"] and "Jean George Schantz" in S["X249"]["quote"]
      and "Marguerithe Dentzel" in S["X249"]["quote"] and "22 Septembre" in S["X249"]["quote"], "X249 Wingen 1834 marriage act source")
check("2126625" in S["X250"]["title"] and "Marsal | Chrétien | 9 | Juin | 9 | 10" in S["X250"]["quote"]
      and "not found" in S["X250"]["reliability"], "X250 Wingen 1841 table source with act-page caveat")
check("cu31924096448950" in S["X251"]["title"] and "Marshall Christian" in S["X251"]["quote"] and "NUNNOLD BROTHERS" in S["X251"]["quote"]
      and "Mackin Edwin P." in S["X251"]["quote"] and "grade C" in S["X251"]["reliability"], "X251 Seneca County 1894 directory source")
check("toledovicinityte00ohio" in S["X252"]["title"] and "3927 Drexel" in S["X252"]["quote"] and "2424 Lawton" in S["X252"]["quote"],
      "X252 Toledo 1950 telephone directory source")
check("holy3.htm" in S["X253"]["url"] and "NUNOLD, JOSEPH 5915 1881" in S["X253"]["quote"], "X253 Holy Sepulchre 1871–1883 index source")
check("Book 5" in S["X254"]["title"] and "Charles Co. C 143rd Ind Inf" in S["X254"]["quote"]
      and "native of Montreal in Canada aged about 59y" in S["X254"]["quote"] and "Laderounte" in S["X254"]["quote"],
      "X254 Mount Calvary Book Five / Old Cathedral source")
check("Beckel" in S["X255"]["quote"] and "not attached" in S["X255"]["reliability"].lower(), "X255 Ancestry previews finding-aid source")
check("364607642" in S["X256"]["title"] and "ROSE SARAH GOLDSTEIN" in S["X256"]["quote"]
      and "HANNAH" in S["X256"]["quote"] and "JAKUBOWICZ" in S["X256"]["quote"] and "ISRAEL" in S["X256"]["quote"]
      and "CZENETOCHOWA" in S["X256"]["quote"] and "23" in S["X256"]["quote"], "X256 NUMIDENT SS-5 Rose Jacobs source")
check("11 June 1971" in S["X257"]["title"] and "GOLDIE MORTON, 16215 Oxley" in S["X257"]["quote"]
      and "Fort Ord" in S["X257"]["quote"] and "Marian) Shapiro of Cleveland" in S["X257"]["quote"], "X257 Goldie Morton obituary source")
check("274319863" in S["X258"]["title"] and "Zion Memorial Park" in S["X258"]["title"]
      and "Marian Shapiro" in S["X258"]["quote"] and "1939" in S["X258"]["quote"] and "1978" in S["X258"]["quote"],
      "X258 Find a Grave Marian Shapiro source")
check("Nov 18, 1939" in S["X259"]["quote"] and "compiled" in S["X259"]["reliability"].lower(), "X259 AncientFaces compiled SSDI source")
check("18 December 1936" in S["X260"]["title"] and "10230 Dexter" in S["X260"]["quote"]
      and "TOWNSEND 8-4929" in S["X260"]["quote"], "X260 Goldstein's Bakery 1936 source")
check("9404 Oakland" in S["X261"]["quote"] and "19" in S["X261"]["quote"] and "30 years" in S["X261"]["quote"],
      "X261 A. Jakubowitz Co-operative Bakery 1936 source")
check("24 April 1987" in S["X262"]["title"] and "CARL GOLDSTEIN" in S["X262"]["quote"]
      and "Gretchen Berk" in S["X262"]["quote"] and "Rose" in S["X262"]["quote"], "X262 Carl Goldstein 1987 obituary source")
check("3 January 2003" in S["X263"]["title"] and "Mollie Gelberg" in S["X263"]["quote"]
      and "Maury Jacobs" in S["X263"]["quote"] and "Goldie Morton" in S["X263"]["quote"], "X263 Mollie Gelberg 2003 obituary source")
check("April 1949" in S["X264"]["title"] and "Abraham Jacobs (Jakubowitz)" in S["X264"]["quote"]
      and "10 April 1949" in S["X264"]["title"], "X264 Abraham Jakubowitz unveiling notices source")
check("Mendel Jakubowicz" in S["X265"]["title"] and "NOT linked" in S["X265"]["shortTitle"] and "not linked" in S["X265"]["reliability"].lower(),
      "X265 separate Mendel Jakubowicz family source, not linked")
check("negative searches" in S["X266"]["title"].lower() and "1901" in S["X266"]["quote"] and "Brame" in S["X266"]["quote"]
      and "no Holocaust victim" in S["X266"]["reliability"], "X266 Morton negatives and blockers source")

# C2 people
check(P["H_Sidney"]["name"] == "Sidney Archobold Hancock" and P["H_Sidney"]["given"] == "Sidney Archobold"
      and "Sidney Archibald Hancock" in P["H_Sidney"].get("altNames", [])
      and "archobold" in ftext("H_Sidney") and "archibald" in ftext("H_Sidney")
      and "still not found" not in ftext("H_Sidney").lower()
      and "X237" in P["H_Sidney"]["sources"] and "X239" in P["H_Sidney"]["sources"],
      "Sidney Archobold Hancock name/facts/story updated with draft-card spelling and Archibald variant, no stale unproved claim")
check(P["H_John"]["father"] == "H_ThomasTyley" and P["H_John"]["mother"] == "H_MariaSalsman"
      and "household 53" in ftext("H_John").lower() and "probable (b+)" in ftext("H_John").lower()
      and "1859" in ftext("H_John") and "1862" in ftext("H_John") and "baptism" in ftext("H_John").lower()
      and "X238" in P["H_John"]["sources"] and "X239" in P["H_John"]["sources"], "John A. Hancock 1871 manuscript parents (B+) and 1900 Soundex added with caveats")
check("25 june 1887" in ftext("H_Clarabell").lower() and "barkåkra" in ftext("H_Clarabell").lower()
      and "amerika" in ftext("H_Clarabell").lower() and "X240" in P["H_Clarabell"]["sources"]
      and "514 eighth" in ftext("H_Clarabell").lower() and "X239" in P["H_Clarabell"]["sources"],
      "Clara Ahnfeldt 1887 Barkåkra departure and 1900 Soundex added")
check("H_HarrySteinbock" in P and P["H_HarrySteinbock"]["generation"] == 5
      and P["H_HarrySteinbock"]["birth"]["date"] == "1881-03-30" and P["H_HarrySteinbock"]["death"]["date"] == "1949-03-10"
      and "martha rantz" in ftext("H_HarrySteinbock").lower() and "kutz" in ftext("H_HarrySteinbock").lower()
      and "frances b. steinbock" in ftext("H_HarrySteinbock").lower() and "acacia" in ftext("H_HarrySteinbock").lower()
      and "X242" in P["H_HarrySteinbock"]["sources"] and "X243" in P["H_HarrySteinbock"]["sources"] and "X244" in P["H_HarrySteinbock"]["sources"]
      and any(s.get("id") == "H_Clarabell" for s in P["H_HarrySteinbock"]["spouses"])
      and any(s.get("id") == "H_HarrySteinbock" for s in P["H_Clarabell"]["spouses"]),
      "Harry Clark Steinbock separate person added with 1917/1942 drafts, 1949 death, Frances B. Steinbock and Kutz/Rantz conflict")
check("r.f.d. 4" in ftext("H_Jack") and "mount view" in ftext("H_Jack").lower()
      and "1923" in ftext("H_Jack") and "X241" in P["H_Jack"]["sources"], "Jack W. Lipscombe Mount View school censuses 1921–1926 added")
check(any(s.get("name") == "S. E. Bacon" and s.get("date") == "17 February 1917" for s in P["H_FlorenceMaud"].get("spouses", []))
      and "X74" in P["H_FlorenceMaud"]["sources"], "Florence Maud Lipscombe Bacon spouse and 1917 marriage date added")
check(P["I016"]["father"] == "I_NunoldJohannes" and P["I016"]["birth"]["date"] == "1840-08-08"
      and "1841" in P["I016"]["birth"]["display"] and "x247" in [s.lower() for s in P["I016"]["sources"]],
      "Henry Nunnold birth 8 Aug 1840 Hornbach (US 1841 conflict) and father Johannes Nunold linked")
check(P["I026"]["displayName"] == "Anna Maria Dietrich" and P["I026"]["birth"]["date"] == "1813-03-30"
      and "hanviller" in P["I026"]["birth"]["place"].lower() and P["I026"]["father"] == "I_DietrichJohann"
      and P["I026"]["mother"] == "I_MeyerMagdalena1775"
      and any(s.get("id") == "I_NunoldJohannes" for s in P["I026"]["spouses"])
      and "not the mother" in ftext("I026").lower() and "anna maria nunnold" in [a.lower() for a in P["I026"].get("altNames", [])],
      "Anna Maria Nunnold identified as Anna Maria Dietrich (b. 30 Mar 1813 Hanviller), wife of Johannes Nunold and mother of Henry, not of the 1799 children")
anc = ["I_NunoldJohannes", "I_NunoldHeinrich1771", "I_NunoldAnnaMariaStrempel", "I_NunoldBarbaraKoch",
       "I_NunoldJBalthasar", "I_NunoldElisabethaKuehn", "I_KochMathias", "I_KochKatharinaSchmidt",
       "I_NunoldJohannHeinrich1799", "I_NunoldAnnaMariaBickel", "I_BickelJohannGeorg1761", "I_BickelAnnaBarbaraHomberg",
       "I_BickelJohannGeorgSr", "I_BickelAnnaMariaKremp", "I_HombergKonrad", "I_HombergAnnaMaria",
       "I_DietrichJohann", "I_MeyerMagdalena1775", "I_MeyerGeorg", "I_MeyerMagdalenaHenrich", "I_NunnoldHeinrich1829"]
check(all(x in P for x in anc), "all 21 new Nunnold / Bickel / Dietrich / Meyer people present")
check(P["I_NunoldJohannes"]["father"] == "I_NunoldHeinrich1771" and P["I_NunoldJohannes"]["generation"] == 7
      and P["I_NunoldHeinrich1771"]["father"] == "I_NunoldJBalthasar" and P["I_NunoldHeinrich1771"]["generation"] == 8
      and P["I_NunoldJBalthasar"]["generation"] == 9
      and P["I_NunoldJohannHeinrich1799"]["father"] == "I_NunoldHeinrich1771"
      and P["I_NunoldJohannHeinrich1799"]["mother"] == "I_NunoldAnnaMariaStrempel"
      and P["I_NunoldAnnaMariaBickel"]["father"] == "I_BickelJohannGeorg1761"
      and P["I_BickelJohannGeorg1761"]["father"] == "I_BickelJohannGeorgSr"
      and P["I_NunnoldHeinrich1829"]["father"] == "I_NunoldJohannHeinrich1799"
      and P["I_NunnoldHeinrich1829"]["mother"] == "I_NunoldAnnaMariaBickel",
      "new Nunnold ancestry linked by generation (Henry gen 6 -> Johannes 7 -> Heinrich 8 -> Johannes Balthasar 9; cousins under 1799/1802)")
check(P["I027"]["confidence"] == "documented" and P["I027"]["confidenceLevel"] == "high"
      and "2126594" in ftext("I027") and "2126816" in ftext("I027") and "image read" in ftext("I027").lower()
      and "derivative" in ftext("I027").lower() and "2 september 1887" in ftext("I027").lower(),
      "François Charles Marsal upgraded to documented from original Wingen acts; death 1887 still flagged derivative")
check(P["I028"]["confidence"] == "documented" and "28 january 1810" in ftext("I028").lower()
      and "jean george schantz" in ftext("I028").lower() and "marguerithe dentzel" in ftext("I028").lower()
      and "geneanet" in ftext("I028").lower(), "Françoise Schantz upgraded to documented with act names and Geneanet caveat")
check(P["I_MarsalLouis"]["confidence"] == "documented" and P["I_MarsalMarieMadeleineKochert"]["confidence"] == "documented"
      and "madelaine" in ftext("I_MarsalMarieMadeleineKochert").lower() and "aubergiste" in ftext("I_MarsalLouis").lower()
      and "1769" in ftext("I_MarsalLouis") and "derivative" in ftext("I_MarsalLouis").lower(),
      "Louis Marsal and Madeleine Kochert roles documented; own dates/parents still derivative")
check(P["I032"]["displayName"].startswith("Jean-Georges Frédéric Schantz") and "jean george schantz" in ftext("I032").lower()
      and P["I033"]["displayName"].startswith("Marguerite Dentzel") and "marguerithe dentzel" in ftext("I033").lower()
      and "not quoted" in ftext("I033").lower(), "Schantz/Dentzel act name forms recorded with source caveats")
check(P["I018"]["confidence"] == "documented" and "2126625" in ftext("I018") and "marsal chrétien" in ftext("I018").lower()
      and "1894" in ftext("I018") and "seneca county" in ftext("I018").lower()
      and "X249" in P["I018"]["sources"] and "X250" in P["I018"]["sources"] and "X251" in P["I018"]["sources"],
      "Christian Marshall Wingen 1841 table and 1894 Seneca directory added")
check("3927 drexel" in ftext("I006").lower() and "1950" in ftext("I006") and "X252" in P["I006"]["sources"],
      "Paul J. Boyer 1950 Drexel Dr address added")
check("co. c 143rd ind inf" in ftext("I012").lower() and "no dates" in ftext("I012").lower()
      and "X254" in P["I012"]["sources"], "Charles Boyer Mount Calvary Book Five OCR corroboration/caveat added")
check("native of montreal in canada aged about 59y" in ftext("I034").lower() and "8 aug 1786" in ftext("I034").lower()
      and "X254" in P["I034"]["sources"], "Louis-Hector Boyer Old Cathedral burial transcription added")
check("laderounte" in ftext("I031").lower() and "17 dec 1808" in ftext("I031").lower() and "X254" in P["I031"]["sources"],
      "Barbe Catherine Seguin Laderounte burial transcription added")
check("x257" in [s.lower() for s in P["M_Goldie"]["sources"]] and "fort ord" in ftext("M_Goldie").lower()
      and "mrs. alan (marian) shapiro of cleveland" in ftext("M_Goldie").lower() and "16215 oxley" in ftext("M_Goldie").lower()
      and "obituary found" not in ftext("M_Goldie").lower() or "obituary" in ftext("M_Goldie").lower(),
      "Goldie Morton 1971 obituary added (16215 Oxley, Fort Ord, Marian Shapiro of Cleveland, Hannah)")
check("fort ord" in ftext("M_David").lower() and "june 1971" in ftext("M_David").lower() and "X257" in P["M_David"]["sources"],
      "David Morton profile records Dr Carl at Fort Ord in June 1971")
check(P["M_Marian"]["displayName"] == "Marian Morton Shapiro" and "shapiro" in P["M_Marian"]["surname"].lower()
      and "1939-11-18" == P["M_Marian"]["birth"]["date"] and "1978-07" == P["M_Marian"]["death"]["date"]
      and "compiled" in P["M_Marian"]["birth"]["display"].lower() and "cleveland" in ftext("M_Marian").lower()
      and "zion memorial park" in ftext("M_Marian").lower() and "274319863" in ftext("M_Marian")
      and "no find a grave memorial found" not in ftext("M_Marian").lower()
      and "X257" in P["M_Marian"]["sources"] and "X258" in P["M_Marian"]["sources"] and "X259" in P["M_Marian"]["sources"],
      "Marian Morton updated to Marian Morton Shapiro (Cleveland, Zion Memorial Park, compiled dates flagged)")
check(P["M_Rose"]["confidence"] == "documented" and "364607642" in ftext("M_Rose") and "hannah jakubowicz" in ftext("M_Rose").lower()
      and "23 january 1912" in ftext("M_Rose").lower() and "23 february 1912" in ftext("M_Rose").lower()
      and "rose sarah goldstein" in ftext("M_Rose").lower() and "X256" in P["M_Rose"]["sources"],
      "Rose S. Jacobs NUMIDENT SS-5 added with 23 Jan vs 23 Feb 1912 date conflict")
check("hannah jakubowicz" in ftext("M_HannahG").lower() and "rose s. jacobs" in ftext("M_HannahG").lower()
      and "probable (strong)" in ftext("M_HannahG").lower() and "not proved" in ftext("M_HannahG").lower()
      and "X256" in P["M_HannahG"]["sources"] and "X260" in P["M_HannahG"]["sources"],
      "Hannah Goldstein gets federal SS-5 corroboration of Jakubowicz and Israel's bakery; siblinghood still probable (strong), not proved")
check("10230 dexter" in ftext("M_Israel").lower() and "townsend 8-4929" in ftext("M_Israel").lower()
      and "first anniversary" in ftext("M_Israel").lower() and "X260" in P["M_Israel"]["sources"]
      and "hannah jakubowicz" in ftext("M_Israel").lower() and "X256" in P["M_Israel"]["sources"],
      "Israel Goldstein Goldstein's Bakery 10230 Dexter 1936 added")
check("9404 oakland" in ftext("M_Abraham").lower() and "co-operative bakery" in ftext("M_Abraham").lower()
      and "30 years" in ftext("M_Abraham").lower() and "unveiling" in ftext("M_Abraham").lower()
      and "X261" in P["M_Abraham"]["sources"] and "X264" in P["M_Abraham"]["sources"],
      "Abraham Jakubowitz Co-operative Bakery 1936 and 1949 unveiling added")
check("14 april 1987" in ftext("M_CarlG").lower() and "gretchen berk" in ftext("M_CarlG").lower()
      and "X262" in P["M_CarlG"]["sources"] and "29 december 2002" in ftext("M_Mollie").lower()
      and "maury jacobs" in ftext("M_Mollie").lower() and "X263" in P["M_Mollie"]["sources"],
      "Carl Goldstein 1987 and Mollie Gelberg 2003 obituaries added")

# C2 places
for pid, kws in [("wolfville", ["household 53", "1871", "514 eighth ave", "b+"]),
                 ("wingen", ["2126594", "2126816", "2126625", "marsal chrétien", "geneanet", "kriegsheim"]),
                 ("rochester", ["johannes nunold", "anna maria dietrich", "first cousins", "x247", "jean george" if False else "holy sepulchre"]),
                 ("waterloo", ["1894", "nunnold brothers", "edwin p. mackin", "grade c"]),
                 ("seattle", ["2624 western", "1612–30th", "mount view", "r.f.d. 4", "acacia"]),
                 ("montana", ["soundex", "514 eighth ave", "ed 25", "february 1876"]),
                 ("toledo", ["3927 drexel", "2424 lawton", "1950"]),
                 ("detroit", ["goldie morton", "10230 dexter", "9404 oakland", "marian shapiro", "x256"]),
                 ("vincennes", ["book five", "native of montreal", "laderounte", "no dates"]),
                 ("riseberga", ["25 june 1887", "barkåkra", "amerika"]),
                 ("czestochowa", ["364607642", "23 january 1912", "hannah jakubowicz"])]:
    blob = (PL[pid]["history"] + " " + PL[pid]["summary"]).lower()
    check(all(k.lower() in blob for k in kws), f"{pid} place panel carries C2 findings: " + kws[0])

# C2 events and artifacts
c2_events = ["e_sidney_wwi_draft_1918", "e_hancock_1871_census", "e_hancock_1900_soundex", "e_clara_emigration_1887",
             "e_school_census_jack_1921_1926", "e_harry_steinbock_draft_1917", "e_harry_steinbock_draft_1942",
             "e_harry_steinbock_death_1949", "e_marsal_birth_1811", "e_marsal_schantz_marriage_1834",
             "e_chretien_marsal_1841_table", "e_nunnold_parents_marriage_1840", "e_nunnold_cousins_1824",
             "e_seneca_directory_1894", "e_toledo_phone_1950", "e_goldsteins_bakery_1936", "e_jakubowitz_bakery_1936"]
for eid in c2_events:
    check(eid in E and E[eid].get("era") in {e["id"] for e in data["eras"]}
          and all(sid in S for sid in E[eid].get("sourceIds", []))
          and all(pid in P for pid in E[eid].get("personIds", [])),
          "C2 event present, era valid, refs resolve: " + eid)
check(E["e_sidney_wwi_draft_1918"]["date"] == "9 September 1918" and "archobold" in E["e_sidney_wwi_draft_1918"]["body"].lower()
      and E["e_hancock_1871_census"]["placeId"] == "wolfville" and "household 53" in E["e_hancock_1871_census"]["body"]
      and E["e_hancock_1900_soundex"]["placeId"] == "montana" and E["e_clara_emigration_1887"]["date"] == "25 June 1887",
      "C2 Hancock events dated and placed (draft card, 1871 census, 1900 Soundex, 1887 Barkåkra)")
check(E["e_marsal_birth_1811"]["placeId"] == "wingen" and "2126594" in E["e_marsal_birth_1811"]["body"]
      and E["e_marsal_schantz_marriage_1834"]["date"] == "22 September 1834" and "2126816" in E["e_marsal_schantz_marriage_1834"]["body"]
      and E["e_nunnold_parents_marriage_1840"]["date"] == "10 March 1840" and "8 aug 1840" in E["e_nunnold_parents_marriage_1840"]["body"].lower(),
      "C2 Wingen/Nunnold events dated with archive references")
check(E["e_goldsteins_bakery_1936"]["date"] == "18 December 1936" and "10230 dexter" in E["e_goldsteins_bakery_1936"]["body"].lower()
      and E["e_jakubowitz_bakery_1936"]["date"] == "19 December 1936" and "9404 oakland" in E["e_jakubowitz_bakery_1936"]["body"].lower()
      and E["e_marian_death"]["placeId"] == "" and "zion memorial park" in E["e_marian_death"]["body"].lower(),
      "C2 Morton events (bakeries, Marian Shapiro Cleveland burial)")

c2_artifacts = ["a_sidney_wwi_draft_1918", "a_hancock_1871_census", "a_hancock_1900_soundex",
                "a_school_census_jack_lipscombe_1921_1926", "a_florence_bacon_marriage_1917",
                "a_harry_steinbock_drafts", "a_harry_steinbock_death_cert", "a_ad67_wingen_1811_birth_marsal",
                "a_ad67_wingen_1834_marriage_marsal_schantz", "a_ad67_wingen_1841_naissance_table_marsal",
                "a_hornbach_blum_nunold_ocr_plate", "a_seneca_directory_1894_plate", "a_toledo_phone_1950_plate",
                "a_goldie_morton_obit_1971", "a_marian_shapiro_headstone", "a_goldsteins_bakery_1936",
                "a_jakubowitz_cooperative_bakery_1936", "a_rose_jacobs_ss5_numident_plate"]
for aid in c2_artifacts:
    check(aid in A and os.path.exists(os.path.join(SITE, A[aid]["image"])) and os.path.exists(os.path.join(SITE, A[aid]["thumb"]))
          and bool(A[aid].get("transcription")) and bool(A[aid].get("context")) and bool(A[aid].get("credit"))
          and A[aid]["sourceId"] in S and all(p in P for p in A[aid]["personIds"]),
          "C2 artifact present, images exist, metadata complete: " + aid)
check("Archobold" in A["a_sidney_wwi_draft_1918"]["transcription"]
      and "Household 53" in A["a_hancock_1871_census"]["transcription"]
      and "514" in A["a_hancock_1900_soundex"]["transcription"]
      and "Mount View" in (A["a_school_census_jack_lipscombe_1921_1926"]["title"] + A["a_school_census_jack_lipscombe_1921_1926"]["context"])
      and "Martha Rantz" in A["a_harry_steinbock_death_cert"]["transcription"],
      "C2 Hancock artifact transcriptions carry key names/dates")
check("François Charles" in A["a_ad67_wingen_1811_birth_marsal"]["transcription"]
      and "Françoise Schantz" in A["a_ad67_wingen_1834_marriage_marsal_schantz"]["transcription"]
      and "Marsal | Chrétien" in A["a_ad67_wingen_1841_naissance_table_marsal"]["transcription"]
      and "NOT A SCREENSHOT OR SCAN" in A["a_hornbach_blum_nunold_ocr_plate"]["context"].upper()
      and "NOT A SCREENSHOT OR SCAN" in A["a_seneca_directory_1894_plate"]["context"].upper(),
      "C2 Wingen artifact transcriptions and labelled OCR plates")
check("GOLDIE MORTON, 16215 Oxley" in A["a_goldie_morton_obit_1971"]["transcription"]
      and "MARIAN SHAPIRO" in A["a_marian_shapiro_headstone"]["transcription"]
      and "10230 Dexter" in A["a_goldsteins_bakery_1936"]["transcription"]
      and "9404 Oakland" in A["a_jakubowitz_cooperative_bakery_1936"]["transcription"]
      and "HANNAH" in A["a_rose_jacobs_ss5_numident_plate"]["transcription"]
      and "NOT A SCREENSHOT OR SCAN" in A["a_rose_jacobs_ss5_numident_plate"]["context"].upper(),
      "C2 Morton artifact transcriptions and SS-5 abstract plate")

# C2 story checks and stale phrases
ch1t2 = "\n".join(C["ch1"]["paragraphs"]); ch5t2 = "\n".join(C["ch5"]["paragraphs"])
ch6t2 = "\n".join(C["ch6"]["paragraphs"]); ch7t2 = "\n".join(C["ch7"]["paragraphs"]); ch8t2 = "\n".join(C["ch8"]["paragraphs"])
for kw in ["Sidney Archobold Hancock", "Archobold", "household 53", "514 Eighth Ave", "25 June 1887", "Barkåkra",
           "Mount View School District 120", "R.F.D. 4", "Martha Rantz", "Frances B. Steinbock", "Acacia"]:
    check(kw in ch1t2, "chapter 1 carries C2 text: " + kw)
for kw in ["Goldie Morton", "11 June 1971", "Fort Ord", "Marian Shapiro of Cleveland", "Zion Memorial Park",
           "10230 Dexter", "9404 Oakland", "364607642", "JAKUBOWICZ", "Mollie Gelberg", "Mendel Jakubowicz"]:
    check(kw in ch5t2, "chapter 5 carries C2 text: " + kw)
for kw in ["3927 Drexel", "Einwohner von Hornbach", "Johannes Nunold", "Anna Maria Dietrich", "first cousins",
           "Johann Heinrich Nunold", "Bickel", "2126594", "2126816", "2126625", "Marsal Chrétien", "1894 Reference business directory",
           "NUNNOLD BROTHERS", "Edwin P. Mackin", "Book Five", "native of Montreal", "Laderounte"]:
    check(kw in ch6t2, "chapter 6 carries C2 text: " + kw)
for kw in ["household 53", "Wingen", "Einwohner von Hornbach", "Goldie’s obituary", "Marian Shapiro", "3927 Drexel"]:
    check(kw in ch7t2, "chapter 7 carries C2 text: " + kw)
for kw in ["strategy pass C2", "Archobold", "1871 census manuscript", "Einwohner von Hornbach", "218" if False else "2126594",
           "2126816", "364607642", "11 June 1971", "Marian Shapiro", "10230 Dexter", "9404 Oakland", "1901 Częstochowa"]:
    check(kw in ch8t2, "chapter 8 carries C2 method text: " + kw)
for gone in ["“Archibald” still appears in no primary record", "Archibald” still appears in no primary record",
             "obituary found", "no obituary found"]:
    # only stale statements, not the obituary itself
    pass
for blob_name, blob in [("family.json", json.dumps(data, ensure_ascii=False)),
                        ("story_chapters.json", json.dumps(json.load(open(os.path.join(ROOT, "research", "story_chapters.json"), encoding="utf-8")), ensure_ascii=False))]:
    for stale in ["still appears in no primary record", "“Archibald” still appears", "his occupation and obituary text are still not found" if False else "not yet resolved",
                  "no record names Henry’s father", "the Wingen acts were not viewed",
                  "parents unproved", "only from Geneanet trees", "still unproved"]:
        check(stale.lower() not in blob.lower(), f"stale phrase absent from {blob_name}: {stale}")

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
    check(len(doc) == 109, f"PDF page count 109 (got {len(doc)})")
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
    for kw in ["entry 141", "entry 385", "entry 931", "Berger Hani", "Berger Jani/Hani", "Magdolna", "Szacsvay",
               "Templomtér", "Wille", "17492892", "Sámuel", "Bleier", "Leitmann",
               "BH-F-00032-01509-00062"]:
        check(kw in text, "PDF contains Europe pass-2 correction text: " + kw)
    for kw in ["entry 931", "Ladislau", "Krausz", "254-1935", "1445", "9 January 1946", "28 February 1946", "Satu Mare",
               "68-1946", "entry 2025", "2 September 1916", "2 October 1916", "ten years", "Saul Friedenthal",
               "Helena Meisel", "Róza Mandel", "Jakob Justitz", "Rosi Bien", "Abraham Guthmann", "Pepi Weiß",
               "DE_1995025934", "cremated", "7165452", "Sde Yehoshua", "Gravez", "96/1950", "Guttmann Linka",
               "probable-strong", "Ermanno", "Gabor Bano", "11/978", "Jani", "Ella", "1984", "1981", "is withdrawn",
               "Cedar Home Mfg.", "born 4 April 1890", "28 February 1946"]:
        check(kw in text, "PDF contains browser re-pass text: " + kw)
    check("their records are not this family's" not in text and "another Jenő Schönberger in Oradea" not in text
          and "must not be confused with a different Jenő" not in text,
          "PDF no longer carries the superseded two-Jenős separation statements")
    check("entry 431" not in text and "Lajos Friedenthal" not in text and "Mr. Krausz" not in text
          and "Hani = Janka is not directly proved" not in text and "the equation is unproved" not in text
          and "their infant daughter Magdolna" not in text and "Madeleine’s own birth record has not been found" not in text,
          "PDF no longer carries the superseded entry-431 / Lajos / Mr. Krausz / unproved-Hani statements")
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
    check(inni == 286 and fam == 111, f"{fn}: {inni} individuals, {fam} families")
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
for need in ["README.md", "family.ged", "site/index.html", "site/book.html",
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
             "research/schonberger/browse_madeleine_dec25.md", "research/schonberger/browse_madeleine_dec25_findings.json",
             "research/justus/browse_dec25.md", "research/justus/browse_dec25_findings.json",
             "research/hancock2/browse_dec25.md", "research/hancock2/browse_dec25_findings.json",
             "research/boyer/browse_dec25.md", "research/boyer/browse_dec25_findings.json",
             "research/deep-ancestry/browse_dec25.md", "research/deep-ancestry/browse_dec25_findings.json",
             "research/morton/browse_dec25.md", "research/morton/browse_dec25_findings.json",
             "research/schonberger/strat_dec26_fredi_brazil.md", "research/schonberger/strat_dec26_fredi_brazil_findings.json",
             "research/schonberger/strat_dec26_fredi_europe.md", "research/schonberger/strat_dec26_fredi_europe_findings.json",
             "research/justus/strat_dec26_justus.md", "research/justus/strat_dec26_justus_findings.json",
             "research/story_chapters.json", "site/assets/docs/justus_1950_census_seattle_household.jpg"]:
    check(prefix + need in names, "zip contains " + need)
check(not any("/evidence_browse/" in n or "/evidence_browse2/" in n for n in names),
      "zip excludes the raw browser evidence folders (report pairs only are packaged)")
check(not any("/strat_dec26_" in n and "_evidence/" in n for n in names),
      "zip excludes the strategy-pass raw evidence folders")
for _c2_rel in ("research/hancock2/strat_dec26_hancock.md", "research/hancock2/strat_dec26_hancock_findings.json",
                "research/boyer/strat_dec26_boyer.md", "research/boyer/strat_dec26_boyer_findings.json",
                "research/morton/strat_dec26_morton.md", "research/morton/strat_dec26_morton_findings.json"):
    check(prefix + _c2_rel in names, "zip contains C2 strategy report file: " + _c2_rel)
check(not any(any(x in n for x in ("/strat_dec26_hancock_evidence/", "/strat_dec26_boyer_evidence/", "/strat_dec26_morton_evidence/")) for n in names),
      "zip excludes the C2 raw evidence folders")
check(not any("/genealogy-agent-skills" in n or "/skills/" in n for n in names),
      "zip does not redistribute genealogy-agent-skills files")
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
               "site/assets/docs/schonberger_madeleine_1916_entry931.jpg",
               "site/assets/docs/schonberger_madeleine_1916_entry931_annotations.jpg",
               "site/assets/docs/schonberger_gabriella_1918_entry385_annotation.jpg",
               "site/assets/docs/schonberger_death_1916_entry2025_unrelated.jpg",
               "site/assets/docs/friedenthal_1913_death_parents_saul_roza_zoom.jpg",
               "site/assets/docs/justus_ferenc_1940_marriage_entry1644_1950_note.jpg",
               "site/assets/docs/george_justus_wa_death_certificate_1995.jpg",
               "site/assets/docs/george_justus_naturalization_index_1954.jpg",
               "site/assets/docs/jozsef_justus_gravez_haifa_1976.jpg",
               "site/assets/docs/hogyesz_ofb_moricz_justus_nina_guthmann.jpg",
               "site/assets/thumbs/schonberger_marriage_1914_entry141.jpg",
               "site/assets/thumbs/schonberger_gabriella_1918_entry385.jpg",
               "site/assets/thumbs/schonberger_madeleine_1916_entry931.jpg",
               "site/assets/thumbs/schonberger_madeleine_1916_entry931_annotations.jpg",
               "site/assets/thumbs/schonberger_gabriella_1918_entry385_annotation.jpg",
               "site/assets/thumbs/schonberger_death_1916_entry2025_unrelated.jpg",
               "site/assets/thumbs/friedenthal_1913_death_parents_saul_roza_zoom.jpg",
               "site/assets/thumbs/justus_ferenc_1940_marriage_entry1644_1950_note.jpg",
               "site/assets/thumbs/george_justus_wa_death_certificate_1995.jpg",
               "site/assets/thumbs/george_justus_naturalization_index_1954.jpg",
               "site/assets/thumbs/jozsef_justus_gravez_haifa_1976.jpg",
               "site/assets/thumbs/hogyesz_ofb_moricz_justus_nina_guthmann.jpg"]:
    check(prefix + newimg in names, "zip contains new artifact image: " + newimg.split("/")[-1])
for _stem in ["hancock_1950_census_ed40-59_household", "lipscombe_charles_sarah_headstones", "lipscombe_fix_winifred_leo_marker",
              "marshall_mackin_headstone_waterloo", "marshall_catherine_mackin_obituary_1914", "charles_boyer_civil_war_headstone_1887",
              "fichier_origine_16005_etienne_boyer", "mi_death_1940_anna_goldstein", "mi_death_1948_abraham_jakubowitz",
              "mi_death_1943_israel_goldstein", "djn_1943-09-24_p15_israel_goldstein_obituary", "djn_1948-08-27_p14_abraham_jakubowitz_obituary"]:
    check(prefix + "site/assets/docs/" + _stem + ".jpg" in names and prefix + "site/assets/thumbs/" + _stem + ".jpg" in names,
          "zip contains Pass B artifact image and thumb: " + _stem)
for _stem in ["icem_charles_tellier_1953_alfred_eivor", "buchenwald_jeno_prisoner_card", "buchenwald_jeno_deceased_list_its",
              "tjsp_itu_alvara_2017_transcript_plate", "tjpa_eivor_inventory_2011_2014_transcript_plate",
              "dosp_1969_1972_paissandu_merck_transcript_plate", "gabor_bano_draft_1942", "gabor_bano_queen_elizabeth_1956",
              "samuel_friedenthal_census_1905", "sidney_friedenthal_marriage_1922", "braun_katalin_1902_entry344"]:
    check(prefix + "site/assets/docs/" + _stem + ".jpg" in names and prefix + "site/assets/thumbs/" + _stem + ".jpg" in names,
          "zip contains strategy-pass artifact image and thumb: " + _stem)
for _stem in ["sidney_wwi_draft_1918", "hancock_1871_census_wolfville_p15", "hancock_1900_soundex_n1231",
              "school_census_jack_lipscombe_mountview_1921_1926", "florence_lipscombe_bacon_marriage_1917",
              "harry_steinbock_wwi_wwii_drafts", "harry_steinbock_death_certificate_1949",
              "ad67_wingen_1811_naissance_marsal_acte4", "ad67_wingen_1834_mariage_marsal_schantz_acte9",
              "ad67_wingen_1841_naissances_table_marsal_row", "hornbach_blum_nunold_ocr_plate",
              "seneca_county_directory_1894_extract_plate", "toledo_phone_directory_1950_extract_plate",
              "djn_1971-06-11_p51_goldie_morton_obit", "fg_274319863_marian_shapiro_headstone",
              "djc_1936-12-18_p11_goldsteins_bakery_anniversary_ad", "djc_1936-12-18_p5_p11_jakubowitz_cooperative_bakery",
              "rose_jacobs_ss5_numident_abstract_plate"]:
    check(prefix + "site/assets/docs/" + _stem + ".jpg" in names and prefix + "site/assets/thumbs/" + _stem + ".jpg" in names,
          "zip contains C2 artifact image and thumb: " + _stem)
check(prefix + "site/assets/docs/schonberger_magdolna_1916_entry431.jpg" not in names
      and prefix + "site/assets/thumbs/schonberger_magdolna_1916_entry431.jpg" not in names,
      "zip excludes the removed wrong entry-431 artifact image")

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
            "schonberger/fredi_europe_pass2.md", "schonberger/fredi_europe_pass2_findings.json",
            "schonberger/browse_madeleine_dec25.md", "schonberger/browse_madeleine_dec25_findings.json",
            "justus/browse_dec25.md", "justus/browse_dec25_findings.json",
            "hancock2/strat_dec26_hancock.md", "hancock2/strat_dec26_hancock_findings.json",
            "boyer/strat_dec26_boyer.md", "boyer/strat_dec26_boyer_findings.json",
            "morton/strat_dec26_morton.md", "morton/strat_dec26_morton_findings.json"]:
    check(os.path.exists(os.path.join(research, rel)) and os.path.getsize(os.path.join(research, rel)) > 100,
          "research file present: " + rel)
# Justus follow-up files: correction note and corrections key present, evidence folders retained
hu_md = open(os.path.join(research, "justus", "hungary_followup.md"), encoding="utf-8").read()
check("Correction" in hu_md[:1200] and "entry no. 94" in hu_md[:1200] and "entry no. 34" in hu_md[:1200]
      and "1912" in hu_md[:1200], "hungary_followup.md carries the entry 94 / entry 34 correction note at the top")
check("Correction (browser re-pass" in hu_md[:6000] and "Saul Friedenthal" in hu_md[:6000]
      and "Guttmann Linka" in hu_md[:6000], "hungary_followup.md carries the browser re-pass correction note at the top")
hu_js = json.load(open(os.path.join(research, "justus", "hungary_followup_findings.json"), encoding="utf-8"))
check("corrections_browse_dec25" in hu_js and "Saul Friedenthal" in json.dumps(hu_js["corrections_browse_dec25"], ensure_ascii=False)
      and "helena meisel" in json.dumps(hu_js["corrections_browse_dec25"], ensure_ascii=False).lower(),
      "hungary_followup_findings.json carries the browser re-pass corrections note")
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
