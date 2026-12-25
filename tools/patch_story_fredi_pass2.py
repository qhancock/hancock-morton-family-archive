# -*- coding: utf-8 -*-
"""Update research/story_chapters.json with the 25 December 2026 Europe pass-2 correction (Oradea register readings).

Run from the repository root: python -X utf8 tools/patch_story_fredi_pass2.py
Then run tools/sync_story_md.py.
"""
import json, os

ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
PATH = os.path.join(ROOT, 'research', 'story_chapters.json')
data = json.load(open(PATH, encoding='utf-8'))
ch = {c['id']: c for c in data['chapters']}


def replace_para_starting(c, prefix, new_text):
    for i, p in enumerate(c['paragraphs']):
        if p.startswith(prefix):
            c['paragraphs'][i] = new_text
            return
    if new_text not in c['paragraphs']:
        raise SystemExit(f'paragraph not found in {c["id"]}: {prefix[:60]}')


def append_source_line(c, extra):
    for i, p in enumerate(c['paragraphs']):
        if p.startswith('*Sources & notes:*'):
            if 'fredi_europe_pass2.md' not in p:
                c['paragraphs'][i] = p.rstrip() + extra
            return
    raise SystemExit('sources line not found in ' + c['id'])


# ---------------------------------------------------------------------------
# Chapter 2
# ---------------------------------------------------------------------------
c2 = ch['ch2']
c2_new_p1 = (
    "Magda Schönberger was born on 2 October 1916 in Nagyvárad, according to family memory and her 1961 Rio de Janeiro immigration-card index, to Jenő Schonberger and Janka née Berger, a Jewish family. "
    "The 2018 documentary by her great-grandson Quinn Hancock remembers an upper-middle-class household and five children: Madeleine, two sisters, and two brothers. "
    "The Oradea civil registers read in 2026 name one couple with full details: Schönberger Jenő, a shop assistant (kereskedősegéd) born on 18 May 1891 to Sámuel Schönberger and Johanna Bleier, married Berger Hani, a seamstress born in 1890 to Salamon Berger and Regina Leitmann, at Oradea on 29 March 1914 (entry 141). "
    "Their daughter Magdolna was born on 2 September 1916 at Templomtér 13 and registered on 3 October 1916 (entry 431); an Oradea death index row has a Magdolna Schönberger dying on 26 November 1916 (image unread), probably this infant, and she is not Madeleine. "
    "Their daughter Gabriella was born on 18 April 1918 at Szacsvay u. 10 (entry 385), with a later 1945 ex officio annotation citing death act no. 1132 of 2 September 1945; her Yad Vashem Page of Testimony calls her mother Janka. "
    "Hani/Hanni, Janka and Johanna (Madeleine’s 1961 Rio card) are probably forms of the same woman, so the b. 1891 Jenő is probably Madeleine’s and Fredi’s father, but Hani = Janka is not directly proved and Madeleine’s own 2 October 1916 birth entry has not been found; no second 1916 Magdolna appears in the online indexes. "
    "The brother remembered as Fredi is, with high probability, Alfredo (Alfred) Schönberger, born on 31 March 1920 at Oradea; the register that would contain his birth, book BH-F-00032-01509-00062 (1919–1920), is catalogued but not digitised, and no index entry for Alfred/Alfréd exists. "
    "A Geni/MyHeritage tree names two further siblings, Klara Koller and Emeric Schönberger; an Oradea birth index row for a Klara Schönberger on 6 January 1915 is a possible link (parents unread, not merged), and the index rows for Karolina (1912), Pal (1917) and Fridolin (1917) are unassigned; Pal cannot be Hani’s child. "
    "The Yizkor names Imre and Ella stay unlinked. The identifications rest partly on original register images and partly on indices and a user tree."
)
replace_para_starting(c2, 'Magda Schönberger was born on 2 October 1916', c2_new_p1)
c2_new_p5 = (
    "After the Second Vienna Award, Oradea's Jews lived under Hungary's anti-Jewish laws. In the documentary Madeleine, a single mother in her twenties, reads Hitler's *Mein Kampf* and tries to persuade her parents to leave Europe. They think Hitler is far away; surely they are safe. Her sister Gabriella had married Tibor Stern and lived at 13 Sztaroveszky Street. Jenő and Janka stayed. The civil records call his wife Hani Berger; Yad Vashem's Page of Testimony for Gabriella and the Yizkor list call her Janka, and Madeleine's 1961 Rio card says Johanna — probably one woman under different forms of the name. "
    "Yad Vashem item 17492892, researcher-submitted testimony, records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport. "
    "Janka's Yad Vashem page (7701924) and the Yizkor list for Jenő say only that they were murdered in the Shoah; no date, place or camp is given for her, and no civil death record has been read for either."
)
replace_para_starting(c2, 'After the Second Vienna Award', c2_new_p5)
append_source_line(c2, ' Europe pass-2 register readings: Oradea civil marriage 1914 entry 141 (X160), Gabriella birth 1918 entry 385 (X161), Magdolna birth 1916 entry 431 (X162), death index rows (X163), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.')
c2['personIds'] = sorted(set(c2.get('personIds', []) + ['J_Magdolna', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann']))
c2['sourceIds'] = sorted(set(c2.get('sourceIds', []) + [f'X{i}' for i in range(160, 168)]))

# ---------------------------------------------------------------------------
# Chapter 3
# ---------------------------------------------------------------------------
c3 = ch['ch3']
c3_new_p5 = (
    "The war ended; the speaking did not begin at once. Janka's Yad Vashem Page of Testimony was submitted by a researcher, Xavier Messalati of Jerusalem, in 2008; Jenő's name appears in the 1984 Yizkor book remembrance of Nagyvárad's martyrs, and Yad Vashem item 17492892 records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport. "
    "The Oradea civil marriage and birth registers read in 2026 name his wife Hani Berger, while Gabriella's Page of Testimony and the Yizkor list call her Janka and Madeleine's 1961 Rio card gives Johanna. Hani/Hanni, Janka and Johanna are probably forms of the same woman, though no record directly equates them. "
    "Madeleine's Seattle Times obituary names neither her parents nor her siblings. Her grandchildren knew her as Nano. What the records did not say, the family carried in private and eventually said into a camera."
)
replace_para_starting(c3, 'The war ended; the speaking did not begin at once.', c3_new_p5)
c3_new_p8 = (
    "In memory of Jenő Schönberger (b. 18 May 1891), deported in 1944 and recorded at Yad Vashem as dying at Wille on 9 February 1945, and Hani/Janka née Berger, recorded as murdered in the Shoah; their infant daughter Magdolna (1916); their daughter Gabriella (Ela) Stern née Schönberger, born in Nagyvárad on 18 April 1918, deported from the Nagyvárad ghetto, dead in 1945 on a death march; and of Lajos and Friderica Justus of Harc; Blanka Fürst, Sarolta Deutsch and Paula Fürst; Erzsébet Beila, Zsuzsanna, Terezia and György Jusztusz; and all the unnamed of Hőgyész and Oradea. "
    "Other Schonberger households of Oradea appear on Yad Vashem's pages: Armin and Juliska and their son Bandi, a clerk born in 1910; Marton and Miriam and their sons Lajos, Ernő, and Martin. No record links them to Jenő and Hani/Janka, and this book does not claim them as kin. They had the same name in the same city and were killed in the same years; they are remembered here as neighbors."
)
replace_para_starting(c3, 'In memory of Jenő Schonberger', c3_new_p8)
append_source_line(c3, ' Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Magdolna birth entry 431 (X162), death index rows (X163), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.')
c3['personIds'] = sorted(set(c3.get('personIds', []) + ['J_Magdolna', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann']))
c3['sourceIds'] = sorted(set(c3.get('sourceIds', []) + [f'X{i}' for i in range(160, 168)]))

# ---------------------------------------------------------------------------
# Chapter 4
# ---------------------------------------------------------------------------
c4 = ch['ch4']
old_end = "The identification rests on indices, a secondary genealogy and family memory; no single record names “Fredi” or names him as Jenő and Janka's son, so it is probable, not proved, until the APESP card image, the 1953 Belém marriage record or a 1920 Oradea birth entry is read."
new_end = (
    "The identification rests on indices, a secondary genealogy, family memory and now the Oradea registers read in 2026. Fredi's birth on 31 March 1920 falls in Oradea civil birth book BH-F-00032-01509-00062 (1919–1920), which is catalogued but not digitised; no index entry for Alfred or Alfréd exists. "
    "Those registers make it probable that his parents were Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and Hani Berger (probably the Janka/Johanna of the family testimony and the 1961 Rio card), married at Oradea on 29 March 1914. "
    "Hani = Janka is not directly proved, no record yet names Fredi as their son, and the 1920 entry remains to be read."
)
for i, p in enumerate(c4['paragraphs']):
    if old_end in p:
        c4['paragraphs'][i] = p.replace(old_end, new_end)
        break
else:
    if new_end not in '\n'.join(c4['paragraphs']):
        raise SystemExit('chapter 4 Fredi ending not found')
append_source_line(c4, ' Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Magdolna birth entry 431 (X162), death index rows (X163), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.')
c4['personIds'] = sorted(set(c4.get('personIds', []) + ['J_Magdolna', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann']))
c4['sourceIds'] = sorted(set(c4.get('sourceIds', []) + [f'X{i}' for i in range(160, 168)]))

# ---------------------------------------------------------------------------
# Chapter 7
# ---------------------------------------------------------------------------
c7 = ch['ch7']
c7_new_oradea = (
    "**Oradea.** The city was Hungarian when Magda Schönberger was born there in 1916, Romanian between the wars, Hungarian again from 1940, occupied by Germany in 1944, and Romanian since 1945. "
    "Its civil registers now name her probable family in detail: on 29 March 1914 Schönberger Jenő, a shop assistant born on 18 May 1891 to Sámuel Schönberger and Johanna Bleier, married Berger Hani, a seamstress born in 1890 to Salamon Berger and Regina Leitmann (entry 141). "
    "Their daughter Magdolna was born on 2 September 1916 at Templomtér 13 (entry 431) and indexed as dying on 26 November 1916; their daughter Gabriella was born on 18 April 1918 at Szacsvay u. 10 (entry 385). "
    "Jenő is recorded at Yad Vashem as deported in 1944 and dying at Wille on 9 February 1945; the registers call his wife Hani, the family testimony calls her Janka, and Madeleine's 1961 Rio card says Johanna — probably one woman, but the equation is unproved. "
    "Madeleine's own 2 October 1916 birth entry has not been found, and the 1920 register that would name Fredi's parents is catalogued but not digitised. She left after the war, kept her Hungarian self-description in Seattle, and went back for a visit in 1985. The city is still called Oradea, and it is still called Nagyvárad."
)
replace_para_starting(c7, '**Oradea.**', c7_new_oradea)
append_source_line(c7, ' Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Magdolna birth entry 431 (X162), death index rows (X163), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.')
c7['personIds'] = sorted(set(c7.get('personIds', []) + ['J_Magdolna', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann']))
c7['sourceIds'] = sorted(set(c7.get('sourceIds', []) + [f'X{i}' for i in range(160, 168)]))

# ---------------------------------------------------------------------------
# Chapter 8
# ---------------------------------------------------------------------------
c8 = ch['ch8']
p1 = c8['paragraphs'][1]
marker = 'The 2026 Fredi follow-up rests on a different kind of evidence:'
if marker in p1:
    head = p1.split(marker)[0].rstrip()
    new_tail = (
        "The 2026 Fredi follow-up began with official state-archive indices, a Swedish family-tree page, periodical OCR and search snippets; the Europe pass-2 follow-up then downloaded and read three Oradea register images. "
        "The 1914 marriage entry 141, the 1916 Magdolna birth entry 431 and the 1918 Gabriella birth entry 385 all name the same couple: Schönberger Jenő, born 18 May 1891 to Sámuel Schönberger and Johanna Bleier, a shop assistant, and Berger Hani, born 1890 to Salamon Berger and Regina Leitmann. "
        "The index row for the 1914 marriage had shown only the groom’s name and had suggested this might be “our Jenő’s” marriage to Janka; reading the image corrected that inference, and the 1916 and 1918 entries name Hani (not Janka) as the mother. The earlier separation of a second, b. 1891 Jenő with wife Hanni née Berger from Madeleine’s father is therefore no longer supported: he is probably Madeleine’s and Fredi’s father if Hani is the Janka/Johanna of the testimony and the 1961 Rio card, but that equation is probable, not proved. "
        "Other things remain index-only or unread: the APESP Delegacia index (X132) and the Rio de Janeiro immigration-card index (X147) for Alfred Schonberger; the 1920 Oradea birth register BH-F-00032-01509-00062, catalogued but not digitised and absent from the online index; Madeleine’s own birth entry for 2 October 1916, which has not been found (the only 1916 Magdolna entry is the infant born 2 September 1916 to Jenő and Hani, with an indexed death on 26 November 1916 whose image is unread); and the death-index image for Samuel Schönberger (30 October 1916). "
        "The Geni/MyHeritage tree naming Klara Koller and Emeric was read only in snippets, and Yad Vashem 17492892 is researcher-submitted testimony that Jenő died at Wille on 9 February 1945. The indices prove what they record; the read register images establish the 1914 marriage and the 1916 and 1918 births, while Hani = Janka, Madeleine’s own birth, and Fredi’s parentage remain to be proved."
    )
    c8['paragraphs'][1] = head + ' ' + new_tail
elif 'The 1914 marriage entry 141' not in p1:
    raise SystemExit('chapter 8 method marker not found')

q = c8['paragraphs'][3]
old_q6 = "- Klara Koller née Schönberger and Emeric Schönberger are named only in a user-generated Geni/MyHeritage family tree; are they the “Schönberger Imre” and “Schönberger Ella” of the Oradea Yizkor list? No record yet names their parents."
old_q7 = "- Will the APESP R.E. card image for Alfred Schonberger (id 3273460), the 1953 Belém marriage record, or the 1920 Oradea birth entry name Jenő and Janka as his parents and prove Fredi = Alfredo? And when and where did Fredi die, and where is he buried? His three living children (born 1956–1959) are not named in this archive."
new_q = (
    "- Is Hani/Hanni Berger of the Oradea civil registers (b. c. 1890, daughter of Salamon Berger and Regina Leitmann) the same woman as the Janka of Gabriella's Page of Testimony and the Yizkor list and the Johanna of Madeleine's 1961 Rio card? If so, Jenő Schönberger b. 18 May 1891 is Madeleine's and Fredi's father.\n"
    "- Where is Madeleine's own birth record for the family date 2 October 1916? The only 1916 Magdolna in the online Oradea registers is Jenő and Hani's daughter born 2 September 1916 (entry 431), with an indexed death on 26 November 1916 whose image is unread; no second Magdolna/Madeleine entry was found.\n"
    "- Will the 1920 Oradea birth register BH-F-00032-01509-00062 (catalogued, not digitised) or the 1916–1921 index 00098 name Alfred/Alfréd as son of Jenő and Hani/Janka? Does the 1920 entry, the APESP card image (id 3273460) or the 1953 Belém marriage record prove Fredi = Alfredo? And when and where did Fredi die, and where is he buried? His three living children (born 1956–1959) are not named in this archive.\n"
    "- Klara Koller née Schönberger and Emeric Schönberger are named only in the Geni/MyHeritage tree; are they the Yizkor “Schönberger Imre” and “Schönberger Ella”? A “Schonberger Klara” birth index row of 6 January 1915 exists (parents unread) and may be the tree's Klara; the 1912 Karolina, 1917 Pal and 1917 Fridolin rows are unassigned, and Pal cannot be Hani's child. No record names Imre or Ella's parents."
)
if old_q6 in q and old_q7 in q:
    q = q.replace(old_q6 + '\n' + old_q7, new_q)
elif '- Is Hani/Hanni Berger of the Oradea civil registers' not in q:
    raise SystemExit('chapter 8 open questions block not found')
c8['paragraphs'][3] = q

warn = c8['paragraphs'][4]
old_w = "Likewise, there was another Jenő Schönberger in Oradea, married to Hanni née Berger, with a daughter Magda born in 1918; their records are not this family's."
new_w = (
    "The earlier separation of a second Jenő Schönberger (b. 18 May 1891, wife Hani/Hanni née Berger) from Madeleine's father is no longer supported: the Oradea register images read in Europe pass 2 name Jenő b. 1891 (Sámuel Schönberger and Johanna Bleier) and Hani Berger (Salamon Berger and Regina Leitmann) as the couple married in 1914 and as parents of Magdolna (1916) and Gabriella (1918). "
    "This Jenő is probably Madeleine's and Fredi's father if Hani is the Janka/Johanna of the testimony and the 1961 Rio card; the equation is probable, not directly proved. "
    "The 1912 Karolina, 1915 Klara, 1917 Pal and 1917 Fridolin index rows are unassigned; Pal cannot be Hani's child, and none is merged. Other Oradea Schönberger households remain unlinked."
)
if old_w in warn:
    warn = warn.replace(old_w, new_w)
elif 'The earlier separation of a second Jenő Schönberger' not in warn:
    raise SystemExit('chapter 8 warning sentence not found')
warn = warn.replace("the Oradea civil registers for 1916 and 1937, Hungarian Jewish birth registers,", "the non-digitised 1920 Oradea birth register, the 1916 death images, Madeleine's birth record, Hungarian Jewish birth registers,")
c8['paragraphs'][4] = warn
append_source_line(c8, ' Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Magdolna birth entry 431 (X162), death index rows (X163), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166), 1940–1952 transit check (X167); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.')
c8['personIds'] = sorted(set(c8.get('personIds', []) + ['J_Magdolna', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann']))
c8['sourceIds'] = sorted(set(c8.get('sourceIds', []) + [f'X{i}' for i in range(160, 168)]))

# ---------------------------------------------------------------------------
# Global stale-phrase check/fix across all chapters
# ---------------------------------------------------------------------------
stale_terms = ["their records are not this family's", "another Jenő Schönberger in Oradea", "must not be confused with a different Jenő", "two Jenős, two Berger wives"]
for c in data['chapters']:
    blob = '\n'.join(c.get('paragraphs', []))
    for term in stale_terms:
        if term in blob:
            raise SystemExit(f'stale phrase remains in {c["id"]}: {term}')

json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('patched', PATH, 'chapters', len(data['chapters']))
