# -*- coding: utf-8 -*-
"""Update story_chapters.json with the 25 December 2026 Morton/Goldstein and Ahnfeldt findings."""
import json, os

ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
path = os.path.join(ROOT, 'research', 'story_chapters.json')
data = json.load(open(path, encoding='utf-8'))
chs = {c['id']: c for c in data['chapters']}


def replace_para(ch, prefix, new):
    ps = ch['paragraphs']
    for i, p in enumerate(ps):
        if p.startswith(prefix):
            ps[i] = new
            return
    raise SystemExit('NOT FOUND in %s: %r' % (ch['id'], prefix[:60]))


def insert_after(ch, prefix, new):
    ps = ch['paragraphs']
    for i, p in enumerate(ps):
        if p.startswith(prefix):
            ps.insert(i + 1, new)
            return
    raise SystemExit('NOT FOUND in %s: %r' % (ch['id'], prefix[:60]))


def add_unique(lst, items):
    for x in items:
        if x not in lst:
            lst.append(x)

# ---------------------------------------------------------------------------
# Chapter 1 — The Painter from Montana
# ---------------------------------------------------------------------------
ch1 = chs['ch1']
insert_after(ch1, 'Sidney died on 6 June 1974',
    'His mother can now be named more fully. On 24 January 1930 a Clara B. Steinbock died at 1106 Pike Street in Seattle, aged fifty-three years eleven months and seven days. Her death certificate gives her birth in Sweden on 17 February 1876, her father as “Ahnfeldt” and her mother as Anna, both Swedish-born, her husband as Harry C. Steinbock, and forty-seven years in the United States. The surname matches the “Ahnsefeldt” written on Sidney’s certificate, and the given name matches “Clarabell.” Derivative index entries fill in the rest: Clara Ahnfeldt, daughter of Carl Ahnfeldt and Anna Lindquist, married John Hancock in Montana in 1898; their son was Sidney Archibald Hancock; she later married Harry C. Steinbock. The original 1898 marriage record and the 1900 census have not yet been read, so the marriage details remain a lead, but the 1930 death certificate is a primary record for Sidney’s mother’s birth, death, parents and Swedish origin.')
replace_para(ch1, 'The wall sits in two places.',
    'The wall now stands in one fewer place. The Hancocks reach back to John Hancock, born 1862 according to a derivative index, who married Clara Ahnfeldt in Montana in 1898, and to Clara’s Swedish parents, Ahnfeldt and Anna. John’s own parents, birthplace, occupation and death are still unknown; so are the exact Swedish parish, Clara’s arrival, and the original marriage record. The Lipscombes still stop at Charles Lipscombe and Sarah Ann Burgess, named only on Violet’s death certificate. A 1901 household in Mile End, a marriage for Charles and Sarah, and passenger arrivals are the next searches.')
replace_para(ch1, '*Sources & notes:*',
    '*Sources & notes:* Washington State Archives Digital Archives: King County marriage certificates nos. 96226 (1926) and 214502 (1956); death certificates of Sidney A. Hancock (1974), Violet May Hancock (1968) and Clara B. Steinbock (1930); FreeBMD via `research/lipscombe_notes.md`; MyHeritage derivative index snippets for Ahnfeldt, Hancock and Steinbock; `research/hancock2/dossier.md`; `research/hancock2/clara_addendum.md`.')
add_unique(ch1['personIds'], ['H_Clarabell', 'H_John', 'H_Ahnfeldt', 'H_Anna'])
add_unique(ch1['sourceIds'], ['X34', 'X36', 'X38'])

# ---------------------------------------------------------------------------
# Chapter 5 — Toledo, Detroit, Honolulu
# ---------------------------------------------------------------------------
ch5 = chs['ch5']
insert_after(ch5, 'Carl Bernard Morton was born in Detroit on 17 April 1938',
    'His parents were Dr. David G. Morton and Goldie Jakubowitz Morton. The 1950 census — read on the original sheet — finds them at 18317 Sorrento in Detroit, the same address Carl gave Michigan in 1960: David, 42, born in Poland, a physician in a doctor’s office; Goldie, 40, born in Michigan; Carl, 12; Marion, 10; and Hannah, 2. A year earlier a Detroit church dedication booklet had listed “Dr. David G. Morton, M.D.” at 16901 West McNichols among its professional friends.')
insert_after(ch5, 'His parents were Dr. David G. Morton',
    'David’s story begins in Poland. He was born on 15 November 1907 in Częstochowa, the son of Israel Goldsztaejn (Goldstein) and Hannah Jakubowicz (Jacobs). The family’s original surname was Goldstein; David and his brothers Seymour and Morris became Morton, their brother Arthur became Gould, and Jonas, Herman and Carl kept Goldstein. Israel and Hannah had eight children and are buried at Clover Hill Park Cemetery in Birmingham, Michigan; David died in Boca Raton, Florida, on 8 December 1987 and is buried there too.')
insert_after(ch5, 'David’s story begins in Poland.',
    'Goldie was born on 9 March 1910 in Toronto, the daughter of Abraham Jakubowitz and Dora Zyslja Birencholc, Polish Jews who married in 1900. Her siblings were Samuel and Alfred Jacobs, Rose Mankoff, Sarah Davis and Mollie Gelberg. She died on 8 June 1971 in Southfield, Michigan; her gravestone at Clover Hill reads “Beloved wife and mother.” Carl’s sisters were Marian, who died of breast cancer in 1978, and Hannah, who married Bill Martin and is named among his survivors in 2026. Family memory holds that some Goldstein relatives were killed in the Holocaust; no specific victim has yet been matched to the family by name.')
replace_para(ch5, "Carl's parents are not named in his obituary",
    'The 1950 census, the 1949 booklet and the gravestones at Clover Hill answer the question that stood open in the first edition of this book. What remains is the earlier story: how Israel and Hannah left Poland, when David arrived and naturalized, and which Goldstein relatives stayed behind and died in the Holocaust.')
replace_para(ch5, '*Sources & notes:*',
    '*Sources & notes:* 1950 U.S. Census, Detroit ED 85-2505, household 264, at 18317 Sorrento (original sheet read; FamilySearch ark 1:1:6FSR-K82Y); Find a Grave memorials 229410222, 229410052, 233695715, 233695706, 51688133, 51688138 and the eight Goldstein siblings; Monteith Memorial Presbyterian Church, *Dedication* (1949), p. 22; Walker Funeral Homes obituaries for Carl Morton (`walkerfuneralhomes.com/obituaries/carl-morton`) and Sharon Morton (`walkerfuneralhomes.com/obituaries/sharon-morton`); Newcomer Toledo obituary for Michael J. Boyer; University of Michigan Regents Proceedings, June 1960, and *Michiganensian* 1960 (HathiTrust); NPPES NPI registry; `research/morton/dossier.md`; `research/morton/goldstein_addendum.md`.')
add_unique(ch5['personIds'], ['M_David', 'M_Goldie', 'M_Marian', 'M_Hannah', 'M_Israel', 'M_HannahG', 'M_Abraham', 'M_Dora'])
add_unique(ch5['sourceIds'], ['X31', 'X32', 'X33', 'X35', 'X38'])

# ---------------------------------------------------------------------------
# Chapter 7 — Names That Outlast Empires
# ---------------------------------------------------------------------------
ch7 = chs['ch7']
replace_para(ch7, '**Montana.**',
    '**Montana.** John Hancock and Clara Ahnfeldt married here in 1898, a derivative index says, and their son Sidney was born on 19 May 1899. Clara had been born in Sweden in 1876, the daughter of Ahnfeldt and Anna; she later married Harry C. Steinbock and died in Seattle in 1930. John’s own origins, and the town where Sidney was born, remain unknown.')
insert_after(ch7, '**Montana.**',
    '**Częstochowa and Toronto.** Israel Goldsztaejn and Hannah Jakubowicz raised eight children in the Częstochowa area; their son David became Dr. David G. Morton in Detroit. Goldie Jakubowitz was born in Toronto to Abraham and Dora, Polish Jews who had crossed the Atlantic before the First World War. In America the Goldsteins became Mortons and Goulds; in Detroit their son Carl became a doctor like his father.')
replace_para(ch7, '**Detroit, Toledo, Honolulu.**',
    '**Detroit, Toledo, Honolulu.** Eastern Avenue in the South End, the parish school, Calvary Cemetery; 18317 Sorrento in Detroit, where the 1950 census found David, Goldie, Carl, Marian and Hannah; Clover Hill Park Cemetery in Birmingham, where David, Goldie and David’s parents lie; Honolulu, where Carl and Sharon spent forty years; then Toledo again, where both died in 2026. One move was for school, one for medicine, the last for home.')
replace_para(ch7, 'None of the states that ruled Oradea',
    'None of the states that ruled Oradea, Częstochowa, Alsace, the Palatinate, Anjou, New France, or the Northwest Territory exists as it did, and most of the borders drawn around these people have been redrawn. The names carried through: Schönberger and Berger, Justus and Friedenthal, Lipscombe and Burgess, Ahnfeldt and Steinbock, Goldstein and Jakubowitz, Boyer and Nunnold and Marshall and Mackin, Hancock and Morton. Some are on tombstones, some on Yad Vashem’s pages, some on birth registrations, and some on Christmas cards sent this year. The names are still being signed.')
replace_para(ch7, '*Sources & notes:*',
    '*Sources & notes:* Drawn only from facts documented in the preceding chapters: YIVO Encyclopedia, “Oradea” (`encyclopedia.yivo.org/article/1416`); Docomomo US/WEWA, “George R. Justus”; Washington State Senate Resolution 8700; `research/schonberger/dossier.md`; `research/justus/dossier.md`; `research/hancock2/dossier.md`; `research/hancock2/clara_addendum.md`; `research/morton/dossier.md`; `research/morton/goldstein_addendum.md`; `research/boyer/dossier.md`.')
add_unique(ch7['personIds'], ['H_Clarabell', 'M_David', 'M_Goldie', 'M_Israel', 'M_HannahG'])
add_unique(ch7['sourceIds'], ['X31', 'X32', 'X34', 'X38'])

# ---------------------------------------------------------------------------
# Chapter 8 — How We Know
# ---------------------------------------------------------------------------
ch8 = chs['ch8']
replace_para(ch8, 'This book rests on paper and on people',
    'This book rests on paper and on people, and it tries to keep them distinct. The papers include certificates from the Washington State Digital Archives (including the 1930 death certificate of Clara B. Steinbock), the original 1950 census sheet for the David Morton household at 18317 Sorrento, English birth registrations from FreeBMD, the Statutes at Large and the Congressional Record, a state senate resolution, University of Michigan records, a 1949 Detroit church dedication booklet, a Waterloo village directory, a regional architectural biography, funeral-home obituaries, Find a Grave memorials with gravestone photographs, and the family’s MuchLoved memorial. The people include the sons and daughters who filled out Yad Vashem Pages of Testimony, the family members who sat for Quinn Hancock’s 2018 documentary, and Quinn’s own account of the Goldstein surname. No DNA test was used, no living relative was interviewed for this edition beyond the family’s own memories, and nothing here was purchased.')
replace_para(ch8, '- Who was Mr. Krausz',
    'Some open questions, kept visible:\n\n- Who was Mr. Krausz, and when did the marriage to Madeleine begin and end?\n- Who were Madeleine’s other two siblings, besides Gabriella and Fredi?\n- Who were John Hancock’s parents, where was he born, and when did he die? The 1898 marriage to Clara Ahnfeldt rests on a derivative index; the original Montana record has not been read, and Clara’s Swedish parish and parents’ full names are still open.\n- Did Charles Lipscombe and Sarah Ann Burgess marry in England, and when did the family come to Seattle?\n- When did Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz leave Poland, when did David arrive and naturalize, and which of their relatives remained in Poland and were murdered in the Holocaust?\n- What was the exact date and place of David Morton’s marriage to Goldie Jakubowitz, and which birth record resolves Goldie’s Toronto-versus-Michigan birthplace?\n- Is Mary Catherine Marshall a daughter of Christian Marshall and Catherine Mackin? The case is strong but not closed.\n- Who was the father of Henry Nunnold (1841–1896), and how does he connect to the Nunnolds of Hornbach?\n- When did the Justus family land in New York, on what ship, and where was George Justus born and married?')
replace_para(ch8, '*Sources & notes:*',
    '*Sources & notes:* `research/editorial_brief.md`; dossiers and addenda in `research/hancock2/` (including `clara_addendum.md`), `research/hancock/`, `research/schonberger/`, `research/justus/`, `research/morton/` (including `goldstein_addendum.md`), `research/boyer/`, and `research/deep-ancestry/`; `research/lipscombe_notes.md`; `research/docs_manifest.json`; `research/assets_manifest.json`.')
add_unique(ch8['personIds'], ['H_Clarabell', 'M_David', 'M_Israel'])
add_unique(ch8['sourceIds'], ['X31', 'X32', 'X34', 'X38'])

# also mention the family testimony on the cover? handled in fd_build cover
json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# refresh Markdown research copy from the JSON so it does not go stale
out = ['# The Hancocks & Mortons — Story Draft (updated 25 December 2026)', '']
for c in data['chapters']:
    out.append('## %s. %s' % (c.get('number'), c.get('title')))
    if c.get('subtitle'):
        out.append('*%s*' % c['subtitle'])
    out.append('')
    for p in c.get('paragraphs', []):
        out.append(p)
        out.append('')
open(os.path.join(ROOT, 'research', 'story_draft.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('updated story_chapters.json and story_draft.md')
