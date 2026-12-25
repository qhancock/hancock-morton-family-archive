# -*- coding: utf-8 -*-
"""Update research/story_chapters.json with the 25 December 2026 Fredi / Alfredo follow-up.

Run from the repository root: python -X utf8 tools/patch_story_fredi.py
Then run tools/sync_story_md.py to refresh research/story_draft.md and .json.
"""
import json, os

ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
PATH = os.path.join(ROOT, 'research', 'story_chapters.json')
data = json.load(open(PATH, encoding='utf-8'))
ch = {c['id']: c for c in data['chapters']}

# ---------------------------------------------------------------------------
# Chapter 2 — remove the stale “No record of Fredi” sentence
# ---------------------------------------------------------------------------
c2 = ch['ch2']
new_c2_par = (
    "Magda Schönberger was born on 2 October 1916 in Nagyvárad to Jenő Schonberger and Janka née Berger, a Jewish family. "
    "The 2018 documentary by her great-grandson Quinn Hancock remembers an upper-middle-class household and five children: Madeleine, two sisters, and two brothers. "
    "Gabriella, called Ela, was born in April 1918; her Yad Vashem page fixes the family's details, and the Oradea civil-register index now gives 18 April 1918 (the register image has not been read). "
    "The brother remembered as Fredi is, with high probability, Alfredo (Alfred) Schönberger, born on 31 March 1920 at Oradea, son of Jenő/Eugen Schonberger and Janka/Hanna née Berger; "
    "a São Paulo foreigner-registration index gives those parents in the forms Eugen Schonberger and Hanna Berger, and a Rio immigration-card index gives an Alfred Schönberger born 31 March 1920 at Orada arriving in 1953. "
    "A Geni/MyHeritage tree names two further siblings, Klara Koller and Emeric Schönberger, and a 1914 Oradea marriage index entry for “Schonberger Jeno” may be Jenő and Janka's marriage, though the bride is not shown; "
    "the Yizkor names Imre and Ella stay unlinked. Much of this rests on indices and a user tree, not yet on original records."
)
for i, p in enumerate(c2['paragraphs']):
    if 'No record of Fredi has been found' in p:
        c2['paragraphs'][i] = new_c2_par
        break
else:
    if new_c2_par not in c2['paragraphs']:
        raise SystemExit('chapter 2 Fredi paragraph not found')
for i, p in enumerate(c2['paragraphs']):
    if p.startswith('*Sources & notes:*'):
        if 'fredi_brazil_followup.md' not in p:
            c2['paragraphs'][i] = p.rstrip() + ' APESP Delegacia index (X132), Ancestry Rio immigration-card index (X147), Segerstedt genealogy (X137), Descoperă/Hungarian Records (X150, X151), Geni snippets (X138, X139, X145); `research/schonberger/fredi_brazil_followup.md`, `fredi_europe_followup.md`.'
c2['personIds'] = sorted(set(c2.get('personIds', []) + ['J_Fredi', 'J_Klara', 'J_Emeric']))
c2['sourceIds'] = sorted(set(c2.get('sourceIds', []) + ['X132', 'X137', 'X138', 'X139', 'X145', 'X147', 'X150', 'X151', 'X152', 'X153']))

# ---------------------------------------------------------------------------
# Chapter 4 — add the documented-probable Fredi/Alfredo Brazil account
# ---------------------------------------------------------------------------
c4 = ch['ch4']
fredi_par = (
    "Madeleine's brother Fredi lived in Brazil. Family memory says he was also known as Alfredo, and a Geni/MyHeritage tree lists an Alfredo Schönberger among her siblings. "
    "The Segerstedt genealogy page gives Alfredo Schönberger, born 31 March 1920 at Oradea, married to Eivor Theresia Margareta Nilsson at Belém in 1953, with three children born 1956–1959 (living; details withheld); it also gives Eivor's birth at Stockholm on 29 October 1929 and her death at Belém on 20 March 2001. "
    "The São Paulo state archive's Delegacia de Estrangeiros index lists “Alfred Schonberger”, married, Romanian, son of Eugen Schonberger and Hanna Berger, with a foreigner-registration card (R.E.) issued in 1953 — certificate 1809431, registration 406252, page 163 — and the Rio de Janeiro immigration-card index lists an Alfred Schönberger born 31 March 1920 at “Orada Romania” arriving in 1953. "
    "Eivor's own São Paulo R.E. rows run from 1953 to 1977 and name her parents Rudolf Nilsson and Sigrid Margareta Renström, matching Segerstedt. "
    "In 1961 Madeleine herself appears in both indices: a São Paulo R.E. issued in 1961 (page 33; all other fields blank) and a Rio card arriving in 1961 with “Relative(s): Eugene, Johanna” — probably a visit to her brother. "
    "An Alfredo Schönberger published four numismatic articles in the São Paulo-based Sociedade Numismática Brasileira's Boletim in 2002–2004 and is counted in its 2021 author tally; he is probably the same man. "
    "Fredi was alive in the 2000s; no death or burial record has been found, and he does not lie in the four São Paulo Chevra Kadisha cemeteries. "
    "The identification rests on indices, a secondary genealogy and family memory; no single record names “Fredi” or names him as Jenő and Janka's son, so it is probable, not proved, until the APESP card image, the 1953 Belém marriage record or a 1920 Oradea birth entry is read."
)
if not any('Madeleine\'s brother Fredi lived in Brazil' in p for p in c4['paragraphs']):
    # insert before the final sources & notes paragraph
    idx = next((i for i, p in enumerate(c4['paragraphs']) if p.startswith('*Sources & notes:*')), len(c4['paragraphs']))
    c4['paragraphs'].insert(idx, fredi_par)
for i, p in enumerate(c4['paragraphs']):
    if p.startswith('*Sources & notes:*') and 'fredi_brazil_followup.md' not in p:
        c4['paragraphs'][i] = p.rstrip() + ' Fredi / Alfredo follow-up: APESP Delegacia index (X132–X135), Ancestry Rio de Janeiro immigration-card index (X147–X149), Segerstedt genealogy pages (X137), SNB Boletim 50, 53, 54 and 80 (X140–X143), Descoperă/Hungarian Records (X150, X151); `research/schonberger/fredi_brazil_followup.md`, `fredi_europe_followup.md` and their findings JSON.'
c4['personIds'] = sorted(set(c4.get('personIds', []) + ['J_Fredi', 'J_Eivor', 'J_Jeno', 'J_Janka', 'J_Gabriella', 'J_Klara', 'J_Emeric']))
c4['sourceIds'] = sorted(set(c4.get('sourceIds', []) + ['X132', 'X133', 'X134', 'X135', 'X137', 'X138', 'X139', 'X140', 'X141', 'X142', 'X143', 'X145', 'X147', 'X148', 'X149', 'X150', 'X151', 'X152', 'X153', 'X154', 'X155']))

# ---------------------------------------------------------------------------
# Chapter 7 — geography: add Belém / São Paulo and the 1961 visit (compact)
# ---------------------------------------------------------------------------
c7 = ch['ch7']
belem_par = (
    "**Belém and São Paulo.** From Oradea, Fredi — probably Alfredo Schönberger — reached Brazil by 1953, when a Rio immigration-card index records an Alfred born at Oradea on 31 March 1920 and a São Paulo foreigner-card index records an Alfred Schonberger, son of Eugen Schonberger and Hanna Berger. "
    "The Segerstedt page marries him to Eivor Nilsson at Belém in 1953, gives three living children born 1956–1959, and places Eivor's death at Belém in 2001. "
    "Madeleine's own 1961 São Paulo R.E. and Rio card, naming relatives Eugene and Johanna, point to a visit to her brother there. "
    "The Oradea–Brazil crossing takes its place beside New York, Seattle, London and Montreal."
)
if not any(p.startswith('**Belém and São Paulo.**') for p in c7['paragraphs']):
    # place after the Oradea paragraph
    idx = next((i + 1 for i, p in enumerate(c7['paragraphs']) if p.startswith('**Oradea.**')), 2)
    c7['paragraphs'].insert(idx, belem_par)
for i, p in enumerate(c7['paragraphs']):
    if p.startswith('*Sources & notes:*') and 'fredi_brazil_followup.md' not in p:
        c7['paragraphs'][i] = p.rstrip() + ' Fredi / Alfredo follow-up: APESP Delegacia index (X132–X135), Ancestry Rio immigration-card index (X147–X149), Segerstedt genealogy pages (X137), Descoperă/Hungarian Records (X150, X151); `research/schonberger/fredi_brazil_followup.md`, `fredi_europe_followup.md`.'
c7['personIds'] = sorted(set(c7.get('personIds', []) + ['J_Fredi', 'J_Eivor', 'J_Jeno', 'J_Janka', 'J_Gabriella', 'J_Klara', 'J_Emeric']))
c7['sourceIds'] = sorted(set(c7.get('sourceIds', []) + ['X132', 'X133', 'X134', 'X135', 'X137', 'X138', 'X139', 'X147', 'X148', 'X149', 'X150', 'X151', 'X152', 'X153']))

# ---------------------------------------------------------------------------
# Chapter 8 — How We Know: indices vs images, proof steps, look-alikes, open questions
# ---------------------------------------------------------------------------
c8 = ch['ch8']
# 1) method paragraph: append the index-vs-image and proof discussion
p1 = c8['paragraphs'][1]
if 'The 2026 Fredi follow-up rests on a different kind of evidence' not in p1:
    p1 = p1.rstrip() + (
        ' The 2026 Fredi follow-up rests on a different kind of evidence: official state-archive indices, a Swedish family-tree page, periodical OCR and search snippets, not yet original images. '
        'The São Paulo Delegacia de Estrangeiros index (APESP) lists Alfred Schonberger, son of Eugen Schonberger and Hanna Berger, with an R.E. issued in 1953; '
        'the Rio de Janeiro immigration-card index lists an Alfred Schönberger born 31 March 1920 at Orada, Romania, arriving in 1953; '
        'the Descoperă index lists a “Schonberger Jeno” marriage in 1914 and a “Schonberger Gabriella” birth on 18 April 1918; and the Geni/MyHeritage tree that names Klara Koller and Emeric was read only in snippets. '
        'The card images and register pages are unread, and the typed indices give no parents or bride. They prove what the index says; they do not yet prove Fredi = Alfredo or that Alfredo was Jenő and Janka\'s son. '
        'What would prove it is the APESP R.E. card image for id 3273460, the 1953 Belém marriage record, or the Oradea birth entry of 31 March 1920 naming Jenő and Janka.'
    )
    c8['paragraphs'][1] = p1

# 2) open questions: replace the old "other two siblings" question and add Fredi proof/death steps
open_q = c8['paragraphs'][3]
old_q = "- Who were Madeleine's other two siblings, besides Gabriella and Fredi?"
new_q = (
    "- Klara Koller née Schönberger and Emeric Schönberger are named only in a user-generated Geni/MyHeritage family tree; are they the “Schönberger Imre” and “Schönberger Ella” of the Oradea Yizkor list? No record yet names their parents.\n"
    "- Will the APESP R.E. card image for Alfred Schonberger (id 3273460), the 1953 Belém marriage record, or the 1920 Oradea birth entry name Jenő and Janka as his parents and prove Fredi = Alfredo? And when and where did Fredi die, and where is he buried? His three living children (born 1956–1959) are not named in this archive."
)
if old_q in open_q:
    open_q = open_q.replace(old_q, new_q)
elif new_q.split('\n')[0] not in open_q:
    raise SystemExit('chapter 8 open question not found')
c8['paragraphs'][3] = open_q

# 3) look-alike warnings: add Fredi same-name people and unlinked Yizkor candidates
warn = c8['paragraphs'][4]
fredi_warn = (
    " The Fredi trail has its own same-name people: the São Paulo foreigner index's single Israeli Alfred Schonberger (id 3272994, R.E. 1955, parents Sigmund and Irene) and the Rio card Alfred Schonberger born 20 February 1930 at Novi Sad, arriving 1954, with parents Sigmund and Irene, are not our Alfred; "
    "the only Schonberger in the APESP Hospedaria index is Albert Schönberger, a Catholic born about 1881 who arrived in 1920; and a 1989 USHMM oral history with an Alfred Schonberger gives no birth data. "
    "Living São Paulo professionals “Alfredo Schonberger” and “Alfredo Schonberger Junior”, and an STF pension case naming an Alfredo Schonberger (2010), are unlinked same-name traces, not proved family. "
    "The Yizkor “Schönberger Imre” and “Schönberger Ella” remain unlinked candidates: if they were Jenő and Janka's children the sibling set would be five, but no record names their parents, and they are not merged with the Geni names Klara and Emeric."
)
if 'The Fredi trail has its own same-name people' not in warn:
    anchor = "Likewise, there was another Jenő Schönberger in Oradea, married to Hanni née Berger, with a daughter Magda born in 1918; their records are not this family's."
    if anchor not in warn:
        raise SystemExit('chapter 8 warning anchor not found')
    warn = warn.replace("Two warnings about look-alikes.", "Warnings about look-alikes.")
    warn = warn.replace(anchor, anchor + fredi_warn)
    c8['paragraphs'][4] = warn

# 4) source list paragraph
src_p = c8['paragraphs'][5]
if 'fredi_brazil_followup.md' not in src_p:
    c8['paragraphs'][5] = src_p.rstrip() + ' Fredi / Alfredo follow-up: `research/schonberger/fredi_brazil_followup.md`, `fredi_brazil_followup_findings.json`, `fredi_europe_followup.md`, `fredi_europe_followup_findings.json`; APESP Delegacia and Hospedaria indices; Ancestry Rio de Janeiro immigration-card index; Segerstedt genealogy pages; SNB Boletim 50, 53, 54 and 80; Descoperă/Hungarian Records index; Oradea Yizkor and Yad Vashem Yizkor entries; Gidó & Sólyom 1946 survey; USHMM oral-history catalogue.'
c8['personIds'] = sorted(set(c8.get('personIds', []) + ['J_Fredi', 'J_Eivor', 'J_Klara', 'J_Emeric', 'J_Jeno', 'J_Janka', 'J_Gabriella', 'J_Madeleine']))
c8['sourceIds'] = sorted(set(c8.get('sourceIds', []) + [f'X{i}' for i in range(132, 156)]))

json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('patched', PATH, 'chapters', len(data['chapters']))
