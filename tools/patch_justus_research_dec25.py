# -*- coding: utf-8 -*-
"""Add the 25 Dec 2026 browser re-pass correction note to research/justus/hungary_followup.md
and its findings JSON (old text preserved)."""
import json
import os

ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
md_path = os.path.join(ROOT, 'research', 'justus', 'hungary_followup.md')
js_path = os.path.join(ROOT, 'research', 'justus', 'hungary_followup_findings.json')

note = (
    "> **Correction (browser re-pass, 25 December 2026; see `browse_dec25.md` and `browse_dec25_findings.json`).** "
    "The parents' cell of Rafael Friedenthal's 1913 Kecskemét death entry (no. 1028) reads **“néhai Friedenthal Saul”** and **“néhai Mandel Róza”** — that is **Saul Friedenthal**, not “Lajos” (4× zoom of the original cell: "
    "`evidence_browse/1913_death_Rafael_parents_Saul_Friedenthal_Roza_Mandel_zoom.jpg`). The Hőgyész family book (Online-OFB I28584) independently names Rafael's father **Saul FRIEDENTHAL**, but gives his mother as **Helena MEISEL** (d. before 1880), conflicting with Róza Mandel in the death entry; both readings are preserved. "
    "Wherever this report says “Lajos Friedenthal” as Rafael's father, read **Saul Friedenthal**. "
    "From the same re-pass: Lajos's and Friderica's Pages of Testimony (4 October 1989) state deportation in **June 1944** (not merely 1944) and give János's São Paulo address as **Av. G. Saville Dodd 642**; "
    "Sándor Jusztusz of Budapest (b. 1897) is not a brother, because the 1946 Budapest survivor register gives his mother as **Guttmann Linka** (unproven relative, probably a Guttmann-side cousin); "
    "Ferenc's 1940 Budapest marriage entry no. 1644 carries a later court note (Budapest I district court case no. 96/1950, begun 7 March 1950, decided 8 May 1957), most probably a divorce annotation, not a name correction, and the first witness signature reads “Jusztus János” where the witness column names Jusztus Lajos. "
    "The Hőgyész family book also gives Móricz Justus's parents as Jakob Justitz and Rosi Bien and Nina Guthmann's as Abraham Guthmann and Pepi Weiß (compiled; X170). "
    "Old text below is preserved unchanged. All other findings stand.\n\n"
)

s = open(md_path, encoding='utf-8').read()
anchor = "**Research date:** 25 December 2026"
if 'Correction (browser re-pass' not in s:
    if anchor not in s:
        raise SystemExit('anchor not found in hungary_followup.md')
    s = s.replace(anchor, note + anchor, 1)
    open(md_path, 'w', encoding='utf-8', newline='\n').write(s)
    print('updated', md_path)
else:
    print('md note already present')

d = json.load(open(js_path, encoding='utf-8'))
d['corrections_browse_dec25'] = {
    'added': '2026-12-25',
    'by': 'archive integration from research/justus/browse_dec25.md + browse_dec25_findings.json (browser re-pass)',
    'items': [
        {'issue': 'Rafael Friedenthal’s father named as Lajos in this report (§3.5)',
         'report_said': '“néhai Friedenthal Lajos” (the late Lajos Friedenthal)',
         'corrected': '“néhai Friedenthal Saul” — Saul Friedenthal (4× zoom of the 1913 Kecskemét death entry no. 1028 parents’ cell); Online-OFB I28584 independently names father Saul FRIEDENTHAL but mother Helena MEISEL (d. before 1880), conflicting with Róza Mandel — both preserved',
         'evidence': 'research/justus/evidence_browse/1913_death_Rafael_parents_Saul_Friedenthal_Roza_Mandel_zoom.jpg; research/justus/evidence_browse/ofb_I28584.png'},
        {'issue': 'Deportation date and São Paulo address on Lajos’s and Friderica’s Pages of Testimony',
         'report_said': 'deported 1944 (online index summary)',
         'corrected': 'Original scans: “DEPORTALAS 1944 JUN. AVSZWITZ.” (deported June 1944 to Auschwitz); János’s address “SAO-PAULO, BRAZIL AV. G. SAVILLE DODD 642”; forms dated 4 October 1989',
         'evidence': 'research/justus/evidence_browse/yad_PoT_arch_16031914_325_4452_117.jpg and _118.jpg'},
        {'issue': 'Sándor Jusztusz of Budapest (b. 1897) described as Lajos’s brother in a 2002 forum message',
         'report_said': 'brother (family memory only)',
         'corrected': 'Not a son of Móricz and Nina on the 1946 Budapest survivor register, which gives his mother as Guttmann Linka; unproven relative, probably a Guthmann-side cousin, not merged',
         'evidence': 'research/justus/evidence_browse/hr_jusztusz_page.png / hungarianrecords_excerpts_utf8.txt'},
        {'issue': 'Ferenc’s 1940 Budapest marriage entry no. 1644 — 1950 handwriting and witness signature',
         'report_said': 'earlier reading as a possible name correction / “Jusztusz János” signature uncertain',
         'corrected': 'Column 9 note records Budapest I district court case no. 96/1950, begun 7 March 1950 and decided 8 May 1957 (Török Sándor) — most probably a divorce/dissolution annotation, not a name correction; first witness signature clearly “Jusztus János p.k.” where the witness column names Jusztusz Lajos (brother János, b. 1920, probably signed in their father’s place)',
         'evidence': 'research/justus/evidence_browse/1940_marriage_e1644_1950note_zoom.jpg; 1940_e1644_witness1_JusztusJanos_zoom.jpg'},
        {'issue': 'Móricz and Nina’s parents unknown in this report',
         'report_said': 'not identified in the records searched',
         'corrected': 'Online-OFB Hőgyész (I28149/I28150/I26778/I26780): Móricz’s parents Jakob Justitz and Rosi Bien; Nina’s parents Abraham Guthmann and Pepi Weiß; compiled only (medium-high), no primary image read',
         'evidence': 'research/justus/evidence_browse/ofb_I28149.png, ofb_I28150.png, ofb_I26778.png, ofb_I26780.png'},
    ],
    'note': 'Underlying evidence in evidence_hungary/ is preserved; all old text in this report is kept. New browser-re-pass evidence is in research/justus/evidence_browse/.'
}
json.dump(d, open(js_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updated', js_path)
