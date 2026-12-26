# -*- coding: utf-8 -*-
"""26 December 2026 strategy pass — integration "C2": Hancock/Lipscombe,
Boyer/Nunnold/Marshall/deep-ancestry, and Morton/Goldstein/Jakubowitz.

Imported by fd_build.py after fd_strat_dec26_c1.py. Applies the findings in:
  research/hancock2/strat_dec26_hancock.md (+ findings json)
  research/boyer/strat_dec26_boyer.md (+ findings json)
  research/morton/strat_dec26_morton.md (+ findings json)

Sources X237–X266 (30 new sources); new people for Harry Clark Steinbock and
the Nunnold / Bickel / Dietrich / Meyer ancestors; updates to the Hancock,
Lipscombe, Nunnold, Marsal/Schantz, Boyer and Morton people, places and
events; 18 new artifacts (crops/scans of evidence plus clearly labelled
typeset plates for text-only OCR/abstract evidence).
"""
from fd_core import people, sources, source_ids
from fd_places_events import places, events
from fd_artifacts import artifacts


def _upd_source(sid, **kw):
    for s in sources:
        if s['id'] == sid:
            s.update(kw)
            return s
    raise SystemExit('source not found: ' + sid)


def _set_event(eid, **kw):
    for e in events:
        if e['id'] == eid:
            e.update(kw)
            return e
    raise SystemExit('event not found: ' + eid)


def _place(pid):
    for p in places:
        if p['id'] == pid:
            return p
    raise SystemExit('place not found: ' + pid)


def _P(pid):
    return people[pid]


def _add_sources(p, *sids):
    p['sources'] = sorted(set(list(p.get('sources', [])) + list(sids)))


def _add_person_sources(p, *sids):
    p['sources'] = sorted(set(list(p.get('sources', [])) + list(sids)))


def _set_fact(p, label, value, confidence='medium-high'):
    facts = p.setdefault('facts', [])
    for f in facts:
        if f.get('label') == label:
            f['value'] = value
            f['confidence'] = confidence
            return
    facts.append({'label': label, 'value': value, 'confidence': confidence})


def _drop_facts(p, *labels):
    p['facts'] = [f for f in p.get('facts', []) if f.get('label') not in labels]


def _replace_text_in_person(p, old, new):
    for k in ('summary', 'notes'):
        if old in (p.get(k) or ''):
            p[k] = p[k].replace(old, new)
    p['story'] = [(s.replace(old, new) if old in s else s) for s in p.get('story', [])]
    for f in p.get('facts', []):
        if old in (f.get('value') or ''):
            f['value'] = f['value'].replace(old, new)


def _alt_names(p, *names):
    cur = list(p.get('altNames', []))
    for n in names:
        if n and n not in cur:
            cur.append(n)
    p['altNames'] = cur


# ===========================================================================
# 1. New sources X237–X266 (30 sources)
# ===========================================================================
c2_sources = [
    {'id': 'X237',
     'shortTitle': 'WWI Draft Registration Card — Sidney Archobold Hancock, 9 September 1918 (image read)',
     'title': 'U.S., World War I Draft Registration Cards, 1917–1918 — Sidney Archobold Hancock, Local Board for Division No. 5, City of Seattle, registered 9 September 1918 (Ancestry collection 6482, record 27103052, image 005245800_04060)',
     'publisher': 'National Archives and Records Administration via Ancestry public preview',
     'date': '9 September 1918; image viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/6482/records/27103052',
     'type': 'draft registration card (original image read)',
     'reliability': 'original primary record, grade A: public preview image inspected. The card is written “Sidney Archobold Hancock” (cursive middle name read Archobold/Archibold; indexed Archobold); the standard form is Archibald. Occupations and employer readings as written, some uncertain.',
     'accessed': '2026-12-26',
     'quote': 'Name: Sidney Archobold Hancock; permanent home address: 2624 Western, Seattle, Wash.; age 19; date of birth May 19 1899; white; native born; present occupation: Instructor, Quarter Master; employer: Capt. Paine (reading uncertain); place of employment: West Seattle, Seattle, Wash.; nearest relative: Mrs Clarabell Steinbock, 2624 Western, Seattle, Wash.; description: medium height, medium build, gray/hazel eyes, light-brown hair; registrar: Freddie O’Connor, Sept 9, 1918.'},
    {'id': 'X238',
     'shortTitle': '1871 Census of Canada manuscript — Maria Hancock household, Wolfville, Kings County, NS, p. 15 lines 14–18 (image read)',
     'title': '1871 Census of Canada, District Kings (189), Sub-district Wolfville (d), page 15, household 53, lines 14–18 — Maria Hancock (52, widow), Jane (24), Charles A. (20), Thomas T. (17) and John (12) Hancock (Library and Archives Canada item 39371177; microfilm C-10541, image 4396322_00255)',
     'publisher': 'Library and Archives Canada',
     'date': '1871; image viewed 26 December 2026',
     'url': 'https://recherche-collection-search.bac-lac.gc.ca/eng/Home/Record?app=census&IdNumber=39371177&ST=SCTB',
     'type': 'census manuscript page (original image read)',
     'reliability': 'original manuscript image downloaded from LAC and read. Grade B+ / probable for parentage: the census does not state relationships, but the household, ages, birthplace and church fit the known family of Thomas Tyley Hancock and Maria Catherine Salsman. John’s age 12 implies birth 1858–59.',
     'accessed': '2026-12-26',
     'quote': 'Household 53, page 15: Hancock Maria, F, 52, widow (“W”), born N.S., Church of England; Jane, F, 24; Charles A., M, 20; Thomas T., M, 17; John, M, 12, attending school — all born N.S., Church of England. LAC index row: John Hancock, male, age 12, estimate year of birth 1859, birthplace Nova Scotia, religion Church of England, District Kings (189), Sub-district Wolfville (d), page 15, line 18, microfilm C-10541, image 4396322_00255.'},
    {'id': 'X239',
     'shortTitle': '1900 U.S. Census Soundex card — Hancock, John A., H522, Montana, ED 25 sheet 1 line 25, page n1231 (image read)',
     'title': 'NARA 1900 U.S. Census Soundex for Montana — H522 Hancock, John A. (Head of Family), Vol. 6, E.D. 25, Sheet 1, Line 25; 514 Eighth Ave., Helena, Lewis and Clarke County (Internet Archive soundex1900mt016, page n1231)',
     'publisher': 'National Archives and Records Administration via Internet Archive',
     'date': '1900; image viewed 26 December 2026',
     'url': 'https://archive.org/details/soundex1900mt016',
     'type': 'census Soundex card (original image read)',
     'reliability': 'original Soundex card image read, grade A for the card; the 1900 census manuscript page itself was not viewed. Clara’s initial is ambiguous on the card (E./C.; Ancestry indexed “Clara C.”). The card gives John’s birthplace as Massachusetts and Clara’s as Sweden.',
     'accessed': '2026-12-26',
     'quote': 'H522; Hancock, John A. (Head of Family); Vol. 6 (as read); E.D. 25; Sheet 1; Line 25; white; Dec. 1862; age 37; born Massachusetts; county Lewis + Clarke; city Helena; street Eight Ave.; house no. 514. Other members: Hancock, Clara E. (or C.), wife (W), Feb. 1876, age 24, Sweden, citizenship “NR”; Hancock, Sydney A., son (S), May 1899, age 1, Montana.'},
    {'id': 'X240',
     'shortTitle': 'Sweden emigration index — Clara Elise Ahnfeldt departed Barkåkra 25 June 1887 for Amerika; DDSS re-checks',
     'title': 'Sweden, Emigrants Registered in Church Books, 1783–1991 — Clara Elise Ahnfeldt, departure 25 June 1887, Kristianstad (Skåne), Barkåkra, arrival country Amerika (Ancestry collection 61085, record 600034); Riksarkivet DDSS open-data re-checks',
     'publisher': 'Ancestry public search index; Riksarkivet (DDSS, CC0)',
     'date': '25 June 1887; viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/61085/?name=Clara_Ahnfeldt',
     'type': 'emigration index entry + register-data re-checks',
     'reliability': 'grade A for the emigration index entry; grade B for identity with the Riseberga Clara Elise (exact name, Barkåkra — the parish of her mother’s residence — county and fit). The index image was not viewed. How she acquired the name Ahnfeldt remains unresolved; the 25 June 1887 departure supersedes the earlier c. 1883 arrival inference.',
     'accessed': '2026-12-26',
     'quote': 'Clara Elise Ahnfeldt — Departure Date 25 June 1887 — Departure Place Kristianstad (Skåne), Barkåkra — Arrival Country Amerika (USA). DDSS: Clara Elise born Riseberga 17 Feb 1876, mother Anna Andersson age 40, Barkåkra S-n (Postid 1576461, SE/LLA/13313 C I:9). DDSS re-checks: no Ahnfeldt/Ahnfelt birth in Kristianstad county 1876–1905; no Ahnfeldt marriage 1860–1910 or death 1876–1910 in Barkåkra/Riseberga; no marriage of an Anna Andersson of the right generation in Barkåkra/Riseberga 1876–1892.'},
    {'id': 'X241',
     'shortTitle': 'Washington State Archives — Mount View School District 120 censuses 1921–1926 for Jack W. Lipscombe (five records, images read)',
     'title': 'King County Historical School Districts, Registers and Censuses, 1890–1936 — Mount View School District No. 120: five census records for the Charles and Sarah Lipscombe household, 1921, 1922, 1923, 1925 and 1926 (Washington State Archives Digital Archives)',
     'publisher': 'Washington State Archives, Digital Archives',
     'date': '1921, 1922, 1923, 1925, 1926; images viewed 26 December 2026',
     'url': 'https://digitalarchives.wa.gov/Record/View/138E8217C360DE956E148A6C6DB1CA31',
     'type': 'school census records (original PDFs read)',
     'reliability': 'original census blanks downloaded and read, grade A for Jack W. Lipscombe as child of Charles and Sarah Lipscombe, R.F.D. 4, Mount View District 120. The 1923 record is indexed “Charles” but the child written has DOB 3 July 1914 — the same child entered under the father’s name. DOB as written: July 4 1914 (1921); July 3 1913 (1922); July 3 1914 (1923, 1925, 1926); obituary and Find a Grave 3 July 1914.',
     'accessed': '2026-12-26',
     'quote': '1921 (ps821-11a-0-309_schlcns_box08_0964-17): parent/guardian Charles Lipscombe; child Jack W. Lipscombe; DOB July 4 1914; boy; address R.F.D. 4. 1922 (box09_0450-5): parent Lipscombe Sarah A.; child Jack W.; DOB July 3 1913 as written; R.F.D. 4; signature Charles Lipscombe. 1923 (box09_1554-10): parents Lipscombe Chas/Sarah; child written “Charles”; DOB July 3 1914; signature Chas. Lipscombe — indexed as Charles. 1925 (box11_0345-21): parent Lipscombe Sarah; child Jack W.; DOB July 3 1914; signature Mrs Sarah Lipscombe. 1926 (box11_1382-4): parents Lipscombe Chas/Sarah; child Jack; DOB July 3 1914; 38 weeks; address R.F.D. No 4; signature Mrs C./S. Lipscombe.'},
    {'id': 'X242',
     'shortTitle': 'WWI Draft Registration Card — Harry Clark Steinbock, 12 September 1917, 2624 Western Ave., Seattle (image read)',
     'title': 'U.S., World War I Draft Registration Cards, 1917–1918 — Harry Clark Steinbock, 2624 Western Ave., Seattle, registered 12 September 1917 (Ancestry collection 6482, record 27711806, image 005245801_03111)',
     'publisher': 'National Archives and Records Administration via Ancestry public preview',
     'date': '12 September 1917; image viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/6482/records/27711806',
     'type': 'draft registration card (original image read)',
     'reliability': 'original primary record, grade A: preview image inspected. Employer name read uncertainly (“Roxy Wet Wash Laundry”). Places Harry in the same 2624 Western Ave. household as Clara and Sidney.',
     'accessed': '2026-12-26',
     'quote': 'Harry Clark Steinbock, 2624 Western Ave., Seattle; age about 36 (born 30 Mar 1881); native born; truck driver for “Roxy Wet Wash Laundry” (reading uncertain), 221 North Broadway, Seattle; nearest relative Mrs Clarabelle Steinbock, 2624 Western Ave.; registered 12 September 1917.'},
    {'id': 'X243',
     'shortTitle': 'WWII “Old Man’s Draft” card — Harry Clark Steinbock, 1942, 1612–30th Ave; contact S. A. Hancock, 107 NW 83rd (image read)',
     'title': 'U.S., World War II Draft Registration Cards, 1942 — Harry Clark Steinbock, 1612–30th Ave, Seattle; born 30 March 1881 at Woodbury, New Jersey (Ancestry collection 1002, record 10670746, image 32195_1421012669_0065-01953)',
     'publisher': 'National Archives and Records Administration via Ancestry public preview',
     'date': '1942; image viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/1002/records/10670746',
     'type': 'draft registration card (original image read)',
     'reliability': 'original primary record, grade A: preview image inspected. The card names his stepson S. A. Hancock as the person who will always know his address, locating Sidney at 107 NW 83rd by 1942.',
     'accessed': '2026-12-26',
     'quote': 'Harry Clark Steinbock, residence 1612–30th Ave, Seattle; age 61; born Woodbury, New Jersey, 30 March 1881; person who will always know his address: S. A. Hancock, 107–NW 83rd, Seattle; employer Goodwill Industries, Seattle.'},
    {'id': 'X244',
     'shortTitle': 'Washington death certificate — Harry Clark Steinbock, 10 March 1949, Snohomish; wife Frances B. Steinbock; mother Martha Rantz (image read)',
     'title': 'Certificate of Death — Harry Clark Steinbock, died 10 March 1949 at Snohomish, Snohomish County, Rural Route 3, Washington; State File 5400 (Washington State Archives Digital Archives record 05BEE39EEB0F11620585B8A1EC9E3203)',
     'publisher': 'Washington State Archives, Digital Archives',
     'date': '10 March 1949; image viewed 26 December 2026',
     'url': 'https://digitalarchives.wa.gov/Record/View/05BEE39EEB0F11620585B8A1EC9E3203',
     'type': 'death certificate (original image read)',
     'reliability': 'original primary record, grade A. Married at death; informant his wife Mrs Frances B. Steinbock. Mother’s maiden name “Martha Rantz” on this certificate conflicts with “Margaret/Marguerite Kutz” on his 1909 and 1918 marriage records — unresolved (D). Removal 14 March 1949 to Acacia, Seattle.',
     'accessed': '2026-12-26',
     'quote': 'Harry Clark Steinbock; died 10 March 1949, Snohomish, Snohomish County, Rural Route 3; married; age 67; born 30 March 1881, Woodbury, New Jersey; labourer; father Fredrick Steinbock; mother’s maiden name Martha Rantz; informant Mrs Frances B. Steinbock; removal 14 March 1949 to Acacia, Seattle.'},
    {'id': 'X245',
     'shortTitle': '1910 and 1920 U.S. Census index rows — Sidney Hancock “Stepson” of Harry C. Steinbock (1920); “Sydney Hancock” as Head, Spokane School District, Montana (1910)',
     'title': 'U.S. Federal Census index rows — 1910 (collection 7884, record 15270380, image 31111_4330821-00436) and 1920 (collection 6061, record 13593317, image 4390968_00620; Harry C. Steinbock record 13593315)',
     'publisher': 'Ancestry public search index',
     'date': '1910, 1920; viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/6061/?name=Sidney_Hancock&birth=1899&residence=_seattle-king-washington-usa_65561',
     'type': 'census index (images not viewed)',
     'reliability': 'grade A for the index text; census images not viewed. The 1910 household is unexplained (an 11-year-old indexed as Head) and its blurred public preview could not be read.',
     'accessed': '2026-12-26',
     'quote': '1910: “Sydney Hancock”, Home in 1910: Spokane School District, Lewis and Clark, Montana; birth 1900, Montana; relation to head: Head; no parent/spouse. 1920: “Sidney Hancock”, parent/spouse Clara B, Seattle, King, Washington, born abt 1900 Montana, relation: Stepson (Step Son); on the same sheet as Harry C Steinbock (record 13593315, spouse Clara B).'},
    {'id': 'X246',
     'shortTitle': 'U.S. City Directories index runs — Sidney A. Hancock (Seattle 1918–1960), Charles Lipscombe (1911–1918), Jack W. Lipscombe; separate John W. Lipscomb caution',
     'title': 'U.S., City Directories, 1822–2026 — index rows for Sidney A. Hancock, Charles Lipscombe, Jack W. Lipscombe and a separate older John W. Lipscomb in Seattle (Ancestry collection 2469)',
     'publisher': 'Ancestry public search index',
     'date': 'index runs 1908–1962; viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/2469/?name=Sidney_A_Hancock&residence=_seattle-king-washington-usa_65561&death=1974',
     'type': 'city-directory index (images paywalled, not viewed)',
     'reliability': 'grade B for residence years/spouses as indexed; addresses and occupations are not on the index and the images were not viewed. A separate older John W. Lipscomb (no e) family in Seattle is a caution for the 1940 Lipscombe–Potter marriage lead.',
     'accessed': '2026-12-26',
     'quote': 'Sidney A. Hancock, Seattle: 1918, 1927 (spouse Violet Hancock), 1931–1938 (Violet M.), 1951–1960 (Violet M.). Charles Lipscombe, Seattle: 1911–1918 (Sarah A. in 1912–1914, 1917). Jack W. Lipscombe: Washington 1932, 1934, 1935, 1951 (Betty J.), 1953 (“Jo”), Texas 1962 (Jo H.). Separate older John W. Lipscomb (no e), Seattle 1908–1929 and 1948–1953, wife F. Adelia/Della F.'},
    {'id': 'X247',
     'shortTitle': 'Blum, Einwohner von Hornbach 1798–1875 — OCR pages 263–265, 79, 20: Nunold / Dietrich / Bickel families (compiled source, page images not viewed)',
     'title': 'John Georg Blum, Einwohner von Hornbach 1798–1875 (445 pp.), FamilySearch Digital Library item 678767 (identifier 2820110) — OCR text of pages 263–265, 79 and 20 read through the public FamilySearch Books search-inside endpoint',
     'publisher': 'FamilySearch Digital Library (book); Ortssippenbuch compiled by John Georg Blum',
     'date': 'compiled 1798–1875; OCR read 26 December 2026',
     'url': 'https://www.familysearch.org/library/books/records/item/678767-einwohner-von-hornbach-1798-1875',
     'type': 'compiled genealogical compilation (OCR text; page images not viewed)',
     'reliability': 'compiled-source grade B+ / probable: an Ortssippenbuch read as OCR through the public search-inside API; the book page images were not viewed and the original Hornbach parish/civil registers remain unread. The parentage of Henry Nunnold (1841–1896) rests on the convergence of this book, Find a Grave and Merkel, not on a single original record naming him as son.',
     'accessed': '2026-12-26',
     'quote': 'p. 265: “NUNOLD Johannes, Schreiner zu Hornbach, *1812 in Hornbach, Sohn von Heinrich NUNOLD und Barbara KOCH von Hombach; oo 10 Mär 1840 in Hornbach DIETRICH Anna Maria, *30 Mär 1813 in Hanviller, Tochter von Johann DIETRICH und Magdalena MEYER von Hanviller; Johann Heinrich *8 Aug 1840 in Hombach.” p. 263: “NUNOLD Heinrich, Zimmermann und Kalkbrenner zu Hornbach, *10 Jun 1771 in Hombach, +23 Mär 1846 in Hombach, Sohn von Johannes Balthasar NUNOLD und Elisabetha Katharina KÜHN von Hombach … II oo 1 Aug 1802 in Hombach KOCH Barbara, *5 Feb 1773 in Eschviller, +2 Jan 1853 in Hombach, Tochter von Mathias KOCH und Katharina SCHMIDT von Eschviller.” p. 264: “NUNOLD Johann Heinrich, Leinenweber zu Hornbach, *23 Okt 1799 in Hornbach, Sohn von Heinrich NUNOLD und Anna Maria STREMPEL von Hornbach; oo 16 Aug 1824 in Hornbach BICKEL Anna Maria, *30 Mai 1802 in Hornbach, Tochter von Johann Georg BICKEL und Anna Barbara HOMBERG.” Children of Johann Heinrich and Anna Maria Bickel: Anna Maria Catharina *5 Dez 1824; Maria Dorothea *6 Mär 1827; Heinrich *18 Okt 1829; Charlotta *1 Jul 1832 (+1837); Jacob *14 Sep 1834; Nicolaus *24 Feb 1837 (+1843); Dorothea *14 Aug 1839; Elisabetha *19 Sep 1841; Peter *16 Dez 1843; Louisa *1 Jan 1846 (+1847); Daniel *25 Aug 1848 (+1851). p. 79: “DIETRICH Johann, Ackersmann zu Hanviller, *1775; oo MEYER Magdalena, *1775 in Hanviller, +2 Dez 1839 in Hanviller, Tochter von Georg MEYER (Taglöhner) und Magdalena HENRICH; Anna Maria *30 Mär 1813 in Hanviller.” p. 20: “BICKEL Johann Georg, Ackersmann zu Hornbach, *Feb 1761 in Bebelsheim, +8 Aug 1835 in Hornbach, Sohn von Johann Georg BICKEL (Ackersmann) und Anna Maria KREMP von Bebelsheim; HOMBERG Anna Barbara, *1763 in Hornbach, +18 Nov 1837 in Hornbach, Tochter von Konrad HOMBERG (Schneider) und Anna Maria.” p. 265 possible earlier generation (no stated link): Johann Nikolaus Nunold (+9 Mär 1775 Hornbach) and Anna Maria Portscheler (+8 Jan 1768).'},
    {'id': 'X248',
     'shortTitle': 'Archives d’Alsace — Wingen Naissances 1811, acte no. 4: birth of François Charles Marsal, 16 Feb 1811 (original image read)',
     'title': 'Archives du Bas-Rhin / Archives d’Alsace, commune de Wingen, registre d’état civil, Naissances 1793–1821, année 1811 (10 vues), acte no. 4 — birth of François Charles Marsal, born 16 February 1811, declared 17 February 1811 (ark 2126594, view 3 of 10, FRAD067_0098NUM53701020_03.jpg)',
     'publisher': 'Archives d’Alsace (Archives départementales du Bas-Rhin)',
     'date': 'act 16–17 February 1811; image viewed 26 December 2026',
     'url': 'https://archives67.alsace.eu/ark:/78665/2126594',
     'type': 'civil birth register (original image read)',
     'reliability': 'original register image downloaded through the open IIIF endpoint and read, grade A. Parents, dates, occupation and witnesses are on the act; Louis Marsal’s age is read as 42 (cursive; names and dates unambiguous).',
     'accessed': '2026-12-26',
     'quote': '“Déclaration de naissance faite à la maison commune de Wingen, département du Bas-Rhin, … le dix-sept février mil huit cent onze, d’un enfant du sexe masculin né le seize février à neuf heures du soir, et nommé François Charles. — A. Prénoms et nom du déclarant: Louis Marsal, âgé de quarante-deux ans, domicilié à Wingen, qualité ou profession: Cultivateur. — C. Mère de l’enfant: Madelaine née Kochert à Wingen. — Maison où l’accouchement a eu lieu: Maison du dit déclarant. — Premier témoin: Léonard Walther, cultivateur, âgé de trente-six ans. — Deuxième témoin: Sébastien Kochert, cultivateur, âgé de trente-sept ans. … Signatures: Louis Marsal, Sébastien Kochert.” Marginal note: “4. François Charles Marsal … né le 16 février.”'},
    {'id': 'X249',
     'shortTitle': 'Archives d’Alsace — Wingen Mariages 1834, acte no. 9: François Charles Marsal × Françoise Schantz, 22 Sep 1834 (original image read)',
     'title': 'Archives du Bas-Rhin / Archives d’Alsace, commune de Wingen, Mariages 1822–1850, année 1834 (8 vues), acte no. 9 — marriage of François Charles Marsal and Françoise Schantz, 22 September 1834 (ark 2126816, view 7 of 8, FRAD067_0098NUM53702100_7.jpg)',
     'publisher': 'Archives d’Alsace (Archives départementales du Bas-Rhin)',
     'date': '22 September 1834; image viewed 26 December 2026',
     'url': 'https://archives67.alsace.eu/ark:/78665/2126816',
     'type': 'civil marriage register (original image read)',
     'reliability': 'original register image downloaded through the open IIIF endpoint and read, grade A. It names both spouses’ parents, the bride’s birth date and the witnesses; the bride’s mother’s age is partly obscured and is not quoted.',
     'accessed': '2026-12-26',
     'quote': '“N° 9. … Mairie de Wingen, arrondissement de Wissembourg, le vingt-deuxième jour du mois de septembre, an mil huit cent trente-quatre … Acte de mariage de François Charles Marsal, garçon, majeur, âgé de vingt-trois ans, né à Wingen, département du Bas-Rhin, le seize février mil huit cent onze, laboureur à Wingen, fils légitime de Louis Marsal, aubergiste cy-présent et consentant, demeurant à Wingen, âgé de soixante-trois ans, et de Madelaine Kochert, sans profession, … cy-présente et consentante, demeurant à Wingen; et de Françoise Schantz, fille, majeure, âgée de vingt-quatre ans, sans profession, née à Wingen … le vingt-huit janvier mil huit cent dix, fille légitime de Jean George Schantz, laboureur, … et de Marguerithe Dentzel, … demeurant à Wingen, présente et consentante. … Témoins: Jean Marsal, âgé de vingt-cinq ans, tonnelier, frère du futur; André Heichelbech, âgé de trente-un ans, laboureur …; George Frey, âgé de cinquante-deux ans, laboureur, cousin de la future; Léonard Walter, âgé de trente-trois ans, maréchal-ferrant.” Register table (view 2): “Marsal François Charles × Schantz Françoise — 22 Septembre — no 9.”'},
    {'id': 'X250',
     'shortTitle': 'Archives d’Alsace — Wingen Naissances 1841 alphabetical table: “Marsal Chrétien, 9 juin, no 10” (table image read; act page not located)',
     'title': 'Archives du Bas-Rhin / Archives d’Alsace, commune de Wingen, Naissances 1841 (17 vues), table alphabétique A–M, view 16 of 17 (ark 2126625, FRAD067_0098NUM53702360_16.jpg) — row “Marsal Chrétien — 9 juin — no 10”',
     'publisher': 'Archives d’Alsace (Archives départementales du Bas-Rhin)',
     'date': '9 June 1841; table image viewed 26 December 2026',
     'url': 'https://archives67.alsace.eu/ark:/78665/2126625',
     'type': 'civil birth register table of names (image read; act page not located)',
     'reliability': 'grade B: the original register’s alphabetical table is image-verified for Chrétien Marsal, born 9 June 1841, act no. 10, but the act page itself was not found in the scanned register (act no. 10 is Madeleine Sontag, born 8 April 1841; act 17 is Noël Walther, 9 June 1841). The parallel Wingen-sur-Moder 1841 register (ark 2127144) is a different fragment with no Marsal.',
     'accessed': '2026-12-26',
     'quote': 'Table row: “Marsal | Chrétien | 9 | Juin | 9 | 10” — act no. 10, birth 9 June 1841. The date confirms the Waterloo headstone (9 June 1841). The act image itself has not been seen.'},
    {'id': 'X251',
     'shortTitle': 'Reference business directory of Seneca County, N.Y., 1894–’95 — Waterloo Marshall household; Seneca Falls Nunnold Bros and clerk Edwin P. Mackin (OCR)',
     'title': 'Reference business directory of Seneca County, N.Y., 1894–’95 (Internet Archive cu31924096448950; also referencebusines00chil) — OCR text of the printed directory',
     'publisher': 'Internet Archive (digitised printed directory)',
     'date': '1894–1895; OCR read 26 December 2026',
     'url': 'https://archive.org/details/cu31924096448950',
     'type': 'printed business directory (OCR text; scan image not opened)',
     'reliability': 'OCR of a printed directory, grade B+ for the directory facts (names, trades and births fit the obituary and headstone). The Nunnold Bros store and Edwin P. Mackin clerk row are a context clue only (grade C): no relationship between the Seneca Falls Mackins and Catherine Mackin of Waterloo is stated.',
     'accessed': '2026-12-26',
     'quote': 'Waterloo Village: “Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln”; “Marshall Anna F. Miss, woolen weaver, dau of Christian, Washington”; “Marshall George L., b 1871, cooper, son of Christian, Washington”; “Marshall John, b 1877, laborer, son of Christian, Washington”; “Marshall Kate L. Miss, mill operative, home with her father Christian, Washington cor Lincoln”; “Marshall Frederick G., b 1865, w Margaret J., meat market, Washington, r h Fayette cor Lincoln”; “Marshall Lewis, b 1854, w Mary, cooper, owns h Washington”; “Mackin John, b 1844, w Margaret, flagman N. Y. C. R. R., owns h Elizabeth n R. R.” Seneca Falls Village: “NUNNOLD BROTHERS (Louis E., and Jacob J. of Rochester), ready made clothing, gents’ furnishing goods, hats and caps, 113 and 115 Fall”; “NUNNOLD LOUIS E., b 1861 in Rochester, N.Y. (Nunnold Bros.), bds Stanton house”; “Mackin Edwin P., b 1870, clerk in Nunnold Bros’ store, bds Spring cor Green”; “Mackin Dennis, b 1844, w Mary, machinist, owns res 16 Green”; “Mackin Owen, b 1840, laborer, owns res 71 Bridge”; “Mackin Owen J., b 1842, w Bridget, machinist, owns res Spring cor Green”; “Mackin William, b 1868, clerk 81 Fall, bds Spring cor Green.” Fayette town officers include Christian Marshall among the excise commissioners.'},
    {'id': 'X252',
     'shortTitle': 'Toledo and vicinity telephone directory, August 1950 — Paul J. Boyer at 3927 Drexel Dr; Nunnold households at 2424 Lawton and 446 Crittenden (OCR)',
     'title': 'Toledo and vicinity telephone directory, August 1950 (Internet Archive toledovicinityte00ohio) — OCR text of the printed telephone book',
     'publisher': 'Internet Archive (digitised printed telephone directory)',
     'date': 'August 1950; OCR read 26 December 2026',
     'url': 'https://archive.org/details/toledovicinityte00ohio',
     'type': 'printed telephone directory (OCR text; scan image not opened)',
     'reliability': 'OCR of a printed telephone directory, grade B. Phone books give no occupation, and living household members were not researched; the address precedes the 2266 Scottwood Avenue address at Paul Boyer’s death in 1971.',
     'accessed': '2026-12-26',
     'quote': '“Boyer Paul J 3927 Drexel dr Kingwood-9727”; “Nunnold H 446 Crittenden Emerson-5-6761”; “Nunnold Harold W 2424 Lawton Fairfax-9208”; “Boyer Lyle Chas 22 Jervis Emerson-3-6084”; “Boyer Ralph D 1343 Sylvania”; “Boyer Mary E Mrs 1360 W Woodruff.”'},
    {'id': 'X253',
     'shortTitle': 'Holy Sepulchre Cemetery Rochester — Master Index to Interments 1871–1883, Nunnold/Nunold entries (index of interment book)',
     'title': 'Monroe County NY GenWeb, “Master Index to Interments 1871 thru 1883 at Holy Sepulchre Cemetery” (copied from microfilm film #1,430,999, Nazareth College) — Nunnold/Nunold entries',
     'publisher': 'Monroe County NY GenWeb (mcnygenealogy.com)',
     'date': '1871–1883 interment book (index); viewed 26 December 2026',
     'url': 'https://mcnygenealogy.com/cem/holy3.htm',
     'type': 'cemetery interment index (name / interment number / year)',
     'reliability': 'index extract from a microfilm transcription, grade B. It gives only name, interment number and year; no place of death or nativity fields were extracted. Joseph Nunold 1881 accords with the infant son of Henry Nunnold and Mary A. Schneider.',
     'accessed': '2026-12-26',
     'quote': '“NUNNOLD, ANNA S. 379 1872; NUNNOLD, GEO 2774 1876; NUNNOLD, LOUIS 2743 1876; NUNNOLD, MARY 2730 1876; NUNNOLD, PETER 1886 1875; NUNOLD, JOSEPH 5915 1881.”'},
    {'id': 'X254',
     'shortTitle': 'Mount Calvary Cemetery Book Five (1975) Boyer block + Old Cathedral (St. Francis Xavier) burial transcriptions — Louis-Hector Boyer 1786; “Marie Elizabeth Laderounte” 1808 (OCR)',
     'title': 'Indiana, Knox County: Catholic cemeteries in the city of Vincennes, Indiana, Book 5 (1975 survey; Internet Archive indianaknoxcount00unse) — Mount Calvary BOYER block and Old Cathedral (St. Francis Xavier) burial entries, OCR text',
     'publisher': 'Internet Archive (digitised printed transcription)',
     'date': '1975 survey (Mount Calvary); Old Cathedral entries 1786–1838; OCR read 26 December 2026',
     'url': 'https://archive.org/details/indianaknoxcount00unse',
     'type': 'printed transcription of cemetery and church burial records (OCR; image not viewed)',
     'reliability': 'OCR of a printed transcription, grade B; OCR errors are possible (the “24y” for Charles in 1803 is probably “2y” given his 1800 baptism; “Co. A°C” is read as Co. C). Mount Calvary gives “Charles Co. C 143rd Ind Inf” with no dates; the death date 15 Sep 1887 remains from Find a Grave’s biography only.',
     'accessed': '2026-12-26',
     'quote': 'Mount Calvary BOYER block: “Charles Co. C 143rd Ind Inf” (no dates), beside John Feb 18 1833–Apr 5 1867, John 1857–Jan 5 1911, Louis 1852 son of Pierre Boyer Died May 27 1907, Pierre Died 12-26-1926 age 72y2m1d, Julia 1831–Aug 13 1910, Elizabeth 1832–June 26 1911, Frank P. Co H 42 USV Inf. Old Cathedral: “Louis, Sr. 8 Aug 1786 by us — was celebrated a solemn service for the repose of the soul of the late Sr. Louis Boyer killed by the savages at Tere Haute on Wabash. He was a native of Montreal in Canada aged about 59y”; “Marie Elizabeth Laderounte, wife of Francois [Boyer] 17 Dec 1808 — age about 30y”; “Marie dau of Francois Boyer & Barbe Sagnien 9 Feb 1793 age about 2m”; “Charles, son of Francois Boyer & Barbe Seguin 1 Apr 1803 about 2[4?]y.”'},
    {'id': 'X255',
     'shortTitle': 'Ancestry public preview listings (index-only) — 1880/1892 Rochester Nunold rows, Germany Select Births, unidentified “Henry Nunnold / Beckel” marriage row',
     'title': 'Ancestry global-search public preview extracts (masked index rows) — 1880 U.S. Census “Henry Nunold” and “Anna Marie Nunold” (Rochester, Monroe, NY); NY State Census 1892 “Henry Nunnold” and “Anna Nunnold”; Germany, Select Births and Baptisms (three “Henry Nunold” rows); Newspapers.com Marriage Index “Henry Nunnold [John Nunnold?] – Spouse: Beckel”',
     'publisher': 'Ancestry public preview search results',
     'date': 'viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/?name=Anna_Nunold&birth=1813&death=1896',
     'type': 'index preview (masked; finding aid only)',
     'reliability': 'grade C finding aids only: collection-scoped searches redirect to account creation and record pages to sign-up, so the previews are masked and no household page was read. The “Beckel” marriage-index row is unidentified and is NOT attached.',
     'accessed': '2026-12-26',
     'quote': '1880 U.S. Census preview: “Henry Nunold” (Rochester, Monroe, NY) and “Anna Marie Nunold” (Rochester, Monroe, NY). NY State Census 1892: “Henry Nunnold” and “Anna Nunnold”, Monroe. Germany, Select Births and Baptisms: three masked “Henry Nunold” rows. Newspapers.com Marriage Index: “Henry Nunnold [John Nunnold?] – Spouse: Beckel” (unidentified; do not attach).'},
    {'id': 'X256',
     'shortTitle': 'NARA AAD NUMIDENT SS-5 abstract — Rose S. Jacobs, SSN 364607642: other name Rose Sarah Goldstein; parents Israel Goldstein & Hannah Jakubowicz; b. 23 Jan 1912 Częstochowa',
     'title': 'NARA Access to Archival Databases (AAD), Records of the Social Security Administration, Numerical Identification Files (NUMIDENT), Series s=5057, File Unit “Application (SS-5) Files, 1936–2007 (Last Names H through J)”, dt=3429 — record for Rose S. Jacobs, SSN 364607642 (rid=5854019)',
     'publisher': 'National Archives and Records Administration, Access to Archival Databases',
     'date': 'SS-5 record; viewed 26 December 2026',
     'url': 'https://aad.archives.gov/aad/record-detail.jsp?dt=3429&mtch=4&cat=all&tf=F&sc=31504,31432,31460,31508,31445,31446,31447,31491,31466&bc=sl,fd&txt_31432=ROSE&op_31432=0&nfo_31432=V,15,1900&txt_31508=JACOBS&op_31508=0&nfo_31508=V,20,1900&txt_31447=1912&op_31447=3&nfo_31447=N,4,1900&rpp=10&pg=1&rid=5854019',
     'type': 'federal record index abstract (NUMIDENT SS-5; original form image not viewed)',
     'reliability': 'grade A for the federal abstract text: NARA AAD digital abstract of the SS-5 application record, not the SS-5 image. It is the first U.S. federal record naming Hannah’s maiden name in the Polish form JAKUBOWICZ; it names no sibling and so does not prove Hannah–Abraham siblinghood (kept probable, strong). Birth date conflicts with the family/JRI date: 23 January vs 23 February 1912.',
     'accessed': '2026-12-26',
     'quote': 'FORM 1 (SS-5, original SSN); FIRST NAME: ROSE; MIDDLE NAME: S; LAST NAME: JACOBS; OTHER NAME: ROSE SARAH GOLDSTEIN; DATE OF BIRTH: 01/23/1912; SEX: Female; RACE: White; MOTHER’S FIRST NAME: HANNAH; MOTHER’S LAST NAME: JAKUBOWICZ; FATHER’S FIRST NAME: ISRAEL; FATHER’S LAST NAME: GOLDSTEIN; PLACE OF BIRTH CITY: CZENETOCHOWA; STATE OR FOREIGN COUNTRY OF BIRTH: Poland; CYCLE DATE: 1983-12-06; CARD ISSUED CODE: N.'},
    {'id': 'X257',
     'shortTitle': 'Detroit Jewish News, 11 June 1971, p. 51 — Goldie Morton obituary found: died June 8; Dr. Carl at Fort Ord; Mrs. Alan (Marian) Shapiro of Cleveland; Hannah (page image + OCR)',
     'title': 'Detroit Jewish News, Friday 11 June 1971, p. 51 — obituary “GOLDIE MORTON, 16215 Oxley, Southfield, died June 8” (Bentley Historical Library,digital.bentley.umich.edu/djnews/djn.1971.06.11.001/51)',
     'publisher': 'Detroit Jewish News; Bentley Historical Library, University of Michigan',
     'date': '11 June 1971; page viewed 26 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.1971.06.11.001/51',
     'type': 'newspaper obituary (original page image + OCR)',
     'reliability': 'grade A: original page image downloaded and cropped; text read directly. Corrects the 25 December negative search (the notice had been reported missing).',
     'accessed': '2026-12-26',
     'quote': '“GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren.”'},
    {'id': 'X258',
     'shortTitle': 'Find a Grave 274319863 — Marian Shapiro (1939–1978), Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga Co., Ohio; headstone “Beloved Wife & Mother / Marian Shapiro / 1939 1978”',
     'title': 'Find a Grave memorial 274319863 — Marian Shapiro (1939–1978), Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio; headstone photograph by Beth Martin (2024)',
     'publisher': 'Find a Grave (Ancestry)',
     'date': 'headstone photograph added 2024; viewed 26 December 2026',
     'url': 'https://www.findagrave.com/memorial/274319863',
     'type': 'cemetery memorial and headstone photograph (image read)',
     'reliability': 'grade B: original headstone photograph inspected; identity of Marian Morton (daughter of David and Goldie) with Marian Shapiro of Cleveland is probable (strong) from name, married surname, city, death year 1978 and birth year 1939, but no Ohio death record was read. Find a Grave gives only years.',
     'accessed': '2026-12-26',
     'quote': 'Memorial 274319863: “Marian Shapiro”, Birth 1939, Death 1978, Burial Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio. Headstone photograph: “BELOVED / WIFE & MOTHER / MARIAN SHAPIRO / 1939 [Star of David] 1978.” Photo by Beth Martin (2024).'},
    {'id': 'X259',
     'shortTitle': 'AncientFaces directory (SSDI-derived) — Marian Shapiro (1939–1978): born 18 Nov 1939, died July 1978 (compiled only)',
     'title': 'AncientFaces directory page — “Marian Shapiro (1939–1978): Nov 18, 1939 – Jul 1978; died at age 38 years old in July 1978”',
     'publisher': 'AncientFaces (directory derived from the Social Security Death Index)',
     'date': 'viewed 26 December 2026',
     'url': 'https://www.ancientfaces.com/directory/name/marian-shapiro',
     'type': 'compiled derivative directory (SSDI-derived)',
     'reliability': 'compiled/derivative grade C for exact dates only; no primary record or location is displayed. Consistent with the headstone (1939–1978) and the 1971 obituary. Exact dates 18 November 1939 – July 1978 remain compiled-only.',
     'accessed': '2026-12-26',
     'quote': '“Marian Shapiro (1939–1978): Nov 18, 1939 – Jul 1978; born on November 18, 1939; died at age 38 years old in July 1978.”'},
    {'id': 'X260',
     'shortTitle': 'Detroit Jewish Chronicle, 18 Dec 1936, p. 11 — “Goldstein’s Bakery on Dexter Celebrates First Anniversary”: 10230 Dexter Blvd., TOWNSEND 8-4929 (image read)',
     'title': 'Detroit Jewish Chronicle, 18 December 1936, p. 11 — article “Goldstein’s Bakery on Dexter Celebrates First Anniversary” and boxed advertisement “GOLDSTEIN’S BAKERY — 10230 DEXTER BLVD. — TOWNSEND 8-4929” (Bentley Historical Library, djc.1936.12.18.001/11)',
     'publisher': 'Detroit Jewish Chronicle; Bentley Historical Library, University of Michigan',
     'date': '18 December 1936; page image viewed 26 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djc.1936.12.18.001/11',
     'type': 'newspaper article and advertisement (original page image read)',
     'reliability': 'grade A for the bakery, address and first-anniversary date. The 1936 article names the bakery, not the proprietor; its attribution to Israel Goldstein rests on his 1943 Detroit Jewish News obituary (“owner of Goldstein’s Bakery on Dexter Blvd.”). Ads for Goldstein’s Bakery at 10230 Dexter continue in DJN 1944–1955 (OCR/snippet level).',
     'accessed': '2026-12-26',
     'quote': '“This week marks the first anniversary of Goldstein’s Bakery located at 10230 Dexter Blvd. In the short space of one year it has become recognized as one of the finest and most popular bake shops in Detroit… ‘When we opened this shop a year ago…’” Boxed ad: “FOR YOUR Xmas Dinner — See us for delicious cakes and baked goods — GOLDSTEIN’S BAKERY — Best Baked Goods in Town — 10230 DEXTER BLVD. — TOWNSEND 8-4929.”'},
    {'id': 'X261',
     'shortTitle': 'Detroit Jewish Chronicle, 18 Dec 1936, pp. 5 & 11 — A. Jakubowitz opens Co-operative Bakery, 9404 Oakland Ave., grand opening 19 Dec 1936; “30 years in the baking business” (images read)',
     'title': 'Detroit Jewish Chronicle, 18 December 1936, p. 5 (display ad) and p. 11 (article “A. Jakubowitz Opens New Bakery”) — Co-operative Bakery, 9404 Oakland Ave. near Westminster, grand opening Saturday 19 December 1936 (Bentley Historical Library, djc.1936.12.18.001/5 and /11)',
     'publisher': 'Detroit Jewish Chronicle; Bentley Historical Library, University of Michigan',
     'date': '18 December 1936; page images viewed 26 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djc.1936.12.18.001/5',
     'type': 'newspaper advertisement and article (original page images read)',
     'reliability': 'grade A for Abraham Jakubowitz’s bakery, address and the “30 years” statement; it is context for the household (both Israel Goldstein and Abraham Jakubowitz were Detroit bakers in December 1936) but does not prove siblinghood, which stays probable (strong), not proved.',
     'accessed': '2026-12-26',
     'quote': 'Article (p. 11): “A. JAKUBOWITZ OPENS NEW BAKERY … A. Jakubowitz who is opening a new bakery on Oakland Ave. near Westminster. The grand opening takes place this Saturday, Dec. 19. It will be known as the Co-operative Bakery. Mr. Jakubowitz is a veteran in local baking circles, having spent the last 30 years in the baking business…” Ad (p. 5): “ANNOUNCEMENT! A. JAKUBOWITZ, for 30 Years in the Baking Business, Announces the Grand Opening of the CO-OPERATIVE BAKERY, 9404 Oakland Ave., near Westminster, Saturday December 19th.”'},
    {'id': 'X262',
     'shortTitle': 'Detroit Jewish News, 24 Apr 1987, p. 102 — Carl Goldstein obituary: died 14 Apr 1987; son Stephen, daughter Gretchen Berk; brothers Seymour, Dr. David and Morris Morton; sister Rose Jacobs (OCR)',
     'title': 'Detroit Jewish News, 24 April 1987, p. 102 — obituary “CARL GOLDSTEIN, 70, former Detroiter of Ft. Lauderdale, Fla., died April 14” (Bentley Historical Library, djn.1987.04.24.001/102)',
     'publisher': 'Detroit Jewish News; Bentley Historical Library, University of Michigan',
     'date': '24 April 1987; OCR read 26 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.1987.04.24.001/102',
     'type': 'newspaper obituary (OCR text)',
     'reliability': 'grade A for the newspaper text (OCR); page image not saved locally. Confirms the siblings’ adult names and the Goldstein/Morton name changes.',
     'accessed': '2026-12-26',
     'quote': '“CARL GOLDSTEIN, 70, former Detroiter of Ft. Lauderdale, Fla., died April 14 [1987]. He leaves a son, Stephen of Grosse Pointe Park; a daughter, Gretchen Berk of San Francisco, Calif.; three brothers, Seymour Morton, Dr. David Morton of Boca Raton, Fla., and Morris Morton of Cocoanut Creek, Fla.; a sister, Mrs. Harry (Rose) Jacobs of Southfield; and two grandchildren.”'},
    {'id': 'X263',
     'shortTitle': 'Detroit Jewish News, 3 Jan 2003, p. 112 — Mollie Gelberg obituary (d. 29 Dec 2002): sister of the late Al, Samuel and Maury Jacobs, Rose Mankoff and Goldie Morton (OCR)',
     'title': 'Detroit Jewish News, 3 January 2003, p. 112 — obituary of Mollie Gelberg (d. 29 December 2002), naming her husband Eddy Gelberg, daughters Marie Berlin and Annette Topor, sister Sarah Davis, and the five late siblings (Bentley Historical Library, djn.2003.01.03.001/112)',
     'publisher': 'Detroit Jewish News; Bentley Historical Library, University of Michigan',
     'date': '3 January 2003; OCR read 26 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.2003.01.03.001/112',
     'type': 'newspaper obituary (OCR text)',
     'reliability': 'grade A for the newspaper text (OCR). Confirms the five predeceased siblings of the Jakubowitz family and that Maury, son of Abraham and Dora, used the surname Jacobs.',
     'accessed': '2026-12-26',
     'quote': 'Mollie Gelberg (d. 29 Dec 2002), survived by husband Eddy Gelberg; “sister, Sarah Davis of Southfield … dear sister of the late Al Jacobs, the late Samuel Jacobs, the late Maury Jacobs, the late Rose Mankoff and the late Goldie Morton.”'},
    {'id': 'X264',
     'shortTitle': 'Abraham Jakubowitz unveiling notices, April 1949 — “Abraham Jacobs (Jakubowitz)”, monument 10 April 1949, Machpelah Cemetery (OCR)',
     'title': 'Detroit Jewish News, 1 April 1949, p. 24; Detroit Jewish Chronicle, 1 April 1949, p. 15 and 8 April 1949, p. 15 — unveiling notices for Abraham Jacobs (Jakubowitz), 2 p.m. Sunday 10 April 1949 at Machpelah Cemetery, Rabbi L. (Leo) Goldman officiating',
     'publisher': 'Detroit Jewish News / Detroit Jewish Chronicle; Bentley Historical Library, University of Michigan',
     'date': '1 and 8 April 1949; OCR read 26 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.1949.04.01.001/24',
     'type': 'newspaper notices (OCR text)',
     'reliability': 'grade A for the newspaper text (OCR); adds no new names beyond confirming the family’s use of “Abraham Jacobs (Jakubowitz)” and the Machpelah burial.',
     'accessed': '2026-12-26',
     'quote': '“The family of the late Abraham Jacobs (Jakubowitz) announce the unveiling of a monument in his memory at 2 p.m. Sunday, April 10, at Machpelah Cemetery. Rabbi L. Goldman will officiate.” (DJN 1 Apr 1949 p. 24; DJC 1 Apr 1949 p. 15 and 8 Apr 1949 p. 15, “Rabbi Leo Goldman”).'},
    {'id': 'X265',
     'shortTitle': 'Mendel Jakubowicz of Detroit — separate Jakubowicz family (DJN 10 Oct 1947 p. 18; DJN 7 Jun 1946 p. 6): NOT linked',
     'title': 'Detroit Jewish News, 10 October 1947, p. 18 and 7 June 1946, p. 6 — Mendel Jakubowicz (15855 Northlawn Ave., died 29 September 1947; wife Gitla, son David Jay, sister Mrs. Harry L. Zale; came via Danzig in 1938)',
     'publisher': 'Detroit Jewish News; Bentley Historical Library, University of Michigan',
     'date': '1946, 1947; OCR read 26 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.1947.10.10.001/18',
     'type': 'newspaper obituary and article (OCR text)',
     'reliability': 'grade A for the newspaper text, but the family is NOT linked: no named parent, sibling or town overlaps Abraham or Hannah Jakubowicz; his only named sibling is Mrs. Harry L. Zale. Recorded as a separate Detroit Jakubowicz family (possible distant kin lead only, C).',
     'accessed': '2026-12-26',
     'quote': 'DJN 10 Oct 1947 p. 18: “MENDEL JAKUBOWICZ, 15855 Northlawn Ave., died Sept. 29. Services were held at Kaufman Chapel … He leaves his wife, Gitla; a son, David Jay; and a sister, Mrs. Harry L. Zale. Interment was in Machpelah Cemetery.” DJN 7 Jun 1946 p. 6: Mendel and Gitel Jakubowicz of 15855 Northlawn bought land in Palestine before emigrating; “They later settled in Danzig and were fortunate in coming to this country in 1938”; son David had just been discharged from the Navy.'},
    {'id': 'X266',
     'shortTitle': 'Morton strategy-pass negative searches and blockers (26 Dec 2026) — 1901 Częstochowa act 51 not viewed; Brame and M. A. Jacobs not found; LAC 1920 negative; burial conflict D; no Holocaust victim',
     'title': 'Morton / Goldstein / Jakubowitz negative searches and access record, 26 December 2026 — Szukaj w Archiwach (Imperva challenge), JRI-Poland account wall, JewishGen NOT_LOGGED_IN, Find a Grave/Toledo Brame negatives, 1950 Toledo phone book, Bentley Brame, NARA 1950, LAC passenger lists, AAD other SS-5 negatives, Rebecca Krasner/Krasnow negative, Clover Hill vs Workmen’s Circle conflict, Mendel Jakubowicz unlinked',
     'publisher': 'Research log (NARA AAD; LAC; Bentley Historical Library; Find a Grave; Internet Archive; Szukaj w Archiwach; JRI-Poland; JewishGen)',
     'date': '26 December 2026',
     'url': 'https://aad.archives.gov/aad/series-description.jsp?s=5057&cat=all&bc=sl',
     'type': 'negative-search and access log',
     'reliability': 'negative searches are evidence of not finding, not proof of absence. 1901 Częstochowa marriage act 51 and the children’s birth acts were not viewed (Imperva challenge on Szukaj w Archiwach; JRI-Poland research-account wall; JewishGen login wall). Brame and M. A. Jacobs remain unfound; Israel Goldstein’s 1920 arrival is unconfirmed; Rebecca Krasner/Krasnow is an open lead; the Workmen’s Circle vs Clover Hill burial conflict is unresolved (D); no Holocaust victim is proved to be a relative.',
     'accessed': '2026-12-26',
     'quote': 'Szukaj w Archiwach: Imperva interactive challenge; JRI-Poland: full results require researcher account; JewishGen: 401 NOT_LOGGED_IN; Geneteka: no Częstochowa Jewish parish; Find a Grave Toledo Jewish cemeteries 444322/40628/2402917 and city search: no Brame; Toledo 1950 phone book: 88 Brame hits all Brame Place; NARA 1950: no OCR name match; Bentley: only Abraham’s 1948 obituary naming Mrs. D. Brame of Toledo; LAC passenger lists: “Goldestein” 0, “Israel Goldstein” 7 hits none 1920; AAD NUMIDENT for David G., Seymour, Carl, Morris, Herman, Jonas, Arthur and Goldie: no matching partial records; Israel Goldstein SSN 157241360 rejected homonym (parents Oscar Goldstein and Rebecka Pogadia); Rebecca Krasner/Krasnow: no matching marriage, obituary or Clover Hill burial; Workmens Circle Cemetery (FG 2011) has no Israel Goldstein; Clover Hill (FG 288) lists Israel, Hannah, Herman, Jonas, Carl and Arthur A. Gould; 1901 Częstochowa act 51 and birth acts not viewed.'},
]

for s in c2_sources:
    if s['id'] not in source_ids:
        sources.append(s)
        source_ids.add(s['id'])
    else:
        _upd_source(s['id'], **s)

# ===========================================================================
# 2. Hancock / Lipscombe / Steinbock updates
# ===========================================================================

# --- Sidney A. Hancock: Archobold (WWI draft card), 1900 Soundex, 1918 address
p = _P('H_Sidney')
p['name'] = 'Sidney Archobold Hancock'
p['displayName'] = 'Sidney Archobold Hancock'
p['given'] = 'Sidney Archobold'
_alt_names(p, 'Sidney A. Hancock', 'Sidney Archibald Hancock', 'Sidney Archibold Hancock')
p['summary'] = ('Born in Montana on 19 May 1899, died on his wedding anniversary in Seattle in 1974; a painting contractor, '
                'husband of Violet Lipscombe, and father of Jacqueline, Robert and (according to the 1940/1950 censuses) no John. '
                'His 9 September 1918 WWI draft card names him “Sidney Archobold Hancock” — the middle name documented in a primary record.')
p['notes'] = ('Death certificate gives parents John Hancock and Clarabell Ahnsefeldt. WWI draft registration card (Local Board Division No. 5, Seattle, '
              '9 September 1918, original image read, X237) reads “Sidney Archobold Hancock” (cursive middle name Archobold/Archibold; indexed Archobold; '
              'standard form Archibald), age 19, born May 19 1899, address 2624 Western Ave., Seattle, nearest relative Mrs Clarabell Steinbock at the '
              'same address. The 1900 Soundex card (X239) places the household at 514 Eighth Ave., Helena, ED 25 sheet 1 line 25: John A. (b. Dec 1862, '
              'Massachusetts), Clara E. (b. Feb 1876, Sweden) and Sydney A. (b. May 1899, Montana). The 1920 census index (X245) records Sidney as '
              '“Stepson” of Harry C. Steinbock; the 1910 index lists “Sydney Hancock”, aged 10, as Head in Spokane School District, Lewis and Clark '
              'County, Montana — an unexplained household, image blurred and unread. The 1950 census original sheet (ED 40-59, house 107) shows Sidney, '
              'Violet, son Robert (16) and daughter Jacqueline Ziegler with husband Ernest; no John child. 1940 index lists children Jacqueline A. and '
              'Robert F. — conflict with “Robert S.” on the 1956 marriage record, unresolved. The 1950 sheet marks Jacqueline’s sex “M”/indexes her as '
              'a son while the relationship is daughter — an enumerator/index inconsistency.')
p['story'] = [
    'Sidney Archobold Hancock was born on 19 May 1899 in Montana, the son of John Hancock and Clarabell Ahnsefeldt as recorded on his death certificate (the surname is a phonetic spelling of Ahnfeldt). '
    'His mother was Clara Ahnfeldt, later Clara B. Steinbock, a Swedish immigrant who died in Seattle in 1930. He worked as a painter in construction and lived much of his life at 107 NW 83rd Street in Seattle. '
    'On 9 September 1918, at Local Board Division No. 5 in Seattle, he registered for the World War I draft as “Sidney Archobold Hancock” — age 19, born May 19 1899, living at 2624 Western, Seattle, '
    'an instructor with the Quarter Master (employer “Capt. Paine”, reading uncertain) at West Seattle, and giving his nearest relative as Mrs Clarabell Steinbock of the same address. '
    'The draft card is the first primary record of his middle name: the card and index spell it Archobold (the cursive can also be read Archibold); Archibald is the standard form and the family’s earlier secondary form.',
    'On 6 June 1926 he married Violet M. Lipscombe at her home at 9642 18th Avenue SW, Seattle. He died on 6 June 1974 — their forty-eighth wedding anniversary — at University Hospital. The informant was R. S. Hancock of 616 NW 81st Street.',
    'In 1900 the census Soundex card (H522, Montana roll, page n1231) records John A. Hancock as head of family at 514 Eighth Ave., Helena, Lewis and Clarke County, E.D. 25, sheet 1, line 25: white, born December 1862, age 37, Massachusetts; his wife Clara E. (initial ambiguous) born February 1876, age 24, Sweden; and son Sydney A., born May 1899, age 1, Montana. '
    'The census manuscript page itself has not been viewed, but the Soundex card gives the exact street address and citation. The 1920 census index records Sidney as “Stepson” in the household of Harry C. Steinbock and Clara B. Steinbock, confirming that he was Clara’s son and Harry’s stepson; the 1910 index lists “Sydney Hancock”, age 10, as “Head” in Spokane School District, Lewis and Clark County, Montana — an odd entry in an unidentified, blurred household.',
    'The census households are now read. In 1930 Sidney (indexed Sydney A.) and Violet were alone in Seattle. In 1940 the household held their daughter Jacqueline A. (born about 1931, Washington) and son Robert F. (born about 1934, Washington). The 1950 census sheet for Enumeration District 40-59, house 107, read on the original image, records Sidney Hancock, 51, married, born 1899 in Montana, a contractor in painting working 45 hours; his wife Violet, 51, born 1899 in England, doing bookkeeping for a mail-order house for 40 hours and recorded as a citizen; their son Robert, 16, born 1934 in Washington; their married daughter Jacqueline Ziegler, 19, born 1931 in Washington, a statistical clerk for a telephone company; and her husband Ernest Ziegler, 21, born in Michigan. There is no John Hancock child in either household. The MyHeritage snippet claiming “3 children: John Hancock and 2 other children” is therefore unsupported; a child of that name could only have died or lived elsewhere, and no record of him was found. The sheet’s sex column for Jacqueline appears to read “M” and the index lists her as a son, while the relationship column reads daughter; it is recorded here as an enumerator/index inconsistency, not smoothed over. The 1940 index gives the son’s middle initial as F., while the 1956 marriage record says Robert S. — an unresolved conflict. City-directory index rows list Sidney A. Hancock in Seattle in 1918, 1927, 1931–1938 and 1951–1960 (with Violet M.).'
]
_drop_facts(p, 'Middle name')
_set_fact(p, 'Also named', 'Sidney Archobold Hancock (WWI draft card, 9 September 1918); variants Archibold/Archibald; census indexes give “Sidney A.”', 'high')
_set_fact(p, 'Middle name', 'Archobold as written on the 9 September 1918 WWI draft card (“Sidney Archobold Hancock”, cursive also readable Archibold; indexed Archobold); standard form Archibald. Primary record inspected (X237).', 'high')
_set_fact(p, 'WWI draft card', '9 September 1918, Local Board Division No. 5, Seattle: age 19, born May 19 1899, address 2624 Western, Seattle; native born; occupation Instructor, Quarter Master; employer “Capt. Paine” (reading uncertain); place of employment West Seattle; nearest relative Mrs Clarabell Steinbock, 2624 Western, Seattle (X237).', 'high')
_set_fact(p, '1900 census (Soundex)', 'H522 John A. Hancock, head of family, 514 Eighth Ave., Helena, Lewis and Clarke Co., Montana, ED 25 sheet 1 line 25: John A. b. Dec 1862, age 37, Massachusetts; Clara E. (initial ambiguous) b. Feb 1876, wife, Sweden; Sydney A. b. May 1899, son, age 1, Montana. Soundex card image read; census manuscript not viewed (X239).', 'high')
_set_fact(p, '1920 census', 'Sidney Hancock, parent/spouse Clara B, Seattle, King, Washington, born abt 1900 Montana, relation Stepson (Step Son); same sheet as Harry C. Steinbock (Ancestry index only, X245).', 'medium-high')
_set_fact(p, '1910 census', '“Sydney Hancock”, Spokane School District, Lewis and Clark, Montana, birth 1900 Montana, relation Head — an odd entry in an unidentified household; public preview blurred/unread (index only, X245).', 'low')
_set_fact(p, 'City directories', 'Sidney A. Hancock, Seattle: 1918, 1927 (Violet), 1931–1938 (Violet M.), 1951–1960 (Violet M.) — index rows only, images paywalled (X246).', 'medium')
_add_sources(p, 'X237', 'X239', 'X243', 'X245', 'X246')

# --- John A. Hancock: 1871 manuscript, 1900 Soundex
p = _P('H_John')
p['summary'] = ('Miner; born in Nova Scotia about 1858–1862 (headstone: 14 December 1860), probably a son of Thomas Tyley Hancock and Maria Catherine Salsman '
                'of Wolfville/Greenwich, Kings County; murdered in Helena, Montana on 16 January 1909 after being lured by a decoy note; buried at Forestvale Cemetery. '
                'The 1871 census manuscript (household 53, Wolfville p. 15) and the 1900 Soundex card now support the parentage and Helena household.')
p['notes'] = ('Death, burial and murder documented by primary certificate, burial index and period newspapers. The 1871 census manuscript (LAC image 4396322_00255, '
              'page 15 lines 14–18, household 53) was read on the original image: Maria Hancock, 52, widow, with Jane 24, Charles A. 20, Thomas T. 17 and John 12, '
              'all born Nova Scotia, Church of England. The ages fit Sarah Jane (b. 1847), Charles Albert (b. 1850), Thomas Tyley (b. 1854) and John (b. c. 1858–59), '
              'and the 1909 newspaper names his brothers Thomas of Greenwich and Charles of White Rock; parentage is therefore probable (B+), not proved — no '
              'single record says “son of”, and no Nova Scotia baptism or birth registration has been found. The 1900 U.S. Census Soundex card (H522, page n1231, '
              'original image read) gives John A. Hancock, head of family, at 514 Eighth Ave., Helena, ED 25, sheet 1, line 25, born Dec 1862, age 37, Massachusetts; '
              'wife Clara E. (initial ambiguous; index “Clara C.”), born Feb 1876, Sweden; son Sydney A., born May 1899, Montana. The 1900 manuscript page itself '
              'was not viewed. Birth-year conflict kept: 1858 memorial, 14 Dec 1860 headstone, Dec 1862 Soundex/1900 census, 1859 1871 census, about 1861 age at '
              'death. Birthplace conflict kept: Boston/Massachusetts in his Montana records vs Nova Scotia in census and family-side records. No Nova Scotia baptism seen. '
              'Paulsen’s Salzmann/Salsman genealogy lists only three children and omits John — a caution, not disproof. GRO, Riksarkivet, LOC and FamilySearch remain blocked for their respective items.')
p['story'] = [
    'John A. Hancock married Clara Ahnfeldt at Butte, Silver Bow County, Montana, on 8 June 1898. Their son Sidney A. Hancock was born in Montana on 19 May 1899. John worked as a miner; the Anaconda Standard later recalled that he had been president of the Mount Helena Miners’ Union in 1905, had been a leaser at the Whitlatch mine, and had worked about Helena on and off for twenty-five years.',
    'He died on 16 January 1909 at St. John’s Hospital in Helena of a traumatic fracture of the skull. The state death certificate gives his age as 47, his occupation as miner, his birthplace as “Boston, Mass.,” his residence as 533 South Rodney Street, and his parents as “Do not know”; Clara Hancock was the informant, and he was buried at Forest Vale on 18 January 1909. The Lewis & Clark County burial index records the cause as “MURDERED,” the lot owner as “Mrs John Hancock,” and the plot as Lakeside 64.',
    'Newspapers described a decoy: a note purporting to come from George Sutherland, secretary of the Mount Helena Miners’ Union, asking him to visit a sick friend at St. John’s Hospital. He left home about 10.30 p.m. on 15 January and was found in the snow near the hospital door; the note was a lure. The Tacoma Times, the Oregon Daily Journal, the Butte Miner and the Anaconda Standard covered the killing. A coroner’s inquest ended on 28 January 1909 without a verdict naming the killer; the Billings Gazette headline read “Hancock Murder Mystery Unsolved.”',
    'His headstone at Forestvale reads “John A. / Dec. 14, 1860 / Jan. 16, 1909,” while his Find a Grave memorial gives 1858, the 1900 census and Soundex give December 1862, and the death certificate implies about 1861. The month is December in every version; the year remains unresolved. His birthplace is also unresolved: the 1900 census and death certificate both say Massachusetts or Boston, while the 1871 census and the family-side records point to Nova Scotia.',
    'A Kings County, Nova Scotia scrapbook clipping reprinting the Butte Miner of 17 January 1909 calls him “a brother of Thomas Hancock, Greenwich and Charles Hancock of White Rock,” says he “left home about 30 years ago and found his way to Montana,” and gives his age as 51. Those places fit the family of Thomas Tyley Hancock (1799–1869) and Maria Catherine Salsman (1818–1894) of Wolfville and Greenwich, Kings County, whose children included Charles Albert, Thomas Tyley Jr., Sidney Tyley Thomas, Sarah Jane, Martha Emily and John. The 1871 census manuscript page (LAC, District Kings 189, Wolfville sub-district d, page 15, lines 14–18, household 53, microfilm C-10541, image 4396322_00255) was downloaded and read on the original image: Maria Hancock, 52, widow, with Jane, 24, Charles A., 20, Thomas T., 17, and John, 12, attending school — all born Nova Scotia, Church of England. The married daughters Anna Maria and Martha are absent, as is Sidney (in Australia). The ages fit Sarah Jane (b. 1847), Charles Albert (b. 25 July 1850), Thomas Tyley (b. 23 February 1854) and John (b. c. 1858–59). No record says “son of” and no Nova Scotia baptism or birth registration has been found (the civil registers begin in 1864), so the parentage is probable (strongly supported, B+), not proved. Kenneth S. Paulsen’s Salzmann/Salsman genealogy lists only three children and omits John — a caution, not a disproof.',
    'The 1900 census index is now pinned to an original Soundex card: H522 Hancock, John A. (Head of Family), Vol. 6, E.D. 25, Sheet 1, Line 25, Lewis and Clarke County, Helena, 514 Eighth Ave. — white, Dec. 1862, age 37, born Massachusetts; Clara E. (initial ambiguous; Ancestry indexed “Clara C.”), wife, Feb. 1876, age 24, Sweden, citizenship “NR”; Sydney A., son, May 1899, age 1, Montana (Internet Archive soundex1900mt016, page n1231). The manuscript page itself was not viewed; its occupation, years married and parents’ birthplaces remain unread. The 1871 manuscript’s age 12 (b. 1858–59) fits the 1909 “51 years of age” and Find a Grave’s 1858 better than the headstone’s 14 Dec 1860 or the 1900 census’s Dec 1862; all variants are kept. The 9 September 1918 WWI draft card of his son Sidney spells the middle name Archobold, not Archibald.'
]
_drop_facts(p, 'Parents', '1871 census index', '1900 census index')
_set_fact(p, 'Parents', 'Probable (B+): Thomas Tyley Hancock (1799–1869) and Maria Catherine Salsman (1818–1894), Wolfville/Greenwich, Kings County, Nova Scotia — 1871 census manuscript household 53 (Maria 52 widow, Jane 24, Charles A. 20, Thomas T. 17, John 12) plus the 1909 newspaper naming brothers Thomas and Charles; no record states “son of” and no baptism/birth registration found', 'medium-high')
_set_fact(p, '1871 census manuscript', 'LAC 1871 Census, Kings (189), Wolfville (d), p. 15, household 53, lines 14–18, microfilm C-10541, image 4396322_00255 (original image read): Hancock Maria F 52 widow; Jane F 24; Charles A. M 20; Thomas T. M 17; John M 12 (attending school) — all born N.S., Church of England. LAC item 39371177; age 12 implies birth 1858–59 (X238).', 'high')
_set_fact(p, '1900 census Soundex', 'H522 Hancock, John A. (head), 514 Eighth Ave., Helena, Lewis and Clarke Co., Montana, E.D. 25, sheet 1, line 25: white, Dec 1862, age 37, Massachusetts; Clara E. (or C.), wife, Feb 1876, age 24, Sweden, citizenship NR; Sydney A., son, May 1899, age 1, Montana. Original Soundex card read (X239); census manuscript page not viewed.', 'high')
_set_fact(p, 'Birth/baptism', 'No birth or baptism record found; Nova Scotia civil births online begin 1864. Birth-year conflict kept: 1858 (memorial), 14 Dec 1860 (headstone), Dec 1862 (1900 Soundex/census), 1859 (1871 census), c. 1861 (age 47 at death).', 'open')
_add_sources(p, 'X238', 'X239')

# --- Clara Ahnfeldt: 25 June 1887 Barkåkra departure; 1900 Soundex; Harry Steinbock
p = _P('H_Clarabell')
p['summary'] = ('Swedish-born mother of Sidney A. Hancock; called Clarabell Ahnsefeldt on his death certificate; married John A. Hancock in Butte in 1898, '
                'H. C. (Harry Clark) Steinbock in Helena in 1909, and remarried Steinbock in Bellingham in 1918; died in Seattle in 1930. Probably the '
                'Clara Elise born in Riseberga parish, Skåne, in 1876; an emigration index now dates her departure from Barkåkra to 25 June 1887, for America.')
p['notes'] = ('Parents Carl Ahnfeldt and Anna Anderson/Andersson are named on the 1898, 1909 and 1918 marriage records; “Anna Lindquist” is derivative and '
              'contradicted. Riseberga birth is probable (medium), not certain; no record yet connects the Riseberga child to Carl Ahnfeldt. 26 Dec 2026: '
              'Sweden emigration index (Ancestry collection 61085 record 600034) gives Clara Elise Ahnfeldt, departure 25 June 1887 from Kristianstad (Skåne), '
              'Barkåkra, arrival country Amerika (USA) — the parish of her mother Anna Andersson’s residence; the earlier “c. 1883” arrival inference is superseded. '
              'DDSS re-checks found no Ahnfeldt/Ahnfelt birth 1876–1905, marriage 1860–1910 or death 1876–1910 in Barkåkra/Riseberga, and no marriage of an Anna '
              'Andersson of the right generation there 1876–1892; how Clara acquired “Ahnfeldt” remains unresolved. The 1900 Soundex card gives Clara E. born '
              'February 1876, Sweden, at 514 Eighth Ave., Helena, with John A. and Sydney A. The 1910 and 1920 censuses find her with Harry C. Steinbock; in 1920 '
              'Sidney is indexed as Harry’s stepson. Harry Clark Steinbock’s WWI and WWII draft cards and 10 March 1949 death certificate are recorded on his own '
              'record (H_HarrySteinbock); the certificate names his second/later wife Frances B. Steinbock and mother Martha Rantz against Margaret/Marguerite Kutz '
              'on the 1909/1918 marriage records — conflict kept. Riksarkivet IIIF image host returned HTTP 503; no household-examination image viewed.')
p['story'] = [
    'Sidney A. Hancock’s 1974 death certificate called his mother “Clarabell Ahnsefeldt,” a phonetic spelling of Ahnfeldt. A Washington death certificate for Clara B. Steinbock, who died in Seattle on 24 January 1930 at 1106 Pike Street, gives her birth in Sweden on 17 February 1876, her father as “Ahnfeldt,” her mother as Anna, and her husband as Harry C. Steinbock. She had been in the United States about forty-seven years and was buried at Washelli on 26 January 1930.',
    'Three original marriage records name her parents as Carl Ahnfeldt and Anna Anderson, both Swedish. On 8 June 1898 she married John A. Hancock at Butte, Silver Bow County, Montana; the county license gives her age as 22 and her birthplace as Sweden. After John was murdered in January 1909, she married H. C. Steinbock at Helena on 17 August 1909; that license gives her as Clara Belle Hancock, age 33, widow, daughter of Carl Ahnfeldt and Anna Anderson. On 17 June 1918 Harry C. Steinbock and Mrs Clara B. Steinbock — her third marriage, his second — married again at Bellingham, Whatcom County, Washington; the certificate gives her maiden name as Clara Belle Hancock and again names her parents as Carl Ahnfeldt and Anna Anderson. No source supports “Anna Lindquist,” an error in a derivative MyHeritage index.',
    'The 1900 census Soundex card (H522, Montana, page n1231, image read) places her as Clara E. Hancock, wife, born February 1876, age 24, Sweden, citizenship “NR,” at 514 Eighth Ave., Helena, with John A. and son Sydney A. That February 1876 birth matches the Riseberga child’s 17 February 1876. In 1910 the census finds Harry and Clara Steinbock in Spokane; in 1920 they are in King County, Washington, on the same sheet as Sidney Hancock, whose relationship is indexed as “Stepson.” Harry’s 1917 WWI draft card and 1942 WWII draft card place the household at 2624 Western Ave. and then 1612–30th Ave., Seattle; the 1942 card names his stepson S. A. Hancock at 107 NW 83rd. Harry died at Snohomish on 10 March 1949; his death certificate names his wife Frances B. Steinbock and his mother Martha Rantz, against Margaret/Marguerite Kutz on his 1909 and 1918 marriage records — a conflict kept unresolved.',
    'Her Swedish origin is probably identified, though not proved. Riksarkivet’s open DDSS birth register records one Clara Elise born on 17 February 1876 in Riseberga parish, Kristianstads län, out of wedlock, with no father named. Her mother was Anna Andersson, a maid aged 40 from neighbouring Barkåkra. The previously veiled Swedish emigration index now reads in full: Clara Elise Ahnfeldt, departure 25 June 1887 from Kristianstad (Skåne), Barkåkra, arrival country Amerika (USA). Barkåkra is exactly the parish given for her mother; this is the first record after 1876 that ties the Riseberga child to the name Ahnfeldt and to Barkåkra, and it supersedes the earlier “arrived c. 1883” inference (from the 1930 certificate’s 47 years in the U.S.) — she was 11 on 25 June 1887. The date, forenames, mother’s name and county agree, and the absence of a named father would explain the later surname; no Swedish record connects the Riseberga child to a Carl Ahnfeldt, however, no Ahnfeldt birth, marriage or death was found in DDSS for Barkåkra/Riseberga, and no marriage of an Anna Andersson of the right generation appears there. How Clara acquired “Ahnfeldt” — reputed father, stepfather or assumed name — remains unresolved.'
]
for sp in p.get('spouses', []):
    if sp.get('name', '').startswith('H. C.') or 'Steinbock' in sp.get('name', ''):
        sp['id'] = 'H_HarrySteinbock'
        sp['name'] = 'Harry Clark Steinbock'
        sp['note'] = 'Second husband (married 17 August 1909, Helena, Montana; remarried 17 June 1918, Bellingham, Washington); son of Fredrick (Ford) Steinbock and Margaret/Marguerite Kutz per the marriage records; later wife Frances B. Steinbock survives him in 1949. Separate person record H_HarrySteinbock.'
        sp['confidence'] = 'documented'
_add_sources(p, 'X239', 'X240', 'X245')
_set_fact(p, 'Emigration', 'Clara Elise Ahnfeldt, departure 25 June 1887 from Kristianstad (Skåne), Barkåkra, arrival country Amerika (USA) — Sweden emigration index (Ancestry 61085, record 600034), index only; identity with the Riseberga Clara Elise probable (B), and the name Ahnfeldt still unexplained (X240).', 'medium')
_set_fact(p, '1900 census (Soundex)', '514 Eighth Ave., Helena, E.D. 25, sheet 1, line 25: Clara E. (initial ambiguous) Hancock, wife, born February 1876, age 24, Sweden, citizenship “NR” (original Soundex card read, X239).', 'high')

# --- Harry Clark Steinbock as a separate person
people['H_HarrySteinbock'] = {
    'id': 'H_HarrySteinbock',
    'name': 'Harry Clark Steinbock',
    'displayName': 'Harry Clark Steinbock',
    'given': 'Harry Clark',
    'surname': 'Steinbock',
    'sex': 'M',
    'living': False,
    'generation': 5,
    'line': 'hancock',
    'confidence': 'medium-high',
    'confidenceLevel': 'medium-high',
    'birth': {'date': '1881-03-30', 'display': '30 March 1881', 'place': 'Woodbury, New Jersey'},
    'death': {'date': '1949-03-10', 'display': '10 March 1949', 'place': 'Snohomish, Snohomish County, Washington'},
    'birthPlace': 'Woodbury, New Jersey',
    'deathPlace': 'Snohomish, Snohomish County, Washington',
    'father': None,
    'mother': None,
    'spouses': [{
        'id': 'H_Clarabell', 'name': 'Clara B. (Clarabell) Ahnfeldt', 'date': '17 August 1909; remarried 17 June 1918',
        'place': 'Helena, Montana; Bellingham, Washington',
        'note': 'Married Clara Belle Hancock (widow of John A. Hancock) at Helena on 17 August 1909; remarried her at Bellingham on 17 June 1918. Later wife Frances B. Steinbock survives him in 1949 (death certificate).',
        'status': '', 'confidence': 'documented'}],
    'altNames': ['H. C. Steinbock', 'Harry C. Steinbock'],
    'summary': ('Born 30 March 1881 at Woodbury, New Jersey; truck driver/laundry worker in Seattle in 1917 and Goodwill Industries employee in 1942; '
                'second husband of Clara Ahnfeldt Hancock (married 1909, remarried 1918) and stepfather of Sidney A. Hancock; died at Snohomish, '
                'Washington, on 10 March 1949, survived by his wife Frances B. Steinbock, and was removed to Acacia, Seattle. His death certificate '
                'names his mother Martha Rantz, against Margaret/Marguerite Kutz on his marriage records — conflict kept unresolved.'),
    'story': [
        'Harry Clark Steinbock was born on 30 March 1881 at Woodbury, New Jersey. His 12 September 1917 WWI draft registration card (original image read) '
        'gives him at 2624 Western Ave., Seattle, aged about 36, native born, a truck driver for the “Roxy Wet Wash Laundry” (reading uncertain) at 221 North '
        'Broadway, with his nearest relative Mrs Clarabelle Steinbock at the same address. He had married Clara Belle Hancock, widow of John A. Hancock, at '
        'Helena, Montana, on 17 August 1909, and the couple remarried at Bellingham, Whatcom County, Washington, on 17 June 1918. The 1910 census places them '
        'in Spokane and the 1920 census in King County on the same sheet as Sidney Hancock (indexed as Harry’s stepson).',
        'His 1942 WWII “Old Man’s Draft” card (original image read) records him at 1612–30th Ave., Seattle, age 61, born 30 March 1881 at Woodbury, New Jersey, '
        'employed by Goodwill Industries, and names S. A. Hancock of 107 NW 83rd, Seattle — his stepson Sidney — as the person who will always know his address. '
        'This confirms Sidney’s address by 1942, the same address as the 1950 census and his 1974 death certificate.',
        'Harry died on 10 March 1949 at Snohomish, Snohomish County, Rural Route 3, Washington (State File 5400; Washington State Archives record '
        '05BEE39EEB0F11620585B8A1EC9E3203, original image read). The certificate says he was married, aged 67, a labourer, born 30 March 1881 at Woodbury, '
        'New Jersey, son of Fredrick Steinbock; the informant was his wife Mrs Frances B. Steinbock; removal was on 14 March 1949 to Acacia, Seattle. Frances B. '
        'was evidently a later wife after Clara’s death in 1930. The mother’s maiden name on the death certificate, Martha Rantz, conflicts with Margaret/'
        'Marguerite Kutz named on his 1909 and 1918 marriage records; both are kept and the conflict is unresolved (D). His 1949 obituary and a Find a Grave '
        'memorial were not located.'
    ],
    'facts': [
        {'label': 'Born', 'value': '30 March 1881 · Woodbury, New Jersey (WWII draft card and 1949 death certificate)', 'confidence': 'high'},
        {'label': 'Died', 'value': '10 March 1949 · Snohomish, Snohomish County, Washington, Rural Route 3; State File 5400 (original certificate read); removal 14 March 1949 to Acacia, Seattle', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Clara B. (Clarabell) Ahnfeldt Hancock · 17 August 1909 · Helena, Lewis and Clark County, Montana; remarried 17 June 1918 · Bellingham, Whatcom County, Washington', 'confidence': 'high'},
        {'label': 'Later wife', 'value': 'Frances B. Steinbock, named as wife and informant on the 1949 death certificate (married at death)', 'confidence': 'high'},
        {'label': 'WWI draft card', 'value': '12 September 1917: 2624 Western Ave., Seattle; age about 36; native born; truck driver, “Roxy Wet Wash Laundry” (reading uncertain), 221 North Broadway; nearest relative Mrs Clarabelle Steinbock, 2624 Western Ave. (X242)', 'confidence': 'high'},
        {'label': 'WWII draft card', 'value': '1942: 1612–30th Ave, Seattle; age 61; born 30 March 1881, Woodbury, New Jersey; employer Goodwill Industries; contact S. A. Hancock, 107–NW 83rd, Seattle (X243)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Father Fredrick (Ford) Steinbock; mother’s maiden name Martha Rantz on the 1949 death certificate, versus Margaret/Marguerite Kutz on the 1909 and 1918 marriage records — conflict unresolved (D); born New Jersey', 'confidence': 'medium'},
        {'label': 'Burial', 'value': 'Removed 14 March 1949 to Acacia, Seattle (death certificate); no Find a Grave memorial or obituary located', 'confidence': 'medium'},
    ],
    'sources': ['X242', 'X243', 'X244', 'X34', 'X48', 'X49'],
    'tags': ['hancock', 'steinbock', 'seattle'],
    'portrait': None,
    'notes': 'Separate person record created 26 December 2026 to hold the WWI and WWII draft cards and 1949 death certificate; previously only a name-only spouse chip on Clara. The mother’s name conflict (Martha Rantz vs Margaret/Marguerite Kutz) is kept unresolved; no Find a Grave memorial or obituary was found. Wife Frances B. Steinbock is named only from the public death certificate, not added as a separate person.',
}

# Also make Clara's spouse entry id-consistent (already updated above) and ensure reciprocal
for sp in _P('H_Clarabell').get('spouses', []):
    if sp.get('name') == 'Harry Clark Steinbock':
        sp['id'] = 'H_HarrySteinbock'

# --- Jack W. Lipscombe: Mount View school censuses 1921–1926
p = _P('H_Jack')
p['notes'] = (p.get('notes', '') + ' 26 Dec 2026: five Mount View School District 120 (Highline) school census records, 1921, 1922, 1923, 1925 and 1926, '
              'name Jack W. Lipscombe as child of Charles and Sarah Lipscombe living on R.F.D. 4. DOB as written: July 4 1914 (1921), July 3 1913 (1922), '
              'July 3 1914 (1923, 1925, 1926); the 1923 record is indexed “Charles” because the child is entered under the father’s name, but DOB July 3 1914 '
              'shows it is the same child. The obituary/Find a Grave date is July 3 1914. City-directory index rows list Jack W. Lipscombe in Washington '
              '1932, 1934, 1935, 1951 (Betty J.), 1953 (“Jo”) and Texas 1962 (Jo H.). A separate older Seattle family spelled the name Lipscomb (no e).')
p['story'] = list(p.get('story', []))
p['story'].append(
    'The Mount View School District 120 (Highline) school censuses add five primary records. In 1921 his parent/guardian is Charles Lipscombe, the child '
    'Jack W. Lipscombe, with DOB written July 4 1914 and address R.F.D. 4; in 1922 the parent is Sarah A. Lipscombe, child Jack W., with DOB written July 3 '
    '1913 and the signature Charles Lipscombe; in 1923 the parents are Chas./Sarah Lipscombe and the child is written “Charles” with DOB July 3 1914 — the '
    'same child entered under his father’s name, which is why the 1923 record is indexed “Charles”; in 1925 parent Sarah Lipscombe and child Jack W. with DOB July 3 '
    '1914; in 1926 parents Chas./Sarah Lipscombe and child Jack with DOB July 3 1914, 38 weeks, R.F.D. No 4. The 1922 and 1921 dates are small enumerator '
    'slips; July 3 1914 agrees with his obituary and Find a Grave.'
)
_set_fact(p, 'School census', 'Mount View School District 120 (Highline), King County, WA: 1921 (parent Charles; Jack W.; DOB July 4 1914), 1922 (parent Sarah A.; Jack W.; DOB July 3 1913), 1923 (parents Chas/Sarah; child written “Charles”, DOB July 3 1914 — same child, indexed under father’s name), 1925 (parent Sarah; Jack W.; DOB July 3 1914), 1926 (parents Chas/Sarah; Jack; DOB July 3 1914) — all at R.F.D. 4; images read (X241).', 'high')
_add_sources(p, 'X186', 'X241', 'X246')

# --- Florence Maud Lipscombe: Bacon spouse + artifact source X74
p = _P('H_FlorenceMaud')
if not p.get('spouses'):
    p['spouses'] = []
if not any('Bacon' in (s.get('name') or '') for s in p['spouses']):
    p['spouses'].append({'name': 'S. E. Bacon', 'date': '17 February 1917', 'place': 'Orchard, Kitsap County, Washington',
                         'note': 'Kitsap County Certificate of Marriage No. 1308; both of King County; officiant J. H. Byrne, Justice of the Peace; filed 23 March 1917. The certificate gives the groom’s initials only; later life not traced (X74).',
                         'status': '', 'confidence': 'documented'})
p['notes'] = 'Marriage certificate No. 1308 gives the groom’s initials only (S. E. Bacon); both parties of King County, married at Orchard, Kitsap County, 17 February 1917 by J. H. Byrne, Justice of the Peace, filed 23 March 1917. Original certificate image re-read 26 December 2026. Later life not traced.'
p['story'] = [
    s if 'S. E. Bacon' not in s else s.replace('On 17 February 1917 Florence Lipscombe married S. E. Bacon at Orchard, Kitsap County, Washington. Both gave their residence as King County, and the certificate was filed on 23 March 1917.',
                                               'On 17 February 1917 Florence Lipscombe married S. E. Bacon at Orchard, Kitsap County, Washington (Certificate of Marriage No. 1308). Both gave their residence as King County, the officiant was J. H. Byrne, Justice of the Peace, and the certificate was filed on 23 March 1917 (original certificate image re-read 26 December 2026).')
    for s in p.get('story', [])
]
for f in p.get('facts', []):
    if f.get('label') == 'Married':
        f['value'] = 'S. E. Bacon · 17 February 1917 · Orchard, Kitsap County, Washington (Certificate No. 1308; officiant J. H. Byrne, Justice of the Peace; filed 23 March 1917)'
_add_sources(p, 'X74')

# --- Winifred Geraldine Lipscombe Fix: certificate re-read (already documented; note only)
p = _P('H_Winifred')
p['notes'] = (p.get('notes', '') + ' Original King County Certificate No. 97094 (licence 23 July 1926; married 25 July 1926 at Highland Park M.E. Church; '
              'witnesses Charles Lipscombe and Sarah Anne Lipscombe; officiant William C. Bowman; filed 30 July 1926) re-read on the image 26 December 2026 (X73).')
p['story'] = [
    s if 'Highland Park M.E. Church' not in s else s.replace('On 25 July 1926 Winifred Geraldine Lipscombe married Leo Fix at Highland Park M.E. Church in King County, Washington.',
                                                             'On 25 July 1926 Winifred Geraldine Lipscombe married Leo Fix at Highland Park M.E. Church in King County, Washington (King County Certificate No. 97094; licence 23 July 1926; filed 30 July 1926).')
    for s in p.get('story', [])
]
for f in p.get('facts', []):
    if f.get('label') == 'Married':
        f['value'] = 'Leo Fix (1 July 1902 – 16 September 1988) · 25 July 1926 · Highland Park M.E. Church, King County, Washington (Certificate No. 97094; licence 23 July 1926; officiant William C. Bowman; filed 30 July 1926)'
        f['confidence'] = 'high'
_add_sources(p, 'X73')

# ===========================================================================
# 3. Boyer / Nunnold / Marsal / deep ancestry updates
# ===========================================================================

# --- Henry Nunnold (I016)
p = _P('I016')
p['father'] = 'I_NunoldJohannes'
p['mother'] = 'I026'
p['birth'] = {'date': '1840-08-08', 'display': '8 August 1840 (Hornbach compilation; U.S. records and tombstone say 1841)', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'}
p['birthPlace'] = 'Hornbach, Palatinate (Pfalz), Bavaria (compiled source; U.S. records say 1841)'
p['summary'] = ('Born 8 August 1840 at Hornbach in the Palatinate per Blum’s Einwohner von Hornbach (U.S. records and his tombstone round this to 1841); '
                'son of Johannes Nunold (b. 1812 Hornbach, Schreiner) and Anna Maria Dietrich (b. 30 March 1813 Hanviller), married 10 March 1840 at Hornbach '
                '(compiled-source grade B+ / probable). Lived and died in Rochester, New York (27 May 1896), buried Holy Sepulchre Cemetery Sec. F Lot 98 '
                'Space 4N with Anna Maria Nunnold (1813–1896); husband of Mary A. Schneider; father of Henry B., Jacob Anthony, John Anthony, Mary Frances, '
                'Theresa Maria, Joseph Jacob and Charles Andrew. The other Rochester Nunnolds are his first cousins, not his siblings.')
p['notes'] = ('26 Dec 2026: parents identified in John Georg Blum, Einwohner von Hornbach 1798–1875 (FS item 678767, OCR pp. 263–265, 79), grade B+ / probable: '
              'Johannes Nunold, Schreiner zu Hornbach, b. 1812 Hornbach, son of Heinrich Nunold (b. 1771–1846) and Barbara Koch (b. 1773–1853), married '
              '10 March 1840 at Hornbach Anna Maria Dietrich, b. 30 March 1813 Hanviller, daughter of Johann Dietrich (b. 1775) and Magdalena Meyer (1775–1839); '
              'their son Johann Heinrich was born 8 August 1840 at Hornbach. This matches the US “Henry Nunnold, 1841 – 27 May 1896” and the grave of Anna Maria '
              'Nunnold (1813 – 18 Aug 1896, mother) in Holy Sepulchre Sec. F Lot 98, and confirms the Merkel “John Nunnold & Anna Maria Dietrich” attribution '
              '(previously dismissed as unsourced conflict). The other Rochester Nunnolds — Catherine Nunnold Kolb, Maria Nunnold Fuchs, Jacob, Peter and '
              'Heinrich (b. 1829) — are children of Johann Heinrich Nunold (b. 23 Oct 1799 Hornbach) and Anna Maria Bickel (b. 30 May 1802 Hornbach), married '
              '16 August 1824: Henry’s uncle and aunt, so first cousins, not siblings. Original Hornbach parish/civil registers were NOT viewed; the book page '
              'images were not viewed (OCR only); grade remains B+ / probable, not an A-grade original act. Find a Grave 172767952/172767959 and Merkel F5813/F5844 '
              'corroborate. Wife Mary A. Schneider (1848 – 2 Aug 1932). Holy Sepulchre interment index 1871–1883 lists Joseph Nunold 1881 (infant son).')
p['story'] = [
    'Henry Nunnold — Johann Heinrich in the Hornbach book — was born on 8 August 1840 at Hornbach in the Palatinate and died in Rochester, New York, on 27 May 1896, aged 55 by his U.S. records (which round his birth year to 1841). He is buried in Section F, Lot 98, Space 4N of Holy Sepulchre Cemetery, Rochester, the same lot as Anna Maria Nunnold (1813 – 18 August 1896, Space 7N), whose Find a Grave memorial lists him as her son. He married Mary A. Schneider (1848 – 2 August 1932, Space 5N); their children were Henry B. (1870–1952), Jacob Anthony (1871–1945), John Anthony (1873–1943), Mary Frances Brown (1877–1941), Theresa Maria (1879–1933), Joseph Jacob (1881, infant) and Charles Andrew (1885–1960). The Holy Sepulchre interment index 1871–1883 records “NUNOLD, JOSEPH 5915 1881”, matching the infant.',
    'The parentage wall is broken, at compiled-source grade, by John Georg Blum’s Einwohner von Hornbach 1798–1875 (FamilySearch Digital Library item 678767, read as OCR text through the public search-inside endpoint; the book’s page images were not viewed). Page 265 lists “NUNOLD Johannes, Schreiner zu Hornbach, *1812 in Hornbach, Sohn von Heinrich NUNOLD und Barbara KOCH von Hombach; oo 10 Mär 1840 in Hornbach DIETRICH Anna Maria, *30 Mär 1813 in Hanviller, Tochter von Johann DIETRICH und Magdalena MEYER von Hanviller; Johann Heinrich *8 Aug 1840 in Hombach.” This is a strong multi-point convergence: the 1840 birth year (rounded to 1841 in America), the exact 1813 birth year of the Anna Maria Nunnold buried as his mother in the Holy Sepulchre lot, and the Merkel family-tree attribution to “John Nunnold and Anna Maria Dietrich,” which had been dismissed as unsourced and is now explained as a real Hornbach couple. It is still not an original register naming Henry as son, so the identification is rated B+ / probable, not proved.',
    'The earlier generations follow from the same book. Johannes Nunold (b. 1812) was the son of Heinrich Nunold (b. 10 June 1771 at Hornbach, d. 23 March 1846), a Zimmermann und Kalkbrenner, and his second wife Barbara Koch (b. 5 February 1773 at Eschviller, d. 2 January 1853), daughter of Mathias Koch and Katharina Schmidt, married 1 August 1802; Heinrich’s first wife Anna Maria Strempel (d. 2 November 1801) was the mother of Johann Heinrich Nunold (b. 23 October 1799). Heinrich was the son of Johannes Balthasar Nunold, Schulmeister zu Hornbach, and Elisabetha Katharina Kühn. Anna Maria Dietrich (b. 30 March 1813 at Hanviller, d. 18 August 1896 at Rochester) was the daughter of Johann Dietrich, an Ackersmann of Hanviller (b. 1775), and Magdalena Meyer (b. 1775 at Hanviller, d. 2 December 1839), daughter of Georg Meyer (Taglöhner) and Magdalena Henrich.',
    'The other Rochester Nunnolds are his first cousins, not his siblings. Johann Heinrich Nunold (b. 23 October 1799 at Hornbach, a Leinenweber, son of Heinrich Nunold and Anna Maria Strempel) married Anna Maria Bickel (b. 30 May 1802 at Hornbach, daughter of Johann Georg Bickel, Ackersmann (b. Feb 1761 Bebelsheim, d. 8 Aug 1835) and Anna Barbara Homberg (b. 1763, d. 18 Nov 1837), married 16 August 1824 at Hornbach). Their children were Anna Maria Catharina (5 Dec 1824 = Catherine Nunnold Kolb), Maria Dorothea (6 Mar 1827 = Maria Nunnold Fuchs), Heinrich (18 Oct 1829), Charlotta (1832–1837), Jacob (14 Sep 1834 = Jacob Nunnold), Nicolaus (1837–1843), Dorothea (1839), Elisabetha (1841), Peter (16 Dec 1843 = Peter Nunnold), Louisa (1846–1847) and Daniel (1848–1851). This also corrects the WikiTree data that placed Anna Maria Bickel in Kleinsteinhausen: the book gives Hornbach. Peter Nunnold’s son Louis’s St. Joseph baptism (1870) names Peter “from Neuhornbach, Pfalz, Bavaria,” consistent with the same Hornbach family. A possible earlier generation — Johann Nikolaus Nunold (d. 9 March 1775 Hornbach) and Anna Maria Portscheler (d. 8 January 1768), with children Magdalena (b. 1758), Georg (b. 1763) and Catharina Barbara — appears on page 265 with no stated link to Johannes Balthasar and is recorded only as a possible lead, not attached.'
]
p['facts'] = [
    {'label': 'Born', 'value': '8 August 1840 · Hornbach, Palatinate (Pfalz), Bavaria — Blum, Einwohner von Hornbach, OCR p. 265; U.S. records and tombstone give 1841', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '27 May 1896 · Rochester, Monroe Co., New York', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 4N (Find a Grave 172767959)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Probable (B+): Johannes Nunold (b. 1812 Hornbach, Schreiner) and Anna Maria Dietrich (b. 30 March 1813 Hanviller), married 10 March 1840 at Hornbach — compiled Ortssippenbuch OCR (Blum pp. 263–265), corroborated by Find a Grave and Merkel; original Hornbach registers not viewed', 'confidence': 'medium-high'},
    {'label': 'Paternal grandparents', 'value': 'Heinrich Nunold (b. 10 June 1771 Hornbach, d. 23 March 1846), Zimmermann und Kalkbrenner, and Barbara Koch (b. 5 February 1773 Eschviller, d. 2 January 1853), married 1 August 1802 at Hornbach — compiled source', 'confidence': 'medium-high'},
    {'label': 'Paternal great-grandparents', 'value': 'Johannes Balthasar Nunold, Schulmeister zu Hornbach, and Elisabetha Katharina Kühn (no dates in the book) — compiled source; possible earlier generation (Johann Nikolaus Nunold & Anna Maria Portscheler) not linked', 'confidence': 'medium'},
    {'label': 'Maternal grandparents', 'value': 'Johann Dietrich, Ackersmann zu Hanviller (b. 1775), and Magdalena Meyer (b. 1775 Hanviller, d. 2 December 1839), daughter of Georg Meyer (Taglöhner) and Magdalena Henrich — compiled source', 'confidence': 'medium-high'},
    {'label': 'Cousins, not siblings', 'value': 'Catherine Nunnold Kolb (b. 5 Dec 1824), Maria Nunnold Fuchs (b. 6 Mar 1827), Heinrich (b. 18 Oct 1829), Jacob (b. 14 Sep 1834) and Peter (b. 16 Dec 1843) are children of Johann Heinrich Nunold (b. 23 Oct 1799) and Anna Maria Bickel (b. 30 May 1802), married 16 Aug 1824 — Henry’s first cousins', 'confidence': 'medium-high'},
    {'label': 'Wife', 'value': 'Mary A. Schneider · 1848 – 2 August 1932 (buried with him, Space 5N)', 'confidence': 'high'},
    {'label': 'Children', 'value': 'Henry B. (1870–1952), Jacob Anthony (1871–1945), John Anthony (1873–1943), Mary Frances Brown (1877–1941), Theresa Maria (1879–1933), Joseph Jacob (1881, infant), Charles/Andrew Carl (1885–1960)', 'confidence': 'high'},
]
_add_sources(p, 'X247', 'X253', 'X255')

# --- Anna Maria Nunnold -> Anna Maria Dietrich (I026)
p = _P('I026')
p['name'] = 'Anna Maria Dietrich (Nunnold)'
p['displayName'] = 'Anna Maria Dietrich'
p['given'] = 'Anna Maria'
p['surname'] = 'Dietrich'
p['altNames'] = ['Anna Maria Nunnold', 'Anna Maria Nunold', 'Anna Maria Dietrich Nunold']
p['confidence'] = 'medium-high'
p['birth'] = {'date': '1813-03-30', 'display': '30 March 1813', 'place': 'Hanviller, Moselle, France'}
p['birthPlace'] = 'Hanviller, Moselle, France'
p['death'] = {'date': '1896-08-18', 'display': '18 August 1896', 'place': 'Rochester, Monroe County, New York'}
p['deathPlace'] = 'Rochester, Monroe County, New York'
p['father'] = 'I_DietrichJohann'
p['mother'] = 'I_MeyerMagdalena1775'
p['spouses'] = [{'id': 'I_NunoldJohannes', 'name': 'Johannes Nunold', 'date': '10 March 1840', 'place': 'Hornbach, Palatinate (Pfalz)',
                 'note': 'Married 10 March 1840 at Hornbach per Blum, Einwohner von Hornbach; mother of Johann Heinrich (Henry) Nunnold, b. 8 August 1840.', 'status': '', 'confidence': 'medium-high'}]
p['summary'] = ('Anna Maria Dietrich (the “Anna Maria Nunnold” of the Holy Sepulchre grave), born 30 March 1813 at Hanviller, died 18 August 1896 at Rochester; '
                'daughter of Johann Dietrich (b. 1775) and Magdalena Meyer (1775–1839); wife of Johannes Nunold (married 10 March 1840 at Hornbach) and mother '
                'of Henry (Johann Heinrich) Nunnold (1841–1896). She is NOT the mother of the 1799-family’s children — those are the children of Johann Heinrich '
                'Nunold (b. 1799) and Anna Maria Bickel (b. 1802). Buried Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 7N.')
p['notes'] = ('26 Dec 2026: identified as Anna Maria Dietrich, b. 30 March 1813 Hanviller (Moselle), d. 18 August 1896 Rochester; wife of Johannes Nunold '
              '(m. 10 March 1840 Hornbach); daughter of Johann Dietrich and Magdalena Meyer; mother of Henry Nunnold (1841–1896). Compiled-source grade B+ / '
              'probable (Blum, Einwohner von Hornbach pp. 79, 265; Find a Grave 172767952; Merkel F5813/F5844). The earlier wording that she might be mother '
              'of the whole Hornbach/Neuhornbach sibling group is withdrawn: the other Rochester Nunnolds are children of Johann Heinrich Nunold (1799) and '
              'Anna Maria Bickel (1802). Her exact 1813 birth year matches the grave; the original Hornbach registers were not viewed.')
p['story'] = [
    'Anna Maria Nunnold (1813 – 18 August 1896) lies in Section F, Lot 98, Space 7N of Holy Sepulchre Cemetery, Rochester, in the same family lot as Henry Nunnold (1841–1896, Space 4N), Mary A. Schneider Nunnold (1848–1932, Space 5N) and four of Henry’s children. Her Find a Grave memorial (172767952) gives 1813 – 18 August 1896 and lists Henry Nunnold as her child.',
    'The Hornbach Ortssippenbuch identifies her as Anna Maria Dietrich, born 30 March 1813 at Hanviller, daughter of Johann Dietrich, an Ackersmann of Hanviller (b. 1775), and Magdalena Meyer (b. 1775 at Hanviller, d. 2 December 1839), daughter of Georg Meyer and Magdalena Henrich. On 10 March 1840 she married Johannes Nunold, a Schreiner (carpenter) of Hornbach born in 1812, son of Heinrich Nunold and Barbara Koch. Their son Johann Heinrich was born at Hornbach on 8 August 1840 — the Henry Nunnold of Rochester, whose American records round the year to 1841. The exact 1813 year on the grave and the shared lot corroborate the match; the identification is compiled-source grade B+ / probable, since no original Hornbach register was read.',
    'She is not the mother of the 1799-family’s children. Johann Heinrich Nunold (b. 23 October 1799, son of Heinrich Nunold and Anna Maria Strempel) married Anna Maria Bickel (b. 30 May 1802, daughter of Johann Georg Bickel and Anna Barbara Homberg) on 16 August 1824 at Hornbach; their children — Catherine Nunnold Kolb, Maria Nunnold Fuchs, Heinrich, Jacob and Peter among them — were Henry’s first cousins. The earlier Merkel-tree conflict is therefore resolved: “John Nunnold and Anna Maria Dietrich” is a real couple, the parents of Henry (b. 1840/1841), while the 1799 family is his uncle’s.'
]
p['facts'] = [
    {'label': 'Born', 'value': '30 March 1813 · Hanviller, Moselle, France (Blum, Einwohner von Hornbach p. 79/265; grave gives 1813)', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '18 August 1896 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
    {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 7N (Find a Grave 172767952)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Johann Dietrich, Ackersmann zu Hanviller (b. 1775), and Magdalena Meyer (b. 1775 Hanviller, d. 2 December 1839), daughter of Georg Meyer (Taglöhner) and Magdalena Henrich — compiled source', 'confidence': 'medium-high'},
    {'label': 'Husband', 'value': 'Johannes Nunold (b. 1812 Hornbach), Schreiner, married 10 March 1840 at Hornbach — compiled source', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'Henry (Johann Heinrich) Nunnold, b. 8 August 1840 Hornbach, d. 27 May 1896 Rochester — compiled source plus Find a Grave family link and grave', 'confidence': 'medium-high'},
    {'label': 'Not the 1799 family’s mother', 'value': 'The children of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802) are Henry’s first cousins, not Anna Maria Dietrich’s children', 'confidence': 'medium-high'},
]
_add_sources(p, 'X247', 'X253', 'X194')

# --- Rochester cousins: Catherine, Jacob, Maria, Peter
for pid, book_birth, fg_birth, story_head in [
    ('I_CatherineNunnoldKolb', '5 December 1824', '2 December 1824', 'daughter of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802)'),
    ('I_MariaNunnoldFuchs', '6 March 1827', '6 March 1828', 'daughter of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802)'),
    ('I_JacobNunnold', '14 September 1834', '14 September 1834', 'son of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802)'),
    ('I_PeterNunnold', '16 December 1843', '1843/44', 'son of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802)'),
]:
    c = _P(pid)
    c['father'] = 'I_NunoldJohannHeinrich1799'
    c['mother'] = 'I_NunoldAnnaMariaBickel'
    c['confidence'] = 'medium-high'
    c['birthPlace'] = 'Hornbach, Palatinate (Pfalz), Bavaria'
    if pid == 'I_CatherineNunnoldKolb':
        c['birth'] = {'date': '1824-12-05', 'display': '5 December 1824 (Hornbach book; grave says 2 December 1824 — conflict kept)', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'}
        c['summary'] = ('First cousin of Henry Nunnold (1841–1896), not his sister: daughter of Johann Heinrich Nunold (b. 23 Oct 1799 Hornbach) and Anna Maria Bickel '
                        '(b. 30 May 1802 Hornbach), married 16 August 1824. Born 5 December 1824 at Hornbach per the book (grave “2 Dec 1824”, aged 58y 19d, implies 2 Dec 1824); '
                        'died 21 December 1882 at Rochester; buried Holy Sepulchre Cemetery, Sec. 9 East, Plot 127; wife of Jakob Kolb (1827–1890).')
        c['story'] = [
            'Catherine Nunnold Kolb, born 5 December 1824 at Hornbach per Blum’s Einwohner von Hornbach (the grave says 2 December 1824 and aged 58y 19d; both dates are kept), died 21 December 1882 and is buried in Section 9 East, Plot 127 of Holy Sepulchre Cemetery, Rochester. Her stone reads “Catherine, wife of Jacob; d 21 Dec 1882 aged 58y 19d.”',
            'The Hornbach book makes her a daughter of Johann Heinrich Nunold (b. 23 October 1799 at Hornbach, a Leinenweber) and Anna Maria Bickel (b. 30 May 1802 at Hornbach), married 16 August 1824 at Hornbach — so she is a first cousin of Henry Nunnold (1841–1896), not his sister. The compiled-source link is rated B+ / probable; no original Hornbach register was viewed.'
        ]
        c['facts'] = [
            {'label': 'Born', 'value': '5 December 1824 · Hornbach (Hornbach book) / 2 December 1824 (grave, aged 58y 19d) — conflict kept', 'confidence': 'medium-high'},
            {'label': 'Died', 'value': '21 December 1882 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
            {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Plot 127 (Find a Grave 69270075)', 'confidence': 'high'},
            {'label': 'Parents', 'value': 'Johann Heinrich Nunold (b. 23 October 1799 Hornbach) and Anna Maria Bickel (b. 30 May 1802 Hornbach), married 16 August 1824 — compiled source', 'confidence': 'medium-high'},
            {'label': 'Spouse', 'value': 'Jakob (Jacob) Kolb, 1827–1890', 'confidence': 'medium-high'},
            {'label': 'Relationship', 'value': 'First cousin of Henry Nunnold (1841–1896), not sister', 'confidence': 'medium-high'},
        ]
    elif pid == 'I_MariaNunnoldFuchs':
        c['birth'] = {'date': '1827-03-06', 'display': '6 March 1827 (Hornbach book; Find a Grave says 6 March 1828 — conflict kept)', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'}
        c['summary'] = ('First cousin of Henry Nunnold (1841–1896), not his sister: daughter of Johann Heinrich Nunold (b. 23 Oct 1799 Hornbach) and Anna Maria Bickel '
                        '(b. 30 May 1802 Hornbach), married 16 August 1824. Born 6 March 1827 at Hornbach per the book (Find a Grave 6 March 1828 — kept); died 29 July 1882 '
                        'at Rochester; buried Holy Sepulchre Cemetery, Sec. 9 East, Lot 143, 5N; wife of Ludwig “Lui” Fuchs (1833–1866), married 1856.')
        c['story'] = [
            'Maria Nunnold Fuchs, born 6 March 1827 at Hornbach per Blum’s Einwohner von Hornbach (Find a Grave gives 6 March 1828 — a conflict kept), died 29 July 1882 and is buried in Section 9 East, Lot 143, 5N of Holy Sepulchre Cemetery, Rochester. She married Ludwig “Lui” Fuchs (1833–1866) in 1856.',
            'The Hornbach book makes her a daughter of Johann Heinrich Nunold (b. 23 October 1799 at Hornbach) and Anna Maria Bickel (b. 30 May 1802 at Hornbach), married 16 August 1824 — a first cousin of Henry Nunnold (1841–1896), not his sister. The compiled-source link is rated B+ / probable; no original Hornbach register was viewed.'
        ]
        c['facts'] = [
            {'label': 'Born', 'value': '6 March 1827 · Hornbach (Hornbach book) / 6 March 1828 (Find a Grave) — conflict kept', 'confidence': 'medium-high'},
            {'label': 'Died', 'value': '29 July 1882 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
            {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 143, 5N (Find a Grave 144847835)', 'confidence': 'high'},
            {'label': 'Parents', 'value': 'Johann Heinrich Nunold (b. 23 October 1799 Hornbach) and Anna Maria Bickel (b. 30 May 1802 Hornbach), married 16 August 1824 — compiled source', 'confidence': 'medium-high'},
            {'label': 'Spouse', 'value': 'Ludwig “Lui” Fuchs (1833–1866), married 1856', 'confidence': 'medium'},
            {'label': 'Relationship', 'value': 'First cousin of Henry Nunnold (1841–1896), not sister', 'confidence': 'medium-high'},
        ]
    elif pid == 'I_JacobNunnold':
        c['birth'] = {'date': '1834-09-14', 'display': '14 September 1834', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'}
        c['summary'] = ('First cousin of Henry Nunnold (1841–1896), not his brother: son of Johann Heinrich Nunold (b. 23 Oct 1799 Hornbach) and Anna Maria Bickel '
                        '(b. 30 May 1802 Hornbach), married 16 August 1824. Born 14 September 1834 at Hornbach per the book; died 5 May 1888 at Rochester; buried Holy '
                        'Sepulchre Cemetery, Sec. 9 East, Lot 126, 4N; married Helena Nied at St. Joseph on 22 January 1856; children Jacob John, Louis E., Catherine, Anna and George.')
        c['story'] = [
            'Jacob Nunnold, born 14 September 1834 at Hornbach per Blum’s Einwohner von Hornbach, died 5 May 1888 and is buried in Section 9 East, Lot 126, 4N of Holy Sepulchre Cemetery, Rochester. He married Helena Nied at St. Joseph on 22 January 1856; their children were Jacob John (1859), Louis E. (1862), Catherine (1864), Anna (1869–1872) and George (1873–1876).',
            'The Hornbach book makes him a son of Johann Heinrich Nunold (b. 23 October 1799 at Hornbach) and Anna Maria Bickel (b. 30 May 1802 at Hornbach), married 16 August 1824 — a first cousin of Henry Nunnold (1841–1896), not his brother. The compiled-source link is rated B+ / probable; no original Hornbach register was viewed. Louis E. and Jacob J. Nunnold, his sons, kept a clothing store, Nunnold Bros, at 113–115 Fall Street, Seneca Falls, in 1894.'
        ]
        c['facts'] = [
            {'label': 'Born', 'value': '14 September 1834 · Hornbach, Palatinate (Hornbach book; matches Find a Grave 14 September 1834)', 'confidence': 'medium-high'},
            {'label': 'Died', 'value': '5 May 1888 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
            {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 126, 4N (Find a Grave 144499413)', 'confidence': 'high'},
            {'label': 'Parents', 'value': 'Johann Heinrich Nunold (b. 23 October 1799 Hornbach) and Anna Maria Bickel (b. 30 May 1802 Hornbach), married 16 August 1824 — compiled source', 'confidence': 'medium-high'},
            {'label': 'Spouse', 'value': 'Helena Nied, married 22 January 1856 at St. Joseph', 'confidence': 'medium'},
            {'label': 'Children', 'value': 'Jacob John (1859), Louis E. (1862), Catherine (1864), Anna (1869–1872), George (1873–1876)', 'confidence': 'medium'},
            {'label': 'Relationship', 'value': 'First cousin of Henry Nunnold (1841–1896), not brother', 'confidence': 'medium-high'},
        ]
    else:
        c['birth'] = {'date': '1843-12-16', 'display': '16 December 1843 (Hornbach book; Find a Grave 1843/44)', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'}
        c['summary'] = ('Civil War veteran of Co. D, 54th New York Infantry; first cousin of Henry Nunnold (1841–1896), not his brother: son of Johann Heinrich Nunold '
                        '(b. 23 Oct 1799 Hornbach) and Anna Maria Bickel (b. 30 May 1802 Hornbach), married 16 August 1824. Born 16 December 1843 at Hornbach per the book '
                        '(Find a Grave 1843/44); died 17 January 1875 at Rochester; buried Holy Sepulchre Cemetery, Sec. 9 East, Lot 127, grave 1 north; his son Louis’s '
                        'St. Joseph baptism (1870) names Peter “from Neuhornbach, Pfalz, Bavaria.”')
        c['story'] = [
            'Peter Nunnold (born 16 December 1843 at Hornbach per Blum’s Einwohner von Hornbach; Find a Grave gives 1843/44 — died 17 January 1875, aged 31) served in Company D, 54th New York Infantry during the Civil War, enlisting at Rochester on 26 July 1864 and being discharged there on 10 November 1864. He is buried in Section 9 East, Lot 127, grave 1 north of Holy Sepulchre Cemetery, Rochester. The Holy Sepulchre interment index 1871–1883 records “NUNNOLD, PETER 1886 1875.” His son Louis Nunnold (8 May 1870 – 17 February 1876) was baptized at St. Joseph Roman Catholic Church on 15 May 1870; the baptism transcription on Louis’s memorial names his father Peter Nunold and his mother Katharina Remmel, both “from Neuhornbach, Pfalz, Bavaria” and “Schifferstadt, Pfalz, Bavaria” respectively. That record ties the Rochester Nunnolds to Neuhornbach and the Hornbach family.',
            'The Hornbach book makes him a son of Johann Heinrich Nunold (b. 23 October 1799 at Hornbach) and Anna Maria Bickel (b. 30 May 1802 at Hornbach), married 16 August 1824 — a first cousin of Henry Nunnold (1841–1896), not his brother. The compiled-source link is rated B+ / probable; no original Hornbach register was viewed.'
        ]
        c['facts'] = [
            {'label': 'Born', 'value': '16 December 1843 · Hornbach (Hornbach book; Find a Grave 1843/44)', 'confidence': 'medium-high'},
            {'label': 'Died', 'value': '17 January 1875 · Rochester, Monroe Co., New York (aged 31)', 'confidence': 'high'},
            {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 127, grave 1 north (Find a Grave 119184808)', 'confidence': 'high'},
            {'label': 'Military', 'value': 'Co. D, 54th New York Infantry, Civil War — enlisted 26 July 1864 Rochester, discharged 10 November 1864 Rochester', 'confidence': 'high'},
            {'label': 'Origin', 'value': 'From Neuhornbach, Pfalz, Bavaria (St. Joseph baptism transcription of his son Louis, 1870; register image not viewed)', 'confidence': 'medium-high'},
            {'label': 'Parents', 'value': 'Johann Heinrich Nunold (b. 23 October 1799 Hornbach) and Anna Maria Bickel (b. 30 May 1802 Hornbach), married 16 August 1824 — compiled source', 'confidence': 'medium-high'},
            {'label': 'Child', 'value': 'Louis Nunnold (8 May 1870 – 17 February 1876)', 'confidence': 'medium-high'},
            {'label': 'Relationship', 'value': 'First cousin of Henry Nunnold (1841–1896), not brother', 'confidence': 'medium-high'},
        ]
    _add_sources(c, 'X247')
    if pid == 'I_CatherineNunnoldKolb':
        c['notes'] = ('Find a Grave 69270075; 26 Dec 2026: identified from Blum’s Einwohner von Hornbach (OCR p. 264) as Anna Maria Catharina, b. 5 Dec 1824 Hornbach, daughter of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802) — first cousin of Henry Nunnold (1841–1896), not sister. Grade B+ compiled source; original Hornbach registers not viewed.')
    elif pid == 'I_JacobNunnold':
        c['notes'] = ('Find a Grave 144499413; Merkel I17806/WikiTree had already made him son of Heinrich Nunold & Anna Maria Bickel; 26 Dec 2026: Blum’s Einwohner von Hornbach (OCR p. 264) confirms Jacob, b. 14 Sep 1834 Hornbach, son of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802) — first cousin of Henry Nunnold (1841–1896), not brother. Grade B+ compiled source; original Hornbach registers not viewed.')
    elif pid == 'I_MariaNunnoldFuchs':
        c['notes'] = ('Find a Grave 144847835; 26 Dec 2026: identified from Blum’s Einwohner von Hornbach (OCR p. 264) as Maria Dorothea, b. 6 Mar 1827 Hornbach (Find a Grave says 6 Mar 1828), daughter of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802) — first cousin of Henry Nunnold (1841–1896), not sister. Grade B+ compiled source; original Hornbach registers not viewed.')
    elif pid == 'I_PeterNunnold':
        c['notes'] = ('Find a Grave 119184808 and 172767966; St. Joseph baptism transcription is derivative (register image not viewed). 26 Dec 2026: Blum’s Einwohner von Hornbach (OCR p. 264) confirms Peter, b. 16 Dec 1843 Hornbach, son of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802) — first cousin of Henry Nunnold (1841–1896), not brother. Holy Sepulchre interment index 1871–1883 records Peter 1875. Grade B+ compiled source; original Hornbach registers not viewed.')
    if pid == 'I_PeterNunnold':
        _add_sources(c, 'X253')

# --- New Nunnold / Bickel / Dietrich / Meyer ancestors
new_people = []

def _person(pid, **kw):
    base = {
        'id': pid, 'name': kw['name'], 'displayName': kw.get('displayName', kw['name']),
        'given': kw.get('given', ''), 'surname': kw.get('surname', ''), 'sex': kw.get('sex', 'M'),
        'living': False, 'generation': kw['generation'], 'line': 'boyer',
        'confidence': kw.get('confidence', 'medium-high'), 'confidenceLevel': kw.get('confidenceLevel', 'medium-high'),
        'birth': kw.get('birth', {'date': '', 'display': '', 'place': ''}),
        'death': kw.get('death', {'date': '', 'display': '', 'place': ''}),
        'birthPlace': kw.get('birthPlace', ''), 'deathPlace': kw.get('deathPlace', ''),
        'father': kw.get('father'), 'mother': kw.get('mother'), 'spouses': kw.get('spouses', []),
        'summary': kw.get('summary', ''), 'story': kw.get('story', []), 'facts': kw.get('facts', []),
        'sources': kw.get('sources', []), 'tags': kw.get('tags', ['boyer', 'nunnold']),
        'portrait': None, 'notes': kw.get('notes', ''), 'altNames': kw.get('altNames', []),
    }
    new_people.append(base)

_person('I_NunoldJohannes',
        name='Johannes Nunold', given='Johannes', surname='Nunold', sex='M', generation=7,
        birth={'date': '1812', 'display': '1812', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'},
        death={'date': '', 'display': 'No death recorded in the book', 'place': ''},
        birthPlace='Hornbach, Palatinate (Pfalz), Bavaria',
        father='I_NunoldHeinrich1771', mother='I_NunoldBarbaraKoch',
        spouses=[{'id': 'I026', 'name': 'Anna Maria Dietrich', 'date': '10 March 1840', 'place': 'Hornbach, Palatinate (Pfalz)',
                  'note': 'Married 10 March 1840 at Hornbach per Blum, Einwohner von Hornbach p. 265.', 'status': '', 'confidence': 'medium-high'}],
        summary='Johannes Nunold, Schreiner (carpenter) zu Hornbach, born 1812 at Hornbach, son of Heinrich Nunold (1771–1846) and Barbara Koch (1773–1853); married 10 March 1840 at Hornbach Anna Maria Dietrich (b. 1813 Hanviller); father of Johann Heinrich (Henry) Nunnold, born 8 August 1840. Compiled-source grade B+ / probable.',
        story=['Johannes Nunold is known from John Georg Blum’s Einwohner von Hornbach 1798–1875 (OCR p. 265): “NUNOLD Johannes, Schreiner zu Hornbach, *1812 in Hornbach, Sohn von Heinrich NUNOLD und Barbara KOCH von Hombach; oo 10 Mär 1840 in Hornbach DIETRICH Anna Maria, *30 Mär 1813 in Hanviller, Tochter von Johann DIETRICH und Magdalena MEYER von Hanviller; Johann Heinrich *8 Aug 1840 in Hombach.” He had one child listed in the book, Johann Heinrich — the Henry Nunnold of Rochester. No death or emigration is recorded in the book; the original Hornbach registers were not viewed.'],
        facts=[{'label': 'Born', 'value': '1812 · Hornbach, Palatinate (compiled source)', 'confidence': 'medium-high'},
               {'label': 'Occupation', 'value': 'Schreiner (carpenter) zu Hornbach', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Heinrich Nunold (1771–1846) and Barbara Koch (1773–1853) — compiled source', 'confidence': 'medium-high'},
               {'label': 'Married', 'value': 'Anna Maria Dietrich · 10 March 1840 · Hornbach', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Johann Heinrich (Henry) Nunnold, b. 8 August 1840 Hornbach', 'confidence': 'medium-high'}],
        sources=['X247', 'X193', 'X194'],
        notes='Compiled-source facts from Blum, Einwohner von Hornbach (OCR pp. 263–265); original Hornbach registers not viewed. No death recorded in the book.')

_person('I_NunoldHeinrich1771',
        name='Heinrich Nunold', displayName='Heinrich Nunold (1771–1846)', given='Heinrich', surname='Nunold', sex='M', generation=8,
        birth={'date': '1771-06-10', 'display': '10 June 1771', 'place': 'Hornbach (Hombach), Palatinate (Pfalz), Bavaria'},
        death={'date': '1846-03-23', 'display': '23 March 1846', 'place': 'Hornbach (Hombach), Palatinate (Pfalz), Bavaria'},
        birthPlace='Hornbach (Hombach), Palatinate (Pfalz), Bavaria',
        deathPlace='Hornbach (Hombach), Palatinate (Pfalz), Bavaria',
        father='I_NunoldJBalthasar', mother='I_NunoldElisabethaKuehn',
        spouses=[{'id': 'I_NunoldAnnaMariaStrempel', 'name': 'Anna Maria Strempel', 'date': 'first marriage', 'place': 'Hornbach',
                  'note': 'First wife, married before 1797; mother of Johann Heinrich (b. 1799).', 'status': '', 'confidence': 'medium-high'},
                 {'id': 'I_NunoldBarbaraKoch', 'name': 'Barbara Koch', 'date': '1 August 1802', 'place': 'Hornbach',
                  'note': 'Second wife, married 1 August 1802 at Hornbach; mother of Johannes (b. 1812).', 'status': '', 'confidence': 'medium-high'}],
        summary='Heinrich Nunold, Zimmermann und Kalkbrenner zu Hornbach, born 10 June 1771 at Hornbach, died 23 March 1846 there; son of Johannes Balthasar Nunold (Schulmeister) and Elisabetha Katharina Kühn; married (1) Anna Maria Strempel (d. 2 November 1801) and (2) Barbara Koch (b. 1773 Eschviller, d. 1853) on 1 August 1802. Father of Johann Heinrich (1799) and Johannes (1812). Compiled-source grade B+.',
        story=['Heinrich Nunold appears in Blum’s Einwohner von Hornbach 1798–1875 (OCR p. 263): “NUNOLD Heinrich, Zimmermann und Kalkbrenner zu Hornbach, *10 Jun 1771 in Hombach, +23 Mär 1846 in Hombach, Sohn von Johannes Balthasar NUNOLD und Elisabetha Katharina KÜHN von Hombach.” He married first Anna Maria Strempel (d. 2 November 1801) and second, on 1 August 1802 at Hornbach, Barbara Koch (b. 5 February 1773 at Eschviller, d. 2 January 1853), daughter of Mathias Koch and Katharina Schmidt. His son by the first marriage was Johann Heinrich Nunold (b. 23 October 1799); his son by the second was Johannes Nunold (b. 1812), father of Henry Nunnold of Rochester.',
               'The book also records a possible earlier generation — Johann Nikolaus Nunold (d. 9 March 1775 at Hornbach) and Anna Maria Portscheler (d. 8 January 1768), with children Magdalena (b. 1758), Georg (b. 1763) and Catharina Barbara — but no link to Johannes Balthasar is stated, so it is kept as a possible lead only and not linked here. The compiled source is grade B+; original Hornbach registers were not viewed.'],
        facts=[{'label': 'Born', 'value': '10 June 1771 · Hornbach (Hombach), Palatinate — compiled source', 'confidence': 'medium-high'},
               {'label': 'Died', 'value': '23 March 1846 · Hornbach (Hombach)', 'confidence': 'medium-high'},
               {'label': 'Occupation', 'value': 'Zimmermann und Kalkbrenner zu Hornbach (carpenter and lime-burner)', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Johannes Balthasar Nunold, Schulmeister zu Hornbach, and Elisabetha Katharina Kühn — compiled source', 'confidence': 'medium-high'},
               {'label': 'Married 1', 'value': 'Anna Maria Strempel (d. 2 November 1801), married before 1797; mother of Johann Heinrich (b. 1799)', 'confidence': 'medium-high'},
               {'label': 'Married 2', 'value': 'Barbara Koch (b. 5 February 1773 Eschviller, d. 2 January 1853), married 1 August 1802 at Hornbach; mother of Johannes (b. 1812)', 'confidence': 'medium-high'}],
        sources=['X247'], notes='Compiled-source facts from Blum, Einwohner von Hornbach (OCR pp. 263–265); original Hornbach registers not viewed.')

_person('I_NunoldAnnaMariaStrempel',
        name='Anna Maria Strempel', given='Anna Maria', surname='Strempel', sex='F', generation=8,
        birth={'date': '1770-06', 'display': 'June 1770', 'place': 'Hornbach (Hombach), Palatinate (Pfalz), Bavaria'},
        death={'date': '1801-11-02', 'display': '2 November 1801', 'place': 'Hornbach (Hombach), Palatinate (Pfalz), Bavaria'},
        birthPlace='Hornbach (Hombach), Palatinate (Pfalz), Bavaria',
        deathPlace='Hornbach (Hombach), Palatinate (Pfalz), Bavaria',
        spouses=[{'id': 'I_NunoldHeinrich1771', 'name': 'Heinrich Nunold', 'date': 'first marriage', 'place': 'Hornbach',
                  'note': 'First wife of Heinrich Nunold; mother of Johann Heinrich (b. 1799).', 'status': '', 'confidence': 'medium-high'}],
        summary='Anna Maria Strempel, born June 1770 at Hornbach, died 2 November 1801; first wife of Heinrich Nunold and mother of Johann Heinrich Nunold (b. 23 October 1799). Daughter of Balthasar Strempel and Magdalena Conrad of Hornbach (compiled source; parents not added as people).',
        story=['Blum’s Einwohner von Hornbach (OCR p. 263) gives “STREMPEL Anna Maria, *Jun 1770 in Hombach, +2 Nov 1801 in Hombach, Tochter von Balthasar STREMPEL und Magdalena CONRAD von Hombach.” She married Heinrich Nunold and bore Johann Heinrich Nunold (b. 23 October 1799), ancestor of the Rochester Nunnolds. Compiled source only.'],
        facts=[{'label': 'Born', 'value': 'June 1770 · Hornbach (Hombach) — compiled source', 'confidence': 'medium-high'},
               {'label': 'Died', 'value': '2 November 1801 · Hornbach (Hombach)', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Balthasar Strempel and Magdalena Conrad of Hornbach — named in the compiled source, not added as people', 'confidence': 'medium'},
               {'label': 'Husband', 'value': 'Heinrich Nunold (1771–1846), first wife', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Johann Heinrich Nunold, b. 23 October 1799 Hornbach', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 263); original registers not viewed.')

_person('I_NunoldBarbaraKoch',
        name='Barbara Koch', displayName='Barbara Koch (1773–1853)', given='Barbara', surname='Koch', sex='F', generation=8,
        birth={'date': '1773-02-05', 'display': '5 February 1773', 'place': 'Eschviller, Palatinate (Pfalz), Bavaria'},
        death={'date': '1853-01-02', 'display': '2 January 1853', 'place': 'Hornbach (Hombach), Palatinate (Pfalz), Bavaria'},
        birthPlace='Eschviller, Palatinate (Pfalz), Bavaria',
        deathPlace='Hornbach (Hombach), Palatinate (Pfalz), Bavaria',
        father='I_KochMathias', mother='I_KochKatharinaSchmidt',
        spouses=[{'id': 'I_NunoldHeinrich1771', 'name': 'Heinrich Nunold', 'date': '1 August 1802', 'place': 'Hornbach',
                  'note': 'Second wife of Heinrich Nunold, married 1 August 1802 at Hornbach; mother of Johannes (b. 1812).', 'status': '', 'confidence': 'medium-high'}],
        summary='Barbara Koch, born 5 February 1773 at Eschviller, died 2 January 1853 at Hornbach; daughter of Mathias Koch and Katharina Schmidt of Eschviller; second wife of Heinrich Nunold (married 1 August 1802) and mother of Johannes Nunold (b. 1812). Compiled-source grade B+.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 263) records “KOCH Barbara, *5 Feb 1773 in Eschviller, +2 Jan 1853 in Hombach, Tochter von Mathias KOCH und Katharina SCHMIDT von Eschviller,” married 1 August 1802 at Hornbach to Heinrich Nunold, widower of Anna Maria Strempel. Her son Johannes Nunold (b. 1812) was the father of Henry Nunnold of Rochester. Compiled source only.'],
        facts=[{'label': 'Born', 'value': '5 February 1773 · Eschviller, Palatinate — compiled source', 'confidence': 'medium-high'},
               {'label': 'Died', 'value': '2 January 1853 · Hornbach (Hombach)', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Mathias Koch and Katharina Schmidt of Eschviller — compiled source', 'confidence': 'medium-high'},
               {'label': 'Husband', 'value': 'Heinrich Nunold (1771–1846), married 1 August 1802 at Hornbach', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Johannes Nunold, b. 1812 Hornbach', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 263); original registers not viewed.')

_person('I_NunoldJBalthasar',
        name='Johannes Balthasar Nunold', given='Johannes Balthasar', surname='Nunold', sex='M', generation=9,
        death={'date': '', 'display': 'No dates in the book', 'place': ''},
        spouses=[{'id': 'I_NunoldElisabethaKuehn', 'name': 'Elisabetha Katharina Kühn', 'date': '', 'place': '',
                  'note': 'Wife; no dates in the book.', 'status': '', 'confidence': 'medium-high'}],
        summary='Johannes Balthasar Nunold, Schulmeister (schoolmaster) zu Hornbach, husband of Elisabetha Katharina Kühn; no dates in Blum’s Einwohner von Hornbach. Children: Jacob (b. 1762), Heinrich (b. 1771), Magdalena (b. 1776) and Balthasar (b. 1778). Compiled-source grade B+.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 265) lists “NUNOLD Johannes Balthasar, Schulmeister zu Hombach; KÜHN Elisabetha Katharina” with children Jacob (*1762, married Elisabetha Dauber, d. 23 Oct 1847 at Silz), Heinrich (*10 Jun 1771, the ancestor), Magdalena (*4 Mär 1776, married Sebastian Homberg, d. 15 May 1841) and Balthasar (*9 Mai 1778, married Anna Schäfer). No dates are given for Johannes Balthasar or his wife. A possible father, Johann Nikolaus Nunold (d. 9 Mar 1775), appears on the same page without a stated link and is not attached.'],
        facts=[{'label': 'Name', 'value': 'Johannes Balthasar Nunold, Schulmeister zu Hornbach (compiled source)', 'confidence': 'medium-high'},
               {'label': 'Wife', 'value': 'Elisabetha Katharina Kühn (no dates in the book)', 'confidence': 'medium-high'},
               {'label': 'Children', 'value': 'Jacob (b. 1762), Heinrich (b. 10 June 1771), Magdalena (b. 4 March 1776), Balthasar (b. 9 May 1778) — compiled source', 'confidence': 'medium-high'},
               {'label': 'Possible father', 'value': 'Johann Nikolaus Nunold (d. 9 March 1775) & Anna Maria Portscheler (d. 8 January 1768) appear on p. 265 with NO stated link — possible lead only, not attached', 'confidence': 'low'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 265); original registers not viewed; possible earlier generation not linked.')

_person('I_NunoldElisabethaKuehn',
        name='Elisabetha Katharina Kühn', given='Elisabetha Katharina', surname='Kühn', sex='F', generation=9,
        death={'date': '', 'display': 'No dates in the book', 'place': ''},
        spouses=[{'id': 'I_NunoldJBalthasar', 'name': 'Johannes Balthasar Nunold', 'date': '', 'place': '', 'note': 'Wife; no dates in the book.', 'status': '', 'confidence': 'medium-high'}],
        summary='Elisabetha Katharina Kühn, wife of Johannes Balthasar Nunold, Schulmeister zu Hornbach; no dates in the compiled book. Mother of Jacob, Heinrich (b. 1771), Magdalena and Balthasar.',
        story=['Named with her husband Johannes Balthasar Nunold in Blum’s Einwohner von Hornbach (OCR p. 265); no dates or parents are given. Compiled source only.'],
        facts=[{'label': 'Name', 'value': 'Elisabetha Katharina Kühn (compiled source)', 'confidence': 'medium-high'},
               {'label': 'Husband', 'value': 'Johannes Balthasar Nunold, Schulmeister zu Hornbach', 'confidence': 'medium-high'},
               {'label': 'Children', 'value': 'Jacob (b. 1762), Heinrich (b. 1771), Magdalena (b. 1776), Balthasar (b. 1778)', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 265).')

_person('I_KochMathias',
        name='Mathias Koch', given='Mathias', surname='Koch', sex='M', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_KochKatharinaSchmidt', 'name': 'Katharina Schmidt', 'date': '', 'place': '', 'note': 'Of Eschviller; parents of Barbara Koch.', 'status': '', 'confidence': 'medium-high'}],
        summary='Mathias Koch of Eschviller, husband of Katharina Schmidt and father of Barbara Koch (b. 5 February 1773 Eschviller). Named in Blum’s Einwohner von Hornbach; no dates.',
        story=['“Tochter von Mathias KOCH und Katharina SCHMIDT von Eschviller” (Blum, Einwohner von Hornbach, OCR p. 263). No dates given.'],
        facts=[{'label': 'Residence', 'value': 'Eschviller, Palatinate', 'confidence': 'medium'},
               {'label': 'Wife', 'value': 'Katharina Schmidt', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Barbara Koch (1773–1853), m. Heinrich Nunold 1802', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 263).')

_person('I_KochKatharinaSchmidt',
        name='Katharina Schmidt', given='Katharina', surname='Schmidt', sex='F', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_KochMathias', 'name': 'Mathias Koch', 'date': '', 'place': '', 'note': 'Of Eschviller; parents of Barbara Koch.', 'status': '', 'confidence': 'medium-high'}],
        summary='Katharina Schmidt of Eschviller, wife of Mathias Koch and mother of Barbara Koch (b. 1773). Named in Blum’s Einwohner von Hornbach; no dates.',
        story=['Named with her husband Mathias Koch in Blum’s Einwohner von Hornbach (OCR p. 263); no dates or parents given.'],
        facts=[{'label': 'Residence', 'value': 'Eschviller, Palatinate', 'confidence': 'medium'},
               {'label': 'Husband', 'value': 'Mathias Koch', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Barbara Koch (1773–1853), m. Heinrich Nunold 1802', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 263).')

_person('I_NunoldJohannHeinrich1799',
        name='Johann Heinrich Nunold', displayName='Johann Heinrich Nunold (1799)', given='Johann Heinrich', surname='Nunold', sex='M', generation=7,
        birth={'date': '1799-10-23', 'display': '23 October 1799', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'},
        death={'date': '', 'display': '', 'place': ''},
        birthPlace='Hornbach, Palatinate (Pfalz), Bavaria',
        father='I_NunoldHeinrich1771', mother='I_NunoldAnnaMariaStrempel',
        spouses=[{'id': 'I_NunoldAnnaMariaBickel', 'name': 'Anna Maria Bickel', 'date': '16 August 1824', 'place': 'Hornbach, Palatinate (Pfalz)',
                  'note': 'Married 16 August 1824 at Hornbach per Blum, Einwohner von Hornbach p. 264.', 'status': '', 'confidence': 'medium-high'}],
        summary='Johann Heinrich Nunold, Leinenweber (linen weaver) zu Hornbach, born 23 October 1799 at Hornbach, son of Heinrich Nunold (1771–1846) and Anna Maria Strempel; married Anna Maria Bickel (b. 30 May 1802) on 16 August 1824 at Hornbach; father of eleven children, including Catherine Nunnold Kolb, Maria Nunnold Fuchs, Heinrich (1829), Jacob (1834) and Peter (1843) — first cousins of Henry Nunnold (1841–1896). Compiled-source grade B+.',
        story=['Johann Heinrich Nunold appears in Blum’s Einwohner von Hornbach 1798–1875 (OCR p. 264): “NUNOLD Johann Heinrich, Leinenweber zu Hornbach, *23 Okt 1799 in Hornbach, Sohn von Heinrich NUNOLD und Anna Maria STREMPEL von Hornbach; oo 16 Aug 1824 in Hornbach BICKEL Anna Maria, *30 Mai 1802 in Hornbach, Tochter von Johann Georg BICKEL und Anna Barbara HOMBERG von Hornbach.” Their eleven children were Anna Maria Catharina (*5 Dec 1824 = Catherine Nunnold Kolb), Maria Dorothea (*6 Mar 1827 = Maria Nunnold Fuchs), Heinrich (*18 Oct 1829), Charlotta (*1 Jul 1832, d. 1837), Jacob (*14 Sep 1834 = Jacob Nunnold), Nicolaus (*24 Feb 1837, d. 1843), Dorothea (*14 Aug 1839), Elisabetha (*19 Sep 1841), Peter (*16 Dez 1843 = Peter Nunnold), Louisa (*1 Jan 1846, d. 1847) and Daniel (*25 Aug 1848, d. 1851).',
               'He was a half-brother of Johannes Nunold (b. 1812), both sons of Heinrich Nunold by different wives. His children in Rochester were therefore first cousins of Henry Nunnold (1841–1896), not siblings, and his wife Anna Maria Bickel — not Anna Maria Dietrich — was their mother. Compiled-source grade B+; original Hornbach registers were not viewed.'],
        facts=[{'label': 'Born', 'value': '23 October 1799 · Hornbach, Palatinate — compiled source', 'confidence': 'medium-high'},
               {'label': 'Occupation', 'value': 'Leinenweber zu Hornbach (linen weaver)', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Heinrich Nunold (1771–1846) and Anna Maria Strempel (d. 1801) — compiled source', 'confidence': 'medium-high'},
               {'label': 'Married', 'value': 'Anna Maria Bickel · 16 August 1824 · Hornbach', 'confidence': 'medium-high'},
               {'label': 'Children', 'value': 'Anna Maria Catharina (1824), Maria Dorothea (1827), Heinrich (1829), Charlotta (1832–1837), Jacob (1834), Nicolaus (1837–1843), Dorothea (1839), Elisabetha (1841), Peter (1843), Louisa (1846–1847), Daniel (1848–1851)', 'confidence': 'medium-high'},
               {'label': 'Relationship to Henry', 'value': 'Half-brother of Johannes Nunold (b. 1812); his children are first cousins of Henry Nunnold (1841–1896)', 'confidence': 'medium-high'}],
        sources=['X247', 'X194'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 264); original registers not viewed; WikiTree had placed his wife in Kleinsteinhausen, the book says Hornbach.')

_person('I_NunoldAnnaMariaBickel',
        name='Anna Maria Bickel', displayName='Anna Maria Bickel (1802–?)', given='Anna Maria', surname='Bickel', sex='F', generation=7,
        birth={'date': '1802-05-30', 'display': '30 May 1802', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'},
        death={'date': '', 'display': '', 'place': ''},
        birthPlace='Hornbach, Palatinate (Pfalz), Bavaria',
        father='I_BickelJohannGeorg1761', mother='I_BickelAnnaBarbaraHomberg',
        spouses=[{'id': 'I_NunoldJohannHeinrich1799', 'name': 'Johann Heinrich Nunold (1799)', 'date': '16 August 1824', 'place': 'Hornbach, Palatinate (Pfalz)',
                  'note': 'Married 16 August 1824 at Hornbach per Blum, Einwohner von Hornbach p. 264.', 'status': '', 'confidence': 'medium-high'}],
        summary='Anna Maria Bickel, born 30 May 1802 at Hornbach (not Kleinsteinhausen), daughter of Johann Georg Bickel (1761–1835) and Anna Barbara Homberg (1763–1837); married 16 August 1824 at Hornbach Johann Heinrich Nunold (b. 1799); mother of eleven children, the Rochester first cousins of Henry Nunnold (1841–1896). Compiled-source grade B+.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 264) records “BICKEL Anna Maria, *30 Mai 1802 in Hornbach, Tochter von Johann Georg BICKEL und Anna Barbara HOMBERG von Hornbach,” married 16 August 1824 at Hornbach to Johann Heinrich Nunold (b. 23 October 1799). Page 20 gives her parents and their parents. This corrects the WikiTree data that called her born at Kleinsteinhausen. Her children included Catherine Nunnold Kolb, Maria Nunnold Fuchs, Heinrich, Jacob and Peter of Rochester. Compiled source only (grade B+); original registers not viewed.'],
        facts=[{'label': 'Born', 'value': '30 May 1802 · Hornbach, Palatinate — compiled source (not Kleinsteinhausen)', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Johann Georg Bickel (Feb 1761 Bebelsheim – 8 Aug 1835 Hornbach) and Anna Barbara Homberg (1763–18 Nov 1837), married; compiled source', 'confidence': 'medium-high'},
               {'label': 'Married', 'value': 'Johann Heinrich Nunold (b. 23 October 1799) · 16 August 1824 · Hornbach', 'confidence': 'medium-high'},
               {'label': 'Children', 'value': 'Eleven, 1824–1848: Anna Maria Catharina, Maria Dorothea, Heinrich, Charlotta, Jacob, Nicolaus, Dorothea, Elisabetha, Peter, Louisa, Daniel', 'confidence': 'medium-high'}],
        sources=['X247', 'X194'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR pp. 20, 264); corrects the WikiTree Kleinsteinhausen birth; original registers not viewed.')

_person('I_BickelJohannGeorg1761',
        name='Johann Georg Bickel', displayName='Johann Georg Bickel (1761–1835)', given='Johann Georg', surname='Bickel', sex='M', generation=8,
        birth={'date': '1761-02', 'display': 'February 1761', 'place': 'Bebelsheim, Palatinate (Pfalz), Bavaria'},
        death={'date': '1835-08-08', 'display': '8 August 1835', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'},
        birthPlace='Bebelsheim, Palatinate (Pfalz), Bavaria',
        deathPlace='Hornbach, Palatinate (Pfalz), Bavaria',
        father='I_BickelJohannGeorgSr', mother='I_BickelAnnaMariaKremp',
        spouses=[{'id': 'I_BickelAnnaBarbaraHomberg', 'name': 'Anna Barbara Homberg', 'date': '', 'place': '',
                  'note': 'Wife; parents of Anna Maria Bickel (b. 1802).', 'status': '', 'confidence': 'medium-high'}],
        summary='Johann Georg Bickel, Ackersmann zu Hornbach, born February 1761 at Bebelsheim, died 8 August 1835 at Hornbach; son of Johann Georg Bickel (Ackersmann) and Anna Maria Kremp of Bebelsheim; husband of Anna Barbara Homberg (1763–1837); father of Anna Maria Bickel (b. 30 May 1802). Compiled-source grade B+.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 20) records “BICKEL Johann Georg, Ackersmann zu Hornbach, *Feb 1761 in Bebelsheim, +8 Aug 1835 in Hornbach, Sohn von Johann Georg BICKEL (Ackersmann) und Anna Maria KREMP von Bebelsheim,” married Anna Barbara Homberg (b. 1763 at Hornbach, d. 18 Nov 1837), daughter of Konrad Homberg (Schneider) and Anna Maria. Their daughter Anna Maria Bickel (b. 30 May 1802) married Johann Heinrich Nunold (b. 1799). Their other children, per the same page, were Johann (Hanß) Nicolaus (b. 1787), Magdalena (b. 1791), Georg (b. 1795), Sebastian (b. 1797), Catharina (b. 1800), Barbara (b. 1804) and Balthasar (b. 1810). Compiled source only.'],
        facts=[{'label': 'Born', 'value': 'February 1761 · Bebelsheim, Palatinate — compiled source', 'confidence': 'medium-high'},
               {'label': 'Died', 'value': '8 August 1835 · Hornbach', 'confidence': 'medium-high'},
               {'label': 'Occupation', 'value': 'Ackersmann zu Hornbach (farmer)', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Johann Georg Bickel, Ackersmann, and Anna Maria Kremp of Bebelsheim — compiled source', 'confidence': 'medium-high'},
               {'label': 'Wife', 'value': 'Anna Barbara Homberg (1763 – 18 November 1837)', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Anna Maria Bickel (b. 30 May 1802), wife of Johann Heinrich Nunold', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 20); original registers not viewed.')

_person('I_BickelAnnaBarbaraHomberg',
        name='Anna Barbara Homberg', displayName='Anna Barbara Homberg (1763–1837)', given='Anna Barbara', surname='Homberg', sex='F', generation=8,
        birth={'date': '1763', 'display': '1763', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'},
        death={'date': '1837-11-18', 'display': '18 November 1837', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'},
        birthPlace='Hornbach, Palatinate (Pfalz), Bavaria',
        deathPlace='Hornbach, Palatinate (Pfalz), Bavaria',
        father='I_HombergKonrad', mother='I_HombergAnnaMaria',
        spouses=[{'id': 'I_BickelJohannGeorg1761', 'name': 'Johann Georg Bickel (1761–1835)', 'date': '', 'place': '', 'note': 'Wife; parents of Anna Maria Bickel (b. 1802).', 'status': '', 'confidence': 'medium-high'}],
        summary='Anna Barbara Homberg, born 1763 at Hornbach, died 18 November 1837 at Hornbach; daughter of Konrad Homberg (Schneider) and Anna Maria; wife of Johann Georg Bickel (1761–1835) and mother of Anna Maria Bickel (b. 1802). Compiled-source grade B+.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 20) records “HOMBERG Anna Barbara, *1763 in Hornbach, +18 Nov 1837 in Hornbach, Tochter von Konrad HOMBERG (Schneider) und Anna Maria von Hornbach,” wife of Johann Georg Bickel and mother of Anna Maria Bickel (b. 1802). Compiled source only.'],
        facts=[{'label': 'Born', 'value': '1763 · Hornbach, Palatinate — compiled source', 'confidence': 'medium-high'},
               {'label': 'Died', 'value': '18 November 1837 · Hornbach', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Konrad Homberg (Schneider) and Anna Maria, of Hornbach — compiled source', 'confidence': 'medium-high'},
               {'label': 'Husband', 'value': 'Johann Georg Bickel (1761–1835)', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Anna Maria Bickel (b. 30 May 1802), wife of Johann Heinrich Nunold', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 20); original registers not viewed.')

_person('I_BickelJohannGeorgSr',
        name='Johann Georg Bickel', displayName='Johann Georg Bickel (Ackersmann)', given='Johann Georg', surname='Bickel', sex='M', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_BickelAnnaMariaKremp', 'name': 'Anna Maria Kremp', 'date': '', 'place': 'Bebelsheim', 'note': 'Of Bebelsheim; parents of Johann Georg Bickel (1761–1835).', 'status': '', 'confidence': 'medium-high'}],
        summary='Johann Georg Bickel, Ackersmann of Bebelsheim, husband of Anna Maria Kremp and father of Johann Georg Bickel (1761–1835). Named in Blum’s Einwohner von Hornbach; no dates.',
        story=['Named in Blum’s Einwohner von Hornbach (OCR p. 20) as “Johann Georg BICKEL (Ackersmann)” of Bebelsheim, father of Johann Georg Bickel (b. Feb 1761 Bebelsheim) by Anna Maria Kremp. No dates given.'],
        facts=[{'label': 'Residence', 'value': 'Bebelsheim, Palatinate', 'confidence': 'medium'},
               {'label': 'Wife', 'value': 'Anna Maria Kremp', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Johann Georg Bickel (1761–1835), m. Anna Barbara Homberg', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 20).')

_person('I_BickelAnnaMariaKremp',
        name='Anna Maria Kremp', given='Anna Maria', surname='Kremp', sex='F', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_BickelJohannGeorgSr', 'name': 'Johann Georg Bickel', 'date': '', 'place': 'Bebelsheim', 'note': 'Of Bebelsheim; parents of Johann Georg Bickel (1761–1835).', 'status': '', 'confidence': 'medium-high'}],
        summary='Anna Maria Kremp of Bebelsheim, wife of Johann Georg Bickel and mother of Johann Georg Bickel (1761–1835). Named in Blum’s Einwohner von Hornbach; no dates.',
        story=['Named with her husband in Blum’s Einwohner von Hornbach (OCR p. 20) as “Anna Maria KREMP von Bebelsheim,” mother of Johann Georg Bickel. No dates given.'],
        facts=[{'label': 'Residence', 'value': 'Bebelsheim, Palatinate', 'confidence': 'medium'},
               {'label': 'Husband', 'value': 'Johann Georg Bickel, Ackersmann', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Johann Georg Bickel (1761–1835), m. Anna Barbara Homberg', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 20).')

_person('I_HombergKonrad',
        name='Konrad Homberg', given='Konrad', surname='Homberg', sex='M', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_HombergAnnaMaria', 'name': 'Anna Maria', 'date': '', 'place': '', 'note': 'Wife; mother of Anna Barbara Homberg; maiden name not stated.', 'status': '', 'confidence': 'medium'}],
        summary='Konrad Homberg, Schneider (tailor) of Hornbach, husband of Anna Maria and father of Anna Barbara Homberg (1763–1837). Named in Blum’s Einwohner von Hornbach; no dates.',
        story=['Named in Blum’s Einwohner von Hornbach (OCR p. 20) as “Konrad HOMBERG (Schneider)” of Hornbach, father of Anna Barbara Homberg (b. 1763) by Anna Maria. No dates given.'],
        facts=[{'label': 'Residence', 'value': 'Hornbach, Palatinate', 'confidence': 'medium'},
               {'label': 'Occupation', 'value': 'Schneider (tailor)', 'confidence': 'medium'},
               {'label': 'Wife', 'value': 'Anna Maria (surname not stated)', 'confidence': 'medium'},
               {'label': 'Child', 'value': 'Anna Barbara Homberg (1763–1837), m. Johann Georg Bickel', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 20).')

_person('I_HombergAnnaMaria',
        name='Anna Maria (Homberg)', displayName='Anna Maria', given='Anna Maria', surname='', sex='F', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_HombergKonrad', 'name': 'Konrad Homberg', 'date': '', 'place': '', 'note': 'Wife; mother of Anna Barbara Homberg; her maiden name is not stated.', 'status': '', 'confidence': 'medium'}],
        summary='Anna Maria, wife of Konrad Homberg (Schneider) of Hornbach and mother of Anna Barbara Homberg (1763–1837). Her maiden name is not stated in the book.',
        story=['Named only as “Anna Maria von Hornbach” in Blum’s Einwohner von Hornbach (OCR p. 20), wife of Konrad Homberg and mother of Anna Barbara Homberg. No dates or maiden name given.'],
        facts=[{'label': 'Name', 'value': 'Anna Maria (maiden name not stated)', 'confidence': 'medium'},
               {'label': 'Husband', 'value': 'Konrad Homberg, Schneider, Hornbach', 'confidence': 'medium'},
               {'label': 'Child', 'value': 'Anna Barbara Homberg (1763–1837), m. Johann Georg Bickel', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 20).')

_person('I_DietrichJohann',
        name='Johann Dietrich', given='Johann', surname='Dietrich', sex='M', generation=8,
        birth={'date': '1775', 'display': '1775', 'place': 'Hanviller, Moselle, France'},
        death={'date': '', 'display': '', 'place': ''},
        birthPlace='Hanviller, Moselle, France',
        spouses=[{'id': 'I_MeyerMagdalena1775', 'name': 'Magdalena Meyer', 'date': '', 'place': 'Hanviller',
                  'note': 'Wife; parents of Anna Maria Dietrich (b. 1813).', 'status': '', 'confidence': 'medium-high'}],
        summary='Johann Dietrich (the OCR also gives DIEDRICH), Ackersmann (farmer) zu Hanviller, born 1775; husband of Magdalena Meyer (1775–1839) and father of Anna Maria Dietrich (b. 30 March 1813 Hanviller), wife of Johannes Nunold. Compiled-source grade B+.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 79): “DIETRICH Johann, Ackersmann zu Hanviller, *1775; oo MEYER Magdalena, *1775 in Hanviller, +2 Dez 1839 in Hanviller, Tochter von Georg MEYER (Taglöhner) und Magdalena HENRICH; Anna Maria *30 Mär 1813 in Hanviller, oo Johannes NUNOLD.” Compiled source only; original registers not viewed.'],
        facts=[{'label': 'Born', 'value': '1775 · Hanviller (Moselle) — compiled source', 'confidence': 'medium-high'},
               {'label': 'Occupation', 'value': 'Ackersmann zu Hanviller (farmer)', 'confidence': 'medium-high'},
               {'label': 'Wife', 'value': 'Magdalena Meyer (1775–1839)', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Anna Maria Dietrich (b. 30 March 1813 Hanviller), m. Johannes Nunold 1840', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 79); original registers not viewed.')

_person('I_MeyerMagdalena1775',
        name='Magdalena Meyer', displayName='Magdalena Meyer (1775–1839)', given='Magdalena', surname='Meyer', sex='F', generation=8,
        birth={'date': '1775', 'display': '1775', 'place': 'Hanviller, Moselle, France'},
        death={'date': '1839-12-02', 'display': '2 December 1839', 'place': 'Hanviller, Moselle, France'},
        birthPlace='Hanviller, Moselle, France',
        deathPlace='Hanviller, Moselle, France',
        father='I_MeyerGeorg', mother='I_MeyerMagdalenaHenrich',
        spouses=[{'id': 'I_DietrichJohann', 'name': 'Johann Dietrich', 'date': '', 'place': 'Hanviller', 'note': 'Wife; parents of Anna Maria Dietrich (b. 1813).', 'status': '', 'confidence': 'medium-high'}],
        summary='Magdalena Meyer, born 1775 at Hanviller, died 2 December 1839 at Hanviller; daughter of Georg Meyer (Taglöhner) and Magdalena Henrich; wife of Johann Dietrich and mother of Anna Maria Dietrich (b. 30 March 1813). Compiled-source grade B+.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 79) records “MEYER Magdalena, *1775 in Hanviller, +2 Dez 1839 in Hanviller, Tochter von Georg MEYER (Taglöhner) und Magdalena HENRICH,” wife of Johann Dietrich and mother of Anna Maria Dietrich (b. 1813), who married Johannes Nunold. Compiled source only.'],
        facts=[{'label': 'Born', 'value': '1775 · Hanviller (Moselle) — compiled source', 'confidence': 'medium-high'},
               {'label': 'Died', 'value': '2 December 1839 · Hanviller', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Georg Meyer (Taglöhner) and Magdalena Henrich — compiled source', 'confidence': 'medium-high'},
               {'label': 'Husband', 'value': 'Johann Dietrich (b. 1775)', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Anna Maria Dietrich (b. 30 March 1813 Hanviller), m. Johannes Nunold 1840', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 79); original registers not viewed.')

_person('I_MeyerGeorg',
        name='Georg Meyer', given='Georg', surname='Meyer', sex='M', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_MeyerMagdalenaHenrich', 'name': 'Magdalena Henrich', 'date': '', 'place': '', 'note': 'Wife; parents of Magdalena Meyer (1775–1839).', 'status': '', 'confidence': 'medium-high'}],
        summary='Georg Meyer, Taglöhner (day labourer) of Hanviller, husband of Magdalena Henrich and father of Magdalena Meyer (1775–1839). Named in Blum’s Einwohner von Hornbach; no dates.',
        story=['Named in Blum’s Einwohner von Hornbach (OCR p. 79) as “Georg MEYER (Taglöhner)” of Hanviller, father of Magdalena Meyer by Magdalena Henrich. No dates given.'],
        facts=[{'label': 'Residence', 'value': 'Hanviller (Moselle)', 'confidence': 'medium'},
               {'label': 'Occupation', 'value': 'Taglöhner (day labourer)', 'confidence': 'medium'},
               {'label': 'Wife', 'value': 'Magdalena Henrich', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Magdalena Meyer (1775–1839), m. Johann Dietrich', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 79).')

_person('I_MeyerMagdalenaHenrich',
        name='Magdalena Henrich', given='Magdalena', surname='Henrich', sex='F', generation=9,
        death={'date': '', 'display': '', 'place': ''},
        spouses=[{'id': 'I_MeyerGeorg', 'name': 'Georg Meyer', 'date': '', 'place': '', 'note': 'Wife; parents of Magdalena Meyer (1775–1839).', 'status': '', 'confidence': 'medium-high'}],
        summary='Magdalena Henrich, wife of Georg Meyer (Taglöhner) of Hanviller and mother of Magdalena Meyer (1775–1839). Named in Blum’s Einwohner von Hornbach; no dates.',
        story=['Named with her husband Georg Meyer in Blum’s Einwohner von Hornbach (OCR p. 79) as mother of Magdalena Meyer. No dates given.'],
        facts=[{'label': 'Residence', 'value': 'Hanviller (Moselle)', 'confidence': 'medium'},
               {'label': 'Husband', 'value': 'Georg Meyer, Taglöhner', 'confidence': 'medium-high'},
               {'label': 'Child', 'value': 'Magdalena Meyer (1775–1839), m. Johann Dietrich', 'confidence': 'medium-high'}],
        sources=['X247'], tags=['boyer', 'nunnold'], notes='Compiled source only (Blum OCR p. 79).')

_person('I_NunnoldHeinrich1829',
        name='Heinrich Nunold', displayName='Heinrich Nunold (b. 1829)', given='Heinrich', surname='Nunold', sex='M', generation=6,
        birth={'date': '1829-10-18', 'display': '18 October 1829', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria'},
        death={'date': '', 'display': '', 'place': ''},
        birthPlace='Hornbach, Palatinate (Pfalz), Bavaria',
        confidence='medium-high', confidenceLevel='medium',
        father='I_NunoldJohannHeinrich1799', mother='I_NunoldAnnaMariaBickel',
        summary='Born 18 October 1829 at Hornbach, son of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802); first cousin of Henry Nunnold (1841–1896). Frequently identified with Heinrich Nunnold (1829–1901) of Rochester (WikiTree Nunnold-9), but no Rochester record for him was read in this pass.',
        story=['Blum’s Einwohner von Hornbach (OCR p. 264) lists “Heinrich *18 Okt 1829 in Hornbach” among the eleven children of Johann Heinrich Nunold (b. 23 October 1799) and Anna Maria Bickel (b. 30 May 1802), married 16 August 1824. He is therefore a first cousin of Henry Nunnold (1841–1896), not his brother. Derivative WikiTree Nunnold-9 gives Heinrich Nunnold (1829–1901) of Rochester in this family, but no Rochester record for him was viewed in this pass; the death date is not adopted here.'],
        facts=[{'label': 'Born', 'value': '18 October 1829 · Hornbach, Palatinate — compiled source', 'confidence': 'medium-high'},
               {'label': 'Parents', 'value': 'Johann Heinrich Nunold (b. 23 October 1799) and Anna Maria Bickel (b. 30 May 1802), married 16 August 1824 — compiled source', 'confidence': 'medium-high'},
               {'label': 'Relationship', 'value': 'First cousin of Henry Nunnold (1841–1896), not brother', 'confidence': 'medium-high'},
               {'label': 'Rochester link', 'value': 'WikiTree Nunnold-9 identifies him with Heinrich Nunnold (1829–1901) of Rochester — derivative only, no Rochester record read here', 'confidence': 'low'}],
        sources=['X247', 'X194'], tags=['boyer', 'nunnold', 'rochester'], notes='Compiled birth from Blum OCU p. 264; Rochester identity derivative only; no death date adopted.')

for np in new_people:
    if np['id'] not in people:
        people[np['id']] = np

# --- Marsal / Schantz / Kochert / Dentzel (Wingen registers, original images read)
p = _P('I027')
p['confidence'] = 'high'
p['summary'] = ('Born 16 February 1811 at Wingen, Bas-Rhin, acte no. 4 (original register image read), son of Louis Marsal, a cultivateur aged 42, and Madeleine '
                'née Kochert; laboureur; married 22 September 1834 at Wingen, acte no. 9 (original image read), Françoise Schantz (b. 28 January 1810), '
                'daughter of Jean George Schantz and Marguerithe Dentzel; father of Christian Marshall (Marsal) (b. 9 June 1841); said to have died at Waterloo, '
                'Seneca County, New York, on 2 September 1887 (Geneanet trees only — not verified).')
p['notes'] = ('26 Dec 2026: birth acte no. 4 (Wingen Naissances 1811, ark 2126594, view 3/10: 672 KB crop saved; 10 vues) and marriage acte no. 9 '
              '(Wingen Mariages 1834, ark 2126816, view 7/8) read on the original Archives d’Alsace register images, grade A. Birth act: déclaration 17 Feb 1811 '
              'at 9 a.m. of a male child born 16 Feb at 9 p.m., named François Charles; declarant Louis Marsal, 42, cultivateur; mother Madelaine née Kochert; '
              'witnesses Léonard Walther (36) and Sébastien Kochert (37); signatures Louis Marsal and Sébastien Kochert. Marriage act: 22 Sep 1834, François '
              'Charles Marsal, 23, né 16 Feb 1811, laboureur, son of Louis Marsal, aubergiste, 63, and Madelaine Kochert; Françoise Schantz, 24, né 28 Jan 1810, '
              'daughter of Jean George Schantz, laboureur, and Marguerithe Dentzel; witnesses Jean Marsal (25, brother of groom), André Heichelbech (31), George '
              'Frey (52, cousin of bride), Léonard Walter (33, maréchal-ferrant). Geneanet trees “kiefer”/“dott” furnished the act numbers and agree; one link '
              'resolves to Kriegsheim (wrong commune) — caution only. His death 2 Sep 1887 at Waterloo and his paternal/maternal grandparents (Jean Marsal & '
              'Marie Françoise Eyband; François Charles Kochert & Marie Madeleine Koehler) remain Geneanet derivative (C), not verified.')
p['story'] = [
    'François Charles Marsal was born at Wingen, Bas-Rhin, on 16 February 1811. The original civil birth act is Wingen Naissances 1811, acte no. 4 (Archives d’Alsace ark 2126594, view 3 of 10), read on the register image: the declaration was made on 17 February 1811 at nine in the morning of a male child born the previous evening at nine, named François Charles, son of Louis Marsal, a cultivateur aged 42, and Madelaine née Kochert, at the declarant’s house; the witnesses were Léonard Walther, a cultivateur aged 36, and Sébastien Kochert, a cultivateur aged 37, and the act bears the signatures of Louis Marsal and Sébastien Kochert. The birth date and act number match the Geneanet trees, which had pointed to the act but had not been verified against an image.',
    'He married Françoise Schantz at Wingen on 22 September 1834. The original marriage act is Wingen Mariages 1834, acte no. 9 (ark 2126816, view 7 of 8), with the register’s own table listing “Marsal François Charles × Schantz Françoise — 22 Septembre — 9.” The act records François Charles Marsal, a labourer aged 23, born at Wingen on 16 February 1811, legitimate son of Louis Marsal, an aubergiste (innkeeper) aged 63 and present and consenting, and Madelaine Kochert, present and consenting; and Françoise Schantz, aged 24, born at Wingen on 28 January 1810, legitimate daughter of Jean George Schantz, a laboureur, and Marguerithe Dentzel, present and consenting. The witnesses were Jean Marsal, a tonnelier aged 25 and brother of the groom; André Heichelbech, a labourer aged 31; George Frey, a labourer aged 52 and cousin of the bride; and Léonard Walter, a maréchal-ferrant aged 33. The act also repeats Louis Marsal’s and Madeleine Kochert’s role and gives the father’s change of occupation from cultivateur in 1811 to aubergiste in 1834.',
    'His son Christian Marshall (Marsal) was born at Wingen on 9 June 1841: the Wingen Naissances 1841 alphabetical table (ark 2126625, view 16/17, image read) lists “Marsal Chrétien — 9 juin — no 10,” though the act page itself was not located in the scanned register (grade B; headstone agrees). Christian emigrated to Waterloo, Seneca County, New York, where he died on 16 November 1899. Geneanet member trees give François Charles’s death at Waterloo on 2 September 1887 and name his parents’ parents — Jean Marsal and Marie Françoise Eyband, François Charles Kochert and Marie Madeleine Koehler — but those details remain derivative (grade C) and the Waterloo death has not been verified in a New York record. One Geneanet archive link resolves to Kriegsheim rather than Wingen, a caution about the trees, though the act numbers and dates they cite match the Wingen register images.'
]
p['facts'] = [
    {'label': 'Born', 'value': '16 February 1811 · Wingen, Bas-Rhin, Alsace — original birth acte no. 4, Wingen Naissances 1811 (ark 2126594, view 3/10), image read; born 9 p.m. 16 Feb, declared 17 Feb; witnesses Léonard Walther and Sébastien Kochert', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Louis Marsal (cultivateur, aged 42 in 1811; aubergiste, aged 63 in 1834) and Madelaine née Kochert — original acts 1811 acte 4 and 1834 acte 9 (images read)', 'confidence': 'high'},
    {'label': 'Occupation', 'value': 'Laboureur / cultivateur; son of a cultivateur who was an aubergiste by 1834', 'confidence': 'high'},
    {'label': 'Married', 'value': 'Françoise Schantz (b. 28 January 1810) · 22 September 1834 · Wingen, Mariages 1834 acte no. 9 (ark 2126816, view 7/8), image read; witnesses Jean Marsal (brother of groom), André Heichelbech, George Frey (cousin of bride), Léonard Walter', 'confidence': 'high'},
    {'label': 'Died', 'value': '2 September 1887 · Waterloo, Seneca Co., New York — Geneanet trees only (derivative, not verified)', 'confidence': 'low'},
    {'label': 'Grandparents', 'value': 'Jean Marsal (c. 1730–1772) & Marie Françoise Eyband (1740–1773); François Charles Kochert (1726–1818/19) & Marie Madeleine Koehler (1728–1807/19) — Geneanet trees, derivative (C)', 'confidence': 'low'},
    {'label': 'Child', 'value': 'Christian Marshall / Marsal (9 June 1841 – 16 November 1899); Wingen 1841 births table lists “Marsal Chrétien, 9 juin, no 10”; act page not located', 'confidence': 'medium-high'},
]
for sp in p.get('spouses', []):
    if sp.get('id') == 'I028':
        sp['note'] = 'Acte No. 9, 22 September 1834, Wingen (original register image read, ark 2126816); parents of Christian Marshall (Marsal).'
        sp['confidence'] = 'high'
_add_sources(p, 'X248', 'X249')

p = _P('I028')
p['confidence'] = 'high'
p['summary'] = ('Born 28 January 1810 at Wingen (as stated in the 1834 marriage act), daughter of Jean George Schantz, laboureur, and Marguerithe Dentzel; '
                'married François Charles Marsal at Wingen on 22 September 1834, acte no. 9 (original register image read); mother of Christian Marshall '
                '(Marsal) (b. 9 June 1841). Death not known; earlier generations remain Geneanet derivative (C).')
p['notes'] = ('26 Dec 2026: her parents Jean George Schantz (laboureur) and Marguerithe Dentzel, and her birth date 28 January 1810, are verified from the '
              'original Wingen Mariages 1834 acte no. 9 (ark 2126816, view 7/8, image read, grade A); witnesses included George Frey (52), “cousin de la '
              'future,” and Jean Marsal (25), brother of the groom; André Heichelbech (31) is called brother-in-law of the bride in the Geneanet transcription. '
              'The act calls the father “Jean George Schantz” (not Jean-Georges Frédéric), and the mother “Marguerithe Dentzel”; no age is quoted for the mother '
              '(partly obscured). Death date unknown/blank. Earlier generations (Léonard Schantz & Marguerite Breuner; Christian Dentzel & Françoise Éléonore '
              'Helbling) remain Geneanet derivative (C).')
p['story'] = [
    'Françoise Schantz was born at Wingen, Bas-Rhin, on 28 January 1810, the daughter of Jean George Schantz, a laboureur (ploughman), and Marguerithe Dentzel. Her birth date and her parents’ names come directly from the original Wingen marriage act below rather than from a separate birth act, which was not viewed.',
    'On 22 September 1834 she married François Charles Marsal at Wingen (Mariages 1834, acte no. 9, ark 2126816, view 7 of 8; original image read). The act describes her as a fille majeure aged 24, born at Wingen on 28 January 1810, legitimate daughter of Jean George Schantz, laboureur, and Marguerithe Dentzel, both present and consenting. The witnesses included Jean Marsal, brother of the groom, and George Frey, aged 52, “cousin de la future.” The couple’s son Christian Marshall (Marsal) was born at Wingen on 9 June 1841 and emigrated to Waterloo, New York.',
    'The Geneanet tree of Didier Ott gives her father’s fuller name as Jean-Georges Frédéric Schantz (1771–1834) and her mother as Marguerite Dentzel (1780–1853), and adds the grandparents Léonard Schantz and Marguerite Breuner on the paternal side and Christian Dentzel and Françoise Éléonore Helbling on the maternal; those identifications, dates and earlier generations remain derivative (grade C), although the parents’ names are now confirmed in the act form “Jean George Schantz” and “Marguerithe Dentzel.”'
]
p['facts'] = [
    {'label': 'Born', 'value': '28 January 1810 · Wingen, Bas-Rhin, Alsace — stated in the original 1834 marriage act (not a separate birth act); Geneanet agrees', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Jean George Schantz (laboureur; act form of the name, Geneanet “Jean-Georges Frédéric”) and Marguerithe Dentzel (act form; Geneanet “Marguerite”) — named in the original 1834 marriage act, present and consenting', 'confidence': 'high'},
    {'label': 'Grandparents', 'value': 'Léonard Schantz (d. before 1803) & Marguerite Breuner; Christian Dentzel (b. 1748) & Françoise Éléonore Helbling (1749–before 1816) — Geneanet trees only (C)', 'confidence': 'low'},
    {'label': 'Married', 'value': 'François Charles Marsal · 22 September 1834 · Wingen, acte no. 9 (ark 2126816, image read); witnesses include George Frey, cousin of the bride', 'confidence': 'high'},
    {'label': 'Child', 'value': 'Christian Marshall / Marsal (9 June 1841 – 16 November 1899)', 'confidence': 'high'},
    {'label': 'Death', 'value': 'Not known; death date left blank (Geneanet trees give no reliable death for her)', 'confidence': 'open'},
]
for sp in p.get('spouses', []):
    if sp.get('id') == 'I027':
        sp['note'] = 'Acte No. 9, 22 September 1834, Wingen (original register image read, ark 2126816); parents of Christian Marshall (Marsal).'
        sp['confidence'] = 'high'
_add_sources(p, 'X249')

# Louis Marsal and Madeleine Kochert: roles documented in the original acts; their own dates/parents stay Geneanet derivative
p = _P('I_MarsalLouis')
p['confidence'] = 'medium-high'
p['altNames'] = ['Louis Marsal']
p['summary'] = ('Louis Marsal of Wingen, a cultivateur aged 42 in 1811 and an aubergiste aged 63 in 1834, husband of Madeleine (Madelaine) Kochert and father of '
                'François Charles Marsal — both roles documented in the original Wingen birth acte no. 4 (1811) and marriage acte no. 9 (1834). Geneanet trees '
                'give his dates as 1769–1848 and his parents as Jean Marsal and Marie Françoise Eyband (derivative, unverified).')
p['notes'] = ('26 Dec 2026: named in the original Wingen Nuissances 1811 acte no. 4 (ark 2126594) as Louis Marsal, 42, cultivateur, declaring the birth of his '
              'son François Charles, and in Wingen Mariages 1834 acte no. 9 (ark 2126816) as Louis Marsal, aubergiste, 63, present and consenting to the '
              'marriage. His birth 1769, death 1848 at Wingen and parents Jean Marsal & Marie Françoise Eyband remain Geneanet tree data only (C).')
p['story'] = [
    'Louis Marsal appears in person in two original Wingen civil acts. On 17 February 1811 he declared the birth of his son François Charles before the officier de l’état civil: Louis Marsal, “âgé de quarante-deux ans, domicilié à Wingen, qualité ou profession: Cultivateur” (Naissances 1811, acte no. 4, ark 2126594, image read). On 22 September 1834 he was present and consenting at his son’s marriage as “Louis Marsal, aubergiste … demeurant à Wingen, âgé de soixante-trois ans” (Mariages 1834, acte no. 9, ark 2126816, image read). His age of 42 in February 1811 implies a birth about 1768/69, agreeing with the Geneanet year 1769.',
    'The Geneanet member trees (Christian Kiefer, Didier Ott) give his dates as 1769–1848, his wife as Marie Madeleine Kochert, and his parents as Jean Marsal (c. 1730–1772) and Marie Françoise Eyband (1740–1773). His role as husband and father is now original-record verified; his own dates and parents remain derivative (grade C), and no death act for him was viewed.'
]
p['facts'] = [
    {'label': 'Role documented', 'value': 'Father of François Charles Marsal, declared at the birth on 17 February 1811 (acte no. 4) and present and consenting at the marriage on 22 September 1834 (acte no. 9) — original Wingen register images read', 'confidence': 'high'},
    {'label': 'Occupation', 'value': 'Cultivateur (1811); aubergiste (innkeeper, 1834)', 'confidence': 'high'},
    {'label': 'Age', 'value': '42 in February 1811 (born c. 1768/69); 63 in September 1834 — as recited in the acts', 'confidence': 'high'},
    {'label': 'Born / Died', 'value': '1769 – 1848 · Wingen (Geneanet trees only, derivative, not verified)', 'confidence': 'low'},
    {'label': 'Parents', 'value': 'Jean Marsal and Marie Françoise Eyband (Geneanet trees only)', 'confidence': 'low'},
    {'label': 'Wife', 'value': 'Madeleine (Madelaine) Kochert, mother of François Charles Marsal (named in both acts)', 'confidence': 'high'},
    {'label': 'Child', 'value': 'François Charles Marsal (b. 16 February 1811, d. 2 September 1887 per Geneanet)', 'confidence': 'high'},
]
_add_sources(p, 'X248', 'X249')

p = _P('I_MarsalMarieMadeleineKochert')
p['confidence'] = 'medium-high'
p['altNames'] = ['Madelaine Kochert', 'Madeleine Kochert']
p['summary'] = ('Madeleine (Madelaine) Kochert of Wingen, wife of Louis Marsal and mother of François Charles Marsal — named as mother in the original Wingen birth '
                'acte no. 4 (1811) and present and consenting at the marriage acte no. 9 (1834). Geneanet trees give her dates as 1773–1846 and her parents as '
                'François Charles Kochert and Marie Madeleine Koehler (derivative, unverified).')
p['notes'] = ('26 Dec 2026: named in the original Wingen Naissances 1811 acte no. 4 (ark 2126594) as “Madelaine née Kochert à Wingen,” mother of the child, and '
              'in Wingen Mariages 1834 acte no. 9 (ark 2126816) as “Madelaine Kochert, sans profession … présente et consentante,” mother of the groom (no age '
              'quoted). Her birth 1773, death 1846 and parents François Charles Kochert & Marie Madeleine Koehler remain Geneanet derivative (C).')
p['story'] = [
    'Madeleine (Madelaine) Kochert is named in two original Wingen civil acts. In the 1811 birth act of her son François Charles (Naissances 1811, acte no. 4, ark 2126594, image read) she is “Madelaine née Kochert à Wingen,” the mother of the child born at the declarant’s house. In the 1834 marriage act of that son (Mariages 1834, acte no. 9, ark 2126816, image read) she is “Madelaine Kochert, sans profession … cy-présente et consentante, demeurant à Wingen,” the groom’s mother; her age is not quoted because the line is unclear.',
    'The Geneanet trees (Kiefer, Ott) give her dates as 1773–1846 and her parents as François Charles Kochert (1726–1818/19) and Marie Madeleine Koehler (1728–1807/19). Those dates and earlier generations remain derivative (grade C), while her role as wife and mother is now documented from the register images.'
]
p['facts'] = [
    {'label': 'Role documented', 'value': 'Mother of François Charles Marsal, named in the birth act of 17 February 1811 (acte no. 4) and present and consenting at the marriage of 22 September 1834 (acte no. 9) — original Wingen register images read', 'confidence': 'high'},
    {'label': 'Name forms', 'value': 'Madelaine née Kochert (1811 act); Madelaine Kochert (1834 act); Marie Madeleine Kochert (Geneanet)', 'confidence': 'high'},
    {'label': 'Born / Died', 'value': '1773 – 1846 · Wingen (Geneanet trees only, derivative, not verified)', 'confidence': 'low'},
    {'label': 'Parents', 'value': 'François Charles Kochert and Marie Madeleine Koehler (Geneanet trees only)', 'confidence': 'low'},
    {'label': 'Husband', 'value': 'Louis Marsal (cultivateur 1811; aubergiste 1834)', 'confidence': 'high'},
    {'label': 'Child', 'value': 'François Charles Marsal (b. 16 February 1811)', 'confidence': 'high'},
]
_add_sources(p, 'X248', 'X249')

# Jean-Georges Frédéric Schantz (I032) and Marguerite Dentzel (I033): act form documented; dates/parents derivative
p = _P('I032')
p['confidence'] = 'medium-high'
p['altNames'] = ['Jean George Schantz (as named in the 1834 marriage act)', 'Jean-Georges Frédéric Schantz']
p['summary'] = ('Named in the original Wingen marriage acte no. 9 (22 September 1834) as “Jean George Schantz, laboureur,” father of Françoise Schantz, present and '
                'consenting. Geneanet gives his fuller name Jean-Georges Frédéric Schantz (1771–1834) and his parents Léonard Schantz and Marguerite Breuner '
                '(derivative, unverified).')
p['notes'] = ('26 Dec 2026: the original Wingen Mariages 1834 acte no. 9 (ark 2126816, view 7/8, image read) calls the bride’s father “Jean George Schantz, '
              'laboureur,” present and consenting. The fuller name Jean-Georges Frédéric Schantz, dates 1771–1834 and parents Léonard Schantz & Marguerite '
              'Breuner remain Geneanet “dott” tree data (C). The act also calls the mother “Marguerithe Dentzel”; Geneanet gives 20 June 1803 as the marriage.')
p['story'] = [
    'Jean George Schantz appears in the original Wingen marriage act of his daughter Françoise on 22 September 1834 (Mariages 1834, acte no. 9, ark 2126816, view 7/8, image read) as “Jean George Schantz, laboureur … demeurant à Wingen,” present and consenting to her marriage to François Charles Marsal. The act form of his name is Jean George Schantz (not Jean-Georges Frédéric); with his wife Marguerithe Dentzel he is documented as Françoise’s parent from the register image.',
    'The Geneanet tree of Didier Ott gives his fuller name as Jean-Georges Frédéric Schantz (1771–1834) and his parents as Léonard Schantz (d. before 1803) and Marguerite Breuner, and dates the marriage to Marguerite Dentzel to 20 June 1803. Those dates, the fuller name and the earlier generation remain derivative (grade C); only the act form and his role as father are original-record verified.'
]
p['facts'] = [
    {'label': 'Name as in act', 'value': 'Jean George Schantz, laboureur (Wingen Mariages 1834 acte no. 9, original image read)', 'confidence': 'high'},
    {'label': 'Role documented', 'value': 'Father of Françoise Schantz, present and consenting at her marriage on 22 September 1834', 'confidence': 'high'},
    {'label': 'Geneanet form', 'value': 'Jean-Georges Frédéric Schantz, 1771–1834 (Geneanet “dott”, derivative, not verified)', 'confidence': 'low'},
    {'label': 'Parents', 'value': 'Léonard Schantz (d. before 1803) and Marguerite Breuner — Geneanet trees only', 'confidence': 'low'},
    {'label': 'Wife', 'value': 'Marguerithe Dentzel (act form; Geneanet Marguerite), 1780–1853 per Geneanet', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'Françoise Schantz (b. 28 January 1810, Wingen)', 'confidence': 'high'},
]
_add_sources(p, 'X249')

p = _P('I033')
p['confidence'] = 'medium-high'
p['altNames'] = ['Marguerithe Dentzel (as named in the 1834 marriage act)', 'Marguerite Dentzel']
p['summary'] = ('Named in the original Wingen marriage acte no. 9 (22 September 1834) as “Marguerithe Dentzel,” mother of Françoise Schantz, present and consenting '
                '(her age on the act is partly obscured and not quoted). Geneanet gives her dates as 28 January 1780 – 28 March 1853 and her parents as Christian '
                'Dentzel and Françoise Éléonore Helbling (derivative, unverified).')
p['notes'] = ('26 Dec 2026: the original Wingen Mariages 1834 acte no. 9 (ark 2126816, view 7/8, image read) names the bride’s mother as “Marguerithe Dentzel,” '
              'present and consenting, and she signs. Her age on the act is partly obscured and is not quoted. The Geneanet dates 1780–1853 and parents Christian '
              'Dentzel & Françoise Éléonore Helbling remain derivative (C). Her burial date given on one Geneanet tree (28 March 1853) is not verified.')
p['story'] = [
    'Marguerithe Dentzel appears in the original Wingen marriage act of her daughter Françoise on 22 September 1834 (Mariages 1834, acte no. 9, ark 2126816, view 7/8, image read) as “Marguerithe Dentzel,” mother of the bride, present and consenting; she signed the act. Her stated age is partly obscured and is not quoted here. With her husband Jean George Schantz she is documented as Françoise’s parent from the register image.',
    'The Geneanet tree gives her dates as 28 January 1780 – 28 March 1853 and her parents as Christian Dentzel (b. 1748) and Françoise Éléonore Helbling (1749–before 1816), married 1775. Those dates and the earlier generation remain derivative (grade C); only the act form “Marguerithe Dentzel” and her role as mother are original-record verified.'
]
p['facts'] = [
    {'label': 'Name as in act', 'value': 'Marguerithe Dentzel (Wingen Mariages 1834 acte no. 9, original image read; signs the act)', 'confidence': 'high'},
    {'label': 'Role documented', 'value': 'Mother of Françoise Schantz, present and consenting at her marriage on 22 September 1834', 'confidence': 'high'},
    {'label': 'Born / Died', 'value': '28 January 1780 – 28 March 1853 (Geneanet trees only, derivative, not verified)', 'confidence': 'low'},
    {'label': 'Parents', 'value': 'Christian Dentzel (b. 1748) and Françoise Éléonore Helbling (1749–before 1816, m. 1775) — Geneanet trees only', 'confidence': 'low'},
    {'label': 'Husband', 'value': 'Jean George Schantz (act form; Geneanet Jean-Georges Frédéric, 1771–1834)', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'Françoise Schantz (b. 28 January 1810, Wingen)', 'confidence': 'high'},
]
_add_sources(p, 'X249')

# --- Christian Marshall (Marsal) I018
p = _P('I018')
p['notes'] = ('Alsace-born cooper of Waterloo village, Seneca Co., NY; surname Marsal in Alsace, Marshall in America. Headstone at Saint Mary’s Cemetery, '
              'Waterloo reads “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847–1914” (image viewed). Death 16 Nov 1899 at '
              'Waterloo. 26 Dec 2026: parents François Charles Marsal (1811–1887) and Françoise Schantz are now original-record verified through the Wingen '
              'Mariages 1834 acte no. 9 (ark 2126816, image read), which names them as parents of François Charles (and thus grandparents of Christian); the '
              'Wingen Naissances 1841 alphabetical table (ark 2126625, view 16/17, image read) lists “Marsal Chrétien, 9 juin, no 10” (grade B — the act page '
              'itself was not located in the scans). The 1894 Seneca County business directory (OCR) lists “Marshall Christian, b 1841 in France, w Catharine, '
              'cooper, owns factory and res Washington cor Lincoln,” with children Anna F., George L., John, Kate L. and Frederick G., and “Marshall Lewis, '
              'b 1854, w Mary, cooper, owns h Washington” (relationship not stated — lead C).')
p['story'] = [
    'Christian Marshall was born at Wingen in Bas-Rhin, Alsace, on 9 June 1841, the son of François Charles Marsal (Marxal/Marsal) and Françoise Schantz. The Wingen Naissances 1841 alphabetical table (Archives d’Alsace ark 2126625, view 16 of 17, original image read) lists “Marsal Chrétien — 9 juin — no 10”; the act page itself was not found in the scanned register, so the birth is grade B (the Waterloo headstone agrees on 9 June 1841). His parents’ marriage is original-record verified: Wingen Mariages 1834, acte no. 9 (ark 2126816, image read), 22 September 1834, records François Charles Marsal, born 16 February 1811, son of Louis Marsal and Madelaine Kochert, marrying Françoise Schantz, born 28 January 1810, daughter of Jean George Schantz and Marguerithe Dentzel. The family surname became Marshall in America.',
    'He worked as a cooper at Waterloo, Seneca County, New York. The 1894 Reference business directory of Seneca County lists “Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln,” with “Marshall Anna F. Miss, woolen weaver, dau of Christian,” “Marshall George L., b 1871, cooper, son of Christian,” “Marshall John, b 1877, laborer, son of Christian,” “Marshall Kate L. Miss, mill operative, home with her father Christian,” and “Marshall Frederick G., b 1865, w Margaret J., meat market” (OCR of the printed directory, grade B+); the same directory lists “Marshall Lewis, b 1854, w Mary, cooper, owns h Washington” without stating any relationship (a lead only), and Christian Marshall among Fayette’s excise commissioners.',
    'He married Catherine Mackin, an Irish immigrant, probably about 1865 at St Mary’s Church, Waterloo (the register has not been viewed). Their daughter Mary Catherine Marshall was born in 1873. Their headstone at Saint Mary’s Cemetery, Waterloo — photographed and read directly — says “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914,” with “MARSHALL” at the base. It settles his death date as 16 November 1899 and places his death at Waterloo, not Wingen as an earlier WikiTree summary had it. Catherine’s 1914 obituary calls her the widow of Christian Marshall, “late of this village.”',
    'His father’s origins are documented in the Wingen registers: François Charles Marsal, born 16 February 1811 at Wingen (Naissances 1811, acte no. 4, image read), son of Louis Marsal (cultivateur, 42 in 1811; aubergiste, 63 in 1834) and Marie Madeleine Kochert (Madelaine); he married Françoise Schantz (b. 28 January 1810), daughter of Jean George Schantz, laboureur, and Marguerithe Dentzel, at Wingen on 22 September 1834 (Mariages 1834, acte no. 9, image read). Geneanet trees give François Charles’s death at Waterloo on 2 September 1887 — still derivative only — and earlier generations (Jean Marsal & Marie Françoise Eyband; François Charles Kochert & Marie Madeleine Koehler; Léonard Schantz & Marguerite Breuner; Christian Dentzel & Françoise Éléonore Helbling) remain Geneanet tree data, grade C.'
]
for f in p.get('facts', []):
    if f.get('label') == 'Parents':
        f['value'] = 'François Charles Marsal (16 February 1811 – 2 September 1887, death per Geneanet) and Françoise Schantz (b. 28 January 1810) — original Wingen marriage act 22 September 1834 (acte no. 9, ark 2126816, image read); Christian’s own birth from the 1841 Wingen births table (“Marsal Chrétien, 9 juin, no 10”, ark 2126625, image read; act page not located)'
        f['confidence'] = 'high'
    if f.get('label') == 'Birth':
        f['value'] = '9 June 1841 · Wingen, Bas-Rhin, Alsace — Wingen Naissances 1841 alphabetical table “Marsal Chrétien, 9 juin, no 10” (image read; act page not located, grade B); headstone agrees'
        f['confidence'] = 'medium-high'
    if f.get('label') == 'Occupation':
        f['value'] = 'Cooper at Waterloo, New York — 1894 Seneca County business directory: “Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln” (OCR, B+)'
p['facts'].append({'label': '1894 directory household', 'value': 'Waterloo: Christian Marshall (b 1841 France, w Catharine, cooper, owns factory, Washington cor Lincoln); children Anna F. (woolen weaver), George L. (b 1871, cooper), John (b 1877, laborer), Kate L. (mill operative), Frederick G. (b 1865, meat market, w Margaret J.). Mary Catherine (b 1873) is not listed. Seneca Falls: Nunnold Bros (Louis E. and Jacob J., 113–115 Fall) with clerk Edwin P. Mackin — context clue C only (X251).', 'confidence': 'medium-high'})
_add_sources(p, 'X249', 'X250', 'X251')

# --- Paul J. Boyer (I006)
p = _P('I006')
p['notes'] = (p.get('notes', '') + ' 26 Dec 2026: the August 1950 Toledo telephone directory (OCR, X252) lists “Boyer Paul J 3927 Drexel dr Kingwood-9727” — the residence before 2266 Scottwood Avenue (1971). '
              'Occupation and 1971 Blade obituary remain unobtained (the Toledo library obituary lookup answered HTTP blocked/timeout; X266 not needed).')
p['story'] = [s.replace('The Lucas County Blade obituary index gives his residence at death as 2266 Scottwood Avenue, Toledo; his occupation and obituary text have not yet been found.',
                        'The Lucas County Blade obituary index gives his residence at death as 2266 Scottwood Avenue, Toledo; in August 1950 the Toledo telephone directory (OCR) placed him at 3927 Drexel Drive, and his occupation and obituary text have not yet been found.')
              for s in p.get('story', [])]
if not any('3927 Drexel' in s for s in p['story']):
    p['story'].append('The August 1950 Toledo telephone directory (Internet Archive toledovicinityte00ohio, OCR, grade B) lists “Boyer Paul J 3927 Drexel dr Kingwood-9727,” placing Paul and Mary C. Boyer at 3927 Drexel Drive before the 2266 Scottwood Avenue address given in the 1971 obituary index. A phone book gives no occupation.')
_set_fact(p, 'Residence 1950', '3927 Drexel Dr, Toledo (telephone directory, August 1950, OCR; X252) — before 2266 Scottwood Avenue (1971)', 'medium')
_add_sources(p, 'X252')

# --- Charles Boyer (I012)
p = _P('I012')
p['notes'] = (p.get('notes', '') + ' 26 Dec 2026: Mount Calvary “Book Five” (1975) OCR gives the Boyer block entry “Charles Co. C 143rd Ind Inf” with NO dates — confirming the unit and cemetery but not the death date; '
              '15 September 1887 therefore rests on the Find a Grave biography alone. The same book’s Old Cathedral (St. Francis Xavier) burial transcription records the 8 August 1786 service for '
              'Louis-Hector Boyer (“native of Montreal in Canada aged about 59y”) and “Marie Elizabeth Laderounte, wife of Francois [Boyer], 17 Dec 1808 — age about 30y.”')
p['story'] = [s.replace('The death date and place, 15 September 1887 at Vincennes, come from the memorial’s transcription of the 1975 “Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five”; no civil death record or church burial register has been viewed, and the earlier FamilySearch estimate of 1873–1880 is superseded.',
                        'The 1975 “Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five” (OCR read, X254) lists “Charles Co. C 143rd Ind Inf” with no dates, confirming the unit and cemetery but not a death date; the date and place, 15 September 1887 at Vincennes, come from the Find a Grave biography alone. No civil death record or church burial register has been viewed, and the earlier FamilySearch estimate of 1873–1880 is superseded.')
              for s in p.get('story', [])]
_set_fact(p, 'Mount Calvary Book Five (1975)', 'OCR lists “Charles Co. C 143rd Ind Inf” with no dates — confirms unit and cemetery; death date still from Find a Grave biography only (X254)', 'medium')
_add_sources(p, 'X254')

# --- Louis-Hector Boyer (I034) and Barbe Catherine Seguin (I031): Old Cathedral burial transcriptions
p = _P('I034')
p['story'] = list(p.get('story', [])) + [
    'An Old Cathedral (St. Francis Xavier) burial transcription printed in the 1975 Mount Calvary “Book Five” (OCR, X254; the transcribed church register itself was not viewed) records “Louis, Sr. 8 Aug 1786 by us — was celebrated a solemn service for the repose of the soul of the late Sr. Louis Boyer killed by the savages at Tere Haute on Wabash. He was a native of Montreal in Canada aged about 59y.” The entry corroborates his death/burial date of 8 August 1786, his Montreal origin and a death by violence near Terre Haute on the Wabash; the age “about 59” fits a birth of 1725. It is a printed transcription (grade B), not an image of the church register.'
]
p['facts'].append({'label': 'Old Cathedral burial transcription', 'value': '8 August 1786: solemn service for “the late Sr. Louis Boyer killed by the savages at Tere Haute on Wabash. He was a native of Montreal in Canada aged about 59y” — Old Cathedral (St. Francis Xavier) burial transcription via Mount Calvary Book Five OCR (X254), transcribed register, image not viewed', 'confidence': 'medium-high'})
_add_sources(p, 'X254')

p = _P('I031')
p['story'] = list(p.get('story', [])) + [
    'An Old Cathedral (St. Francis Xavier) burial transcription printed in the 1975 Mount Calvary “Book Five” (OCR, X254) records “Marie Elizabeth Laderounte, wife of Francois [Boyer] 17 Dec 1808 – age about 30y,” matching her death date of 17 December 1808 and adding the name form Laderounte (the family also used “Seguin or Laderoute”). The same transcription includes the infant burials “Marie dau of Francois Boyer & Barbe Sagnien 9 Feb 1793 age about 2m” and “Charles, son of Francois Boyer & Barbe Seguin 1 Apr 1803 about 2[4?]y” — the latter reading probably “2y” given his 25 November 1800 baptism, and flagged as an OCR ambiguity.'
]
p['facts'].append({'label': 'Old Cathedral burial transcription', 'value': '“Marie Elizabeth Laderounte, wife of Francois [Boyer], 17 Dec 1808 — age about 30y” (Old Cathedral burial transcription via Mount Calvary Book Five OCR, X254); name variants Seguin / Laderoute / Laderounte', 'confidence': 'medium-high'})
_add_sources(p, 'X254')

# ===========================================================================
# 4. Morton / Goldstein / Jakubowitz updates
# ===========================================================================

# --- Goldie Jakubowitz Morton (M_Goldie)
p = _P('M_Goldie')
p['summary'] = ('Toronto-born daughter of Polish-Jewish immigrants Abraham Jakubowitz and Dora Zyslja Birencholc; married Dr. David G. Morton in Windsor, Ontario, '
                'on 16 August 1932; mother of Carl, Marian (later Mrs. Alan Shapiro of Cleveland) and Hannah; died in Southfield, Michigan, on 8 June 1971. '
                'Her obituary — previously reported not found — is in the Detroit Jewish News, 11 June 1971, p. 51.')
p['notes'] = ('Toronto (memorial/gravestone) vs Michigan (1940/1950 censuses) conflict kept visible; Toronto accepted. Marriage 16 Aug 1932 Windsor, Ontario documented by index; '
              'first-cousin link probable (medium-high). 26 Dec 2026: obituary FOUND — Detroit Jewish News, 11 June 1971, p. 51 (original page image + OCR, X257): '
              '“GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan '
              '(Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren.” This corrects the 25 Dec negative search; '
              'died 8 June 1971 matches the Michigan death index (60872/4457171). Her sister Mollie Gelberg’s 2003 obituary also names “the late Goldie Morton” (X263).')
p['story'] = [
    'Goldie Jakubowitz was born on 9 March 1910 in Toronto, Ontario, the daughter of Abraham Jakubowitz and Dora Zyslja Birencholc, Polish Jews who married at Szczekociny in 1900. Her siblings were Samuel and Alfred Jacobs, Rose Mankoff, Sarah Davis, Mollie Gelberg and Maury Jacobs. Her gravestone gives Toronto, and her memorial gives the date 9 March 1910; the 1940 and 1950 censuses both say she was born in Michigan. Toronto stands as the better-supported birthplace, with the census conflict kept visible. Her birth was not found in the Ontario birth index searched.',
    'She married Dr. David G. Morton on 16 August 1932 in Windsor, Essex County, Ontario, across the Detroit River; the Ontario marriage index records the couple as “David Morton” and “Goldye Jakubowitz.” No 1930 census entry for Goldie has been found. The 1940 census records David and Goldie in Detroit with Carl and Marion, and the 1950 census the household at 18317 Sorrento with Carl, Marian and Hannah.',
    'Goldie’s father Abraham and David’s mother Hannah were probably siblings, both children of Mordechai David and Rose Jakubowicz, which would make Goldie and David first cousins. The link rests on the Hebrew names on their gravestones and the matching mothers’ names in the Michigan death indexes; no record states it directly, and it is rated medium-high.',
    'She died on 8 June 1971 in Southfield, Michigan, aged 61, and is buried at Clover Hill Park Cemetery, Birmingham, under a stone reading “Beloved wife and mother — Goldie Morton, March 9, 1910 – June 8, 1971.” Her obituary, located on 26 December 2026 in the Detroit Jewish News of 11 June 1971 (p. 51, original page image read), reads: “GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren.” The notice corrects the earlier negative search, places the family at 16215 Oxley, Southfield, locates Dr. Carl Morton at Fort Ord, California, in June 1971 (consistent with his Army service and 1971 discharge), and identifies the previously unresolved daughter Marian as Marian Shapiro of Cleveland — the key to her 1978 death in Ohio.'
]
p['facts'] = [
    {'label': 'Born', 'value': '9 March 1910 · Toronto, Ontario (memorial and gravestone; 1940 and 1950 censuses say Michigan — conflict kept)', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '8 June 1971 · Southfield, Michigan; residence 16215 Oxley, Southfield (DJN obituary, 11 June 1971, p. 51; Michigan death index 60872/4457171)', 'confidence': 'high'},
    {'label': 'Obituary', 'value': 'Detroit Jewish News, 11 June 1971, p. 51 (original page image + OCR read): “GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren.” — found 26 Dec 2026, correcting the 25 Dec “not found” (X257)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Abraham Jakubowitz and Dora Zyslja Birencholc', 'confidence': 'high'},
    {'label': 'Married', 'value': 'Dr. David G. Morton · 16 August 1932 · Windsor, Essex County, Ontario', 'confidence': 'high'},
    {'label': 'Children', 'value': 'Dr. Carl Bernard Morton (at Fort Ord, Calif., June 1971); Marian Morton = Marian Shapiro of Cleveland (Mrs. Alan Shapiro, d. 1978); Hannah Morton', 'confidence': 'high'},
    {'label': 'Cousins', 'value': 'Probably first cousins: her father Abraham and David’s mother Hannah were probably siblings', 'confidence': 'medium-high'},
    {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'high'},
]
_add_sources(p, 'X257', 'X263')

# --- Dr. David G. Morton (M_David): Carl at Fort Ord June 1971; father-in-law/obituary
p = _P('M_David')
p['story'] = list(p.get('story', [])) + [
    'Goldie’s obituary in the Detroit Jewish News of 11 June 1971, p. 51 (original page image read, X257), names “her husband, Dr. David” and “a son, Dr. Carl of Fort Ord, Calif.” — placing their son Carl, then a U.S. Army major, at Fort Ord, California, at the time of his mother’s death in June 1971, consistent with his 1971 honorable discharge. The same notice names daughters “Mrs. Alan (Marian) Shapiro of Cleveland and Hannah.”'
]
p['facts'].append({'label': 'Son Carl in June 1971', 'value': 'Dr. Carl (Bernard) Morton was at Fort Ord, California, when his mother died on 8 June 1971 (Goldie’s DJN obituary, 11 June 1971, p. 51; X257), consistent with his U.S. Army service as a major and 1971 discharge', 'confidence': 'high'})
p['facts'].append({'label': 'Goldie’s obituary', 'value': 'Detroit Jewish News, 11 June 1971, p. 51 — names husband Dr. David, son Dr. Carl of Fort Ord, daughters Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters, two grandchildren (X257)', 'confidence': 'high'})
_add_sources(p, 'X257')

# Also add the 1971 obituary note to Carl Bernard Morton (I004)
p = _P('I004')
p['notes'] = (p.get('notes', '') + ' Goldie’s obituary (Detroit Jewish News, 11 June 1971, p. 51; X257) names “a son, Dr. Carl of Fort Ord, Calif.” in June 1971, consistent with his Army service as a major and 1971 discharge.')
_add_sources(p, 'X257')

# --- Marian Morton = Marian Shapiro (M_Marian)
p = _P('M_Marian')
p['name'] = 'Marian Morton Shapiro'
p['displayName'] = 'Marian Morton Shapiro'
p['given'] = 'Marian E.'
p['surname'] = 'Morton Shapiro'
p['altNames'] = ['Marian Morton', 'Marian Shapiro', 'Marion Morton']
p['birth'] = {'date': '1939-11-18', 'display': '18 November 1939 (SSDI-derived compiled entry; headstone says 1939)', 'place': 'Michigan (probable)'}
p['death'] = {'date': '1978-07', 'display': 'July 1978 (SSDI-derived compiled entry; headstone says 1978)', 'place': 'Cleveland, Ohio (probable, strong)'}
p['birthPlace'] = 'Michigan (probable)'
p['deathPlace'] = 'Cleveland, Ohio (probable, strong)'
p['confidence'] = 'medium-high'
p['spouses'] = [{'name': 'Alan Shapiro', 'date': '', 'place': 'Cleveland, Ohio',
                 'note': 'Named in her mother Goldie’s 1971 obituary as “Mrs. Alan (Marian) Shapiro of Cleveland.” A Cleveland attorney Alan Jay Shapiro (b. 20 October 1938) appears in public professional directories as context only, not proved to be her husband.',
                 'status': '', 'confidence': 'medium-high'}]
p['summary'] = ('Daughter of Dr. David G. Morton and Goldie Jakubowitz Morton; married name Shapiro; lived in Cleveland, Ohio; died in 1978 of breast cancer '
                'and is buried at Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio, under “Beloved Wife & Mother / Marian Shapiro / 1939 1978” '
                '(Find a Grave 274319863, headstone photograph read). Her mother’s 1971 obituary names her as “Mrs. Alan (Marian) Shapiro of Cleveland.” '
                'Identity probable (strong); exact dates 18 November 1939 – July 1978 come from a compiled SSDI-derived entry only.')
p['notes'] = ('26 Dec 2026: Marian Morton = Marian Shapiro of Cleveland (probable, strong). Her mother’s DJN obituary of 11 June 1971 (X257) names “Mrs. Alan '
              '(Marian) Shapiro of Cleveland”; Find a Grave 274319863 at Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio, 1939–1978, with '
              'the original headstone photograph “Beloved Wife & Mother / Marian Shapiro / 1939 [Star of David] 1978” (photo by Beth Martin, 2024; X258); the '
              'SSDI-derived AncientFaces entry gives 18 November 1939 – July 1978, age 38 (compiled only, X259). This supersedes the earlier negative search: '
              'she did not disappear in Michigan records — she died in Ohio. The exact dates are compiled-only; an Ohio death certificate (not freely '
              'available for 1978) would confirm them and her parents. Husband Alan Shapiro is named from the 1971 obituary; the Cleveland attorney of that '
              'name in public directories is context only, not proved.')
p['story'] = [
    'Marian — recorded as “Marion” by the 1950 census enumerator — was the second child of Dr. David G. Morton and Goldie Jakubowitz Morton and was ten years old in April 1950. A “Marian E. Morton” appears in the 1960 Michiganensian at the University of Michigan, almost certainly her.',
    'Her mother’s obituary in the Detroit Jewish News of 11 June 1971 (p. 51, original page image read) resolves her married name and city: “two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah.” She had married Alan Shapiro and was living in Cleveland, Ohio — which explains why searches of Michigan records and Find a Grave found nothing.',
    'Find a Grave memorial 274319863 records “Marian Shapiro,” 1939–1978, at Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio; the original headstone photograph (added by Beth Martin in 2024) reads “Beloved Wife & Mother / Marian Shapiro / 1939 [Star of David] 1978.” A compiled, SSDI-derived AncientFaces entry gives 18 November 1939 – July 1978 (age 38). The identification with Marian Morton is probable (strong) from the name, married surname, city, death year and birth year; the exact dates are compiled-only and an Ohio death certificate has not been viewed.',
    'She died in 1978 of breast cancer, as her brother Carl’s 2026 obituary records. She is buried in Ohio, not Michigan. Her husband Alan Shapiro is named only from the 1971 obituary; a Cleveland attorney Alan Jay Shapiro (born 20 October 1938) appears in public professional directories as a plausible context match, not a proved identification.'
]
p['facts'] = [
    {'label': 'Also known as', 'value': 'Marian Morton (birth name); Marian Shapiro / Mrs. Alan (Marian) Shapiro of Cleveland (married name, named in her mother’s 1971 obituary)', 'confidence': 'medium-high'},
    {'label': 'Born', 'value': '18 November 1939 (SSDI-derived compiled AncientFaces entry; headstone says 1939; 1950 census age 10 says c. 1939–40, Michigan)', 'confidence': 'medium'},
    {'label': 'Died', 'value': 'July 1978 (SSDI-derived compiled entry; headstone says 1978) · Cleveland, Ohio (probable, strong); died of breast cancer per family', 'confidence': 'medium'},
    {'label': 'Burial', 'value': 'Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio — headstone “Beloved Wife & Mother / Marian Shapiro / 1939 1978” (Find a Grave 274319863, photo by Beth Martin 2024; image read)', 'confidence': 'high'},
    {'label': 'Married name', 'value': 'Shapiro — wife of Alan Shapiro, “Mrs. Alan (Marian) Shapiro of Cleveland” in Goldie Morton’s 11 June 1971 obituary (X257); identity probable (strong)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Dr. David G. Morton and Goldie Jakubowitz Morton', 'confidence': 'high'},
    {'label': 'Identity / dates caveat', 'value': 'Identity probable (strong) from name, surname, city, years 1939–1978; exact dates 18 Nov 1939 – July 1978 are compiled-only (no Ohio death certificate viewed). Supersedes the earlier negative Michigan search.', 'confidence': 'medium'},
]
p['tags'] = ['morton', 'shapiro', 'cleveland']
_add_sources(p, 'X257', 'X258', 'X259')

# --- Hannah Goldstein (M_HannahG): SS-5 federal corroboration of Jakubowicz
p = _P('M_HannahG')
p['summary'] = ('Born Chana Jakubowicz on 10 July 1883 in Kraszewice, Poland, daughter of Mordechai David (recorded as David Jacobs) and Rose Prumnicki; married Israel '
                'Goldstein in Częstochowa in 1901; emigrated with her eight children on the S.S. Finland in 1921; died at Providence Hospital, Detroit, on 19 May 1940 '
                'and is buried at Clover Hill; probably the sister of Abraham Jakubowitz (probable, strong — not proved by any single record). Her daughter Rose’s '
                'federal NUMIDENT SS-5 record spells her maiden name HANNAH JAKUBOWICZ.')
p['notes'] = (p.get('notes', '') + ' 26 Dec 2026: federal corroboration — the NARA AAD NUMIDENT SS-5 abstract for her daughter Rose S. Jacobs (SSN 364607642; other name Rose Sarah Goldstein; b. 23 Jan 1912, Częstochowa, Poland) '
              'names mother HANNAH JAKUBOWICZ and father ISRAEL GOLDSTEIN (X256), matching the 1901 Częstochowa marriage index (GOLDSZTEJN Izrajel × JAKUBOWICZ Chana) and the Hebrew stones. '
              'The SS-5 does not name a sibling: Hannah–Abraham siblinghood remains probable (strong), not proved. Her husband Israel’s Goldstein’s Bakery is documented at 10230 Dexter Blvd. from December 1936 (X260).')
p['story'] = list(p.get('story', []))
p['story'][-1] = p['story'][-1] + ' The 26 December 2026 strategy pass adds federal corroboration of her maiden name: NARA’s AAD NUMIDENT SS-5 abstract for her daughter Rose S. Jacobs (SSN 364607642; other name Rose Sarah Goldstein; born 23 January 1912, Częstochowa, Poland) names her mother as HANNAH JAKUBOWICZ and her father as ISRAEL GOLDSTEIN (X256). That Polish spelling matches the 1901 Częstochowa marriage index and the gravestones. The SS-5 record names no sibling, so Hannah and Abraham Jakubowitz remain probable (strong), not proved, siblings.'
p['facts'].append({'label': 'Daughter Rose’s SS-5', 'value': 'NARA AAD NUMIDENT SS-5 abstract, Rose S. Jacobs (SSN 364607642, other name Rose Sarah Goldstein; b. 23 Jan 1912 Częstochowa, Poland): mother HANNAH JAKUBOWICZ, father ISRAEL GOLDSTEIN — federal corroboration of Hannah’s maiden name in its Polish form; names no sibling, so Hannah–Abraham still probable (strong), not proved (X256)', 'confidence': 'high'})
p['facts'].append({'label': 'Bakery (husband Israel)', 'value': 'Goldstein’s Bakery, 10230 Dexter Blvd., TOWNSEND 8-4929; first anniversary December 1936 (opened c. Dec 1935); ads continue in DJN 1944–1955 (X260)', 'confidence': 'high'})
_add_sources(p, 'X256', 'X260', 'X261')

# --- Israel Goldstein (M_Israel): bakery address and opening
p = _P('M_Israel')
p['summary'] = ('Born Israel Goldsztaejn in Piotrków Trybunalski on 10 September 1873, son of Moshe Aaron and Sarah Goldstein; married Hannah Jakubowicz in Częstochowa '
                'in 1901; owner of Goldstein’s Bakery at 10230 Dexter Blvd., Detroit (first anniversary December 1936, opened c. December 1935); died in Detroit on '
                '14 September 1943 and was buried (Workmen’s Circle Cemetery per certificate and obituary; Find a Grave places his stone at Clover Hill Park — conflict kept).')
p['notes'] = (p.get('notes', '') + ' 26 Dec 2026: Goldstein’s Bakery address documented — Detroit Jewish Chronicle, 18 Dec 1936, p. 11, “Goldstein’s Bakery on Dexter Celebrates First Anniversary”: '
              '10230 Dexter Blvd., TOWNSEND 8-4929; first anniversary that week (opened c. Dec 1935); boxed ad on the same page; ads for Goldstein’s Bakery at 10230 Dexter continue in DJN 1944–1955 (OCR/snippet level). '
              'The 1936 article names the bakery, not the proprietor; attribution to Israel rests on his 1943 DJN obituary (“owner of Goldstein’s Bakery on Dexter Blvd.”). '
              'His daughter Rose’s NUMIDENT SS-5 names father Israel Goldstein and mother Hannah Jakubowicz (X256). His son Abraham-in-law? No — both Israel Goldstein and Abraham Jakubowitz were Detroit bakers in Dec 1936 (context, not proof of siblinghood).')
p['story'] = [
    s if 'Goldstein’s Bakery' not in s else s + ' The bakery’s address and opening are now documented: the Detroit Jewish Chronicle of 18 December 1936 (p. 11, original page image read) reports “Goldstein’s Bakery on Dexter Celebrates First Anniversary” at 10230 Dexter Blvd. — so the shop opened about December 1935 — and carries a boxed advertisement “GOLDSTEIN’S BAKERY — Best Baked Goods in Town — 10230 DEXTER BLVD. — TOWNSEND 8-4929.” Ads for Goldstein’s Bakery at 10230 Dexter continue in the Detroit Jewish News in 1944–1955. The 1936 article names the bakery, not the proprietor; the identification with Israel rests on his 1943 obituary. In the same December 1936 issue, his wife Hannah’s probable brother Abraham Jakubowitz announced the opening of the Co-operative Bakery at 9404 Oakland Ave. — both men were Detroit bakers that month, a community and occupational link, not proof of their siblinghood.'
    for s in p.get('story', [])
]
p['facts'].append({'label': 'Goldstein’s Bakery', 'value': '10230 Dexter Blvd., Detroit; phone TOWNSEND 8-4929; first anniversary December 1936 (opened c. December 1935) — Detroit Jewish Chronicle, 18 Dec 1936, p. 11, article and ad (original page image read, X260); continuing ads in DJN 1944–1955; proprietor attribution from the 1943 obituary', 'confidence': 'high'})
p['facts'].append({'label': 'Daughter Rose’s SS-5', 'value': 'NARA AAD NUMIDENT SS-5 abstract for Rose S. Jacobs (SSN 364607642): father ISRAEL GOLDSTEIN, mother HANNAH JAKUBOWICZ, birthplace Czenetochowa, Poland (X256)', 'confidence': 'high'})
_add_sources(p, 'X256', 'X260')

# --- Abraham Jakubowitz (M_Abraham): Co-operative Bakery + unveiling
p = _P('M_Abraham')
p['summary'] = ('Born in Poland in 1878, son of Mordechai (Morris) Jakubowitz and Rose; married Dora Zyslja Birencholc at Szczekociny in 1900; opened the Co-operative '
                'Bakery at 9404 Oakland Ave. near Westminster, Detroit, in December 1936 after “30 years in the baking business”; father of Goldie Jakubowitz Morton '
                'and five other children; probably the brother of Hannah Goldstein (probable, strong — not proved by any single record); died in Detroit on 21 August '
                '1948 and is buried at Machpelah.')
p['notes'] = (p.get('notes', '') + ' 26 Dec 2026: Detroit Jewish Chronicle, 18 Dec 1936, p. 5 ad and p. 11 article (images read, X261): “A. JAKUBOWITZ OPENS NEW BAKERY” — '
              'Co-operative Bakery, 9404 Oakland Ave. near Westminster, grand opening Saturday 19 December 1936; “a veteran in local baking circles, having spent the last 30 years in the baking business” '
              '(c. 1906 onward), matching his 1948 death certificate “in this community 42 yrs.” (c. 1906). Both Israel Goldstein and Abraham Jakubowitz were Detroit bakers in Dec 1936 — context, not proof of siblinghood. '
              'Unveiling notices April 1949 (X264): “The family of the late Abraham Jacobs (Jakubowitz) announce the unveiling of a monument in his memory at 2 p.m. Sunday, April 10, at Machpelah Cemetery. Rabbi L. Goldman will officiate” '
              '(DJN 1 Apr 1949 p. 24; DJC 1 Apr 1949 p. 15 and 8 Apr 1949 p. 15). His son Maury used the surname Jacobs; sister Mollie Gelberg’s 2003 obituary names “the late Al Jacobs, the late Samuel Jacobs, the late Maury Jacobs, the late Rose Mankoff and the late Goldie Morton” (X263).'
              ' A separate Detroit Mendel Jakubowicz family is NOT linked (X265).')
p['story'] = [
    s if 'In 1900 he married' not in s else s + ' His Detroit bakery is now documented: the Detroit Jewish Chronicle of 18 December 1936 (p. 5 display advertisement and p. 11 article, original page images read) announced “A. JAKUBOWITZ OPENS NEW BAKERY” — the Co-operative Bakery at 9404 Oakland Ave. near Westminster, grand opening Saturday 19 December 1936. The paper calls him “a veteran in local baking circles, having spent the last 30 years in the baking business,” placing his start about 1906 and matching his 1948 death certificate’s “in this community 42 yrs.” (c. 1906). In the same issue, Israel Goldstein’s bakery at 10230 Dexter Blvd. marked its first anniversary — both men were Detroit bakers in December 1936, a concrete occupational tie between the two households, though still not proof that Hannah and Abraham were siblings.'
    for s in p.get('story', [])
]
p['story'].append('The family announced his unveiling in April 1949 as “Abraham Jacobs (Jakubowitz)”: a monument at Machpelah Cemetery, unveiled at 2 p.m. Sunday 10 April 1949 with Rabbi L. (Leo) Goldman officiating (Detroit Jewish News 1 April 1949 p. 24; Detroit Jewish Chronicle 1 and 8 April 1949 p. 15, OCR). His sister Mollie Gelberg’s 2003 obituary remembers “the late Al Jacobs, the late Samuel Jacobs, the late Maury Jacobs, the late Rose Mankoff and the late Goldie Morton,” confirming the five predeceased siblings and that Maury used the surname Jacobs. A separate Detroit Jakubowicz family — Mendel Jakubowicz (d. 29 September 1947; wife Gitla, son David Jay, sister Mrs. Harry L. Zale; arrived 1938 via Danzig) — has no named parent, sibling or town in common and is not linked.')
p['facts'].append({'label': 'Co-operative Bakery', 'value': '9404 Oakland Ave., near Westminster, Detroit; grand opening Saturday 19 December 1936; “A. JAKUBOWITZ … spent the last 30 years in the baking business” (c. 1906 onward, matching “in this community 42 yrs.” on the 1948 death certificate) — Detroit Jewish Chronicle, 18 Dec 1936, p. 5 ad and p. 11 article (original page images read, X261)', 'confidence': 'high'})
p['facts'].append({'label': 'Unveiling / name form', 'value': '“Abraham Jacobs (Jakubowitz)”, monument unveiled 2 p.m. Sunday 10 April 1949 at Machpelah Cemetery, Rabbi L. (Leo) Goldman officiating (DJN 1 Apr 1949 p. 24; DJC 1 Apr 1949 p. 15 and 8 Apr 1949 p. 15, OCR, X264)', 'confidence': 'high'})
p['facts'].append({'label': 'Sibling confirmation', 'value': 'Sister Mollie Gelberg’s obituary (DJN 3 Jan 2003 p. 112) names “the late Al Jacobs, the late Samuel Jacobs, the late Maury Jacobs, the late Rose Mankoff and the late Goldie Morton” (X263); separate Mendel Jakubowicz family not linked (X265)', 'confidence': 'high'})
_add_sources(p, 'X261', 'X263', 'X264', 'X265')

# --- Rose Sarah Goldstein Jacobs (M_Rose): NUMIDENT SS-5
p = _P('M_Rose')
p['confidence'] = 'medium-high'
p['summary'] = ('Born Sura Rojza (Rose Sarah) Goldstein on 23 February 1912 at Częstochowa (JRI-Poland act 96; an SS-5 abstract gives 23 January 1912 — conflict '
                'kept), daughter of Israel Goldstein and Hannah Jakubowicz; married Harry B. Jacobs (1904–2001); mother of David, Norman, Howard, Hannah and Stuart; '
                'sister of Morris; died 20 April 2005 at Southfield, Michigan. Her federal NUMIDENT SS-5 record (SSN 364607642) names her “Rose Sarah Goldstein,” '
                'born 23 January 1912 at Częstochowa, father Israel Goldstein, mother Hannah Jakubowicz.')
p['notes'] = ('Find a Grave 10825619. S.S. Finland manifest (13 June 1921), line entry: Sura Goldstein (line 20, age 9, b. 1912). 26 Dec 2026: NARA AAD NUMIDENT SS-5 '
              'abstract (X256): SSN 364607642, Form 1, First name ROSE, middle S, last JACOBS, OTHER NAME ROSE SARAH GOLDSTEIN; DOB 01/23/1912; mother HANNAH '
              'JAKUBOWICZ; father ISRAEL GOLDSTEIN; birthplace CZENETOCHOWA, Poland; cycle date 1983-12-06. This is a federal abstract (not the SS-5 image) and '
              'the first U.S. federal record naming Hannah’s maiden name in the Polish form. Birth-date conflict kept: SS-5 23 January 1912 vs family/JRI 23 February '
              '1912 (Sura Rojza, act 96); day 23 agrees, month differs.')
p['story'] = [
    'Rose Sarah Goldstein — Sura Rojza in the Częstochowa birth index (1912, act 96, 23 February 1912) — was a child of Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz (Jacobs) of Częstochowa, and a sibling of Dr. David G. Morton and the other Goldstein children. She arrived with her mother and siblings on the S.S. Finland on 13 June 1921 (manifest line: Sura Goldstein, age 9).',
    'She married Harry B. Jacobs (1904–2001); their children were David, Norman, Howard, Hannah and Stuart; she died on 20 April 2005 at Southfield, Michigan (Find a Grave 10825619).',
    'Her Social Security application record, read in the NARA Access to Archival Databases NUMIDENT file (SSN 364607642; digital abstract, not the SS-5 image), gives “other name: ROSE SARAH GOLDSTEIN,” first name ROSE, middle S, last JACOBS, date of birth 01/23/1912, sex female, race white, mother’s first name HANNAH, mother’s last name JAKUBOWICZ, father’s first name ISRAEL, father’s last name GOLDSTEIN, place of birth city CZENETOCHOWA, Poland, cycle date 1983-12-06. This is the first U.S. federal record that spells Hannah’s maiden name in its Polish form, matching the 1901 Częstochowa marriage index (GOLDSZTEJN Izrajel × JAKUBOWICZ Chana) and the Hebrew gravestones. It names no sibling and so does not prove Hannah and Abraham were siblings. The SS-5 birth date of 23 January 1912 conflicts with the family and JRI-Poland date of 23 February 1912 (Sura Rojza, act 96); both are kept.'
]
p['facts'] = [
    {'label': 'Born', 'value': '23 February 1912 · Częstochowa, Poland (family and JRI-Poland Sura Rojza, act 96); NUMIDENT SS-5 gives 23 January 1912 — conflict kept, day 23 agrees, month differs', 'confidence': 'medium'},
    {'label': 'Died', 'value': '20 April 2005 · Southfield, Michigan', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Israel Goldstein and Hannah Jakubowicz — named in the NUMIDENT SS-5 and the 1901 Częstochowa marriage index', 'confidence': 'high'},
    {'label': 'Other name / SS-5', 'value': 'NUMIDENT SS-5 abstract (SSN 364607642): “Rose Sarah Goldstein”; b. 01/23/1912; birthplace Czenetochowa, Poland; mother Hannah Jakubowicz; father Israel Goldstein; cycle 1983-12-06 (NARA AAD; abstract, not the SS-5 image; X256)', 'confidence': 'high'},
]
_add_sources(p, 'X256')

# --- Carl Goldstein (M_CarlG): 1987 obituary
p = _P('M_CarlG')
p['summary'] = ('Kept the Goldstein name; born 1917 in Częstochowa, Poland; married Harriette Levy in 1941; died 14 April 1987, formerly of Detroit, then of '
                'Ft. Lauderdale, Florida; buried at Clover Hill Park Cemetery, Section 17 Lot 138 Space 3. His 1987 obituary names his children Stephen and '
                'Gretchen (Berk) and siblings Seymour Morton, Dr. David Morton, Morris Morton and Mrs. Harry (Rose) Jacobs.')
p['notes'] = ('Find a Grave 233656834. S.S. Finland manifest (13 June 1921), line entry: Kopel Goldstein (line 21, age 4, b. 1917). 26 Dec 2026: obituary '
              'DJN 24 Apr 1987 p. 102 (OCR, X262): died 14 Apr 1987, aged 70, former Detroiter of Ft. Lauderdale, Fla.; son Stephen of Grosse Pointe Park; '
              'daughter Gretchen Berk of San Francisco; brothers Seymour Morton, Dr. David Morton of Boca Raton, and Morris Morton of Cocoanut Creek; sister '
              'Mrs. Harry (Rose) Jacobs of Southfield; two grandchildren.')
p['story'] = [
    'Kept the Goldstein name; married Harriette Levy in 1941; buried at Clover Hill Park Cemetery, Section 17 Lot 138 Space 3. He was a child of Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz (Jacobs) of Częstochowa, and a sibling of Dr. David G. Morton.',
    'His obituary in the Detroit Jewish News of 24 April 1987, p. 102 (OCR, X262), reads: “CARL GOLDSTEIN, 70, former Detroiter of Ft. Lauderdale, Fla., died April 14 [1987]. He leaves a son, Stephen of Grosse Pointe Park; a daughter, Gretchen Berk of San Francisco, Calif.; three brothers, Seymour Morton, Dr. David Morton of Boca Raton, Fla., and Morris Morton of Cocoanut Creek, Fla.; a sister, Mrs. Harry (Rose) Jacobs of Southfield; and two grandchildren.” The notice confirms the siblings’ adult names and the Goldstein-to-Morton name changes.'
]
p['facts'].append({'label': 'Obituary (1987)', 'value': 'DJN 24 Apr 1987 p. 102: died 14 Apr 1987 aged 70, former Detroiter of Ft. Lauderdale, Fla.; son Stephen of Grosse Pointe Park; daughter Gretchen Berk of San Francisco; brothers Seymour Morton, Dr. David Morton (Boca Raton) and Morris Morton (Cocoanut Creek); sister Mrs. Harry (Rose) Jacobs of Southfield; two grandchildren (OCR, X262)', 'confidence': 'high'})
_add_sources(p, 'X262')

# --- Mollie Jacobs Gelberg (M_Mollie): 2003 obituary
p = _P('M_Mollie')
p['death'] = {'date': '2002-12-29', 'display': '29 December 2002', 'place': 'Michigan'}
p['deathPlace'] = 'Michigan'
p['summary'] = ('Sister of Goldie Jakubowitz Morton; child of Abraham Jakubowitz and Dora Zyslja Birencholc. Used the name Jacobs; married Eddy Gelberg. '
                'Died 29 December 2002; her 2003 obituary names her husband, daughters, sister Sarah Davis and the five late siblings Al, Samuel and Maury '
                'Jacobs, Rose Mankoff and Goldie Morton.')
p['notes'] = ('Find a Grave sibling list on Goldie Jakubowitz Morton memorial 229410052 and Abraham/Dora memorials. 26 Dec 2026: obituary DJN 3 Jan 2003 p. 112 '
              '(OCR, X263): Mollie Gelberg (d. 29 Dec 2002), survived by husband Eddy Gelberg; daughters Marie Berlin and Annette Topor; sister Sarah Davis '
              'of Southfield; “dear sister of the late Al Jacobs, the late Samuel Jacobs, the late Maury Jacobs, the late Rose Mankoff and the late Goldie '
              'Morton.” Confirms the five predeceased siblings and Maury’s Jacobs surname.')
p['story'] = [
    'One of the six children of Abraham Jakubowitz and Dora Zyslja Birencholc. She used the name Jacobs and married Eddy Gelberg. Her obituary in the Detroit Jewish News of 3 January 2003, p. 112 (OCR, X263), records that Mollie Gelberg died on 29 December 2002, survived by her husband Eddy Gelberg, daughters Marie Berlin and Annette Topor, and sister Sarah Davis of Southfield, and that she was “dear sister of the late Al Jacobs, the late Samuel Jacobs, the late Maury Jacobs, the late Rose Mankoff and the late Goldie Morton.” The notice confirms the five predeceased siblings of the Jakubowitz family and that Maury, son of Abraham and Dora, used the surname Jacobs.'
]
p['facts'] = [
    {'label': 'Born', 'value': '1914', 'confidence': 'medium'},
    {'label': 'Died', 'value': '29 December 2002 (DJN obituary 3 Jan 2003, p. 112, OCR; Find a Grave says 2002)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Abraham Jakubowitz and Dora Zyslja Birencholc', 'confidence': 'medium'},
    {'label': 'Siblings', 'value': 'Samuel (Al), Alfred, Maury and Rose (Mankoff) Jacobs, Sarah Davis, Goldie Morton — named in her 2003 obituary (X263)', 'confidence': 'medium-high'},
]
_add_sources(p, 'X263')

# ===========================================================================
# 5. Places updates
# ===========================================================================
p = _place('wolfville')
p['summary'] = ('Kings County home of Thomas Tyley Hancock and Maria Catherine Salsman and the probable birthplace of John A. Hancock, the Montana miner murdered in 1909. '
                'The 1871 census manuscript (household 53, Wolfville p. 15) now places John, age 12, in the widow Maria Hancock’s household — probable parents (B+).')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: the original 1871 census manuscript page was read (LAC item 39371177, District Kings 189, '
                'Sub-district Wolfville (d), page 15, household 53, lines 14–18, microfilm C-10541, image 4396322_00255): Maria Hancock, F, 52, widow, with Jane 24, '
                'Charles A. 20, Thomas T. 17 and John 12 (attending school), all born Nova Scotia and Church of England. The ages fit Sarah Jane (1847), Charles Albert '
                '(1850), Thomas Tyley (1854) and John (c. 1858–59); the married daughters Anna Maria and Martha and Sidney (in Australia) are absent. No record states '
                '“son of” and no baptism or birth registration has been found; parentage is probable (B+), not proved. The 1900 Soundex card (514 Eighth Ave., Helena, '
                'ED 25 sheet 1 line 25) gives John A. born Dec 1862, Massachusetts, Clara E. Feb 1876 Sweden, Sydney A. May 1899 Montana — the Soundex card image read, '
                'the 1900 manuscript page not viewed. Paulsen’s genealogy still omits John as a caution.')

p = _place('wingen')
p['summary'] = ('Alsace homeland of the Marsal/Marshall, Dentzel and Schantz families. Original Archives d’Alsace register images now verify François Charles Marsal’s '
                'birth (16 February 1811, acte no. 4) and his 22 September 1834 marriage to Françoise Schantz (acte no. 9); the 1841 births table lists Chrétien Marsal, '
                '9 June 1841 (act not located).')
p['history'] = ('The Marshall family came from Wingen in Alsace to Ohio and New York in the nineteenth century; earlier generations were Dentzel and Schantz and Kochert. '
                'On 26 December 2026 the original Archives d’Alsace register images were read: Wingen Naissances 1811, acte no. 4 (ark 2126594, view 3/10) records '
                'François Charles Marsal, born 16 February 1811 at 9 p.m., declared 17 February by his father Louis Marsal (cultivateur, 42), mother Madelaine née '
                'Kochert, witnesses Léonard Walther and Sébastien Kochert; Wingen Mariages 1834, acte no. 9 (ark 2126816, view 7/8) records the 22 September 1834 '
                'marriage of François Charles Marsal (23, born 16 February 1811; son of Louis Marsal, aubergiste, 63, and Madelaine Kochert) and Françoise Schantz '
                '(24, born 28 January 1810; daughter of Jean George Schantz, laboureur, and Marguerithe Dentzel), with witnesses Jean Marsal (brother of the groom), '
                'André Heichelbech, George Frey (cousin of the bride) and Léonard Walter. Wingen Naissances 1841 alphabetical table (ark 2126625, view 16/17) lists '
                '“Marsal Chrétien — 9 juin — no 10” (grade B; act page not located in the scans), confirming the 9 June 1841 date on Christian Marshall’s Waterloo '
                'headstone. François Charles’s death at Waterloo on 2 September 1887 and earlier generations (Jean Marsal & Marie Françoise Eyband; François Charles '
                'Kochert & Marie Madeleine Koehler; Léonard Schantz & Marguerite Breuner; Christian Dentzel & Françoise Éléonore Helbling) remain Geneanet derivative '
                '(C); the archives67 link on one Geneanet page resolves to Kriegsheim, not Wingen. Sources X200 (Geneanet), X248, X249, X250.')

p = _place('rochester')
p['summary'] = ('Birthplace of Henry B. Nunnold (1870), son of a German immigrant family from the Palatinate. The Hornbach Ortssippenbuch now identifies Henry’s '
                'parents (Johannes Nunold and Anna Maria Dietrich) and makes the other Rochester Nunnolds his first cousins (probable B+).')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: John Georg Blum’s Einwohner von Hornbach 1798–1875 (OCR, X247) identifies Henry Nunnold '
                '(1841–1896) as Johann Heinrich, born 8 August 1840 at Hornbach, son of Johannes Nunold (b. 1812, Schreiner) and Anna Maria Dietrich (b. 30 March 1813 '
                'Hanviller), married 10 March 1840. Anna Maria Nunnold (1813 – 18 Aug 1896) is Anna Maria Dietrich; the Merkel “John Nunnold & Anna Maria Dietrich” '
                'attribution is thus real and the earlier conflict is resolved. The other Rochester Nunnolds — Catherine Nunnold Kolb, Maria Nunnold Fuchs, Jacob, '
                'Peter and Heinrich (b. 1829) — are children of Johann Heinrich Nunold (b. 23 Oct 1799) and Anna Maria Bickel (b. 30 May 1802), married 16 Aug 1824 '
                'at Hornbach: Henry’s first cousins, not siblings. Earlier generations are added (Heinrich Nunold 1771–1846 & Barbara Koch 1773–1853; Johannes '
                'Balthasar Nunold, Schulmeister, & Elisabetha Katharina Kühn; Johann Dietrich & Magdalena Meyer; Georg Meyer & Magdalena Henrich; Johann Georg '
                'Bickel 1761–1835 & Anna Barbara Homberg 1763–1837). Grade B+ / probable (compiled OCR; original Hornbach registers not viewed). The Holy Sepulchre '
                'interment index 1871–1883 (X253) adds Joseph Nunold 1881 (infant), Peter 1875, Louis/Geo/Mary 1876 and Anna S. 1872. Henry B. Nunnold and Mary '
                'Catherine Marshall married at Rochester on 26 June 1900; their probable son Harold W. Nunnold was born 4 Nov 1902 and lived at 2424 Lawton, Toledo, '
                'in the 1950 phone book.')

p = _place('waterloo')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: the 1894 Reference business directory of Seneca County, N.Y. (OCR, X251) lists '
                '“Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln,” with children Anna F. (woolen weaver), '
                'George L. (b 1871, cooper), John (b 1877, laborer), Kate L. (mill operative) and Frederick G. (b 1865, meat market), and “Marshall Lewis, b 1854, '
                'w Mary, cooper, owns h Washington” (no relationship stated — lead C). Across the county at Seneca Falls, NUNNOLD BROTHERS (Louis E. and Jacob J. '
                'Nunnold of Rochester — Henry Nunnold’s first cousins) kept a ready-made clothing store at 113–115 Fall Street with clerk Edwin P. Mackin (b 1870) — '
                'a same-county social clue only (grade C), not proof of how Henry B. Nunnold and Mary C. Marshall met. Christian’s parents are now original-record '
                'verified through the Wingen 1811 and 1834 register images; his 1841 birth comes from the Wingen births table (act page not located).')

p = _place('seattle')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: Sidney Archobold Hancock’s 9 September 1918 WWI draft card (X237) places him at 2624 '
                'Western Ave., Seattle, with his mother Clarabell Steinbock at the same address; Harry Clark Steinbock’s 1917 WWI draft card puts him at 2624 Western '
                'Ave. too (truck driver, “Roxy Wet Wash Laundry,” 221 North Broadway), and his 1942 WWII draft card gives 1612–30th Ave. with Sidney at 107 NW 83rd '
                '(X242–X243); Harry died at Snohomish on 10 March 1949 and was removed to Acacia, Seattle (X244). The 1920 census index records Sidney as Harry’s '
                'stepson (X245). Mount View School District 120 school censuses 1921–1926 list Jack W. Lipscombe, child of Charles and Sarah, on R.F.D. 4 (X241), '
                'and city-directory index rows run for Sidney A. Hancock 1918–1960 and Charles Lipscombe 1911–1918 (X246).')

p = _place('montana')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: the 1900 census Soundex card H522, page n1231 (X239, image read) places John A. '
                'Hancock (head), 514 Eighth Ave., Helena, Lewis and Clarke County, E.D. 25, sheet 1, line 25 — born Dec 1862, age 37, Massachusetts; wife Clara E. '
                '(initial ambiguous) born Feb 1876, age 24, Sweden; son Sydney A. born May 1899, age 1, Montana. The 1900 manuscript page itself is still unviewed. '
                'The 1871 census manuscript puts John (12) in Maria Hancock’s Wolfville household; his Montana records say Boston/Massachusetts — conflict kept.')

p = _place('toledo')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: the August 1950 Toledo telephone directory (OCR, X252) lists “Boyer Paul J 3927 '
                'Drexel dr Kingwood-9727” — Paul and Mary C. Boyer’s address before 2266 Scottwood Avenue (1971) — and “Nunnold H 446 Crittenden” and “Nunnold Harold '
                'W 2424 Lawton Fairfax-9208.”')

p = _place('detroit')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: Goldie Morton’s obituary was found in the Detroit Jewish News, 11 June 1971, p. 51 '
                '(X257): died June 8 at 16215 Oxley, Southfield; husband Dr. David; son Dr. Carl of Fort Ord, Calif.; daughters Mrs. Alan (Marian) Shapiro of Cleveland '
                'and Hannah; three brothers, two sisters, two grandchildren. Marian Morton = Marian Shapiro of Cleveland, buried 1978 at Zion Memorial Park, Bedford '
                'Heights, Ohio (X258–X259). Goldstein’s Bakery, 10230 Dexter Blvd., TOWNSEND 8-4929, marked its first anniversary in December 1936 (opened c. Dec 1935; '
                'DJ Chronicle, 18 Dec 1936, p. 11, X260); A. Jakubowitz opened the Co-operative Bakery, 9404 Oakland Ave. near Westminster, on 19 Dec 1936 after “30 '
                'years in the baking business” (same issue pp. 5 and 11, X261). Rose S. Jacobs’s NUMIDENT SS-5 names mother Hannah Jakubowicz and father Israel Goldstein '
                '(X256). Further notices: Carl Goldstein obit 24 Apr 1987 p. 102 (X262), Mollie Gelberg obit 3 Jan 2003 p. 112 (X263), Abraham Jakubowitz unveiling '
                'April 1949 (X264). Separate Mendel Jakubowicz family not linked (X265); 1901 Częstochowa act 51, Brame and M. A. Jacobs remain unfound and the '
                'Workmen’s Circle vs Clover Hill burial conflict is unresolved (X266).')

p = _place('vincennes')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: the 1975 Mount Calvary “Book Five” OCR (X254) gives the Boyer block entry “Charles '
                'Co. C 143rd Ind Inf” with NO dates, confirming the unit and cemetery but not the death date (15 September 1887 rests on the Find a Grave biography '
                'alone). The same book’s Old Cathedral (St. Francis Xavier) burial transcriptions record the 8 August 1786 service for “the late Sr. Louis Boyer '
                'killed by the savages at Tere Haute on Wabash. He was a native of Montreal in Canada aged about 59y,” and “Marie Elizabeth Laderounte, wife of '
                'Francois [Boyer] 17 Dec 1808 – age about 30y” (Barbe Catherine Seguin), plus infant burials Marie (1793) and Charles (1803, the age reading probably 2y).')

p = _place('riseberga')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: the Swedish emigration index entry now reads in full — Clara Elise Ahnfeldt, '
                'departure 25 June 1887 from Kristianstad (Skåne), Barkåkra, arrival country Amerika (USA) (Ancestry 61085, record 600034, X240). Barkåkra is the '
                'parish given for her mother Anna Andersson in the birth record; the 25 June 1887 departure supersedes the earlier c. 1883 arrival inference. '
                'DDSS re-checks found no Ahnfeldt/Ahnfelt birth 1876–1905, marriage 1860–1910 or death 1876–1910 in Barkåkra/Riseberga and no marriage of an Anna '
                'Andersson of the right generation there 1876–1892; how Clara acquired “Ahnfeldt” remains unresolved. The 1900 Soundex gives Clara E. born February 1876, Sweden.')

p = _place('czestochowa')
p['history'] = (p.get('history', '') + ' Strategy pass of 26 December 2026: the NUMIDENT SS-5 abstract for Rose S. Jacobs (SSN 364607642; other name Rose '
                'Sarah Goldstein; X256) gives her birthplace as “CZENETOCHOWA, Poland,” born 23 January 1912 — against the family/JRI date 23 February 1912 (Sura '
                'Rojza, act 96), a conflict kept — and names her parents Israel Goldstein and Hannah Jakubowicz. The 1901 Częstochowa marriage act 51 and the '
                'children’s birth acts were still not viewed in this pass (Szukaj w Archiwach Imperva challenge; JRI-Poland account wall; JewishGen login wall; X266).')

# ===========================================================================
# 6. Events
# ===========================================================================
# update existing events
_set_event('e_sidney_birth',
           body='Sidney Archobold Hancock is born on 19 May 1899 in Montana to John A. Hancock and Clara Ahnfeldt (recorded as Clarabell Ahnsefeldt on his 1974 death certificate). The 1900 census Soundex card (H522, page n1231; X239) records the household at 514 Eighth Ave., Helena: John A. (b. Dec 1862, Massachusetts), Clara E. (b. Feb 1876, Sweden) and Sydney A. (b. May 1899, Montana). His 9 September 1918 WWI draft card names him “Sidney Archobold Hancock” (X237). He later moves to Seattle and becomes a painter.')
_set_event('e_clara_birth',
           body='Riksarkivet’s DDSS birth register records Clara Elise, born out of wedlock on 17 February 1876 in Riseberga parish, Kristianstads län, to Anna Andersson, a maid aged 40 from Barkåkra. No father is named. The Swedish emigration index (X240) now records a Clara Elise Ahnfeldt departing Barkåkra on 25 June 1887 for Amerika, and the 1900 Soundex card gives Clara E. Hancock born February 1876 in Sweden (X239). The date, forenames, mother’s name and county make this probably Clara B. Ahnfeldt, later Clara B. Steinbock, but no Swedish record ties the child to Carl Ahnfeldt; how she acquired “Ahnfeldt” remains open.',
           sourceIds=['X53', 'X52', 'X47', 'X240', 'X239'])
_set_event('e_john_wolfville_1871',
           body='The original 1871 census manuscript page was downloaded from Library and Archives Canada and read (District Kings 189, Sub-district Wolfville (d), page 15, lines 14–18, household 53, microfilm C-10541, image 4396322_00255; LAC item 39371177; X238): Hancock Maria, F, 52, widow, Church of England, born N.S.; Jane, F, 24; Charles A., M, 20; Thomas T., M, 17; John, M, 12, attending school — all born N.S., Church of England. The ages fit the known children of Thomas Tyley Hancock (1799–1869) and Maria Catherine Salsman (1818–1894): Sarah Jane (b. 1847), Charles Albert (b. 25 July 1850), Thomas Tyley (b. 23 February 1854) and John (b. c. 1858–59); the married daughters Anna Maria and Martha are absent, as is Sidney (in Australia). No single record states “son of”, so parentage is probable (strongly supported, B+), not proved. Age 12 implies birth 1858–59, agreeing with the 1909 “51 years of age” and Find a Grave’s 1858 but not the headstone’s 14 December 1860 or the 1900 census December 1862. No Nova Scotia baptism has been found; Paulsen’s genealogy omits John as a caution.',
           sourceIds=['X46', 'X189', 'X238'],
           image='assets/docs/hancock_1871_census_wolfville_p15.jpg',
           confidence='medium-high', confidenceLevel='medium-high')
_set_event('e_marshall_mackin',
           body='Christian Marshall, a cooper born at Wingen, Alsace, on 9 June 1841 and son of François Charles Marsal and Françoise Schantz (parents verified in the original Wingen 1834 marriage act; his own birth from the 1841 Wingen births table, act page not located), and Catherine Mackin, an Irish immigrant, raise their family at Waterloo, Seneca County, New York. Their daughter Mary Catherine Marshall is born in 1873. The headstone they share at Saint Mary’s Cemetery, Waterloo (image viewed), reads “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914,” settling Christian’s death on 16 November 1899 at Waterloo. Catherine’s 1914 obituary names her daughter Mrs. Henry Nunnold of Detroit. The 1894 Reference business directory of Seneca County lists “Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln,” with children Anna F., George L., John, Kate L. and Frederick G.; at Seneca Falls, Nunnold Bros (Louis E. and Jacob J. Nunnold of Rochester — Henry Nunnold’s first cousins) kept a clothing store at 113–115 Fall Street beside clerk Edwin P. Mackin (context clue only, grade C).',
           sourceIds=['S11', 'S59', 'S61', 'S62', 'X190', 'X191', 'X192', 'X200', 'X248', 'X249', 'X251'])
_set_event('e_goldie_morton_death',
           title='Goldie Jakubowitz Morton dies in Southfield — obituary found in the Detroit Jewish News, 11 June 1971, p. 51',
           body='Goldie Jakubowitz Morton, born in Toronto on 9 March 1910 (1940 and 1950 censuses say Michigan) and wife of Dr. David G. Morton, dies in Southfield, Michigan, on 8 June 1971, aged 61. She is buried at Clover Hill Park Cemetery, Birmingham, under “Beloved wife and mother.” Her obituary, located on 26 December 2026 in the Detroit Jewish News of 11 June 1971, p. 51 (original page image read; X257), reads: “GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren.” It corrects the earlier negative search, locates Dr. Carl at Fort Ord in June 1971 and identifies Marian as Mrs. Alan Shapiro of Cleveland.',
           personIds=['M_Goldie', 'M_David', 'I004', 'M_Marian', 'M_Hannah'],
           sourceIds=['X32', 'X257'],
           image='assets/docs/djn_1971-06-11_p51_goldie_morton_obit.jpg')
_set_event('e_marian_death',
           title='Marian Morton Shapiro dies in Cleveland and is buried at Zion Memorial Park, Ohio',
           body='Marian Morton, Carl Morton’s sister, married Alan Shapiro and lived in Cleveland, Ohio — named in her mother’s 11 June 1971 obituary as “Mrs. Alan (Marian) Shapiro of Cleveland.” Find a Grave 274319863 records “Marian Shapiro,” 1939–1978, at Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio; the headstone photograph reads “Beloved Wife & Mother / Marian Shapiro / 1939 [Star of David] 1978.” An SSDI-derived AncientFaces entry gives 18 November 1939 – July 1978 (age 38), compiled only. The identification is probable (strong); she died of breast cancer in 1978, as her brother Carl’s 2026 obituary records.',
           placeId='', personIds=['M_Marian', 'M_Goldie', 'M_David'],
           sourceIds=['X18', 'X257', 'X258', 'X259'],
           image='assets/docs/fg_274319863_marian_shapiro_headstone.jpg',
           confidence='medium-high', confidenceLevel='medium-high')
_set_event('e_charles_boyer_death',
           body='Charles Boyer, born at Vincennes on 30 October 1831 and a Civil War veteran of Company C, 143rd Indiana Infantry, is said to have died at Vincennes, Knox County, Indiana, on 15 September 1887 and is buried at Mount Calvary Cemetery under a government stone reading “Charles Boyer / Co. C. / 143rd Ind. Inf.” (no dates). The 1975 Mount Calvary “Book Five” OCR (X254) lists “Charles Co. C 143rd Ind Inf” with NO dates — confirming the unit and cemetery but not the death date, which rests on the Find a Grave biography alone; no civil death record or church burial register has been viewed.',
           sourceIds=['X197', 'X198', 'S06', 'X254'])
_set_event('e_florence_bacon_marriage',
           body='Florence Lipscombe, eldest daughter of Charles and Sarah Lipscombe, marries S. E. Bacon on 17 February 1917 at Orchard, Kitsap County, Washington (Certificate No. 1308). Both give King County as their residence; the certificate is signed by both and filed on 23 March 1917; officiant J. H. Byrne, Justice of the Peace. The groom’s initials only are given; the original certificate image was re-read on 26 December 2026.',
           image='assets/docs/florence_lipscombe_bacon_marriage_1917.jpg')
_set_event('e_jack_lipscombe_birth',
           body='Jack Wilfred Lipscombe is born in Seattle on 3 July 1914 to Charles Bromes Lipscombe and Sarah Ann Burgess, the younger brother of Florence, Winifred and Violet. The 1920 census lists him as their son aged about five; five Mount View School District 120 school census records (1921, 1922, 1923, 1925, 1926; X241) name him as child of Charles and Sarah on R.F.D. 4, with DOB July 3 1914 in 1923/1925/1926 (small slips in 1921/1922; the 1923 record is indexed “Charles” but is the same child). His published obituary and Find a Grave memorial 91538809 name his parents (Charles Bromer and Sarah Ann Burgess Lipscombe), his marriage to Betty Jo Howard on 29 July 1946, his service as an Army Air Forces glider pilot and instructor, his career with Boeing and Texaco from 1953, and his death on 8 February 2008 at Austin, Texas.',
           sourceIds=['X186', 'X187', 'X241'])
_set_event('e_goldstein_czestochowa_marriage_1901',
           body='JRI-Poland’s index of Częstochowa registers (1826–1914) records the marriage in 1901, act 51, of GOLDSZTEJN Izrajel and JAKUBOWICZ Chana — locating the marriage at Częstochowa and confirming Hannah’s maiden name (index rows only; the act image was not viewed and no parents are shown in the index). A federal NUMIDENT SS-5 abstract for their daughter Rose S. Jacobs (SSN 364607642; X256) now corroborates Hannah’s maiden name in its Polish form, HANNAH JAKUBOWICZ, naming father Israel Goldstein; it names no sibling. The same JRI index has birth rows for their children: Jonas (1902, act 111), Abram Icyk (1905, act 245), Szyia (1906, act 35), Mordka Dawid (1907, act 587), Chaim (1910, act 166) and Sura Rojza (1912, act 96). The 1901 marriage act 51 and the children’s birth acts remain unviewed (Szukaj w Archiwach Imperva challenge; JRI-Poland account wall; X266).',
           sourceIds=['X207', 'X33', 'X86', 'X256', 'X266'])

# new events
_new_events = [
    {'id': 'e_sidney_wwi_draft_1918', 'year': 1918, 'date': '9 September 1918',
     'title': 'Sidney Archobold Hancock registers for the World War I draft in Seattle',
     'body': 'Sidney Archobold Hancock registered for the World War I draft on 9 September 1918 at Local Board for Division No. 5, City of Seattle, 627 Lumber Exchange Building (original card image read, X237). The card reads: name Sidney Archobold Hancock (cursive also readable Archibold; indexed Archobold); permanent home address 2624 Western, Seattle, Wash.; age 19; born May 19 1899; white; native born; occupation Instructor, Quarter Master; employer “Capt. Paine” (reading uncertain); place of employment West Seattle, Seattle, Wash.; nearest relative Mrs Clarabell Steinbock, 2624 Western, Seattle, Wash.; medium height, medium build, gray/hazel eyes, light-brown hair; registrar Freddie O’Connor. It is the primary record of his middle name and places him in his mother and stepfather’s household in September 1918.',
     'placeId': 'seattle', 'personIds': ['H_Sidney', 'H_Clarabell', 'H_HarrySteinbock'], 'sourceIds': ['X237'],
     'line': 'hancock', 'image': 'assets/docs/sidney_wwi_draft_1918.jpg', 'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_hancock_1871_census', 'year': 1871, 'date': '1871',
     'title': 'John Hancock, age 12, in the widow Maria Hancock’s household — 1871 census manuscript, Wolfville',
     'body': 'Library and Archives Canada’s 1871 census manuscript for Kings County, Nova Scotia, District Kings (189), Sub-district Wolfville (d), page 15, household 53, lines 14–18 (microfilm C-10541, image 4396322_00255; LAC item 39371177; original image read, X238), records: Hancock Maria, F, 52, widow (“W”); Jane, F, 24; Charles A., M, 20; Thomas T., M, 17; John, M, 12, attending school — all born N.S., Church of England. The ages fit Sarah Jane (b. 1847), Charles Albert (b. 1850), Thomas Tyley (b. 1854) and John (b. c. 1858–59), children of Thomas Tyley Hancock and Maria Catherine Salsman. No record states “son of” and no baptism has been found, so the parentage is probable (B+), not proved; John’s age 12 implies birth 1858–59.',
     'placeId': 'wolfville', 'personIds': ['H_John', 'H_ThomasTyley', 'H_MariaSalsman', 'H_CharlesAlbert'],
     'sourceIds': ['X238'], 'line': 'hancock', 'image': 'assets/docs/hancock_1871_census_wolfville_p15.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_hancock_1900_soundex', 'year': 1900, 'date': '1900',
     'title': '1900 census Soundex card: John A. Hancock, 514 Eighth Ave., Helena; Clara b. Feb 1876 Sweden; Sydney A. b. May 1899 Montana',
     'body': 'The NARA 1900 census Soundex card for Montana (Internet Archive soundex1900mt016, page n1231; original image read, X239) records H522 Hancock, John A. (Head of Family), Vol. 6, E.D. 25, Sheet 1, Line 25: white, December 1862, age 37, born Massachusetts; county Lewis + Clarke; city Helena; street Eight Ave.; house no. 514. Other members: Hancock, Clara E. (initial ambiguous; indexed Clara C.), wife (W), February 1876, age 24, Sweden, citizenship “NR”; Hancock, Sydney A., son (S), May 1899, age 1, Montana. The census manuscript page itself was not viewed.',
     'placeId': 'montana', 'personIds': ['H_John', 'H_Clarabell', 'H_Sidney'], 'sourceIds': ['X239'],
     'line': 'hancock', 'image': 'assets/docs/hancock_1900_soundex_n1231.jpg', 'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_clara_emigration_1887', 'year': 1887, 'date': '25 June 1887',
     'title': 'Clara Elise Ahnfeldt departs Barkåkra for America',
     'body': 'The Swedish emigration index (Ancestry, Sweden, Emigrants Registered in Church Books, 1783–1991, collection 61085, record 600034, index only; X240) lists Clara Elise Ahnfeldt, departure date 25 June 1887, departure place Kristianstad (Skåne), Barkåkra, arrival country Amerika (USA). Barkåkra is the parish given for her mother Anna Andersson in the 1876 Riseberga birth record. This is the first record after 1876 tying the Riseberga child to the name Ahnfeldt; it supersedes the earlier c. 1883 arrival inference (from the 1930 death certificate’s 47 years in the U.S.) — she was 11. DDSS re-checks found no Ahnfeldt birth, marriage or death in Barkåkra/Riseberga and no marriage of an Anna Andersson of the right generation there; how Clara acquired “Ahnfeldt” remains unresolved.',
     'placeId': 'riseberga', 'personIds': ['H_Clarabell'], 'sourceIds': ['X240'],
     'line': 'hancock', 'image': '', 'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_school_census_jack_1921_1926', 'year': 1921, 'date': '1921–1926',
     'title': 'Mount View School District 120 censuses record Jack W. Lipscombe, child of Charles and Sarah, on R.F.D. 4',
     'body': 'Five Washington State Archives school census blanks for Mount View School District No. 120 (King County; original PDFs read, X241) record the Lipscombe household: 1921 — parent/guardian Charles Lipscombe, child Jack W. Lipscombe, DOB July 4 1914, boy, address R.F.D. 4; 1922 — parent Lipscombe Sarah A., child Jack W., DOB July 3 1913 as written, male, R.F.D. 4, signature Charles Lipscombe; 1923 — parents Lipscombe Chas/Sarah, child written “Charles”, DOB July 3 1914, male, signature Chas. Lipscombe (indexed as Charles; same child); 1925 — parent Lipscombe Sarah, child Jack W., DOB July 3 1914, male, signature Mrs Sarah Lipscombe; 1926 — parents Lipscombe Chas/Sarah, child Jack, DOB July 3 1914, 38 weeks, address R.F.D. No 4, signature Mrs C./S. Lipscombe. The 1921–22 slips are minor enumerator errors against 3 July 1914.',
     'placeId': 'seattle', 'personIds': ['H_Jack', 'H_Charles', 'H_Sarah'], 'sourceIds': ['X241'],
     'line': 'hancock', 'image': 'assets/docs/school_census_jack_lipscombe_mountview_1921_1926.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_harry_steinbock_draft_1917', 'year': 1917, 'date': '12 September 1917',
     'title': 'Harry Clark Steinbock registers for the WWI draft at 2624 Western Ave., Seattle',
     'body': 'Harry Clark Steinbock’s WWI draft registration card (Ancestry collection 6482, record 27711806, original preview image read, X242) records Harry Clark Steinbock, 2624 Western Ave., Seattle, age about 36 (born 30 March 1881), native born, truck driver for “Roxy Wet Wash Laundry” (reading uncertain) at 221 North Broadway, Seattle; nearest relative Mrs Clarabelle Steinbock, 2624 Western Ave.; registered 12 September 1917. With Sidney’s September 1918 card this fixes the blended household at 2624 Western Ave. in 1917–18.',
     'placeId': 'seattle', 'personIds': ['H_HarrySteinbock', 'H_Clarabell'], 'sourceIds': ['X242'],
     'line': 'hancock', 'image': 'assets/docs/harry_steinbock_wwi_wwii_drafts.jpg', 'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_harry_steinbock_draft_1942', 'year': 1942, 'date': '1942',
     'title': 'Harry Clark Steinbock’s 1942 WWII draft card names stepson S. A. Hancock at 107 NW 83rd',
     'body': 'Harry Clark Steinbock’s WWII “Old Man’s Draft” card (Ancestry collection 1002, record 10670746, original preview image read, X243) records residence 1612–30th Ave, Seattle; age 61; born Woodbury, New Jersey, 30 March 1881; person who will always know his address: S. A. Hancock, 107–NW 83rd, Seattle; employer Goodwill Industries, Seattle. The card documents Sidney at 107 NW 83rd by 1942 (same address as the 1950 census and his 1974 death certificate) and shows the stepfather naming his stepson as contact.',
     'placeId': 'seattle', 'personIds': ['H_HarrySteinbock', 'H_Sidney'], 'sourceIds': ['X243'],
     'line': 'hancock', 'image': 'assets/docs/harry_steinbock_wwi_wwii_drafts.jpg', 'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_harry_steinbock_death_1949', 'year': 1949, 'date': '10 March 1949',
     'title': 'Harry Clark Steinbock dies at Snohomish; wife Frances B. Steinbock; mother Martha Rantz conflict',
     'body': 'Washington Certificate of Death State File 5400 (WA State Archives Digital Archives record 05BEE39EEB0F11620585B8A1EC9E3203, original image read, X244): Harry Clark Steinbock died 10 March 1949 at Snohomish, Snohomish County, Rural Route 3; married; age 67; born 30 March 1881, Woodbury, New Jersey; labourer; father Fredrick Steinbock; mother’s maiden name Martha Rantz; informant Mrs Frances B. Steinbock; removal 14 March 1949 to Acacia, Seattle. Frances B. was a later wife after Clara’s 1930 death; the mother’s name Martha Rantz conflicts with Margaret/Marguerite Kutz on his 1909 and 1918 marriage records — conflict kept unresolved (D).',
     'placeId': '', 'personIds': ['H_HarrySteinbock'], 'sourceIds': ['X244'],
     'line': 'hancock', 'image': 'assets/docs/harry_steinbock_death_certificate_1949.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_marsal_birth_1811', 'year': 1811, 'date': '16 February 1811',
     'title': 'François Charles Marsal is born at Wingen — birth acte no. 4, original register image read',
     'body': 'Wingen Naissances 1811, acte no. 4 (Archives d’Alsace ark 2126594, view 3 of 10, original image read, X248): declaration made at the maison commune of Wingen on 17 February 1811 at nine in the morning of a male child born on 16 February at nine in the evening, named François Charles; declarant Louis Marsal, aged 42, cultivateur, living at Wingen; mother Madelaine née Kochert; born at the declarant’s house; witnesses Léonard Walther, cultivateur aged 36, and Sébastien Kochert, cultivateur aged 37; signatures include Louis Marsal and Sébastien Kochert. This is the original-record verification of François Charles’s birth and parents and moves the Marsal/Kochert generation from Geneanet derivative to documented (grade A).',
     'placeId': 'wingen', 'personIds': ['I027', 'I_MarsalLouis', 'I_MarsalMarieMadeleineKochert'], 'sourceIds': ['X248'],
     'line': 'boyer', 'image': 'assets/docs/ad67_wingen_1811_naissance_marsal_acte4.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_marsal_schantz_marriage_1834', 'year': 1834, 'date': '22 September 1834',
     'title': 'François Charles Marsal marries Françoise Schantz at Wingen — marriage acte no. 9, original image read',
     'body': 'Wingen Mariages 1834, acte no. 9 (Archives d’Alsace ark 2126816, view 7 of 8, original image read, X249), 22 September 1834: François Charles Marsal, garçon majeur aged 23, born at Wingen on 16 February 1811, laboureur, legitimate son of Louis Marsal, aubergiste, present and consenting, aged 63, and Madelaine Kochert, present and consenting; and Françoise Schantz, fille majeure aged 24, born at Wingen on 28 January 1810, legitimate daughter of Jean George Schantz, laboureur, and Marguerithe Dentzel, present and consenting. Witnesses: Jean Marsal, aged 25, tonnelier, brother of the groom; André Heichelbech, aged 31, laboureur; George Frey, aged 52, laboureur, cousin of the bride; Léonard Walter, aged 33, maréchal-ferrant. The register table (view 2) lists “Marsal François Charles × Schantz Françoise — 22 Septembre — no 9.” This verifies both spouses’ parents, the bride’s birth date and the witnesses (grade A).',
     'placeId': 'wingen', 'personIds': ['I027', 'I028', 'I_MarsalLouis', 'I_MarsalMarieMadeleineKochert', 'I032', 'I033'],
     'sourceIds': ['X249'], 'line': 'boyer', 'image': 'assets/docs/ad67_wingen_1834_mariage_marsal_schantz_acte9.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_chretien_marsal_1841_table', 'year': 1841, 'date': '9 June 1841',
     'title': 'Wingen 1841 births table lists “Marsal Chrétien, 9 juin, no 10” — act page not located',
     'body': 'The alphabetical table of the Wingen Naissances 1841 register (Archives d’Alsace ark 2126625, view 16 of 17, original table image read, X250) lists “Marsal | Chrétien | 9 | Juin | 9 | 10” — Chrétien (Christian) Marsal, born 9 June 1841, act no. 10. The act page itself was not found in the 17 scanned views (act no. 10 is Madeleine Sontag, born 8 April 1841; act 17 is Noël Walther, 9 June 1841), and the parallel Wingen-sur-Moder 1841 register (ark 2127144) is a different fragment with no Marsal. Grade B; the date confirms the 9 June 1841 birth on Christian Marshall’s Waterloo headstone.',
     'placeId': 'wingen', 'personIds': ['I018', 'I027', 'I028'], 'sourceIds': ['X250'],
     'line': 'boyer', 'image': 'assets/docs/ad67_wingen_1841_naissances_table_marsal_row.jpg',
     'confidence': 'medium', 'confidenceLevel': 'medium'},
    {'id': 'e_nunnold_parents_marriage_1840', 'year': 1840, 'date': '10 March 1840',
     'title': 'Johannes Nunold marries Anna Maria Dietrich at Hornbach — and their son Johann Heinrich is born 8 August 1840',
     'body': 'John Georg Blum’s Einwohner von Hornbach 1798–1875 (OCR p. 265; compiled source, page images not viewed, X247): “NUNOLD Johannes, Schreiner zu Hornbach, *1812 in Hornbach, Sohn von Heinrich NUNOLD und Barbara KOCH von Hombach; oo 10 Mär 1840 in Hornbach DIETRICH Anna Maria, *30 Mär 1813 in Hanviller, Tochter von Johann DIETRICH und Magdalena MEYER von Hanviller; Johann Heinrich *8 Aug 1840 in Hombach.” This identifies the parents of Henry Nunnold (1841–1896) of Rochester — grade B+ / probable (converging with the Find a Grave grave of Anna Maria Nunnold 1813–1896 and the Merkel attribution), not an original register; their son’s U.S. records round the 1840 birth year to 1841.',
     'placeId': '', 'personIds': ['I016', 'I_NunoldJohannes', 'I026', 'I_NunoldHeinrich1771', 'I_NunoldBarbaraKoch'],
     'sourceIds': ['X247', 'X193', 'X194'], 'line': 'boyer', 'image': 'assets/docs/hornbach_blum_nunold_ocr_plate.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_nunnold_cousins_1824', 'year': 1824, 'date': '16 August 1824',
     'title': 'Johann Heinrich Nunold (b. 1799) marries Anna Maria Bickel at Hornbach — parents of Henry’s Rochester first cousins',
     'body': 'Blum’s Einwohner von Hornbach (OCR p. 264; X247): “NUNOLD Johann Heinrich, Leinenweber zu Hornbach, *23 Okt 1799 in Hornbach, Sohn von Heinrich NUNOLD und Anna Maria STREMPEL von Hornbach; oo 16 Aug 1824 in Hornbach BICKEL Anna Maria, *30 Mai 1802 in Hornbach, Tochter von Johann Georg BICKEL und Anna Barbara HOMBERG von Hornbach.” Their children listed in the book are Anna Maria Catharina (1824 = Catherine Nunnold Kolb), Maria Dorothea (1827 = Maria Nunnold Fuchs), Heinrich (1829), Charlotta (1832–1837), Jacob (1834), Nicolaus (1837–1843), Dorothea (1839), Elisabetha (1841), Peter (1843), Louisa (1846–1847) and Daniel (1848–1851). They are Henry Nunnold’s first cousins, not siblings; Anna Maria Bickel, not Anna Maria Dietrich, was their mother. Compiled source, grade B+.',
     'placeId': '', 'personIds': ['I_NunnoldJohannHeinrich1799', 'I_NunnoldAnnaMariaBickel', 'I_CatherineNunnoldKolb', 'I_JacobNunnold', 'I_MariaNunnoldFuchs', 'I_PeterNunnold', 'I_NunnoldHeinrich1829'],
     'sourceIds': ['X247', 'X194'], 'line': 'boyer', 'image': 'assets/docs/hornbach_blum_nunold_ocr_plate.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_seneca_directory_1894', 'year': 1894, 'date': '1894–1895',
     'title': '1894 Seneca County directory: Christian Marshall and children at Waterloo; Nunnold Bros and clerk Edwin P. Mackin at Seneca Falls',
     'body': 'The Reference business directory of Seneca County, N.Y., 1894–’95 (Internet Archive cu31924096448950, OCR text, X251) lists at Waterloo: “Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln”; children Anna F. (woolen weaver, dau of Christian), George L. (b 1871, cooper, son of Christian), John (b 1877, laborer, son of Christian), Kate L. (mill operative, home with her father Christian), Frederick G. (b 1865, w Margaret J., meat market); also “Marshall Lewis, b 1854, w Mary, cooper, owns h Washington” (relationship not stated — lead C) and “Mackin John, b 1844, w Margaret, flagman N.Y.C.R.R.” At Seneca Falls: “NUNNOLD BROTHERS (Louis E., and Jacob J. of Rochester), ready made clothing, gents’ furnishing goods, hats and caps, 113 and 115 Fall”; “NUNNOLD LOUIS E., b 1861 in Rochester, N.Y. (Nunnold Bros.), bds Stanton house”; “Mackin Edwin P., b 1870, clerk in Nunnold Bros’ store, bds Spring cor Green.” Louis E. and Jacob J. Nunnold were sons of Jacob Nunnold (1834–1888), Henry Nunnold’s first cousin. The store and the Mackin clerk give a plausible same-county social bridge to the Waterloo Mackins before Henry B. Nunnold married Mary C. Marshall in 1900 — a clue (grade C), not proof. Mary Catherine Marshall (b. 1873) is not listed in the household.',
     'placeId': 'waterloo', 'personIds': ['I018', 'I019', 'I011', 'I_JacobNunnold'], 'sourceIds': ['X251'],
     'line': 'boyer', 'image': 'assets/docs/seneca_county_directory_1894_extract_plate.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_toledo_phone_1950', 'year': 1950, 'date': 'August 1950',
     'title': 'August 1950 Toledo telephone directory: Paul J. Boyer at 3927 Drexel Dr; Nunnold at 2424 Lawton and 446 Crittenden',
     'body': 'The Toledo and vicinity telephone directory for August 1950 (Internet Archive toledovicinityte00ohio, OCR text, X252) lists “Boyer Paul J 3927 Drexel dr Kingwood-9727” — Paul and Mary C. Boyer’s address before 2266 Scottwood Avenue (1971) — and “Nunnold H 446 Crittenden Emerson-5-6761” and “Nunnold Harold W 2424 Lawton Fairfax-9208.” No occupation is given. Printed-directory OCR, grade B.',
     'placeId': 'toledo', 'personIds': ['I006', 'I007', 'I_HaroldNunnold'], 'sourceIds': ['X252'],
     'line': 'boyer', 'image': 'assets/docs/toledo_phone_directory_1950_extract_plate.jpg',
     'confidence': 'medium', 'confidenceLevel': 'medium'},
    {'id': 'e_goldsteins_bakery_1936', 'year': 1936, 'date': '18 December 1936',
     'title': 'Goldstein’s Bakery at 10230 Dexter Blvd. celebrates its first anniversary — opened c. December 1935',
     'body': 'The Detroit Jewish Chronicle of 18 December 1936, p. 11 (original page image read, X260), carries the article “Goldstein’s Bakery on Dexter Celebrates First Anniversary” — “This week marks the first anniversary of Goldstein’s Bakery located at 10230 Dexter Blvd.” — and a boxed advertisement “GOLDSTEIN’S BAKERY — Best Baked Goods in Town — 10230 DEXTER BLVD. — TOWNSEND 8-4929.” The shop therefore opened about December 1935; ads for Goldstein’s Bakery at 10230 Dexter continue in the Detroit Jewish News in 1944–1955. The 1936 article names the bakery, not the proprietor; attribution to Israel Goldstein rests on his 1943 Detroit Jewish News obituary calling him owner of Goldstein’s Bakery on Dexter Blvd.',
     'placeId': 'detroit', 'personIds': ['M_Israel', 'M_HannahG'], 'sourceIds': ['X260'],
     'line': 'morton', 'image': 'assets/docs/djc_1936-12-18_p11_goldsteins_bakery_anniversary_ad.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_jakubowitz_bakery_1936', 'year': 1936, 'date': '19 December 1936',
     'title': 'A. Jakubowitz opens the Co-operative Bakery, 9404 Oakland Ave. near Westminster — “30 years in the baking business”',
     'body': 'The Detroit Jewish Chronicle of 18 December 1936, p. 5 (display ad) and p. 11 (article “A. Jakubowitz Opens New Bakery”; original page images read, X261), announces: “A. Jakubowitz who is opening a new bakery on Oakland Ave. near Westminster. The grand opening takes place this Saturday, Dec. 19. It will be known as the Co-operative Bakery. Mr. Jakubowitz is a veteran in local baking circles, having spent the last 30 years in the baking business…” The ad gives the address 9404 Oakland Ave., near Westminster. “30 years” in December 1936 points to about 1906, matching his 1948 death certificate “in this community 42 yrs.” (c. 1906). In the same issue Israel Goldstein’s bakery at 10230 Dexter marked its first anniversary — both men were Detroit bakers in December 1936, a community and occupational tie, not proof of siblinghood.',
     'placeId': 'detroit', 'personIds': ['M_Abraham', 'M_Dora', 'M_Goldie'], 'sourceIds': ['X261'],
     'line': 'morton', 'image': 'assets/docs/djc_1936-12-18_p5_p11_jakubowitz_cooperative_bakery.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
]
_existing_event_ids = {e['id'] for e in events}
for ev in _new_events:
    if ev['id'] not in _existing_event_ids:
        ev.setdefault('line', 'morton')
        events.append(ev)

# ===========================================================================
# 7. Artifacts (18 new)
# ===========================================================================
_existing_artifact_ids = {a['id'] for a in artifacts}
_new_artifacts = [
    {'id': 'a_sidney_wwi_draft_1918', 'title': 'WWI Draft Registration Card — Sidney Archobold Hancock, 9 September 1918, Local Board Division No. 5, Seattle; 2624 Western Ave.; nearest relative Mrs Clarabell Steinbock',
     'date': '9 September 1918; image read 26 December 2026', 'place': 'Seattle, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/sidney_wwi_draft_1918.jpg', 'thumb': 'assets/thumbs/sidney_wwi_draft_1918.jpg',
     'personIds': ['H_Sidney', 'H_Clarabell', 'H_HarrySteinbock'], 'sourceId': 'X237',
     'transcription': 'Name: Sidney Archobold Hancock (cursive middle name read Archobold/Archibold; indexed Archobold). Permanent home address: 2624 Western, Seattle, Wash. Age 19; date of birth May 19 1899; white; native born. Present occupation: Instructor, Quarter Master; employer: Capt. Paine (reading uncertain); place of employment: West Seattle, Seattle, Wash. Nearest relative: Mrs Clarabell Steinbock, 2624 Western, Seattle, Wash. Description: medium height, medium build, gray/hazel eyes, light-brown hair. Registrar: Freddie O’Connor, Sept 9, 1918.',
     'translation': '', 'language': 'English (printed form with handwritten entries)',
     'context': 'Ancestry public preview image (collection 6482, record 27103052, image 005245800_04060), read directly. The crop stacks the upper and lower left halves of the card. This is the primary record of Sidney’s middle name, spells it Archobold rather than Archibald, and places him in his mother and stepfather’s 2624 Western Ave. household in September 1918.',
     'credit': 'NARA / Ancestry, U.S., World War I Draft Registration Cards, 1917–1918; evidence in research/hancock2/strat_dec26_hancock_evidence/.', 'featured': True},
    {'id': 'a_hancock_1871_census', 'title': '1871 Census of Canada manuscript — Maria Hancock household, Wolfville, Kings County, NS, page 15, household 53, lines 14–18: Maria 52 (widow), Jane 24, Charles A. 20, Thomas T. 17, John 12',
     'date': '1871; original image read 26 December 2026', 'place': 'Wolfville, Kings County, Nova Scotia', 'kind': 'record',
     'image': 'assets/docs/hancock_1871_census_wolfville_p15.jpg', 'thumb': 'assets/thumbs/hancock_1871_census_wolfville_p15.jpg',
     'personIds': ['H_John', 'H_ThomasTyley', 'H_MariaSalsman', 'H_CharlesAlbert'], 'sourceId': 'X238',
     'transcription': 'Household 53, page 15: Hancock Maria, F, 52, widow (“W”), born N.S., Church of England; Hancock Jane, F, 24; Hancock Charles A., M, 20; Hancock Thomas T., M, 17; Hancock John, M, 12, attending school — all born N.S., Church of England. LAC index row: John Hancock, male, age 12, estimate year of birth 1859, birthplace Nova Scotia, District Kings (189), Sub-district Wolfville (d), page 15, line 18, microfilm C-10541, image 4396322_00255.',
     'translation': '', 'language': 'English (manuscript census)',
     'context': 'Library and Archives Canada item 39371177, original microfilm image 4396322_00255 downloaded and read. The crop stacks the household lines and the name detail. The census does not state relationships; the ages fit the children of Thomas Tyley Hancock and Maria Catherine Salsman, so parentage is probable (B+), not proved. Age 12 implies birth 1858–59.',
     'credit': 'Library and Archives Canada, Census of Canada 1871; crops in research/hancock2/strat_dec26_hancock_evidence/.', 'featured': True},
    {'id': 'a_hancock_1900_soundex', 'title': '1900 U.S. Census Soundex card, Montana — H522 Hancock, John A. (Head of Family), ED 25, sheet 1, line 25, page n1231: 514 Eighth Ave., Helena; Clara E. b. Feb 1876 Sweden; Sydney A. b. May 1899 Montana',
     'date': '1900; card image read 26 December 2026', 'place': 'Helena, Lewis and Clarke County, Montana', 'kind': 'record',
     'image': 'assets/docs/hancock_1900_soundex_n1231.jpg', 'thumb': 'assets/thumbs/hancock_1900_soundex_n1231.jpg',
     'personIds': ['H_John', 'H_Clarabell', 'H_Sidney'], 'sourceId': 'X239',
     'transcription': 'H522; Hancock, John A. (Head of Family); Vol. 6; E.D. 25; Sheet 1; Line 25; white; Dec. 1862; age 37; born Massachusetts; county Lewis + Clarke; city Helena; street Eight Ave.; house no. 514. Other members: Hancock, Clara E. (or C.), wife (W), Feb. 1876, age 24, Sweden, citizenship “NR”; Hancock, Sydney A., son (S), May 1899, age 1, Montana.',
     'translation': '', 'language': 'English (Soundex card manuscript)',
     'context': 'NARA 1900 census Soundex for Montana, Internet Archive item soundex1900mt016, page n1231 (found by binary page probing), read directly. The crop stacks the head-of-family block and the household rows. The 1900 census manuscript page itself was not viewed. Clara’s initial is ambiguous (E./C.; Ancestry indexed “Clara C.”).',
     'credit': 'NARA / Internet Archive, soundex1900mt016 page n1231; crops in research/hancock2/strat_dec26_hancock_evidence/.', 'featured': True},
    {'id': 'a_school_census_jack_lipscombe_1921_1926', 'title': 'Mount View School District 120 (King County, WA) school censuses, 1921, 1922, 1923, 1925 and 1926 — Jack W. Lipscombe, child of Charles and Sarah Lipscombe, R.F.D. 4',
     'date': '1921–1926; PDFs read 26 December 2026', 'place': 'Mount View School District 120 (Highline), King County, Washington', 'kind': 'record',
     'image': 'assets/docs/school_census_jack_lipscombe_mountview_1921_1926.jpg', 'thumb': 'assets/thumbs/school_census_jack_lipscombe_mountview_1921_1926.jpg',
     'personIds': ['H_Jack', 'H_Charles', 'H_Sarah'], 'sourceId': 'X241',
     'transcription': '1921: parent/guardian Charles Lipscombe; child Jack W. Lipscombe; DOB July 4 1914; boy; address R.F.D. 4. 1922: parent Lipscombe Sarah A.; child Jack W.; DOB July 3 1913 as written; male; R.F.D. 4; signature Charles Lipscombe. 1923: parents Lipscombe Chas/Sarah; child written “Charles”; DOB July 3 1914; male; signature Chas. Lipscombe (indexed as Charles — same child). 1925: parent Lipscombe Sarah; child Jack W.; DOB July 3 1914; male; signature Mrs Sarah Lipscombe. 1926: parents Lipscombe Chas/Sarah; child Jack; DOB July 3 1914; 38 weeks; address R.F.D. No 4; signature Mrs C./S. Lipscombe.',
     'translation': '', 'language': 'English (printed forms with handwritten entries)',
     'context': 'Five original census blanks downloaded from the Washington State Archives Digital Archives (record ids 138E8217C360DE956E148A6C6DB1CA31, 3DA805AC6968EBD31182E06035721673, 84ECD06149CBAA387E1CF6189327B729, 68A2EC5D78D0CC43FAF5D4E6C13AADA6, 0AD99EA569001A7897DCC895E2259E42). The image stacks the Lipscombe row from each year with year labels added. The 1923 index says “Charles” because the child was entered under the father’s name; the DOB shows it is Jack. 1921/1922 DOB slips are minor enumerator errors.',
     'credit': 'Washington State Archives, Digital Archives, King County Historical School Districts, Registers and Censuses; research/hancock2/strat_dec26_hancock_evidence/.', 'featured': False},
    {'id': 'a_florence_bacon_marriage_1917', 'title': 'Kitsap County Certificate of Marriage No. 1308 — S. E. Bacon and Florence Lipscombe, 17 February 1917, Orchard, Kitsap County, Washington',
     'date': '17 February 1917; certificate image re-read 26 December 2026', 'place': 'Orchard, Kitsap County, Washington', 'kind': 'record',
     'image': 'assets/docs/florence_lipscombe_bacon_marriage_1917.jpg', 'thumb': 'assets/thumbs/florence_lipscombe_bacon_marriage_1917.jpg',
     'personIds': ['H_FlorenceMaud', 'H_Charles', 'H_Sarah'], 'sourceId': 'X74',
     'transcription': 'Certificate of Marriage No. 1308: S. E. Bacon and Florence Lipscombe, both of King County; married 17 February 1917 at Orchard, Kitsap County, Washington, by J. H. Byrne, Justice of the Peace; signed S. E. Bacon and Florence Lipscombe; filed 23 March 1917; document psktsmc1308.',
     'translation': '', 'language': 'English (typed certificate with handwritten entries)',
     'context': 'Washington State Archives Digital Archives record 979ADA0AFDD814907D8072C217DBE36A (ref. psktsmc1308), original certificate image re-read 26 December 2026. The groom appears by initials only; later life is not traced.',
     'credit': 'Kitsap County Auditor / Washington State Archives, Digital Archives; research/hancock2/strat_dec26_hancock_evidence/wa_marriage_1917_se_bacon_florence_lipscombe_kitsap_p1.png.', 'featured': False},
    {'id': 'a_harry_steinbock_drafts', 'title': 'Harry Clark Steinbock — WWI draft registration card (12 September 1917, 2624 Western Ave., Seattle) and WWII “Old Man’s Draft” card (1942, 1612–30th Ave; contact S. A. Hancock, 107 NW 83rd)',
     'date': '12 September 1917 and 1942; images read 26 December 2026', 'place': 'Seattle, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/harry_steinbock_wwi_wwii_drafts.jpg', 'thumb': 'assets/thumbs/harry_steinbock_wwi_wwii_drafts.jpg',
     'personIds': ['H_HarrySteinbock', 'H_Clarabell', 'H_Sidney'], 'sourceId': 'X242',
     'transcription': 'WWI card (1917): Harry Clark Steinbock, 2624 Western Ave., Seattle; age about 36 (b. 30 Mar 1881); native born; truck driver for “Roxy Wet Wash Laundry” (reading uncertain), 221 North Broadway, Seattle; nearest relative Mrs Clarabelle Steinbock, 2624 Western Ave.; registered 12 September 1917. WWII card (1942): Harry Clark Steinbock, 1612–30th Ave, Seattle; age 61; born Woodbury, New Jersey, 30 March 1881; person who will always know his address: S. A. Hancock, 107–NW 83rd, Seattle; employer Goodwill Industries, Seattle.',
     'translation': '', 'language': 'English (printed forms with handwritten entries)',
     'context': 'Ancestry public preview images: WWI collection 6482, record 27711806, image 005245801_03111 (top); WWII collection 1002, record 10670746, image 32195_1421012669_0065-01953 (bottom; source X243). The cards fix the blended household at 2624 Western Ave. in 1917–18 and place Sidney at 107 NW 83rd by 1942.',
     'credit': 'NARA / Ancestry; evidence in research/hancock2/strat_dec26_hancock_evidence/.', 'featured': False},
    {'id': 'a_harry_steinbock_death_cert', 'title': 'Washington Certificate of Death, State File 5400 — Harry Clark Steinbock, 10 March 1949, Snohomish, Snohomish County, Rural Route 3; wife Frances B. Steinbock; mother Martha Rantz; removal to Acacia, Seattle',
     'date': '10 March 1949; certificate image read 26 December 2026', 'place': 'Snohomish, Snohomish County, Washington', 'kind': 'record',
     'image': 'assets/docs/harry_steinbock_death_certificate_1949.jpg', 'thumb': 'assets/thumbs/harry_steinbock_death_certificate_1949.jpg',
     'personIds': ['H_HarrySteinbock'], 'sourceId': 'X244',
     'transcription': 'Harry Clark Steinbock; died 10 March 1949, Snohomish, Snohomish County, Rural Route 3; married; age 67; born 30 March 1881, Woodbury, New Jersey; labourer; father Fredrick Steinbock; mother’s maiden name Martha Rantz; informant Mrs Frances B. Steinbock; removal 14 March 1949 to Acacia, Seattle. State File 5400.',
     'translation': '', 'language': 'English (typed certificate with handwritten entries)',
     'context': 'Washington State Archives Digital Archives record 05BEE39EEB0F11620585B8A1EC9E3203, original certificate image read. The crop stacks the middle (names, cause, parents) and burial/removal sections. The mother’s maiden name Martha Rantz conflicts with Margaret/Marguerite Kutz on his 1909 and 1918 marriage records — conflict kept (D). The informant is his later wife Frances B. Steinbock.',
     'credit': 'Washington State Archives, Digital Archives; crops in research/hancock2/strat_dec26_hancock_evidence/.', 'featured': False},
    {'id': 'a_ad67_wingen_1811_birth_marsal', 'title': 'Wingen (Bas-Rhin) Naissances 1811, acte no. 4 — birth of François Charles Marsal, 16 February 1811, son of Louis Marsal (cultivateur, 42) and Madelaine née Kochert',
     'date': 'act 16–17 February 1811; register image viewed 26 December 2026', 'place': 'Wingen, Bas-Rhin, Alsace, France', 'kind': 'record',
     'image': 'assets/docs/ad67_wingen_1811_naissance_marsal_acte4.jpg', 'thumb': 'assets/thumbs/ad67_wingen_1811_naissance_marsal_acte4.jpg',
     'personIds': ['I027', 'I_MarsalLouis', 'I_MarsalMarieMadeleineKochert'], 'sourceId': 'X248',
     'transcription': 'Marginal note: “4. François Charles Marsal … né le 16 février.” Act: déclaration de naissance faite à la maison commune de Wingen, département du Bas-Rhin, le dix-sept février mil huit cent onze, d’un enfant du sexe masculin né le seize février à neuf heures du soir, et nommé François Charles. Déclarant: Louis Marsal, âgé de quarante-deux ans, domicilié à Wingen, cultivateur. Mère de l’enfant: Madelaine née Kochert à Wingen. Maison du dit déclarant. Premie témoin: Léonard Walther, cultivateur, âgé de trente-six ans. Deuxième témoin: Sébastien Kochert, cultivateur, âgé de trente-sept ans. Signatures: Louis Marsal, Sébastien Kochert.',
     'translation': 'English: declaration made at Wingen town hall on 17 February 1811 of a male child born 16 February at 9 p.m., named François Charles; father Louis Marsal, 42, farmer; mother Madelaine née Kochert; born at the declarant’s house; witnesses Léonard Walther (36) and Sébastien Kochert (37), both farmers.',
     'language': 'French (civil register manuscript)', 'context': 'Archives d’Alsace, commune de Wingen, Naissances 1793–1821, 1811, ark 2126594, view 3 of 10 (FRAD067_0098NUM53701020_03.jpg), original register image downloaded through the open IIIF endpoint and read. Original source grade A; moves the Marsal/Kochert parents from Geneanet derivative to documented.',
     'credit': 'Archives départementales du Bas-Rhin / Archives d’Alsace (archives67.alsace.eu); evidence in research/boyer/strat_dec26_boyer_evidence/.', 'featured': True},
    {'id': 'a_ad67_wingen_1834_marriage_marsal_schantz', 'title': 'Wingen (Bas-Rhin) Mariages 1834, acte no. 9 — François Charles Marsal (23, b. 16 Feb 1811, son of Louis Marsal, aubergiste, 63, and Madelaine Kochert) × Françoise Schantz (24, b. 28 Jan 1810, daughter of Jean George Schantz and Marguerithe Dentzel)',
     'date': '22 September 1834; register image viewed 26 December 2026', 'place': 'Wingen, Bas-Rhin, Alsace, France', 'kind': 'record',
     'image': 'assets/docs/ad67_wingen_1834_mariage_marsal_schantz_acte9.jpg', 'thumb': 'assets/thumbs/ad67_wingen_1834_mariage_marsal_schantz_acte9.jpg',
     'personIds': ['I027', 'I028', 'I_MarsalLouis', 'I_MarsalMarieMadeleineKochert', 'I032', 'I033'], 'sourceId': 'X249',
     'transcription': 'N° 9. Mairie de Wingen, arrondissement de Wissembourg, le vingt-deuxième jour du mois de septembre, an mil huit cent trente-quatre. Acte de mariage de François Charles Marsal, garçon, majeur, âgé de vingt-trois ans, né à Wingen le seize février mil huit cent onze, laboureur à Wingen, fils légitime de Louis Marsal, aubergiste cy-présent et consentant, demeurant à Wingen, âgé de soixante-trois ans, et de Madelaine Kochert, sans profession, cy-présente et consentante, demeurant à Wingen; et de Françoise Schantz, fille, majeure, âgée de vingt-quatre ans, sans profession, née à Wingen le vingt-huit janvier mil huit cent dix, fille légitime de Jean George Schantz, laboureur, et de Marguerithe Dentzel, demeurant à Wingen, présente et consentante. Témoins: Jean Marsal, âgé de vingt-cinq ans, tonnelier, frère du futur; André Heichelbech, âgé de trente-un ans, laboureur; George Frey, âgé de cinquante-deux ans, laboureur, cousin de la future; Léonard Walter, âgé de trente-trois ans, maréchal-ferrant. Table (view 2): “Marsal François Charles × Schantz Françoise — 22 Septembre — no 9.”',
     'translation': 'English: marriage act no. 9, Wingen, 22 September 1834, of François Charles Marsal, 23, born at Wingen 16 February 1811, labourer, legitimate son of Louis Marsal, innkeeper, 63, and Madelaine Kochert; and Françoise Schantz, 24, born at Wingen 28 January 1810, legitimate daughter of Jean George Schantz, ploughman, and Marguerithe Dentzel. Witnesses include Jean Marsal (25, cooper, brother of the groom), André Heichelbech (31), George Frey (52, cousin of the bride) and Léonard Walter (33, farrier).',
     'language': 'French (civil register manuscript)', 'context': 'Archives d’Alsace, commune de Wingen, Mariages 1822–1850, 1834, ark 2126816, view 7 of 8 (FRAD067_0098NUM53702100_7.jpg), original register image downloaded through the open IIIF endpoint and read. Original source grade A: verifies both spouses’ parents, the bride’s birth date and the witnesses, and records the father’s name as “Jean George Schantz” (not Jean-Georges Frédéric). The bride’s mother’s age is partly obscured and not quoted.',
     'credit': 'Archives départementales du Bas-Rhin / Archives d’Alsace (archives67.alsace.eu); evidence in research/boyer/strat_dec26_boyer_evidence/.', 'featured': True},
    {'id': 'a_ad67_wingen_1841_naissance_table_marsal', 'title': 'Wingen Naissances 1841, alphabetical table (view 16/17) — row “Marsal | Chrétien | 9 | Juin | 9 | 10”: Chrétien (Christian) Marsal, born 9 June 1841, act no. 10; act page not located in the scans',
     'date': 'table image viewed 26 December 2026', 'place': 'Wingen, Bas-Rhin, Alsace, France', 'kind': 'record',
     'image': 'assets/docs/ad67_wingen_1841_naissances_table_marsal_row.jpg', 'thumb': 'assets/thumbs/ad67_wingen_1841_naissances_table_marsal_row.jpg',
     'personIds': ['I018', 'I027', 'I028'], 'sourceId': 'X250',
     'transcription': 'Table alphabétique, Naissances 1841, row: “Marsal | Chrétien | 9 | Juin | 9 | 10” — Chrétien Marsal, born 9 June 1841, act no. 10.',
     'translation': '', 'language': 'French (printed register table with manuscript entries)',
     'context': 'Archives d’Alsace, commune de Wingen, Naissances 1841 (17 vues), ark 2126625, view 16 of 17 (FRAD067_0098NUM53702360_16.jpg), original table image read. Grade B: the act page itself was not found in the scans (act no. 10 is Madeleine Sontag, born 8 April 1841; act 17 is Noël Walther, 9 June 1841), and the parallel Wingen-sur-Moder 1841 register (ark 2127144) is a different fragment with no Marsal. The date confirms the 9 June 1841 birth on Christian Marshall’s Waterloo headstone.',
     'credit': 'Archives départementales du Bas-Rhin / Archives d’Alsace; research/boyer/strat_dec26_boyer_evidence/ad67_wingen_1841_naissances_table_marsal_row.jpg.', 'featured': False},
    {'id': 'a_hornbach_blum_nunold_ocr_plate', 'title': 'Typeset OCR transcript plate — Blum, Einwohner von Hornbach 1798–1875: Johannes Nunold × Anna Maria Dietrich, son Johann Heinrich b. 8 Aug 1840; the 1799 and 1771 generations',
     'date': 'compiled book 1798–1875; OCR read 26 December 2026', 'place': 'Hornbach, Palatinate (Pfalz), Bavaria', 'kind': 'document plate',
     'image': 'assets/docs/hornbach_blum_nunold_ocr_plate.jpg', 'thumb': 'assets/thumbs/hornbach_blum_nunold_ocr_plate.jpg',
     'personIds': ['I016', 'I026', 'I_NunoldJohannes', 'I_NunoldHeinrich1771', 'I_NunoldJohannHeinrich1799', 'I_NunoldAnnaMariaBickel'],
     'sourceId': 'X247',
     'transcription': 'p. 265: “NUNOLD Johannes, Schreiner zu Hornbach, *1812 in Hornbach, Sohn von Heinrich NUNOLD und Barbara KOCH von Hombach; oo 10 Mär 1840 in Hornbach DIETRICH Anna Maria, *30 Mär 1813 in Hanviller, Tochter von Johann DIETRICH und Magdalena MEYER von Hanviller; Johann Heinrich *8 Aug 1840 in Hombach.” p. 263: Heinrich Nunold, Zimmermann und Kalkbrenner, *10 Jun 1771, +23 Mär 1846, son of Johannes Balthasar Nunold and Elisabetha Katharina Kühn; II oo 1 Aug 1802 Barbara Koch, *5 Feb 1773 Eschviller, +2 Jan 1853, daughter of Mathias Koch and Katharina Schmidt. p. 264: Johann Heinrich Nunold, Leinenweber, *23 Okt 1799, son of Heinrich Nunold and Anna Maria Strempel; oo 16 Aug 1824 Anna Maria Bickel, *30 Mai 1802, daughter of Johann Georg Bickel and Anna Barbara Homberg. p. 79: Johann Dietrich, Ackersmann zu Hanviller, *1775; Magdalena Meyer, *1775, +2 Dez 1839, daughter of Georg Meyer and Magdalena Henrich. p. 20: Johann Georg Bickel, *Feb 1761 Bebelsheim, +8 Aug 1835; Anna Barbara Homberg, *1763, +18 Nov 1837, daughter of Konrad Homberg and Anna Maria.',
     'translation': 'English: the compiled Hornbach family book makes Johann Heinrich (“Henry”) Nunold, born 8 August 1840 at Hornbach, son of Johannes Nunold (b. 1812) and Anna Maria Dietrich (b. 30 March 1813 Hanviller), married 10 March 1840. The other Rochester Nunnolds are children of Johann Heinrich Nunold (b. 1799) and Anna Maria Bickel (b. 1802) — Henry’s first cousins.',
     'language': 'German (OCR); English translation on plate',
     'context': 'TYPESET OCR TRANSCRIPT PLATE created for this archive from the FamilySearch Books search-inside OCR extract (research/boyer/strat_dec26_boyer_evidence/hornbach_blum_1798-1875_nunold_extract.txt). NOT a screenshot or scan of the book; the page images were not viewed. Compiled-source grade B+ / probable; original Hornbach parish/civil registers were not viewed.',
     'credit': 'John Georg Blum, Einwohner von Hornbach 1798–1875 (FamilySearch Digital Library item 678767); OCR extract.', 'featured': True},
    {'id': 'a_seneca_directory_1894_plate', 'title': 'Typeset OCR transcript plate — Reference business directory of Seneca County, N.Y., 1894–’95: Waterloo Marshall household; Seneca Falls Nunnold Bros and clerk Edwin P. Mackin',
     'date': '1894–1895; OCR read 26 December 2026', 'place': 'Waterloo and Seneca Falls, Seneca County, New York', 'kind': 'document plate',
     'image': 'assets/docs/seneca_county_directory_1894_extract_plate.jpg', 'thumb': 'assets/thumbs/seneca_county_directory_1894_extract_plate.jpg',
     'personIds': ['I018', 'I019', 'I011', 'I_JacobNunnold'], 'sourceId': 'X251',
     'transcription': 'Waterloo Village: “Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln”; “Marshall Anna F. Miss, woolen weaver, dau of Christian, Washington”; “Marshall George L., b 1871, cooper, son of Christian, Washington”; “Marshall John, b 1877, laborer, son of Christian, Washington”; “Marshall Kate L. Miss, mill operative, home with her father Christian, Washington cor Lincoln”; “Marshall Frederick G., b 1865, w Margaret J., meat market, Washington, r h Fayette cor Lincoln”; “Marshall Lewis, b 1854, w Mary, cooper, owns h Washington”; “Mackin John, b 1844, w Margaret, flagman N. Y. C. R. R., owns h Elizabeth n R. R.” Seneca Falls Village: “NUNNOLD BROTHERS (Louis E., and Jacob J. of Rochester), ready made clothing, gents’ furnishing goods, hats and caps, 113 and 115 Fall”; “NUNNOLD LOUIS E., b 1861 in Rochester, N.Y. (Nunnold Bros.), bds Stanton house”; “Mackin Edwin P., b 1870, clerk in Nunnold Bros’ store, bds Spring cor Green.”',
     'translation': 'English: the directory itemises Christian Marshall and five of his children at Waterloo (Mary Catherine, b. 1873, is absent) and places Nunnold Bros — Louis E. and Jacob J. Nunnold, sons of Jacob Nunnold (1834–1888), Henry Nunnold’s first cousin — at 113–115 Fall Street, Seneca Falls, with Edwin P. Mackin (b. 1870) as a clerk.',
     'language': 'English (OCR of printed directory); English plate',
     'context': 'TYPESET OCR TRANSCRIPT PLATE created from the Internet Archive OCR extract (research/boyer/strat_dec26_boyer_evidence/seneca_county_directory_1894_extracts.txt). NOT a screenshot or scan. Directory facts grade B+; the Nunnold–Mackin social bridge is a clue only (grade C), not proof of relationship.',
     'credit': 'Reference business directory of Seneca County, N.Y., 1894–’95 (Internet Archive cu31924096448950); OCR extract.', 'featured': False},
    {'id': 'a_toledo_phone_1950_plate', 'title': 'Typeset OCR transcript plate — Toledo and vicinity telephone directory, August 1950: Paul J. Boyer at 3927 Drexel Dr; Nunnold at 2424 Lawton and 446 Crittenden',
     'date': 'August 1950; OCR read 26 December 2026', 'place': 'Toledo, Lucas County, Ohio', 'kind': 'document plate',
     'image': 'assets/docs/toledo_phone_directory_1950_extract_plate.jpg', 'thumb': 'assets/thumbs/toledo_phone_directory_1950_extract_plate.jpg',
     'personIds': ['I006', 'I007', 'I_HaroldNunnold'], 'sourceId': 'X252',
     'transcription': '“Boyer Paul J 3927 Drexel dr Kingwood-9727 … Boyer Lyle Chas 22 Jervis Emerson-3-6084 … Boyer Ralph D 1343 Sylvania … Boyer Mary E Mrs 1360 W Woodruff … Nunnold H 446 Crittenden Emerson-5-6761; Nunnold Harold W 2424 Lawton Fairfax-9208.”',
     'translation': '', 'language': 'English (OCR of printed telephone directory); English plate',
     'context': 'TYPESET OCR TRANSCRIPT PLATE created from the Internet Archive OCR extract (research/boyer/strat_dec26_boyer_evidence/toledo_phone_directory_1950_extracts.txt). NOT a screenshot or scan. Places Paul J. Boyer at 3927 Drexel Drive in August 1950, before 2266 Scottwood Avenue (1971); phone books give no occupation. Grade B.',
     'credit': 'Toledo and vicinity telephone directory, August 1950 (Internet Archive toledovicinityte00ohio); OCR extract.', 'featured': False},
    {'id': 'a_goldie_morton_obit_1971', 'title': 'Detroit Jewish News, 11 June 1971, p. 51 — obituary of Goldie Morton: “GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren.”',
     'date': '11 June 1971; page image read 26 December 2026', 'place': 'Detroit / Southfield, Michigan', 'kind': 'record',
     'image': 'assets/docs/djn_1971-06-11_p51_goldie_morton_obit.jpg', 'thumb': 'assets/thumbs/djn_1971-06-11_p51_goldie_morton_obit.jpg',
     'personIds': ['M_Goldie', 'M_David', 'I004', 'M_Marian', 'M_Hannah'], 'sourceId': 'X257',
     'transcription': '“GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren.”',
     'translation': '', 'language': 'English',
     'context': 'Bentley Historical Library, Detroit Jewish News, djn.1971.06.11.001/51; original page image downloaded and cropped. This notice was reported not found on 25 December 2026; it was found on 26 December 2026 and corrects that negative. It locates Dr. Carl Morton at Fort Ord, California, in June 1971 and identifies Marian Morton as Mrs. Alan Shapiro of Cleveland.',
     'credit': 'Detroit Jewish News, 11 June 1971, p. 51; Bentley Historical Library, University of Michigan.', 'featured': True},
    {'id': 'a_marian_shapiro_headstone', 'title': 'Headstone of Marian Shapiro — “Beloved Wife & Mother / Marian Shapiro / 1939 [Star of David] 1978”, Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio (Find a Grave 274319863)',
     'date': 'headstone photograph added 2024; viewed 26 December 2026', 'place': 'Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio', 'kind': 'photograph',
     'image': 'assets/docs/fg_274319863_marian_shapiro_headstone.jpg', 'thumb': 'assets/thumbs/fg_274319863_marian_shapiro_headstone.jpg',
     'personIds': ['M_Marian', 'M_Goldie', 'M_David'], 'sourceId': 'X258',
     'transcription': 'BELOVED / WIFE & MOTHER / MARIAN SHAPIRO / 1939 [Star of David] 1978.',
     'translation': '', 'language': 'English',
     'context': 'Original headstone photograph from Find a Grave memorial 274319863 (photo by Beth Martin, 2024), read directly. The memorial names Marian Shapiro, 1939–1978, Zion Memorial Park Cemetery, Bedford Heights, Ohio. Identity with Marian Morton is probable (strong) from her mother’s 1971 obituary (“Mrs. Alan (Marian) Shapiro of Cleveland”); exact dates (b. 18 Nov 1939, d. July 1978) come from a compiled SSDI-derived entry only (X259).',
     'credit': 'Find a Grave memorial 274319863; photograph by Beth Martin (2024).', 'featured': True},
    {'id': 'a_goldsteins_bakery_1936', 'title': 'Detroit Jewish Chronicle, 18 December 1936, p. 11 — “Goldstein’s Bakery on Dexter Celebrates First Anniversary” (10230 Dexter Blvd.) and advertisement “GOLDSTEIN’S BAKERY — 10230 DEXTER BLVD. — TOWNSEND 8-4929”',
     'date': '18 December 1936; page image read 26 December 2026', 'place': 'Detroit, Wayne County, Michigan', 'kind': 'record',
     'image': 'assets/docs/djc_1936-12-18_p11_goldsteins_bakery_anniversary_ad.jpg', 'thumb': 'assets/thumbs/djc_1936-12-18_p11_goldsteins_bakery_anniversary_ad.jpg',
     'personIds': ['M_Israel', 'M_HannahG'], 'sourceId': 'X260',
     'transcription': '“This week marks the first anniversary of Goldstein’s Bakery located at 10230 Dexter Blvd. In the short space of one year it has become recognized as one of the finest and most popular bake shops in Detroit… ‘When we opened this shop a year ago we resolved to provide our patrons with the finest baked goods it was possible to bake…’” Boxed ad: “FOR YOUR Xmas Dinner — See us for delicious cakes and baked goods — GOLDSTEIN’S BAKERY — Best Baked Goods in Town — 10230 DEXTER BLVD. — TOWNSEND 8-4929.”',
     'translation': '', 'language': 'English',
     'context': 'Bentley Historical Library, Detroit Jewish Chronicle, djc.1936.12.18.001/11; original page image downloaded and cropped (article left, advertisement right). First anniversary in December 1936 places the opening about December 1935. The 1936 article names the bakery, not the proprietor; attribution to Israel Goldstein rests on his 1943 obituary. Ads for Goldstein’s Bakery at 10230 Dexter continue in DJN 1944–1955.',
     'credit': 'Detroit Jewish Chronicle, 18 December 1936, p. 11; Bentley Historical Library, University of Michigan.', 'featured': True},
    {'id': 'a_jakubowitz_cooperative_bakery_1936', 'title': 'Detroit Jewish Chronicle, 18 December 1936, p. 5 (ad) and p. 11 (article) — “A. Jakubowitz Opens New Bakery”: Co-operative Bakery, 9404 Oakland Ave. near Westminster, grand opening Saturday 19 December 1936; “30 years in the baking business”',
     'date': '18 December 1936; page images read 26 December 2026', 'place': 'Detroit, Wayne County, Michigan', 'kind': 'record',
     'image': 'assets/docs/djc_1936-12-18_p5_p11_jakubowitz_cooperative_bakery.jpg', 'thumb': 'assets/thumbs/djc_1936-12-18_p5_p11_jakubowitz_cooperative_bakery.jpg',
     'personIds': ['M_Abraham', 'M_Dora', 'M_Goldie'], 'sourceId': 'X261',
     'transcription': 'Ad (p. 5): “ANNOUNCEMENT! A. JAKUBOWITZ, for 30 Years in the Baking Business, Announces the Grand Opening of the CO-OPERATIVE BAKERY, 9404 Oakland Ave., near Westminster, Saturday December 19th.” Article (p. 11): “A. JAKUBOWITZ OPENS NEW BAKERY … The community will be interested in the announcement of A. Jakubowitz who is opening a new bakery on Oakland Ave. near Westminster. The grand opening takes place this Saturday, Dec. 19. It will be known as the Co-operative Bakery. Mr. Jakubowitz is a veteran in local baking circles, having spent the last 30 years in the baking business…”',
     'translation': '', 'language': 'English',
     'context': 'Bentley Historical Library, Detroit Jewish Chronicle, djc.1936.12.18.001/5 (top) and /11 (bottom); original page images downloaded and cropped. Gives Abraham Jakubowitz’s business address and confirms his trade; “30 years” in December 1936 (c. 1906 onward) matches his 1948 death certificate “in this community 42 yrs.” Both Israel Goldstein and Abraham Jakubowitz were Detroit bakers in December 1936 — context, not proof of siblinghood.',
     'credit': 'Detroit Jewish Chronicle, 18 December 1936, pp. 5 and 11; Bentley Historical Library, University of Michigan.', 'featured': False},
    {'id': 'a_rose_jacobs_ss5_numident_plate', 'title': 'Typeset abstract — NARA AAD NUMIDENT SS-5 record for Rose S. Jacobs, SSN 364607642: other name Rose Sarah Goldstein; born 23 Jan 1912, Częstochowa, Poland; father Israel Goldstein; mother Hannah Jakubowicz',
     'date': 'record cycle 6 December 1983; abstract read 26 December 2026', 'place': 'Częstochowa, Poland / United States', 'kind': 'document plate',
     'image': 'assets/docs/rose_jacobs_ss5_numident_abstract_plate.jpg', 'thumb': 'assets/thumbs/rose_jacobs_ss5_numident_abstract_plate.jpg',
     'personIds': ['M_Rose', 'M_HannahG', 'M_Israel'], 'sourceId': 'X256',
     'transcription': 'FIRST NAME: ROSE; MIDDLE NAME: S; LAST NAME: JACOBS; OTHER NAME: ROSE SARAH GOLDSTEIN; DATE OF BIRTH: 01/23/1912; SEX: Female; RACE: White; MOTHER’S FIRST NAME: HANNAH; MOTHER’S LAST NAME: JAKUBOWICZ; FATHER’S FIRST NAME: ISRAEL; FATHER’S LAST NAME: GOLDSTEIN; PLACE OF BIRTH CITY: CZENETOCHOWA; STATE OR FOREIGN COUNTRY OF BIRTH: Poland; CYCLE DATE: 1983-12-06; CARD ISSUED CODE: N. Form 1 (SS-5, original SSN), NARA AAD dt=3429, rid=5854019.',
     'translation': '', 'language': 'English (NARA AAD digital abstract); English plate',
     'context': 'TYPESET ABSTRACT of the NARA Access to Archival Databases NUMIDENT record-detail page saved as research/morton/strat_dec26_morton_evidence/aad_numident_rose_jacobs_364607642.html. NOT a screenshot or scan of the SS-5 form; the SS-5 image was not viewed. Federal corroboration of Hannah’s maiden name in its Polish form; it names no sibling. Birth-date conflict kept: SS-5 23 January 1912 vs family/JRI 23 February 1912.',
     'credit': 'NARA Access to Archival Databases, NUMIDENT SS-5 files, SSN 364607642; record page in research/morton/strat_dec26_morton_evidence/.', 'featured': True},
]

for a in _new_artifacts:
    if a['id'] not in _existing_artifact_ids:
        artifacts.append(a)

# ===========================================================================
# 7b. Superseded wording and fuller place histories (no stale statements)
# ===========================================================================
_x189 = {s['id']: s for s in sources}['X189']
_x189['reliability'] = ('index rows only (25 December 2026); images were paywalled then. Paulsen’s derivative genealogy omits John — a caution, not a disproval. '
                        'The access blocks are negative access results, not negative evidence. Superseded in part on 26 December 2026: the 1871 census image and '
                        'the 1900 Soundex card were read (X238, X239), and Sidney’s middle name was found as Archobold on the 1918 draft card (X237).')
_x189['quote'] = _x189['quote'].replace('“Archibald” as Sidney’s middle name still not found in any primary record.', 'The 26 December 2026 strategy pass resolved this: the WWI draft card names him “Sidney Archobold Hancock” (X237).')
_x189['quote'] = _x189['quote'].replace('“Archibald” as Sidney’s middle name still not found in any primary record.', 'The 26 December 2026 strategy pass resolved this: the WWI draft card names him “Sidney Archobold Hancock” (X237).') if '“Archibald”' in _x189['quote'] else _x189['quote']

_x194 = {s['id']: s for s in sources}['X194']
_x194['reliability'] = ('derivative, medium at best (viewed 25 December 2026). Superseded in part on 26 December 2026 by Blum, Einwohner von Hornbach (X247): the Merkel '
                        'attribution “John Nunnold & Anna Maria Dietrich” is a real Hornbach couple, parents of Johann Heinrich (Henry) Nunnold b. 8 August 1840; '
                        'WikiTree Nunnold-9 belongs to the 1799 family (first cousins), and Anna Maria Bickel’s birth is Hornbach, not Kleinsteinhausen. Original '
                        'Hornbach registers were not viewed.')
_x200 = {s['id']: s for s in sources}['X200']
_x200['reliability'] = ('derivative member trees (25 December 2026); two independent trees agree and cite act numbers and witnesses. Superseded in part on 26 December '
                        '2026: the 1811 birth act (X248) and 1834 marriage act (X249) were read on the original Archives d’Alsace images, and the 1841 births table '
                        'lists Chrétien Marsal (X250). François Charles’s death at Waterloo (2 Sep 1887) and the earlier generations remain derivative only. The '
                        'archives67.alsace.eu ark link on one page resolves to Kriegsheim (wrong commune) — caution only.')

def _set_place(pid, summary, history, persons=()):
    pl = _place(pid)
    pl['summary'] = summary
    pl['history'] = history
    if persons:
        pl['personIds'] = list(dict.fromkeys(list(pl.get('personIds', [])) + list(persons)))

_set_place('wolfville',
    'Kings County home of Thomas Tyley Hancock and Maria Catherine Salsman and the probable birthplace of John A. Hancock, the Montana miner murdered in 1909. The 1871 census manuscript (household 53, Wolfville p. 15) places John, age 12, in the widow Maria Hancock’s household with Jane, Charles A. and Thomas T. — probable parents (B+), not proved; the 1900 Soundex pins the Helena household at 514 Eighth Ave.',
    'Thomas Tyley Hancock (1799–1869), a sea captain and Justice of the Peace, and Maria Catherine Salsman (1818–1894) raised their family at Wolfville and Greenwich, Kings County, Nova Scotia. '
    'A 1909 Nova Scotia newspaper clipping calls the murdered John A. Hancock a brother of Thomas Hancock of Greenwich and Charles Hancock of White Rock. On 26 December 2026 the original '
    'LAC 1871 census manuscript was read (District Kings 189, Sub-district Wolfville (d), page 15, household 53, lines 14–18, microfilm C-10541, image 4396322_00255; LAC item 39371177; X238): '
    'Hancock Maria, F, 52, widow (“W”), born N.S., Church of England; Jane, F, 24; Charles A., M, 20; Thomas T., M, 17; John, M, 12, attending school — all born N.S., Church of England. '
    'The ages fit Sarah Jane (b. 1847), Charles Albert (b. 25 July 1850), Thomas Tyley (b. 23 February 1854) and John (b. c. 1858–59); the married daughters Anna Maria and Martha are absent, '
    'as is Sidney (in Australia). No record states “son of” and no Nova Scotia baptism or birth registration has been found, so the parentage is probable (B+), not proved. John’s age 12 '
    'implies birth 1858–59, fitting the 1909 “51 years of age” and Find a Grave’s 1858 but not the headstone’s 14 December 1860 or the 1900 census December 1862. The 1900 Soundex card '
    '(H522, page n1231; X239) gives John A. (head), 514 Eighth Ave., Helena, ED 25 sheet 1 line 25, born Dec 1862, Massachusetts; Clara E. born Feb 1876, Sweden; Sydney A. born May 1899, '
    'Montana (the 1900 manuscript page itself not viewed). Paulsen’s Salzmann/Salsman genealogy still omits John as a caution; the Montana death certificate said Boston, Massachusetts — conflict kept.')

_set_place('wingen',
    'Alsace homeland of the Marsal/Marshall, Dentzel, Schantz and Kochert families. Original Archives d’Alsace register images now verify François Charles Marsal’s birth (16 February 1811, acte no. 4) and his 22 September 1834 marriage to Françoise Schantz (acte no. 9); the 1841 births table lists Chrétien Marsal, 9 June 1841 (act page not located).',
    'The Marshall family came from Wingen in Alsace to Ohio and New York in the nineteenth century; earlier generations were Dentzel, Schantz and Kochert. On 26 December 2026 the original '
    'Archives d’Alsace register images were read: Wingen Naissances 1811, acte no. 4 (ark 2126594, view 3/10; X248) records François Charles Marsal, born 16 February 1811 at 9 p.m., declared '
    '17 February by his father Louis Marsal (cultivateur, 42), mother Madelaine née Kochert, witnesses Léonard Walther and Sébastien Kochert; Wingen Mariages 1834, acte no. 9 (ark 2126816, '
    'view 7/8; X249) records the 22 September 1834 marriage of François Charles Marsal (23, born 16 February 1811; son of Louis Marsal, aubergiste, 63, and Madelaine Kochert) and Françoise '
    'Schantz (24, born 28 January 1810; daughter of Jean George Schantz, laboureur, and Marguerithe Dentzel), with witnesses Jean Marsal (brother of the groom), André Heichelbech, George '
    'Frey (cousin of the bride) and Léonard Walter. Wingen Naissances 1841 alphabetical table (ark 2126625, view 16/17; X250) lists “Marsal Chrétien — 9 juin — no 10” (grade B; act page '
    'not located in the scans), confirming the 9 June 1841 date on Christian Marshall’s Waterloo headstone. François Charles’s death at Waterloo on 2 September 1887 and earlier generations '
    '(Jean Marsal & Marie Françoise Eyband; François Charles Kochert & Marie Madeleine Koehler; Léonard Schantz & Marguerite Breuner; Christian Dentzel & Françoise Éléonore Helbling) remain '
    'Geneanet derivative (C); the archives67 link on one Geneanet page resolves to Kriegsheim, not Wingen. Sources X200 (Geneanet), X248, X249, X250.')

_set_place('rochester',
    'Birthplace of Henry B. Nunnold (1870), son of a German immigrant family from the Palatinate. The Hornbach Ortssippenbuch now identifies Henry’s parents (Johannes Nunold and Anna Maria Dietrich) and makes the other Rochester Nunnolds his first cousins (probable B+); the Merkel conflict is resolved.',
    'The Nunnolds, German-speaking immigrants from the Palatinate and Bavaria, settled in Rochester; Henry moved to Toledo, where his daughter Mary Catherine was born in 1916. Henry Nunnold '
    '(1841–1896) lies in Section F, Lot 98, Space 4N of Holy Sepulchre Cemetery, Rochester, in the same lot as Anna Maria Nunnold (1813 – 18 August 1896, Space 7N), whose memorial lists him as '
    'her son, and Mary A. Schneider Nunnold (1848 – 2 August 1932, Space 5N); his children Jacob Anthony, John Anthony, Mary Frances Brown, Theresa Maria and Carl/Charles Andrew lie there too. '
    'On 26 December 2026 John Georg Blum’s Einwohner von Hornbach 1798–1875 (OCR pp. 263–265, 79; X247) identified Henry as Johann Heinrich, born 8 August 1840 at Hornbach (U.S. records round '
    'the year to 1841), son of Johannes Nunold (b. 1812 Hornbach, Schreiner) and Anna Maria Dietrich (b. 30 March 1813 Hanviller), married 10 March 1840 at Hornbach. Anna Maria Nunnold '
    '(1813–1896) is therefore Anna Maria Dietrich, and the Merkel “John Nunnold & Anna Maria Dietrich” attribution is a real couple, resolving the earlier conflict. The other Rochester Nunnolds — '
    'Catherine Nunnold Kolb (b. 5 Dec 1824), Maria Nunnold Fuchs (b. 6 Mar 1827), Heinrich (b. 18 Oct 1829), Jacob (b. 14 Sep 1834) and Peter (b. 16 Dec 1843) — are children of Johann Heinrich '
    'Nunold (b. 23 Oct 1799) and Anna Maria Bickel (b. 30 May 1802), married 16 August 1824 at Hornbach: Henry’s first cousins, not siblings. Earlier generations are added (Heinrich Nunold '
    '1771–1846 & Barbara Koch 1773–1853; Johannes Balthasar Nunold, Schulmeister, & Elisabetha Katharina Kühn; Johann Dietrich & Magdalena Meyer; Georg Meyer & Magdalena Henrich; Johann Georg '
    'Bickel 1761–1835 & Anna Barbara Homberg 1763–1837). Grade B+ / probable (compiled OCR; original Hornbach registers not viewed). Peter’s son Louis’s St. Joseph baptism (1870) says Peter '
    'was “from Neuhornbach, Pfalz, Bavaria.” The Holy Sepulchre interment index 1871–1883 (X253) adds Joseph Nunold 1881 (infant), Peter 1875, Louis/Geo/Mary 1876 and Anna S. 1872. Henry B. '
    'Nunnold and Mary Catherine Marshall married at Rochester on 26 June 1900 (derivative/index evidence); their probable son Harold W. Nunnold was born 4 Nov 1902 and lived at 2424 Lawton, '
    'Toledo, in the August 1950 telephone directory (X252).')

_set_place('waterloo',
    'Seneca County village where Christian Marshall (Marsal), a cooper from Wingen in Alsace, and Catherine Mackin raised their family. The 1894 county directory itemises Christian and five children at Washington cor Lincoln, and the headstone at Saint Mary’s Cemetery gives Christian 9 June 1841 – 16 November 1899 and Catherine Mackin his wife 1847–1914; Catherine’s 1914 obituary names their daughter Mrs. Henry Nunnold of Detroit.',
    'Christian Marshall, a cooper born in Wingen, Alsace on 9 June 1841, and Catherine Mackin, an Irish immigrant, raised their family at Waterloo, Seneca County, New York; their daughter '
    'Mary Catherine married Henry Nunnold in 1900. The headstone photograph at Saint Mary’s Cemetery, Waterloo (Find a Grave 256898357; X190) reads “Christian Marshall / June 9, 1841 / Nov 16, '
    '1899 / Catherine Mackin his wife / 1847 – 1914,” settling Christian’s death at Waterloo on 16 November 1899 (not Wingen) and Catherine’s birth year as 1847 (an older memorial bio’s '
    '“circa 1838” conflicts; kept). Catherine’s 1914 obituary clipping (image viewed; X191) calls her the widow of Christian Marshall, “late of this village,” and names her children: Mrs. Henry '
    'Nunnold of Detroit, Mrs. Edgar Camp of New Haven, Conn., and five sons, Fred G., George L., John W., Charles A. and Leo Marshall. SS-5 extracts for Mary Catherine Nunnold and Frederick G. '
    'Marshall name Christian Marshall and Catherine Mackin as their parents (X192). The 1894 Reference business directory of Seneca County (OCR; X251) lists “Marshall Christian, b 1841 in '
    'France, w Catharine, cooper, owns factory and res Washington cor Lincoln,” with children Anna F. (woolen weaver), George L. (b 1871, cooper), John (b 1877, laborer), Kate L. (mill '
    'operative) and Frederick G. (b 1865, meat market), and “Marshall Lewis, b 1854, w Mary, cooper, owns h Washington” (relationship not stated — lead C). Across the county at Seneca Falls, '
    'NUNNOLD BROTHERS (Louis E. and Jacob J. Nunnold of Rochester — Henry Nunnold’s first cousins) kept a ready-made clothing store at 113–115 Fall Street with clerk Edwin P. Mackin '
    '(b 1870), a same-county social clue only (grade C), not proof of how Henry B. and Mary C. met. Christian’s parents François Charles Marsal and Françoise Schantz are now original-record '
    'verified through the Wingen 1811 and 1834 register images (X248–X249); his own 1841 birth comes from the Wingen 1841 births table (X250; act page not located).')

_set_place('vincennes',
    'The Boyer family’s French-Canadian and Indiana home for five generations, from Louis-Hector Boyer to Charles Abner Boyer. The 1975 Mount Calvary “Book Five” and Old Cathedral burial transcriptions confirm Charles Boyer’s Civil War unit (“Co. C 143rd Ind Inf”, no dates) and Louis-Hector’s 8 August 1786 burial as a native of Montreal aged about 59.',
    'Louis-Hector Boyer, born near Montreal in 1725, settled at Vincennes and signed the Oath of Allegiance in 1758. His descendants remained in Vincennes through Gabriel, François, Charles and '
    'orphaned Charles Abner, who moved to Toledo. Charles Boyer (b. 30 October 1831, Vincennes) served in Company C, 143rd Indiana Infantry — enlisted at Vincennes on 28 January 1865, '
    'discharged 17 October 1865 (Indiana Civil War Soldier Database Index, index only) — and is buried at Mount Calvary Cemetery under a government stone reading “Charles Boyer / Co. C. / 143rd '
    'Ind. Inf.” (no dates). The 1975 Mount Calvary “Book Five” OCR (X254) lists “Charles Co. C 143rd Ind Inf” with NO dates, confirming the unit and cemetery but not the death date; 15 '
    'September 1887 at Vincennes rests on the Find a Grave biography alone. The same book’s Old Cathedral (St. Francis Xavier) burial transcriptions record the 8 August 1786 service for “the '
    'late Sr. Louis Boyer killed by the savages at Tere Haute on Wabash. He was a native of Montreal in Canada aged about 59y,” and “Marie Elizabeth Laderounte, wife of Francois [Boyer] 17 Dec '
    '1808 – age about 30y” (Barbe Catherine Seguin), plus infant burials Marie (1793) and Charles (1803; the age print “24y” probably means 2y given his 1800 baptism). Charles’s parents '
    'Gabriel Boyer and Archange Metay remain probable only. His brother John Baptist Boyer (1833–1867) lies in the same cemetery.')

_set_place('seattle',
    'Puget Sound home of the Hancocks, Lipscombes and Justuses: the 1926 and 1956 marriages, the Lipscombe family from 1910, the 1917–18 Steinbock–Hancock household at 2624 Western Ave., Sidney’s 1918 draft card, Harry Steinbock’s 1942 card and 1949 death, Jack Lipscombe’s Mount View school censuses, the 1950 census households, George Justus’s cedar-home business, and the Montessori school Madeleine founded.',
    'Charles and Sarah Lipscombe settled in Seattle with their daughters after arriving at Portland, Maine, in 1907; Winifred married Leo Fix in King County in 1926 with her parents as '
    'witnesses, seven weeks before Violet married Sidney Hancock. Sidney’s mother Clara Ahnfeldt Steinbock died in Seattle in 1930. George and Madeleine Justus reached King County in 1949. On '
    '14 April 1950 the census enumerator found them at 2827 30th Ave W: George R., 36, and Madeline J., 33, both born Hungary and not yet naturalized, each working 78 hours a week as '
    'proprietors of a frozen-foods business, with Martha E. (12), Peter G. (2, born New York) and a maid, Hedwig Rengei. George ran Justus Cedar Homes / Justus Solid Cedar Homes and, his '
    '1995 obituary says, was C.E.O. of Spring Valley Montessori School; he died at Federal Way on 30 August 1995. Madeleine founded Spring Valley Montessori School in 1951. Sidney and '
    'Violet’s son Robert married Marta Justus in 1956, and Madeleine died on 3 May 2016. The 1950 census sheet for Sidney and Violet Hancock at house 107, ED 40-59, records Sidney, 51, born '
    '1899 Montana, contractor in painting; Violet, 51, born 1899 England, bookkeeping for a mail-order house and a citizen; son Robert, 16, born 1934 Washington; married daughter Jacqueline '
    'Ziegler, 19, born 1931 Washington, a telephone-company statistical clerk, with her husband Ernest Ziegler, 21, born Michigan — and no John Hancock child; Jacqueline’s sex is marked “M” '
    'on the sheet while her relationship is daughter (an enumerator/index inconsistency). Winifred Geraldine Lipscombe Fix died on 26 December 1955 and is buried with Leo Fix under a shared '
    'marker at Evergreen-Washelli Memorial Park, where Charles B. and Sarah Ann Lipscombe also lie (Find a Grave 25172071, 25172102, 25172035, 25172011). Charles and Sarah’s son Jack '
    'Wilfred Lipscombe (1914–2008), born in Seattle, is listed on their headstones and is buried at Austin, Texas. The 1953–1954 naturalisation belongs to this Seattle period: Madeleine Joan Justus and George Robert Justus petitioned on 5 November 1953 at Seattle and took the oath on 15 February 1954 (Ancestry Washington petitions index, X227; George’s certificate 7165452), the petitions listing Peter Gabor Justus and Martha Eva Justus Krauss / Martha Eva Justus. Marta Justus Foldi died on 1 December 2009 and is buried at Washington Memorial Park, SeaTac (full Bonney-Watson obituary, X228). A separate “Marta Justus Hancock” naturalisation petition of 11 March 1960 (oath 18 April 1960, Seattle) is probably a namesake and is not merged — an open question. The 26 December 2026 strategy pass adds: Sidney Archobold Hancock’s 9 '
    'September 1918 WWI draft card (X237) at 2624 Western Ave. with his mother Clarabell Steinbock at the same address; Harry Clark Steinbock’s 12 September 1917 WWI draft card at 2624 '
    'Western Ave. (truck driver, “Roxy Wet Wash Laundry,” 221 North Broadway; X242) and his 1942 WWII draft card at 1612–30th Ave., naming stepson S. A. Hancock at 107 NW 83rd (X243); '
    'Harry’s death at Snohomish on 10 March 1949, wife Frances B. Steinbock, and removal to Acacia, Seattle (X244); five Mount View School District 120 school census records 1921–1926 '
    'for Jack W. Lipscombe, child of Charles and Sarah, on R.F.D. 4 (X241); and city-directory index rows for Sidney A. Hancock 1918–1960 and Charles Lipscombe 1911–1918 (X246). The '
    'Kitsap County marriage certificate of Florence Lipscombe and S. E. Bacon, 17 February 1917, was re-read on the image (X74). A separate older John W. Lipscomb (no e) family is a '
    'caution for the unassigned 1940 Pierce County Lipscombe–Potter marriage lead.')

_set_place('montana',
    'Sidney A. Hancock’s birthplace; the state where his father John A. Hancock mined, married Clara Ahnfeldt at Butte in 1898, and was murdered at Helena in 1909. The 1900 census Soundex card places the family at 514 Eighth Ave., Helena, ED 25 sheet 1 line 25.',
    'John A. Hancock married Clara Ahnfeldt at Butte in 1898 and worked as a miner around Helena and Missoula; he was murdered at Helena on 16 January 1909 and buried at Forestvale Cemetery. '
    'Clara married H. C. Steinbock at Helena in 1909. The 1900 census Soundex card H522, page n1231 (X239, image read) records John A. Hancock (head of family), 514 Eighth Ave., Helena, Lewis '
    'and Clarke County, E.D. 25, sheet 1, line 25 — white, Dec 1862, age 37, born Massachusetts; wife Clara E. (initial ambiguous) born February 1876, age 24, Sweden; son Sydney A. born May 1899, '
    'age 1, Montana. The 1900 manuscript page itself was not viewed. Sidney’s 1974 death certificate says he was born in Montana; his 9 September 1918 WWI draft card places him at 2624 '
    'Western Ave., Seattle (X237). John’s own origins point east to Nova Scotia (1871 census manuscript, X238); his death certificate said Boston, Massachusetts — conflict kept.')

_set_place('toledo',
    'Home of the Boyer family and later of Carl and Sharon Morton. Paul J. Boyer lived at 3927 Drexel Drive in the August 1950 telephone directory, before 2266 Scottwood Avenue at his 1971 death; Harold W. Nunnold was at 2424 Lawton.',
    'Sharon Boyer grew up in Toledo’s old South End and West Toledo, the eldest of ten children. She and Carl returned here after decades in Honolulu; both died in Toledo in 2026. Paul Joseph '
    'Boyer’s address at death was 2266 Scottwood Avenue, Toledo (Lucas County Blade Obituary Index, 1971; occupation and obituary text still not obtained); his Social Security NUMIDENT death '
    'claim was filed at the Toledo district office on 18 October 1971 with no parents named. The August 1950 Toledo telephone directory (OCR; X252) lists “Boyer Paul J 3927 Drexel dr '
    'Kingwood-9727” — before 2266 Scottwood Avenue — and “Nunnold H 446 Crittenden” and “Nunnold Harold W 2424 Lawton Fairfax-9208.” Mary Catherine Nunnold was born in Detroit in 1916 and '
    'married Paul Boyer in Lucas County on 7 October 1939. Harold W. Nunnold (4 Nov 1902 – 28 Jul 1982), probably a son of Henry B. and Mary Catherine Nunnold, lived in Toledo (1920 census '
    'Ward 12, 1930–1950 rows) and died there.')

_set_place('riseberga',
    'Probable Swedish birthplace of Clara B. Ahnfeldt: the DDSS register records Clara Elise born at Riseberga on 17 February 1876 to Anna Andersson, a maid from Barkåkra; a Swedish emigration index now dates her departure from Barkåkra to 25 June 1887 for Amerika.',
    'Riksarkivet’s DDSS birth register records one Clara Elise born on 17 February 1876 in Riseberga parish, Kristianstads län, out of wedlock, with no father named; her mother Anna '
    'Andersson, a maid aged 40, lived at Barkåkra. The Swedish emigration index (Ancestry collection 61085, record 600034, index only; X240) now reads in full: Clara Elise Ahnfeldt, '
    'departure 25 June 1887 from Kristianstad (Skåne), Barkåkra, arrival country Amerika (USA). Barkåkra is the parish given for her mother; the 25 June 1887 departure supersedes the earlier '
    'c. 1883 arrival inference (from the 1930 death certificate’s 47 years in the U.S.) — she was 11. The 1900 Soundex card gives Clara E. born February 1876, Sweden (X239). DDSS re-checks '
    'found no Ahnfeldt/Ahnfelt birth 1876–1905, marriage 1860–1910 or death 1876–1910 in Barkåkra/Riseberga, and no marriage of an Anna Andersson of the right generation there 1876–1892. '
    'The identification with Clara B. Ahnfeldt Steinbock rests on the exact date, forenames, mother’s name and county, and is rated probable (medium), not proved; how she acquired “Ahnfeldt” '
    'remains unresolved and no Carl Ahnfeldt has been found in Swedish records.')

_set_place('detroit',
    'Home of the Goldstein and Jakubowitz families, birthplace of Carl Bernard Morton, and the Morton family home at 18317 Sorrento. Goldie Morton’s 1971 obituary was found in the Detroit Jewish News; Goldstein’s Bakery (10230 Dexter Blvd.) and Abraham Jakubowitz’s Co-operative Bakery (9404 Oakland Ave.) were both documented in December 1936; Marian Morton was Marian Shapiro of Cleveland.',
    'Israel and Hannah Goldstein settled in Detroit, where their son Dr. David G. Morton practiced medicine and married Goldie Jakubowitz. The 1930 census records Israel and Hannah with '
    'David (entered as Morton), Herman, Rose, Carl and Morris; the 1940 census records David and Goldie with Carl and Marion, and Israel and Hannah with Carl and Morris. The 1950 census '
    'places David, Goldie, Carl, Marian and Hannah at 18317 Sorrento — the same address in Carl’s 1960 University of Michigan entry. David, Goldie, Israel, Hannah, Abraham, Dora and most of '
    'their children are buried at Clover Hill Park and Machpelah cemeteries. Three original Michigan death certificates were read on 25 December 2026: Hannah (Anna) Goldstein died 19 May 1940 '
    'at Providence Hospital, residence 3338 Calvert, in community 19 years, parents David Jacobs (= Mordechai David) and Rose Prumnicki, buried Clover Hill 21 May 1940; Israel Goldstein died '
    '14 September 1943 at 11354 North Martindale, 3338 Calvert, a baker, father Moses Aaron Goldstein, mother “Sarah Malamud” (uncertain), wife at death Rebecca Krasner/Krasnow, buried '
    'Workmen’s Circle on 16 September (against Clover Hill on Find a Grave — conflict kept); Abraham Jakubowitz died 21 August 1948 at 4226 Buena Vista, in community 42 years, father Morris '
    'Jakubowitz, mother “Rose ?”, buried Machpelah on 22 August. On 26 December 2026 Goldie Morton’s obituary was found in the Detroit Jewish News, 11 June 1971, p. 51 (X257): died June 8 at '
    '16215 Oxley, Southfield; husband Dr. David; son Dr. Carl of Fort Ord, Calif.; daughters Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two '
    'grandchildren. Marian Morton = Marian Shapiro of Cleveland, buried 1978 at Zion Memorial Park, Bedford Heights, Ohio (X258–X259). Goldstein’s Bakery, 10230 Dexter Blvd., TOWNSEND '
    '8-4929, marked its first anniversary in December 1936 (opened c. Dec 1935; Detroit Jewish Chronicle, 18 Dec 1936, p. 11, X260); A. Jakubowitz opened the Co-operative Bakery, 9404 '
    'Oakland Ave. near Westminster, on 19 Dec 1936 after “30 years in the baking business” (same issue pp. 5 and 11, X261). Rose S. Jacobs’s NUMIDENT SS-5 names mother Hannah Jakubowicz '
    'and father Israel Goldstein (X256). Further notices: Carl Goldstein obituary 24 Apr 1987 p. 102 (X262), Mollie Gelberg obituary 3 Jan 2003 p. 112 (X263), Abraham Jakubowitz unveiling '
    'April 1949 (X264). A separate Detroit Mendel Jakubowicz family is not linked (X265); the 1901 Częstochowa act 51, Brame and M. A. Jacobs remain unfound, the Workmen’s Circle vs Clover '
    'Hill burial conflict is unresolved, and no Holocaust victim is proved a relative (X266).')

_set_place('czestochowa',
    'Polish-Jewish hometown area of Dr. David G. Morton (born Goldstein) and his seven siblings; the family left for America in June 1921. The NUMIDENT SS-5 abstract for Rose S. Jacobs names her birthplace “CZENETOCHOWA”, her parents Israel Goldstein and Hannah Jakubowicz, and a birth date of 23 January 1912 (conflict with 23 February 1912 kept).',
    'Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz raised eight children in the Częstochowa area before the family emigrated to Detroit; Hannah and the eight children sailed on the S.S. '
    'Finland from Antwerp, arriving at Ellis Island on 13 June 1921. The family’s earlier records lie at Piotrków Trybunalski (Israel’s 1873 birth) and Szczekociny and Niedośpielin (the '
    'Jakubowicz–Birencholc marriage and births). In America three sons became Morton, one became Gould, and three kept Goldstein. Unlinked Holocaust candidate clusters in Częstochowa are '
    'research leads only, not proved relatives. JRI-Poland’s index of the Częstochowa registers (1826–1914; index rows only, no images, no parents shown) records the 1901 marriage, act 51, of '
    'GOLDSZTEJN Izrajel and JAKUBOWICZ Chana, and birth rows for their children: Jonas (1902, act 111), Abram Icyk (1905, act 245; candidate for Arthur/Abram Gould), Szyia (1906, act 35; '
    'Seymour), Mordka Dawid (1907, act 587; David G. Morton), Chaim (1910, act 166; Herman) and Sura Rojza (1912, act 96; Rose Sarah Jacobs). The indexed register ends in 1914, so there is no '
    'row for Carl (1917) or Morris (1920). The 26 December 2026 strategy pass adds the NARA AAD NUMIDENT SS-5 abstract for Rose S. Jacobs (SSN 364607642; other name Rose Sarah Goldstein; '
    'X256): birthplace “CZENETOCHOWA, Poland”, date of birth 23 January 1912 — against the family/JRI date 23 February 1912 (Sura Rojza, act 96), a conflict kept — father Israel Goldstein, '
    'mother Hannah Jakubowicz. The 1901 Częstochowa marriage act 51 and the children’s birth acts were still not viewed in this pass (Szukaj w Archiwach Imperva challenge; JRI-Poland '
    'account wall; JewishGen login wall; X266).')

# ===========================================================================
# 8. Sanity assertions
# ===========================================================================
assert people['I016']['father'] == 'I_NunoldJohannes' and people['I026']['father'] == 'I_DietrichJohann'
assert people['I027']['confidence'] == 'high' and people['H_HarrySteinbock']['generation'] == 5
print('C2 integrated: sources', len(c2_sources), 'new people', len(new_people) + 1,
      'new artifacts', len(_new_artifacts), 'new events', len(_new_events))
