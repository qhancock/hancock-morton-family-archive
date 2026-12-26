# -*- coding: utf-8 -*-
"""Apply the 25 December 2026 browser re-pass ("Pass B") corrections to the
research dossiers/facts that are packaged in the archive zip (no raw evidence
folders touched). Run: python -X utf8 tools/patch_dossiers_passb.py
"""
import json
import os

ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
R = os.path.join(ROOT, 'research')


def read(path):
    return open(path, encoding='utf-8').read()


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def insert_after_first_line(rel, note):
    p = os.path.join(R, rel)
    t = read(p)
    if note[:70] in t:
        print('already noted:', rel)
        return
    lines = t.splitlines(keepends=True)
    lines.insert(1, '\n' + note + '\n')
    write(p, ''.join(lines))
    print('noted:', rel)


insert_after_first_line('hancock2/dossier.md',
    '> **UPDATE — 25 December 2026 (browser re-pass, Pass B):** the 1930, 1940 and 1950 census households show Sidney and Violet with only **two** children — Jacqueline A. (b. 1931, later Mrs. Ernest Ziegler) and Robert (b. 1933/34; the 1940 index says Robert F., the 1956 marriage record Robert S.). **No John Hancock child appears in either the 1940 or 1950 household**, and the MyHeritage “3 children: John Hancock and 2 other children” snippet is unsupported. “Archibald” still appears in no primary record. **Charles and Sarah Lipscombe had a fourth child, Jack Wilfred Lipscombe (3 July 1914 – 8 February 2008)**, and Winifred Geraldine Lipscombe Fix died on 26 December 1955 (shared marker with Leo Fix, Evergreen-Washelli). The earlier “three children only / no other children” statements are corrected. See **`browse_dec25.md`** and **`browse_dec25_findings.json`** in this folder; statements below reflect the 24–25 December passes before the re-pass.')

insert_after_first_line('boyer/dossier.md',
    '> **UPDATE — 25 December 2026 (browser re-pass, Pass B):** Mary Catherine Marshall’s parentage (Christian Marshall, 9 Jun 1841 – 16 Nov 1899, and Catherine Mackin, 1847–1914) is now proved at the level of derivative/transcribed direct records and two images viewed: the shared headstone at Saint Mary’s Cemetery, Waterloo; Catherine’s 1914 obituary naming “Mrs. Henry Nunnold, of Detroit”; and SS-5/NUMIDENT extracts for Mary Catherine Nunnold and Frederick G. Marshall. The original SS-5 images, 1880 census page and St Mary’s registers remain unviewed. Christian died at Waterloo on 16 November 1899 (not Wingen). Henry Nunnold (1841–1896) lies in the Holy Sepulchre family lot (Sec. F, Lot 98) with Anna Maria Nunnold (1813 – 18 Aug 1896); the Neuhornbach/Hornbach link is probable (medium-high) but no record names his father (Merkel’s “John Nunnold & Anna Maria Dietrich” is unsourced and kept as a conflict). Charles Boyer died at Vincennes on 15 September 1887 and served in Co. C, 143rd Indiana Infantry (enlisted 28 Jan 1865, discharged 17 Oct 1865); Paul Joseph Boyer’s address at death was 2266 Scottwood Ave., Toledo. See **`browse_dec25.md`** and **`browse_dec25_findings.json`** in this folder; statements below reflect the earlier passes.')

insert_after_first_line('deep-ancestry/dossier.md',
    '> **UPDATE — 25 December 2026 (browser re-pass, Pass B):** twelve **Fichier Origine** immigrant fiches (transcriptions, not original act images) were verified: Étienne Boyer (16005; parents Claude Le Bouvier & Sébastienne Raveneau; maternal grandparents Gilles Raveneau & Marguerite Françoys), Marie-Thérèse Viel (244071; death after 27 Aug 1699 vs Jetté’s after 28 Jul 1710 — conflict kept), Gabriel de Celles (370013), Barbe and Jean Poisson (243353/243354), Antoine Émery (241455), **Urbain Tessier (243904) → Arthur Tessier & Jeanne Mesme (new gen 14)**, François Seguin (243774; d. Montréal 9 May 1704, earlier c.1701 kept as conflict), **Jacques Sauvage (300048) → Jacques Sauvage & Marie Sajot** (not “Marie Fageau”; grandparents Claude Sauvage & Thomasse Groult, Allot Sajot & Jeanne Dubourg), **Pierre You (350142) → Pierre You & Renée Turcot** and grandparents André You & Suzanne Bonnin, Vincent Turcot & Renée Robert; d. Montréal 28 Aug 1718 (not La Rochelle) — **Catherine Paulo (22026) → Pierre Poleau & Renée Courtetelle**. Jean Gateau’s fiche (241693) does not name Catherine Gateau. Two agreeing Geneanet trees (derivative, medium) give François Charles Marsal’s parents **Louis Marsal (1769–1848) & Marie Madeleine Kochert (1773–1846)** and further Schantz/Dentzel grandparents; Wingen acts were not viewed and one archive link resolved to Kriegsheim. See **`browse_dec25.md`** and **`browse_dec25_findings.json`** in this folder; statements below reflect the earlier pass.')

insert_after_first_line('morton/dossier.md',
    '> **UPDATE — 25 December 2026 (browser re-pass, Pass B):** three original Michigan death certificates were read at Archives of Michigan: **Hannah (Anna) Goldstein** (19 May 1940; file 005362053_02118; parents David Jacobs and **Rose Prumnicki**; buried Clover Hill 21 May 1940); **Abraham Jakubowitz** (21 August 1948; file 005362502_02011; parents Morris Jakubowitz and “Rose ?”; buried Machpelah 22 August 1948); **Israel Goldstein** (14 September 1943; file 005362076_00535; parents Moses Aaron Goldstein and “Sarah Malamud” [uncertain]; wife at death Rebecca Krasner/Krasnow [probably a second marriage after Hannah’s death]; buried Workmen’s Circle 16 September 1943 — against Clover Hill on Find a Grave, conflict kept). Detroit Jewish News obituaries (Israel Goldstein 24 Sep 1943; Abraham Jakubowitz 27 Aug 1948; Herman Goldstein 18 Nov 1949; Rose J. Mankoff 20 Aug 1954; Dora Jakubowitz 14 Aug 1964) add Israel’s Goldstein’s Bakery on Dexter Blvd., “Capt. David G. Morton,” and Abraham’s siblings Mrs. D. Brame of Toledo and M. A. Jacobs of New York (leads only). JRI-Poland indexes the **1901 Częstochowa marriage act 51** (Goldsztejn Izrajel & Jakubowicz Chana) and children’s births 1902–1912 (index rows only; register index ends 1914). **Hannah and Abraham remain probable (strong) siblings, not proved; no Holocaust victim is proved** (Yad Vashem re-searches with the new names found no relative). See **`browse_dec25.md`** and **`browse_dec25_findings.json`** in this folder.')


# --- hancock2/dossier.md targeted fixes ---
p = os.path.join(R, 'hancock2', 'dossier.md')
t = read(p)
old15 = "5. A low-confidence derivative search snippet suggests Sidney's middle name may have been **Archibald**, and that he and Violet had three children including a **John Hancock**. Neither lead was independently verified, so it is not entered as fact. [S6]"
new15 = "5. ~~A low-confidence derivative search snippet suggests Sidney's middle name may have been **Archibald**, and that he and Violet had three children including a **John Hancock**.~~ **Corrected 25 Dec 2026 (browse_dec25.md):** the 1930, 1940 and 1950 census households show Sidney and Violet with only two children — Jacqueline A. (b. 1931, later Mrs. Ernest Ziegler) and Robert (b. 1933/34; the 1940 index says Robert F., the 1956 marriage record Robert S.) — and no John. The MyHeritage “3 children: John Hancock and 2 other children” snippet is unsupported. “Archibald” still appears in no primary record. [S6]"
if old15 in t:
    t = t.replace(old15, new15)
old28 = "| Sidney's middle name was Archibald; Sidney and Violet had three children including John | Derivative snippet on a MyHeritage name page: “Violet married Sidney Archibald Hancock … They had 3 children: John Hancock and 2 other children.” [S6] | **Low / lead only.** The underlying tree or record was not viewed. Does not conflict with the certificates, which give only “A.” |"
new28 = "| Sidney's middle name was Archibald; Sidney and Violet had three children including John | Derivative snippet on a MyHeritage name page: “Violet married Sidney Archibald Hancock … They had 3 children: John Hancock and 2 other children.” [S6] | **Superseded 25 Dec 2026.** The 1940 and 1950 census households show only Jacqueline A. and Robert (no John). “Archibald” remains unproved; the certificates and census indexes give only “A.” |"
if old28 in t:
    t = t.replace(old28, new28)
old96 = "        └── 2 other children suggested only by derivative MyHeritage snippet [S6]; one possibly named John\n            [LOW CONFIDENCE — unverified]"
new96 = "        ├── daughter: Jacqueline A. Hancock (b. abt 1931, Washington; 1940 index; 1950 census Jacqueline Ziegler, m. Ernest Ziegler)\n        │       [1940 and 1950 census households; original 1950 sheet read, browse_dec25.md]\n        └── no John Hancock child appears in the 1940 or 1950 household; the MyHeritage “3 children” snippet [S6] is unsupported"
if old96 in t:
    t = t.replace(old96, new96)
old151 = "Quoted snippet: “Violet M Hancock (born Lipscombe) was born on monthday 1898, in birth place. Violet married Sidney Archibald Hancock on monthday 1926, at age 27 in marriage place, Washington. Sidney was born on monthday 1899, in birth place. They had 3 children: John Hancock and 2 other children.”  "
new151 = old151 + "\n**Superseded 25 Dec 2026 (browse_dec25.md):** the 1940 and 1950 census households record only children Jacqueline A. and Robert; no John child exists in either. “Archibald” remains unproved (records give only “A.”).  "
if old151 in t:
    t = t.replace(old151, new151)
write(p, t)

# --- hancock2/lipscombe_followup.md targeted fixes + correction note ---
p = os.path.join(R, 'hancock2', 'lipscombe_followup.md')
t = read(p)
note = ("\n> **CORRECTION — 25 December 2026 (browser re-pass, Pass B):** the family had a **fourth child, Jack Wilfred Lipscombe**, born in Seattle on **3 July 1914** and died on **8 February 2008**, buried at Austin Memorial Park Cemetery, Austin, Texas (Find a Grave 91538809; published obituary; 1920 census index record 71253472; 1930 index 111800948 with a birth-year conflict of abt 1925). Statements below that no other children existed are superseded. **Winifred Geraldine Lipscombe Fix died on 26 December 1955** and is buried with Leo Fix (1902–1988) under a shared marker at Evergreen-Washelli, Seattle (Find a Grave 25172035 / 25172011); Charles B. and Sarah Ann Lipscombe have headstones there too (25172071 / 25172102). See **`browse_dec25.md`** and **`browse_dec25_findings.json`** in this folder.\n")
anchor = "**Research question:**"
if 'CORRECTION — 25 December 2026 (browser re-pass, Pass B)' not in t:
    t = t.replace(anchor, note + '\n' + anchor, 1)
old_sentence = "The 1901 household [L7], the 1910 U.S. household [L18], and the 1920 U.S. household [L19] show no additional children at home. No evidence of other children of Charles and Sarah was found."
new_sentence = "The 1901 household [L7] and the 1910 U.S. household [L18] show no additional children at home. **Corrected 25 Dec 2026:** the 1920 U.S. household [L19] actually includes a fifth member, son **Jack Lipscombe** (index record 71253472, born about 1915 in Washington; the earlier pass missed him). Jack Wilfred Lipscombe (3 July 1914, Seattle – 8 February 2008, Austin, Texas) is documented by his obituary and Find a Grave 91538809; see `browse_dec25.md`. Winifred Geraldine Lipscombe Fix died on 26 December 1955 (shared marker with Leo Fix, Evergreen-Washelli)."
if old_sentence in t:
    t = t.replace(old_sentence, new_sentence)
old_line5 = "Violet was the youngest of three daughters then at home: Florence Maud"
if old_line5 in t:
    t = t.replace(old_line5, "Violet was the youngest of the three daughters then at home (a fourth child, Jack Wilfred Lipscombe, was born at Seattle on 3 July 1914 — see the correction note above): Florence Maud")
write(p, t)

# --- hancock2/facts.json ---
p = os.path.join(R, 'hancock2', 'facts.json')
f = json.load(open(p, encoding='utf-8'))
for x in f.get('people', []):
    if x.get('id') == 'P10':
        x['notes'] = x.get('notes', '') + ' SUPERSEDED 25 Dec 2026 (browse_dec25.md): the 1940 and 1950 census households name only Jacqueline A. (b. 1931) and Robert (b. 1933/34); no John Hancock child appears. The MyHeritage “3 children: John Hancock and 2 other children” snippet is unsupported.'
for x in f.get('sources', []):
    if x.get('id') == 'S6':
        x['notes'] = x.get('notes', '') + ' Superseded as to the three children: 1940/1950 census households show only Jacqueline A. and Robert, no John; “Archibald” still unproved.'
for x in f.get('derivativeLeads', []):
    if x.get('id') == 'L1':
        x['status_25dec2026'] = 'Children resolved negatively for John: the 1940 and 1950 census households name only Jacqueline A. and Robert; the three-children claim is unsupported. “Archibald” still unproved.'
f['browse_dec25_corrections'] = [
    '1940 and 1950 census households of Sidney and Violet Hancock name only children Jacqueline A. (b. 1931) and Robert (b. 1933/34); no John Hancock child. The MyHeritage “3 children: John Hancock and 2 other children” snippet is unsupported.',
    'Sidney’s middle name “Archibald” still appears in no primary record; certificates and 1930/1940/1950 census indexes give “A.”.',
    'Charles and Sarah Lipscombe had a fourth child, Jack Wilfred Lipscombe (3 July 1914 – 8 February 2008); see ../../hancock2/browse_dec25.md.',
    'Winifred Geraldine Lipscombe Fix died 26 December 1955; shared marker with Leo Fix at Evergreen-Washelli.'
]
write(p, json.dumps(f, ensure_ascii=False, indent=1) + '\n')

# --- hancock2/lipscombe_followup_findings.json ---
p = os.path.join(R, 'hancock2', 'lipscombe_followup_findings.json')
f = json.load(open(p, encoding='utf-8'))
f['corrections_browse_dec25'] = {
    'date': '2026-12-25',
    'source': 'research/hancock2/browse_dec25.md; research/hancock2/browse_dec25_findings.json',
    'corrections': [
        'Charles and Sarah Lipscombe had a fourth child: Jack Wilfred Lipscombe, born 3 July 1914 in Seattle, died 8 February 2008, buried Austin Memorial Park Cemetery, Austin, Texas (1920 census index record 71253472; 1930 index 111800948 with birth-year conflict abt 1925; Find a Grave 91538809; published obituary). The 1920 household had five members, not four.',
        'Winifred Geraldine Lipscombe Fix died 26 December 1955 and is buried with Leo Fix (1902–1988) under a shared marker at Evergreen-Washelli Memorial Park, Seattle (Find a Grave 25172035 / 25172011).',
        'Charles B. Lipscombe (1869–1953) and Sarah Ann Lipscombe (1870–1945) have memorials/headstones at Evergreen-Washelli (Find a Grave 25172071 / 25172102).',
        '“No evidence of other children of Charles and Sarah was found” is superseded.'
    ]
}
for q in f.get('openQuestions', []):
    if q.get('id') == 'Q10':
        q['question'] = 'What happened to Florence Maud (Bacon) after her 1917 marriage? (Winifred’s death on 26 Dec 1955 is now documented; Jack Wilfred Lipscombe, b. 1914, is added as the fourth child.)'
write(p, json.dumps(f, ensure_ascii=False, indent=1) + '\n')

print('Dossiers and facts patched.')
