# -*- coding: utf-8 -*-
"""25 December 2026 browser re-pass corrections ("Pass A").

Imported by fd_build.py after fd_fredi.py. Applies the corrections and additions
from the two browser re-pass reports:

  research/schonberger/browse_madeleine_dec25.md  (+ findings JSON, evidence_browse2/)
  research/justus/browse_dec25.md                 (+ findings JSON, evidence_browse/)

Part 1 (Schönberger / Madeleine):
  - Madeleine's own birth entry is Oradea entry 931 (book ...00059, printed p. 236):
    born 2 September 1916, registered 3 October 1916; Magdolna = Madeleine.
  - Three Romanian marginal notes: Ladislau Krausz (m. 7 May 1935 Oradea; divorced
    9 January 1946); George Justus (m. 28 February 1946, Satu Mare, act 68-1946).
  - J_Magdolna removed (merged into Madeleine). Death index row 26 Nov 1916 is
    entry 2025, Mrs Mihály Schönberger née Klein Magdolna, aged 73 — unrelated.
  - J_LadislauKrausz added; J_Marta, J_Janka, J_Gabriella, J_Jeno updated.
  - Yizkor "Ella" = Gabriella; "Imre" probable brother only; 1984 Yizkor mislabel.

Part 2 (Justus / Friedenthal / Goitein):
  - Rafael Friedenthal's father is Saul Friedenthal (not Lajos); OFB mother
    Helena Meisel conflicts with Róza Mandel — both preserved.
  - Móricz & Nina's parents and grandparents from the Hőgyész OFB; Hermann Justus
    added; marriage 12 Dec 1882 event.
  - Sándor Jusztusz is not a brother; Ferenc's 1940 court annotation & witness
    signature; George's WA death certificate, 1954 naturalization, cremation;
    Georges 1948 ambiguity; József Haifa burial; Verona burial; Janos→Roberto
    probable-strong; Ermanno and Gabor Bano added from CDEC.
"""
from fd_core import people, sources, source_ids, add_person
from fd_places_events import places, events
from fd_artifacts import artifacts


def _spouse(a, b, date='', place='', note='', confidence=None):
    for x, y in ((a, b), (b, a)):
        if x not in people or y not in people:
            continue
        found = False
        for sp in people[x].get('spouses', []):
            if sp.get('id') == y:
                sp['name'] = people[y].get('displayName', sp.get('name', ''))
                sp['date'] = date
                sp['place'] = place
                sp['note'] = note
                if confidence:
                    sp['confidence'] = confidence
                found = True
                break
        if not found:
            entry = {'id': y, 'name': people[y].get('displayName', y), 'date': date, 'place': place, 'note': note}
            if confidence:
                entry['confidence'] = confidence
            people[x].setdefault('spouses', []).append(entry)


def _set_event(eid, **kw):
    for e in events:
        if e['id'] == eid:
            e.update(kw)
            return e
    raise SystemExit('event not found: ' + eid)


def _upd_source(sid, **kw):
    for s in sources:
        if s['id'] == sid:
            s.update(kw)
            return s
    raise SystemExit('source not found: ' + sid)


def _upd_artifact(aid, **kw):
    for a in artifacts:
        if a['id'] == aid:
            a.update(kw)
            return a
    raise SystemExit('artifact not found: ' + aid)


def _place(pid):
    for p in places:
        if p['id'] == pid:
            return p
    raise SystemExit('place not found: ' + pid)


# ===========================================================================
# 1. New sources X168–X183 (16 sources)
# ===========================================================================
browse_sources = [
    {'id': 'X168',
     'shortTitle': 'Oradea birth entry 931, marginal annotations (Romanian) — married Ladislau Krausz 7 May 1935 (act 254-1935); divorced 9 January 1946 (judgment 1445); married George Justus at Satu Mare 28 February 1946 (act 68-1946)',
     'title': 'Oradea civil birth register, book BH-F-00032-01509-00059, entry 931 (Magdolna, born 2 September 1916), column 10 “Utólagos bejegyzések” — three Romanian marginal annotations naming Ladislau Krausz and George Justus',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal; Oradea civil registration book BH-F-00032-01509-00059, entry 931 (cid 9919011); original register image read',
     'date': 'annotations 1935–1946; read 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919011',
     'type': 'civil birth register marginal annotations (original image read)',
     'reliability': 'primary civil-register annotations read directly from the facing page; the underlying marriage act 254/1935, divorce judgment 1445/1946 and Satu Mare marriage act 68/1946 were not viewed',
     'accessed': '2026-12-25',
     'quote': 'Entry 931, facing page, column 10 “Utólagos bejegyzések”, three notes in blue ink, each signed by a delegated civil-status officer: (1) “Căsătorită cu Ladislau Krausz în comuna Oradea la 7 Maiu 1935. Actul No. 254-1935, la 9 Maiu 1935.” = married to Ladislau Krausz at Oradea on 7 May 1935; act no. 254-1935, entered 9 May 1935. (2) “Căsătoria s’a desfăcut prin sentința de divorț No. 1445 a Tribunalului Oradea Mare, Secția II-a, la 9 Ianuarie 1946.” = marriage dissolved by divorce judgment no. 1445 of the Tribunal of Oradea Mare, Section II, on 9 January 1946. (3) “Căsătorită cu George Justus în comuna Satu-Mare, la 28 Februarie 1946. Act. No. 68-1946, la 4 Martie 1946.” = married to George Justus at Satu Mare on 28 February 1946; act no. 68-1946, entered 4 March 1946. (The name is written “George Justus” in the Romanian register.) Crops: research/schonberger/evidence_browse2/magdolna_birth931_annot_top.png, magdolna_birth931_annotations.png. The underlying acts (254/1935, 1445/1946, 68/1946) were not viewed.'},
    {'id': 'X169',
     'shortTitle': 'Oradea death register 1916, entry 2025 (book BH-F-00032-01509-00072, printed p. 234) — Mrs Mihály Schönberger née Klein Magdolna, aged 73, died 26 November 1916 — unrelated to Madeleine',
     'title': 'Oradea civil death register, 1916, book BH-F-00032-01509-00072, printed page 234, entry (Folyó szám) 2025: Schönberger Mihályné née Klein Magdolna, aged 73, wife of Schönberger Mihály and daughter of the late Klein Farkas — image read',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal; Oradea civil registration book BH-F-00032-01509-00072 (descopera_00072_part05.pdf p. 27 = printed p. 234; cid 9919030); original register image read',
     'date': 'died 26 November 1916, registered 27 November 1916; read 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919030',
     'type': 'civil death register (original image read)',
     'reliability': 'primary civil-register image read directly; proves the 26 November 1916 “Schonberger Magdolna” index row is an unrelated 73-year-old woman',
     'accessed': '2026-12-25',
     'quote': 'Oradea civil death register, 1916, book BH-F-00032-01509-00072, printed p. 234, entry 2025. Registered 1916. nov. 27.; died 1916. nov. 26. d.u. 11 óra; deceased: Schönberger Mihályné szül. Klein Magdolna, nő, izr., 73 éves, Nagyvárad; husband: Schönberger Mihály; parents: néh. Klein Farkas és néh. ismeretlen (the late Farkas Klein and an unknown mother); cause: tüdőgyulladás, végkimerülés (pneumonia, exhaustion). She is the wife of Mihály Schönberger, not the infant daughter of Jenő and Hani; she is unrelated to Madeleine, and the death index row for “Schonberger Magdolna, 26 November 1916” does not concern her. Crop: research/schonberger/evidence_browse2/death2025_zoom.png. The separate index row for “Schonberger Samuel” (30 October 1916, p. 207) remains index-only and unread.'},
    {'id': 'X170',
     'shortTitle': 'Online-OFB Hőgyész (compiled family book) — family reports for Móricz Justus (I28149), Nina Guthmann (I28150), Jakob Justitz (I26778), Rosi Bien (I26780), Hermann Justus (I29711), Miksa Justus (I39471), Rafael Friedenthal (I28584) and Verona Goitein (I28585)',
     'title': 'Online-OFB Hőgyész — Ortsfamilienbuch family reports (compiled from the Hőgyész Jewish and civil registers and tax lists; pages viewed and captured 25 December 2026)',
     'publisher': 'Online-OFB / genealogy.net, Hőgyész local heritage book (compiled by Thomas Weiland and Beáta Farkas)',
     'date': 'compiled; captured 25 December 2026',
     'url': 'https://www.online-ofb.de/famreport.php?ofb=hoegyesz&lang=en&ID=I28149',
     'type': 'compiled family book (secondary)',
     'reliability': 'compiled secondary source, medium-high; not a primary register image; conflicts with Yad Vashem testimony over “Regina”, with the 1913 death entry over Rafael’s mother (OFB Helena Meisel vs Róza Mandel) and over Béla’s mother are preserved',
     'accessed': '2026-12-25',
     'quote': 'I28149 Moritz JUSTUS (also “Moritz /Justitz/”): b. 13 Jan 1858 Hőgyész; d. 24 Mar 1929; isr.; Kleinhändler, Mietwageninhaber, Lohnkutscher; residence 1894–1908 Hőgyész, Kalaser Gasse HNr. 114; married Nina GUTHMANN 12 Dec 1882 Hőgyész; father Jakob JUSTITZ (b. abt 1833 Hőgyész, d. 08 Aug 1914 Hőgyész); mother Rosi BIEN (b. abt 1836 Hőgyész, d. bef. 1914); children Etel (1884–1942), Berta (1885–15 Aug 1944 Auschwitz), Charlotte/Sarolta (1887–Auschwitz), Armin (1888), Lajos (20 Sep 1889–1944 Auschwitz), Adolf (1893), Miksa (24 Apr 1894), Josef (1895–16 Jul 1916 Hodonin), Salamon (1897), Paula (1898–15 Aug 1944 Auschwitz), Imre (1902–Bolgyirevka); brother Hermann JUSTUS (20 May 1860–27 May 1921, Schneidermeister). I28150 Nina GUTHMANN (also “Lina”): b. 29 Mar 1856 Hőgyész; d. 16 Jul 1935 Hőgyész; death informant Miksa Justus; cause Blutarmut; father Abraham GUTHMANN (b. abt 1799 Stupava, d. 28 Dec 1890 Hőgyész); mother Pepi WEIß (b. abt 1818 Szakály, d. 08 Feb 1892 Hőgyész). I26778 Jakob JUSTITZ: b. abt 1833 Hőgyész; d. 08 Aug 1914 Hőgyész; Hausierer, Fischhändler; death informant Moritz Justus; married Rosi BIEN 24 Feb 1857 Hőgyész; father Hermann JUSTITZ, mother Hani ENGEL. I26780 Rosi BIEN (also “Sali”): b. abt 1836 Hőgyész; d. bef. 1914; father Salamon BIEN (b. abt 1788 Hőgyész), mother Esther KOHN (b. abt 1798 Mánfa, d. 24 Apr 1856 Hőgyész). I29711 Hermann JUSTUS: b. 20 May 1860 Hőgyész; d. 27 May 1921; Schneidermeister. I39471 Miksa JUSTUS: b. 24 Apr 1894 Hőgyész (“Hőgyész 122”); Textilhändler; son of Moritz JUSTUS and Nina GUTHMANN; spouse 1 Elisabeth WEIß (1893–8 Jul 1944 Auschwitz); children Jenő (1921), Zsuzsanna (1922), Terézia (1924), “Görgy” (1929–31 Mar 1945 Mauthausen); spouse 2 Margit LINKSZ (b. 1 Mar 1895 Karád), married 11 Aug 1946 Hőgyész. I28584 Rafael FRIEDENTHAL: b. 1836 Bonyhád; d. 1913 Kecskemét; “1880 Kaufmann in Bátaszék”; father Saul FRIEDENTHAL; mother Helena MEISEL (“† bef. 1880”); married Verona 23 May 1880 Hőgyész; child Friderika. I28585 Verona GOITEIN: b. 05 Feb 1846 Hőgyész; d. 1920 Kecskemét; father Zwi Hirsch Hermann GOITEIN (b. abt 1800 Balassagyarmat, d. 24 Jul 1859 Hőgyész); mother Sarolta TELLER (b. abt 1810 Komárom, d. 17 Feb 1891 Hőgyész); spouse 1 Adolf RUBIN (m. 31 Mar 1868 Hőgyész); spouse 2 Rafael FRIEDENTHAL (m. 23 May 1880 Hőgyész); child Friderika (3 May 1889 Mucsi–Jul 1944 Auschwitz). Captures: research/justus/evidence_browse/ofb_*.png.'},
    {'id': 'X171',
     'shortTitle': 'Kecskemét death entry 1028 (1913), parents’ cell re-read at 4× zoom — “néhai Friedenthal Saul” and “néhai Mandel Róza” (not Lajos)',
     'title': 'Kecskemét civil death register, 1913, entry 1028 — the parents’ name cell of Rafael Friedenthal re-read at 4× zoom: “néhai Friedenthal Saul” and “néhai Mandel Róza”; the earlier reading “Friedenthal Lajos” corrected',
     'publisher': 'FamilySearch, “Hungary Civil Registration, 1895–1980”, ark 6JSZ-WBD4 (original image, crop at 4× zoom); original image re-read in the browser, 25 December 2026',
     'date': '15 November 1913; re-read 25 December 2026',
     'url': 'https://www.familysearch.org/ark:/61903/1:1:6JSZ-WBD4',
     'type': 'civil death register (original image re-read at 4× zoom)',
     'reliability': 'primary register image; the father’s given name reads Saul at 4× zoom and is independently confirmed by Online-OFB I28584; the mother’s name, Róza Mandel, conflicts with the OFB’s Helena Meisel (d. before 1880) — both preserved',
     'accessed': '2026-12-25',
     'quote': 'Kecskemét 1913 death entry no. 1028, parents’ cell: “néhai Friedenthal Saul” (the late Saul Friedenthal) and “néhai Mandel Róza” (the late Róza Mandel). A 4× zoom shows the first given name is Saul, not Lajos as the earlier Hungary follow-up read. Online-OFB Hőgyész I28584 independently names Rafael’s father Saul FRIEDENTHAL but gives his mother Helena MEISEL (d. before 1880), which conflicts with Róza Mandel in the death entry. Both readings are preserved; Róza Mandel is the mother linked on the primary record. Crop: research/justus/evidence_browse/1913_death_Rafael_parents_Saul_Friedenthal_Roza_Mandel_zoom.jpg.'},
    {'id': 'X172',
     'shortTitle': 'Budapest marriage entry 1644 (1940), column 9 note re-read — Budapest I district court case 96/1950, begun 7 March 1950, decision 8 May 1957, most probably a divorce annotation; witness signature “Jusztus János”',
     'title': 'Budapest civil marriage register, 1940, entry 1644 (Jusztusz Ferenc and Billitzer Etelka): later court annotation in column 9 “Utólagos bejegyzések. Kiigazítások.” and first witness signature re-read from the original image',
     'publisher': 'FamilySearch image attached to profile L1LP-74H (evidence_hungary/fs_sources/L1LP-74H_src0.jpg); new crops in research/justus/evidence_browse/',
     'date': '17 December 1940; annotation 1950–1957; re-read 25 December 2026',
     'url': 'https://www.familysearch.org/ark:/61903/1:1:L1LP-74H',
     'type': 'civil marriage register annotation and signature (original image re-read)',
     'reliability': 'primary register image; dates and case number clear; first word (“L. foly.”?) and abbreviations uncertain; reading as a divorce/dissolution note is medium-high, not certain',
     'accessed': '2026-12-25',
     'quote': 'Column 9 note (literal reading): “L. foly. [first word uncertain] 1950. márc. 7-én megkezdett a bpesti I. ker. bír. előtt 96/1950 sz. 1957. máj. 8-án Török Sándor bírói h. által.” = a Budapest I district court matter, case no. 96/1950, begun 7 March 1950, decided 8 May 1957, under the name Török Sándor. Hungarian marriage registers enter dissolution/divorce in this column with court, case number and final date, so the note most probably records the divorce/dissolution of Ferenc Jusztus and Etelka Billitzer — not a correction of names. First witness signature: “Jusztus János p.k.”, while the witness column names “Jusztusz Lajos / Budapest IV. Rákóczi út 40.”; the second witness signature is “Billitzer Dezső p.k.” János (almost certainly Ferenc’s brother, b. 1920) appears to have signed in their father’s place. Crops: 1940_marriage_e1644_1950note_zoom.jpg, 1940_e1644_witness1_JusztusJanos_zoom.jpg.'},
    {'id': 'X173',
     'shortTitle': 'Washington Certificate of Death DE_1995025934 — George R. Justus, died 30 August 1995, Federal Way; parents Louiz Jusztusz and Frederika Friedenthal; informant Madeleine; cremation 1 September 1995, Bonney-Watson',
     'title': 'Certificate of Death — George R. Justus, Washington State Department of Health, reference number DE_1995025934, state file no. 5 25934, local file no. 8057 (original certificate image read)',
     'publisher': 'Washington State Archives, Digital Archives, Department of Health death certificates (record 34EAC0F314DB39D05320FF36E20A3A07)',
     'date': 'died 30 August 1995; certificate received 31 August 1995; read 25 December 2026',
     'url': 'https://digitalarchives.wa.gov/Record/View/34EAC0F314DB39D05320FF36E20A3A07',
     'type': 'civil death certificate (original image read)',
     'reliability': 'primary civil record read directly',
     'accessed': '2026-12-25',
     'quote': 'George R. Justus, male, died 8/30/95, aged 82; born 8/14/13 at HOGYESZ, HUNGARY; died at home, 36601 Pacific Hwy South, Federal Way, King County, Washington; married, surviving spouse Madeleine J. Schonberger; occupation C.E.O., Cedar Home Mfg.; 47 years in county; father LOUIZ JUSZTUSZ; mother FREDERIKA FRIEDENTHAL; informant Madeleine J. Justus, 36601 Pacific Hwy South, Federal Way, WA 98003; disposition CREMATION, 9/1/95, CREMATORY: BONNEY-WATSON CREMATORY, SEATTLE, WA; facility Bonney-Watson Federal Way; cause chronic renal failure due to cardiomyopathy due to coronary artery disease, hypertension; pronounced 8-30-95; date received Aug 31 1995. Settles the burial question: cremated 1 September 1995, not buried; parents’ names corroborate the 1913 birth entry. Files: research/justus/evidence_browse/WA_death_certificate_George_R_Justus_1995_DE_1995025934.pdf and _p1.png.'},
    {'id': 'X174',
     'shortTitle': 'FamilySearch naturalization index — George Robert Justus, naturalized 15 February 1954, Seattle, King County, Washington; certificate number 7165452 (index page viewed; image login-restricted)',
     'title': '“Washington, Naturalization Records, 1850–1994” index — George Robert Justus, naturalization 15 February 1954 at Seattle, King, Washington; birth 14 August 1913; certificate number 7165452',
     'publisher': 'FamilySearch (ark 6ZRF-S1XC; index page accessible logged out; record image unavailable without sign-in)',
     'date': 'naturalized 15 February 1954; index viewed 25 December 2026',
     'url': 'https://www.familysearch.org/ark:/61903/1:1:6ZRF-S1XC',
     'type': 'naturalization index (index page viewed; image not viewed)',
     'reliability': 'official index transcription; the petition image (which would state arrival date, ship and spouse) is login-restricted and was not read',
     'accessed': '2026-12-25',
     'quote': 'George Robert Justus; Naturalization: 15 Feb 1954, Seattle, King, Washington, United States; Birth: 14 Aug 1913; Certificate Number: 7165452. The page shows “Image Unavailable” (sign-in required). WSDA Digital Archives’ county naturalization collection returned no results (it covers county courts only). The petition/naturalization record supplies the date, place and certificate number; arrival details remain on the unread image. Screenshot: research/justus/evidence_browse/fs_wa_nat_george_index_page.png.'},
    {'id': 'X175',
     'shortTitle': 'Gravez / Hevra Kadisha Haifa burial index — Yosef (József) Yustus, son of Leib (Lajos), died 28 July 1976, buried Sde Yehoshua (Kfar Samir), block ו, row 30, spot 62',
     'title': 'Gravez national Israeli burial search (Hevra Kadisha Haifa burial register index) — יוסף יוסטוס, son of לייב, died 1 Av 5736 / 28 July 1976, Haifa – Sde Yehoshua (K. Samir), block ו, plot row 30, spot 62',
     'publisher': 'Gravez.me (Hevra Kadisha Haifa); detail page viewed and captured 25 December 2026',
     'date': 'died 28 July 1976; viewed 25 December 2026',
     'url': 'https://gravez.me/en/deceased/779BA885-F666-4E3C-8D8C-7E529524544F',
     'type': 'burial register index (screenshot viewed)',
     'reliability': 'index of the Haifa Hevra Kadisha burial register; strong for death date and burial place; name “Yosef son of Leib” matches József son of Lajos',
     'accessed': '2026-12-25',
     'quote': 'Gravez detail: “יוסף יוסטוס — Son of לייב (Leib) — Date of death: 1 Av 5736 / 28 Jul 1976 — Haifa - Sde Yehoshua (K.Samir) — Block ללא גוש, Plot ו, Row 30, Spot 62 — Hevra Kadisha Haifa.” Confirms the 28 July 1976 death and adds the burial place (Sde Yehoshua, Kfar Samir) and the father’s name Leib/Lajos. An Új Kelet (Tel Aviv) death notice of 29 July 1976 (snippet) names mourners in Budapest, America and Brazil. Screenshot: research/justus/evidence_browse/gravez_yosef_yustus_detail.png.'},
    {'id': 'X176',
     'shortTitle': '1946 Budapest survivor register (World Jewish Congress / Jewish Agency, Counted Remnant) via transcription — János Jusztusz (b. 1920, mother Friedenthal Frida) with wife Lívia née Weisz; József; Sándor (mother Guttmann Linka)',
     'title': 'World Jewish Congress / Jewish Agency for Palestine, Counted Remnant: Register of the Jewish Survivors in Budapest (Budapest, 1946) / Budapesti túlélők névjegyzéke — rows transcribed by HungarianRecords (index only; printed original not viewed)',
     'publisher': 'HungarianRecords.com transcription of the 1946 Budapest survivor register (printed book held at OR-ZSE / USHMM)',
     'date': 'register 1946; transcription viewed 25 December 2026',
     'url': 'https://hungarianrecords.com/name-index/jusztusz/',
     'type': 'printed survivor register, transcription (index only)',
     'reliability': 'transcription of a printed register; original printed entry should still be checked at OR-ZSE/USHMM; index level',
     'accessed': '2026-12-25',
     'quote': 'Jusztusz János — mother: Friedenthal Frida; Budapest; 1920; survivor list of 1946; birthplace Pécs; address in 1945: VII., Szövetség u. 45. Jusztusz Jánosné — mother: Schwartz Helén; 1920; born Weisz Lívia; birthplace Eger; same address. Jusztusz József — mother: Friedenthal Frida; 1918; birthplace Pécs; address VII., Nagyatádi Szabó utca 32. Jusztusz Józsefné — mother: Schwartz Ilona; 1922; born Fisch Erzsébet; birthplace Nyíregyháza; same address. Jusztusz Sándor — mother: Guttmann Linka; 1897; birthplace Hőgyész; address VII., Garay u. 21. Jusztusz Sándorné — mother: Bechtl Fanni; 1908; born Broin Erzsébet; birthplace Kaposvár; same address. The János row matches Lajos and Friderika’s son (b. 1920 Pécs) and the Brazilian Janos’s wife Lídia (b. 1920 Eger); Sándor’s mother Guttmann Linka excludes him as a son of Móricz and Nina. Screenshot: research/justus/evidence_browse/hr_jusztusz_page.png; clean excerpts in hungarianrecords_excerpts_utf8.txt.'},
    {'id': 'X177',
     'shortTitle': 'Janos → Roberto supporting items — FamilySearch São Paulo marriage-index pages for daughters Julianne (1966) and Catarina (1972) with Janos and Lidia Justus; Folha de S.Paulo burial notices for Lídia (2005) and Janos (2013), Butantã q. 114 sep. 50/51',
     'title': 'FamilySearch “Brasil, São Paulo, Registro Civil, 1925–2023” index pages (marriages of Janos Justus’s daughters Julianne and Catarina) and Folha de S.Paulo “Mortes”/“Matzeiva” notices for Lídia and Janos Justus (index/press views)',
     'publisher': 'FamilySearch (arks 6X8S-MTFX, WHTS-HSPZ; images unavailable); Folha de S.Paulo online, 2 October 2005, 12 June 2013 and 5 October 2013',
     'date': '1966, 1972, 2005, 2013; viewed 25 December 2026',
     'url': 'https://www.familysearch.org/ark:/61903/1:1:6X8S-MTFX',
     'type': 'civil-registry index pages and newspaper notices',
     'reliability': 'index-only FamilySearch pages and public press notices; no Brazilian record naming Janos’s parents was viewed; supporting evidence only',
     'accessed': '2026-12-25',
     'quote': 'FamilySearch index “Jams Justos” [sic], record of Eldy Alberto Cury (son-in-law), marriage 6 Dec 1966, Consolação, São Paulo, cert. 13154: Jams Justos, daughter Julianne Justos, wife “Licia Justos”. FamilySearch index “Janos Justus”, record of Adalberto Fischer (son-in-law), marriage 23 May 1972, Perdizes, São Paulo, cert. 23559: Janos Justus, daughter Catarina Justus, wife Lidia Justus. No parent names for Janos appear in these index rows. Folha de S.Paulo, 2 Oct 2005: “Lidia Justus — Hoje, às 11h30, no Cemitério Israelita do Butantã, q. 114, sep. 50, set. I.” Folha, 12 Jun 2013: “JANOS JUSTUS — Aos 93, viúvo de Lidia Justus. Deixa filhos, netos e bisnetos. Cemitério Israelita do Butantã.” Folha, 5 Oct 2013 (matzeiva): “JANO JUSTUS — Amanhã, às 12h, q. 114, sep. 51, set. I.” Screenshots in research/justus/evidence_browse/ (fs_brazil_janos_*; folha_2005-10-02, folha_2013-06-12, folha_2013-10-05). With the 1946 survivor register these make the Janos → Roberto link probable-strong, still not proved by a record naming Janos’s parents.'},
    {'id': 'X178',
     'shortTitle': 'Naturalization/A-file index negative (NARA KC alien case file index, 2.57M records: no A-6989540 and no family match) and USC Shoah Foundation VHA index leads (Tibor Stern 35601; Emil Shonberger 10022; Eva Speter 17879)',
     'title': 'NARA “Index to Alien Case Files at Kansas City” (2026 release, 117 CSV files, 2.57 million records) searched for A-6989540 and family surnames; USC Shoah Foundation VHA public search index cards (leads only)',
     'publisher': 'U.S. National Archives (NAID 5821836 / 201263996; KCIndexFiles_2026.zip); USC Shoah Foundation Visual History Archive public search',
     'date': 'searched 25 December 2026',
     'url': 'https://catalog.archives.gov/id/201263996',
     'type': 'negative index search and testimony index leads',
     'reliability': 'negative search of a public index subset (A-6989540 and family names absent) + index-only testimony leads; not proof of absence from USCIS records; VHA cards were not opened',
     'accessed': '2026-12-25',
     'quote': 'NARA KC index: A-6989540 returned 0 hits; 236 surname rows for KRAUSZ/KRAUS/SCHONBERGER/SCHOENBERGER/SCHONBERG/SCHOENBERG contained no family match. The A-file is therefore not in the transferred index; it presumably remains with USCIS (G-1041/G-1041A) or became a C-file on naturalization. USC Shoah Foundation VHA index (public search, index only): Tibor Stern, Hungarian Jewish survivor, Oradea, code 35601, indexed with “Schonberger – Wives” and “Imre Stern – Brothers”; Emil Shonberger, Hebrew, Oradea, code 10022; Eva Speter, code 17879, mentioning “Kuli Schönberger”; no Justus + Oradea result. Leads only; no video or biography opened. The 1948 New York manifest and Madeleine’s A-file/naturalization petition remain unseen (FamilySearch sign-in, Ancestry paywall). Files: research/schonberger/evidence_browse2/kcindex_search_6989540.txt, kcindex_query_family_names.txt, vha_search_log.txt.'},
    {'id': 'X179',
     'shortTitle': 'Arcanum newspaper snippets and the 1981 “A Tegnap városa” Yizkor list — “Schönberger Ella és Stern Tibor” (Nagyvárad, 11 Jan 1941); “Schönberger Imre … és Ádler Éva” (Nagyvárad, 24 Apr 1944; Erdélyi Néplap, Magyar Lapok, 25 Apr 1944)',
     'title': 'Hungarian-language press notices (Arcanum ADT preview snippets) and the 1981 A Tegnap városa Yizkor list: Ella = Gabriella Stern née Schönberger; a probable brother “Schönberger Imre” married Éva Ádler at Oradea in April 1944',
     'publisher': 'Arcanum Digitheca preview snippets (Nagyvárad; Erdélyi Néplap; Magyar Lapok); A Tegnap városa (1981) Oradea Yizkor list via JewishGen pp. 388–429',
     'date': '11 January 1941; 24–25 April 1944; viewed 25 December 2026',
     'url': 'https://adt.arcanum.com/',
     'type': 'newspaper snippets and Yizkor list',
     'reliability': 'preview snippets (full pages paywalled); the 1941/1944 notices prove marriages, not parents; “Imre” parentage unproved',
     'accessed': '2026-12-25',
     'quote': 'Nagyvárad, 11 January 1941: “HÁZASSÁG Schönberger Ella és Stern Tibor szívesen látják rokonaikat jóbarátaikat…” (marriage/reception notice). The 1981 A Tegnap városa list names her both as “SCHONBERGER ELLA” and as “STERN TIBORNE, NEE SCHONBERGER GABRIELLA”. Nagyvárad, 24 April 1944; Erdélyi Néplap and Magyar Lapok, 25 April 1944: “Házasságok: Schönberger Imre kötő szövő segéd és Ádler Éva” (stocking-weaver journeyman). Parents not shown; probably the Yizkor “SCHONBERGER IMRE”, probably a brother of Madeleine, not proved. An Uj Kelet notice of 15 February 1933 mentions “Krausz Magda” at a WIZO meeting (could be Madeleine at 16; unlinked); Új Élet, 11 April 1948 lists “Krausz László nőiszabó” (possibly the former husband; unlinked). Snippets in adt_search_log.txt.'},
    {'id': 'X180',
     'shortTitle': 'Kecskemét Jewish cemetery index — “Friedenthal Rafaelné Goitein Verona, 1845–1920”, plot 11/978 (Find a Grave 165661389; ÖRÖKLÉT); Rafael Friedenthal 1836–1913, plot 11/721 (Find a Grave 165661388)',
     'title': 'Kecskemét Jewish cemetery burial index — Verona Goitein Friedenthal (1845–1920), plot 11/978; Rafael Friedenthal (1836–1913), plot 11/721; Ignác Friedenthal (1875–1912), plot 11/681',
     'publisher': 'Find a Grave memorials 165661389 and 165661388 (no grave photographs); ÖRÖKLÉT (oroklet.hu) Kecskemét cemetery list search snippet',
     'date': 'viewed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/165661389/rafaelne-friedenthal',
     'type': 'cemetery burial index',
     'reliability': 'cemetery index (no grave photo); confirms burial place and plot and the identity of Rafaelné Friedenthal with Verona Goitein; birth years 1845 (index) vs 5 Feb 1846 (OFB) kept as a small conflict',
     'accessed': '2026-12-25',
     'quote': 'Find a Grave 165661389: “Rafaelne Friedenthal, BIRTH 1845, DEATH 1920, BURIAL Kecskeméti zsidó temető, Kecskemét … PLOT Section: 11/978.” ÖRÖKLÉT snippet: “11/978 | Friedenthal Rafaelné Goitein Verona | 1845-1920”; “11/721 Friedenthal Rafael 1836-1913”; “11/681 Friedenthal Ignácz 1875-1912”. The plain reading is that the wife of Rafael Friedenthal buried in plot 11/978 is Verona Goitein; no death register image (1920) was found. Screenshots: findagrave_165661389.png, findagrave_165661388.png.'},
    {'id': 'X181',
     'shortTitle': '1984 Grossman memorial book (Nagyvárad, Tel Aviv 1984), Hebrew necrology pp. 450–451 read on the original scan — only Chaim/Lea, Rudolf/Esther/Anna/Kato Schönberger; not Jenő/Janka/Imre/Ella; YV’s “Tel Aviv 1984” label unsupported (the four are in the 1981 list)',
     'title': 'Sefer zikaron le-yahadut Grosvardain-Oradeah-Nagvarad, ed. Zvi Grossman (Tel Aviv, 1984), original Internet Archive scan nybc314215 — Hebrew necrology pp. 450–451 read; Yad Vashem’s “Tel Aviv 1984” source label for items 9476940–9476943 checked',
     'publisher': 'Internet Archive item nybc314215 (leaves n453–n454, n521 viewed)',
     'date': '1984 (book); viewed 25 December 2026',
     'url': 'https://archive.org/details/nybc314215',
     'type': 'Yizkor memorial book (original scan read)',
     'reliability': 'original scan read; negative for Jenő, Janka, Imre and Ella in the main necrology; the four Yad Vashem items belong to the 1981 A Tegnap városa list, so YV’s “1984” label is unreliable',
     'accessed': '2026-12-25',
     'quote': '1984 Grossman memorial book, Hebrew necrology pp. 450–451: only “שנברג חיים 65 לאה 56” (Chaim 65, Lea 56) on p. 450, and “שנברגר רודולף 70, אסתר 50” (Rudolf 70, Esther 50), “שננברגר אננא 40” (Anna 40), “שנברגר קטו 32” (Kato 32) on p. 451. OCR of all 526 leaves for שנברג/שונב/שוינב found no other necrology hits; no family-submitted page for Jenő/Janka/Gabriella was found. Leaf n521 is printed p. 1 of a short supplementary Hebrew list with no names. Therefore Yad Vashem’s “Nagyvarad; (Hebrew, Hungarian). Tel Aviv, 1984” label for items 9476940–9476943 is not supported by the 1984 main list; those four names (Jenő, Janka, Imre, Ella) are in the 1981 A Tegnap városa list (pp. 388–429). Leaves: nybc314215_leaf453.jpg, _leaf454.jpg, _leaf521.jpg; OCR nybc314215_djvu.txt.'},
    {'id': 'X182',
     'shortTitle': 'CDEC Milan (Richetti photographic archive) — Raphael Friedenthal (wine producer, 13 children), Ermanno Friedenthal (b. 10 Mar 1881 Bátaszék, d. 26 Sep 1970 Milan, Chief Rabbi of Kecskemét and Milan), Gabor Bano (b. 22 Aug 1888, d. 10 Feb 1964 Zürich, son of Rafael & Verona)',
     'title': 'Centro di Documentazione Ebraica Contemporanea (CDEC), Milan — Fondo fotografico Richetti Elia Enrico: person records “Friedenthal, Raphael”, “Friedenthal, Ermanno”, “Bano, Gabor” and portrait “Verona Goitein in Friedenthal” (records viewed 25 December 2026)',
     'publisher': 'CDEC Digital Library, Milan (digital-library.cdec.it), Richetti photographic archive',
     'date': 'viewed 25 December 2026',
     'url': 'https://digital-library.cdec.it/cdec-opac/person/detail/person-CDEC201-4457/friedenthal-raphael',
     'type': 'archival person records (compiled/secondary)',
     'reliability': 'compiled archival person records; names and family relationships corroborated by OFB and passenger list; CDEC’s dates for Raphael (1835–1924) are wrong against the proved 1913 death',
     'accessed': '2026-12-25',
     'quote': 'CDEC: “Raphael Friedenthal è produttore di vini in Ungheria. Sposa Verona Goitein ed è padre di 13 figli tra cui Ermanno Friedenthal” (dates shown 1835–1924, unreliable). “Friedenthal, Ermanno nasce a Bátaszék il 10 marzo 1881… Nel 1908 sposa Amelia Anna Laura Benedetta Campagnano… Rabbino Capo di Cuneo e poi, dal 1910 al 1914, di Gorizia… Dal 1916 è Rabbino capo di Kecskemét… Dal 1945 fino alla sua morte, avvenuta il 26 settembre 1970, è Rabbino Capo della Comunità ebraica di Milano.” “Bano, Gabor” (alternative name “Friedenthal, Gabor”), spouse “Gruner, Alice”, “figlio/figlia di: Rafael Friedenthal - Verona Goitein”, b. 22 agosto 1888, d. 10 febbraio 1964 in Zurigo. Portrait record: “Ritratto di Verona Goitein in Friedenthal”, inventory 597-002, 1910–1920. Screenshots: cdec_raphael_friedenthal.png, cdec_friedenthal_ermanno.png, cdec_bano_gabor.png.'},
    {'id': 'X183',
     'shortTitle': 'Sudár Géza, “Harc község krónikája”, Tolna Megyei Levéltári Füzetek 7 (1999), p. 259 — Jusztusz Lajos and Jusztusz Lajosné listed among Harc’s wartime dead; Harc 1944 name lists not online',
     'title': 'Sudár Géza, “Harc község krónikája”, in Tolna Megyei Levéltári Füzetek 7. Tanulmányok (Szekszárd, 1999), p. 259 — section “A II. Világháború hősi halottai és áldozatai 1939–1945”, listing “Jusztusz Lajos, Jusztusz Lajosné”',
     'publisher': 'Hungaricana (library.hungaricana.hu TOLM_Lf_07, p. 259)',
     'date': '1999; viewed 25 December 2026',
     'url': 'https://library.hungaricana.hu/hu/view/TOLM_Lf_07/?pg=259',
     'type': 'published local history (OCR page viewed)',
     'reliability': 'published local memorial list derived from village records; no dates or house number; corroborates the Pages of Testimony and Hőgyész family book',
     'accessed': '2026-12-25',
     'quote': 'Sudár Géza, “Harc község krónikája” (1999), p. 259, in the list of the village’s Second World War dead: “Jusztusz Lajos, Jusztusz Lajosné” — both named among Harc’s victims. Harc’s 1944 Jewish resident lists are not online (MOL/Tolna County Archives microfilm rolls 132, 166–168, 171 per Braham’s endnotes). Screenshot: hungaricana_TOLM_Lf_07_pg259.png.'},
]
for _s in browse_sources:
    if _s['id'] not in source_ids:
        sources.append(_s)
        source_ids.add(_s['id'])

# ===========================================================================
# 2. Part 1 — Schönberger / Madeleine corrections
# ===========================================================================

# --- Remove the separate infant J_Magdolna (merged into Madeleine) ---
people.pop('J_Magdolna', None)

# --- J_LadislauKrausz: Madeleine's first husband, named in entry 931's annotation ---
add_person('J_LadislauKrausz',
    name='Ladislau (László) Krausz', displayName='Ladislau (László) Krausz',
    given='Ladislau (László)', surname='Krausz', sex='M', living=False, generation=5, line='justus',
    confidence='documented',
    altNames=['Ladislau Krausz', 'László Krausz', 'Krausz László', 'Krausz Ladislau'],
    birth={'date': '', 'display': '', 'place': ''},
    death={'date': '', 'display': '', 'place': ''},
    summary='First husband of Madeleine (Magdolna) Schönberger, named in the first Romanian marginal annotation on her Oradea birth entry 931: married at Oradea on 7 May 1935 (act 254-1935, entered 9 May 1935) and divorced on 9 January 1946 (Tribunal Oradea Mare, Sec. II, judgment 1445). No dates, parents or occupation are stated in any record read.',
    story=[
        'Ladislau (László) Krausz is named in the first of three Romanian marginal annotations on Madeleine Schönberger’s Oradea birth entry 931: “Căsătorită cu Ladislau Krausz în comuna Oradea la 7 Maiu 1935. Actul No. 254-1935, la 9 Maiu 1935” — married at Oradea on 7 May 1935, act no. 254-1935, entered on 9 May 1935. The second annotation records the marriage dissolved by divorce judgment no. 1445 of the Tribunal of Oradea Mare, Section II, on 9 January 1946.',
        'Marta Justus was born on 5 July 1937, during this marriage, and the 1951 federal record calls Madeleine “formerly Madeleine Krausz.” No record read names Ladislau Krausz as Marta’s biological father; he is the strongest lead, not a proved parent. A 1948 Oradea trade list mentions a “Krausz László nőiszabó” (women’s tailor), possibly the former husband, unlinked. Nothing else is known of his dates, parents, occupation or fate.'
    ],
    facts=[
        {'label': 'Named in', 'value': 'Romanian marginal annotation on Madeleine Schönberger’s Oradea birth entry 931 (book BH-F-00032-01509-00059, printed p. 236)', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Madeleine (Magdolna) Schönberger · 7 May 1935 · Oradea (act 254-1935, entered 9 May 1935)', 'confidence': 'high'},
        {'label': 'Divorced', 'value': '9 January 1946 · Tribunalul Oradea Mare, Section II, judgment no. 1445', 'confidence': 'high'},
        {'label': 'Dates, parents, occupation', 'value': 'Not stated in any record read — open', 'confidence': 'open'},
    ],
    father=None, mother=None, sources=['X168', 'X162'], tags=['justus', 'schonberger', 'krausz'],
    notes='Known from the marginal annotations on entry 931 (X168); the 1935 marriage act, the 1946 divorce judgment and Marta’s 1937 Oradea birth registration have not been viewed. Presumed deceased; no dates recorded. Probably the “Krausz László nőiszabó” of a 1948 Oradea trade list (unlinked).')

# --- J_Madeleine: own birth entry 931; Krausz 1935–1946; George 1946 Satu Mare ---
_mad = people['J_Madeleine']
_mad_sources = sorted(set(list(_mad.get('sources', [])) + ['X162', 'X163', 'X164', 'X165', 'X166', 'X168', 'X169', 'X178', 'X179', 'X181']))
people['J_Madeleine'].update({
    'name': 'Madeleine Joan Justus', 'displayName': 'Madeleine Joan Justus', 'given': 'Madeleine Joan', 'surname': 'Justus',
    'sex': 'F', 'living': False, 'generation': 4, 'line': 'justus', 'confidence': 'high',
    'altNames': ['Magda Schönberger', 'Magdalena Schönberger', 'Magdolna Schönberger', 'Magda Justus', 'Madeleine Krausz', 'Madeleine Joan Schonberger Justus'],
    'birth': {'date': '1916-09-02', 'display': '2 September 1916', 'place': 'Nagyvárad (Oradea), Templomtér 13'},
    'death': {'date': '2016-05-03', 'display': '3 May 2016', 'place': 'Federal Way, Washington'},
    'birthPlace': 'Nagyvárad (Oradea), Bihor, Romania (Templomtér 13)',
    'deathPlace': 'Federal Way, King County, Washington',
    'father': 'J_Jeno', 'mother': 'J_Janka',
    'summary': 'Born Magdolna (Magda / Magdalena) Schönberger at Oradea on 2 September 1916 per her own civil birth entry 931; Holocaust survivor; Montessori educator; founder of Spring Valley Montessori School; wife of Ladislau Krausz (1935–1946) and of George Robert Justus (1946); mother of Marta, Peter and Robert.',
    'story': [
        'Madeleine Joan Justus was born Magda (Magdalena) Schönberger on 2 September 1916 at Nagyvárad (Oradea), then Austria-Hungary and now Romania, the daughter of Schönberger Jenő, a shop assistant (kereskedősegéd), and Berger Jani/Hani, according to her own civil birth entry, no. 931 of the Oradea birth register (book BH-F-00032-01509-00059, printed page 236). The entry records Magdolna, a girl, Israelite, born on 2 September 1916 at Templomtér 13 and registered on 3 October 1916; her father is aged 25, her mother 26, and her father signed as declarant. Family memory, her obituary and her 1961 Rio de Janeiro immigration-card index give 2 October 1916; that date is probably an error, perhaps a confusion with the 3 October registration, and is kept beside the register’s date. She studied at the University of Cluj, graduating in 1936, and trained in the Montessori method.',
        'Three Romanian marginal notes on entry 931 record her marriages. She married Ladislau (László) Krausz at Oradea on 7 May 1935 (act no. 254-1935, entered 9 May 1935). The marriage was dissolved by divorce judgment no. 1445 of the Oradea Mare Tribunal, Section II, on 9 January 1946. She married George Justus at Satu Mare on 28 February 1946 (act no. 68-1946, entered 4 March 1946). Her daughter Marta was born on 5 July 1937, during the Krausz marriage; no record names Marta’s biological father, and Ladislau Krausz remains the strongest lead. When the Nazis came in 1944 she hid Marta with a Christian couple, was deported to Auschwitz, and survived death marches; her sister Gabriella died on a march in 1945.',
        'After the war she married George Robert Justus, as the 1946 annotation records. George’s 1995 obituary gives 28 February 1936, the same day and month ten years early. The Oradea death index row of 26 November 1916 for a “Magdolna Schönberger” is not her: the register image (entry 2025) shows Mrs Mihály Schönberger, née Klein Magdolna, aged 73, an unrelated woman. New York arrival index rows for 1948 include “Magdalena Justus”, “Marta Justus” and a probable “Georges Justus”; their sons Peter and Robert were born in New York. On 14 April 1950 the census recorded Madeline J. Justus, 33, born Hungary, not yet naturalized, working 78 hours a week as a proprietor of a frozen-foods business beside George at 2827 30th Ave W, Seattle. The family’s 1949 move to Seattle rests on George’s obituary (“resided in King Co. since 1949”), a Washington Social Security number issued in October 1949 and the April 1950 census; her obituary’s Boeing wind-tunnel story is family narrative, not verified. George was naturalized on 15 February 1954 at Seattle (certificate 7165452, index entry only).',
        'In 1951 Madeleine founded what became the first private Montessori school in the Pacific Northwest, Spring Valley Montessori School; Washington State Senate Resolution 8700 (2001) records her 1948 arrival, the 1951 preschool at Seattle’s Grosvenor House, and her fifty years as founder and executive director. She died on 3 May 2016, in her hundredth year; her obituary and Find a Grave memorial give Federal Way (an earlier family note said Bellevue). Two Brazilian records from 1961 place Madeleine herself in Brazil: the São Paulo state archive’s Delegacia de Estrangeiros index lists “Madeleine Joan Schonberger Justus” (id 2062279), R.E. issued 1961, page 33 (all other fields blank), and Ancestry’s Rio de Janeiro immigration-card index lists Madeleine Joan Justus (record 5349839), born 2 October 1916 in Romania, arriving in 1961 with “Relative(s): Eugene, Johanna.” The likely reading is a visit to her brother Alfredo, but neither card image has been viewed and the interpretation remains open.',
        'Her parents are documented through her own entry: Schönberger Jenő, born 18 May 1891 to Sámuel Schönberger and Johanna Bleier, and Berger Hani — written Jani or Hani in entry 931, Hani in the 1914 marriage entry (141) and the 1918 entry for Gabriella (385), Janka in Yad Vashem’s Pages of Testimony and the Yizkor list, and Johanna in her 1961 Rio card. They are one woman under forms of the same name: the 1914 marriage, the 1916 birth entry 931 and the 1918 birth entry 385 are one couple, matching Yad Vashem item 17492892. Jenő is recorded there as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport, researcher-submitted testimony rather than a civil death record.'
    ],
    'facts': [
        {'label': 'Born', 'value': '2 September 1916 · Nagyvárad (Oradea), Templomtér 13 — civil birth entry 931 (book BH-F-00032-01509-00059, p. 236), registered 3 October 1916; family, obituary and 1961 Rio card say 2 October 1916, probably an error', 'confidence': 'high'},
        {'label': 'Birth name', 'value': 'Magdolna (Magda / Magdalena) Schönberger', 'confidence': 'high'},
        {'label': 'Died', 'value': '3 May 2016 · Federal Way, Washington, aged 99', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Schönberger Jenő (b. 18 May 1891, shop assistant, son of Sámuel Schönberger and Johanna Bleier) and Berger Hani/Jani (b. 4 April 1890, daughter of Salamon Berger and Regina Leitmann) — named in her own birth entry 931; Hani, Jani, Janka and Johanna are forms of one name', 'confidence': 'high'},
        {'label': 'First husband', 'value': 'Ladislau (László) Krausz · married 7 May 1935 · Oradea (act 254-1935); divorced 9 January 1946 (Tribunal Oradea Mare, Sec. II, judgment 1445) — marginal annotations on entry 931', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'George Robert Justus · married 28 February 1946 · Satu Mare (act 68-1946, entered 4 March 1946) — marginal annotation on entry 931; the obituary date 28 February 1936 is ten years early', 'confidence': 'high'},
        {'label': 'Children', 'value': 'Marta (b. 5 July 1937), Peter (b. 6 March 1948), Robert', 'confidence': 'high'},
        {'label': 'First married name', 'value': 'Madeleine Krausz', 'confidence': 'high'},
        {'label': '1950 census', 'value': '2827 30th Ave W, Seattle — “Madeline J.”, 33, Hungary, not naturalized; proprietor, frozen foods', 'confidence': 'high'},
        {'label': 'Arrival', 'value': '“Magdalena Justus”, New York, 1948 — index row only; no manifest read; “Georges Justus” row probable only', 'confidence': 'medium'},
        {'label': 'Brazil records (1961)', 'value': 'São Paulo R.E. index id 2062279: “Madeleine Joan Schonberger Justus”, R.E. issued 1961, p. 33 (other fields blank); Rio immigration-card index record 5349839: “Madeleine Joan Justus”, b. 2 Oct 1916, Romania, arrival 1961, Relative(s) “Eugene, Johanna”', 'confidence': 'high'},
        {'label': '1961 Brazil visit', 'value': 'Likely a visit to her brother Alfredo; card images not viewed — interpretation open', 'confidence': 'medium'},
    ],
    'sources': _mad_sources,
    'tags': ['justus', 'schonberger', 'paternal-great-grandmother', 'holocaust-survivor'],
    'notes': 'Born 2 September 1916 per her own Oradea birth entry 931 (registered 3 October 1916); family, obituary and 1961 Rio card say 2 October 1916, probably an error. First husband Ladislau (László) Krausz (m. 7 May 1935 Oradea, act 254-1935; divorced 9 January 1946, judgment 1445); second husband George Robert Justus (m. 28 February 1946 Satu Mare, act 68-1946; obituary says 1936, ten years early). Parents documented: Jenő Schönberger b. 18 May 1891 and Hani/Janka Berger b. 4 April 1890; Hani, Jani, Janka and Johanna are one woman. Recorded as “Madeline J.”, age 33, in the 1950 census; death at Federal Way per obituary and Find a Grave (earlier note said Bellevue); Brazil 1961 records kept (R.E. 2062279; Rio card 5349839).'
})

# --- J_Marta: Krausz named; biological father still open ---
_marta = people['J_Marta']
_marta_story = list(_marta.get('story', []))
_marta_story[0] = 'Marta Justus was born on 5 July 1937 in Oradea, Romania, to Madeleine Justus, during Madeleine’s marriage to Ladislau (László) Krausz (7 May 1935 – 9 January 1946). No record names her biological father. Ladislau Krausz is the strongest lead — he was Madeleine’s husband when Marta was born and the 1951 federal record calls her mother “formerly Madeleine Krausz” — but the Krausz marriage act (254/1935), the divorce judgment (1445/1946) and Marta’s Oradea birth registration of July 1937 have not been viewed.'
_marta['story'] = _marta_story
_marta_facts = [f for f in _marta.get('facts', []) if f.get('label') != 'Biological father']
_marta_facts.insert(3, {'label': 'Biological father', 'value': 'Not named in any record — strongest lead Ladislau Krausz, Madeleine’s husband from 7 May 1935 to 9 January 1946', 'confidence': 'open'})
_marta['facts'] = _marta_facts
_marta['sources'] = sorted(set(list(_marta.get('sources', [])) + ['X162', 'X168']))
_marta['notes'] = _marta.get('notes', '') + ' Ladislau Krausz (m. Madeleine 7 May 1935, divorced 9 January 1946) is the strongest lead for Marta’s biological father but no record names him as such.'

# --- J_George: 1946 Satu Mare marriage, naturalization 1954, WA death certificate, cremation ---
_g = people['J_George']
_g_story = list(_g.get('story', []))
_g_story[2] = 'George reached the United States in 1948. New York arrival index entries exist for 1948 for “Magdalena”, “Marta” and “Georges” Justus; the “Georges” row is a probable, not proved, match, and no manifest has been read — an Arolsen record describes a different Justus Georges, born at Pécs in 1895. A Social Security number issued in Washington in October 1949, a derivative transcript of his 1949 Social Security application naming his parents as “Louis Justus and Friderika Friedenthal”, and his obituary’s “resided in King Co. since 1949” place him in King County by late 1949; his death certificate gives 47 years in the county, from about 1948.'
_g_story[3] = 'On 14 April 1950 the census enumerator found George R. Justus, 36, and Madeline J. Justus, 33, both born in Hungary and still not naturalized, at 2827 30th Ave W in Seattle. Each reported working 78 hours that week as a proprietor of a frozen-foods business (own business). With them were Martha E., 12, born Romania; Peter G., 2, born New York; and a maid, Hedwig Rengei, 61, a widow born in Austria. George later ran Justus Cedar Homes / Justus Solid Cedar Homes and, his obituary says, was C.E.O. of Spring Valley Montessori School. A FamilySearch naturalization index entry records George Robert Justus, born 14 August 1913, naturalized at Seattle on 15 February 1954, certificate no. 7165452 (the petition image itself is login-restricted). He married Madeleine at Satu Mare on 28 February 1946 (act 68-1946), as the marginal annotation on her birth entry 931 records; his 1995 obituary’s “28 February 1936” is the same day and month ten years early.'
_g_story[4] = 'George died on 30 August 1995 at Federal Way, aged 82. His Washington death certificate (DE_1995025934) names his parents as Louiz Jusztusz and Frederika Friedenthal, gives his occupation as C.E.O. of Cedar Home Mfg., and records cremation on 1 September 1995 at the Bonney-Watson Crematory, Seattle; the informant was his wife Madeleine J. Justus. His obituary in The News Tribune (Tacoma) names his children Marta Justus Foldi, Dr. Peter G. Justus of Bellevue and Dr. Robert E. Justus of Okanogan County, and eight grandchildren; a memorial service was held on 2 September 1995 at Wayside United Church of Christ, Federal Way. He is not the same man as his cousin György Justus (born 9 February 1913, son of Jakob Jonathan Justus), whom the Hőgyész family book lists separately.'
_g['story'] = _g_story
_gfacts = []
for f in _g.get('facts', []):
    if f.get('label') == 'Married':
        f = {'label': 'Married', 'value': 'Madeleine · 28 February 1946 · Satu Mare, Romania (act 68-1946, entered 4 March 1946) — marginal annotation on her birth entry 931; the 1995 obituary’s “28 February 1936” is ten years early', 'confidence': 'high'}
    elif f.get('label') == 'Burial':
        f = {'label': 'Cremation', 'value': 'Cremated 1 September 1995 at Bonney-Watson Crematory, Seattle — Washington death certificate DE_1995025934 (informant Madeleine J. Justus)', 'confidence': 'high'}
    elif f.get('label') == 'Arrival':
        f = {'label': 'Arrival', 'value': 'New York, 1948 — index rows for Magdalena and Marta Justus; “Georges Justus” probable only (an Arolsen record describes a different Georges Justus b. 1895 Pécs); no manifest read', 'confidence': 'medium'}
    _gfacts.append(f)
_gfacts.insert(4, {'label': 'Naturalized', 'value': '15 February 1954 · Seattle, King County, Washington — certificate no. 7165452 (FamilySearch Washington naturalization index; image login-restricted)', 'confidence': 'high'})
_gfacts.append({'label': 'Death certificate', 'value': 'Washington DE_1995025934: died 30 August 1995 at home, 36601 Pacific Hwy S., Federal Way; parents Louiz Jusztusz and Frederika Friedenthal; surviving spouse Madeleine J. Schonberger; informant Madeleine J. Justus', 'confidence': 'high'})
_g['facts'] = _gfacts
_g['sources'] = sorted(set(list(_g.get('sources', [])) + ['X168', 'X173', 'X174', 'X178']))
_g['notes'] = 'Parentage proved by his 1913 Hőgyész civil birth entry no. 94 (X93). Do not confuse with cousin György Justus (b. 9 Feb 1913, son of Jakob Jonathan Justus). Naturalized 15 February 1954 at Seattle, certificate 7165452 (index only, X174; the 1950 census shows him not yet naturalized). Washington death certificate DE_1995025934 (X173): parents Louiz Jusztusz and Frederika Friedenthal, informant Madeleine J. Justus, cremated 1 September 1995 at Bonney-Watson Crematory, Seattle (no burial). Married Madeleine at Satu Mare on 28 February 1946 (entrl 931 annotation, X168); the obituary date 1936 is ten years early. The SS-5 parent names come from a derivative transcript; the 1948 “Georges Justus” New York index row is ambiguous with an Arolsen-recorded Justus Georges b. 1895 Pécs.'
_spouse('J_George', 'J_Madeleine', '28 February 1946', 'Satu Mare, Romania',
        'Married 28 February 1946 at Satu Mare (act 68-1946, entered 4 March 1946) per the marginal annotation on Madeleine’s birth entry 931; the 1995 obituary says 28 February 1936 (ten years early); parents of Peter and Robert', 'documented')
_spouse('J_Madeleine', 'J_LadislauKrausz', '7 May 1935', 'Oradea, Bihor, Romania',
        'Married 7 May 1935 at Oradea (act 254-1935, entered 9 May 1935); divorced 9 January 1946 (judgment 1445 of the Tribunal Oradea Mare, Sec. II) — both from the annotations on entry 931', 'documented')

# --- J_Jeno: parents and one couple now documented; keeps b. 18 May 1891, d. 9 Feb 1945 Wille ---
_j = people['J_Jeno']
_j.update({
    'story': [
        'Jenő (Eugen / Eugene Joseph) Schönberger was born on 18 May 1891 at Nagyvárad (Oradea), son of Sámuel Schönberger and Johanna Bleier. He worked as a kereskedősegéd, a shop assistant. On 29 March 1914 he married Hani Berger (born 4 April 1890), daughter of Salamon Berger and Regina Leitmann, at Oradea; the civil marriage entry no. 141 (book BH-F-00032-01509-00033, p. 169) records both sets of parents and the bride’s residence at Rómer u. 5.',
        'The same couple appears in the Oradea civil birth registers: entry 931 records their daughter Magdolna, born 2 September 1916 at Templomtér 13 and registered on 3 October 1916 (she is Madeleine, as the entry’s marginal annotations show), and entry 385 records Gabriella, born 18 April 1918 at Szacsvay u. 10 and registered on 29 April 1918. In 1916 the father is Schönberger Jenő, shop assistant, aged 25, and the mother Berger Jani/Hani, aged 26; in 1918 he is 28 and she 27. The 1914 marriage, the 1916 birth and the 1918 birth therefore belong to one couple: Jenő b. 18 May 1891 (Sámuel and Johanna Bleier) and Hani/Janka Berger (Salamon and Regina Leitmann).',
        'Yad Vashem item 17492892 records Jenő Schönberger (Jeno Schonberger), born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née Berger, deported in 1944, dying at Wille on 9 February 1945 of wounds from an air attack on the transport. That is researcher-submitted testimony, not a civil death record. The earlier research treated this man as a different Jenő, because Gabriella’s Page of Testimony and the Yizkor list call her mother Janka and Madeleine’s 1961 Rio card gives Johanna. Madeleine’s own birth entry 931 settles the question: it names her father Schönberger Jenő and her mother Berger Jani/Hani, and its annotations name Ladislau Krausz and George Justus; Hani, Jani, Janka and Johanna are forms of one name. The Oradea death entry 2025 of 26 November 1916 (Mrs Mihály Schönberger née Klein Magdolna, aged 73) is unrelated. The Oradea death-index row for Samuel Schönberger on 30 October 1916 is a possible link to his father but is index-only and unconfirmed.'
    ],
    'facts': [
        {'label': 'Born', 'value': '18 May 1891 · Nagyvárad (Oradea) — civil marriage entry 141 and Yad Vashem 17492892', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Sámuel Schönberger and Johanna Bleier — named in marriage entry 141; “Szamuel and Johanna née Bleier” in Yad Vashem 17492892', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Kereskedősegéd (shop assistant) — marriage 1914, Madeleine 1916, Gabriella 1918', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Hani/Janka Berger · 29 March 1914 · Oradea, entry 141 — named Hani in the civil registers and Janka/Johanna in testimony and the 1961 Rio card; one woman', 'confidence': 'high'},
        {'label': 'Children', 'value': 'Madeleine (Magdolna, b. 2 Sep 1916, entry 931), Gabriella (b. 18 Apr 1918, entry 385); Fredi (Alfred) probably, his 1920 register not digitised; Klara/Emeric Geni-tree only; Yizkor Imre probable brother, unlinked', 'confidence': 'high'},
        {'label': 'Died', 'value': '9 February 1945 · Wille — Yad Vashem 17492892 testimony: deported 1944, died of wounds from an air attack on the transport; civil death record not read', 'confidence': 'medium-high'},
        {'label': '1914 marriage', 'value': 'Entry 141, book BH-F-00032-01509-00033 p. 169 — image read: Jenő b. 18 May 1891, Sámuel & Johanna Bleier; bride Hani Berger b. 4 April 1890, Salamon & Regina Leitmann', 'confidence': 'high'},
        {'label': 'Fate', 'value': 'Deported in 1944; died at Wille 9 February 1945 (Yad Vashem testimony)', 'confidence': 'medium-high'},
    ],
    'sources': sorted(set(list(_j.get('sources', [])) + ['X168', 'X169', 'X179', 'X181'])),
    'notes': 'Corrected 25 December 2026 from the Oradea register images (X160–X162, X168–X169): entry 141 is the marriage of Jenő b. 18 May 1891 (parents Sámuel Schönberger & Johanna Bleier) and Hani Berger b. 4 April 1890 (parents Salamon Berger & Regina Leitmann); entry 931 is their daughter Magdolna = Madeleine; entry 385 is their daughter Gabriella. This is the man earlier called “the other Jenő” and Yad Vashem 17492892; Madeleine’s own birth entry 931 documents the father and mother, so Hani/Jani/Janka/Johanna are one woman. Yad Vashem 17492892 says he died at Wille on 9 February 1945 (testimony); the civil death record has not been read. The Oradea death entry 2025 (26 Nov 1916, aged 73) is unrelated. The 1920 birth register book 00062 that would name Fredi’s father is catalogued but not digitised (X165).'
})
_spouse('J_Jeno', 'J_Janka', '29 March 1914', 'Oradea, Bihor, Romania',
        'Oradea civil marriage entry 141: Schönberger Jenő (b. 18 May 1891) and Berger Hani (b. 4 April 1890); Hani, Jani, Janka and Johanna are forms of one name, documented by Madeleine’s own birth entry 931', 'documented')

# --- J_Janka: born 4 April 1890; naming variants resolved as one woman ---
_jk = people['J_Janka']
_jk.update({
    'name': 'Janka (Hani / Jani / Johanna) Schonberger née Berger',
    'displayName': 'Janka (Hani / Johanna) Schonberger',
    'given': 'Janka (Hani / Johanna)',
    'altNames': ['Janka Berger', 'Hani Berger', 'Hanni Berger', 'Jani Berger', 'Berger Jani', 'Johanna Berger', 'Hanna Berger', 'Hannah Berger',
                 'Janka née Berger', 'Hani née Berger', 'Hanni née Berger', 'Johanna Hannah Schönberger'],
    'sex': 'F', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'high',
    'birth': {'date': '1890-04-04', 'display': '4 April 1890', 'place': 'Nagyvárad (Oradea), Romania'},
    'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': 'Nagyvárad (Oradea), Bihor, Romania', 'deathPlace': '',
    'father': 'J_SalamonBerger', 'mother': 'J_ReginaLeitmann',
    'summary': 'Wife of Jenő Schönberger (b. 1891); named Hani/Jani Berger (b. 4 April 1890, daughter of Salamon Berger and Regina Leitmann) in the Oradea marriage entry 141 and in her daughter Madeleine’s own birth entry 931; the same woman called Janka in Yad Vashem and Yizkor testimony and Johanna in Madeleine’s 1961 Rio card (probable-high); murdered in the Shoah (no date or place stated).',
    'story': [
        'Hani (Jani, Hanni) Berger was born on 4 April 1890, according to the Oradea civil marriage entry no. 141, which records her as daughter of Salamon Berger and Regina Leitmann. On 29 March 1914 she married Jenő Schönberger (b. 18 May 1891) at Oradea; the entry describes her as a varrónő (seamstress), living at Rómer u. 5. As Hani/Jani she is named as the mother of Magdolna (Madeleine), born 2 September 1916 at Templomtér 13 (entry 931), and of Gabriella, born 18 April 1918 at Szacsvay u. 10 and registered 29 April 1918 (entry 385), her age given as 26 and 27.',
        'Other records use different forms of her name. Gabriella’s Yad Vashem Page of Testimony, a handwritten form signed by her husband Tibor Stern in 1999, calls her mother “Janka”; the Oradea Yizkor list has Jenő and Janka née Berger; Madeleine’s 1961 Rio de Janeiro immigration-card index gives “Johanna”; a Geni/MyHeritage family tree calls her Johanna Hannah/Hana. “Janka” is a Hungarian diminutive of Johanna, and Hani, Hanni and Jani are short forms of the same name; Madeleine’s own birth entry 931 names Berger Jani/Hani as her mother, so the civil-record mother and the Janka/Johanna of the testimony and Rio card are one woman under naming variants.',
        'A typed researcher’s Page of Testimony (7701924, submitted by Xavier Messalati of Jerusalem in 2008) and the Yizkor list record that Janka was murdered in the Shoah; no date, place or camp is stated, and no civil death record has been read. Fredi’s birth on 31 March 1920, in the not-yet-digitised register book 00062, remains to be documented; Klara and Emeric rest on the Geni tree alone, and the Yizkor “Imre” is probably a brother but is unlinked.'
    ],
    'facts': [
        {'label': 'Maiden name', 'value': 'Berger', 'confidence': 'high'},
        {'label': 'Name forms', 'value': 'Hani/Hanni/Jani (Oradea civil registers 1914, 1916, 1918), Janka (Yad Vashem/Yizkor), Johanna/Hannah (1961 Rio card, Geni tree) — one woman under forms of the same name', 'confidence': 'high'},
        {'label': 'Born', 'value': '4 April 1890 · Oradea civil marriage entry 141 (“szül. 1890. ápr. 4.”)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Salamon Berger and Regina Leitmann — named in marriage entry 141 as parents of Berger Hani', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Jenő Schönberger · 29 March 1914 · Oradea, entry 141 — named Hani in the civil registers and Janka/Johanna in testimony and the 1961 Rio card; one woman', 'confidence': 'high'},
        {'label': 'Children', 'value': 'Madeleine (Magdolna, 1916, entry 931), Gabriella (1918, entry 385); Fredi (Alfred) probably (1920 register not digitised); Klara/Emeric Geni-tree only; Yizkor Imre unlinked probable brother', 'confidence': 'medium-high'},
        {'label': 'Fate', 'value': 'Murdered in the Shoah — Yad Vashem Page of Testimony 7701924 / Yizkor list; no date or place stated', 'confidence': 'high'},
    ],
    'sources': sorted(set(list(_jk.get('sources', [])) + ['X168', 'X169', 'X179', 'X181'])),
    'notes': 'Civil marriage entry 141 (X160) names Berger Hani b. 4 April 1890, parents Salamon Berger & Regina Leitmann; her daughter Madeleine’s own birth entry 931 (X162) names her Berger Jani/Hani and carries the annotations naming Ladislau Krausz and George Justus; entry 385 (X161) names her as Gabriella’s mother. Yad Vashem 17492892 calls her Hanni née Berger; Yad Vashem PoT 3916937 and the Yizkor list call her Janka; the 1961 Rio card says Johanna; Geni says Johanna Hannah/Hana. Hani, Hanni, Jani, Janka and Johanna are naming variants of one woman; her parents are attached on the strength of marriage entry 141. No death date or place is stated in the testimony.'
})

# --- J_Gabriella: ages 28/27, registered 29 Apr 1918; annotation corrected; Ella = Gabriella ---
_gb = people['J_Gabriella']
_gb.update({
    'name': 'Gabriella Ela Schonberger Stern', 'displayName': 'Gabriella (Ela) Schonberger Stern', 'given': 'Gabriella Ela', 'surname': 'Schonberger',
    'altNames': ['Gabriella Ela', 'Gabriella (Ela)', 'Ella', 'Ella Schönberger', 'Ela Stern', 'Schönberger Ella'],
    'birth': {'date': '1918-04-18', 'display': '18 April 1918', 'place': 'Nagyvárad (Oradea), Romania'},
    'death': {'date': '1945-04-29', 'display': '29 April 1945 (civil death recorded; death march, 1945)', 'place': 'on a death march; civil death recorded at Oradea'},
    'birthPlace': 'Nagyvárad (Oradea), Bihor, Romania (Szacsvay u. 10)',
    'deathPlace': 'Death march, 1945 (civil death recorded 29 April 1945)',
    'story': [
        'Gabriella (Ela) was born on 18 April 1918 at Nagyvárad (Oradea) and registered in the civil birth register on 29 April 1918 (book BH-F-00032-01509-00060, entry 385). The record names her father as Schönberger Jenő, a kereskedősegéd (shop assistant), aged 28, and her mother as Berger Jani/Hani, aged 27, and gives the family address as Nagyvárad, Szacsvay u. 10.',
        'A Romanian annotation on the entry records her civil death: “Înscrisă din viață la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septemvrie 1946. 19 Decemvrie 1946.” — deregistered as deceased on 29 April 1945, death act no. 1132 of 2 September 1946, annotation of 19 December 1946 (an earlier reading put the death act a year too early). Her Yad Vashem Page of Testimony, a handwritten form signed by her husband Tibor Stern at Ramat Hasharon on 13 September 1999, gives her as born in April 1918, father Jeno Schonberger, mother Janka, and says she died in 1945 on a death march at the end of the war; the family documentary says she died in March 1945, two days before liberation.',
        'She is the “Ella” of the Yizkor list: a Nagyvárad newspaper notice of 11 January 1941 announces the marriage of “Schönberger Ella és Stern Tibor”, and the 1981 A Tegnap városa list names her both as “Schönberger Ella” and as “Stern Tibor, née Schönberger Gabriella”. She lived at 13 Sztaroveszky Street with Tibor Stern, was forced into the Nagyvárad ghetto and deported in 1944, and died in 1945 on a death march. Hani/Jani is the same mother called Janka in the testimony.'
    ],
    'facts': [
        {'label': 'Born', 'value': '18 April 1918 · Nagyvárad (Oradea), Szacsvay u. 10 — civil birth entry 385 (book 00060), registered 29 April 1918', 'confidence': 'high'},
        {'label': 'Parents in civil record', 'value': 'Schönberger Jenő, kereskedősegéd (shop assistant), age 28, and Berger Jani/Hani, age 27 — one woman with the Janka of the testimony', 'confidence': 'high'},
        {'label': 'Civil death annotation', 'value': 'Civil death recorded 29 April 1945; death act no. 1132 of 2 September 1946; annotation of 19 December 1946', 'confidence': 'high'},
        {'label': 'Died', 'value': '1945 · death march (Yad Vashem 3916937; family says March 1945; civil death recorded 29 April 1945)', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'Tibor Stern (m. January 1941, per the Nagyvárad notice)', 'confidence': 'high'},
        {'label': 'Also known as', 'value': '“Ella” — marriage notice “Schönberger Ella és Stern Tibor” (11 January 1941); the 1981 Yizkor list names her both ways', 'confidence': 'high'},
    ],
    'sources': sorted(set(list(_gb.get('sources', [])) + ['X168', 'X179', 'X181'])),
    'notes': 'Birth entry 385 image read (X161): father Jenő Schönberger, shop assistant, age 28; mother Berger Jani/Hani, age 27; registered 29 April 1918; address Szacsvay u. 10. Later annotation: “Înscrisă din viață la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septemvrie 1946. 19 Decemvrie 1946.” — civil death recorded 29 April 1945, death act 1132 of 2 September 1946, entered 19 December 1946 (an earlier reading of the death act’s year was wrong). “Ella” is Gabriella (1941 marriage notice; 1981 Yizkor list). Sister of Madeleine. Hani/Jani is the same mother called Janka in the testimony.'
})

# --- J_Fredi: Hani/Janka equation documented; parent probability unchanged ---
_fr = people['J_Fredi']
_fr_story = list(_fr.get('story', []))
_fr_story[0] = _fr_story[0].replace(
    'The register images of 1914, 1916 and 1918 make it probable that his parents were Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and Hani Berger (probably the Janka/Johanna of the family testimony), but Hani = Janka is not directly proved and no record yet names Fredi as their son.',
    'The register images of 1914, 1916 and 1918 — and Madeleine’s own birth entry 931 — make it probable that his parents were Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and Hani/Jani/Janka Berger (b. 4 April 1890, Salamon Berger and Regina Leitmann), but no record yet names Fredi as their son.')
_fr['story'] = _fr_story
_fr_facts = list(_fr.get('facts', []))
for _f in _fr_facts:
    if _f.get('label') == 'Parents':
        _f['value'] = 'Probably Jenő Schönberger b. 18 May 1891 (Sámuel Schönberger & Johanna Bleier) and Hani/Jani/Janka Berger b. 4 April 1890 (Salamon Berger & Regina Leitmann) — one woman under naming variants; APESP index says “Eugen Schonberger” and “Hanna Berger”; Fredi’s own 1920 entry is unread, so the son link is probable, not proved'
_fr['facts'] = _fr_facts
_fr['sources'] = sorted(set(list(_fr.get('sources', [])) + ['X168']))

# --- J_Samuel / J_JohannaBleier / J_SalamonBerger / J_ReginaLeitmann small updates ---
for _pid in ('J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann'):
    people[_pid]['sources'] = sorted(set(list(people[_pid].get('sources', [])) + ['X168', 'X169']))
people['J_Samuel']['story'] = list(people['J_Samuel'].get('story', [])) + [
    'Madeleine’s own birth entry 931 (1916) names her father Schönberger Jenő, confirming the line to Sámuel and Johanna; the 30 October 1916 death index row for “Schonberger Samuel” remains unread.']
people['J_SalamonBerger']['story'] = [
    'The Oradea civil marriage register entry no. 141 of 29 March 1914 names the bride Berger Hani, born 4 April 1890, as daughter of Berger Salamon and Leitmann Regina. The same Hani/Jani appears as mother of Madeleine (entry 931, 1916) and Gabriella (entry 385, 1918), and the evidence of Madeleine’s own birth entry identifies her with the Janka of Yad Vashem and Yizkor and the Johanna of Madeleine’s 1961 Rio card.']
people['J_ReginaLeitmann']['story'] = list(people['J_SalamonBerger']['story'])

# ===========================================================================
# 3. Part 2 — Justus / Friedenthal / Goitein corrections
# ===========================================================================

# --- J_LajosFriedenthal (id kept) renamed Saul Friedenthal ---
_lf = people['J_LajosFriedenthal']
_lf.update({
    'name': 'Saul Friedenthal', 'displayName': 'Saul Friedenthal', 'given': 'Saul', 'surname': 'Friedenthal',
    'sex': 'M', 'living': False, 'generation': 7, 'line': 'justus', 'confidence': 'medium-high',
    'altNames': ['Friedenthal Saul', 'Saul Friedenthal'],
    'death': {'date': '', 'display': 'Before 1913', 'place': 'Unknown'},
    'summary': 'Father of Rafael Friedenthal; named as already deceased in Rafael’s 1913 Kecskemét death entry, re-read at 4× zoom as “néhai Friedenthal Saul” (not Lajos); the Hőgyész family book independently names Rafael’s father Saul Friedenthal.',
    'story': [
        'Saul Friedenthal is named in the 1913 Kecskemét civil death entry of his son Rafael as already deceased (“néhai Friedenthal Saul”), together with Rafael’s mother the late Róza Mandel (“néhai Mandel Róza”). The earlier research misread the first given name as “Lajos”; a 4× zoom of the cell reads Saul, and the Hőgyész family book (Online-OFB I28584) independently names Rafael’s father as Saul FRIEDENTHAL.',
        'The family book gives Rafael’s mother as Helena MEISEL, dead before 1880, which conflicts with Róza Mandel in the death entry; both are preserved, and Róza Mandel remains the mother linked here on the primary record. No date or place of death, occupation, parents or other children of Saul have been found.'
    ],
    'facts': [
        {'label': 'Known only from', 'value': 'Son Rafael’s 1913 Kecskemét death entry (named as “néhai Friedenthal Saul”); Online-OFB I28584 independently names father Saul FRIEDENTHAL', 'confidence': 'high'},
        {'label': 'Wife', 'value': 'Róza Mandel (per the 1913 death entry); the OFB instead names Helena Meisel, d. before 1880 — conflict kept', 'confidence': 'medium-high'},
        {'label': 'Dates and parents', 'value': 'Unknown', 'confidence': 'open'},
    ],
    'sources': ['X112', 'X171', 'X170', 'X98'], 'tags': ['friedenthal', 'open'],
    'notes': 'Corrected 25 December 2026 from “Lajos” to Saul Friedenthal: the 1913 Kecskemét death entry 1028 parents’ cell re-read at 4× zoom (X171) and OFB I28584 agree on Saul; the OFB gives the mother as Helena Meisel (d. before 1880), conflicting with Róza Mandel in the death entry — both preserved, Róza linked.'
})
_spouse('J_LajosFriedenthal', 'J_RozaMandel', '', '', 'Parents of Rafael (named in his 1913 death entry as Friedenthal Saul and Mandel Róza; OFB gives Saul Friedenthal but mother Helena Meisel — conflict kept)', 'medium-high')

_r = people['J_RozaMandel']
_r['story'] = ['Róza Mandel is named in the 1913 Kecskemét civil death entry of her son Rafael as already deceased (“néhai Mandel Róza”), together with Rafael’s father the late Saul Friedenthal (“néhai Friedenthal Saul”; first misread as “Lajos”). The Hőgyész family book (Online-OFB I28584) instead gives Rafael’s mother as Helena MEISEL, dead before 1880 — a conflict that is preserved; Róza Mandel remains the mother linked here on the primary record.',
              'No dates, birthplace, parents or other children of Róza have been found.']
_r['facts'] = [
    {'label': 'Known only from', 'value': 'Son Rafael’s 1913 Kecskemét death entry (named as “néhai Mandel Róza”)', 'confidence': 'high'},
    {'label': 'Husband', 'value': 'Saul Friedenthal (named in the 1913 death entry; first misread as Lajos)', 'confidence': 'high'},
    {'label': 'Conflict', 'value': 'Online-OFB I28584 gives Rafael’s mother as Helena Meisel (d. before 1880), not Róza Mandel', 'confidence': 'open'},
    {'label': 'Dates and parents', 'value': 'Unknown', 'confidence': 'open'}]
_r['sources'] = ['X112', 'X171', 'X170', 'X98']
_r['notes'] = 'Named as Rafael’s mother in the 1913 death entry (X112, re-read X171); the OFB instead names Helena Meisel (X170). Both preserved.'

# --- J_HelenaMeisel: OFB-only conflicting mother of Rafael (unlinked) ---
add_person('J_HelenaMeisel',
    name='Helena Meisel', displayName='Helena Meisel', given='Helena', surname='Meisel', sex='F', living=False, generation=7, line='justus', confidence='lead',
    altNames=['Meisel Helena', 'Helena Meisel'],
    death={'date': '', 'display': 'Before 1880 (per OFB)', 'place': ''},
    summary='Named by the Hőgyész family book (Online-OFB I28584) as the mother of Rafael Friedenthal, dead before 1880; this conflicts with Rafael’s 1913 Kecskemét death entry, which names his mother as the late Róza Mandel. Kept as an unresolved, unlinked lead.',
    story=['The Hőgyész family book (Online-OFB I28584) gives Rafael Friedenthal’s parents as Saul FRIEDENTHAL and Helena MEISEL, “† bef. 1880”. Rafael’s 1913 Kecskemét civil death entry, the primary record, names his parents as the late Friedenthal Saul and the late Mandel Róza. Both readings are preserved; Helena Meisel is not linked as Rafael’s mother, and the conflict (two wives, a stepmother, or an error in the compiled book) is left open.'],
    facts=[{'label': 'Named by', 'value': 'Online-OFB Hőgyész I28584 (compiled family book): mother of Rafael Friedenthal, d. before 1880', 'confidence': 'medium'},
           {'label': 'Conflict', 'value': 'Rafael’s 1913 Kecskemét death entry (original image) names his mother as the late Róza Mandel — unresolved; not linked as mother', 'confidence': 'open'}],
    father=None, mother=None, sources=['X170', 'X112', 'X171'], tags=['friedenthal', 'open'],
    notes='OFB-only name; deliberately unlinked because the 1913 death entry (primary) names Róza Mandel as Rafael’s mother.')

# --- J_Rafael: parents Saul & Róza; OFB conflict; CDEC children; burial ---
_rf = people['J_Rafael']
_rf['story'] = [
    'Rafael Friedenthal was born about 1836 at Bonyhád, according to the Hőgyész family book, and worked as a szatócs (grocer) at Mucsi, Tolna County, and in 1880 as a Kaufmann (merchant) at Bátaszék, later as a kereskedő (merchant) at Kecskemét. He was named as Friderika’s father in her marriage entry of 3 November 1912 (Hőgyész entry no. 34).',
    'His death entry, Kecskemét civil death register 1913 no. 1028, records that he died on 15 November 1913, aged 77, a retired merchant living at Kecskemét, V. Kurucz körút (?) 9; it names his wife as Goitein Verona and his parents as the late Friedenthal Saul and the late Mandel Róza. The parents’ cell was first misread as “Lajos”; a 4× zoom reads Saul, and the Hőgyész family book independently gives his father as Saul Friedenthal but his mother as Helena Meisel (d. before 1880) — a conflict with Róza Mandel that is kept.',
    'He had been married first to Natália Braun, who was dead by 1902; their son Ignác Friedenthal, born at Bátaszék on 25 July 1875, was a grocer in Kecskemét when he married Matilda Berger there on 4 November 1902, naming his father as Rafael Friedenthal of Mucsi. The identification of Ignác’s father with Friderika’s father is probable rather than absolute. By 1880 Rafael had married Verona Goitein (23 May 1880 at Hőgyész per the Hőgyész family book and FamilySearch tree; the register has not been seen). The Milan CDEC archive describes Rafael as a wine producer with thirteen children and names two further children: Ermanno (Hermann) Friedenthal, born at Bátaszék on 10 March 1881, Chief Rabbi of Kecskemét and later of Milan (d. 26 September 1970), and Gabor Bano Friedenthal (b. 22 August 1888, d. 10 February 1964 at Zürich), probably the “Bano Gabor” arriving at New York in 1956. The Kecskemét Jewish cemetery index records Rafael Friedenthal, 1836–1913, plot 11/721 (Find a Grave 165661388).'
]
_rf_facts = list(_rf.get('facts', []))
for _f in _rf_facts:
    if _f.get('label') == 'Parents':
        _f['value'] = 'Saul Friedenthal and Róza Mandel (1913 death entry, re-read at 4× zoom); the OFB gives father Saul Friedenthal but mother Helena Meisel (d. before 1880) — conflict kept'
    elif _f.get('label') == 'Burial':
        _f['value'] = 'Kecskemét Jewish cemetery, plot 11/721 (cemetery index; Find a Grave 165661388)'
_rf_facts.append({'label': 'Children', 'value': 'Friderika (with Verona); Ignác (with Natália, probable); Ermanno (Hermann) and Gabor Bano Friedenthal (with Verona, per CDEC and FamilySearch tree); thirteen children in all per CDEC', 'confidence': 'medium-high'})
_rf['facts'] = _rf_facts
_rf['sources'] = sorted(set(list(_rf.get('sources', [])) + ['X170', 'X171', 'X180', 'X182']))
_rf['notes'] = 'Death entry (X112, re-read at 4× zoom X171) names wife Verona Goitein and parents Saul Friedenthal and Róza Mandel; the OFB (X170) gives father Saul but mother Helena Meisel (d. before 1880) — conflict kept. Ignác is probably his son (half-brother of Friderika). Verona’s death in 1920 and the 1880 marriage are OFB/tree; the Kecskemét cemetery index (X180) records Rafael plot 11/721 and Verona (as Rafaelné Friedenthal née Goitein) plot 11/978. CDEC (X182) adds thirteen children, naming Ermanno and Gabor Bano.'

# --- J_Verona: birth 5 Feb 1846; burial plot 11/978; CDEC children ---
_v = people['J_Verona']
_v.update({
    'summary': 'Daughter of the Hőgyész rabbi Hermann (Zvi Hirsch) Goitein and Sarolta Teller (probable-high; the family book so states, no record names her as their daughter); first wife of Adolf Rubin and mother of Adolfine; second wife of Rafael Friedenthal and mother of Friderika Friedenthal, Ermanno and Gabor Bano; buried at Kecskemét plot 11/978.',
    'birth': {'date': '1846-02-05', 'display': '5 February 1846 (OFB; cemetery index 1845; tree says c. 1840)', 'place': 'Hőgyész, Tolna, Hungary'},
    'death': {'date': '1920', 'display': '1920 (OFB and cemetery index; no death entry read)', 'place': 'Kecskemét, Bács-Kiskun, Hungary'},
    'story': [
        'Veronika (Verona) Goitein was born at Hőgyész on 5 February 1846 according to the Hőgyész family book (Online-OFB I28585); the Kecskemét Jewish cemetery index gives 1845, and the FamilySearch tree about 1840. She was a daughter of the town’s rabbi Hermann (Zvi Hirsch / Ármin) Goitein and Sarolta née Teller, as the Hőgyész family book states; her brother Benedek Goitein’s 1921 death entry names the same parents. The family book also lists a duplicate “Fany” with the same birth date, which needs checking against the 1846 register.',
        'She married first Adolf Rubin (31 March 1868 at Hőgyész per the family book; not seen). Their daughter Adolfine Rubin, born about 1871, died in Budapest on 7 January 1927 as the wife of Zoltán Taubmann, her death entry naming her parents as the late Rubin Adolf and the late Goitein Veronika.',
        'She then married Rafael Friedenthal (23 May 1880 at Hőgyész per the family book; not seen). Their daughter Friderika was born in 1889; the CDEC archive in Milan names two more children of Rafael and Verona, Ermanno and Gabor Bano, and says they had thirteen children in all. Rafael’s 1913 Kecskemét death entry names her as his wife, Goitein Verona. She died at Kecskemét in 1920; no death register has been read. The Kecskemét Jewish cemetery index records her as “Friedenthal Rafaelné Goitein Verona, 1845–1920”, plot 11/978 (Find a Grave 165661389; ÖRÖKLÉT cemetery list).'
    ],
    'facts': [
        {'label': 'Born', 'value': '5 February 1846 · Hőgyész (OFB; cemetery index 1845; tree says c. 1840)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '1920 · Kecskemét (OFB and cemetery index; no death entry read)', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Hermann (Zvi Hirsch/Ármin) Goitein and Sarolta Teller (Hőgyész family book I28585; corroborated by brother Benedek’s death entry; no record names her as their daughter)', 'confidence': 'medium-high'},
        {'label': 'First husband', 'value': 'Adolf Rubin · 31 March 1868 · Hőgyész (OFB)', 'confidence': 'medium'},
        {'label': 'Second husband', 'value': 'Rafael Friedenthal · 23 May 1880 · Hőgyész (OFB)', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Adolfine Rubin (with Rubin); Friderika Friedenthal, Ermanno (Hermann) Friedenthal and Gabor Bano Friedenthal (with Rafael); thirteen children in all per CDEC', 'confidence': 'medium-high'},
        {'label': 'Burial', 'value': 'Kecskemét Jewish cemetery, plot 11/978 — “Friedenthal Rafaelné Goitein Verona, 1845–1920” (cemetery index; Find a Grave 165661389)', 'confidence': 'high'},
    ],
    'sources': sorted(set(list(_v.get('sources', [])) + ['X170', 'X180', 'X182'])),
    'notes': 'Dates conflict: tree c. 1840–1920; OFB 5 Feb 1846–1920; cemetery index 1845–1920. Parents named in OFB I28585 and supported by brother Benedek Goitein’s 1921 death entry; no record names Verona herself as their daughter. Burial confirmed by the Kecskemét Jewish cemetery index (plot 11/978, as Rafaelné Friedenthal née Goitein Verona). CDEC adds Ermanno and Gabor Bano among thirteen children.'
})
_spouse('J_Rafael', 'J_Verona', '23 May 1880 (OFB/tree)', 'Hőgyész (OFB/tree)',
        'Named as husband and wife in the 1913 death entry and 1912 marriage entry; the 23 May 1880 marriage is OFB/tree only. Parents of Friderika, and per CDEC of Ermanno and Gabor Bano', 'documented')

# --- New: Ermanno (Hermann) Friedenthal and Gabor Bano Friedenthal (CDEC / tree) ---
add_person('J_HermannErmanno',
    name='Ermanno (Hermann) Friedenthal', displayName='Ermanno (Hermann) Friedenthal', given='Ermanno (Hermann)', surname='Friedenthal',
    sex='M', living=False, generation=5, line='justus', confidence='medium-high',
    altNames=['Hermann Ermanno Friedenthal', 'Ermanno Friedenthal', 'Herman Ermanno Friedenthal'],
    birth={'date': '1881-03-10', 'display': '10 March 1881', 'place': 'Bátaszék, Tolna, Hungary'},
    death={'date': '1970-09-26', 'display': '26 September 1970', 'place': 'Milan, Italy'},
    birthPlace='Bátaszék, Tolna, Hungary', deathPlace='Milan, Italy',
    summary='Rabbi; born at Bátaszék on 10 March 1881, son of Rafael Friedenthal and Verona Goitein per the Milan CDEC archive; Chief Rabbi of Cuneo, Gorizia and from 1916 Kecskemét, then Chief Rabbi of Milan from 1945; died 26 September 1970.',
    story=[
        'Ermanno (Hermann) Friedenthal was born at Bátaszék on 10 March 1881, the son of Rafael Friedenthal and Verona Goitein, according to the CDEC (Milan) Richetti photographic archive person record (Fondo fotografico Richetti Elia Enrico). In 1908 he married Amelia Anna Laura Benedetta Campagnano. He was Chief Rabbi of Cuneo and then, from 1910 to 1914, of Gorizia; from 1916 he was Chief Rabbi of Kecskemét, where his youngest daughter Adele was born, and from 1945 until his death on 26 September 1970 he was Chief Rabbi of the Jewish Community of Milan.',
        'CDEC describes his father Raphael Friedenthal as a wine producer in Hungary and father of thirteen children, and independently names his brother Gabor Bano. The family fits Friderika Friedenthal’s family (son of Rafael and Verona), but no civil record naming him as a brother of Friderika has been read; the CDEC archive is a compiled secondary source. The FamilySearch tree’s “Herman Ermanno” is the same man.'
    ],
    facts=[
        {'label': 'Born', 'value': '10 March 1881 · Bátaszék, Tolna (CDEC)', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '26 September 1970 · Milan (CDEC)', 'confidence': 'medium-high'},
        {'label': 'Occupation', 'value': 'Rabbi: Chief Rabbi of Cuneo, Gorizia (1910–1914), Kecskemét (from 1916) and Milan (1945–1970)', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Rafael Friedenthal and Verona Goitein (CDEC and FamilySearch tree; compiled)', 'confidence': 'medium-high'},
        {'label': 'Wife', 'value': 'Amelia Anna Laura Benedetta Campagnano (m. 1908, CDEC)', 'confidence': 'medium-high'},
    ],
    father='J_Rafael', mother='J_Verona', sources=['X182', 'X110'], tags=['friedenthal', 'goitein', 'rabbi', 'justus'],
    notes='CDEC compiled record; no civil register image read. Probable son of Rafael and Verona (CDEC + FamilySearch tree); no record names Friderika as his sister.')

add_person('J_GaborBano',
    name='Gabor Bano Friedenthal', displayName='Gabor Bano Friedenthal', given='Gabor Bano', surname='Friedenthal',
    sex='M', living=False, generation=5, line='justus', confidence='medium-high',
    altNames=['Bano Gabor', 'Gabor Bano', 'Gabor Friedenthal Bano'],
    birth={'date': '1888-08-22', 'display': '22 August 1888', 'place': 'Hungary'},
    death={'date': '1964-02-10', 'display': '10 February 1964', 'place': 'Zürich, Switzerland'},
    birthPlace='Hungary', deathPlace='Zürich, Switzerland',
    summary='Son of Rafael Friedenthal and Verona Goitein per the Milan CDEC archive and the FamilySearch tree; alternative name Gabor Bano; married Alice Gruner; probably the “Bano Gabor” who arrived at New York in 1956; died at Zürich on 10 February 1964.',
    story=[
        'Gabor Bano Friedenthal — “Bano, Gabor” in the CDEC (Milan) Richetti archive — was born on 22 August 1888, the son of Rafael Friedenthal and Verona Goitein, married Alice Gruner, and died at Zürich on 10 February 1964. The FamilySearch tree gives the same parents and dates. On 25 September 1956 a “Bano Gabor”, born in Hungary and travelling on a U.S. passport, arrived at New York on the s.s. Queen Elizabeth with “Bano Gruner A.”; the identification of the passenger with Gabor Bano Friedenthal is probable, not proved by the list.',
        'He is probably a younger brother of Friderika Friedenthal; the evidence is compiled (CDEC person record and FamilySearch tree), not a record naming the siblings together.'
    ],
    facts=[
        {'label': 'Born', 'value': '22 August 1888 (CDEC)', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '10 February 1964 · Zürich (CDEC)', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Rafael Friedenthal and Verona Goitein (CDEC and FamilySearch tree)', 'confidence': 'medium-high'},
        {'label': 'Wife', 'value': 'Alice Gruner (CDEC)', 'confidence': 'medium-high'},
        {'label': '1956 arrival', 'value': 'Probably the “Bano Gabor” arriving at New York on 25 September 1956 on the Queen Elizabeth', 'confidence': 'medium'},
    ],
    father='J_Rafael', mother='J_Verona', sources=['X182', 'X116', 'X110'], tags=['friedenthal', 'goitein', 'justus'],
    notes='CDEC compiled record + FamilySearch tree; no civil record names him as Friderika’s brother. The 1956 passenger-list identification is probable only.')

# ===========================================================================
# 4. Part 2 — Móricz & Nina, their parents and grandparents (OFB Hőgyész)
# ===========================================================================
add_person('J_JakobJustitz',
    name='Jakob Justitz / Justus', displayName='Jakob Justitz', given='Jakob', surname='Justitz', sex='M', living=False, generation=7, line='justus', confidence='medium-high',
    altNames=['Jakob Justus', 'Justitz Jakob', 'Jakob Justitz'],
    birth={'date': '', 'display': 'c. 1833 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1914-08-08', 'display': '8 August 1914 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Hőgyész, Tolna, Hungary',
    summary='Hőgyész fish hawker (Hausierer, Fischhändler); son of Hermann Justitz and Hani Engel; husband of Rosi Bien (m. 24 February 1857, Hőgyész); father of Móricz Justus and Hermann Justus, per the Hőgyész family book (Online-OFB I26778).',
    story=['Jakob Justitz/Justus was born about 1833 at Hőgyész and died there on 8 August 1914, according to the Hőgyész family book (Online-OFB I26778). He worked as a Hausierer and Fischhändler (hawker and fish dealer); the family book gives his death informant as Moritz Justus, records his marriage to Rosi Bien at Hőgyész on 24 February 1857, and names his parents as Hermann Justitz and Hani Engel. It lists two sons, Moritz (Móricz) and Hermann Justus. All of this rests on the compiled family book; no register image has been read.'],
    facts=[{'label': 'Born', 'value': 'c. 1833 · Hőgyész (OFB)', 'confidence': 'medium-high'},
           {'label': 'Died', 'value': '8 August 1914 · Hőgyész (OFB)', 'confidence': 'medium-high'},
           {'label': 'Occupation', 'value': 'Hausierer, Fischhändler (hawker, fish dealer) — OFB', 'confidence': 'medium-high'},
           {'label': 'Parents', 'value': 'Hermann Justitz and Hani Engel (OFB)', 'confidence': 'medium'},
           {'label': 'Married', 'value': 'Rosi Bien · 24 February 1857 · Hőgyész (OFB)', 'confidence': 'medium-high'},
           {'label': 'Children', 'value': 'Moritz (Móricz) Justus and Hermann Justus (OFB)', 'confidence': 'medium-high'}],
    father='J_HermannJustitz', mother='J_HaniEngel', sources=['X170'], tags=['justus', 'justitz', 'hogyesz'],
    notes='Compiled OFB only (I26778); no primary register image read.')

add_person('J_RosiBien',
    name='Rosi (Sali) Bien', displayName='Rosi Bien', given='Rosi', surname='Bien', sex='F', living=False, generation=7, line='justus', confidence='medium-high',
    altNames=['Sali Bien', 'Rosi Bien', 'Bien Rosi'],
    birth={'date': '', 'display': 'c. 1836 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '', 'display': 'Before 1914 (OFB)', 'place': ''},
    birthPlace='Hőgyész, Tolna, Hungary',
    summary='Daughter of Salamon Bien and Esther Kohn; wife of Jakob Justitz (m. 24 February 1857, Hőgyész) and mother of Móricz Justus and Hermann Justus, per the Hőgyész family book (Online-OFB I26780).',
    story=['Rosi (Sali) Bien was born about 1836 at Hőgyész and had died before 1914, according to the Hőgyész family book (Online-OFB I26780). It names her parents as Salamon Bien (b. about 1788) and Esther Kohn (b. about 1798 at Mánfa, d. 24 April 1856 at Hőgyész), and gives her marriage to Jakob Justitz at Hőgyész on 24 February 1857. She was the mother of Móricz Justus and Hermann Justus. Compiled family book only; no register image read.'],
    facts=[{'label': 'Born', 'value': 'c. 1836 · Hőgyész (OFB)', 'confidence': 'medium-high'},
           {'label': 'Died', 'value': 'Before 1914 (OFB)', 'confidence': 'medium-high'},
           {'label': 'Parents', 'value': 'Salamon Bien (b. c. 1788) and Esther Kohn (b. c. 1798 Mánfa, d. 24 April 1856 Hőgyész) — OFB', 'confidence': 'medium'},
           {'label': 'Married', 'value': 'Jakob Justitz · 24 February 1857 · Hőgyész (OFB)', 'confidence': 'medium-high'},
           {'label': 'Children', 'value': 'Moritz (Móricz) Justus and Hermann Justus (OFB)', 'confidence': 'medium-high'}],
    father='J_SalamonBien', mother='J_EstherKohn', sources=['X170'], tags=['justus', 'bien', 'hogyesz'],
    notes='Compiled OFB only (I26780); no primary register image read.')

add_person('J_HermannJustitz',
    name='Hermann Justitz', displayName='Hermann Justitz', given='Hermann', surname='Justitz', sex='M', living=False, generation=8, line='justus', confidence='medium',
    altNames=['Hermann Justitz', 'Justitz Hermann'],
    summary='Named by the Hőgyész family book as the father of Jakob Justitz (Online-OFB I26778); nothing else is known of him.',
    story=['Hermann Justitz is named as the father of Jakob Justitz (b. about 1833) in the Hőgyész family book (Online-OFB I26778). No dates, occupation or parents are given for him, and no register entry has been read.'],
    facts=[{'label': 'Known only from', 'value': 'Online-OFB Hőgyész I26778: father of Jakob Justitz', 'confidence': 'medium'}],
    father=None, mother=None, sources=['X170'], tags=['justitz', 'open'],
    notes='Compiled OFB only; lead.')

add_person('J_HaniEngel',
    name='Hani Engel', displayName='Hani Engel', given='Hani', surname='Engel', sex='F', living=False, generation=8, line='justus', confidence='medium',
    altNames=['Hani Engel', 'Engel Hani'],
    summary='Named by the Hőgyész family book as the mother of Jakob Justitz (Online-OFB I26778); nothing else is known of her.',
    story=['Hani Engel is named as the mother of Jakob Justitz (b. about 1833) in the Hőgyész family book (Online-OFB I26778). No dates, parents or other details are given for her, and no register entry has been read.'],
    facts=[{'label': 'Known only from', 'value': 'Online-OFB Hőgyész I26778: mother of Jakob Justitz', 'confidence': 'medium'}],
    father=None, mother=None, sources=['X170'], tags=['justitz', 'open'],
    notes='Compiled OFB only; lead.')

add_person('J_SalamonBien',
    name='Salamon Bien', displayName='Salamon Bien', given='Salamon', surname='Bien', sex='M', living=False, generation=8, line='justus', confidence='medium',
    altNames=['Salamon Bien', 'Bien Salamon'],
    birth={'date': '', 'display': 'c. 1788 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary',
    summary='Named by the Hőgyész family book as the father of Rosi Bien (Online-OFB I26780); born about 1788 at Hőgyész. Nothing else is known of him.',
    story=['Salamon Bien was born about 1788 at Hőgyész and is named in the Hőgyész family book (Online-OFB I26780) as the father of Rosi (Sali) Bien and husband of Esther Kohn (b. about 1798 at Mánfa, d. 24 April 1856 at Hőgyész). No other details are given, and no register entry has been read.'],
    facts=[{'label': 'Born', 'value': 'c. 1788 · Hőgyész (OFB)', 'confidence': 'medium'},
           {'label': 'Wife', 'value': 'Esther Kohn (OFB)', 'confidence': 'medium'},
           {'label': 'Daughter', 'value': 'Rosi Bien (OFB)', 'confidence': 'medium'}],
    father=None, mother=None, sources=['X170'], tags=['bien', 'open'],
    notes='Compiled OFB only; lead.')

add_person('J_EstherKohn',
    name='Esther Kohn', displayName='Esther Kohn', given='Esther', surname='Kohn', sex='F', living=False, generation=8, line='justus', confidence='medium',
    altNames=['Esther Kohn', 'Kohn Esther'],
    birth={'date': '', 'display': 'c. 1798 (OFB)', 'place': 'Mánfa, Hungary'},
    death={'date': '1856-04-24', 'display': '24 April 1856 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Mánfa, Hungary', deathPlace='Hőgyész, Tolna, Hungary',
    summary='Named by the Hőgyész family book as the mother of Rosi Bien (Online-OFB I26780); born about 1798 at Mánfa, died 24 April 1856 at Hőgyész, wife of Salamon Bien.',
    story=['Esther Kohn was born about 1798 at Mánfa and died on 24 April 1856 at Hőgyész, according to the Hőgyész family book (Online-OFB I26780). She was the wife of Salamon Bien and mother of Rosi (Sali) Bien. No parents or other details are given, and no register entry has been read.'],
    facts=[{'label': 'Born', 'value': 'c. 1798 · Mánfa (OFB)', 'confidence': 'medium'},
           {'label': 'Died', 'value': '24 April 1856 · Hőgyész (OFB)', 'confidence': 'medium'},
           {'label': 'Husband', 'value': 'Salamon Bien (OFB)', 'confidence': 'medium'},
           {'label': 'Daughter', 'value': 'Rosi Bien (OFB)', 'confidence': 'medium'}],
    father=None, mother=None, sources=['X170'], tags=['bien', 'kohn', 'open'],
    notes='Compiled OFB only; lead.')

add_person('J_AbrahamGuthmann',
    name='Abraham Guthmann', displayName='Abraham Guthmann', given='Abraham', surname='Guthmann', sex='M', living=False, generation=7, line='justus', confidence='medium-high',
    altNames=['Abraham Guthmann', 'Guthmann Abraham', 'Guttmann Abraham'],
    birth={'date': '', 'display': 'c. 1799 (OFB)', 'place': 'Stupava, Hungary (today Slovakia)'},
    death={'date': '1890-12-28', 'display': '28 December 1890 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Stupava, Hungary (today Slovakia)', deathPlace='Hőgyész, Tolna, Hungary',
    summary='Born about 1799 at Stupava, died 28 December 1890 at Hőgyész; husband of Pepi Weiß and father of Nina Guthmann, per the Hőgyész family book (Online-OFB I28150).',
    story=['Abraham Guthmann was born about 1799 at Stupava and died on 28 December 1890 at Hőgyész, according to the Hőgyész family book (Online-OFB I28150). He was the husband of Pepi Weiß (b. about 1818 at Szakály, d. 8 February 1892 at Hőgyész) and father of Nina (Lina) Guthmann, who married Móricz Justus in 1882. No parents are given for him, and no register entry has been read.'],
    facts=[{'label': 'Born', 'value': 'c. 1799 · Stupava (OFB)', 'confidence': 'medium'},
           {'label': 'Died', 'value': '28 December 1890 · Hőgyész (OFB)', 'confidence': 'medium'},
           {'label': 'Wife', 'value': 'Pepi Weiß (OFB)', 'confidence': 'medium'},
           {'label': 'Daughter', 'value': 'Nina Guthmann (OFB)', 'confidence': 'medium-high'}],
    father=None, mother=None, sources=['X170'], tags=['guthmann', 'justus'],
    notes='Compiled OFB I28150 only; no primary register image read.')

add_person('J_PepiWeiss',
    name='Pepi Weiß', displayName='Pepi Weiß', given='Pepi', surname='Weiß', sex='F', living=False, generation=7, line='justus', confidence='medium-high',
    altNames=['Pepi Weiss', 'Pepi Weiß', 'Weiß Pepi'],
    birth={'date': '', 'display': 'c. 1818 (OFB)', 'place': 'Szakály, Hungary'},
    death={'date': '1892-02-08', 'display': '8 February 1892 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Szakály, Hungary', deathPlace='Hőgyész, Tolna, Hungary',
    summary='Born about 1818 at Szakály, died 8 February 1892 at Hőgyész; wife of Abraham Guthmann and mother of Nina Guthmann, per the Hőgyész family book (Online-OFB I28150).',
    story=['Pepi Weiß was born about 1818 at Szakály and died on 8 February 1892 at Hőgyész, according to the Hőgyész family book (Online-OFB I28150). She was the wife of Abraham Guthmann and mother of Nina (Lina) Guthmann. No parents are given for her, and no register entry has been read.'],
    facts=[{'label': 'Born', 'value': 'c. 1818 · Szakály (OFB)', 'confidence': 'medium'},
           {'label': 'Died', 'value': '8 February 1892 · Hőgyész (OFB)', 'confidence': 'medium'},
           {'label': 'Husband', 'value': 'Abraham Guthmann (OFB)', 'confidence': 'medium'},
           {'label': 'Daughter', 'value': 'Nina Guthmann (OFB)', 'confidence': 'medium-high'}],
    father=None, mother=None, sources=['X170'], tags=['guthmann', 'weiss', 'justus'],
    notes='Compiled OFB I28150 only; no primary register image read.')

add_person('J_HermannJustus',
    name='Hermann Justus', displayName='Hermann Justus', given='Hermann', surname='Justus', sex='M', living=False, generation=7, line='justus', confidence='medium-high',
    altNames=['Hermann Justus', 'Justus Hermann', 'Hermann Justitz'],
    birth={'date': '1860-05-20', 'display': '20 May 1860', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1921-05-27', 'display': '27 May 1921', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Hőgyész, Tolna, Hungary',
    summary='Master tailor (Schneidermeister) at Hőgyész; Móricz Justus’s brother, born 20 May 1860, died 27 May 1921, son of Jakob Justitz and Rosi Bien (Online-OFB I29711).',
    story=['Hermann Justus was born at Hőgyész on 20 May 1860 and died there on 27 May 1921, according to the Hőgyész family book (Online-OFB I29711). He was a Schneidermeister (master tailor) and a brother of Móricz Justus, son of Jakob Justitz and Rosi Bien. The family book gives two wives, Berta Zeiler (d. 2 August 1910) and Rosa Breuer (b. 8 March 1877, d. 8 July 1944 at Auschwitz; married 19 March 1911), and children Margaretha (b. 1899), Rosalia (b. 1901), Elisabeth (b. 1907) and Béla (b. at Koppányszántó). A Yad Vashem record for “Rachel Jusztusz” (b. 1877, widow of Hermann, murdered at Auschwitz 8 July 1944) matches Rosa Breuer, who may have borne the Hebrew name Rachel. The Béla parentage conflicts (Berta Zeiler per a Yad Vashem DEGOB card; Rosa Breuer per the family book) and is kept.'],
    facts=[{'label': 'Born', 'value': '20 May 1860 · Hőgyész (OFB I29711)', 'confidence': 'medium-high'},
           {'label': 'Died', 'value': '27 May 1921 · Hőgyész (OFB)', 'confidence': 'medium-high'},
           {'label': 'Occupation', 'value': 'Schneidermeister (master tailor) — OFB', 'confidence': 'medium-high'},
           {'label': 'Parents', 'value': 'Jakob Justitz and Rosi Bien (OFB)', 'confidence': 'medium-high'},
           {'label': 'Brother', 'value': 'Móricz Justus (OFB)', 'confidence': 'medium-high'},
           {'label': 'Wives', 'value': 'Berta Zeiler (d. 2 August 1910); Rosa Breuer (b. 1877, d. Auschwitz 8 July 1944), m. 19 March 1911 — OFB', 'confidence': 'medium'},
           {'label': 'Yad Vashem', 'value': '“Rachel Jusztusz” (b. 1877, widow of Hermann, murdered at Auschwitz 8 July 1944) probably = Rosa Breuer', 'confidence': 'medium'}],
    father='J_JakobJustitz', mother='J_RosiBien', sources=['X170', 'X121'], tags=['justus', 'hogyesz'],
    notes='Compiled OFB I29711; no civil register image read. Béla’s mother conflicts (Berta Zeiler per Yad Vashem DEGOB card vs Rosa Breuer per OFB) and is kept.')

# --- Spouses among the OFB generation ---
_spouse('J_JakobJustitz', 'J_RosiBien', '24 February 1857', 'Hőgyész, Tolna, Hungary', 'Married per Hőgyész family book (OFB I26778/I26780); parents of Móricz Justus and Hermann Justus', 'medium-high')
_spouse('J_HermannJustitz', 'J_HaniEngel', '', '', 'Parents of Jakob Justitz per OFB I26778', 'medium')
_spouse('J_SalamonBien', 'J_EstherKohn', '', '', 'Parents of Rosi Bien per OFB I26780', 'medium')
_spouse('J_AbrahamGuthmann', 'J_PepiWeiss', '', '', 'Parents of Nina Guthmann per OFB I28150', 'medium')
_spouse('J_Moricz', 'J_Nina', '12 December 1882', 'Hőgyész, Tolna, Hungary',
        'Married 12 December 1882 at Hőgyész per the Hőgyész family book (OFB I28149/I28150); parents of eleven children; named as Lajos’s parents in his 1912 marriage entry', 'medium-high')

# --- J_Moricz override ---
_m = people['J_Moricz']
_m.update({
    'name': 'Móricz (Moritz, Mor) Jusztusz / Justitz', 'displayName': 'Móricz (Moritz) Jusztusz', 'given': 'Móricz (Moritz)', 'surname': 'Jusztusz',
    'altNames': ['Moritz Justus', 'Moritz Justitz', 'Móricz Jusztusz', 'Mor Jusztusz', 'Móricz Justus'],
    'sex': 'M', 'living': False, 'generation': 6, 'line': 'justus', 'confidence': 'medium-high',
    'birth': {'date': '1858-01-13', 'display': '13 January 1858 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'death': {'date': '1929-03-24', 'display': '24 March 1929 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'birthPlace': 'Hőgyész, Tolna, Hungary', 'deathPlace': 'Hőgyész, Tolna, Hungary',
    'father': 'J_JakobJustitz', 'mother': 'J_RosiBien',
    'summary': 'Hőgyész small trader (Kleinhändler), coach proprietor and hired coachman (Mietwageninhaber, Lohnkutscher) at Kalaser Gasse 114; husband of Nina Guthmann (m. 12 December 1882, Hőgyész); son of Jakob Justitz and Rosi Bien; father of eleven children by the Hőgyész family book.',
    'story': [
        'Móricz (Moritz) Jusztusz/Justus — “Mor” in his grandson János’s testimony — was born at Hőgyész on 13 January 1858 and died there on 24 March 1929, according to the Hőgyész family book (Online-OFB, family report I28149). He was a Kleinhändler (small trader), Mietwageninhaber (coach proprietor) and Lohnkutscher (hired coachman); the family book gives his residence from 1894 to 1908 at Kalaser Gasse 114, Hőgyész, and also calls him “Moritz Justitz.”',
        'The family book names his parents as Jakob Justitz (b. about 1833, d. 8 August 1914 at Hőgyész), a Hausierer and Fischhändler, son of Hermann Justitz and Hani Engel, and Rosi Bien (b. about 1836, d. before 1914), daughter of Salamon Bien and Esther Kohn. It gives his marriage to Nina Guthmann on 12 December 1882 at Hőgyész and lists eleven children: Etel (1884–1942), Berta/Blanka (1885–1944 Auschwitz), Charlotte/Sarolta (1887–), Armin (1888–), Lajos (1889–1944), Adolf (1893–), Miksa (1894–), Josef (1895–1916 Hodonín), Salamon (1897–), Paula (1898–1944 Auschwitz) and Imre (1902–, Boldyrevka).',
        'He is named as Lajos’s father, with Nina Guthmann as mother, in Lajos’s own marriage entry of 3 November 1912 (Hőgyész entry no. 34). The Yad Vashem records for Paula and Blanka independently name their father as Mor and their mother as Nina née Guttmann/Gutmann. The “Mor and Regina” of Janos Justus’s Page of Testimony for Lajos therefore matches on the father’s name but not the mother’s; “Regina” is unexplained and is not merged with Nina. He predeceased his son Lajos and is not recorded as a Holocaust victim. His parents and the earlier generations (Hermann Justitz and Hani Engel; Salamon Bien and Esther Kohn) rest on the compiled family book only (medium-high); no register image or birth, marriage or death entry for them has been read.'
    ],
    'facts': [
        {'label': 'Born', 'value': '13 January 1858 · Hőgyész (OFB I28149)', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '24 March 1929 · Hőgyész (OFB I28149)', 'confidence': 'medium-high'},
        {'label': 'Occupation', 'value': 'Kleinhändler (small trader); Mietwageninhaber (coach proprietor); Lohnkutscher (hired coachman) — OFB', 'confidence': 'medium-high'},
        {'label': 'Residence', 'value': 'Kalaser Gasse 114, Hőgyész, 1894–1908 (OFB)', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Nina Guthmann · 12 December 1882 · Hőgyész (OFB)', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': '11: Etel, Berta/Blanka, Charlotte/Sarolta, Armin, Lajos, Adolf, Miksa, Josef, Salamon, Paula, Imre (OFB)', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Jakob Justitz (b. c. 1833, d. 8 Aug 1914; parents Hermann Justitz and Hani Engel) and Rosi Bien (b. c. 1836, d. before 1914; parents Salamon Bien and Esther Kohn) — OFB I28149', 'confidence': 'medium-high'},
    ],
    'sources': sorted(set(list(_m.get('sources', [])) + ['X170', 'X176'])), 'tags': ['justus', 'hogyesz'],
    'notes': 'OFB I28149 (captured 25 Dec 2026) adds parents, occupation, residence and the marriage date; compiled/medium-high. The 1912 marriage entry (X94) names Móricz and Nina as Lajos’s parents. “Mor and Regina” in Janos’s testimony conflicts on the mother’s name and is kept. Earlier generations rest on OFB only.'
})

# --- J_Nina override ---
_n = people['J_Nina']
_n.update({
    'name': 'Nina (Lina) Justus née Guthmann', 'displayName': 'Nina Guthmann', 'given': 'Nina', 'surname': 'Guthmann',
    'altNames': ['Nina Guthmann', 'Lina Guthmann', 'Nina Justus', 'Guthmann Nina', 'Guttmann Nina'],
    'sex': 'F', 'living': False, 'generation': 6, 'line': 'justus', 'confidence': 'medium-high',
    'birth': {'date': '1856-03-29', 'display': '29 March 1856 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'death': {'date': '1935-07-16', 'display': '16 July 1935 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'birthPlace': 'Hőgyész, Tolna, Hungary', 'deathPlace': 'Hőgyész, Tolna, Hungary',
    'father': 'J_AbrahamGuthmann', 'mother': 'J_PepiWeiss',
    'summary': 'Wife of Móricz Jusztusz (m. 12 December 1882, Hőgyész); daughter of Abraham Guthmann and Pepi Weiß; mother of eleven children by the Hőgyész family book; died 16 July 1935 at Hőgyész (informant her son Miksa; cause anaemia).',
    'story': [
        'Nina (Lina) Guthmann — Nina Justus after marriage — was born at Hőgyész on 29 March 1856 and died there on 16 July 1935, according to the Hőgyész family book (Online-OFB, family report I28150). The family book gives her death informant as her son Miksa Justus and the cause as Blutarmut (anaemia), and records her marriage to Móricz Justus at Hőgyész on 12 December 1882.',
        'It names her parents as Abraham Guthmann (b. about 1799 at Stupava, d. 28 December 1890 at Hőgyész) and Pepi Weiß (b. about 1818 at Szakály, d. 8 February 1892 at Hőgyész).',
        'She is named as Lajos’s mother, with Móricz as father, in Lajos’s marriage entry of 3 November 1912 (Hőgyész entry no. 34). The Yad Vashem records for her daughters Paula and Blanka name their mother as Nina (or “Lina”) née Guttmann/Gutmann, which corroborates her. Janos Justus’s Page of Testimony for Lajos instead gives “Mor and Regina”; “Regina” remains unexplained and is not merged with Nina. Her parents and grandparents rest on the compiled family book only (medium-high); no original register entry has been read.'
    ],
    'facts': [
        {'label': 'Born', 'value': '29 March 1856 · Hőgyész (OFB I28150)', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '16 July 1935 · Hőgyész (OFB; informant Miksa Justus; cause Blutarmut)', 'confidence': 'medium-high'},
        {'label': 'Maiden name', 'value': 'Guthmann / Guttmann — named in the 1912 marriage entry and Yad Vashem records for her daughters', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Móricz Jusztusz · 12 December 1882 · Hőgyész (OFB)', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': '11 (see Móricz)', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Abraham Guthmann (b. c. 1799 Stupava, d. 28 Dec 1890 Hőgyész) and Pepi Weiß (b. c. 1818 Szakály, d. 8 Feb 1892 Hőgyész) — OFB I28150', 'confidence': 'medium-high'},
    ],
    'sources': sorted(set(list(_n.get('sources', [])) + ['X170', 'X176'])), 'tags': ['justus', 'guthmann'],
    'notes': 'Named as Lajos’s mother in the 1912 marriage entry; “Regina” in Janos Justus’s testimony is unexplained and not merged. Yad Vashem records for Paula and Blanka give mother Nina/Lina née Guttmann/Gutmann. OFB I28150 adds parents, death informant Miksa and cause Blutarmut (compiled).'
})

# --- J_Miksa: explicit son of Móricz & Nina per OFB; survived, remarried, d. 1976 per OFB/burial index ---
_mk = people['J_Miksa']
_mk['death'] = {'date': '1976', 'display': '1976 (Budapest burial index; OFB)', 'place': 'Budapest, Hungary'}
_mk['deathPlace'] = 'Budapest, Hungary'
_mk['confidence'] = 'medium-high'
_mk['summary'] = 'Lajos Justus’s brother, explicitly named as a son of Móricz Justus and Nina Guthmann in the Hőgyész family book; textile merchant at Hőgyész; his first wife Erzsébet (Beila) Weiß and children Zsuzsanna, Terézia and György were murdered in 1944–45; he survived, remarried Margit Linksz in 1946 and died at Budapest in 1976 (buried Kozma Street cemetery, B/8/24).'
_mk['story'] = list(_mk.get('story', [])) + [
    'The Hőgyész family book’s separate report for Miksa (Online-OFB I39471) names him explicitly as the son of Moritz Justus and Nina Guthmann and a Textilhändler (textile merchant), with two wives: Elisabeth (Beila) Weiß (1893 – 8 July 1944 Auschwitz) and Margit Linksz (b. 1 March 1895 at Karád), married at Hőgyész on 11 August 1946. It lists children Jenő (b. 1921), Zsuzsanna (1922), Terézia (1924) and György (1929). The Budapest Kozma Street Jewish cemetery index records “Jusztusz Miksa, 82, 1894–1976, B / 8 / 24” and “Jusztusz Miksáné Linksz Margit, 70, 1895–1965”; Miksa therefore survived the Holocaust, remarried in 1946 and died in 1976.']
_mk_facts = list(_mk.get('facts', []))
for _f in _mk_facts:
    if _f.get('label') == 'Fate':
        _f['value'] = 'Survived; remarried Margit Linksz at Hőgyész on 11 August 1946; died at Budapest in 1976, buried Kozma Street cemetery B/8/24 (OFB I39471; Budapest burial index)'
    elif _f.get('label') == 'Occupation':
        _f['value'] = 'Textile merchant (Textilhändler) (OFB I39471)'
    elif _f.get('label') == 'Born':
        _f['confidence'] = 'medium-high'
_mk_facts.append({'label': 'Second wife', 'value': 'Margit Linksz (b. 1 March 1895 Karád), married 11 August 1946 at Hőgyész; buried Kozma Street 1965', 'confidence': 'medium-high'})
_mk['facts'] = _mk_facts
_mk['sources'] = sorted(set(list(_mk.get('sources', [])) + ['X170']))
_mk['notes'] = 'OFB I39471 explicitly names Miksa as son of Moritz Justus and Nina Guthmann, textile merchant, with wives Elisabeth Weiß and Margit Linksz (m. 11 Aug 1946) and children Jenő, Zsuzsanna, Terézia, György; Budapest Kozma Street burial index: Miksa 1894–1976, B/8/24, Margit Linksz 1895–1965. The Yad Vashem records for György and Edit say “Béla and Beila” where the family book says Miksa — kept as a conflict.'
_spouse('J_Miksa', 'J_ElisabethBeila', '', 'Hőgyész', 'Husband and wife (Yad Vashem names Miksa as husband; OFB names Elisabeth Weiß as first wife); parents of Zsuzsanna, Terezia and György (OFB)', 'medium-high')
_spouse('J_Miksa', 'Margit Linksz', '11 August 1946', 'Hőgyész, Tolna, Hungary', 'Second wife — Hőgyész family book (I39471) and Budapest Kozma Street burial index (Margit Linksz 1895–1965)', 'medium-high')

# --- J_Salamon: Sándor is not a brother (mother Guttmann Linka) ---
_sal = people['J_Salamon']
_sal['story'] = ['Salamon Jusztusz/Justus was born at Hőgyész on 22 February 1897, a son of Móricz Justus and Nina Guthmann. The Hőgyész family book records only that he was deceased; no occupation, marriage, place of death or fate is given.',
                 'A Yad Vashem “Sándor Jusztusz” (b. 22 February 1897, waiter, Budapest, survived) shares his birth date, and a 2002 Genforum message called Sándor Lajos’s brother. The 1946 Budapest survivor register gives Sándor’s mother as Guttmann Linka, so Sándor cannot be a son of Móricz and Nina on that record; he is best treated as an unproven relative, probably a Guthmann-side cousin. The two are not merged.']
_sal['facts'] = list(_sal.get('facts', [])) + [{'label': 'Sándor Jusztusz (b. 1897)', 'value': 'Unproven relative, probably a cousin on the Guttmann side — the 1946 Budapest survivor register gives his mother as Guttmann Linka; not a brother on that record; not merged', 'confidence': 'medium'}]
_sal['sources'] = sorted(set(list(_sal.get('sources', [])) + ['X176']))

# --- J_Ferenc: 1940 entry court annotation and witness signature ---
_fer = people['J_Ferenc']
_fer_story = list(_fer.get('story', []))
_fer_story[1] = 'On 17 December 1940 at Budapest he married Etelka Billitzer, born at Debrecen on 2 August 1916; the entry describes him as a construction draftsman (építési rajzoló) living at Budapest IV, Rákóczi út 60, and names his parents as Jusztus Lajos and Friedenthal Frida. The witness column names Jusztus Lajos of Rákóczi út 40, while the first witness signature reads “Jusztus János p.k.” — so his brother János, then twenty, probably signed in their father’s place. A later handwritten note in the register’s column 9, “Utólagos bejegyzések. Kiigazítások.”, records a Budapest I district court matter begun on 7 March 1950, case no. 96/1950, decided on 8 May 1957 under the name Török Sándor; such entries record dissolution by court judgment, so it is most probably a divorce annotation, not a correction of names. The first word and some abbreviations are uncertain.'
_fer['story'] = _fer_story
_fer['facts'] = list(_fer.get('facts', [])) + [
    {'label': '1940 entry annotation', 'value': 'Budapest I district court case no. 96/1950, begun 7 March 1950, decision 8 May 1957 (Török Sándor) — most probably a divorce/dissolution note, not a name correction', 'confidence': 'medium-high'},
    {'label': '1940 witness signature', 'value': 'First witness signature reads “Jusztus János p.k.” while the witness column names Jusztus Lajos — János (brother, b. 1920) probably signed in their father’s place', 'confidence': 'medium-high'}]
_fer['sources'] = sorted(set(list(_fer.get('sources', [])) + ['X172']))

# --- J_Jozsef: Haifa death and Sde Yehoshua burial documented ---
_jz = people['J_Jozsef']
_jz.update({
    'birth': {'date': '1918-02-10', 'display': '10 February 1918', 'place': 'Pécs, Baranya, Hungary'},
    'death': {'date': '1976-07-28', 'display': '28 July 1976', 'place': 'Haifa, Israel'},
    'birthPlace': 'Pécs, Baranya, Hungary (pécsváradi országút 54)',
    'deathPlace': 'Haifa, Israel (Sde Yehoshua cemetery, Kfar Samir)',
    'summary': 'Born at Pécs on 10 February 1918, the son of Jusztusz Lajos and Friedenthal Friderika; married Erzsébet in Budapest in 1938; died at Haifa on 28 July 1976 and buried in the Sde Yehoshua cemetery (Kfar Samir), per the Haifa Hevra Kadisha burial index and an Új Kelet death notice.',
    'story': [
        'József Jusztus/Justus was born at Pécs on 10 February 1918 and registered there on 27 February 1918, entry no. 124; the register names his parents as Jusztusz Lajos (a steam-mill supervisor, reading uncertain) and Friedenthal Friderika, both aged 28, living at Pécs, pécsváradi országút 54. The entry independently ties him to the same parents as George.',
        'The FamilySearch tree records his marriage in Budapest on 13 November 1938 to Erzsébet (born 30 January 1920, died 25 August 1988; surname not researched); the 1946 Budapest survivor register lists a József Jusztusz, born 1918 at Pécs, mother Friedenthal Frida, with his wife Erzsébet (born Fisch Erzsébet, 1922, Nyíregyháza) at VII. Nagyatádi Szabó utca 32. The Haifa Hevra Kadisha burial index (Gravez) records Yosef Yustus, son of Leib (Lajos), who died on 28 July 1976 and is buried at Haifa, Sde Yehoshua (Kfar Samir), block ו, row 30, spot 62. The FamilySearch tree and the Hőgyész family book agree on the date and place. A death notice in Új Kelet (Tel Aviv) of 29 July 1976 names mourners in Budapest, America and Brazil.'
    ],
    'facts': [
        {'label': 'Born', 'value': '10 February 1918 · Pécs (birth entry no. 124, registered 27 February 1918)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Jusztusz Lajos and Friedenthal Friderika — named in his birth entry', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Erzsébet (born Fisch Erzsébet) · 13 November 1938 · Budapest (FamilySearch tree; 1946 survivor register names the couple)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '28 July 1976 · Haifa, Israel — Hevra Kadisha Haifa burial index (Gravez); Új Kelet notice 29 July 1976', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Sde Yehoshua cemetery (Kfar Samir), Haifa — block ו, row 30, spot 62 (Hevra Kadisha Haifa index)', 'confidence': 'high'},
    ],
    'sources': sorted(set(list(_jz.get('sources', [])) + ['X175', 'X176'])),
    'notes': 'Birth and parentage proved by the 1918 Pécs birth entry. Death 28 July 1976 and burial in the Sde Yehoshua cemetery (Kfar Samir), block ו, row 30, spot 62, documented by the Hevra Kadisha Haifa burial index (Gravez, X175) and an Új Kelet death notice of 29 July 1976 naming mourners in Budapest, America and Brazil; the 1946 Budapest survivor register also places József and his wife in Budapest (X176).'
})

# --- J_Janos and J_Roberto: probable-strong, still lead ---
_jn = people['J_Janos']
_jn_story = list(_jn.get('story', []))
_jn_story[0] = _jn_story[0] + ' The 1946 Budapest survivor register (World Jewish Congress / Jewish Agency, Counted Remnant, via a transcription) lists a János Jusztusz, born 1920 at Pécs, mother Friedenthal Frida, with his wife Lívia (Lídia, née Weisz, b. 1920 at Eger) at Budapest VII, Szövetség u. 45 — an exact match to Lajos and Friderica’s son and to the Brazilian Janos’s wife. His Pages of Testimony for his parents, filled out in São Paulo on 4 October 1989, give his address as Av. G. Saville Dodd 642.'
_jn_story[2] = 'The identification of the Brazilian Janos with Lajos and Friderica’s son is now probable-strong: it rests on his own Yad Vashem survivor page, the Pages of Testimony he submitted for Lajos and Friderica (São Paulo, 4 October 1989, address Av. G. Saville Dodd 642), the 1946 Budapest survivor register entry naming his mother Friedenthal Frida and his wife Lívia, FamilySearch São Paulo marriage index entries for his daughters Julianne (1966) and Catarina (1972), and Folha de S.Paulo burial notices for Lídia (2005) and Janos (2013) at the Cemitério Israelita do Butantã (block q. 114, graves 50 and 51). Still no Brazilian or Hungarian record read names Janos’s parents directly (the São Paulo civil death record or an immigration card would), so the link remains probable, not proved. That he is Roberto Justus’s father is likewise probable: public press, his son’s book and the matching name, wife, dates and burial all agree, but no civil record naming his parents has been seen. If both links hold, Roberto Justus is George’s nephew.'
_jn['story'] = _jn_story
_jn['facts'] = list(_jn.get('facts', [])) + [
    {'label': '1946 survivor register', 'value': 'János Jusztusz, b. 1920 Pécs, mother Friedenthal Frida, wife Lívia (Lídia) Weisz b. 1920 Eger, at Budapest VII, Szövetség u. 45 — index transcription', 'confidence': 'medium-high'},
    {'label': '1989 Pages of Testimony', 'value': 'São Paulo, 4 October 1989; address Av. G. Saville Dodd 642; deportation stated as June 1944 to Auschwitz', 'confidence': 'high'}]
_jn['sources'] = sorted(set(list(_jn.get('sources', [])) + ['X176', 'X177']))
_jn['notes'] = 'Parentage rests on his Yad Vashem survivor page and the Pages of Testimony he submitted for Lajos and Friderica, the 1946 Budapest survivor register (János b. 1920 Pécs, mother Friedenthal Frida, wife Lívia Weisz), the Hőgyész family book and the FamilySearch tree; no record naming his parents directly has been read. The 1946 register, São Paulo marriage indices and Folha burial notices make the Roberto Justus link probable-strong, still not proved by a civil record. Only public facts are recorded.'

_rob = people['J_Roberto']
_rob_story = list(_rob.get('story', []))
_rob_story[0] = _rob_story[0] + ' Since then the 1946 Budapest survivor register, São Paulo marriage-index entries for his sisters Julianne and Catarina, and Folha de S.Paulo burial notices for his parents have strengthened the identification to probable-strong; still no record read names Janos’s parents, so the link remains probable, not proved.'
_rob['story'] = _rob_story
_rob_facts = list(_rob.get('facts', []))
for _f in _rob_facts:
    if _f.get('label') == 'Relationship to the archive family':
        _f['value'] = 'Probably a grandson of Lajos and Friderika; probably George’s nephew — probable-strong but not proved by a record naming Janos’s parents (lead)'
    elif _f.get('label') == 'Parents':
        _f['value'] = 'Janos and Lídia Justus (public press/books; São Paulo marriage indices and Folha notices) — probable, no civil record naming Janos’s parents seen'
_rob['facts'] = _rob_facts
_rob['sources'] = sorted(set(list(_rob.get('sources', [])) + ['X176', 'X177']))
_rob['notes'] = 'Living public figure. Only public facts. Parentage and the Janos link are probable-strong (Yad Vashem survivor page, 1946 Budapest survivor register, São Paulo marriage indices, Folha burial notices, press/books) but not proved by a civil record naming Janos’s parents; confidence stays lead.'

# --- J_Lajos and J_Friderica: June 1944 deportation, 1989 PoT date/address, Harc chronicle, OFB grandparents ---
_lj = people['J_Lajos']
_lj_story = list(_lj.get('story', []))
_lj_story[0] = _lj_story[0].rstrip() + ' The Hőgyész family book (Online-OFB I28149) names his paternal grandparents as Jakob Justitz and Rosi Bien and his maternal grandparents as Abraham Guthmann and Pepi Weiß (compiled).'
_lj_story[2] = 'Before the Second World War the couple lived at Harc, Tolna County. Both were deported in 1944 and murdered at Auschwitz; Randolph Braham records that Tolna’s Jews were taken through the Kaposvár entrainment centre to Auschwitz in early July 1944, with 4,790 Tolna Jews arriving on 9 July. Their son János’s Pages of Testimony, filled out in São Paulo on 4 October 1989 (address Av. G. Saville Dodd 642), give the deportation as June 1944 to Auschwitz. The Harc village chronicle (Sudár, 1999, p. 259) lists Jusztusz Lajos and Jusztusz Lajosné among the village’s wartime dead. The Pages of Testimony that preserve Lajos’s and Friderica’s names were submitted by their son János in São Paulo on 4 October 1989.'
_lj['story'] = _lj_story
_lj['sources'] = sorted(set(list(_lj.get('sources', [])) + ['X170', 'X176', 'X183']))
_lj['facts'] = [dict(f, value='1944 · Auschwitz (deported June 1944 from Harc, per János’s 1989 Pages of Testimony)') if f.get('label') == 'Died' else f for f in _lj.get('facts', [])]

_fri = people['J_Friderica']
_fri_story = list(_fri.get('story', []))
_fri_story[2] = 'The family lived at Harc, Tolna County, before the war. Friderica was deported in June 1944, according to János’s Pages of Testimony of 4 October 1989, and murdered at Auschwitz; the Hőgyész family book gives July 1944. Her son János submitted the Pages of Testimony for both parents in São Paulo on 4 October 1989. A monument-list entry (no. 9330972) calls her “Frida Jusztusz née Friedenthal” but wrongly gives her birth year as 1893.'
_fri['story'] = _fri_story
_fri['sources'] = sorted(set(list(_fri.get('sources', [])) + ['X170', 'X183']))

# ===========================================================================
# 5. Existing sources updated in place
# ===========================================================================
_upd_source('X14', **{
    'date': '1989-10-04',
    'quote': 'Page of Testimony (Emlék-Lap, form 2115676) for Lajos JUSTUS, filled out in São Paulo on 4 October 1989 by his son János Justus (address Av. G. Saville Dodd 642): born Hőgyész, Hungary, 12 September 1889 (as written on the form); father Mor Justus; mother Regina Justus; wife Friderica Friedenthal; residence Harc, Tolna; “DEPORTALAS 1944 JUN. AVSZWITZ.” (deported June 1944 to Auschwitz); relation “édesapám” (my father). Online index summary gives 1944; the original scan says June 1944.'})
_upd_source('X15', **{
    'date': '1989-10-04',
    'quote': 'Page of Testimony (Emlék-Lap, form 2115677) for Friderica JUSTUS, filled out in São Paulo on 4 October 1989 by her son János Justus (address Av. G. Saville Dodd 642): maiden name Friderica Friedenthal; born Mucsi, Hungary, 1 May 1889; husband Lajos Justus; residence Harc, Tolna; “DEPORTALAS 1944 JUN. AVSZWITZ.” (deported June 1944 to Auschwitz); mother’s name left blank; relation “édesanyám” (my mother).'})
_upd_source('X92', **{
    'quote': 'New York arrival index rows (no manifest read): “Magdalena Justus” (1948; M1417 7DH6-6KPZ; passenger list 24PR-FMC), “Marta Justus” (1948; 7DH6-62MM; 24PR-FMH), “Georges Justus” (1948; QVP8-8XGV). The “Georges” row is only a probable match to George Robert Justus: an Arolsen record describes a separate Justus Georges, born 1895 at Pécs (emigration record 3.1.3.1/80199294). Ship, exact date, ages, last residence and nearest relative remain unseen (FamilySearch sign-in; Ancestry paywall).'})
_upd_source('X90', **{
    'reliability': 'near-contemporary family obituary; its marriage date “28 February 1936” is ten years earlier than the civil register’s 28 February 1946 (Satu Mare) and is kept only as the obituary’s wording'})
_upd_source('X13', **{
    'shortTitle': 'Yad Vashem — Jeno Schoenberger (Yizkor list item 9476940; YV label “Tel Aviv 1984” unsupported — the four names are in the 1981 A Tegnap városa list)',
    'publisher': 'Yad Vashem, Hall of Names (source label “Nagyvarad; (Hebrew, Hungarian). Tel Aviv, 1984”; the 1984 Grossman memorial book was checked and lists other Schönbergers only)',
    'reliability': 'communal memorial list; Yad Vashem’s “Tel Aviv 1984” source label is not supported by the 1984 book’s necrology (see X181) and the four names are in the 1981 list',
    'quote': 'Jeno Schoenberger. He was married to Janka. Prior to WWII he lived in Nagyvarad, Romania. Jeno was murdered in the Shoah. Yad Vashem labels the source “Nagyvarad; (Hebrew, Hungarian). Tel Aviv, 1984”, but the 1984 Grossman memorial book’s Hebrew necrology pp. 450–451 lists only Chaim/Lea, Rudolf/Esther/Anna/Kato Schönberger; the four Yizkor items (9476940–9476943) belong to the 1981 A Tegnap városa list.'})
_upd_source('X111', **{
    'shortTitle': 'Budapest marriage entry no. 1644 — Jusztusz Ferenc & Billitzer Etelka, 17 Dec 1940; later court annotation (case 96/1950, 1950–1957) and witness signature “Jusztus János”',
    'quote': 'Budapest civil marriage register, 1940, entry no. 1644: Jusztusz Ferenc, construction draftsman (építési rajzoló), born Hőgyész 19 March 1915, resident Budapest IV, Rákóczi út 60, parents Jusztus Lajos and Friedenthal Frida; bride Billitzer Etelka, born Debrecen 2 August 1916, parents Billitzer Jónás and Krausz Julianna (probable); witness column names Jusztus Lajos (Rákóczi út 40) and Billitzer Dezső, but the first witness signature reads “Jusztus János p.k.” (brother János, b. 1920, probably signing in their father’s place). Column 9 note: “L. foly. [first word uncertain] 1950. márc. 7-én megkezdett a bpesti I. ker. bír. előtt 96/1950 sz. 1957. máj. 8-án Török Sándor bírói h. által.” = Budapest I district court case no. 96/1950, begun 7 March 1950, decision 8 May 1957 — most probably a divorce/dissolution annotation, not a name correction (X172).',
    'reliability': 'primary register image; the court-annotation reading (probably divorce) is medium-high; the witness-signature identification is high for what is written, medium for identifying János b. 1920'})
_upd_source('X112', **{
    'shortTitle': 'Kecskemét death entry no. 1028 — Rafael Friedenthal, 15 Nov 1913; parents re-read as “néhai Friedenthal Saul” and “néhai Mandel Róza” (not Lajos)',
    'quote': 'Kecskemét civil death register, 1913, entry no. 1028 (registered 16 November 1913): Friedenthal Rafael, retired merchant, Israelite, of Kecskemét V. Kurucz körút (?) 9, aged 77, died 15 November 1913 at 2:30 a.m.; wife Goitein Verona; parents “néhai Friedenthal Saul” and “néhai Mandel Róza” (the late Saul Friedenthal and the late Róza Mandel); cause senile exhaustion. The parents’ cell was first misread as “Lajos”; a 4× zoom reads Saul, and the Hőgyész family book independently names the father Saul Friedenthal but gives the mother as Helena Meisel (d. before 1880) — a conflict with Róza Mandel that is preserved (X171, X170).',
    'reliability': 'primary register image re-read at 4× zoom; father “Saul” high; the mother conflicts with the compiled OFB (Helena Meisel)'})
_upd_source('X160', **{
    'shortTitle': 'Oradea civil marriage register 1914, entry 141 (book BH-F-00032-01509-00033, p. 169) — Schönberger Jenő (b. 18 May 1891, Sámuel & Johanna Bleier) × Berger Hani (b. 4 April 1890, Salamon & Regina Leitmann), 29 March 1914',
    'quote': 'Oradea civil marriage register, 1913–1914, book BH-F-00032-01509-00033, register p. 169, entry (Folyó szám) 141; PDF reg_00033_part04.pdf p. 5 = register p. 169; image BH-FD-00032-01509-00033_0171.TIFF. Date/place: Nagyvárad, 1914. március 29. Groom: Schönberger Jenő, kereskedősegéd (shop assistant), izr., born 1891. május 18., residence Mvárad, Szinner u. 28, parents Schönberger Sámuel and Bleier Johanna. Bride: Berger Hani, varrónő (seamstress), izr., born 1890. ápr. 4., residence Mvárad, Rómer u. 5, parents Berger Salamon and Leitmann Regina. Witnesses: Erdős Lajos and Rudolf (surname partly legible); groom signed “Schönberger Jenő” (férj), bride signed “Berger Hani” (feleség); the registrar’s name is written across the page. Read in research/schonberger/evidence_browse2/ (marr1914_entry141_left_crop.png, _right_crop.png). The groom’s birth date and parents match Yad Vashem 17492892; the 1914 marriage, 1916 birth entry 931 and 1918 birth entry 385 are one couple (X162, X161, X168).',
    'reliability': 'primary civil-register image read directly; all key fields legible; one witness surname partly legible; earlier index-only row X150/X151 superseded'})
_upd_source('X161', **{
    'shortTitle': 'Oradea civil birth register 1918, entry 385 (book BH-F-00032-01509-00060) — Gabriella, daughter of Schönberger Jenő (shop assistant, 28) and Berger Jani/Hani (27), born 18 April 1918, registered 29 April 1918; annotation: civil death 29 April 1945, death act 1132 of 2 Sep 1946, entered 19 Dec 1946',
    'title': 'Oradea civil birth register, 1916–1918, book BH-F-00032-01509-00060, entry (Folyó szám) 385: Gabriella, daughter of Schönberger Jenő and Berger Jani/Hani, born 18 April 1918 at Nagyvárad, Szacsvay u. 10 — original register image read',
    'publisher': 'Arhivele Naționale ale României, Descoperă portal; Oradea civil registration book BH-F-00032-01509-00060 (PDF reg_00060_part07.pdf p. 17 = register p. 270; cid 9919012); original register image read',
    'quote': 'Oradea civil birth register, 1916–1918, book BH-F-00032-01509-00060, entry (Folyó szám) 385; PDF reg_00060_part07.pdf p. 17 = register p. 270. Registered 1918. ápr. 29.; born 1918. ápr. 18. Child: Gabriella, leány (girl), izr. Father: Schönberger Jenő, kereskedősegéd (shop assistant), izr., age 28. Mother: Berger Jani/Hani, izr., age 27. Residence: Nagyvárad, Szacsvay u. 10. Facing-page annotation: “Înscrisă din viață la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septemvrie 1946. 19 Decemvrie 1946.” — deregistered as deceased on 29 April 1945; death act no. 1132 of 2 September 1946; annotation of 19 December 1946. Crops: research/schonberger/evidence_browse2/gabriella_birth385_entry_crop.png, gabriella_birth385_annot.png. The same Hani/Jani is named as mother in entry 931 (X162); “Ella” is Gabriella (X179).',
    'reliability': 'primary civil-register image read directly; parents’ ages 28 and 27 (corrected from 26/27); annotation re-read: death act of 2 September 1946, entered 19 December 1946 (not 2 September / 13 December 1945)'})
_upd_source('X162', **{
    'shortTitle': 'Oradea civil birth register 1916, entry 931 (book BH-F-00032-01509-00059, printed p. 236) — Magdolna (= Madeleine), daughter of Schönberger Jenő (shop assistant, 25) and Berger Jani/Hani (26), born 2 September 1916, registered 3 October 1916, Templomtér 13; three marginal annotations',
    'title': 'Oradea civil birth register, 1915–1916, book BH-F-00032-01509-00059, printed page 236, entry (Folyó szám) 931: Magdolna (= Madeleine), daughter of Schönberger Jenő and Berger Jani/Hani, born 2 September 1916 at Nagyvárad, Templomtér 13 — original register image read, with three Romanian marginal annotations',
    'publisher': 'Arhivele Naționale ale României, Descoperă portal; Oradea civil registration book BH-F-00032-01509-00059 (1915.06.30–1916.12.22; PDF BH-FD-00032-01509-0059_05.PDF p. 34 = printed p. 236; cid 9919011); original register image read',
    'date': 'born 2 September 1916, registered 3 October 1916; read 25 December 2026',
    'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919011',
    'type': 'civil birth register (original image read)',
    'reliability': 'primary civil-register image read directly; parents, ages, dates and address legible; entry number 931 and printed page 236 (an earlier pass misread both the entry number and the page); the marginal annotations are separate source X168',
    'quote': 'Oradea civil birth register, 1915–1916, book BH-F-00032-01509-00059, printed page 236, entry (Folyó szám) 931; PDF BH-FD-00032-01509-0059_05.PDF p. 34 = printed p. 236. Registered 1916. okt. 3.; born 1916. szept. 2. Child: Magdolna, leány (girl), izr. Father: Schönberger Jenő, kereskedősegéd (shop assistant), izr., 25. Mother: Berger Jani [Hani], izr., 26. Residence: Nagyvárad, Templomtér 13. Declarant/signatory: Schönberger Jenő. Facing page, column 10 “Utólagos bejegyzések” (Romanian, three notes, X168): (1) “Căsătorită cu Ladislau Krausz în comuna Oradea la 7 Maiu 1935. Actul No. 254-1935, la 9 Maiu 1935.” (2) “Căsătoria s’a desfăcut prin sentința de divorț No. 1445 a Tribunalului Oradea Mare, Secția II-a, la 9 Ianuarie 1946.” (3) “Căsătorită cu George Justus în comuna Satu-Mare, la 28 Februarie 1946. Act. No. 68-1946, la 4 Martie 1946.” Entry 931 is Madeleine’s own birth entry; the family/Rio-card date 2 October 1916 is probably an error for 2 September 1916 (registered 3 October). Crops: research/schonberger/evidence_browse2/magdolna_birth931_entry_crop.png, magdolna_birth931_annot_top.png, magdolna_birth931_annotations.png.'})
_upd_source('X163', **{
    'shortTitle': 'Oradea civil death register 1916, entry 2025 (book BH-F-00032-01509-00072, p. 234) — Mrs Mihály Schönberger née Klein Magdolna, aged 73, died 26 Nov 1916 — unrelated to Madeleine; “Schonberger Samuel” (30 Oct 1916, p. 207) index only',
    'title': 'Oradea civil death register, 1916, book BH-F-00032-01509-00072, printed page 234, entry 2025: Schönberger Mihályné née Klein Magdolna, aged 73, wife of Mihály — image read; and the index-only row “Schonberger Samuel” (30 October 1916, p. 207, image not read)',
    'publisher': 'Arhivele Naționale ale României, Descoperă portal, book BH-F-00032-01509-00072 (descopera_00072_part05.pdf p. 27 = p. 234, cid 9919030; image BH-FD-00032-01509-00072_0236.TIFF) and Descoperă IDX PDF / Hungarian Records index',
    'date': 'entry 2025: died 26 November 1916, registered 27 November 1916; image read 25 December 2026',
    'type': 'civil death register (original image read for entry 2025) + index row',
    'reliability': 'entry 2025 image read directly (high); the “Schonberger Samuel” row remains index only, image not read',
    'quote': 'Oradea civil death register, 1916, book BH-F-00032-01509-00072, p. 234, entry 2025: registered 1916. nov. 27.; died 1916. nov. 26. d.u. 11 óra; Schönberger Mihályné szül. Klein Magdolna, nő, izr., 73 éves, Nagyvárad; husband Schönberger Mihály; parents néh. Klein Farkas és néh. ismeretlen; cause tüdőgyulladás, végkimerülés. She is a 73-year-old wife of Mihály Schönberger, not the infant daughter of Jenő and Hani; the 26 November 1916 death index row is unrelated to Madeleine and does not concern her (see X169). Separate index row only (image not read): “Schonberger Samuel”, death 30 October 1916, same book, p. 207, image BH-FD-00032-01509-00072_0209.TIFF — a possible relative, not merged.'})
_upd_source('X164', **{
    'quote': 'Oradea birth index rows (index only; parents and images unread): “Schonberger Karolina”, birth 24 March 1912, book BH-F-00032-01509-00015 p. 137 (cid 9746998); “Schonberger Klara”, birth 6 January 1915, book BH-F-00032-01509-00058 p. 166 (cid 9919010); “Schonberger Pal”, birth 21 January 1917, book BH-F-00032-01509-00060 p. 27 (cid 9919012); “Schonberger Fridolin”, birth 20 March 1917, book 00060 p. 56. No Emeric/Imre, Ella, Fredi, Alfred, Alfredo or Alfréd entries exist in the online indexes (books 00058–00061) or Hungarian Records; book 00061 (1918–1919) has no Schönberger rows. The 1916 Magdolna entry (entry 931, X162) was read later and is Madeleine; these 1912–1917 rows remain unassigned: Klara (Jan 1915) comes 9 months after the March 1914 marriage and could be a first child of Jenő & Hani; Pal (Jan 1917) is 4.5 months after Magdolna and cannot be Hani’s child. None is added as a person.'})
_upd_source('X166', **{
    'quote': 'Yad Vashem item 17492892: “Jeno Schonberger” / Jenő Schönberger, born 18 May 1891 at Nagyvárad, parents Szamuel and Johanna née Bleier, wife Hanni née Berger; deported in 1944; died at Wille on 9 February 1945 of wounds from an air attack on the transport. Researcher-submitted testimony (submitter Jürgen Kutscheidt); no civil death record read. The birth date and parents match Oradea marriage entry 141 (X160) and Madeleine’s birth entry 931 (X162), which documents the same father and the mother Hani/Jani (= Hanni/Janka).'})
_upd_source('X26', **{
    'quote': 'SCHONBERGER JENO; SCHONBERGER JENONE, NEE BERGER JANKA; SCHONBERGER IMRE; SCHONBERGER ELLA; … STERN TIBORNE, NEE SCHONBERGER GABRIELLA. (These names belong to the 1981 A Tegnap városa list, pp. 388–429; Yad Vashem’s “Tel Aviv 1984” label for items 9476940–9476943 is not supported by the 1984 Grossman memorial book, X181. “Ella” is Gabriella; “Imre” is probably a brother, unlinked.)'})
_upd_source('X11', **{
    'quote': 'Original handwritten Page of Testimony (item 3916937) viewed: Gabriela (Ela) Stern née Schonberger, born April 1918, Nagyvarad, Bihor, Hungary; father Jeno Schonberger; mother Janka; husband Tibor Stern; residence 13 Sztaroveszky, Nagyvarad; “Ghetto, deportation”; place of death Auschwitz, Poland; date 1945; “died during death march at the end of the war”; submitter Tibor Stern, husband, Ramat Hasharon 47220, Israel; date 13/9/99. The English translation adds age 26, nationality Hungary.'})
_upd_source('X12', **{
    'quote': 'Original typed Page of Testimony (item 7701924) viewed: Schonberger / Berger, Janka; husband Jeno; permanent residence Nagyvarad, Romania; circumstances Shoah; submitter Xavier Messalati, Yafo 97/37, Jerusalem, Israel; relationship Other; date 21-06-2008. A researcher’s form, not a family submission.'})
# ===========================================================================
# 6. Places
# ===========================================================================
places.extend([
    {'id': 'satu_mare', 'name': 'Satu Mare', 'modernName': 'Satu Mare, Satu Mare County, Romania',
     'lat': 47.7910, 'lng': 22.8850, 'dates': '1946',
     'summary': 'Satu Mare, where Madeleine (Magdolna) Schönberger married George Justus on 28 February 1946, according to the Romanian marginal annotation on her Oradea birth entry 931 (act no. 68-1946, entered 4 March 1946).',
     'history': 'The third Romanian annotation on Madeleine’s birth entry 931 reads “Căsătorită cu George Justus în comuna Satu-Mare, la 28 Februarie 1946. Act. No. 68-1946, la 4 Martie 1946.” The marriage therefore took place at Satu Mare on 28 February 1946 (Romanian: 28 Februarie 1946), act no. 68-1946, entered on 4 March 1946. The choice of Satu Mare rather than Oradea is not explained by any record read; the marriage act itself has not been viewed. George’s 1995 obituary gives 28 February 1936, the same day and month ten years early. Satu Mare (Hungarian Szatmárnémeti, Yiddish Satmar) lies in north-western Romania, some 130 km north of Oradea.',
     'personIds': ['J_Madeleine', 'J_George'], 'eventIds': ['e_george_madeleine_marriage_1946'], 'image': ''},
    {'id': 'haifa', 'name': 'Haifa', 'modernName': 'Haifa, Israel',
     'lat': 32.7940, 'lng': 34.9896, 'dates': '1976',
     'summary': 'Where József Justus died on 28 July 1976 and was buried in the Sde Yehoshua cemetery (Kfar Samir), per the Hevra Kadisha Haifa burial index (Gravez).',
     'history': 'The Gravez national Israeli burial search returns Yosef Yustus, son of Leib (Lajos), died 1 Av 5736 / 28 July 1976, Haifa – Sde Yehoshua (Kfar Samir), block ו, row 30, spot 62, Hevra Kadisha Haifa. A death notice in Új Kelet (Tel Aviv) of 29 July 1976 names mourners in Budapest, America and Brazil, matching his brothers Ferenc, George and János.',
     'personIds': ['J_Jozsef'], 'eventIds': ['e_jozsef_haifa_1976'], 'image': ''},
])

_od = _place('oradea')
_od.update({
    'summary': 'The city where Madeleine (Magdolna) Schönberger was born on 2 September 1916 (entry 931, Templomtér 13), where her sister Gabriella was born on 18 April 1918 (entry 385, Szacsvay u. 10), where their parents married in 1914 (entry 141), and where Madeleine married Ladislau Krausz in 1935 and survived the Holocaust with her daughter Marta.',
    'history': 'Known in Hungarian as Nagyvárad and in German as Großwardein, the city lay in Austria-Hungary until 1918, in Romania afterward, returned to Hungary in 1940, and became Romanian again in 1944–45. Its Jewish community numbered about 30,000 before the war; most were deported to Auschwitz in May–June 1944. The Oradea civil registers read on their original images name one couple: Schönberger Jenő (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier), a kereskedősegéd (shop assistant), married Berger Hani (b. 4 April 1890, daughter of Salamon Berger and Regina Leitmann), a varrónő (seamstress), on 29 March 1914 (entry 141, book BH-F-00032-01509-00033). Their daughter Magdolna — Madeleine — was born on 2 September 1916 at Templomtér 13 and registered on 3 October 1916 (entry 931, book BH-F-00032-01509-00059, printed p. 236); three Romanian marginal notes on that entry record her marriage to Ladislau Krausz at Oradea on 7 May 1935 (act 254-1935), her divorce by judgment no. 1445 of the Tribunal Oradea Mare, Sec. II, on 9 January 1946, and her marriage to George Justus at Satu Mare on 28 February 1946 (act 68-1946). Their daughter Gabriella was born on 18 April 1918 at Szacsvay u. 10 and registered on 29 April 1918 (entry 385, book 00060), with a later annotation recording her civil death on 29 April 1945, death act no. 1132 of 2 September 1946, entered on 19 December 1946. A 1916 death index row for “Magdolna Schönberger” (26 November 1916) proved on the image to be entry 2025, Mrs Mihály Schönberger née Klein Magdolna, aged 73 — unrelated. Jenő is recorded at Yad Vashem (17492892) as deported in 1944 and dying at Wille on 9 February 1945. Hani, Hanni, Jani, Janka and Johanna are forms of one name for Madeleine’s mother. Fredi (Alfredo) was probably born on 31 March 1920; the 1920 birth register book BH-F-00032-01509-00062 is catalogued but not digitised and no index entry exists. The Geni/MyHeritage tree’s Klara and Emeric rest on that tree alone; the Yizkor “Ella” is Gabriella, and “Schönberger Imre” (married Éva Ádler at Oradea in April 1944) is probably a brother but unlinked.',
    'personIds': ['J_Madeleine', 'J_Marta', 'J_Jeno', 'J_Janka', 'J_Gabriella', 'J_Tibor', 'J_Fredi', 'J_Klara', 'J_Emeric', 'J_LadislauKrausz', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann'],
    'eventIds': ['e_oradea_birth', 'e_gabriella_birth', 'e_marta_birth', 'e_hiding', 'e_deportation', 'e_gabriella_death', 'e_reunion', 'e_fredi_birth', 'e_jeno_marriage_1914', 'e_jeno_death_1945', 'e_schonberger_klein_death_1916', 'e_krausz_madeleine_marriage_1935', 'e_krausz_divorce_1946']})

_hg = _place('hovgyesz')
_hg['history'] = _hg.get('history', '') + ' The Hőgyész family book (Online-OFB) names Móricz Justus’s parents as Jakob Justitz and Rosi Bien and Nina Guthmann’s as Abraham Guthmann and Pepi Weiß, records Móricz’s brother Hermann Justus (1860–1921), a Schneidemeister, and gives Móricz’s residence at Kalaser Gasse 114 (1894–1908); these earlier generations are compiled only.'
_hg['personIds'] = list(dict.fromkeys(list(_hg.get('personIds', [])) + ['J_JakobJustitz', 'J_RosiBien', 'J_HermannJustus', 'J_HermannJustitz', 'J_HaniEngel', 'J_SalamonBien', 'J_EstherKohn', 'J_AbrahamGuthmann', 'J_PepiWeiss']))
_hg['eventIds'] = list(dict.fromkeys(list(_hg.get('eventIds', [])) + ['e_moricz_nina_marriage_1882']))

_k = _place('kecskemet')
_k['summary'] = 'Home of Rafael Friedenthal and Verona Goitein; Rafael died here on 15 November 1913; Verona died here in 1920 and lies in the Jewish cemetery, plot 11/978; their son Ermanno (Hermann) Friedenthal was Chief Rabbi of Kecskemét from 1916; Adolfine Rubin Taubmann died in 1927.'
_k['history'] = _k.get('history', '') + ' The browser re-pass of 25 December 2026 re-read Rafael’s parents’ cell in death entry no. 1028 as “néhai Friedenthal Saul” and “néhai Mandel Róza” (not “Lajos”), and the Hőgyész family book independently names his father Saul Friedenthal while giving his mother as Helena Meisel (d. before 1880) — a conflict kept. The Kecskemét Jewish cemetery index records Rafael Friedenthal, 1836–1913, plot 11/721, and “Friedenthal Rafaelné Goitein Verona, 1845–1920”, plot 11/978; the Hőgyész family book gives Verona’s birth as 5 February 1846 and death as 1920. The Milan CDEC archive describes Rafael as a wine producer and names two more children of Rafael and Verona: Ermanno (Hermann) Friedenthal, born Bátaszék 10 March 1881, Chief Rabbi of Cuneo, Gorizia, Kecskemét (from 1916) and Milan (1945–1970), died 26 September 1970; and Gabor Bano Friedenthal, born 22 August 1888, died Zürich 10 February 1964.'
_k['personIds'] = list(dict.fromkeys(list(_k.get('personIds', [])) + ['J_HermannErmanno', 'J_GaborBano', 'J_LajosFriedenthal', 'J_HelenaMeisel']))

_b = _place('budapest')
_b['history'] = _b.get('history', '') + ' A later handwritten note in the register’s column 9 on Ferenc and Etelka’s 1940 marriage entry records a Budapest I district court case, no. 96/1950, begun 7 March 1950 and decided 8 May 1957 — most probably a divorce annotation. The family’s second generation there includes József and his wife in the 1946 survivor register (VII. Nagyatádi Szabó utca 32) and Miksa Justus, buried in the Kozma Street Jewish cemetery (1894–1976, B/8/24).'
_b['personIds'] = list(dict.fromkeys(list(_b.get('personIds', [])) + ['J_Miksa', 'J_Janos']))

_s = _place('seattle')
_s['history'] = _s.get('history', '') + ' George’s Washington death certificate (DE_1995025934, 1995) gives 47 years in King County, names his parents Louiz Jusztusz and Frederika Friedenthal, and records cremation on 1 September 1995 at the Bonney-Watson Crematory, Seattle; his naturalization index entry gives 15 February 1954 at Seattle, certificate 7165452.'
_s['personIds'] = list(dict.fromkeys(list(_s.get('personIds', [])) + ['J_Miksa']))

_ny = _place('new_york')
_ny['history'] = _ny.get('history', '') + ' The browser re-pass notes that the “Georges Justus” row is ambiguous: an Arolsen index record describes a separate Justus Georges, born at Pécs in 1895 (emigration record 3.1.3.1/80199294), who could be the 1948 “Georges”. Magdalena and Marta remain high-confidence index matches; Georges is only probable.'
_ny['history'] = _ny['history'].replace('probably Gabor Friedenthal Bano, listed in the FamilySearch tree as a son of Rafael and Verona.', 'probably Gabor Bano Friedenthal, son of Rafael Friedenthal and Verona Goitein per the Milan CDEC archive and the FamilySearch tree.')
_ny['personIds'] = list(dict.fromkeys(list(_ny.get('personIds', [])) + ['J_GaborBano']))

_sp = _place('sao_paulo')
_sp['history'] = _sp.get('history', '') + ' The 1946 Budapest survivor register (János Jusztusz, mother Friedenthal Frida, with wife Lívia née Weisz), FamilySearch São Paulo marriage-index entries for the daughters Julianne (1966) and Catarina (1972), and Folha de S.Paulo burial notices for Lídia (2005, q. 114 sep. 50) and Janos (2013, q. 114 sep. 51) make the identification of Janos with Lajos’s son probable-strong, but still no record read names Janos’s parents.'

# ===========================================================================
# 7. Events
# ===========================================================================
# Remove superseded events
_remove_events = {'e_magdolna_birth', 'e_magdolna_death', 'e_george_madeleine_marriage_1936'}
events[:] = [e for e in events if e['id'] not in _remove_events]

_set_event('e_oradea_birth',
    year=1916, date='2 September 1916',
    title='Magdolna (Madeleine) Schönberger is born at Oradea — entry 931',
    body='Oradea civil birth register, book BH-F-00032-01509-00059, printed page 236, entry 931 records Magdolna, a girl, Israelite, born on 2 September 1916 at Nagyvárad, Templomtér 13, and registered on 3 October 1916. Her father is Schönberger Jenő, a kereskedősegéd (shop assistant), aged 25; her mother is Berger Jani/Hani, aged 26; her father signed as declarant. Three Romanian marginal notes on the same entry name her as the wife of Ladislau Krausz (married at Oradea 7 May 1935, act 254-1935; divorced 9 January 1946) and of George Justus (married at Satu Mare 28 February 1946, act 68-1946). She is therefore Madeleine, not a separate infant; the separate death index row for “Magdolna Schönberger” of 26 November 1916 is entry 2025, an unrelated 73-year-old. Family memory, her obituary and her 1961 Rio card give 2 October 1916, probably an error for 2 September (or a confusion with the 3 October registration). The 1951 federal record names her “Madeleine or Magda, formerly Madeleine Krausz (nee Magdalena Schonberger).”',
    placeId='oradea', personIds=['J_Madeleine', 'J_Jeno', 'J_Janka'],
    sourceIds=['X162', 'X168', 'X169', 'X06', 'X09', 'X11', 'X12', 'X160', 'X161', 'X179'],
    line='justus', image='assets/docs/schonberger_madeleine_1916_entry931.jpg', confidence='high')

_set_event('e_gabriella_birth',
    year=1918, date='18 April 1918',
    title='Gabriella (Ela) Schönberger is born at Oradea (entry 385)',
    body='Oradea civil birth register, book BH-F-00032-01509-00060, entry 385 records Gabriella, a girl, Israelite, born on 18 April 1918 at Nagyvárad and registered on 29 April 1918. Her father is Schönberger Jenő, a kereskedősegéd (shop assistant), aged 28; her mother is Berger Jani/Hani, aged 27; the address is Nagyvárad, Szacsvay u. 10. A later Romanian annotation reads “Înscrisă din viață la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septemvrie 1946. 19 Decemvrie 1946.” — civil death recorded 29 April 1945; death act no. 1132 of 2 September 1946; annotation of 19 December 1946. She is the “Ella” who married Tibor Stern (Nagyvárad notice, 11 January 1941).',
    placeId='oradea', personIds=['J_Gabriella', 'J_Jeno', 'J_Janka'],
    sourceIds=['X161', 'X160', 'X166', 'X11', 'X179', 'X168'], line='justus',
    image='assets/docs/schonberger_gabriella_1918_entry385.jpg', confidence='high')

_set_event('e_jeno_marriage_1914',
    year=1914, date='29 March 1914',
    title='Jenő Schönberger marries Hani Berger at Oradea (entry 141)',
    body='The Oradea civil marriage register, book BH-F-00032-01509-00033, p. 169, entry 141, records the marriage on 29 March 1914 at Nagyvárad of Schönberger Jenő, a kereskedősegéd (shop assistant), born 18 May 1891, son of Schönberger Sámuel and Bleier Johanna, and Berger Hani, a varrónő (seamstress), born 4 April 1890, daughter of Berger Salamon and Leitmann Regina. Both signed (“Schönberger Jenő” as husband, “Berger Hani” as wife). The 1914 marriage, the 1916 birth entry 931 and the 1918 birth entry 385 are one couple, matching Yad Vashem 17492892; Hani, Hanni, Jani, Janka and Johanna are naming variants of one woman.',
    placeId='oradea', personIds=['J_Jeno', 'J_Janka', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann'],
    sourceIds=['X160', 'X150', 'X151', 'X162', 'X168'], line='justus',
    image='assets/docs/schonberger_marriage_1914_entry141.jpg', confidence='high')

_set_event('e_jeno_death_1945',
    body='Yad Vashem item 17492892, researcher-submitted testimony, records Jenő Schönberger (Jeno Schonberger), born 18 May 1891 at Nagyvárad to Szamuel and Johanna née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport. It is testimony, not a civil death record; the location of Wille is not confidently identified and the civil death entry has not been read. Madeleine’s birth entry 931 names him as her father.',
    sourceIds=['X166', 'X162', 'X168'])

_set_event('e_deportation',
    body='Madeleine is forced into the Nagyvárad ghetto and deported to Auschwitz with her sister Gabriella; her parents Jenő Schönberger (b. 18 May 1891) and Hani/Janka née Berger are deported in 1944. Yad Vashem item 17492892 records that Jenő, husband of Hanni née Berger, died at Wille on 9 February 1945 of wounds from an air attack on the transport; Janka’s Page of Testimony (a typed researcher’s form submitted by Xavier Messalati, 2008) and the Yizkor list record only that she was murdered in the Shoah; Yad Vashem’s “Tel Aviv 1984” source label for the four Yizkor items is unsupported (the names are in the 1981 list).',
    sourceIds=['X11', 'X12', 'X13', 'X22', 'X166', 'X160', 'X168', 'X178', 'X181'])

_set_event('e_marta_birth',
    body='Marta is born in Oradea on 5 July 1937 to Madeleine Justus, then married to Ladislau Krausz (7 May 1935 – 9 January 1946). No record names her biological father; Ladislau Krausz is the strongest lead.',
    sourceIds=['X05', 'X06', 'X11', 'X168', 'X162'])

_set_event('e_ferenc_etelka_marriage_1940',
    body='Jusztusz Ferenc, a construction draftsman (építési rajzoló), Israelite, born at Hőgyész on 19 March 1915, living at Budapest IV, Rákóczi út 60, marries Billitzer Etelka, born at Debrecen on 2 August 1916, at Budapest on 17 December 1940, entry no. 1644. The entry names his parents as Jusztus Lajos and Friedenthal Frida, and hers as Jónás Billitzer and Julianna Krausz (reading probable). The witness column names Jusztus Lajos of Rákóczi út 40; the first witness signature reads “Jusztus János p.k.”, so Ferenc’s brother János (b. 1920) probably signed in their father’s place. A later note in column 9 records a Budapest I district court case, no. 96/1950, begun 7 March 1950 and decided 8 May 1957 (Török Sándor) — most probably a divorce/dissolution annotation, not a correction of names.',
    sourceIds=['X111', 'X119', 'X172'], personIds=['J_Ferenc', 'J_Etelka', 'J_Lajos', 'J_Friderica', 'J_Janos'])

_set_event('e_rafael_death_1913',
    body='Rafael Friedenthal, retired merchant, Israelite, aged 77, dies at Kecskemét on 15 November 1913 at 2:30 a.m. and is registered on 16 November 1913, entry no. 1028. The entry names his wife as Goitein Verona and his parents as the late Friedenthal Saul and the late Mandel Róza (the parents’ cell was first misread as “Lajos”; a 4× zoom reads Saul). The Hőgyész family book independently gives his father Saul Friedenthal but his mother Helena Meisel (d. before 1880) — a conflict with Róza Mandel that is kept. The cause is given as senile exhaustion.',
    sourceIds=['X112', 'X113', 'X171', 'X170'])

_set_event('e_lajos_friderica_murdered',
    body='Lajos Justus (born 1889, Hőgyész) and Friderica Justus née Friedenthal (born 1889, Mucsi) are recorded as deported in June 1944 from Harc and murdered at Auschwitz on the Pages of Testimony submitted by their son János Justus in São Paulo on 4 October 1989 (address Av. G. Saville Dodd 642). The monument-list entries 9330971 and 9330972 also record Lajos and “Frida Jusztus née Friedenthal” as murdered in 1944 (the latter wrongly gives her birth year as 1893). The exact death date is not stated; the Hőgyész family book gives July 1944 for Friderica, and the Harc village chronicle (Sudár, 1999, p. 259) lists Jusztusz Lajos and Jusztusz Lajosné among the village’s wartime dead.',
    sourceIds=['X14', 'X15', 'X120', 'X96', 'X127', 'X183', 'X176'])

_set_event('e_tolna_deportation_1944',
    body='Tolna County set up eight ghetto centres in April 1944, no. 6 at Hőgyész for the Simontornya district. Lajos and Friderica Justus lived at Harc; both were deported in 1944 and murdered at Auschwitz, as were Lajos’s sisters Blanka, Sarolta and Paula and the household of his brother Miksa. Randolph Braham records that Tolna’s Jews were taken via the Kaposvár entrainment centre and that 4,790 Tolna Jews arrived at Auschwitz on 9 July 1944. János’s Pages of Testimony of 4 October 1989 give the deportation as June 1944 to Auschwitz.',
    sourceIds=['X127', 'X14', 'X15', 'X108', 'X122', 'X120', 'X183'])

_set_event('e_miksa_family_1944',
    body='Yad Vashem records Erzsébet Beila Jusztusz née Weiss, born 1893, wife of Miksa, living in the Hőgyész ghetto, murdered at Auschwitz on 8 July 1944; her daughters Zsuzsanna (b. 25 October 1922) and Terezia (b. 11 April 1924) were deported from Auschwitz to Stutthof on 14 August 1944; and György, born 1929 at Hőgyész, died at Mauthausen on 31 March 1945. The records for György and for Edit (b. 1931, d. Auschwitz 8 July 1944) name the parents as Béla and Beila, while the Hőgyész family book names Miksa as father of Zsuzsanna, Terézia and György; the discrepancy is kept unresolved. Miksa himself survived, remarried Margit Linksz at Hőgyész on 11 August 1946 and died at Budapest in 1976 (Hőgyész family book I39471; Budapest Kozma Street burial index B/8/24).',
    sourceIds=['X122', 'X97', 'X121', 'X170'])

_set_event('e_jozsef_haifa_1976',
    year=1976, date='28 July 1976',
    title='József Justus dies at Haifa and is buried in the Sde Yehoshua cemetery',
    body='József Justus, born at Pécs on 10 February 1918, died at Haifa on 28 July 1976 and was buried in the Sde Yehoshua cemetery (Kfar Samir), block ו, row 30, spot 62, according to the Hevra Kadisha Haifa burial index (Gravez). The FamilySearch tree and the Hőgyész family book give the same date. A death notice in Új Kelet (Tel Aviv), 29 July 1976, names mourners in Budapest, America and Brazil. He had married Erzsébet in Budapest on 13 November 1938, and the 1946 Budapest survivor register places the couple at VII. Nagyatádi Szabó utca 32.',
    placeId='haifa', personIds=['J_Jozsef'], sourceIds=['X175', 'X102', 'X96', 'X176'],
    line='justus', image='assets/docs/jozsef_justus_gravez_haifa_1976.jpg', confidence='high')

_set_event('e_george_death_1995',
    body='George R. Justus dies at Federal Way, Washington, on 30 August 1995, aged 82. His Washington death certificate (DE_1995025934) names his parents as Louiz Jusztusz and Frederika Friedenthal, gives his occupation as C.E.O. of Cedar Home Mfg. and 47 years in King County, and records that he was cremated on 1 September 1995 at the Bonney-Watson Crematory, Seattle; the informant was his wife Madeleine J. Justus. His obituary in The News Tribune (Tacoma) of 1 September 1995 records his birth at Hogyesz on 14 August 1913, that he “resided in King Co. since 1949,” his marriage to Madeleine on 28 February 1936 (ten years early; the marginal note on her birth entry 931 gives 28 February 1946 at Satu Mare), and his posts as C.E.O. of Justus Solid Cedar Homes and of Spring Valley Montessori School. It names his children Marta Justus Foldi, Dr. Peter G. Justus of Bellevue and Dr. Robert E. Justus of Okanogan County and eight grandchildren. A memorial service was held on 2 September 1995 at Wayside United Church of Christ, Federal Way.',
    sourceIds=['X90', 'X91', 'X105', 'X173', 'X174', 'X168'],
    image='assets/docs/george_justus_wa_death_certificate_1995.jpg')

_set_event('e_george_madeleine',
    body='Madeleine, George and Marta reach New York in 1948, according to Docomomo’s biography, family obituaries and the Washington Senate resolution. New York arrival index rows exist for 1948 for “Magdalena Justus” and “Marta Justus” (passenger lists and the M1417 Soundex index) and for a “Georges Justus” — only a probable match to George, because an Arolsen record describes a different Justus Georges, born at Pécs in 1895. No manifest, ship or exact date has been read. Their son Peter was born in New York (family date 6 March 1948; the 1950 census gives him as two and born in New York). The 1950 census later records the household in Seattle.',
    sourceIds=['X92', 'X05', 'X06', 'X10', 'X105', 'X89', 'X90', 'X178'])

_set_event('e_janos_brazil_1952',
    body='Janos Justus survived the war in Hungary. The 1946 Budapest survivor register lists a János Jusztusz, born 1920 at Pécs, mother Friedenthal Frida, with his wife Lívia (Lídia, née Weisz, b. 1920 Eger) at Budapest VII, Szövetség u. 45; his Yad Vashem survivor page gives his parents as Lajos and Friderica of Harc and his post-war location as Brazil. In his son Roberto’s memoir, Janos left Hungary via Paris in 1948 with his wife Lídia, his mother-in-law Helena and his elder daughter Julianne, and arrived at São Paulo, where in 1952 he set up a new construction company with Lucas Nogueira Garcez. The identification of the Brazilian Janos with Lajos’s son is probable-strong (1946 survivor register, São Paulo marriage indices for his daughters, Folha burial notices), but still no record read names his parents directly.',
    sourceIds=['X118', 'X100', 'X101', 'X96', 'X176', 'X177'])

_set_event('e_roberto_birth_1955',
    body='Roberto Luiz Justus, businessman and television presenter, is born at São Paulo on 30 April 1955. Public press and his own book identify him as the son of Janos (“Jano”) and Lídia Justus, Hungarian Jewish immigrants; if the Janos of São Paulo is Lajos and Friderika’s son, Roberto is George’s nephew. The 1946 Budapest survivor register, São Paulo marriage-index entries for his sisters and Folha burial notices for his parents make the link probable-strong, but no record read names Janos’s parents, so the relationship remains probable (lead), not proved.',
    sourceIds=['X100', 'X101', 'X99', 'X176', 'X177'])

# New events
_new_events = [
    {'id': 'e_schonberger_klein_death_1916', 'year': 1916, 'date': '26 November 1916',
     'title': 'Death of Mrs Mihály Schönberger née Klein Magdolna, aged 73 (entry 2025) — not Madeleine',
     'body': 'Oradea civil death register, book BH-F-00032-01509-00072, printed page 234, entry 2025 records Schönberger Mihályné, née Klein Magdolna, female, Israelite, aged 73, wife of Schönberger Mihály and daughter of the late Klein Farkas (mother unknown); she died on 26 November 1916 at 11 p.m. and was registered on 27 November 1916 (pneumonia, exhaustion). The index row “Schonberger Magdolna, death 26 November 1916” is therefore unrelated to the infant born on 2 September 1916, who is Madeleine.',
     'placeId': 'oradea', 'personIds': [], 'sourceIds': ['X169', 'X163'],
     'line': 'justus', 'image': 'assets/docs/schonberger_death_1916_entry2025_unrelated.jpg', 'confidence': 'high'},
    {'id': 'e_krausz_madeleine_marriage_1935', 'year': 1935, 'date': '7 May 1935',
     'title': 'Madeleine (Magdolna) Schönberger marries Ladislau Krausz at Oradea',
     'body': 'The first Romanian marginal annotation on Madeleine’s Oradea birth entry 931 reads “Căsătorită cu Ladislau Krausz în comuna Oradea la 7 Maiu 1935. Actul No. 254-1935, la 9 Maiu 1935” — married to Ladislau (László) Krausz at Oradea on 7 May 1935, act no. 254-1935, entered on 9 May 1935. The underlying marriage act has not been viewed. Their daughter Marta was born on 5 July 1937.',
     'placeId': 'oradea', 'personIds': ['J_Madeleine', 'J_LadislauKrausz'], 'sourceIds': ['X168', 'X162', 'X09', 'X05'],
     'line': 'justus', 'image': 'assets/docs/schonberger_madeleine_1916_entry931_annotations.jpg', 'confidence': 'high'},
    {'id': 'e_krausz_divorce_1946', 'year': 1946, 'date': '9 January 1946',
     'title': 'Madeleine and Ladislau Krausz are divorced by the Oradea tribunal',
     'body': 'The second Romanian marginal annotation on entry 931 reads “Căsătoria s’a desfăcut prin sentința de divorț No. 1445 a Tribunalului Oradea Mare, Secția II-a, la 9 Ianuarie 1946” — the marriage dissolved by divorce judgment no. 1445 of the Tribunal of Oradea Mare, Section II, on 9 January 1946. The judgment itself has not been viewed; it might name Marta’s paternity or custody.',
     'placeId': 'oradea', 'personIds': ['J_Madeleine', 'J_LadislauKrausz', 'J_Marta'], 'sourceIds': ['X168', 'X162'],
     'line': 'justus', 'image': 'assets/docs/schonberger_madeleine_1916_entry931_annotations.jpg', 'confidence': 'high'},
    {'id': 'e_george_madeleine_marriage_1946', 'year': 1946, 'date': '28 February 1946',
     'title': 'Madeleine (Magdolna) Schönberger marries George Justus at Satu Mare',
     'body': 'The third Romanian marginal annotation on Madeleine’s Oradea birth entry 931 reads “Căsătorită cu George Justus în comuna Satu-Mare, la 28 Februarie 1946. Act. No. 68-1946, la 4 Martie 1946” — married to George Justus at Satu Mare on 28 February 1946, act no. 68-1946, entered on 4 March 1946. George’s 1995 obituary gives 28 February 1936, the same day and month ten years early. The Satu Mare marriage act has not been viewed.',
     'placeId': 'satu_mare', 'personIds': ['J_George', 'J_Madeleine'], 'sourceIds': ['X168', 'X162', 'X90', 'X06'],
     'line': 'justus', 'image': 'assets/docs/schonberger_madeleine_1916_entry931_annotations.jpg', 'confidence': 'high'},
    {'id': 'e_moricz_nina_marriage_1882', 'year': 1882, 'date': '12 December 1882',
     'title': 'Móricz Justus marries Nina Guthmann at Hőgyész',
     'body': 'The Hőgyész family book (Online-OFB I28149/I28150) records the marriage of Moritz Justus and Nina Guthmann at Hőgyész on 12 December 1882. They had eleven children, including Lajos (b. 1889) and Miksa (b. 1894). The entry rests on the compiled family book; no marriage-register image has been read.',
     'placeId': 'hovgyesz', 'personIds': ['J_Moricz', 'J_Nina'], 'sourceIds': ['X170', 'X97'],
     'line': 'justus', 'image': 'assets/docs/hogyesz_ofb_moricz_justus_nina_guthmann.jpg', 'confidence': 'medium-high'},
]
_existing_event_ids = {e['id'] for e in events}
for _e in _new_events:
    if _e['id'] not in _existing_event_ids:
        events.append(_e)

# ===========================================================================
# 8. Artifacts
# ===========================================================================
artifacts[:] = [a for a in artifacts if a['id'] != 'a_magdolna_birth_1916_entry431']

_new_artifacts = [
    {'id': 'a_madeleine_birth_1916_entry931',
     'title': 'Oradea civil birth register, 1916, entry 931 (book BH-F-00032-01509-00059, printed p. 236) — Magdolna, daughter of Schönberger Jenő and Berger Jani/Hani, born 2 September 1916 — Madeleine’s own birth entry',
     'date': '2 September 1916 (registered 3 October 1916); image read 25 December 2026',
     'place': 'Nagyvárad (Oradea), Templomtér 13', 'kind': 'record',
     'image': 'assets/docs/schonberger_madeleine_1916_entry931.jpg', 'thumb': 'assets/thumbs/schonberger_madeleine_1916_entry931.jpg',
     'personIds': ['J_Madeleine', 'J_Jeno', 'J_Janka'], 'sourceId': 'X162',
     'transcription': 'Oradea civil birth register, 1915–1916, book BH-F-00032-01509-00059, printed page 236, entry (Folyó szám) 931. A bejegyzés ideje: 1916. okt. 3. A születés ideje: 1916. szept. 2. A gyermek utóneve, neme, vallása: Magdolna, leány, izr. A szülők: Schönberger Jenő, kereskedősegéd, izr., 25.; Berger Jani [Hani], izr., 26. Lakhely: Nagyvárad, Templomtér 13. Aláírás / bejelentő: Schönberger Jenő. (The facing page, column 10 “Utólagos bejegyzések”, carries three Romanian notes: see the annotations artifact.)',
     'translation': 'Entry 931. Registered 3 October 1916; born 2 September 1916. Child: Magdolna, girl, Israelite. Father: Jenő Schönberger, shop assistant (kereskedősegéd), Israelite, aged 25. Mother: Berger Jani/Hani, Israelite, aged 26. Residence: Nagyvárad, Templomtér 13. Declarant and signatory: Schönberger Jenő. The entry is Madeleine’s own birth record: the marginal notes name her husbands Ladislau Krausz and George Justus, and the family/Rio-card date of 2 October 1916 is probably an error for 2 September (or a confusion with the 3 October registration).',
     'language': 'Hungarian (register); English translation',
     'context': 'Register image read from research/schonberger/evidence_browse2/ (PDF BH-FD-00032-01509-0059_05.PDF p. 34; cota cid 9919011; crop magdolna_birth931_entry_crop.png). Printed page 236, entry 931; an earlier pass misread both the entry number and the printed page. The mother’s initial can be read Jani or Hani; the 1914 marriage entry and the signatures read Berger Hani. Magdolna of entry 931 is Madeleine; the 1916 death index row for a Magdolna Schönberger is an unrelated 73-year-old, entry 2025 (X169).',
     'credit': 'Descoperă Arhivele Naționale (Romania), Oradea civil birth register BH-F-00032-01509-00059, printed p. 236; crop in research/schonberger/evidence_browse2/.', 'featured': True},
    {'id': 'a_madeleine_birth_1916_entry931_annotations',
     'title': 'Marginal annotations on Oradea birth entry 931 — married Ladislau Krausz 7 May 1935 (act 254-1935); divorced 9 January 1946 (judgment 1445); married George Justus at Satu Mare 28 February 1946 (act 68-1946)',
     'date': 'annotations 1935–1946; image read 25 December 2026', 'place': 'Oradea / Satu Mare, Romania', 'kind': 'record',
     'image': 'assets/docs/schonberger_madeleine_1916_entry931_annotations.jpg',
     'thumb': 'assets/thumbs/schonberger_madeleine_1916_entry931_annotations.jpg',
     'personIds': ['J_Madeleine', 'J_LadislauKrausz', 'J_George'], 'sourceId': 'X168',
     'transcription': 'Column 10, “Utólagos bejegyzések” (later annotations), facing entry 931; blue ink, three notes, each signed by a delegated civil-status officer. (1) “Căsătorită cu Ladislau Krausz în comuna Oradea la 7 Maiu 1935. Actul No. 254-1935, la 9 Maiu 1935.” (2) “Căsătoria s’a desfăcut prin sentința de divorț No. 1445 a Tribunalului Oradea Mare, Secția II-a, la 9 Ianuarie 1946.” (3) “Căsătorită cu George Justus în comuna Satu-Mare, la 28 Februarie 1946. Act. No. 68-1946, la 4 Martie 1946.”',
     'translation': '(1) Married to Ladislau Krausz in the commune of Oradea on 7 May 1935; act no. 254-1935, [entered] 9 May 1935. (2) The marriage was dissolved by divorce judgment no. 1445 of the Tribunal of Oradea Mare, Section II, on 9 January 1946. (3) Married to George Justus in the commune of Satu Mare on 28 February 1946; act no. 68-1946, [entered] 4 March 1946.',
     'language': 'Romanian; English translation',
     'context': 'Crops magdolna_birth931_annot_top.png (top) and magdolna_birth931_annotations.png (bottom) in research/schonberger/evidence_browse2/. The notes prove the Krausz marriage and divorce and the 1946 Satu Mare marriage by marginal note only; the underlying act 254/1935, divorce judgment 1445/1946 and act 68/1946 were not viewed. The obituary date “28 February 1936” is the same day and month ten years early.',
     'credit': 'Descoperă Arhivele Naționale (Romania), Oradea civil birth register BH-F-00032-01509-00059, entry 931 facing page; crops in research/schonberger/evidence_browse2/.', 'featured': True},
    {'id': 'a_gabriella_birth_1918_entry385_annotation',
     'title': 'Marginal annotation on Oradea birth entry 385 — Gabriella Schönberger’s civil death recorded 29 April 1945; death act no. 1132 of 2 September 1946; entered 19 December 1946',
     'date': 'annotation 1946; image read 25 December 2026', 'place': 'Oradea, Romania', 'kind': 'record',
     'image': 'assets/docs/schonberger_gabriella_1918_entry385_annotation.jpg',
     'thumb': 'assets/thumbs/schonberger_gabriella_1918_entry385_annotation.jpg',
     'personIds': ['J_Gabriella'], 'sourceId': 'X161',
     'transcription': '“Înscrisă din viață la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septemvrie 1946. 19 Decemvrie 1946.” — Of. st. civ. delegat.',
     'translation': 'Deregistered as deceased on 29 April 1945. Death act no. 1132 of 2 September 1946. 19 December 1946. Signed by a delegated civil-status officer. (The earlier reading “2 September 1945” was wrong; the death act belongs to 1946.)',
     'language': 'Romanian; English translation',
     'context': 'Crop from research/schonberger/evidence_browse2/gabriella_birth385_annot.png (top strip only; the purple entry below belongs to the next register row). The entry itself (book BH-F-00032-01509-00060, entry 385) records Gabriella born 18 April 1918 and registered 29 April 1918, father Jenő aged 28, mother Berger Jani/Hani aged 27, Szacsvay u. 10.',
     'credit': 'Descoperă Arhivele Naționale (Romania), Oradea civil birth register BH-F-00032-01509-00060, entry 385 facing page; crop in research/schonberger/evidence_browse2/.', 'featured': True},
    {'id': 'a_death_1916_entry2025_unrelated',
     'title': 'Oradea civil death register, 1916, entry 2025 (book BH-F-00032-01509-00072, p. 234) — Mrs Mihály Schönberger née Klein Magdolna, aged 73; not Madeleine',
     'date': 'died 26 November 1916, registered 27 November 1916; image read 25 December 2026', 'place': 'Nagyvárad (Oradea), Romania', 'kind': 'record',
     'image': 'assets/docs/schonberger_death_1916_entry2025_unrelated.jpg', 'thumb': 'assets/thumbs/schonberger_death_1916_entry2025_unrelated.jpg',
     'personIds': [], 'sourceId': 'X169',
     'transcription': 'Oradea civil death register, 1916, book BH-F-00032-01509-00072, printed page 234, entry (Folyó szám) 2025. Registered 1916. nov. 27.; died 1916. nov. 26. d.u. 11 óra. Deceased: Schönberger Mihályné szül. Klein Magdolna, nő, izr., 73 éves, Nagyvárad. Husband: Schönberger Mihály. Parents: néh. Klein Farkas és néh. ismeretlen. Cause: tüdőgyulladás, végkimerülés.',
     'translation': 'Entry 2025. Registered 27 November 1916; died 26 November 1916 at 11 p.m. Mrs Mihály Schönberger, née Magdolna Klein, female, Israelite, aged 73, of Nagyvárad; husband Mihály Schönberger; parents the late Farkas Klein and an unknown mother; cause pneumonia, exhaustion. She is not the infant daughter of Jenő and Hani Schönberger.',
     'language': 'Hungarian (register); English translation',
     'context': 'Read from research/schonberger/evidence_browse2/death2025_zoom.png (PDF BH-FD-00032-01509-0072_05.PDF p. 27 = printed p. 234; cid 9919030). This entry resolves the index row “Schonberger Magdolna, death 26 November 1916”: it is an unrelated 73-year-old wife of Mihály Schönberger, so it does not cancel the birth of Magdolna (Madeleine) on 2 September 1916.',
     'credit': 'Descoperă Arhivele Naționale (Romania), Oradea civil death register BH-F-00032-01509-00072, printed p. 234; crop in research/schonberger/evidence_browse2/.', 'featured': True},
    {'id': 'a_rafael_friedenthal_death_1913_parents_zoom',
     'title': 'Kecskemét death entry 1028, parents’ cell at 4× zoom — “néhai Friedenthal Saul” and “néhai Mandel Róza” (not Lajos)',
     'date': 'entry 15 November 1913; zoom read 25 December 2026', 'place': 'Kecskemét, Bács-Kiskun, Hungary', 'kind': 'record',
     'image': 'assets/docs/friedenthal_1913_death_parents_saul_roza_zoom.jpg',
     'thumb': 'assets/thumbs/friedenthal_1913_death_parents_saul_roza_zoom.jpg',
     'personIds': ['J_Rafael', 'J_LajosFriedenthal', 'J_RozaMandel'], 'sourceId': 'X171',
     'transcription': '“néhai Friedenthal Saul” / “néhai Mandel Róza” (the parents’ cell of Kecskemét death entry no. 1028, at 4× zoom).',
     'translation': 'the late Saul Friedenthal / the late Róza Mandel. The earlier reading “Friedenthal Lajos” was wrong. The Hőgyész family book (I28584) independently names Rafael’s father Saul FRIEDENTHAL but gives his mother Helena MEISEL (d. before 1880), conflicting with Róza Mandel; both readings are preserved.',
     'language': 'Hungarian; English translation',
     'context': 'Crop 1913_death_Rafael_parents_Saul_Friedenthal_Roza_Mandel_zoom.jpg in research/justus/evidence_browse/, from the FamilySearch image of Kecskemét death entry no. 1028 (ark 6JSZ-WBD4). The full entry is artifact a_rafael_friedenthal_death_1913 (its transcription corrected accordingly).',
     'credit': 'FamilySearch, “Hungary Civil Registration, 1895–1980”, ark 6JSZ-WBD4; 4× zoom crop in research/justus/evidence_browse/.', 'featured': True},
    {'id': 'a_ferenc_etelka_marriage_1940_note',
     'title': 'Budapest marriage entry 1644 (1940), column 9 note re-read — Budapest I district court case 96/1950 (begun 7 March 1950; decision 8 May 1957), most probably a divorce annotation',
     'date': 'annotation 1950–1957; re-read 25 December 2026', 'place': 'Budapest, Hungary', 'kind': 'record',
     'image': 'assets/docs/justus_ferenc_1940_marriage_entry1644_1950_note.jpg',
     'thumb': 'assets/thumbs/justus_ferenc_1940_marriage_entry1644_1950_note.jpg',
     'personIds': ['J_Ferenc', 'J_Etelka'], 'sourceId': 'X172',
     'transcription': 'Column 9, “Utólagos bejegyzések. Kiigazítások.”: (1) “L. foly. [first word uncertain] 1950. márc. 7-én meg-” (2) “kezdett a bpesti I. ker. bír. előtt” (3) “96/1950 sz. 1957. máj. 8-án Török Sán-” (4) “dor bírói h. által.”',
     'translation': 'A Budapest I district court matter, case no. 96/1950, begun 7 March 1950, decided 8 May 1957, under the name Török Sándor — most probably recording the divorce/dissolution of Ferenc Jusztus and Etelka Billitzer, not a correction of names. The first word and some abbreviations are uncertain.',
     'language': 'Hungarian; English translation',
     'context': 'Crop 1940_marriage_e1644_1950note_zoom.jpg in research/justus/evidence_browse/, from the FamilySearch image attached to profile L1LP-74H. The witness column names Jusztus Lajos, but the first witness signature reads “Jusztus János p.k.” (crop 1940_e1644_witness1_JusztusJanos_zoom.jpg) — brother János, b. 1920, probably signed in their father’s place. Hungarian marriage registers record divorce/dissolution in this column with court, case number and final date.',
     'credit': 'FamilySearch image attached to profile L1LP-74H (evidence_hungary/fs_sources/L1LP-74H_src0.jpg); crop in research/justus/evidence_browse/.', 'featured': False},
    {'id': 'a_george_justus_death_certificate_1995',
     'title': 'Washington Certificate of Death, George R. Justus, 30 August 1995 (DE_1995025934) — parents Louiz Jusztusz and Frederika Friedenthal; informant Madeleine; cremation 1 September 1995, Bonney-Watson',
     'date': 'died 30 August 1995; certificate received 31 August 1995', 'place': 'Federal Way, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/george_justus_wa_death_certificate_1995.jpg',
     'thumb': 'assets/thumbs/george_justus_wa_death_certificate_1995.jpg',
     'personIds': ['J_George', 'J_Madeleine'], 'sourceId': 'X173',
     'transcription': 'Washington State Department of Health, Certificate of Death. Local file no. 8057; state file no. 5 25934. Name: George R. Justus; male. Date of death: 8/30/95; age 82. Date of birth: 8/14/13; birthplace: HOGYESZ, HUNGARY. Died at home, 36601 Pacific Hwy South, Federal Way, King County, Washington. Married; surviving spouse: Madeleine J. Schonberger. Usual occupation: C.E.O.; kind of business: Cedar Home Mfg.; 47 years in county. Father’s name: LOUIZ JUSZTUSZ; mother’s maiden name: FREDERIKA FRIEDENTHAL. Informant: Madeleine J. Justus, 36601 Pacific Hwy South, Federal Way, WA 98003. Disposition: CREMATION, 9/1/95; crematory: BONNEY-WATSON CREMATORY, SEATTLE, WA; facility: Bonney-Watson Federal Way. Cause: chronic renal failure due to cardiomyopathy due to coronary artery disease, hypertension. Date received: Aug 31 1995.',
     'translation': '',
     'language': 'English (form with typed and handwritten entries)',
     'context': 'Washington State Archives Digital Archives, Department of Health death certificates, reference DE_1995025934 (record 34EAC0F314DB39D05320FF36E20A3A07; certificate PDF saved as research/justus/evidence_browse/WA_death_certificate_George_R_Justus_1995_DE_1995025934.pdf). Primary record of death, birth date and place, parents’ names, spouse, informant, occupation and cremation 1 September 1995 at Bonney-Watson (no burial). The certificate’s “47 years in county” puts George in King County from about 1948. (Social Security number omitted from this transcription.)',
     'credit': 'Washington State Archives, Digital Archives, Department of Health, Death Certificates, record DE_1995025934; PDF and page image in research/justus/evidence_browse/.', 'featured': True},
    {'id': 'a_george_justus_naturalization_index_1954',
     'title': 'FamilySearch index — George Robert Justus, naturalization 15 February 1954, Seattle, King County, Washington; certificate 7165452',
     'date': 'naturalized 15 February 1954; index viewed 25 December 2026', 'place': 'Seattle, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/george_justus_naturalization_index_1954.jpg',
     'thumb': 'assets/thumbs/george_justus_naturalization_index_1954.jpg',
     'personIds': ['J_George'], 'sourceId': 'X174',
     'transcription': '“Washington, Naturalization Records, 1850–1994”: George Robert Justus; Naturalization: 15 Feb 1954, Seattle, King, Washington, United States; Birth: 14 Aug 1913; Certificate Number: 7165452. Image Unavailable (sign-in required).',
     'translation': '',
     'language': 'English',
     'context': 'FamilySearch index page ark 6ZRF-S1XC, accessible logged out; the record image is login-restricted and was not viewed, so the petition’s arrival date/ship and spouse details remain unread. WSDA Digital Archives’ county naturalization search returned no results (county courts only). Supplements the 1950 census showing George not yet naturalized.',
     'credit': 'FamilySearch, “Washington, Naturalization Records, 1850–1994”, ark 6ZRF-S1XC; screenshot in research/justus/evidence_browse/fs_wa_nat_george_index_page.png.', 'featured': False},
    {'id': 'a_jozsef_justus_gravez_haifa_1976',
     'title': 'Gravez / Hevra Kadisha Haifa burial index — Yosef Yustus, son of Leib, died 28 July 1976, buried Sde Yehoshua (Kfar Samir), block ו, row 30, spot 62',
     'date': 'died 28 July 1976; viewed 25 December 2026', 'place': 'Haifa, Israel', 'kind': 'record',
     'image': 'assets/docs/jozsef_justus_gravez_haifa_1976.jpg',
     'thumb': 'assets/thumbs/jozsef_justus_gravez_haifa_1976.jpg',
     'personIds': ['J_Jozsef'], 'sourceId': 'X175',
     'transcription': 'Gravez detail: “יוסף יוסטוס — Son of לייב (Leib) — Date of death: 1 Av 5736 / 28 Jul 1976 — Haifa - Sde Yehoshua (K.Samir) — Block ללא גוש, Plot ו, Row 30, Spot 62 — Hevra Kadisha Haifa.”',
     'translation': 'Yosef Yustus, son of Leib, died 28 July 1976, buried Haifa – Sde Yehoshua (Kfar Samir), row 30, spot 62; Hevra Kadisha Haifa.',
     'language': 'Hebrew and English',
     'context': 'Gravez national Israeli burial search screenshot (research/justus/evidence_browse/gravez_yosef_yustus_detail.png). Confirms the 28 July 1976 death (FamilySearch tree and Hőgyész family book), adds the burial place (Sde Yehoshua cemetery, Kfar Samir) and names the father as Leib/Lajos. An Új Kelet (Tel Aviv) death notice of 29 July 1976 names mourners in Budapest, America and Brazil.',
     'credit': 'Gravez.me / Hevra Kadisha Haifa burial index, record 779BA885-F666-4E3C-8D8C-7E529524544F; screenshot in research/justus/evidence_browse/.', 'featured': False},
    {'id': 'a_hogyesz_ofb_moricz_justus_nina_guthmann',
     'title': 'Online-OFB Hőgyész family reports (compiled) — Moritz Justus (I28149) and Nina Guthmann (I28150): parents, marriage 12 December 1882, occupation, residence, eleven children',
     'date': 'compiled family book; captured 25 December 2026', 'place': 'Hőgyész, Tolna, Hungary', 'kind': 'record',
     'image': 'assets/docs/hogyesz_ofb_moricz_justus_nina_guthmann.jpg',
     'thumb': 'assets/thumbs/hogyesz_ofb_moricz_justus_nina_guthmann.jpg',
     'personIds': ['J_Moricz', 'J_Nina', 'J_JakobJustitz', 'J_RosiBien', 'J_AbrahamGuthmann', 'J_PepiWeiss'], 'sourceId': 'X170',
     'transcription': 'Online-OFB Hőgyész, Family report I28149 — Moritz JUSTUS (also “Moritz /Justitz/”): b. 13 Jan 1858 Hőgyész; d. 24 Mar 1929; Religion: Jüdisch; Occupation: Kleinhändler, Mietwageninhaber, Lohnkutscher; Residence: 1894–1908 Hőgyész, Kalaser Gasse HNr. 114; Spouse: Nina GUTHMANN (b. 29 Mar 1856 Hőgyész; d. 16 Jul 1935 Hőgyész; m. 12 Dec 1882 Hőgyész); Parents: Jakob JUSTITZ (b. abt 1833, d. 08 Aug 1914 Högyész) and Rosi BIEN (b. abt 1836, d. bef. 1914); Children: Etel, Berta, Charlotte, Armin, Lajos, Adolf, Miksa, Josef, Salamon, Paula, Imre; Siblings: Hermann JUSTUS (20 May 1860 – 27 May 1921). Family report I28150 — Nina GUTHMANN (also “Lina”): b. 29 Mar 1856 Hőgyész; d. 16 Jul 1935 Hőgyész; death informant Miksa Justus; cause Blutarmut; Parents: Abraham GUTHMANN (b. abt 1799 Stupava, d. 28 Dec 1890 Högyész) and Pepi WEIß (b. abt 1818 Szakály, d. 08 Feb 1892 Högyész).',
     'translation': '',
     'language': 'English (Online-OFB display)',
     'context': 'Two screenshots (research/justus/evidence_browse/ofb_I28149.png and ofb_I28150.png) viewed in the browser on 25 December 2026. Compiled secondary source (Weiland & Farkas; sources stated on the site: Catholic/Jewish Matrikeln from 1842, civil registers, tax lists); medium-high, not primary images. The new generations (Jakob Justitz & Rosi Bien; Abraham Guthmann & Pepi Weiß; Hermann Justitz & Hani Engel; Salamon Bien & Esther Kohn) remain compiled-only until the Hőgyész registers are read.',
     'credit': 'Online-OFB / genealogy.net, Hőgyész local heritage book (Thomas Weiland, Beáta Farkas); captures in research/justus/evidence_browse/.', 'featured': True},
]
_existing_artifact_ids = {a['id'] for a in artifacts}
for _a in _new_artifacts:
    if _a['id'] not in _existing_artifact_ids:
        artifacts.append(_a)

# --- Update existing artifacts whose readings were corrected ---
_marr = _upd_artifact('a_schonberger_marriage_1914_entry141',
    transcription='Oradea civil marriage register, 1913–1914, book BH-F-00032-01509-00033, register p. 169, entry (Folyó szám) 141. Nagyvárad, 1914. március 29. Groom: Schönberger Jenő, kereskedősegéd (shop assistant), izr., szül. 1891. május 18., lak. Nagyvárad, Szinner u. 28; szülei: Schönberger Sámuel és Bleier Johanna. Bride: Berger Hani, varrónő (seamstress), izr., szül. 1890. ápr. 4., lak. Nagyvárad, Rómer u. 5; szülei: Berger Salamon és Leitmann Regina. Witnesses Erdős Lajos and Rudolf (surname partly legible); the groom signed “Schönberger Jenő” (férj) and the bride “Berger Hani” (feleség).',
    translation='Entry no. 141. Nagyvárad, 29 March 1914. Groom: Jenő Schönberger, shop assistant, Israelite, born 18 May 1891, residing Nagyvárad, Szinner u. 28; parents Sámuel Schönberger and Johanna Bleier. Bride: Hani Berger, seamstress, Israelite, born 4 April 1890, residing Nagyvárad, Rómer u. 5; parents Salamon Berger and Regina Leitmann. The couple signed as husband and wife; witnesses partly legible.',
    context='Original register image read from Descoperă PDF reg_00033_part04.pdf p. 5 (register p. 169; image BH-FD-00032-01509-00033_0171.TIFF; cota cid 9747032) and re-read from the clearer crops in research/schonberger/evidence_browse2/ (marr1914_entry141_left_crop.png, _right_crop.png). This is the record that corrects the earlier index-only reading: the 1914 “Schonberger Jeno” marriage is the b. 18 May 1891 Jenő (Sámuel Schönberger and Johanna Bleier) marrying Hani Berger (b. 4 April 1890; Salamon Berger and Regina Leitmann), not a marriage of a separate Jenő to Janka. The groom’s birth date and parents match Yad Vashem 17492892; the 1914 marriage, 1916 birth entry 931 and 1918 birth entry 385 are one couple.')
_gab = _upd_artifact('a_gabriella_birth_1918_entry385',
    title='Oradea civil birth register, 1918, entry 385 (book BH-F-00032-01509-00060, p. 270) — Gabriella, daughter of Schönberger Jenő (shop assistant, 28) and Berger Jani/Hani (27), born 18 April 1918, registered 29 April 1918',
    date='18 April 1918 (registered 29 April 1918); image re-read 25 December 2026',
    transcription='Oradea civil birth register, 1916–1918, book BH-F-00032-01509-00060, register p. 270, entry (Folyó szám) 385. Registered 1918. ápr. 29.; born 1918. ápr. 18. Child: Gabriella, leány (girl), izr. Father: Schönberger Jenő, kereskedősegéd (shop assistant), izr., age 28. Mother: Berger Jani/Hani, izr., age 27. Residence: Nagyvárad, Szacsvay u. 10. Later Romanian annotation: “Înscrisă din viață la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septemvrie 1946. 19 Decemvrie 1946.”',
    translation='Entry 385. Registered 29 April 1918; born 18 April 1918, Nagyvárad. Child Gabriella, girl, Israelite. Father Jenő Schönberger, shop assistant, Israelite, age 28. Mother Berger Jani/Hani, Israelite, age 27. Address Nagyvárad, Szacsvay u. 10. Later annotation: deregistered as deceased on 29 April 1945; death act no. 1132 of 2 September 1946; entered 19 December 1946 (the earlier reading “2 September 1945” was wrong — the annotation is not itself the date of death).',
    context='Original register image read from Descoperă PDF reg_00060_part07.pdf p. 17 (register p. 270; image BH-FD-00032-01509-00060_0342.TIFF; cota cid 9919012) and re-read from research/schonberger/evidence_browse2/gabriella_birth385_entry_crop.png and gabriella_birth385_annot.png. The mother is named Berger Jani/Hani, the same mother called Janka in Gabriella’s husband Tibor Stern’s Page of Testimony and named Jani/Hani in Madeleine’s own birth entry 931. “Ella” is Gabriella (1941 marriage notice; 1981 Yizkor list).',
    credit='Descoperă Arhivele Naționale (Romania), Oradea civil birth register BH-F-00032-01509-00060, p. 270; crops in research/schonberger/evidence_browse2/.')
_raf = _upd_artifact('a_rafael_friedenthal_death_1913',
    transcription='Folyó szám: 1028. A bejegyzés ideje: 1913. nov. 16. A halálozás ideje: 1913. nov. 15. d.e. ½3 óra. Az elhalt: Friedenthal Rafael, “v. ö. kereskedő” (retired merchant), izr., Kecskemét V. Kurucz körút (?) 9. Életkora: 77 éves. Házastársa: Goitein Verona. Szülei: néhai Friedenthal Saul és néhai Mandel Róza. A halál oka: aggkori kimerülés és … (senile exhaustion).',
    translation='Entry no. 1028. Registered 16 November 1913; died 15 November 1913 at 2:30 a.m.; Rafael Friedenthal, retired merchant, Israelite, of Kecskemét V. Kurucz körút (?) 9, aged 77; wife Goitein Verona; parents the late Saul Friedenthal and the late Róza Mandel; cause, senile exhaustion.',
    context='Friderika’s father’s death entry, naming his wife Verona Goitein and his parents Saul Friedenthal and Róza Mandel (the parents’ cell was first misread as “Lajos”; a 4× zoom reads Saul, see artifact a_rafael_friedenthal_death_1913_parents_zoom). The index record is filed under his wife’s name, “Goitein Friedenthal Verona.” The occupation wording after “kereskedő” and the street reading are uncertain; the age 77 implies a birth about 1836. The image stacks the left half (name, dates, address) above the facing half (wife, age, parents, cause). The Hőgyész family book independently gives his father Saul Friedenthal but his mother Helena Meisel (d. before 1880) — a conflict with Róza Mandel that is kept.')
_fer_a = _upd_artifact('a_ferenc_etelka_marriage_1940',
    context='The record linking Ferenc to Lajos and Frida and giving his birth date, place and occupation. The witness column names the father as Lajos Jusztus, but the first witness signature reads “Jusztus János p.k.” — János (brother, b. 1920) probably signed in their father’s place. A later note in column 9, “Utólagos bejegyzések. Kiigazítások.”, records a Budapest I district court case, no. 96/1950, begun 7 March 1950 and decided 8 May 1957 under the name Török Sándor — most probably a divorce/dissolution annotation, not a correction of names (see artifact a_ferenc_etelka_marriage_1940_note; first word and abbreviations uncertain).')

# Earlier index-only artifacts whose notes were superseded by the register images
_idx_j = next(a for a in artifacts if a['id'] == 'a_descopera_jeno_marriage_index')
_idx_j['context'] = _idx_j.get('context', '') + ' [Updated 25 Dec 2026: the register image was read afterwards (entry 141, X160): groom Schönberger Jenő b. 18 May 1891 (Sámuel & Johanna Bleier), bride Berger Hani b. 4 April 1890 (Salamon & Regina Leitmann); the 1914, 1916 and 1918 entries are one couple, matching Yad Vashem 17492892.]'
_idx_g = next(a for a in artifacts if a['id'] == 'a_descopera_gabriella_birth_index')
_idx_g['context'] = _idx_g.get('context', '').replace(' Note also the separate index entries for a Magdolna Schönberger born 2 September 1916 and died 26 November 1916, which are not merged with Madeleine (b. 2 October 1916).', '') + ' [Updated 25 Dec 2026: the register image was read afterwards (entry 385, X161): parents Schönberger Jenő (shop assistant, 28) and Berger Jani/Hani (27), born 18 April 1918, registered 29 April 1918; the later annotation records her civil death on 29 April 1945, death act no. 1132 of 2 September 1946, entered 19 December 1946. The 1916 Magdolna of entry 931 is Madeleine; the separate 1916 death-index row for a Magdolna Schönberger is an unrelated 73-year-old, entry 2025 (X169).]'

# Refresh spouse display names after all renames
for _pid, _p in people.items():
    for _sp in _p.get('spouses', []):
        if _sp.get('id') in people:
            _sp['name'] = people[_sp['id']].get('displayName', _sp.get('name', ''))
