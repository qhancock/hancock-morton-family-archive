# -*- coding: utf-8 -*-
"""25 December 2026 addendum: Morton/Goldstein and Ahnfeldt/Steinbock discoveries.

Imported by fd_build.py after fd_core / fd_people so these additions share the
same people, sources, places, events and artifacts objects.
"""
from fd_core import people, sources, source_ids
from fd_core import add_person
from fd_people import add_spouse
from fd_places_events import places, events
from fd_artifacts import artifacts

# ---------------------------------------------------------------------------
# 1. New sources X31–X38
# ---------------------------------------------------------------------------
extra_sources = [
    {'id': 'X31', 'shortTitle': '1950 U.S. Census — David Morton household, Detroit',
     'title': 'United States Census, 1950 — David Morton household, 18317 Sorrento, Detroit (ED 85-2505, household 264)',
     'publisher': 'National Archives / FamilySearch (original sheet and index)', 'date': '1950-04-10',
     'url': 'https://www.familysearch.org/ark:/61903/1:1:6FSR-K82Y', 'type': 'census record', 'reliability': 'primary census sheet reviewed; FamilySearch index',
     'accessed': '2026-12-25',
     'quote': 'Lines 5–9: David Morton, head, 42, married, Poland, physician (doctor’s office), 48 hours; Goldie Morton, wife, 40, Michigan; Carl Morton, son, 12, Michigan; Marion Morton, daughter, 10, Michigan; Hannah Morton, daughter, 2, Michigan. House 18317; ED 85-2505.'},
    {'id': 'X32', 'shortTitle': 'Find a Grave — Dr David G. Morton and Goldie Jakubowitz Morton',
     'title': 'Find a Grave memorials 229410222 (Dr David G. Morton, 1907–1987) and 229410052 (Goldie Jakubowitz Morton, 1910–1971), with gravestone photographs',
     'publisher': 'Find a Grave', 'date': 'accessed 2026-12-25',
     'url': 'https://www.findagrave.com/memorial/229410222/david_g-morton', 'type': 'cemetery memorial', 'reliability': 'user-contributed memorial with gravestone photographs; secondary',
     'accessed': '2026-12-25',
     'quote': 'Dr David G. Morton, b. 15 Nov 1907 Częstochowa, Poland, d. 8 Dec 1987 Boca Raton, Florida; buried Clover Hill Park Cemetery, Birmingham, Michigan; father Israel Goldsztaejn; mother Hannah Jakubowicz; spouse Goldie Jakubowitz Morton. Goldie: b. 9 Mar 1910 Toronto, d. 8 Jun 1971 Southfield, Michigan; parents Abraham Jakubowitz and Dora Zyslja Birencholc Jakubowitz.'},
    {'id': 'X33', 'shortTitle': 'Find a Grave — Israel & Hannah Goldstein and Abraham & Dora Jakubowitz',
     'title': 'Find a Grave memorials 233695715, 233695706, 51688133 and 51688138 (parents and grandparents of Carl Bernard Morton)',
     'publisher': 'Find a Grave', 'date': 'accessed 2026-12-25',
     'url': 'https://www.findagrave.com/memorial/233695715/israel-goldstein', 'type': 'cemetery memorial', 'reliability': 'user-contributed memorials with gravestone photos and Hebrew inscriptions; secondary',
     'accessed': '2026-12-25',
     'quote': 'Israel Goldstein (Goldsztaejn), b. 10 Sep 1873 Piotrków Trybunalski, d. 14 Sep 1943 Detroit; Hannah Jacobs Goldstein, b. 10 Jul 1883 Kraszewice, d. 19 May 1940 Detroit, m. 1901, eight children. Abraham Jakubowitz, b. 15 Nov 1878 Niedośpielin, d. 22 Aug 1948 Detroit, son of Mordechai David; Dora Zyslja Birencholc, b. 29 May 1876 Szczekociny, d. 12 Aug 1964 Detroit, daughter of Yisrael Baruch, m. 1900.'},
    {'id': 'X34', 'shortTitle': 'Washington death certificate — Clara B. Steinbock, 1930',
     'title': 'Certificate of Death — Clara B. Steinbock, Seattle, 24 January 1930 (Washington State Archives)',
     'publisher': 'Washington State Archives, Digital Archives', 'date': '1930-01-24',
     'url': 'https://digitalarchives.wa.gov/Record/View/717F022A28AB3A90F750EE1682D426D5', 'type': 'civil record', 'reliability': 'primary',
     'accessed': '2026-12-25',
     'quote': 'Clara B. Steinbock, died 24 January 1930, 1106 Pike St., Seattle, age 53; born 17 February 1876, Sweden; husband Harry C. Steinbock; father “— Ahnfeldt,” born Sweden; mother “Anna —,” born Sweden; in U.S. 47 years; buried Washelli 26 January 1930.'},
    {'id': 'X35', 'shortTitle': 'Monteith Memorial Presbyterian Church dedication booklet, 1949',
     'title': 'Dedication, January 8–16, 1949, Monteith Memorial Presbyterian Church, Seven Mile Road at Greenview, Detroit, Michigan',
     'publisher': 'Monteith Memorial Presbyterian Church / HathiTrust (Google-digitized)', 'date': '1949',
     'url': 'https://babel.hathitrust.org/cgi/pt?id=mdp.39015071481066', 'type': 'printed directory', 'reliability': 'contemporary printed booklet',
     'accessed': '2026-12-25',
     'quote': 'Page 22, Professional Friends: “DR. DAVID G. MORTON, M.D. / 16901 West McNichols.”'},
    {'id': 'X36', 'shortTitle': 'MyHeritage index snippets — Ahnfeldt, Hancock and Steinbock',
     'title': 'MyHeritage name-index pages for Carl Ahnfeldt, Harry Steinbock and Clara Steinbock (search-engine snippets only; pages blocked by an anti-bot challenge)',
     'publisher': 'MyHeritage', 'date': 'accessed 2026-12-25',
     'url': 'https://www.myheritage.com/names/harry_steinbock', 'type': 'derivative index', 'reliability': 'derivative; snippets only, not directly viewed',
     'accessed': '2026-12-25',
     'quote': 'John Hancock (b. 1862) married Clara Ahnfeldt in 1898 in Montana; they had one son, Sidney Archibald Hancock. Clara Ahnfeldt, b. 1876, daughter of Carl Ahnfeldt and Anna Lindquist, later wife of Harry Clark Steinbock (b. c. 1880/81).'},
    {'id': 'X37', 'shortTitle': 'Find a Grave — the eight children of Israel and Hannah Goldstein',
     'title': 'Find a Grave memorials for Jonas Goldstein, Arthur A. Gould, Seymour J. Morton, Herman Goldstein, Rose Sarah Goldstein Jacobs, Carl Goldstein and Morris A. Morton',
     'publisher': 'Find a Grave', 'date': 'accessed 2026-12-25',
     'url': 'https://www.findagrave.com/memorial/229410336/seymour_j-morton', 'type': 'cemetery memorial', 'reliability': 'user-contributed memorials; secondary',
     'accessed': '2026-12-25',
     'quote': 'Jonas Goldstein 1903–1970; Arthur A. Gould 1904–1959; Seymour J. Morton 1906–1987; Dr David G. Morton 1907–1987; Herman Goldstein 1910–1949; Rose Sarah Goldstein Jacobs 1912–2005; Carl Goldstein 1917–1987; Morris A. Morton 1920–2013. All born in the Częstochowa area and buried at Clover Hill Park Cemetery.'},
    {'id': 'X38', 'shortTitle': 'Family testimony of Quinn Hancock, 25 December 2026',
     'title': 'Family memory supplied by Quinn Morton Hancock',
     'publisher': 'Family testimony', 'date': '2026-12-25',
     'url': '', 'type': 'family testimony', 'reliability': 'family memory',
     'accessed': '2026-12-25',
     'quote': '“The original Morton family name was Goldstein and they were Polish Jews; some of them were killed in the Holocaust and they changed it after moving to America to seem less Jewish.”'},
]
for s in extra_sources:
    if s['id'] not in source_ids:
        sources.append(s)
        source_ids.add(s['id'])

# ---------------------------------------------------------------------------
# 2. Ahnfeldt / Clara B. Steinbock
# ---------------------------------------------------------------------------
add_person('H_Ahnfeldt', name='Ahnfeldt (father of Clara)', displayName='Ahnfeldt', given='', surname='Ahnfeldt', sex='M', living=False,
           generation=6, line='hancock', confidence='medium-high',
           birth={'date': '', 'display': 'Sweden', 'place': 'Sweden'}, death={'date': '', 'display': '', 'place': ''},
           birthPlace='Sweden', deathPlace='',
           summary='Swedish-born father of Clara B. Ahnfeldt, named only by surname on her 1930 death certificate.',
           story=['Clara B. Steinbock’s 1930 death certificate names her father as “Ahnfeldt,” born in Sweden, and her mother as Anna, also born in Sweden. A derivative MyHeritage index gives his given name as Carl Ahnfeldt; no primary record for his given name, dates, or parents has been viewed.'],
           facts=[{'label': 'Surname', 'value': 'Ahnfeldt', 'confidence': 'high'}, {'label': 'Born', 'value': 'Sweden', 'confidence': 'high'}, {'label': 'Given name', 'value': 'Carl (derivative index only)', 'confidence': 'medium'}],
           sources=['X34', 'X36'], tags=['hancock', 'ahnfeldt'], notes='Only surname “Ahnfeldt” and Swedish birth are primary (1930 death certificate of daughter Clara).')
add_person('H_Anna', name='Anna Ahnfeldt', displayName='Anna Ahnfeldt', given='Anna', surname='Ahnfeldt', sex='F', living=False,
           generation=6, line='hancock', confidence='medium-high',
           birth={'date': '', 'display': 'Sweden', 'place': 'Sweden'}, death={'date': '', 'display': '', 'place': ''},
           birthPlace='Sweden', deathPlace='',
           summary='Swedish-born mother of Clara B. Ahnfeldt, named as Anna on her daughter’s 1930 death certificate.',
           story=['The 1930 death certificate of Clara B. Steinbock names her mother as Anna, born in Sweden. A derivative MyHeritage index supplies the maiden surname Lindquist (Lindqvist), which has not been confirmed in a primary record.'],
           facts=[{'label': 'Given name', 'value': 'Anna', 'confidence': 'high'}, {'label': 'Born', 'value': 'Sweden', 'confidence': 'high'}, {'label': 'Maiden name', 'value': 'Lindquist (derivative index only)', 'confidence': 'medium'}],
           sources=['X34', 'X36'], tags=['hancock', 'ahnfeldt'], notes='Given name Anna and Swedish birth are primary. Maiden name Lindquist is derivative only.')
add_spouse('H_Ahnfeldt', 'H_Anna', '', 'Sweden (probable)', 'Parents of Clara B. Ahnfeldt')

people['H_Clarabell'].update({
    'name': 'Clara B. Ahnfeldt Steinbock', 'displayName': 'Clara B. (Clarabell) Ahnfeldt', 'given': 'Clara B.', 'surname': 'Ahnfeldt',
    'sex': 'F', 'living': False, 'generation': 5, 'line': 'hancock', 'confidence': 'medium-high',
    'birth': {'date': '1876-02-17', 'display': '17 February 1876', 'place': 'Sweden'},
    'death': {'date': '1930-01-24', 'display': '24 January 1930', 'place': 'Seattle, Washington'},
    'birthPlace': 'Sweden', 'deathPlace': 'Seattle, King County, Washington',
    'summary': 'Swedish-born mother of Sidney A. Hancock; called Clarabell Ahnsefeldt on his death certificate; died in Seattle in 1930 as Clara B. Steinbock.',
    'story': [
        'For years Sidney A. Hancock’s mother was known only by the name handwritten on his 1974 death certificate: “Clarabell Ahnsefeldt.” The spelling is phonetic. A Washington death certificate for Clara B. Steinbock, who died in Seattle on 24 January 1930 at 1106 Pike Street, supplies the likely identification: she was born in Sweden on 17 February 1876, the daughter of Ahnfeldt and Anna, and had been in the United States about forty-seven years.',
        'Derivative MyHeritage index entries identify her as Clara (Clarabelle) Ahnfeldt, daughter of Carl Ahnfeldt and Anna Lindquist, who married John Hancock in Montana in 1898. Their son Sidney Archibald Hancock was born in 1899. She later married Harry C. Steinbock. The original marriage register and census sheets have not yet been viewed; the identification rests on the convergence of names, Swedish origins, parents and son.'
    ],
    'facts': [
        {'label': 'Born', 'value': '17 February 1876 · Sweden', 'confidence': 'high'},
        {'label': 'Died', 'value': '24 January 1930 · Seattle, Washington', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Ahnfeldt and Anna, both born Sweden', 'confidence': 'high'},
        {'label': 'Married', 'value': 'John Hancock · 1898 · Montana (derivative index)', 'confidence': 'medium'},
        {'label': 'Later husband', 'value': 'Harry C. Steinbock (derivative index)', 'confidence': 'medium'},
        {'label': 'Burial', 'value': 'Washelli, Seattle · 26 January 1930', 'confidence': 'high'},
    ],
    'father': 'H_Ahnfeldt', 'mother': 'H_Anna', 'sources': ['X01', 'X34', 'X36'],
    'tags': ['hancock', 'ahnfeldt', 'paternal-great-grandmother'],
    'notes': 'Ahnsefeldt on son Sidney’s 1974 death certificate is phonetic for Ahnfeldt. Given name Carl (father) and maiden name Lindquist (mother) are derivative index only.'
})
people['H_John'].update({
    'name': 'John Hancock', 'displayName': 'John Hancock', 'given': 'John', 'surname': 'Hancock', 'sex': 'M', 'living': False,
    'generation': 5, 'line': 'hancock', 'confidence': 'medium',
    'birth': {'date': '1862', 'display': '1862', 'place': ''}, 'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': '', 'deathPlace': '',
    'summary': 'Father of Sidney A. Hancock, named on Sidney’s 1974 death certificate. A derivative index gives his birth year as 1862 and a 1898 Montana marriage to Clara Ahnfeldt; his origins and death remain unknown.',
    'story': [
        'John Hancock is named as the father of Sidney A. Hancock on Sidney’s 1974 death certificate. Nothing else about him has yet been proved from a primary record: no birth, census, death, or burial record has been tied to him in this archive.',
        'Derivative MyHeritage index entries give his birth year as 1862 and state that he married Clara Ahnfeldt in Montana in 1898; their son Sidney Archibald Hancock was born in 1899. No county marriage register, 1900 census sheet, or death record for John has yet been viewed.'
    ],
    'facts': [
        {'label': 'Known from', 'value': 'Son’s 1974 death certificate', 'confidence': 'high'},
        {'label': 'Born', 'value': '1862 (derivative index only)', 'confidence': 'medium'},
        {'label': 'Married', 'value': 'Clara Ahnfeldt · 1898 · Montana (derivative index)', 'confidence': 'medium'},
    ],
    'sources': ['X01', 'X36'], 'tags': ['hancock', 'open'],
    'notes': 'Open: parents, birthplace, occupation, death, burial. Birth year 1862 and 1898 marriage are derivative index leads only.'
})
people['H_Sidney'].update({
    'facts': [
        {'label': 'Born', 'value': '19 May 1899 · Montana', 'confidence': 'high'},
        {'label': 'Died', 'value': '6 June 1974 · Seattle, Washington', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Retired painter, construction', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'John Hancock and Clara Ahnfeldt (later Clara B. Steinbock)', 'confidence': 'medium-high'},
        {'label': 'Middle name', 'value': 'Archibald (derivative index; primary records give “A.”)', 'confidence': 'medium'},
    ],
    'story': [
        'Sidney A. Hancock was born on 19 May 1899 in Montana, the son of John Hancock and Clarabell Ahnsefeldt as recorded on his death certificate. His mother was Clara Ahnfeldt, later Clara B. Steinbock, a Swedish immigrant who died in Seattle in 1930. He worked as a painter in construction and lived much of his life at 107 NW 83rd Street in Seattle.',
        'On 6 June 1926 he married Violet M. Lipscombe at her home at 9642 18th Avenue SW, Seattle. He died on 6 June 1974 — their forty-eighth wedding anniversary — at University Hospital. The informant was R. S. Hancock of 616 NW 81st Street.'
    ],
    'sources': ['X01', 'X03', 'X34', 'X36'],
    'notes': 'Death certificate gives parents John Hancock and Clarabell Ahnsefeldt. “Archibald” comes from a derivative MyHeritage index; no primary record yet read expands the A.'
})
people['H_Robert'].update({'sources': ['X01', 'X02', 'X03', 'X04']})

# ---------------------------------------------------------------------------
# 3. Morton / Goldstein / Jakubowitz
# ---------------------------------------------------------------------------
add_person('M_Israel', name='Israel Goldstein', displayName='Israel Goldstein', given='Israel', surname='Goldstein', sex='M', living=False,
           generation=5, line='morton', confidence='medium',
           birth={'date': '1873-09-10', 'display': '10 September 1873', 'place': 'Piotrków Trybunalski, Poland'},
           death={'date': '1943-09-14', 'display': '14 September 1943', 'place': 'Detroit, Michigan'},
           birthPlace='Piotrków Trybunalski, Poland', deathPlace='Detroit, Wayne County, Michigan',
           summary='Polish-Jewish immigrant; born Israel Goldsztaejn in Piotrków Trybunalski; father of eight children, three of whom took the name Morton and one Gould.',
           story=['Israel Goldstein (Goldsztaejn) was born on 10 September 1873 in Piotrków Trybunalski, Poland, and died on 14 September 1943 in Detroit. He married Hannah Jakubowicz in 1901. Their eight children were born in the Częstochowa area; in America three sons took the name Morton, one took Gould, and three kept Goldstein.',
                  'He is buried at Clover Hill Park Cemetery, Birmingham, Michigan. His parents and the date the family left Poland remain unknown.'],
           facts=[{'label': 'Born', 'value': '10 September 1873 · Piotrków Trybunalski, Poland', 'confidence': 'medium'},
                  {'label': 'Died', 'value': '14 September 1943 · Detroit, Michigan', 'confidence': 'medium'},
                  {'label': 'Born name', 'value': 'Israel Goldsztaejn', 'confidence': 'medium'},
                  {'label': 'Wife', 'value': 'Hannah Jakubowicz · married 1901', 'confidence': 'medium'},
                  {'label': 'Children', 'value': 'Eight, born in the Częstochowa area', 'confidence': 'medium'},
                  {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'medium'}],
           sources=['X33', 'X37', 'X38'], tags=['morton', 'goldstein', 'polish-jewish', 'maternal-great-great-grandfather'],
           notes='Find a Grave memorial 233695715. Dates and places are from the memorial; no civil birth, death or marriage record yet viewed.')
add_person('M_HannahG', name='Hannah Jacobs Goldstein', displayName='Hannah Jacobs Goldstein', given='Hannah', surname='Jacobs Goldstein', sex='F', living=False,
           generation=5, line='morton', confidence='medium',
           birth={'date': '1883-07-10', 'display': '10 July 1883', 'place': 'Kraszewice, Poland'},
           death={'date': '1940-05-19', 'display': '19 May 1940', 'place': 'Detroit, Michigan'},
           birthPlace='Kraszewice, Poland', deathPlace='Detroit, Wayne County, Michigan',
           summary='Polish-Jewish immigrant from Kraszewice; wife of Israel Goldstein; mother of eight, including Dr. David G. Morton.',
           story=['Hannah Jakubowicz — recorded on her memorial as Hannah Jacobs Goldstein — was born on 10 July 1883 in Kraszewice, Poland, and died on 19 May 1940 in Detroit. She married Israel Goldstein in 1901 and had eight children: Jonas, Arthur, Seymour, David, Herman, Rose, Carl and Morris.',
                  'She is buried at Clover Hill Park Cemetery, Birmingham, Michigan. Her parents remain unknown.'],
           facts=[{'label': 'Born', 'value': '10 July 1883 · Kraszewice, Poland', 'confidence': 'medium'},
                  {'label': 'Died', 'value': '19 May 1940 · Detroit, Michigan', 'confidence': 'medium'},
                  {'label': 'Husband', 'value': 'Israel Goldstein · married 1901', 'confidence': 'medium'},
                  {'label': 'Children', 'value': 'Eight', 'confidence': 'medium'},
                  {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'medium'}],
           sources=['X33', 'X37', 'X38'], tags=['morton', 'goldstein', 'polish-jewish', 'maternal-great-great-grandmother'],
           notes='Find a Grave memorial 233695706. Maiden name rendered Jakubowicz on her son David’s memorial and Jacobs on hers.')
add_spouse('M_Israel', 'M_HannahG', '1901', '', 'Married 1901 per Find a Grave')

add_person('M_Abraham', name='Abraham Jakubowitz', displayName='Abraham Jakubowitz', given='Abraham', surname='Jakubowitz', sex='M', living=False,
           generation=5, line='morton', confidence='medium',
           birth={'date': '1878-11-15', 'display': '15 November 1878', 'place': 'Niedośpielin, Poland'},
           death={'date': '1948-08-22', 'display': '22 August 1948', 'place': 'Detroit, Michigan'},
           birthPlace='Niedośpielin, Poland', deathPlace='Detroit, Wayne County, Michigan',
           summary='Polish-Jewish immigrant from Niedośpielin; husband of Dora Zyslja Birencholc; father of Goldie Jakubowitz Morton and five other children.',
           story=['Abraham Jakubowitz was born on 15 November 1878 in Niedośpielin, Poland, and died on 22 August 1948 in Detroit. He married Dora Zyslja Birencholc in 1900. Their six children were Samuel and Alfred Jacobs, Rose Mankoff, Goldie Morton, Sarah Davis and Mollie Gelberg; the family lived for a time in Toronto, where Goldie was born in 1910.',
                  'He is buried at Machpelah Cemetery, Ferndale, Michigan. The Hebrew inscription on his grave translates: “Avraham the son of Mordechai David.”'],
           facts=[{'label': 'Born', 'value': '15 November 1878 · Niedośpielin, Poland', 'confidence': 'medium'},
                  {'label': 'Died', 'value': '22 August 1948 · Detroit, Michigan', 'confidence': 'medium'},
                  {'label': 'Hebrew name', 'value': 'Avraham son of Mordechai David', 'confidence': 'medium'},
                  {'label': 'Wife', 'value': 'Dora Zyslja Birencholc · married 1900', 'confidence': 'medium'},
                  {'label': 'Burial', 'value': 'Machpelah Cemetery, Ferndale, Michigan', 'confidence': 'medium'}],
           sources=['X33', 'X38'], tags=['morton', 'jakubowitz', 'polish-jewish', 'maternal-great-great-grandfather'],
           notes='Find a Grave memorial 51688133; Hebrew inscription translated on the memorial. Parents not fully identified (father Mordechai David, surname unknown).')
add_person('M_Dora', name='Dora Zyslja Birencholc Jakubowitz', displayName='Dora Zyslja Birencholc Jakubowitz', given='Dora Zyslja', surname='Birencholc Jakubowitz', sex='F', living=False,
           generation=5, line='morton', confidence='medium',
           birth={'date': '1876-05-29', 'display': '29 May 1876', 'place': 'Szczekociny, Poland'},
           death={'date': '1964-08-12', 'display': '12 August 1964', 'place': 'Detroit, Michigan'},
           birthPlace='Szczekociny, Poland', deathPlace='Detroit, Wayne County, Michigan',
           summary='Polish-Jewish immigrant from Szczekociny; wife of Abraham Jakubowitz; mother of Goldie Jakubowitz Morton and five other children.',
           story=['Dora Zyslja Birencholc was born on 29 May 1876 in Szczekociny, Poland, and died on 12 August 1964 in Detroit. She married Abraham Jakubowitz in 1900 and was the mother of six children, including Goldie, born in Toronto in 1910.',
                  'She is buried at Machpelah Cemetery, Ferndale, Michigan. The Hebrew inscription on her grave translates: “Devorah Zisl the daughter of Yisrael Baruch.”'],
           facts=[{'label': 'Born', 'value': '29 May 1876 · Szczekociny, Poland', 'confidence': 'medium'},
                  {'label': 'Died', 'value': '12 August 1964 · Detroit, Michigan', 'confidence': 'medium'},
                  {'label': 'Hebrew name', 'value': 'Devorah Zisl daughter of Yisrael Baruch', 'confidence': 'medium'},
                  {'label': 'Husband', 'value': 'Abraham Jakubowitz · married 1900', 'confidence': 'medium'},
                  {'label': 'Burial', 'value': 'Machpelah Cemetery, Ferndale, Michigan', 'confidence': 'medium'}],
           sources=['X33', 'X38'], tags=['morton', 'birencholc', 'polish-jewish', 'maternal-great-great-grandmother'],
           notes='Find a Grave memorial 51688138; Hebrew inscription translated on the memorial. Father Yisrael Baruch Birencholc.')
add_spouse('M_Abraham', 'M_Dora', '1900', '', 'Married 1900 per Find a Grave')

add_person('M_David', name='Dr. David G. Morton', displayName='Dr. David G. Morton', given='David G.', surname='Morton', sex='M', living=False,
           generation=4, line='morton', confidence='medium-high',
           birth={'date': '1907-11-15', 'display': '15 November 1907', 'place': 'Częstochowa, Poland'},
           death={'date': '1987-12-08', 'display': '8 December 1987', 'place': 'Boca Raton, Florida'},
           birthPlace='Częstochowa, Poland', deathPlace='Boca Raton, Palm Beach County, Florida',
           summary='Physician; born David G. Goldstein in Częstochowa, Poland; son of Israel and Hannah Goldstein; husband of Goldie Jakubowitz; father of Carl, Marian and Hannah.',
           story=[
               'David G. Morton was born on 15 November 1907 in Częstochowa, Poland, the son of Israel Goldsztaejn (Goldstein) and Hannah Jakubowicz (Jacobs). The 1950 census records him at 18317 Sorrento in Detroit, aged 42, born in Poland, a physician working forty-eight hours a week in a doctor’s office. He was a citizen by then. In 1949 a Detroit church dedication booklet listed “Dr. David G. Morton, M.D.” at 16901 West McNichols among its professional friends.',
               'He married Goldie Jakubowitz, and they had three children: Carl, Marian and Hannah. The family’s original surname was Goldstein; David and his brothers Seymour and Morris took the name Morton, their brother Arthur took Gould, and Jonas, Herman and Carl kept Goldstein. David died on 8 December 1987 in Boca Raton, Florida, and is buried at Clover Hill Park Cemetery, Birmingham, Michigan, under a stone reading “David G. Morton M.D., Nov. 15 1907 – Dec. 8 1987.”'
           ],
           facts=[{'label': 'Born', 'value': '15 November 1907 · Częstochowa, Poland', 'confidence': 'medium-high'},
                  {'label': 'Died', 'value': '8 December 1987 · Boca Raton, Florida', 'confidence': 'medium-high'},
                  {'label': 'Occupation', 'value': 'Physician (Detroit)', 'confidence': 'high'},
                  {'label': 'Parents', 'value': 'Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz (Jacobs)', 'confidence': 'medium'},
                  {'label': 'Wife', 'value': 'Goldie Jakubowitz Morton', 'confidence': 'medium-high'},
                  {'label': 'Original surname', 'value': 'Goldstein (Goldsztaejn)', 'confidence': 'medium-high'},
                  {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'medium-high'}],
           father='M_Israel', mother='M_HannahG', sources=['X31', 'X32', 'X33', 'X35', 'X37', 'X38'],
           tags=['morton', 'goldstein', 'physician', 'maternal-great-grandfather'],
           notes='1950 census (image read) gives age 42, Poland, physician, wife Goldie, children Carl, Marion, Hannah. Birth/death dates and parents from Find a Grave 229410222 with gravestone photo. Original surname Goldstein confirmed by family testimony and the memorials of his parents and siblings.')
add_person('M_Goldie', name='Goldie Jakubowitz Morton', displayName='Goldie Jakubowitz Morton', given='Goldie', surname='Jakubowitz Morton', sex='F', living=False,
           generation=4, line='morton', confidence='medium-high',
           birth={'date': '1910-03-09', 'display': '9 March 1910', 'place': 'Toronto, Ontario, Canada'},
           death={'date': '1971-06-08', 'display': '8 June 1971', 'place': 'Southfield, Michigan'},
           birthPlace='Toronto, Ontario, Canada', deathPlace='Southfield, Oakland County, Michigan',
           summary='Toronto-born daughter of Polish-Jewish immigrants Abraham Jakubowitz and Dora Birencholc; wife of Dr. David G. Morton; mother of Carl, Marian and Hannah; grandmother of Goldie Melissa Morton.',
           story=[
               'Goldie Jakubowitz was born on 9 March 1910 in Toronto, Ontario, the daughter of Abraham Jakubowitz and Dora Zyslja Birencholc, Polish Jews who married in 1900. Her siblings were Samuel and Alfred Jacobs, Rose Mankoff, Sarah Davis and Mollie Gelberg.',
               'She married Dr. David G. Morton and raised their children Carl, Marian and Hannah in Detroit. The 1950 census gives her age as 40 and her birthplace as Michigan, while her gravestone and memorial give Toronto; the discrepancy is noted. She died on 8 June 1971 in Southfield, Michigan, and is buried at Clover Hill Park Cemetery under the inscription “Beloved wife and mother — Goldie Morton, March 9, 1910 – June 8, 1971.”'
           ],
           facts=[{'label': 'Born', 'value': '9 March 1910 · Toronto, Ontario', 'confidence': 'medium-high'},
                  {'label': 'Died', 'value': '8 June 1971 · Southfield, Michigan', 'confidence': 'medium-high'},
                  {'label': 'Parents', 'value': 'Abraham Jakubowitz and Dora Zyslja Birencholc', 'confidence': 'medium'},
                  {'label': 'Husband', 'value': 'Dr. David G. Morton', 'confidence': 'medium-high'},
                  {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'medium-high'}],
           father='M_Abraham', mother='M_Dora', sources=['X31', 'X32', 'X33', 'X38'],
           tags=['morton', 'jakubowitz', 'maternal-great-grandmother'],
           notes='1950 census says birthplace Michigan; Find a Grave and gravestone give Toronto, 9 Mar 1910. Accepted Toronto with discrepancy noted.')
add_spouse('M_David', 'M_Goldie', '', '', 'Married; exact date and place not yet found')

add_person('M_Marian', name='Marian E. Morton', displayName='Marian Morton', given='Marian E.', surname='Morton', sex='F', living=False,
           generation=3, line='morton', confidence='medium-high',
           birth={'date': '', 'display': 'c. 1939–1940', 'place': 'Michigan'}, death={'date': '1978', 'display': '1978', 'place': ''},
           birthPlace='Michigan', deathPlace='',
           summary='Daughter of Dr. David G. Morton and Goldie Jakubowitz Morton; ten years old in the 1950 census; died of breast cancer in 1978.',
           story=['Marian — recorded as “Marion” by the 1950 census enumerator — was the second child of Dr. David G. Morton and Goldie Jakubowitz Morton and was ten years old in April 1950. A “Marian E. Morton” appears in the 1960 Michiganensian at the University of Michigan, almost certainly her.',
                  'She died of breast cancer in 1978, as her brother Carl’s 2026 obituary records. Her married name, if any, has not been found.'],
           facts=[{'label': 'Born', 'value': 'c. 1939–1940 · Michigan (age 10 in 1950 census)', 'confidence': 'medium-high'},
                  {'label': 'Died', 'value': '1978 · breast cancer', 'confidence': 'medium-high'},
                  {'label': 'Parents', 'value': 'Dr. David G. Morton and Goldie Jakubowitz Morton', 'confidence': 'high'}],
           father='M_David', mother='M_Goldie', sources=['X31', 'X18'], tags=['morton'], notes='1950 census lists “Marion,” age 10; family obituary spells “Marian.” A Marian E. Morton is indexed in the 1960 Michiganensian (probable, not proved).')
add_person('M_Hannah', name='Hannah Morton', displayName='Hannah Morton', given='Hannah', surname='Morton', sex='F', living=True,
           generation=3, line='morton', confidence='medium-high',
           birth={'date': '', 'display': 'c. 1947–1948', 'place': 'Michigan'}, death={'date': '', 'display': '', 'place': ''},
           birthPlace='Michigan', deathPlace='',
           summary='Youngest daughter of Dr. David G. Morton and Goldie Jakubowitz Morton; married Bill Martin; living as of September 2026.',
           story=['Hannah was two years old at the 1950 census, the youngest daughter of Dr. David G. Morton and Goldie Jakubowitz Morton. She married Bill Martin and is named among her brother Carl’s survivors in September 2026. Details of her life are withheld because she is living.'],
           facts=[{'label': 'Born', 'value': 'c. 1947–1948 · Michigan (age 2 in 1950 census)', 'confidence': 'medium-high'},
                  {'label': 'Married', 'value': 'Bill Martin', 'confidence': 'medium-high'}],
           father='M_David', mother='M_Goldie', sources=['X31', 'X18'], tags=['morton', 'living'], notes='Living person: only public obituary facts and 1950 census age recorded.')

# David's seven siblings
sibling_data = [
    ('M_Jonas', 'Jonas Goldstein', 'Jonas', 'Goldstein', 'M', '1903-02-27', '27 February 1903', 'Częstochowa, Poland', '1970-09-18', '18 September 1970', '', 'Eldest of the eight Goldstein children; kept the Goldstein name; his daughter was Mildred Brown (1926–2005).', 'Find a Grave 233696037; Section-17 Lot-136 Space-2.'),
    ('M_Arthur', 'Arthur A. Gould', 'Arthur A.', 'Gould', 'M', '1904', '1904', '', '1959-12-02', '2 December 1959', '', 'One of the Goldstein brothers who took a new surname, Gould; buried at Clover Hill Park Cemetery, Section-17 Lot-137 Space-2.', 'Find a Grave 239897423.'),
    ('M_Seymour', 'Seymour J. Morton', 'Seymour J.', 'Morton', 'M', '1906-01-25', '25 January 1906', 'Częstochowa, Poland', '1987-06-23', '23 June 1987', 'Royal Oak, Michigan', 'Brother who took the name Morton; married Pearl F. Finer (1910–1991); their son was Dr. Lawrence Saul Morton (1935–2021).', 'Find a Grave 229410336; Section-17 Lot-137 Space-7.'),
    ('M_Herman', 'Herman Goldstein', 'Herman', 'Goldstein', 'M', '1910-03-28', '28 March 1910', 'Częstochowa, Poland', '1949-11-13', '13 November 1949', 'Detroit, Michigan', 'Kept the Goldstein name; married Betty Lehrman Creger in 1934; their son was David M. Goldstein (1935–2004). Died in Detroit in 1949, aged 39.', 'Find a Grave 233695725; Section-17 Lot-137 Space-5.'),
    ('M_Rose', 'Rose Sarah Goldstein Jacobs', 'Rose Sarah', 'Goldstein Jacobs', 'F', '1912-02-23', '23 February 1912', 'Częstochowa, Poland', '2005-04-20', '20 April 2005', 'Southfield, Michigan', 'Married Harry B. Jacobs (1904–2001); mother of David, Norman, Howard, Hannah and Stuart; sister of Morris.', 'Find a Grave 10825619.'),
    ('M_CarlG', 'Carl Goldstein', 'Carl', 'Goldstein', 'M', '1917', '1917', 'Częstochowa, Poland', '1987-04-14', '14 April 1987', '', 'Kept the Goldstein name; married Harriette Levy in 1941; buried at Clover Hill Park Cemetery, Section-17 Lot-138 Space-3.', 'Find a Grave 233656834.'),
    ('M_Morris', 'Morris A. Morton', 'Morris A.', 'Morton', 'M', '1920-07-16', '16 July 1920', 'Częstochowa, Poland', '2013-06-27', '27 June 2013', 'Oakland County, Michigan', 'Youngest of the eight; took the name Morton; married Kalmayne Rottenberg in 1943; obituary names children Dr. Allan Morton, Helaine Zack and Dr. Bonnie Benefield.', 'Find a Grave 229409550; Section-17 Lot-138 Space-8.'),
]
for pid, name, given, surname, sex, bdate, bdisp, bplace, ddate, ddisp, dplace, summary, note in sibling_data:
    add_person(pid, name=name, displayName=name, given=given, surname=surname, sex=sex, living=False, generation=4, line='morton', confidence='medium',
               birth={'date': bdate, 'display': bdisp, 'place': bplace}, death={'date': ddate, 'display': ddisp, 'place': dplace},
               birthPlace=bplace, deathPlace=dplace, summary=summary,
               story=[summary + ' He/she was a child of Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz (Jacobs) of Częstochowa, and a sibling of Dr. David G. Morton.' if sex == 'M' else summary + ' She was a child of Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz (Jacobs) of Częstochowa, and a sibling of Dr. David G. Morton.'],
               facts=[{'label': 'Born', 'value': bdisp + (' · ' + bplace if bplace else ''), 'confidence': 'medium'}, {'label': 'Died', 'value': ddisp + (' · ' + dplace if dplace else ''), 'confidence': 'medium'}, {'label': 'Parents', 'value': 'Israel Goldstein and Hannah Jacobs Goldstein', 'confidence': 'medium'}],
               father='M_Israel', mother='M_HannahG', sources=['X33', 'X37', 'X38'], tags=['morton', 'goldstein', 'polish-jewish'], notes=note)

# Goldie's five siblings
goldie_sibs = [
    ('M_Samuel', 'Samuel Jacobs', 'Samuel', 'Jacobs', 'M', '1902', '1902', '1996', '1996', 'Used the name Jacobs.'),
    ('M_Alfred', 'Alfred Jacobs', 'Alfred', 'Jacobs', 'M', '1904', '1904', '1996', '1996', 'Used the name Jacobs.'),
    ('M_RoseJ', 'Rose Jacobs Jakubowitz Mankoff', 'Rose', 'Jacobs Jakubowitz Mankoff', 'F', '1908', '1908', '1954', '1954', 'Married name Mankoff.'),
    ('M_SarahJ', 'Sarah Jakubowitz Davis', 'Sarah', 'Jakubowitz Davis', 'F', '1911', '1911', '2004', '2004', 'Married name Davis.'),
    ('M_Mollie', 'Mollie Jacobs Gelberg', 'Mollie', 'Jacobs Gelberg', 'F', '1914', '1914', '2002', '2002', 'Used the name Jacobs; married name Gelberg.'),
]
for pid, name, given, surname, sex, by, byd, dy, dyd, note in goldie_sibs:
    add_person(pid, name=name, displayName=name, given=given, surname=surname, sex=sex, living=False, generation=4, line='morton', confidence='medium',
               birth={'date': by, 'display': byd, 'place': ''}, death={'date': dy, 'display': dyd, 'place': ''}, birthPlace='', deathPlace='',
               summary='Brother of Goldie Jakubowitz Morton; child of Abraham Jakubowitz and Dora Zyslja Birencholc.' if sex == 'M' else 'Sister of Goldie Jakubowitz Morton; child of Abraham Jakubowitz and Dora Zyslja Birencholc. ' + note,
               story=['One of the six children of Abraham Jakubowitz and Dora Zyslja Birencholc. ' + note + ' Dates are from the family memorials; further records have not yet been researched.'],
               facts=[{'label': 'Born', 'value': byd, 'confidence': 'medium'}, {'label': 'Died', 'value': dyd, 'confidence': 'medium'}, {'label': 'Parents', 'value': 'Abraham Jakubowitz and Dora Zyslja Birencholc', 'confidence': 'medium'}],
               father='M_Abraham', mother='M_Dora', sources=['X32', 'X33'], tags=['morton', 'jakubowitz'], notes='Find a Grave sibling list on Goldie Jakubowitz Morton memorial 229410052 and Abraham/Dora memorials.')

# Carl's own record now has parents and siblings
people['I004'].update({
    'summary': 'OB-GYN who delivered more than 10,000 babies, co-founded the Pacific In Vitro Fertilization Institute in Honolulu, and raised a family there with Sharon Boyer. Son of Dr. David G. Morton and Goldie Jakubowitz Morton.',
    'story': [
        'Carl Bernard Morton was born on 17 April 1938 in Detroit, Michigan, to Dr. David G. Morton and Goldie Jakubowitz Morton. The 1950 census finds the family at 18317 Sorrento in Detroit — the same address Carl gave the University of Michigan in 1960 — with his sisters Marian and Hannah at home. His father was a physician born in Częstochowa, Poland; the family’s original surname was Goldstein, changed to Morton in America.',
        'Carl earned a bachelor’s degree at the University of Michigan in 1960 and his M.D. at Wayne State University in 1965. After residency and two years in the U.S. Army, he moved to Honolulu in 1972 with his wife Sharon and their infant son Joshua, while expecting their daughter Goldie.',
        'In Honolulu he practiced obstetrics and gynecology for decades, helped found the Pacific In Vitro Fertilization Institute in 1985, served as Chief of Staff at Kapi‘olani Medical Center, and taught at the John A. Burns School of Medicine. He died in Toledo on 7 September 2026, seven months after Sharon.'
    ],
    'facts': [
        {'label': 'Born', 'value': '17 April 1938 · Detroit, Michigan', 'confidence': 'high'},
        {'label': 'Died', 'value': '7 September 2026 · Toledo, Ohio', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Sharon Cecilia Boyer · 1966', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Dr. David G. Morton and Goldie Jakubowitz Morton', 'confidence': 'high'},
        {'label': 'Sisters', 'value': 'Marian Morton (d. 1978) and Hannah Martin', 'confidence': 'medium-high'},
    ],
    'father': 'M_David', 'mother': 'M_Goldie', 'sources': ['X18', 'X19', 'X24', 'X31', 'X32', 'X38'],
    'tags': ['morton', 'goldstein', 'maternal-grandfather'],
    'notes': 'Parents identified from the 1950 census at 18317 Sorrento and Find a Grave memorials 229410222 / 229410052. Father born Częstochowa, Poland; original family surname Goldstein, changed to Morton in America.'
})
people['I001']['story'] = ['This archive was made for Quinn and for the family he belongs to: the Hancocks and Lipscombes of Puget Sound, Montana and England; the Schönbergers and Justuses of Oradea and Seattle; the Goldsteins and Jakubowitzes of Częstochowa, Toronto and Detroit; and the Boyers and Nunnolds of Toledo, Vincennes and French Canada.']
people['I003'].update({
    'story': ['Goldie Melissa Morton was born in Honolulu to Dr. Carl Morton and Sharon Boyer Morton; her father’s mother was Goldie Jakubowitz Morton, whose name she carries. She married Gregory Hancock in June 2003. Her parents had moved from Toledo to Honolulu in 1972, while expecting her; Hawaii became home for more than four decades.'],
    'facts': [{'label': 'Parents', 'value': 'Dr. Carl Morton and Sharon Boyer Morton', 'confidence': 'high'}, {'label': 'Paternal grandparents', 'value': 'Dr. David G. Morton and Goldie Jakubowitz Morton', 'confidence': 'high'}, {'label': 'Married', 'value': 'Gregory Hancock · June 2003', 'confidence': 'high'}],
    'sources': ['X18', 'X19', 'X07', 'X32']
})

# ---------------------------------------------------------------------------
# 4. New places and updates to existing places
# ---------------------------------------------------------------------------
places.extend([
    {'id': 'czestochowa', 'name': 'Częstochowa', 'modernName': 'Częstochowa, Silesian Voivodeship, Poland', 'lat': 50.8118, 'lng': 19.1203,
     'dates': '1903–1920', 'summary': 'Polish-Jewish hometown of Dr. David G. Morton (born Goldstein) and his seven siblings.',
     'history': 'Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz raised eight children in the Częstochowa area before the family emigrated to Detroit. Three sons became Morton, one became Gould, and three kept the Goldstein name.',
     'personIds': ['M_David', 'M_Israel', 'M_HannahG', 'M_Jonas', 'M_Arthur', 'M_Seymour', 'M_Herman', 'M_Rose', 'M_CarlG', 'M_Morris'],
     'eventIds': ['e_david_birth'], 'image': 'assets/photos/david_g_morton_gravestone.jpg'},
    {'id': 'toronto', 'name': 'Toronto', 'modernName': 'Toronto, Ontario, Canada', 'lat': 43.6532, 'lng': -79.3832,
     'dates': '1910', 'summary': 'Birthplace of Goldie Jakubowitz Morton, daughter of Polish-Jewish immigrants Abraham and Dora Jakubowitz.',
     'history': 'The Jakubowitz family lived for a time in Toronto, where Goldie was born on 9 March 1910. By 1950 she was married to Dr. David G. Morton and living in Detroit.',
     'personIds': ['M_Goldie', 'M_Abraham', 'M_Dora'], 'eventIds': ['e_goldie_jakubowitz_birth'], 'image': ''},
])
place_by_id = {p['id']: p for p in places}
place_by_id['detroit'].update({
    'dates': '1901–1987',
    'summary': 'Home of the Goldstein/Jakubowitz families, birthplace of Carl Bernard Morton, and the Morton family home at 18317 Sorrento.',
    'history': 'Israel and Hannah Goldstein settled in Detroit, where their son Dr. David G. Morton practiced medicine and married Goldie Jakubowitz. The 1950 census places David, Goldie, Carl, Marian and Hannah at 18317 Sorrento — the same address in Carl’s 1960 University of Michigan entry. David, Goldie, Israel, Hannah and most of their children are buried at Clover Hill Park Cemetery, Birmingham.',
    'personIds': ['I004', 'M_David', 'M_Goldie', 'M_Marian', 'M_Hannah', 'M_Israel', 'M_HannahG', 'M_Jonas', 'M_Arthur', 'M_Seymour', 'M_Herman', 'M_Rose', 'M_CarlG', 'M_Morris', 'M_Abraham', 'M_Dora'],
    'eventIds': ['e_carl_birth', 'e_1940_hannah_goldstein_death', 'e_1943_israel_goldstein_death', 'e_1948_abraham_jakubowitz_death', 'e_1950_morton_census', 'e_goldie_morton_death', 'e_marian_death', 'e_carl_death'],
    'image': 'assets/docs/census_1950_morton_detroit.jpg'
})
place_by_id['seattle'].update({
    'summary': 'The Puget Sound home of the Hancocks and Justuses: Sidney and Violet’s marriage, Clara Ahnfeldt’s death in 1930, Robert and Marta’s marriage, and the Montessori school Madeleine founded.',
    'history': 'Seattle drew Sidney and Violet Hancock after their 1926 wedding and Madeleine and George Justus in 1949. Sidney’s mother, Clara Ahnfeldt (later Clara B. Steinbock), died here in 1930. Their addresses included 2827 30th Ave W and 107 NW 83rd St.',
    'personIds': ['H_Sidney', 'H_Violet', 'H_Robert', 'H_Clarabell', 'J_Marta', 'J_Madeleine', 'J_George', 'I002', 'I001'],
    'eventIds': ['e_1926_wedding', 'e_clara_death', 'e_1949_seattle', 'e_1950_census', 'e_1951_school', 'e_1956_wedding', 'e_greg_birth', 'e_1974_sidney_death'],
})
place_by_id['montana'].update({
    'summary': 'Birthplace of Sidney A. Hancock, recorded on his 1974 death certificate; his parents John Hancock and Clara Ahnfeldt married here in 1898 per a derivative index.',
    'history': 'Sidney’s parents John Hancock and Clara Ahnfeldt were in Montana when he was born in May 1899. A derivative index dates their marriage to 1898 in Montana. The town, John’s origins and his later fate remain unknown.',
})

# ---------------------------------------------------------------------------
# 5. New events
# ---------------------------------------------------------------------------
new_events = [
    {'id': 'e_1898_hancock_marriage', 'year': 1898, 'date': '1898', 'title': 'John Hancock marries Clara Ahnfeldt in Montana',
     'body': 'A derivative MyHeritage index states that John Hancock, born 1862, married Clara Ahnfeldt in 1898 in Montana. Their son Sidney Archibald Hancock was born the next year. The county marriage record has not yet been viewed.',
     'placeId': 'montana', 'personIds': ['H_John', 'H_Clarabell'], 'sourceIds': ['X36'], 'line': 'hancock', 'image': '', 'confidence': 'medium'},
    {'id': 'e_david_birth', 'year': 1907, 'date': '15 November 1907', 'title': 'David G. Morton is born in Częstochowa',
     'body': 'David G. Goldstein — later Dr. David G. Morton — is born in Częstochowa, Poland, to Israel Goldsztaejn (Goldstein) and Hannah Jakubowicz (Jacobs). He becomes a physician in Detroit and changes the family surname to Morton.',
     'placeId': 'czestochowa', 'personIds': ['M_David', 'M_Israel', 'M_HannahG'], 'sourceIds': ['X32', 'X33', 'X38'], 'line': 'morton', 'image': 'assets/photos/david_g_morton_gravestone.jpg', 'confidence': 'medium-high'},
    {'id': 'e_goldie_jakubowitz_birth', 'year': 1910, 'date': '9 March 1910', 'title': 'Goldie Jakubowitz is born in Toronto',
     'body': 'Goldie, daughter of Polish-Jewish immigrants Abraham Jakubowitz and Dora Zyslja Birencholc, is born in Toronto. She later marries Dr. David G. Morton in Detroit; her granddaughter Goldie Melissa Morton carries her name.',
     'placeId': 'toronto', 'personIds': ['M_Goldie', 'M_Abraham', 'M_Dora'], 'sourceIds': ['X32', 'X33'], 'line': 'morton', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_clara_death', 'year': 1930, 'date': '24 January 1930', 'title': 'Clara Ahnfeldt Steinbock dies in Seattle',
     'body': 'Clara B. Steinbock, born Clara Ahnfeldt in Sweden on 17 February 1876, dies at 1106 Pike Street, Seattle, aged 53. Her death certificate names her father Ahnfeldt and mother Anna, and her husband Harry C. Steinbock. She is the mother of Sidney A. Hancock.',
     'placeId': 'seattle', 'personIds': ['H_Clarabell', 'H_Sidney'], 'sourceIds': ['X34', 'X01'], 'line': 'hancock', 'image': 'assets/docs/clara_b_steinbock_death_certificate_1930.png', 'confidence': 'high'},
    {'id': 'e_1940_hannah_goldstein_death', 'year': 1940, 'date': '19 May 1940', 'title': 'Hannah Jacobs Goldstein dies in Detroit',
     'body': 'Hannah Jacobs Goldstein, born Hannah Jakubowicz in Kraszewice, Poland, dies in Detroit aged 56. She was the mother of eight children, including Dr. David G. Morton.',
     'placeId': 'detroit', 'personIds': ['M_HannahG'], 'sourceIds': ['X33'], 'line': 'morton', 'image': '', 'confidence': 'medium'},
    {'id': 'e_1943_israel_goldstein_death', 'year': 1943, 'date': '14 September 1943', 'title': 'Israel Goldstein dies in Detroit',
     'body': 'Israel Goldstein (Goldsztaejn), born in Piotrków Trybunalski in 1873, dies in Detroit aged 70. His children kept Goldstein, took the name Morton, or became Gould.',
     'placeId': 'detroit', 'personIds': ['M_Israel'], 'sourceIds': ['X33'], 'line': 'morton', 'image': '', 'confidence': 'medium'},
    {'id': 'e_1948_abraham_jakubowitz_death', 'year': 1948, 'date': '22 August 1948', 'title': 'Abraham Jakubowitz dies in Detroit',
     'body': 'Abraham Jakubowitz, born in Niedośpielin, Poland, in 1878 and father of Goldie Jakubowitz Morton, dies in Detroit aged 69. He is buried at Machpelah Cemetery, Ferndale.',
     'placeId': 'detroit', 'personIds': ['M_Abraham'], 'sourceIds': ['X33'], 'line': 'morton', 'image': '', 'confidence': 'medium'},
    {'id': 'e_1950_morton_census', 'year': 1950, 'date': '10 April 1950', 'title': 'The Mortons at 18317 Sorrento, Detroit',
     'body': 'The 1950 census records Dr. David Morton, 42, physician, born Poland; Goldie Morton, 40, born Michigan; Carl, 12; Marion, 10; and Hannah, 2, at 18317 Sorrento in Detroit. The same address appears in Carl’s 1960 University of Michigan entry.',
     'placeId': 'detroit', 'personIds': ['M_David', 'M_Goldie', 'I004', 'M_Marian', 'M_Hannah'], 'sourceIds': ['X31'], 'line': 'morton', 'image': 'assets/docs/census_1950_morton_detroit.jpg', 'confidence': 'high'},
    {'id': 'e_goldie_morton_death', 'year': 1971, 'date': '8 June 1971', 'title': 'Goldie Jakubowitz Morton dies in Southfield',
     'body': 'Goldie Jakubowitz Morton, wife of Dr. David G. Morton and mother of Carl, Marian and Hannah, dies in Southfield, Michigan, aged 61. She is buried at Clover Hill Park Cemetery, Birmingham.',
     'placeId': 'detroit', 'personIds': ['M_Goldie'], 'sourceIds': ['X32'], 'line': 'morton', 'image': 'assets/photos/goldie_morton_gravestone.jpg', 'confidence': 'medium-high'},
    {'id': 'e_marian_death', 'year': 1978, 'date': '1978', 'title': 'Marian Morton dies of breast cancer',
     'body': 'Marian Morton, Carl Morton’s sister, dies of breast cancer in 1978. A “Marian E. Morton” appears in the 1960 Michiganensian at the University of Michigan.',
     'placeId': 'detroit', 'personIds': ['M_Marian'], 'sourceIds': ['X18'], 'line': 'morton', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_david_morton_death', 'year': 1987, 'date': '8 December 1987', 'title': 'Dr. David G. Morton dies in Boca Raton',
     'body': 'Dr. David G. Morton, born David Goldstein in Częstochowa, physician in Detroit, dies in Boca Raton, Florida, aged 80. He is buried at Clover Hill Park Cemetery, Birmingham, Michigan.',
     'placeId': '', 'personIds': ['M_David'], 'sourceIds': ['X32'], 'line': 'morton', 'image': 'assets/photos/david_g_morton_gravestone.jpg', 'confidence': 'medium-high'},
]
existing_event_ids = {e['id'] for e in events}
for e in new_events:
    if e['id'] not in existing_event_ids:
        events.append(e)

# enrich Carl's birth event now that parents are known
for e in events:
    if e['id'] == 'e_carl_birth':
        e['title'] = 'Carl Bernard Morton is born in Detroit'
        e['body'] = 'Carl Bernard Morton is born in Detroit on 17 April 1938 to Dr. David G. Morton, a physician born in Częstochowa, Poland, and Goldie Jakubowitz Morton, born in Toronto to Polish-Jewish parents. He will earn degrees at the University of Michigan and Wayne State University and become an obstetrician-gynecologist.'
        e['personIds'] = ['I004', 'M_David', 'M_Goldie']
        e['sourceIds'] = ['X18', 'X31', 'X32']
    if e['id'] == 'e_1949_seattle':
        pass

# ---------------------------------------------------------------------------
# 6. New artifacts
# ---------------------------------------------------------------------------
new_artifacts = [
    {'id': 'a_clara_steinbock_death', 'title': 'Death certificate of Clara B. Steinbock (Clara Ahnfeldt Hancock)', 'date': '24 January 1930', 'place': 'Seattle, Washington', 'kind': 'record',
     'image': 'assets/docs/clara_b_steinbock_death_certificate_1930.png', 'thumb': 'assets/thumbs/clara_b_steinbock_death_certificate_1930.jpg',
     'personIds': ['H_Clarabell', 'H_Sidney'], 'sourceId': 'X34',
     'transcription': 'Clara B. Steinbock; died January 24, 1930, 1106 Pike St., Seattle, King County, Washington; age 53 years 11 months 7 days; born February 17, 1876, Sweden; married; husband Harry C. Steinbock; housewife; in the U.S. 47 years; father “— Ahnfeldt,” born Sweden; mother “Anna —,” born Sweden; informant Harry C. Steinbock, 1106 Pike St.; buried Washelli January 26, 1930.',
     'translation': '', 'language': 'English',
     'context': 'This certificate matches the Swedish-born “Clarabell Ahnsefeldt” named as Sidney A. Hancock’s mother on his 1974 death certificate. It gives her parents’ names (Ahnfeldt and Anna), her birth date and her second husband.',
     'credit': 'Washington State Archives, Digital Archives', 'featured': True},
    {'id': 'a_1950_morton_census', 'title': '1950 census of the David Morton household, 18317 Sorrento, Detroit', 'date': '10 April 1950', 'place': 'Detroit, Michigan', 'kind': 'record',
     'image': 'assets/docs/census_1950_morton_detroit.jpg', 'thumb': 'assets/thumbs/census_1950_morton_detroit.jpg',
     'personIds': ['M_David', 'M_Goldie', 'I004', 'M_Marian', 'M_Hannah'], 'sourceId': 'X31',
     'transcription': 'Michigan, Wayne County, Detroit; ED 85-2505; house 18317; household 264. Line 5: Morton, David, head, white, male, 42, married, born Poland, physician, doctor’s office, 48 hours. Line 6: Morton, Goldie, wife, white, female, 40, married, born Michigan, keeping house. Line 7: Morton, Carl, son, white, male, 12, never married, born Michigan. Line 8: Morton, Marion, daughter, white, female, 10, never married, born Michigan. Line 9: Morton, Hannah, daughter, white, female, 2, never married, born Michigan.',
     'translation': '', 'language': 'English',
     'context': 'The census sheet that identifies Carl Bernard Morton’s parents and two sisters. The family lived at the same Sorrento Street address Carl gave the University of Michigan in 1960.',
     'credit': 'NARA 1950 Census / FamilySearch (image and index)', 'featured': True},
    {'id': 'a_david_morton_gravestone', 'title': 'Gravestone of Dr. David G. Morton', 'date': '1987', 'place': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'kind': 'photograph',
     'image': 'assets/photos/david_g_morton_gravestone.jpg', 'thumb': 'assets/thumbs/david_g_morton_gravestone.jpg',
     'personIds': ['M_David'], 'sourceId': 'X32',
     'transcription': 'DAVID G MORTON M.D. / NOV. 15 1907 / DEC. 8 1987', 'translation': '', 'language': 'English',
     'context': 'The gravestone of Carl Morton’s father, photographed for Find a Grave at Clover Hill Park Cemetery.',
     'credit': 'Find a Grave memorial 229410222; photograph by Love Always Renee', 'featured': False},
    {'id': 'a_goldie_morton_gravestone', 'title': 'Gravestone of Goldie Jakubowitz Morton', 'date': '1971', 'place': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'kind': 'photograph',
     'image': 'assets/photos/goldie_morton_gravestone.jpg', 'thumb': 'assets/thumbs/goldie_morton_gravestone.jpg',
     'personIds': ['M_Goldie'], 'sourceId': 'X32',
     'transcription': 'BELOVED WIFE AND MOTHER / GOLDIE MORTON / MARCH 9, 1910 – JUNE 8, 1971', 'translation': '', 'language': 'English',
     'context': 'The gravestone of Carl Morton’s mother, photographed for Find a Grave at Clover Hill Park Cemetery.',
     'credit': 'Find a Grave memorial 229410052; photograph by Love Always Renee', 'featured': False},
]
existing_artifact_ids = {a['id'] for a in artifacts}
for a in new_artifacts:
    if a['id'] not in existing_artifact_ids:
        artifacts.append(a)

# refresh spouse labels created before Clara's display name was updated
for a, b in (('H_John', 'H_Clarabell'), ('H_Clarabell', 'H_John')):
    for sp in people[a].get('spouses', []):
        if sp.get('id') == b:
            sp['name'] = people[b]['displayName']

