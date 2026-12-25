# -*- coding: utf-8 -*-
"""25 December 2026 Justus / Friedenthal / Goitein integration.

Imported by fd_build.py after fd_followup.py. Adds sources X89-X131 (43 sources),
updates the Justus people already in the archive, fixes the Justus-line generation
numbers (George and Madeleine generation 4; Lajos and Friderica generation 5;
Moricz, Nina and the Friedenthal/Goitein grandparents generation 6), adds direct
ancestors, siblings and extended family, and adds places, events and artifacts from:

  research/justus/hungary_followup.md / hungary_followup_findings.json
  research/justus/america_followup.md / america_followup_findings.json

Entry numbers follow the original register images (see the correction note at the
top of hungary_followup.md): George's 1913 Hogyesz birth is entry no. 94
(registered 20 August 1913, born 14 August 1913), and his parents' marriage is
Hogyesz entry no. 34 of 3 November 1912.
"""
from fd_core import people, sources, source_ids, add_person
from fd_people import add_spouse
from fd_places_events import places, events
from fd_artifacts import artifacts

# ---------------------------------------------------------------------------
# 1. New sources X89-X131 (43 sources)
# ---------------------------------------------------------------------------
justus_sources = [
    {'id': 'X89', 'shortTitle': '1950 U.S. Census — Justus household, Seattle, ED 40-274, sheet 75',
     'title': 'United States Census, 1950 — George R. Justus household, 2827 30th Ave W, Seattle, King County, Washington, ED 40-274, sheet 75, lines 6–10',
     'publisher': 'National Archives and Records Administration (1950 Census); NARA image 43290879-Washington-094862-0024',
     'date': '1950-04-14',
     'url': 'https://1950census.archives.gov/iiif/2/1950census%2F43290879-Washington%2F43290879-Washington-094862%2F43290879-Washington-094862-0024.jpg/info.json',
     'type': 'census schedule (original image)', 'reliability': 'primary; original census sheet read directly; ED and street reading partly from handwriting',
     'accessed': '2026-12-25',
     'quote': 'ED 40-274, sheet 75, enumerated April 14, 1950, 2827 30th W. Line 6: Justus, George R., head, W, M, 36, Mar, Hungary, No, 78 hrs, Proprietor, specialty frozen foods, O (own business). Line 7: —, Madeline J., wife, W, F, 33, Mar, Hungary, No, 78 hrs, Proprietor, frozen foods, O. Line 8: —, Martha E., daughter, W, F, 12, Nev, Romania, No. Line 9: —, Peter G., son, W, M, 2, Nev, New York. Line 10: Rengei, Hedwig, maid, W, F, 61, Wd, Austria, No. NARA ED 40-274 definition: “Seattle city – That part (Tract F 1-C-part) Bounded by W. Dravus; 26th Ave. W., W. Fulton, 27th Ave. W.; W. Armour; 32nd Ave. W., W. Barrett, 30th Ave. W.”'},
    {'id': 'X90', 'shortTitle': 'The News Tribune — George R. Justus obituary, 1 Sep 1995',
     'title': '“George R. Justus” — The News Tribune (Tacoma), Friday 1 September 1995, page 30 (obituary clipping)',
     'publisher': 'The News Tribune (Tacoma, Washington); clipping photo on Find a Grave memorial 304447471',
     'date': '1995-09-01',
     'url': 'https://www.findagrave.com/memorial/304447471/george-r-justus',
     'type': 'newspaper obituary', 'reliability': 'family death notice (family-supplied details); text read from the clipping image',
     'accessed': '2026-12-25',
     'quote': '“George R. Justus, age 82, of Federal Way, passed away on Aug. 30, 1995. Born in Hogyesz, Hungary, on Aug. 14, 1913. He resided in King Co. since 1949. He married his wife, Madeleine, on Feb. 28, 1936. Mr. Justus was C.E.O. of Justus Solid Cedar Homes and was C.E.O. of Spring Valley Montessori School. Husband of Madeleine J. Justus; father of Marta Justus Foldi, Dr. Peter G. Justus of Bellevue and Dr. Robert E. Justus of Okanogan Co.; grandfather of Gregory, Christopher, Benjamin, Matthew, Alexander, Katherine, David, and Stephen. Services 2 PM, Sat., Sept. 2, 1995 at WAYSIDE UNITED CHURCH OF CHRIST, 2000 Dash Point Road SW, Federal Way. Arrangements by BONNEY-WATSON Federal Way, 1535 SW Dash Point Road. Remembrances to the American Heart Association or Fred Hutchinson Cancer Research Center.”'},
    {'id': 'X91', 'shortTitle': 'Find a Grave — George R. Justus, memorial 304447471',
     'title': 'Find a Grave Memorial 304447471 — George R Justus (1913–1995), with photograph of the News Tribune obituary clipping',
     'publisher': 'Find a Grave', 'date': 'memorial added 3 August 2026; accessed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/304447471/george-r-justus',
     'type': 'cemetery memorial / obituary clipping', 'reliability': 'user-contributed memorial; burial place recorded as unknown; spouse field derivative',
     'accessed': '2026-12-25',
     'quote': '“George R Justus; Birth 14 Aug 1913 Hungary; Death 30 Aug 1995 (aged 82) Washington, USA; Burial Details Unknown, Specifically: Obituary does not specify; Memorial ID 304447471; Spouse Dr Madeleine Joan Justus 1916–2016 (m. 1936).” Created by contributor “Just~Us Relatives”, added 3 Aug 2026.'},
    {'id': 'X92', 'shortTitle': 'Ellis Island arrival index — Magdalena, Marta and Georges Justus, 1948',
     'title': 'Statue of Liberty–Ellis Island Foundation arrival search — 1948 New York index rows for Magdalena Justus, Marta Justus and Georges Justus',
     'publisher': 'Statue of Liberty–Ellis Island Foundation (FamilySearch-sourced indexes: New York Passenger and Crew Lists 1909, 1925–1958; M1417 Soundex index 1944–1948)',
     'date': '1948 (indexed)',
     'url': 'https://www.ellisisland.org/arrival-search',
     'type': 'passenger-arrival index', 'reliability': 'index rows only; ship, exact date and ages not available; identity of “Georges” probable',
     'accessed': '2026-12-25',
     'quote': 'Magdalena Justus, 1948, New York City — “New York, New York Passenger and Crew Lists, 1909, 1925–1958”, passenger ID 24PR-FMC; also M1417 index 7DH6-6KPZ. Marta Justus, 1948, New York City — same collection, 24PR-FMH; also M1417 7DH6-62MM. Georges Justus, 1948, New York, New York — same collection, QVP8-8XGV. Detail pages returned “Passenger data is not available”; no ship, exact date or ages obtainable. Other 1948 Justus rows (Max, Stephan, John, Paul, Belle) are not linked.'},
    {'id': 'X93', 'shortTitle': 'Hőgyész birth entry no. 94 — György Jusztus, 14 Aug 1913 (George Justus)',
     'title': 'Hungary Civil Registration, 1895–1980 — Hőgyész civil birth register 1913, entry no. 94: György (George) Jusztus, born 14 August 1913, registered 20 August 1913',
     'publisher': 'FamilySearch; Hőgyész polgári születési anyakönyv, 1913, page marked “16.”; ark 6VB9-58Q2 (image attached to George Justus, profile L1LP-WRB)',
     'date': '1913-08-14',
     'url': 'https://familysearch.org/ark:/61903/1:1:6VB9-58Q2',
     'type': 'civil birth register (original image)', 'reliability': 'primary; original register image read directly (entry no. 94 confirmed on the image)',
     'accessed': '2026-12-25',
     'quote': 'Folyó szám 94.; bejegyzés 1913. aug. 20.; születés 1913. aug. 14.; gyermek: György, fiú, izr.; szülők: Jusztus/Jusztusz Lajos, bérkocsis (cabman), izr., 23; Friedenthal Friderika, izr., 22; lakhely Hőgyész. (Entry no. 94; the companion Hungary follow-up report misread it as no. 45 — corrected against the original image.)'},
    {'id': 'X94', 'shortTitle': 'Hőgyész marriage entry no. 34 — Jusztus Lajos & Friderika Friedenthal, 3 Nov 1912',
     'title': 'Hungary Civil Registration, 1895–1980 — Hőgyész marriage register 1912, entry no. 34: Jusztus Lajos and Friedenthal Friderika, 3 November 1912',
     'publisher': 'FamilySearch; Hőgyész izraelita házassági anyakönyv, 1912; arks 6VBM-J5DL (Jusztus Lajos), 6VBM-J567 (Friedenthal Friderika), 6VBM-J5DT (Jusztus Móricz), 6VBM-J56M (Guthmann Nina), 6VBM-J564 (Goitein Verona); image attached to profile L1LP-74H',
     'date': '1912-11-03',
     'url': 'https://familysearch.org/ark:/61903/1:1:6VBM-J5DL',
     'type': 'civil/Jewish marriage register (original image)', 'reliability': 'primary; original register image read directly (entry no. 34 confirmed on the image)',
     'accessed': '2026-12-25',
     'quote': 'Folyó szám 34.; Hőgyész 1912. nov. 3.; vőlegény Jusztus Lajos, bérkocsis (cabman), izr., szül. 1889. szept. 20., lak. Hőgyész; szülei Jusztus Móricz és Guthmann Nina; menyasszony Friedenthal Friderika, izr., szül. 1889. máj. 3., lak. Hőgyész; szülei Friedenthal Rafael és Goitein Verona; tanúk Lazarovics Benő és Friedmann Mór; menyasszony aláírása “Friedenthal Frida”. (Entry no. 34 of 3 November 1912; the companion Hungary follow-up report misread it as 1911 no. 84 — corrected against the original image.)'},
    {'id': 'X95', 'shortTitle': 'Pécs birth entry no. 124 — József Jusztusz, 10 Feb 1918',
     'title': 'Hungary Civil Registration, 1895–1980 — Pécs civil birth register 1918, entry no. 124: József Jusztusz, born 10 February 1918, registered 27 February 1918',
     'publisher': 'FamilySearch; ark 6JB9-C8MY (image attached to Josef Justus, profile L1LP-WTM)',
     'date': '1918-02-10',
     'url': 'https://familysearch.org/ark:/61903/1:1:6JB9-C8MY',
     'type': 'civil birth register (original image)', 'reliability': 'primary; original register image read directly; father’s occupation word read tentatively',
     'accessed': '2026-12-25',
     'quote': 'Folyó szám 124.; bejegyzés 1918. febr. 27.; születés 1918. febr. 10.; gyermek József, fiú, izr.; szülők Jusztusz Lajos (gőzmalmi főügyelő? — steam-mill supervisor, uncertain reading), izr., 28; Friedenthal Friderika, izr., 28; lakhely Pécs, pécsváradi országút 54.'},
    {'id': 'X96', 'shortTitle': 'Online-OFB Hőgyész — János Justus, Lajos, Friderika, György, Lídia Weiß',
     'title': 'Online-OFB, Local heritage book of Hőgyész (Ortsfamilienbuch Hőgyész) — family reports for János Justus (I39988), Lajos Justus (I28582), Friderika Friedenthal (I28583), György Justus (I49815) and Lídia Weiß (I54526)',
     'publisher': 'Thomas Weiland and Beáta Farkas, Arbeitskreis donauschwäbischer Familienforscher e.V. (AKdFF) / Online-OFB',
     'date': 'database updated 21 December 2026; read 25 December 2026',
     'url': 'https://www.online-ofb.de/famreport.php?ofb=hoegyesz&lang=en&ID=I39988',
     'type': 'compiled family book (secondary)', 'reliability': 'compiled secondary source citing records; medium',
     'accessed': '2026-12-25',
     'quote': 'János JUSTUS, b. 01 Mar 1920 Pécs, d. 10 Jun 2013 São Paulo; spouse Lídia WEIß, b. 17 May 1920 Eger, d. 27 May 2005 São Paulo. Parents: Lajos JUSTUS (b. 20 Sep 1889 Hőgyész, d. 1944 Auschwitz) and Friderika FRIEDENTHAL (b. 03 May 1889 Mucsi, d. Jul 1944 Auschwitz). Siblings: György (b. 14 Aug 1913 Hőgyész, d. 30 Aug 1995 Federal Way), Ferenc (b. 19 Mar 1915 Hőgyész, d. 21 Nov 2003 Budapest), József (b. 10 Feb 1918 Pécs, d. 28 Jul 1976 Haifa). Lajos and Friderika married 03 Nov 1912 Hőgyész.'},
    {'id': 'X97', 'shortTitle': 'Online-OFB Hőgyész — Moritz Justus, Nina Guthmann and their eleven children',
     'title': 'Online-OFB, Local heritage book of Hőgyész — Moritz Justus (I28149), Nina Guthmann (GGP4-9SX family) and their children; Friedenthal surname list',
     'publisher': 'Thomas Weiland and Beáta Farkas (AKdFF) / Online-OFB',
     'date': 'database updated 21 December 2026; read 25 December 2026',
     'url': 'https://www.online-ofb.de/famreport.php?ofb=hoegyesz&lang=en&ID=I28149',
     'type': 'compiled family book (secondary)', 'reliability': 'compiled secondary source; medium; three sisters corroborated by Yad Vashem',
     'accessed': '2026-12-25',
     'quote': 'Moritz JUSTUS (I28149), b. 13 Jan 1858 Hőgyész, d. 24 Mar 1929; “Kleinhändler; Mietwageninhaber, Lohnkutscher”; also called Moritz Justitz; married Nina GUTHMANN (b. 29 Mar 1856 Hőgyész, d. 16 Jul 1935 Hőgyész) on 12 Dec 1882 in Hőgyész. Children: Etel (2 Apr 1884–2 Dec 1942, m. Josef Ungar 1902); Berta/Blanka (29 Sep 1885–15 Aug 1944 Auschwitz, m. Ludwig Fürst 1907); Charlotte/Sarolta (9 Jan 1887–Auschwitz, m. Josef/Eugenio Deutsch 1909); Armin (16 Jun 1888–); Lajos (20 Sep 1889); Adolf (26 Jan 1893–); Miksa (24 Apr 1894–; textile merchant; wife Elisabeth Weiß; children Zsuzsanna b. 25 Oct 1922, Terézia b. 11 Apr 1924, György b. 1929; second wife Margit Linksz); Josef (16 Sep 1895–16 Jul 1916 Hodonin); Salamon (22 Feb 1897–); Paula (14 Jun 1898–15 Aug 1944 Auschwitz, m. Simon Fürst 1919, Dombóvár); Imre (9 Aug 1902–Boldyrevka, Russia).'},
    {'id': 'X98', 'shortTitle': 'Online-OFB Hőgyész — Rafael Friedenthal, Verona Goitein and the other György',
     'title': 'Online-OFB, Local heritage book of Hőgyész — Rafael Friedenthal, Verona Goitein, the Friedenthal surname list and the same-name cousin György Justus (I49774)',
     'publisher': 'Thomas Weiland and Beáta Farkas (AKdFF) / Online-OFB',
     'date': 'database updated 21 December 2026; read 25 December 2026',
     'url': 'https://www.online-ofb.de/famreport.php?ofb=hoegyesz&lang=en&ID=I49774',
     'type': 'compiled family book (secondary)', 'reliability': 'compiled secondary source; medium; dates partly low',
     'accessed': '2026-12-25',
     'quote': 'Rafael FRIEDENTHAL (b. 1836 Bonyhád; d. 1913 Kecskemét) and Verona GOITEIN (b. 5 Feb 1846 Hőgyész; d. 1920 Kecskemét). Same-name cousin: György JUSTUS (I49774), b. 9 Feb 1913 Hőgyész, son of Jakob Jonathan JUSTUS (b. 6 Sep 1870 Szakadát) and Theresia KOHN (b. 13 May 1880 Kurd), brother of Imre (b. 1910; Yad Vashem 5287727 labour battalion, mother Terez née Kohn, missing at Boldyrevka) — a nephew, not Lajos’s brother Imre (b. 1902). Hőgyész Friedenthal surname list has only nine individuals (Adolf, Agnes b. 1934 d. 1944 Auschwitz, Friderika, Ignaz, Karl b. 1901, Mina, Rafael, Saul, Wilhelm b. 1857); no Friedenthal emigration to America found.'},
    {'id': 'X99', 'shortTitle': 'FamilySearch tree — Janos Justus (L1LP-D5F)',
     'title': 'FamilySearch public tree JSON — Janos Justus (L1LP-D5F)',
     'publisher': 'FamilySearch', 'date': 'accessed 25 December 2026',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/persons/L1LP-D5F',
     'type': 'user-contributed public tree', 'reliability': 'shared tree; corroborated by OFB and press for death and burial; no civil record naming his parents read',
     'accessed': '2026-12-25',
     'quote': 'birthDate +1920-03-01, birthPlace “Pécsi járás, Baranya, Hungria”; deathDate +2013-06-10 São Paulo; burialDate +2013-06-11 “Cemitério Israelita do Butantã, São Paulo”; alternate name “Janos Juzstuzs”; spouse Lídia (GZ8R-VBW); children Julianne (b. 1943 Budapest) and Catarina (b. 1953 São Paulo), unpublished; sources: Find a Grave Index (X7BD-DS6X); “Brasil, São Paulo, Registro Civil, 1925–1995” (6X8S-MTFX as “Jams Justos”; WHTS-HSPZ).'},
    {'id': 'X100', 'shortTitle': 'Brazilian press — Janos/Jano Justus and Roberto Justus (UOL, O Globo, Revista Quem)',
     'title': 'Brazilian press on Janos/Jano Justus and Roberto Justus — UOL (11 June 2013), O Globo (2 September 2024), Revista Quem (14 June 2025)',
     'publisher': 'UOL Celebridades; O Globo; Revista Quem',
     'date': '2013-06-11; 2024-09-02; 2025-06-14',
     'url': 'https://celebridades.uol.com.br/noticias/redacao/2013/06/11/pai-de-roberto-justus-morre-aos-92-anos.htm',
     'type': 'newspaper / magazine reporting', 'reliability': 'public secondary press; no parents’ names and no mention of Hőgyész',
     'accessed': '2026-12-25',
     'quote': 'UOL: “O pai do empresário Roberto Justus, Jano, morreu aos 92 anos na última segunda-feira (10)… O velório começou nesta terça, às 9h, no Cemitério Israelita do Butantã. O sepultamento ocorrerá ao meio dia, no mesmo local… Jano Justus deixa, além de Roberto, mais duas filhas: Julianne e Catarina. Engenheiro e também empresário, Jano veio da Hungria para o Brasil com a mulher, Lídia, após a Segunda Guerra Mundial.” Revista Quem quoting Fabiana Justus: “Lidia e Janos Justus… Eles eram húngaros, fugiram da Europa durante a Segunda Guerra Mundial e vieram para o Brasil… Ele faleceu em 2013, aos 92 anos.”'},
    {'id': 'X101', 'shortTitle': 'Roberto Justus memoir excerpt and Wikipedia — flight via Paris, São Paulo 1952',
     'title': 'Roberto Justus, Construindo uma vida (book excerpt, SlideShare) and Wikipedia “Roberto Justus” — the family’s flight via Paris and arrival in São Paulo',
     'publisher': 'Roberto Justus / SlideShare; Wikipedia (Portuguese)',
     'date': 'accessed 25 December 2026',
     'url': 'https://pt.wikipedia.org/wiki/Roberto_Justus',
     'type': 'memoir excerpt / encyclopedia biography', 'reliability': 'public memoir and encyclopedia; the Janos–Roberto relationship is probable, not a civil record',
     'accessed': '2026-12-25',
     'quote': 'Book excerpt: in 1948 his father, then about 30, fled Hungary via Paris with his wife Lídia, his mother-in-law Helena and his elder daughter Julianne; “Em 1952, já em São Paulo, meu pai acabaria montando uma nova construtora em sociedade com Lucas Nogueira Garcez…”. Wikipedia: Roberto Luiz Justus, b. 30 April 1955, São Paulo, businessman and television presenter, son of Hungarian-Jewish immigrants Janos and Lídia Justus.'},
    {'id': 'X102', 'shortTitle': 'FamilySearch tree — Josef Justus (L1LP-WTM) and Ferenc Justus (L1LP-6Y2)',
     'title': 'FamilySearch public tree JSON — Josef Justus (L1LP-WTM) and Ferenc Justus (L1LP-6Y2)',
     'publisher': 'FamilySearch', 'date': 'accessed 25 December 2026',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/persons/L1LP-WTM',
     'type': 'user-contributed public tree', 'reliability': 'shared tree; death dates and Josef’s marriage rest on the tree only',
     'accessed': '2026-12-25',
     'quote': 'Josef: b. 10 Feb 1918 Pécs; d./buried 28 Jul 1976 Haifa, Israel; marriage 13 Nov 1938 Budapest; source “Jusztusz József, Hungary Civil Registration, 1895–1980” (6JB9-C8MY). Ferenc: b. 19 Mar 1915 Hőgyész; d. 21 Nov 2003 Budapest; source “Jusztusz Ferenc, Hungary Civil Registration, 1895–1980” (6YBD-6YVM).'},
    {'id': 'X103', 'shortTitle': 'FamilySearch tree — Frederika Friedenthal, Lajos Justus, Móricz Jusztusz, Nina Guthmann',
     'title': 'FamilySearch public tree JSON — Frederika Friedenthal (GSFG-BCL), Lajos Justus (L1LP-74H), Móricz Jusztusz (GGP4-SLG) and Nina Guthmann (GGP4-9SX)',
     'publisher': 'FamilySearch', 'date': 'accessed 25 December 2026',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/persons/GSFG-BCL',
     'type': 'user-contributed public tree', 'reliability': 'shared tree; birth dates conflict with the 1912 marriage entry',
     'accessed': '2026-12-25',
     'quote': 'Frederika Friedenthal: b. 1 May 1889 Mucsi, d. about July 1944 Auschwitz; parents Rafael Friedenthal (1836–1913) and mother (d. 1920 Kecskemét); attached Hungary civil-registration sources 6YBD-6YVS, 6VBM-J567, 6VB9-58QR. Lajos: b. 12 September 1889 Hőgyész, d. about 1944; parents Móricz Jusztusz and Nina Guthmann; four sons George (1913), Ferenc (1915), Josef (1918), Janos (1920).'},
    {'id': 'X104', 'shortTitle': 'FamilySearch tree — George Justus (L1LP-WRB) and attached source citations',
     'title': 'FamilySearch public tree JSON — George Justus (L1LP-WRB) and attached source citations',
     'publisher': 'FamilySearch', 'date': 'accessed 25 December 2026',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/persons/L1LP-WRB',
     'type': 'user-contributed public tree', 'reliability': 'shared tree; naturalization image login-restricted (HTTP 403) and not read',
     'accessed': '2026-12-25',
     'quote': 'Sources: “George Robert Justus, Washington Naturalization Records, 1850–1994” (ark 6ZRF-S1XC; image restricted); “Jusztus György, Hungary Civil Registration, 1895–1980” (6VB9-58Q2); “George R Justus, Estados Unidos, índice de mortalidade da seguridade social” (JT4M-5ZS). Profile b. 14 Aug 1913 Hőgyész; d. 30 Aug 1995 Federal Way; burial place “Federal Way” (no cemetery or source); parents Lajos Justus and Frederika Friedenthal.'},
    {'id': 'X105', 'shortTitle': 'Sortedbyname — Friedenthal transcript of George R. Justus’s SS-5 / NUMIDENT',
     'title': 'Sortedbyname, “Friedenthal Family History” — derivative transcript of George R. Justus’s Social Security NUMIDENT and Form SS-5',
     'publisher': 'sortedbyname.com (derivative transcript)',
     'date': 'Form SS-5 dated October 1949; accessed 25 December 2026',
     'url': 'https://sortedbyname.com/letter_f/friedenthal/index_2.html',
     'type': 'derivative transcript (SS-5 / NUMIDENT)', 'reliability': 'derivative web transcript; direct fetch returned HTTP 403, text from search-engine snippet; original SS-5 not inspected',
     'accessed': '2026-12-25',
     'quote': '“FRIEDENTHAL, FRIDERIKA, (mother); and LOUIS JUSTUS, had a son, GEORGE R JUSTUS, also known as GEORGE ROBERT JUSTUS, Social Security number 532-30-4770 (indicating Washington), who was born 14 August 1913, in HOGYESZ, Hungary, and died 30 August 1995, Death residence: Zip Code 98003-7423… Sources: 1. NUMIDENT Death Record dated 9 September 1995; 2. Form SS-5 67270600190 dated October 1949; 3. Death Master File…”'},
    {'id': 'X106', 'shortTitle': 'Madeleine Joan Justus obituary (2016) and Find a Grave 173752386',
     'title': 'Madeleine Joan Justus obituary (The Seattle Times, 5 June 2016; News Tribune variant), reproduced on Find a Grave memorial 173752386',
     'publisher': 'The Seattle Times / Legacy.com; Find a Grave memorial 173752386',
     'date': '2016-06-05',
     'url': 'https://www.findagrave.com/memorial/173752386/madeleine-joan-justus',
     'type': 'obituary / memorial', 'reliability': 'family obituary; the Boeing “first wind tunnel” sentence is family narrative, not independently verified',
     'accessed': '2026-12-25',
     'quote': '“At the end of the Second World War, she moved to New York City with her family in 1948. Because of an opportunity for her husband George to work with Boeing on their first wind tunnel, the family moved to Seattle where Madeleine started what became the first private Montessori School in the Pacific Northwest in 1951… She died in her 100th year of life on May 3, 2016… survived by sons Peter (Sheila) and Robert (Eugenie)…” Memorial fields: birth 2 October 1916 Oradea; death 3 May 2016 Federal Way; burial unknown.'},
    {'id': 'X107', 'shortTitle': 'Ancestry hint block on Find a Grave 173752386 (Madeleine Justus)',
     'title': 'Ancestry automated hint block on Find a Grave memorial 173752386 (Madeleine Joan Justus)',
     'publisher': 'Ancestry / Find a Grave',
     'date': 'accessed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/173752386/madeleine-joan-justus',
     'type': 'automated database hint', 'reliability': 'hints only; record pages paywalled and not read; the census thumbnail ID matches NARA’s image independently',
     'accessed': '2026-12-25',
     'quote': '“Records on Ancestry: Washington, U.S., Petitions for Naturalization, 1860–1991 (thumbnail 31886_1421012669_0083-01203); 1950 United States Federal Census (thumbnail 43290879-Washington-094862-0024); U.S., City Directories, 1822–2026; Washington, U.S., Death Records, 1907–2017.”'},
    {'id': 'X108', 'shortTitle': 'Yad Vashem — Paula, Blanka and Sarolta Jusztus; Imre Jusztusz (Nevek)',
     'title': 'Yad Vashem names records — Paula Fuerst née Jusztus (13449901 / 5823295), Blanka Fuerst née Jusztus (13750699 / 5828836), Sarolta Deutsch née Iusztusz (1902212) and Imre Jusztusz (5287727)',
     'publisher': 'Yad Vashem, Hall of Names / Central Database of Shoah Victims’ Names',
     'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/13449901',
     'type': 'Holocaust victims lists and testimony', 'reliability': 'list/testimony entries read on Yad Vashem; high confidence that the records say so, not civil records',
     'accessed': '2026-12-25',
     'quote': 'Paula Fuerst née Jusztus, b. Hőgyész 1898, lived Dombóvár, murdered Auschwitz 1944; father Mor, mother Nina née Guttmann, husband Simon. Blanka Fuerst née Jusztus, b. 1885, resident Nagykónyi, murdered Auschwitz 1944; father Mor, mother “Lina” née Gutmann, husband Lajos. Sarolta Deutsch née Iusztusz, b. Hőgyész, husband Eugenio, resident Hőgyész, murdered Auschwitz (Page of Testimony by daughter Arpad Deri Deutsch). Imre Jusztusz, b. 1910 Hőgyész to Terez née Kohn, forced-labour battalion, missing at Boldyrevka (a nephew of Lajos, not Lajos’s brother Imre b. 1902).'},
    {'id': 'X109', 'shortTitle': 'Washington Digital Newspapers — “Justus Cedar Homes” hits (1975–1978)',
     'title': 'Washington Digital Newspapers search results for “Justus Cedar Homes” (Suburban Times, 17 December 1975, p. 21; 21 June 1978, p. 13; 9 August 1978, p. 13)',
     'publisher': 'Washington Digital Newspapers', 'date': '1975–1978; searched 25 December 2026',
     'url': 'https://washingtondigitalnewspapers.org/',
     'type': 'newspaper search result', 'reliability': 'routine business/personal mentions only, no biographical content',
     'accessed': '2026-12-25',
     'quote': 'Results 1 to 3 of 3 for “Justus Cedar Homes”: Suburban Times, 17 December 1975, p. 21; 21 June 1978, p. 13; 9 August 1978, p. 13.'},
    {'id': 'X110', 'shortTitle': 'FamilySearch tree — Rafael, Gábor Bano, Verona Goitein, Goitein–Teller family, Adolfine Rubin',
     'title': 'FamilySearch public tree JSON — Rafael Friedenthal (L1LG-VHY, unpublished), Gábor Friedenthal Bano (L1LG-B9M), Verona Goitein (L1LP-3B4), Herman Goitein (L1LP-W2V), Sarolta Teller (L1LP-9WD), Adolfine Rubin (G1CL-33S) and Salomon Goitein (GSS5-GL8)',
     'publisher': 'FamilySearch', 'date': 'accessed 25 December 2026',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/persons/L1LP-3B4',
     'type': 'user-contributed public tree', 'reliability': 'shared tree; marriage dates and some children rest on the tree only',
     'accessed': '2026-12-25',
     'quote': 'Tree relationships: Rafael Friedenthal (1836–1913) and Verona Goitein (b. 5 Feb 1846–1920; or b. c. 1840) parents of Frederika Friedenthal and (per tree) Herman Ermanno, Helen, Helena and Gabor Friedenthal Bano (b. 22 Aug 1888; arrived New York 25 Sep 1956 as “Bano Gabor”). Verona listed as a child of Herman Goitein and Sarolta Teller; Benedek Goitein (22 Aug 1843–6 Aug 1921), watchmaker, listed as their son and Verona’s brother. Adolf Rubin (1834–1880) married Verona Goitein 31 Mar 1868 Hőgyész; daughter Adolfine Rubin (1871–1927). Rafael and Verona married 23 May 1880 Hőgyész (tree only; register not seen).'},
    {'id': 'X111', 'shortTitle': 'Budapest marriage entry no. 1644 — Jusztusz Ferenc & Billitzer Etelka, 17 Dec 1940',
     'title': 'Hungary Civil Registration, 1895–1980 — Budapest civil marriage register 1940, entry no. 1644: Jusztusz Ferenc and Billitzer Etelka, 17 December 1940',
     'publisher': 'FamilySearch; arks 6YBD-6YV9 (Jusztus Lajos), 6YBD-6YVS (Friedenthal Frida), 6YBD-6YVM (Jusztusz Ferenc); image attached to profile L1LP-74H i/0',
     'date': '1940-12-17',
     'url': 'https://familysearch.org/ark:/61903/1:1:6YBD-6YVM',
     'type': 'civil marriage register (original image)', 'reliability': 'primary; original register image read directly; medium for two addresses and one witness signature',
     'accessed': '2026-12-25',
     'quote': 'Folyószám 1644; Budapest 1940 dec. 17.; vőlegény Jusztusz Ferenc, építési rajzoló (construction draftsman), izr., szül. Hőgyész (Tolna m.) 1915. marc. 19., lak. Budapest IV. Rákóczi út 60.; szülei Jusztus Lajos és Friedenthal Frida; menyasszony Billitzer Etelka, izr., szül. Debrecen 1916. aug. 2.; szülei Billitzer Jónás és Krausz Julianna (prob.); tanúk Jusztus Lajos (Budapest IV. Rákóczi út 40.) és Billitzer Dezső. The witness signature appears to read “Jusztusz János” although the column names Jusztus Lajos; treated as probable. A handwritten note dated 1950 at the foot of the page was not reliably read.'},
    {'id': 'X112', 'shortTitle': 'Kecskemét death entry no. 1028 — Rafael Friedenthal, 15 Nov 1913',
     'title': 'Hungary Civil Registration, 1895–1980 — Kecskemét civil death register 1913, entry no. 1028: Friedenthal Rafael, died 15 November 1913, registered 16 November 1913',
     'publisher': 'FamilySearch; entry indexed under “Goitein Friedenthal Verona”, ark 6JSZ-WBD4; image attached to profile L1LP-3B4 i/0',
     'date': '1913-11-15',
     'url': 'https://familysearch.org/ark:/61903/1:1:6JSZ-WBD4',
     'type': 'civil death register (original image)', 'reliability': 'primary; original register image read directly; occupation phrase and address partly uncertain',
     'accessed': '2026-12-25',
     'quote': 'Folyó szám 1028.; bejegyzés 1913. nov. 16.; halálozás 1913. nov. 15. d.e. ½3 óra; Friedenthal Rafael, “v. ö. kereskedő” (retired merchant), izr., Kecskemét V. Kurucz körút (?) 9.; 77 éves (b. c. 1836); felesége Goitein Verona; szülei néhai Friedenthal Lajos és néhai Mandel Róza; halál oka aggkori kimerülés…'},
    {'id': 'X113', 'shortTitle': 'Kecskemét marriage entry no. 344 — Ignác Friedenthal & Matilda Berger, 1902',
     'title': 'Kecskemét civil marriage register 1902, entry no. 344: Friedenthal Ignác and Berger Matilda, 4 November 1902',
     'publisher': 'FamilySearch; source image for unpublished profile L1LG-VHY (Rafael Friedenthal), i/2; no public ark title',
     'date': '1902-11-04',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/sources/L1LG-VHY/images/i/2/image.jpg',
     'type': 'civil marriage register (original image)', 'reliability': 'primary; original register image read directly; medium for mother’s given name and addresses; identification of the father with Friderika’s father probable',
     'accessed': '2026-12-25',
     'quote': 'Kecskemét, 4 November 1902, no. 344. Groom: Friedenthal Ignác, szatócs (grocer), izr., b. Bátaszék, Tolna megye, 25 July 1875; father Friedenthal Rafael, szatócs, Mucsi, Tolna megye; mother “néhai Friedenthal Rafaelné született Braun Natália” (the late wife of Rafael Friedenthal, née Natália Braun; given name read tentatively). Bride: Berger Matilda, izr., b. 9 October 1880, Bánfalva (?), Békés megye; father Berger Sámuel, day-labourer; mother’s name not fully read.'},
    {'id': 'X114', 'shortTitle': 'Budapest death entry no. 90 (1927) — Adolfine Rubin Taubmann',
     'title': 'Hungary Civil Registration, 1895–1980 — Budapest VI district civil death register 1927, entry no. 90: Taubmann Zoltánné, née Rubin Adolfine, died 7 January 1927',
     'publisher': 'FamilySearch; entry “Goitein Veronika in entry for Rubin Adolfin”, ark 6XSF-5QV1; image attached to profile L1LP-3B4 i/2',
     'date': '1927-01-07',
     'url': 'https://familysearch.org/ark:/61903/1:1:6XSF-5QV1',
     'type': 'civil death register (original image)', 'reliability': 'primary; original register image read directly; medium for a few small fields',
     'accessed': '2026-12-25',
     'quote': 'Folyó szám 90.; bejegyzés 1927. jan. 11.; halálozás 1927. jan. 7.; Taubmann Zoltánné, née Rubin Adolfine, Kecskemét; izr., 56 éves (b. c. 1871); férje Taubmann Zoltán; szülei néhai Rubin Adolf és néhai Goitein Veronika.'},
    {'id': 'X115', 'shortTitle': 'Budapest death entry no. 1202 (1921) — Benedek Goitein, watchmaker',
     'title': 'Budapest VI district civil death register 1921, entry no. 1202: Goitein Benedek, watchmaker, died 6 August 1921',
     'publisher': 'FamilySearch; source image attached to profiles L1LP-9WD (Sarolta Teller) and L1LP-W2V (Herman Goitein), i/1; page 203',
     'date': '1921-08-06',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/sources/L1LP-9WD/images/i/1/image.jpg',
     'type': 'civil death register (original image)', 'reliability': 'primary; original register image read directly; age 73 conflicts with the tree’s birth year 1843',
     'accessed': '2026-12-25',
     'quote': 'Folyó szám 1202.; bejegyzés 1921. aug. 7.; halálozás 1921. aug. 6. d.u. 7 óra; Goitein Benedek, órasműves (watchmaker), izr., Budapest VII. Murányi u. 30.; 73 éves (c. 1848; tree says b. 22 Aug 1843); felesége Goitein Netti; szülei néhai Goitein Ármin és néhai Teller Sarolta; halál oka tüdőlob (pneumonia).'},
    {'id': 'X116', 'shortTitle': '1956 passenger list — s.s. Queen Elizabeth, “Bano Gabor”, New York 25 Sep 1956',
     'title': 'U.S. passenger list — s.s. Queen Elizabeth, Southampton 20 September 1956, arriving New York 25 September 1956: lines 11–12, “Bano Gabor” and “Bano Gruner A.”',
     'publisher': 'U.S. Customs and Immigration Service, List of In-bound Passengers; FamilySearch image attached to profile L1LG-B9M, i/2',
     'date': '1956-09-25',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/sources/L1LG-B9M/images/i/2/image.jpg',
     'type': 'passenger list (original image)', 'reliability': 'primary for the arrival; identity with Gabor Friedenthal Bano (b. 1888), son of Rafael and Verona per tree, probable only',
     'accessed': '2026-12-25',
     'quote': 'Line 11: “BANO Gabor”, 540 Park Avenue, New York 21, N.Y., U.S. passport 523991, place of birth Hungary. Line 12: “BANO Gruner A.”, address as above, passport 523339, born Hungary. Queen Elizabeth from Southampton, 20 September 1956, arriving New York 25 September 1956.'},
    {'id': 'X117', 'shortTitle': 'Goitein collateral — 1882 marriage (Ignácz) and 1945 death entry 780 (Farkas)',
     'title': 'FamilySearch source images for profile GSS5-GL8 (Salomon Goitein) — 1882 marriage entry (Goitein Ignácz) and Budapest 1945 death entry 780 (Goitein Farkas)',
     'publisher': 'FamilySearch; images i/0 and i/1',
     'date': '1882; 1945',
     'url': 'https://ancestors.familysearch.org/service/tree/tree-data/published/sources/GSS5-GL8/images/i/0/image.jpg',
     'type': 'civil/Jewish register images', 'reliability': 'primary images read in the Hungary pass; collateral Goitein material, not needed for the direct line',
     'accessed': '2026-12-25',
     'quote': '1882 “Házasulási anyakönyv”, p. 125, entry 2: Goitein Ignácz, merchant, age 30, father Goitein Salamon (bride not read reliably). Budapest VI death register 1945, entry 780: Goitein Farkas, merchant, Budapest VII. Németh u. 36, izr., 86 years, widower, parents néhai Goitein Salamon and néhai Fischer Netti, died late March 1945. Indicates the tree’s Salomon Goitein (b. 1826) had a wife Netti Fischer and a son Farkas (b. c. 1859); not part of the direct line.'},
    {'id': 'X118', 'shortTitle': 'Yad Vashem — Janos Iustus survivor page (15931682 / 16855450)',
     'title': 'Yad Vashem names record — Janos Iustus, post-war survivor page (item 15931682; displayed URL /en/names/16855450)',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/16855450',
     'type': 'Holocaust testimony/survivor record', 'reliability': 'testimony record; high confidence that the record says so',
     'accessed': '2026-12-25',
     'quote': '“Janos Iustus”: prior to WWII he lived in Harc, Hungary; status: alive post war; father Lajos (“Laiosh”), mother Friderica (“Frederika”); permanent residence Harc, Tolna, Hungary; post-war location Brazil; source “Pages of Testimony Names Memorial Collection”. Two identical entries are listed (Record 1, Record 2).'},
    {'id': 'X119', 'shortTitle': 'Yad Vashem — Ferenc Jusztusz (10264669): labour battalion, DEGOB survivor card, photograph',
     'title': 'Yad Vashem names record — Ferentz/Ferenc Jusztusz (item 10264669: labour-battalion record 5287725, DEGOB survivor card 7491654, photograph 14069703)',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/10264669',
     'type': 'Holocaust testimony/survivor record', 'reliability': 'list and survivor-card entries; “missing” and “survived” conflict kept',
     'accessed': '2026-12-25',
     'quote': 'Labour-battalion list (item 5287725, “Nevek – Victims of Hungarian Labour Battalions”): date of birth 19/03/1915; place of birth Hőgyész, Hungary; mother’s first name Frida; mother’s maiden name Friedenthal; forced labour battalion, unit 101/52 TMSZ; status missing. DEGOB card file of survivors who returned, 1945–46 (item 7491654): Ferencz Jusztusz, b. 1915 Hőgyész, mother Frida, profession builder, “survived”. Photograph (item 14069703): Hall of Names photo, archival signature 15000/14069703, digital file p244656.'},
    {'id': 'X120', 'shortTitle': 'Yad Vashem monument lists — Lajos Jusztusz (9330971) and Frida Jusztusz (9330972)',
     'title': 'Yad Vashem monument-list entries — Lajos Jusztusz (item 9330971) and Frida Jusztusz née Friedenthal (item 9330972)',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/9330972',
     'type': 'Holocaust monument list', 'reliability': 'monument-inscription list; not a transport list; the 1893 birth year for Frida conflicts with 1889',
     'accessed': '2026-12-25',
     'quote': 'Lajos Jusztusz, b. 1889 Hőgyész, d. 1944, murdered; source collection “Photographs of the main monument to the Jews of Hungary who perished, 1941–1945” / “List of murdered persons”. Frida Jusztusz née Friedenthal, born 1893, maiden name Friedenthal, spouse Lajos, d. 1944, murdered; same collection.'},
    {'id': 'X121', 'shortTitle': 'Yad Vashem — unlinked Hőgyész Jusztusz cluster (Rachel, Imre Yaakov, Mária, Judit, Sándor, Jenő, Béla, Bella, Győző Viktor)',
     'title': 'Yad Vashem Hőgyész Jusztusz cluster — probably related but not linked: Rachel (13427062), Imre Yaakov (13427064), Mária Miriam (13427065), Judit (13427066), Sándor (11104971), Jenő (11103460), Béla (7491639), Bella (15829220), Győző Viktor (13574168) and search-list names',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/13427062',
     'type': 'Holocaust victims database cluster', 'reliability': 'unlinked research leads only; no record names Lajos, Móricz or Nina',
     'accessed': '2026-12-25',
     'quote': 'No record in this cluster names Lajos, Móricz or Nina, so none proves a relationship to George’s family. Rachel Jusztusz, b. 1877, widow of Hermann, Hőgyész, murdered Auschwitz 08/07/1944 (PoT by Erika Ben Mordechay). Imre Yaakov Jusztusz, b. 1902 Hőgyész, mother Teréz née Kohn, wife Mária Miriam, in Boldyrevka, murdered; Mária Miriam (b. 1905) and Judit (b. 1930, daughter of Imre Yaakov and Mária Miriam) murdered Auschwitz 08/07/1944. Béla Jusztusz, b. 1899 Hőgyész, mother Berta, tailor, survived (DEGOB 7491639). Sándor Jusztusz, b. 22/02/1897, waiter, Budapest VII, survived (11104971). Jenő Jusztusz, b. 31/08/1900, rubber repairer, survived (11103460). Bella Jusztusz, b. 13/01/1901, on the Auschwitz→Stutthof transport of 14 August 1944 (15829220) — not certainly the same as Erzsébet Beila (b. 1893). Győző Viktor Justus/Jusztusz, b. 27/02/1928 Budapest, son of Sándor and Elisabet, d. Mauthausen 1944 (13574168). Also seen, not opened: Tibor (b. 1917 Budapest), László (b. 1903 Dombóvár), György (b. 1919 Pécs), Beila (b. 1908 Hőgyész).'},
    {'id': 'X122', 'shortTitle': 'Yad Vashem — Miksa Justus’s household: Erzsébet Beila (13427094), Zsuzsanna, Terezia, György, Edit; Béla (7491639)',
     'title': 'Yad Vashem records for Miksa Justus’s household — Erzsébet Beila Jusztusz née Weiss (13427094), Zsuzsanna (16756113), Terezia (16756116), György (13427061), Edit (13427063) and Béla Jusztusz (7491639)',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/13427094',
     'type': 'Holocaust testimony and transport lists', 'reliability': 'testimony/transport lists; parent-name conflict with OFB kept',
     'accessed': '2026-12-25',
     'quote': 'Erzsébet Beila Jusztusz née Weiss, b. 1893, husband Miksa, lived Hőgyész (during war “Hőgyész, Ghetto”), murdered Auschwitz 08/07/1944; PoT by Chana Hana Vais Weiss (acquaintance). Zsuzsanna Jusztusz, b. 25/10/1922 Hőgyész, and Terezia Jusztusz, b. 11/04/1924 Hőgyész, on the transport of mainly Hungarian Jews deported from Auschwitz to Stutthof on 14 August 1944. György Jusztusz, b. 1929 Hőgyész, son of Béla and Beila, Hőgyész ghetto, d. Mauthausen 31/03/1945; Edit Jusztusz, b. 1931 Hőgyész, daughter of Béla and Beila, Hőgyész ghetto, d. Auschwitz 08/07/1944. Béla Jusztusz, b. 1899 Hőgyész, mother Berta, tailor, survived (DEGOB 7491639). Conflict: the OFB names the father as Miksa and lists Zsuzsanna, Terézia and György as his children; Yad Vashem’s György and Edit records say “Béla and Beila”.'},
    {'id': 'X123', 'shortTitle': 'Yad Vashem — Friedenthal and in-law records (Margit, Károly, Gyula Weisz, Iren Stern)',
     'title': 'Yad Vashem records for Friedenthal and in-law families — Margit Friedenthal née Gerofi (13513381 / 5790333), Károly Friedenthal (7271023), Gyula Weisz (13926972 / 1229999), Iren Stern née Schvarcz (1260324)',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/13926972',
     'type': 'Holocaust testimony and victim lists', 'reliability': 'entries read on Yad Vashem; the Hőgyész Friedenthal cluster is an unlinked lead',
     'accessed': '2026-12-25',
     'quote': 'Margit Friedenthal née Gerofi, b. 23/06/1900 Szekszárd, parents Lipót Gerofi and Janka née Weisz, husband Károly, lived Hőgyész, d. Auschwitz 07/07/1944. Károly Friedenthal, b. 1901 Kereki, mother Gizella, married, lived Szekszárd, survived. Gyula Weisz, b. 26/12/1894 Eger, father József, mother Lea, wife Helen, lived Budapest, d. Felixdorf, Austria, 1945; Page of Testimony submitted by daughter Lidia Justus. Iren Stern née Schvarcz, b. Miskolc, parents Jacab and Regina, husband Andor, lived Paris, d. Auschwitz; submitted by niece Lidia Justus. Search-list only: Agnes Friedenthal, b. 1934 Hőgyész, murdered. Nothing links this Hőgyész Friedenthal cluster to Rafael Friedenthal’s line; unlinked leads only.'},
    {'id': 'X124', 'shortTitle': '“Zsidó hitközségek” (1929) — Hőgyész mother community, 284 souls, rabbi Goitein',
     'title': '“Zsidó hitközségek” (Magyar Zsidó Lexikon data) — Hőgyész anyahitközség entry',
     'publisher': 'Magyar Zsidó Lexikon (1929 data); real-eod.mtak.hu PDF',
     'date': '1929 (data)',
     'url': 'https://real-eod.mtak.hu/19147/1/01_019_1.pdf',
     'type': 'reference work (1929 communal statistics)', 'reliability': 'reference work; high for the printed figures',
     'accessed': '2026-12-25',
     'quote': 'Hőgyész (Tolna megye) orthodox anyahitközség (mother community), 284 souls; president Gottlieb Lajos; registrar rabbi Goitein Salamon; district included Csibrák, Dúzs, Hőgyész, Kalaznó, Kéty, Medina, Mucsi, Mirga, Felső-Nána, Kis-Tormás, Varsád.'},
    {'id': 'X125', 'shortTitle': '“Magyarországi zsidó anyakönyvek” repertory — district no. 165, Hőgyész',
     'title': '“Magyarországi zsidó anyakönyvek” repertory — Israelite registration district no. 165, Hőgyész (1885–86 list)',
     'publisher': 'real-eod.mtak.hu PDF', 'date': '1885–86 list',
     'url': 'https://real-eod.mtak.hu/19164/1/768_671.pdf',
     'type': 'reference work (register repertory)', 'reliability': 'reference work',
     'accessed': '2026-12-25',
     'quote': 'Registration district no. 165, Hőgyész (Tolna): president Engelmann Ármin, registrar “Goiten E. M.” (Rabbi Elijahu Menahem Goitein), 1885–86 list.'},
    {'id': 'X126', 'shortTitle': 'MILEV register inventory — Hőgyész births 1841–1895, marriages 1842–1895, deaths 1842–1895',
     'title': 'MILEV (Hungarian Jewish Museum and Archives) register inventory, 22 March 2012 — Hőgyész registers',
     'publisher': 'Magyar Zsidó Múzeum és Levéltár (MILEV)', 'date': '2012-03-22',
     'url': 'http://www.milev.hu/uploads/1/1/0/6/11063810/mzsl_anyakonyvek_2012_03_22.pdf',
     'type': 'archive inventory', 'reliability': 'archive inventory',
     'accessed': '2026-12-25',
     'quote': 'Hőgyész, Tolna: births 1841–1895, marriages 1842–1895, deaths 1842–1895, mixed 1851–1894 (“mikrofilm, másolat”), plus a “Hőgyészi kerület” entry. The pre-1895 Jewish registers survive on microfilm; Lajos’s and Friderika’s 1889 births and Rafael and Verona’s 1880 marriage would be recorded there.'},
    {'id': 'X127', 'shortTitle': 'Randolph L. Braham, A IV. zóna — Tolna ghettos, Harc, Kaposvár, 4,790 at Auschwitz 9 July 1944',
     'title': 'Randolph L. Braham, A IV. zóna: Dél-Magyarország a Dunától keletre (The Fourth Zone: Southern Hungary east of the Danube), chapter on Tolna County ghettos and deportations',
     'publisher': 'MEK (Magyar Elektronikus Könyvtár), online edition',
     'date': 'online edition',
     'url': 'https://mek.oszk.hu/11500/11506/html/4.brahamkotet2.htm',
     'type': 'historical monograph (online)', 'reliability': 'standard Holocaust historiography; high',
     'accessed': '2026-12-25',
     'quote': 'Tolna County set up eight ghetto centres by the April 1944 decree, no. 6 being Hőgyész “for the Jewish communities of the Simontornya district”. Harc is listed among the smaller Tolna communities whose Jewish residents’ name lists are in MNL Tolna County Archives rolls 166–168, 171. Deportation took place in early July 1944 via the Kaposvár entrainment centre to Auschwitz, with 4,790 Tolna Jews arriving at Auschwitz on 9 July 1944.'},
    {'id': 'X128', 'shortTitle': 'Goitein family historiography — Wikipedia (DE/CZ), JewishEncyclopedia',
     'title': 'Goitein family historiography — German Wikipedia “Goitein (Familie)”, Czech Wikipedia “Cvi Hirš Goitain”, JewishEncyclopedia “Goitein, Baruch (Benedit)”',
     'publisher': 'Wikipedia; JewishEncyclopedia', 'date': 'accessed 25 December 2026',
     'url': 'https://de.wikipedia.org/wiki/Goitein_(Familie)',
     'type': 'encyclopedia', 'reliability': 'secondary encyclopedic; dates conflict with the FamilySearch tree',
     'accessed': '2026-12-25',
     'quote': 'Zvi Hirsch (Hermann) Goitein (1805–1860), rabbi of Hőgyész from 1841/42, married Szoli Teller (1815–1895). Czech Wikipedia: Zvi Hirsch Goitein b. 1805 Hőgyész, d. 24 July 1859 Hőgyész. JewishEncyclopedia: Baruch (Benedit) Goitein, rabbi of Hőgyész, c. 1770–1839/1842, father of Zvi Hirsch. FamilySearch tree instead gives Herman Goitein 1800–1859 and Sarolta Teller 1812–1854; both versions kept.'},
    {'id': 'X129', 'shortTitle': 'Geni profile snippet — Lajos Justus (1889–1944), b. 20 September 1889',
     'title': 'Geni profile snippet — Lajos Justus (Jusztusz) (1889–1944), profile 6000000044210406682',
     'publisher': 'Geni.com (user tree; search-result snippet only)',
     'date': 'accessed 25 December 2026',
     'url': 'https://www.geni.com/people/Lajos-Justus/6000000044210406682',
     'type': 'user-contributed tree (search snippet only)', 'reliability': 'lead only; page not readable',
     'accessed': '2026-12-25',
     'quote': 'Search-result snippet: “Birthdate: September 20, 1889. Birthplace: Hőgyész, Tolna, Hungary.” Corroborates the 20 September 1889 date in the 1912 marriage entry and OFB; user tree, not proof.'},
    {'id': 'X130', 'shortTitle': 'Yad Vashem searches — “Goitein” and “Guthmann + Tolna” unlinked collateral leads',
     'title': 'Yad Vashem searches — “Goitein” (238 results) and “Guthmann” + Tolna (75 results); unlinked collateral leads',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names',
     'type': 'Holocaust victims database search', 'reliability': 'database searches; no link established; leads only',
     'accessed': '2026-12-25',
     'quote': 'Goitein search: 238 results; Hungary-based names include Jenő Goitein (1889, Pécs, murdered), Géza Goitein (Kecskemét, murdered, PoT), several Kispest and Szeged Goiteins, survivors Sándor (1885), Leó (1882), György (1914/1918), Gábor (1925), Emil (1917). Not investigated; likely collateral to Verona’s family. Guthmann + Tolna: 75 results, mostly Guttmann/Gutman in Fadd, Decs, Bonyhád, Szekszárd; none in Hőgyész on page 1. Nina Guthmann’s own family not found. Unlinked leads only.'},
    {'id': 'X131', 'shortTitle': 'NARA 1950 Census ED 40-274 definition — Seattle, 30th Ave W',
     'title': 'NARA 1950 Census ED 40-274 definition — Seattle city, Tract F 1-C-part',
     'publisher': 'National Archives and Records Administration (1950 Census)', 'date': '1950',
     'url': 'https://1950census.archives.gov/api/search?state=WA&ed=40-274',
     'type': 'official finding aid', 'reliability': 'official NARA ED description',
     'accessed': '2026-12-25',
     'quote': 'Seattle city – That part (Tract F 1-C-part) Bounded by W. Dravus; 26th Ave. W., W. Fulton, 27th Ave. W.; W. Armour; 32nd Ave. W., W. Barrett, 30th Ave. W.; blocks 73–81.'},
]
for _s in justus_sources:
    if _s['id'] not in source_ids:
        sources.append(_s)
        source_ids.add(_s['id'])


def _set_spouse(a, b, date='', place='', note='', confidence=None):
    """Create or update a reciprocal spouse entry between two existing people."""
    for x, y in ((a, b), (b, a)):
        if x not in people or y not in people:
            continue
        found = False
        for sp in people[x].get('spouses', []):
            if sp.get('id') == y:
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


def _named_spouse(pid, name, date='', place='', note='', confidence='medium'):
    """Attach a name-only spouse entry (no separate person record)."""
    if pid not in people:
        return
    for sp in people[pid].get('spouses', []):
        if not sp.get('id') and sp.get('name') == name:
            sp.update({'date': date, 'place': place, 'note': note, 'confidence': confidence})
            return
    people[pid].setdefault('spouses', []).append(
        {'name': name, 'date': date, 'place': place, 'note': note, 'confidence': confidence})


# ---------------------------------------------------------------------------
# 2. Existing Justus people: updates and generation fixes
# ---------------------------------------------------------------------------

# --- George Robert Justus (generation 4) ---
people['J_George'].update({
    'name': 'George Robert Justus', 'displayName': 'George Robert Justus', 'given': 'George Robert', 'surname': 'Justus',
    'sex': 'M', 'living': False, 'generation': 4, 'line': 'justus', 'confidence': 'high',
    'birth': {'date': '1913-08-14', 'display': '14 August 1913', 'place': 'Hőgyész, Tolna, Hungary'},
    'death': {'date': '1995-08-30', 'display': '30 August 1995', 'place': 'Federal Way, Washington'},
    'birthPlace': 'Hőgyész, Tolna, Hungary', 'deathPlace': 'Federal Way, King County, Washington',
    'summary': 'Hungarian-born builder and entrepreneur; born at Hőgyész in 1913 to Lajos Justus, a cabman, and Friderika Friedenthal; reached New York in 1948 and Seattle by 1949; C.E.O. of Justus Solid Cedar Homes and Spring Valley Montessori School; husband of Madeleine.',
    'story': [
        'George Robert Justus — György Jusztus in his Hungarian civil birth entry — was born on 14 August 1913 at Hőgyész, Tolna County, and registered there on 20 August 1913 as entry no. 94. The register names his father, Jusztus Lajos, a bérkocsis (cabman), aged 23, and his mother, Friedenthal Friderika, aged 22, both Israelite and living at Hőgyész. His parents had married at Hőgyész on 3 November 1912 (entry no. 34), and the birth entry is the original record that proves George’s parentage.',
        'The family moved to Pécs, where his brother József was born in 1918. By 1944 his parents lived at Harc, Tolna County, and both were deported and murdered at Auschwitz. His brothers Ferenc, József and János survived the war in Hungary, Israel and Brazil.',
        'George reached the United States in 1948. New York arrival index entries exist for 1948 for “Magdalena”, “Marta” and “Georges” Justus; the “Georges” row is a probable, not proved, match, and no manifest has been read. A Social Security number issued in Washington in October 1949, a derivative transcript of his 1949 Social Security application naming his parents as “Louis Justus and Friderika Friedenthal”, and his obituary’s “resided in King Co. since 1949” place him in King County by late 1949.',
        'On 14 April 1950 the census enumerator found George R. Justus, 36, and Madeline J. Justus, 33, both born in Hungary and still not naturalized, at 2827 30th Ave W in Seattle. Each reported working 78 hours that week as a proprietor of a frozen-foods business (own business). With them were Martha E., 12, born Romania; Peter G., 2, born New York; and a maid, Hedwig Rengei, 61, a widow born in Austria. George later ran Justus Cedar Homes / Justus Solid Cedar Homes and, his obituary says, was C.E.O. of Spring Valley Montessori School. His 1995 obituary says he married Madeleine on 28 February 1936 — family-supplied information, since no marriage certificate has been found.',
        'George died on 30 August 1995 at Federal Way, aged 82. His obituary in The News Tribune (Tacoma) names his children Marta Justus Foldi, Dr. Peter G. Justus of Bellevue and Dr. Robert E. Justus of Okanogan County, and eight grandchildren. A memorial service was held on 2 September 1995 at Wayside United Church of Christ, Federal Way; the burial place is not stated and Find a Grave records it as unknown. He is not the same man as his cousin György Justus (born 9 February 1913, son of Jakob Jonathan Justus), whom the Hőgyész family book lists separately.'
    ],
    'facts': [
        {'label': 'Born', 'value': '14 August 1913 · Hőgyész, Tolna (civil birth entry no. 94, registered 20 August 1913)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Jusztus/Justus Lajos, cabman (bérkocsis), and Friedenthal Friderika — named in his birth entry', 'confidence': 'high'},
        {'label': 'Died', 'value': '30 August 1995 · Federal Way, Washington, aged 82', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Madeleine · 28 February 1936 (per his 1995 obituary; family-supplied, place not stated)', 'confidence': 'family'},
        {'label': 'Arrival', 'value': 'New York, 1948 — index rows for Magdalena, Marta and (probable) Georges Justus; no manifest read', 'confidence': 'medium'},
        {'label': '1950 census', 'value': '2827 30th Ave W, Seattle — proprietor, frozen foods; not naturalized', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'C.E.O. of Justus Solid Cedar Homes and of Spring Valley Montessori School (per obituary)', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Unresolved — obituary does not state; Find a Grave records burial as unknown', 'confidence': 'open'},
    ],
    'father': 'J_Lajos', 'mother': 'J_Friderica',
    'sources': ['X93', 'X94', 'X95', 'X90', 'X91', 'X89', 'X131', 'X104', 'X105', 'X92', 'X16', 'X08', 'X106', 'X10', 'X14', 'X15', 'X05', 'X06'],
    'tags': ['justus', 'friedenthal', 'goitein', 'holocaust-survivor'],
    'notes': 'Parentage proved by his 1913 Hőgyész civil birth entry no. 94 (X93). Do not confuse with cousin György Justus (b. 9 Feb 1913, son of Jakob Jonathan Justus). Burial unresolved; his Washington naturalization record (ark 6ZRF-S1XC) is login-restricted and was not read; the SS-5 parent names come from a derivative transcript.'
})

# --- Madeleine Joan Justus (generation 4) ---
people['J_Madeleine'].update({
    'name': 'Madeleine Joan Justus', 'displayName': 'Madeleine Joan Justus', 'given': 'Madeleine Joan', 'surname': 'Justus',
    'sex': 'F', 'living': False, 'generation': 4, 'line': 'justus', 'confidence': 'high',
    'birth': {'date': '1916-10-02', 'display': '2 October 1916', 'place': 'Nagyvárad / Oradea'},
    'death': {'date': '2016-05-03', 'display': '3 May 2016', 'place': 'Federal Way, Washington'},
    'birthPlace': 'Nagyvárad (Oradea), Austria-Hungary / Romania',
    'deathPlace': 'Federal Way, King County, Washington',
    'summary': 'Born Magda Schönberger in Oradea; Holocaust survivor; Montessori educator; founder of Spring Valley Montessori School; wife of George Robert Justus; mother of Marta, Peter and Robert.',
    'story': [
        'Madeleine Joan Justus was born Magda (Magdalena) Schönberger on 2 October 1916 in Nagyvárad, then Austria-Hungary and now Oradea, Romania, to Jenő Schonberger and Janka née Berger. She studied at the University of Cluj, graduating in 1936, and trained in the Montessori method.',
        'She married before the war; the 1951 federal record naming her “formerly Madeleine Krausz” preserves that earlier name. Her daughter Marta was born in 1937. By the early 1940s Madeleine was a divorced single mother. When the Nazis came in 1944 she hid Marta with a Christian couple, was deported to Auschwitz, and survived death marches; her sister Gabriella died on a march in March 1945.',
        'After the war she married George Robert Justus; his 1995 obituary gives the date as 28 February 1936, family-supplied information with no certificate found. New York arrival index entries for 1948 include “Magdalena Justus” and “Marta Justus” (with a probable “Georges Justus”), and their sons Peter and Robert were born in New York. On 14 April 1950 the census recorded Madeline J. Justus, 33, born Hungary, not yet naturalized, working 78 hours a week as a proprietor of a frozen-foods business beside George at 2827 30th Ave W, Seattle. The family’s 1949 move to Seattle rests on George’s obituary (“resided in King Co. since 1949”), a Washington Social Security number issued in October 1949 and the April 1950 census; her obituary’s Boeing wind-tunnel story is family narrative, not verified.',
        'In 1951 Madeleine founded what became the first private Montessori school in the Pacific Northwest, Spring Valley Montessori School; Washington State Senate Resolution 8700 (2001) records her 1948 arrival, the 1951 preschool at Seattle’s Grosvenor House, and her fifty years as founder and executive director. She died on 3 May 2016, in her hundredth year; her obituary and Find a Grave memorial give Federal Way (an earlier family note said Bellevue).'
    ],
    'facts': [
        {'label': 'Born', 'value': '2 October 1916 · Nagyvárad / Oradea', 'confidence': 'high'},
        {'label': 'Birth name', 'value': 'Magda / Magdalena Schönberger', 'confidence': 'high'},
        {'label': 'Died', 'value': '3 May 2016 · Federal Way, Washington, aged 99', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Jenő Schonberger and Janka née Berger', 'confidence': 'medium-high'},
        {'label': 'First married name', 'value': 'Madeleine Krausz', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'George Robert Justus · married 28 February 1936 per his obituary (family-supplied)', 'confidence': 'family'},
        {'label': '1950 census', 'value': '2827 30th Ave W, Seattle — “Madeline J.”, 33, Hungary, not naturalized; proprietor, frozen foods', 'confidence': 'high'},
        {'label': 'Arrival', 'value': '“Magdalena Justus”, New York, 1948 — index rows only; no manifest read', 'confidence': 'medium'},
    ],
    'father': 'J_Jeno', 'mother': 'J_Janka',
    'sources': ['X06', 'X07', 'X09', 'X10', 'X11', 'X12', 'X13', 'X22', 'X27', 'X28', 'X89', 'X90', 'X92', 'X105', 'X106', 'X107'],
    'tags': ['justus', 'schonberger', 'paternal-great-grandmother', 'holocaust-survivor'],
    'notes': 'Born 1916; recorded as “Madeline J.”, age 33, in the 1950 census original sheet. First husband’s given name unknown. Obituary and Find a Grave give death at Federal Way; earlier family notes said Bellevue.'
})

# --- Lajos Justus (generation 5, corrected from 6) ---
people['J_Lajos'].update({
    'name': 'Lajos Jusztus / Justus', 'displayName': 'Lajos Justus', 'given': 'Lajos', 'surname': 'Justus',
    'sex': 'M', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'medium-high',
    'birth': {'date': '1889-09-20', 'display': '20 September 1889 (marriage entry; Yad Vashem/tree say 12 September)', 'place': 'Hőgyész, Tolna, Hungary'},
    'death': {'date': '1944', 'display': '1944 (deported; murdered at Auschwitz)', 'place': 'Auschwitz, Poland'},
    'birthPlace': 'Hőgyész, Tolna, Hungary', 'deathPlace': 'Auschwitz, Poland',
    'summary': 'Cabman (bérkocsis) at Hőgyész and steam-mill supervisor (?) at Pécs; husband of Friderika Friedenthal; father of George, Ferenc, József and János; lived at Harc and was deported and murdered at Auschwitz in 1944.',
    'story': [
        'Lajos Jusztus/Justusz — Lajos Justus in American records, “Louis Justus” in a Social Security transcript — was born at Hőgyész on 20 September 1889 according to his own marriage entry of 3 November 1912 (Hőgyész entry no. 34), which names his parents as Jusztus Móricz and Guthmann Nina. His son János’s Yad Vashem Page of Testimony gives 12 September 1889 and parents “Mor and Regina”; the contemporaneous marriage entry, the Hőgyész family book and the Yad Vashem records for his sisters Paula and Blanka — all naming Mor/Móricz and Nina — outweigh that later testimony, though no 1889 birth register entry has been read.',
        'He was a bérkocsis (cabman/coachman) at Hőgyész when he married Friderika Friedenthal on 3 November 1912 and when their son György (George) was born there on 14 August 1913. By 1918 the couple lived at Pécs, pécsváradi országút 54, where József was born on 10 February 1918; that birth entry describes Lajos’s occupation as a steam-mill supervisor (gőzmalmi főügyelő, reading uncertain). A second son, Ferenc, was born at Hőgyész in 1915, and a fourth, János, at Pécs in 1920.',
        'Before the Second World War the couple lived at Harc, Tolna County. Both were deported in 1944 and murdered at Auschwitz; Randolph Braham records that Tolna’s Jews were taken through the Kaposvár entrainment centre to Auschwitz in early July 1944, with 4,790 Tolna Jews arriving on 9 July. The Pages of Testimony that preserve Lajos’s and Friderica’s names were submitted by their son János in São Paulo in October 1984.'
    ],
    'facts': [
        {'label': 'Born', 'value': '20 September 1889 · Hőgyész (1912 marriage entry; conflicting 12 September in Yad Vashem/tree)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '1944 · Auschwitz (deported from Harc)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Móricz (Moritz) Jusztusz and Nina Guthmann — named in his 1912 marriage entry', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Bérkocsis (cabman), Hőgyész 1912–13; steam-mill supervisor (?), Pécs 1918', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Friderika Friedenthal · 3 November 1912 · Hőgyész (entry no. 34)', 'confidence': 'high'},
        {'label': 'Children', 'value': 'George (1913), Ferenc (1915), József (1918), János (1920)', 'confidence': 'high'},
        {'label': 'Residence', 'value': 'Hőgyész → Pécs (by 1918) → Harc, Tolna (before 1944)', 'confidence': 'high'},
    ],
    'father': 'J_Moricz', 'mother': 'J_Nina',
    'sources': ['X94', 'X93', 'X95', 'X111', 'X14', 'X15', 'X120', 'X97', 'X96', 'X127', 'X105', 'X126', 'X129', 'X23'],
    'tags': ['justus', 'holocaust-victim'],
    'notes': 'Birth-date conflict kept: 20 September 1889 (1912 marriage entry, OFB, Geni) vs 12 September 1889 (Yad Vashem PoT by son Janos, FamilySearch tree). Parents: Móricz and Nina (1912 marriage entry; Yad Vashem records for Paula and Blanka) vs “Mor and Regina” in Janos’s testimony; Regina unexplained. Yad Vashem monument entry 9330971 gives d. 1944, murdered, no place.'
})

# --- Friderica (Frida) Justus née Friedenthal (generation 5, corrected from 6) ---
people['J_Friderica'].update({
    'name': 'Friderica (Frida) Justus née Friedenthal', 'displayName': 'Friderica Friedenthal', 'given': 'Friderica', 'surname': 'Friedenthal',
    'sex': 'F', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'medium-high',
    'birth': {'date': '1889-05-03', 'display': '3 May 1889 (marriage entry; Yad Vashem/tree say 1 May)', 'place': 'Mucsi, Tolna, Hungary'},
    'death': {'date': '1944-07', 'display': 'July 1944 (OFB; Yad Vashem: 1944)', 'place': 'Auschwitz, Poland'},
    'birthPlace': 'Mucsi, Tolna, Hungary', 'deathPlace': 'Auschwitz, Poland',
    'summary': 'Daughter of Rafael Friedenthal and Verona Goitein; wife of Lajos Justus; mother of George, Ferenc, József and János; lived at Harc and was deported and murdered at Auschwitz in 1944.',
    'story': [
        'Friderika — Frida in her own signature and in later Hungarian records — was born in 1889: on 3 May according to her marriage entry of 3 November 1912 (Hőgyész entry no. 34), on 1 May according to Yad Vashem and the FamilySearch tree. She was born at Mucsi, Tolna County, per Yad Vashem and the Hőgyész family book; the marriage entry gives only her residence, Hőgyész. Her parents were Rafael Friedenthal, a merchant of Mucsi and Kecskemét, and Verona Goitein, daughter of the Hőgyész rabbinical family.',
        'She married Lajos Jusztus/Justus at Hőgyész on 3 November 1912 and signed the register “Friedenthal Frida.” Their sons were György (George, 1913, Hőgyész), Ferenc (1915, Hőgyész), József (1918, Pécs) and János (1920, Pécs). Her paternal half-brother Ignác Friedenthal (son of Rafael and Natália Braun) was a grocer in Kecskemét; her maternal half-sister Adolfine Rubin (daughter of Verona and Adolf Rubin) died in Budapest in 1927 as the wife of Zoltán Taubmann.',
        'The family lived at Harc, Tolna County, before the war. Friderica was deported in 1944 and murdered at Auschwitz; the Hőgyész family book gives July 1944. Her son János submitted the Pages of Testimony for both parents in 1984. A monument-list entry (no. 9330972) calls her “Frida Jusztusz née Friedenthal” but wrongly gives her birth year as 1893.'
    ],
    'facts': [
        {'label': 'Born', 'value': '3 May 1889 · Mucsi (1912 marriage entry; conflicting 1 May in Yad Vashem/tree)', 'confidence': 'medium'},
        {'label': 'Died', 'value': 'July 1944 · Auschwitz (Yad Vashem: deported 1944)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Rafael Friedenthal and Verona Goitein — named in her 1912 marriage entry', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Lajos Justus · 3 November 1912 · Hőgyész (entry no. 34)', 'confidence': 'high'},
        {'label': 'Children', 'value': 'George (1913), Ferenc (1915), József (1918), János (1920)', 'confidence': 'high'},
        {'label': 'Half-siblings', 'value': 'Ignác Friedenthal (paternal, probable); Adolfine Rubin Taubmann (maternal, proved)', 'confidence': 'medium-high'},
    ],
    'father': 'J_Rafael', 'mother': 'J_Verona',
    'sources': ['X94', 'X93', 'X95', 'X111', 'X14', 'X15', 'X120', 'X112', 'X114', 'X97', 'X127', 'X126', 'X23'],
    'tags': ['justus', 'friedenthal', 'goitein', 'holocaust-victim'],
    'notes': 'Birth-date conflict kept: 3 May 1889 (1912 marriage entry, OFB) vs 1 May 1889 (Yad Vashem PoT by son Janos, FamilySearch tree). Birthplace Mucsi from Yad Vashem/OFB; the marriage entry states only residence Hőgyész. Monument entry 9330972 wrongly says born 1893.'
})

# --- Móricz Jusztusz (generation 6, corrected from 7) ---
people['J_Moricz'].update({
    'name': 'Móricz (Moritz, Mor) Jusztusz', 'displayName': 'Móricz (Moritz) Jusztusz', 'given': 'Móricz (Moritz)', 'surname': 'Jusztusz',
    'sex': 'M', 'living': False, 'generation': 6, 'line': 'justus', 'confidence': 'medium-high',
    'birth': {'date': '1858-01-13', 'display': '13 January 1858 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'death': {'date': '1929-03-24', 'display': '24 March 1929 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'birthPlace': 'Hőgyész, Tolna, Hungary', 'deathPlace': 'Hőgyész, Tolna, Hungary',
    'summary': 'Hőgyész small trader and coach proprietor; husband of Nina Guthmann; named as Lajos’s father in the 1912 marriage entry; father of eleven children by the Hőgyész family book.',
    'story': [
        'Móricz (Moritz) Jusztusz/Justus — “Mor” in his grandson János’s testimony — was born at Hőgyész on 13 January 1858 and died there on 24 March 1929, according to the Hőgyész family book (Online-OFB). He was a Kleinhändler (small trader) and a Mietwageninhaber/Lohnkutscher (coach proprietor and hired coachman); the family book also calls him “Moritz Justitz.”',
        'He is named as Lajos’s father, with Nina Guthmann as mother, in Lajos’s own marriage entry of 3 November 1912 (Hőgyész entry no. 34). The Hőgyész family book lists eleven children of Móricz and Nina: Etel, Berta/Blanka, Charlotte/Sarolta, Armin, Lajos, Adolf, Miksa, Josef, Salamon, Paula and Imre. The Yad Vashem records for Paula and Blanka independently name their father as Mor and their mother as Nina née Guttmann/Gutmann. The “Mor and Regina” of Janos Justus’s Page of Testimony for Lajos therefore matches on the father’s name but not the mother’s; “Regina” is unexplained and is not merged with Nina.',
        'He predeceased his son Lajos and is not recorded as a Holocaust victim. The dates and the family reconstruction rest on the compiled Hőgyész Ortsfamilienbuch (medium confidence); no birth, marriage or death register entry for Móricz himself has been read.'
    ],
    'facts': [
        {'label': 'Born', 'value': '13 January 1858 · Hőgyész (OFB)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '24 March 1929 · Hőgyész (OFB)', 'confidence': 'medium'},
        {'label': 'Occupation', 'value': 'Small trader; coach proprietor / hired coachman (OFB)', 'confidence': 'medium'},
        {'label': 'Married', 'value': 'Nina Guthmann · 12 December 1882 · Hőgyész (OFB)', 'confidence': 'medium'},
        {'label': 'Children', 'value': '11: Etel, Berta/Blanka, Charlotte/Sarolta, Armin, Lajos, Adolf, Miksa, Josef, Salamon, Paula, Imre (OFB)', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Not identified in the records searched', 'confidence': 'open'},
    ],
    'father': None, 'mother': None,
    'sources': ['X94', 'X97', 'X96', 'X108', 'X14', 'X23'],
    'tags': ['justus', 'open'],
    'notes': 'Named with Nina Guthmann as Lajos’s parents in the 1912 marriage entry (X94). OFB gives dates and the eleven children; “Mor and Regina” in Janos Justus’s testimony conflicts on the mother’s name and is kept as a conflict.'
})

# --- Nina Guthmann (generation 6, corrected from 7) ---
people['J_Nina'].update({
    'name': 'Nina Justus née Guthmann', 'displayName': 'Nina Guthmann', 'given': 'Nina', 'surname': 'Guthmann',
    'sex': 'F', 'living': False, 'generation': 6, 'line': 'justus', 'confidence': 'medium-high',
    'birth': {'date': '1856-03-29', 'display': '29 March 1856 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'death': {'date': '1935-07-16', 'display': '16 July 1935 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    'birthPlace': 'Hőgyész, Tolna, Hungary', 'deathPlace': 'Hőgyész, Tolna, Hungary',
    'summary': 'Wife of Móricz Jusztusz; named as Lajos’s mother in the 1912 marriage entry; mother of eleven children by the Hőgyész family book.',
    'story': [
        'Nina Guthmann was born at Hőgyész on 29 March 1856 and died there on 16 July 1935, according to the Hőgyész family book, which gives her marriage to Móricz Justus at Hőgyész on 12 December 1882.',
        'She is named as Lajos’s mother, with Móricz as father, in Lajos’s marriage entry of 3 November 1912 (Hőgyész entry no. 34). The Yad Vashem records for her daughters Paula and Blanka — made decades later from Holocaust lists — name their mother as Nina (or “Lina”) née Guttmann/Gutmann, which corroborates her. Janos Justus’s Page of Testimony for Lajos instead gives “Mor and Regina”; “Regina” remains unexplained and is not merged with Nina. Her own parents and family have not been found; a Yad Vashem search for Guthmann in Tolna returned only unlinked Guttmann/Gutman families in other towns.'
    ],
    'facts': [
        {'label': 'Born', 'value': '29 March 1856 · Hőgyész (OFB)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '16 July 1935 · Hőgyész (OFB)', 'confidence': 'medium'},
        {'label': 'Maiden name', 'value': 'Guthmann / Guttmann — named in the 1912 marriage entry and Yad Vashem records for her daughters', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Móricz Jusztusz · 12 December 1882 · Hőgyész (OFB)', 'confidence': 'medium'},
        {'label': 'Children', 'value': '11 (see Móricz)', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Not identified in the records searched', 'confidence': 'open'},
    ],
    'father': None, 'mother': None,
    'sources': ['X94', 'X97', 'X96', 'X108', 'X14', 'X23', 'X130'],
    'tags': ['justus', 'guthmann', 'open'],
    'notes': 'Named as Lajos’s mother in the 1912 marriage entry; “Regina” in Janos Justus’s testimony is unexplained and not merged. Yad Vashem records for Paula and Blanka give mother Nina/Lina née Guttmann/Gutmann.'
})

# --- Children: Peter, Robert, Marta ---
people['J_Peter'].update({
    'name': 'Dr. Peter George Justus', 'displayName': 'Peter George Justus', 'given': 'Peter George', 'surname': 'Justus',
    'sex': 'M', 'living': True, 'generation': 3, 'line': 'justus', 'confidence': 'high',
    'birth': {'date': '1948-03-06', 'display': '6 March 1948', 'place': 'New York City'},
    'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': 'New York City',
    'summary': 'Son of Madeleine and George Justus, born in New York; physician and gastroenterologist; author of The Pursuit of the Personal Renaissance Experience.',
    'story': [
        'Peter G. Justus was born on 6 March 1948 in New York City, the son of Hungarian immigrant parents Madeleine and George Justus, and grew up in Seattle. The 1950 census records him as Peter G. Justus, son, aged 2, born in New York; his father’s 1995 obituary names him as Dr. Peter G. Justus of Bellevue. He became a gastroenterologist and wrote a book on happiness and the “personal renaissance experience.”'
    ],
    'facts': [
        {'label': 'Born', 'value': '6 March 1948 · New York City (family date; 1950 census: age 2, born New York)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'George Robert Justus and Madeleine Joan Justus', 'confidence': 'high'},
    ],
    'father': 'J_George', 'mother': 'J_Madeleine',
    'sources': ['X05', 'X08', 'X16', 'X89', 'X90', 'X104', 'X105', 'X106'],
    'tags': ['justus']
})

people['J_Robert'].update({
    'name': 'Dr. Robert E. Justus', 'displayName': 'Robert Justus', 'given': 'Robert', 'surname': 'Justus',
    'sex': 'M', 'living': True, 'generation': 3, 'line': 'justus', 'confidence': 'high',
    'summary': 'Son of Madeleine and George Justus; brother of Marta and Peter; physician in Okanogan County, Washington.',
    'story': [
        'Robert E. Justus is named in his mother’s obituary as her son and in Marta’s obituary as her brother; his father’s 1995 obituary names him as Dr. Robert E. Justus of Okanogan County, Washington. He was born after the April 1950 census, which lists only Peter among the sons, and grew up in Seattle. He became a physician.'
    ],
    'facts': [
        {'label': 'Parents', 'value': 'Madeleine and George Justus', 'confidence': 'high'},
        {'label': 'Residence (1995)', 'value': 'Okanogan County, Washington', 'confidence': 'high'},
    ],
    'father': 'J_George', 'mother': 'J_Madeleine',
    'sources': ['X05', 'X06', 'X90', 'X104'],
    'tags': ['justus']
})

people['J_Marta'].update({
    'summary': 'Daughter of Madeleine Justus; hidden as a child during the Holocaust; mother of Gregory and Christopher Hancock; later an opera singer’s wife and Montessori community relations director.',
    'story': [
        'Marta Justus was born on 5 July 1937 in Oradea, Romania, to Madeleine Justus. Her biological father is not identified in surviving records; her mother’s earlier married name, Krausz, is the strongest lead.',
        'During the Holocaust her mother hid her with a Christian couple, posing as their developmentally disabled daughter. Mother and daughter were reunited after the war. Marta emigrated to the United States in 1948 with her parents Madeleine and George Justus; a “Marta Justus” New York arrival index row for 1948 fits her, though no manifest has been read. The 1950 census records her as Martha E. Justus, daughter, 12, born in Romania, not naturalized, at 2827 30th Ave W, Seattle, and her father’s obituary names her as Marta Justus Foldi. She grew up in Seattle.',
        'She married Robert S. Hancock in 1956; their sons are Gregory and Christopher. She later married opera singer Andrew Foldi and worked as Director of Community Relations at Spring Valley Montessori School. She died on 1 December 2009.'
    ],
    'facts': [
        {'label': 'Born', 'value': '5 July 1937 · Oradea, Romania', 'confidence': 'high'},
        {'label': 'Died', 'value': '1 December 2009 · Washington', 'confidence': 'high'},
        {'label': 'Mother', 'value': 'Madeleine Joan Justus', 'confidence': 'high'},
        {'label': 'Biological father', 'value': 'Unknown — possibly a Mr. Krausz', 'confidence': 'open'},
        {'label': '1950 census', 'value': '“Martha E.”, 12, born Romania, not naturalized — household of George R. Justus, Seattle', 'confidence': 'high'},
    ],
    'sources': ['X05', 'X06', 'X11', 'X22', 'X24', 'X89', 'X90', 'X92', 'X106'],
    'tags': ['justus', 'schonberger', 'paternal-grandmother'],
    'notes': 'First husband Robert S. Hancock (m. 1956); later Andrew Harry Foldi (1977). The 1950 census household relationship “daughter” does not establish biological paternity.'
})

# --- Spouses among existing people ---
_set_spouse('J_Lajos', 'J_Friderica', '3 November 1912', 'Hőgyész, Tolna, Hungary',
            'Parents of George, Ferenc, József and János; married at Hőgyész, entry no. 34', 'documented')
_set_spouse('J_George', 'J_Madeleine', '28 February 1936', '',
            'Married per George’s 1995 obituary (family-supplied; no certificate found); parents of Peter and Robert', 'family')

# ---------------------------------------------------------------------------
# 3. New people: Friedenthal / Goitein grandparents and their forebears
# ---------------------------------------------------------------------------

# --- Generation 7: parents of Rafael Friedenthal ---
add_person('J_LajosFriedenthal', name='Lajos Friedenthal', displayName='Lajos Friedenthal', given='Lajos', surname='Friedenthal', sex='M', living=False, generation=7, line='justus', confidence='medium-high',
    death={'date': '', 'display': 'Before 1913', 'place': 'Unknown'},
    summary='Father of Rafael Friedenthal; named as already deceased in Rafael’s 1913 Kecskemét death entry. Nothing else is known of him.',
    story=['Lajos Friedenthal is named in the 1913 Kecskemét civil death entry of his son Rafael as already deceased (“néhai Friedenthal Lajos”), together with Rafael’s mother the late Róza Mandel. No date or place of death, birthplace, occupation, parents or other children have been found; the FamilySearch tree and the Hőgyész family book do not go further back on this line.'],
    facts=[{'label': 'Known only from', 'value': 'Son Rafael’s 1913 Kecskemét death entry (named as “néhai Friedenthal Lajos”)', 'confidence': 'high'}, {'label': 'Wife', 'value': 'Róza Mandel', 'confidence': 'high'}, {'label': 'Dates and parents', 'value': 'Unknown', 'confidence': 'open'}],
    sources=['X112', 'X98'], tags=['friedenthal', 'open'],
    notes='Named as Rafael’s father in the 1913 death entry (X112); everything else open.')

add_person('J_RozaMandel', name='Róza Friedenthal née Mandel', displayName='Róza Mandel', given='Róza', surname='Mandel', sex='F', living=False, generation=7, line='justus', confidence='medium-high',
    death={'date': '', 'display': 'Before 1913', 'place': 'Unknown'},
    summary='Mother of Rafael Friedenthal; named as already deceased in Rafael’s 1913 Kecskemét death entry. Nothing else is known of her.',
    story=['Róza Mandel is named in the 1913 Kecskemét civil death entry of her son Rafael as already deceased (“néhai Mandel Róza”), wife of the late Lajos Friedenthal. No dates, birthplace, parents or other children have been found.'],
    facts=[{'label': 'Known only from', 'value': 'Son Rafael’s 1913 Kecskemét death entry (named as “néhai Mandel Róza”)', 'confidence': 'high'}, {'label': 'Husband', 'value': 'Lajos Friedenthal', 'confidence': 'high'}, {'label': 'Dates and parents', 'value': 'Unknown', 'confidence': 'open'}],
    sources=['X112', 'X98'], tags=['friedenthal', 'mandel', 'open'],
    notes='Named as Rafael’s mother in the 1913 death entry (X112); everything else open.')

# --- Generation 8: Baruch Bendit Goitein ---
add_person('J_BaruchGoitein', name='Baruch Bendit Goitein', displayName='Baruch Bendit Goitein', given='Baruch Bendit', surname='Goitein', sex='M', living=False, generation=8, line='justus', confidence='medium',
    birth={'date': '', 'display': 'c. 1770', 'place': 'Hőgyész (per encyclopedia)'},
    death={'date': '', 'display': '1839 or 1842', 'place': 'Hőgyész (per encyclopedia)'},
    birthPlace='Hőgyész (per encyclopedia)', deathPlace='Hőgyész (per encyclopedia)',
    summary='Rabbi of Hőgyész, c. 1770–1839/42; father of Zvi Hirsch (Hermann) Goitein, according to the JewishEncyclopedia and the Goitein family literature.',
    story=['Baruch (Benedit) Goitein was rabbi of Hőgyész and, according to the JewishEncyclopedia and the German Wikipedia article on the Goitein family, the father of Zvi Hirsch (Hermann) Goitein, who succeeded him as rabbi of Hőgyész. The encyclopedia places his life about 1770–1839/42. The FamilySearch tree has no profile for him; the link to Hermann rests on the encyclopedia alone and no primary record has been read.'],
    facts=[{'label': 'Born', 'value': 'c. 1770 (encyclopedia)', 'confidence': 'medium'}, {'label': 'Died', 'value': '1839 or 1842 (encyclopedia)', 'confidence': 'medium'}, {'label': 'Office', 'value': 'Rabbi of Hőgyész', 'confidence': 'medium'}, {'label': 'Son', 'value': 'Zvi Hirsch (Hermann) Goitein (per encyclopedia)', 'confidence': 'medium'}],
    father=None, mother=None, sources=['X128'], tags=['goitein', 'rabbi', 'open'],
    notes='Encyclopedia-only link; no primary record read. Dates c. 1770–1839/42.')

# --- Generation 7: Hermann Goitein and Sarolta Teller ---
add_person('J_HermannGoitein', name='Hermann (Zvi Hirsch, Ármin) Goitein', displayName='Hermann (Zvi Hirsch) Goitein', given='Hermann (Zvi Hirsch)', surname='Goitein', sex='M', living=False, generation=7, line='justus', confidence='medium-high',
    birth={'date': '', 'display': '1805 (Wikipedia) or 1800 (tree)', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '', 'display': '24 July 1859 or 1860', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Hőgyész, Tolna, Hungary',
    summary='Rabbi of Hőgyész from 1841/42; son of Baruch Bendit Goitein; husband of Sarolta (Szoli) Teller; father of Benedek Goitein and, probably, of Verona Goitein Friedenthal.',
    story=[
        'Hermann (Zvi Hirsch, Ármin) Goitein was rabbi of Hőgyész, the small Tolna County community whose Jewish mother community numbered 284 souls in 1929. The German Wikipedia account of the Goitein family gives his dates as 1805–1860 and makes him a son of Rabbi Baruch Bendit Goitein; the Czech Wikipedia gives 1805–24 July 1859; the FamilySearch tree gives 1800–1859. The years and day differ by source and are kept as a conflict.',
        'He married Szoli (Sarolta) Teller, whose dates are likewise disputed: 1815–1895 in the German Wikipedia and 1812–1854 in the FamilySearch tree. His son Benedek Goitein’s 1921 Budapest death entry names his parents as “néhai Goitein Ármin” and “néhai Teller Sarolta,” confirming the couple’s names in a primary record. His daughter Verona Goitein Friedenthal is placed as their child by the FamilySearch tree, by the family’s Hőgyész setting and by the Goitein–Teller naming pattern, but no record naming Verona as their daughter has been read; the link is probable-high.',
        'The 1885–86 register list names “Goiten E. M.” (Rabbi Elijahu Menahem Goitein, 1837–1902) as registrar of district no. 165, Hőgyész — a successor in the same rabbinical line. The Hőgyész registers of births (1841–1895), marriages (1842–1895) and deaths (1842–1895) survive on microfilm at MILEV.'
    ],
    facts=[
        {'label': 'Born', 'value': '1805 (Wikipedia) or 1800 (tree) · Hőgyész', 'confidence': 'medium'},
        {'label': 'Died', 'value': '24 July 1859 or 1860 · Hőgyész (tree: 1859)', 'confidence': 'medium'},
        {'label': 'Office', 'value': 'Rabbi of Hőgyész from 1841/42', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Baruch Bendit Goitein (per encyclopedia)', 'confidence': 'medium'},
        {'label': 'Wife', 'value': 'Sarolta (Szoli) Teller', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Benedek Goitein (named in his 1921 death entry); Verona Goitein Friedenthal (probable-high); others per tree and literature', 'confidence': 'medium-high'},
    ],
    father='J_BaruchGoitein', mother=None, sources=['X128', 'X115', 'X124', 'X125', 'X126', 'X110', 'X98'],
    tags=['goitein', 'rabbi', 'justus'],
    notes='Dates conflict: Wikipedia 1805–1860 (Czech Wikipedia: d. 24 July 1859); tree 1800–1859. Father Baruch Bendit Goitein per encyclopedia. Verona’s link to him is probable-high, not proved by a record naming her as his daughter.')

add_person('J_SaroltaTeller', name='Sarolta (Szoli) Teller', displayName='Sarolta (Szoli) Teller', given='Sarolta (Szoli)', surname='Teller', sex='F', living=False, generation=7, line='justus', confidence='medium',
    birth={'date': '', 'display': '1815 (Wikipedia) or 1812 (tree)', 'place': 'Unknown'},
    death={'date': '', 'display': '1895 (Wikipedia) or 1854 (tree)', 'place': 'Unknown'},
    summary='Wife of Rabbi Hermann (Zvi Hirsch) Goitein of Hőgyész; mother of Benedek Goitein and, probably, of Verona Goitein Friedenthal. Her dates conflict across sources.',
    story=[
        'Sarolta (Szoli) Teller was the wife of Hermann (Zvi Hirsch, Ármin) Goitein, rabbi of Hőgyész. The German Wikipedia gives her dates as 1815–1895; the FamilySearch tree gives 1812–1854. Both versions are kept. Her son Benedek Goitein’s 1921 death entry names his mother as “néhai Teller Sarolta,” which confirms her name in a primary record.',
        'She is probably the mother of Verona Goitein Friedenthal as well, by the tree and the family’s Hőgyész setting; no record naming Verona as her daughter has been seen. No parents or birthplace for Sarolta have been found.'
    ],
    facts=[
        {'label': 'Born', 'value': '1815 (Wikipedia) or 1812 (tree)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '1895 (Wikipedia) or 1854 (tree)', 'confidence': 'medium'},
        {'label': 'Husband', 'value': 'Hermann (Zvi Hirsch) Goitein, rabbi of Hőgyész', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Benedek Goitein (named in his 1921 death entry); Verona Goitein Friedenthal (probable-high)', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Unknown', 'confidence': 'open'},
    ],
    father=None, mother=None, sources=['X128', 'X115', 'X110'], tags=['goitein', 'teller', 'open'],
    notes='Dates conflict: 1815–1895 (Wikipedia) vs 1812–1854 (FamilySearch tree). Named in son Benedek’s 1921 death entry.')

# --- Generation 6: Rafael's first wife, and Verona's first husband ---
add_person('J_Natalia', name='Natália Friedenthal née Braun', displayName='Natália Braun', given='Natália', surname='Braun', sex='F', living=False, generation=6, line='justus', confidence='medium-high',
    death={'date': '', 'display': 'Before 1902', 'place': 'Unknown'},
    summary='First wife of Rafael Friedenthal and mother of Ignác Friedenthal; deceased before Ignác’s marriage at Kecskemét in 1902.',
    story=['Natália Braun was the first wife of Rafael Friedenthal and the mother of his son Ignác Friedenthal, born at Bátaszék on 25 July 1875. Ignác’s marriage entry at Kecskemét on 4 November 1902 names his mother as the late wife of Rafael Friedenthal, née Braun Natália; the clerk’s spelling of her given name is not perfectly clear (“Natolin”/“Natália” are possible readings), and “Natália” is the probable reading. The FamilySearch tree gives no first name for her. No marriage or death date for Natália has been found.'],
    facts=[{'label': 'Known from', 'value': 'Son Ignác’s 1902 Kecskemét marriage entry (named as the late wife of Rafael Friedenthal, née Braun)', 'confidence': 'high'}, {'label': 'Husband', 'value': 'Rafael Friedenthal', 'confidence': 'medium-high'}, {'label': 'Son', 'value': 'Ignác Friedenthal (1875–)', 'confidence': 'medium-high'}, {'label': 'Given-name reading', 'value': '“Natália” probable; the entry can also be read “Natolin”', 'confidence': 'medium'}],
    sources=['X113', 'X112', 'X98', 'X110'], tags=['friedenthal', 'braun', 'open'],
    notes='First wife of Rafael; mother of Ignác. Identification of her husband Rafael with Friderika’s father is probable (same rare name, Mucsi–Kecskemét setting, FamilySearch tree).')

add_person('J_AdolfRubin', name='Adolf Rubin', displayName='Adolf Rubin', given='Adolf', surname='Rubin', sex='M', living=False, generation=6, line='justus', confidence='medium-high',
    birth={'date': '', 'display': 'c. 1834 (tree only)', 'place': 'Unknown'},
    death={'date': '', 'display': 'By 1880 (tree only)', 'place': 'Unknown'},
    summary='First husband of Verona Goitein and father of Adolfine Rubin Taubmann; named as Adolfine’s deceased father in her 1927 Budapest death entry.',
    story=['Adolf Rubin was the first husband of Verona Goitein and the father of their daughter Adolfine Rubin, born about 1871. Adolfine’s 1927 Budapest death entry names her parents as the late Rubin Adolf and the late Goitein Veronika. The FamilySearch tree adds that he was born about 1834, died in 1880, and married Verona Goitein at Hőgyész on 31 March 1868; the marriage register has not been seen, and the dates rest on the tree only. His own parents and origins are unknown.'],
    facts=[{'label': 'Known from', 'value': 'Daughter Adolfine’s 1927 Budapest death entry (named as “néhai Rubin Adolf”)', 'confidence': 'high'}, {'label': 'Wife', 'value': 'Verona Goitein (first husband)', 'confidence': 'medium-high'}, {'label': 'Daughter', 'value': 'Adolfine Rubin Taubmann (c. 1871–1927)', 'confidence': 'high'}, {'label': 'Dates', 'value': 'c. 1834 – by 1880 (FamilySearch tree only)', 'confidence': 'medium'}, {'label': 'Parents', 'value': 'Unknown', 'confidence': 'open'}],
    sources=['X114', 'X110', 'X98'], tags=['rubin', 'goitein', 'open'],
    notes='Fatherhood named in Adolfine’s death entry; dates and the 1868 Hőgyész marriage are tree only.')

# --- Generation 6: Rafael and Verona ---
add_person('J_Rafael', name='Rafael Friedenthal', displayName='Rafael Friedenthal', given='Rafael', surname='Friedenthal', sex='M', living=False, generation=6, line='justus', confidence='high',
    birth={'date': '1836', 'display': 'c. 1836 (Bonyhád per OFB; age 77 at death)', 'place': 'Bonyhád, Tolna, Hungary (per OFB)'},
    death={'date': '1913-11-15', 'display': '15 November 1913', 'place': 'Kecskemét, Bács-Kiskun, Hungary'},
    birthPlace='Bonyhád, Tolna, Hungary (per OFB; c. 1836 from age 77 at death)', deathPlace='Kecskemét, Bács-Kiskun, Hungary',
    summary='Grocer at Mucsi and retired merchant at Kecskemét; father of Friderika Friedenthal and (probably) of Ignác Friedenthal; husband of Natália Braun and then of Verona Goitein; died at Kecskemét on 15 November 1913.',
    story=[
        'Rafael Friedenthal was born about 1836 — the Hőgyész family book gives Bonyhád as his birthplace — and worked as a szatócs (grocer) at Mucsi, Tolna County, later as a kereskedő (merchant) at Kecskemét. He was named as Friderika’s father in her marriage entry of 3 November 1912 (Hőgyész entry no. 34).',
        'His death entry, Kecskemét civil register 1913 no. 1028, records that he died on 15 November 1913 before noon, aged 77, a retired merchant living at Kecskemét, V. Kurucz körút (?) 9; it names his wife as Goitein Verona and his parents as the late Friedenthal Lajos and the late Mandel Róza.',
        'He had been married first to Natália Braun, who was dead by 1902; their son Ignác Friedenthal, born at Bátaszék on 25 July 1875, was a grocer in Kecskemét when he married Matilda Berger there on 4 November 1902, naming his father as Rafael Friedenthal of Mucsi. The identification of Ignác’s father with Friderika’s father is probable rather than absolute. By 1880 Rafael had married Verona Goitein (23 May 1880, Hőgyész, per the FamilySearch tree; the register has not been seen). A Gábor Friedenthal Bano who arrived at New York in 1956 is listed in the tree as their son; the link is probable only.'
    ],
    facts=[
        {'label': 'Born', 'value': 'c. 1836 · Bonyhád, Tolna (per OFB; age 77 at death)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '15 November 1913 · Kecskemét (Kecskemét death entry no. 1028)', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Grocer (Mucsi, 1902); retired merchant (Kecskemét, 1913)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Lajos Friedenthal and Róza Mandel (both deceased by 1913)', 'confidence': 'high'},
        {'label': 'Wives', 'value': 'Natália Braun (first, d. before 1902); Verona Goitein (second)', 'confidence': 'high'},
        {'label': 'Children', 'value': 'Friderika (with Verona); Ignác (with Natália, probable)', 'confidence': 'medium-high'},
        {'label': 'Burial', 'value': 'Not found; Kecskemét Jewish cemetery is a next step', 'confidence': 'open'},
    ],
    father='J_LajosFriedenthal', mother='J_RozaMandel',
    sources=['X112', 'X113', 'X94', 'X98', 'X110', 'X116'], tags=['friedenthal', 'justus'],
    notes='Death entry names his parents and wife; identification as Ignác’s father is probable. Verona’s death in 1920 and the 1880 and 1868 marriages are tree/OFB only. Gábor Friedenthal Bano is not added as a person (probable son per tree and 1956 passenger list).')

add_person('J_Verona', name='Verona (Veronika) Goitein Friedenthal', displayName='Verona Goitein', given='Verona', surname='Goitein', sex='F', living=False, generation=6, line='justus', confidence='medium-high',
    birth={'date': '', 'display': 'c. 1840 (tree) or 5 February 1846 (OFB)', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1920', 'display': '1920 (tree/OFB only)', 'place': 'Kecskemét, Bács-Kiskun, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Kecskemét, Bács-Kiskun, Hungary',
    summary='Daughter of the Hőgyész rabbi Hermann (Zvi Hirsch) Goitein and Sarolta Teller; first wife of Adolf Rubin and mother of Adolfine; second wife of Rafael Friedenthal and mother of Friderika Friedenthal.',
    story=[
        'Verona (Veronika) Goitein was born at Hőgyész, daughter of the town’s rabbi Hermann (Zvi Hirsch / Ármin) Goitein and Sarolta née Teller. The FamilySearch tree gives her birth about 1840; the Hőgyész family book gives 5 February 1846. Her parentage rests on the tree and on the Goitein–Teller naming in her brother Benedek’s 1921 death entry, which names his parents as the late Goitein Ármin and the late Teller Sarolta; no record has yet been seen that names Verona herself as their daughter.',
        'She married first Adolf Rubin (per the tree, at Hőgyész on 31 March 1868; not seen). Their daughter Adolfine Rubin, born about 1871, died in Budapest on 7 January 1927 as the wife of Zoltán Taubmann, her death entry naming her parents as the late Rubin Adolf and the late Goitein Veronika.',
        'She then married Rafael Friedenthal (23 May 1880 at Hőgyész per the tree; not seen). Their daughter Friderika was born in 1889. Rafael’s 1913 Kecskemét death entry names her as his wife, Goitein Verona. She is said to have died at Kecskemét in 1920; no death register has been read.'
    ],
    facts=[
        {'label': 'Born', 'value': 'c. 1840 (tree) or 5 February 1846 (OFB) · Hőgyész', 'confidence': 'medium'},
        {'label': 'Died', 'value': '1920 · Kecskemét (tree/OFB only)', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Hermann (Zvi Hirsch/Ármin) Goitein and Sarolta Teller (probable-high)', 'confidence': 'medium-high'},
        {'label': 'First husband', 'value': 'Adolf Rubin', 'confidence': 'medium-high'},
        {'label': 'Second husband', 'value': 'Rafael Friedenthal', 'confidence': 'high'},
        {'label': 'Children', 'value': 'Adolfine Rubin (with Rubin); Friderika Friedenthal (with Rafael)', 'confidence': 'high'},
    ],
    father='J_HermannGoitein', mother='J_SaroltaTeller',
    sources=['X94', 'X112', 'X114', 'X115', 'X103', 'X110', 'X98', 'X128'], tags=['goitein', 'friedenthal', 'justus'],
    notes='Dates conflict: tree c. 1840–1920; OFB 5 Feb 1846–1920. Link to Hermann and Sarolta is probable-high, not proved by a record naming her as their daughter.')

# --- Generation 7: Verona's brother, Benedek Goitein ---
add_person('J_Benedek', name='Benedek Goitein', displayName='Benedek Goitein', given='Benedek', surname='Goitein', sex='M', living=False, generation=7, line='justus', confidence='high',
    birth={'date': '', 'display': '22 August 1843 (tree) or c. 1848 (age 73 at death)', 'place': 'Hőgyész, Tolna, Hungary (per tree)'},
    death={'date': '1921-08-06', 'display': '6 August 1921', 'place': 'Budapest, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary (per tree)', deathPlace='Budapest VII, Murányi u. 30, Hungary',
    summary='Watchmaker (órasműves) in Budapest; son of Rabbi Hermann (Ármin) Goitein and Sarolta Teller; probably a brother of Verona Goitein Friedenthal.',
    story=['Benedek Goitein, a watchmaker (órasműves), died in Budapest on 6 August 1921 at 7 p.m. at Budapest VII, Murányi u. 30, aged 73, and was registered on 7 August 1921 as entry no. 1202 of the Budapest VI district death register. The entry names his wife as Goitein Netti, his parents as the late Goitein Ármin (Hermann) and the late Teller Sarolta, and the cause as pneumonia (tüdőlob).',
        'The FamilySearch tree lists Benedek Goitein (22 August 1843 – 6 August 1921) as a son of Herman Goitein and Sarolta Teller and a brother of Verona. The death date and parents’ names match the death entry; the age 73 implies a birth about 1848 and conflicts with the tree’s 1843. The watchmaker’s trade fits a son of the Hőgyész rabbi. The brother link to Verona is probable-high.'],
    facts=[
        {'label': 'Died', 'value': '6 August 1921 · Budapest VII, Murányi u. 30 (entry no. 1202)', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Watchmaker (órasműves)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Hermann (Ármin) Goitein and Sarolta Teller — named in his death entry', 'confidence': 'high'},
        {'label': 'Born', 'value': '22 August 1843 (tree) or c. 1848 (age 73 at death; conflict)', 'confidence': 'medium'},
        {'label': 'Wife', 'value': 'Netti Goitein', 'confidence': 'high'},
        {'label': 'Sister', 'value': 'Verona Goitein Friedenthal (probable-high)', 'confidence': 'medium-high'},
    ],
    father='J_HermannGoitein', mother='J_SaroltaTeller',
    sources=['X115', 'X128', 'X110', 'X98'], tags=['goitein', 'justus'],
    notes='Death entry names his parents; the tree makes him Verona’s brother. Age 73 conflicts with tree birth year 1843.')
_named_spouse('J_Benedek', 'Netti Goitein', '', '', 'Wife, named in his 1921 death entry', 'high')

# --- Generation 5: Friderika's half-siblings ---
add_person('J_Ignac', name='Ignác Friedenthal', displayName='Ignác Friedenthal', given='Ignác', surname='Friedenthal', sex='M', living=False, generation=5, line='justus', confidence='medium-high',
    birth={'date': '1875-07-25', 'display': '25 July 1875', 'place': 'Bátaszék, Tolna, Hungary'},
    death={'date': '', 'display': '', 'place': ''},
    birthPlace='Bátaszék, Tolna, Hungary',
    summary='Grocer (szatócs) at Kecskemét; born at Bátaszék in 1875 to Rafael Friedenthal and Natália Braun; probably Friderika Friedenthal’s paternal half-brother.',
    story=['Ignác Friedenthal was born at Bátaszék, Tolna County, on 25 July 1875. At Kecskemét on 4 November 1902 (entry no. 344) he married Matilda Berger, born at Bánfalva (?) in Békés County on 9 October 1880, daughter of the day-labourer Sámuel Berger. The entry describes him as a szatócs (grocer), Israelite, living at Kecskemét, Szolnoki hegy (?) 111, and names his father as Friedenthal Rafael, grocer of Mucsi, and his mother as the late wife of Rafael Friedenthal, née Braun Natália.',
        'He is therefore probably Friderika Friedenthal’s paternal half-brother: the father’s name Rafael Friedenthal, the Mucsi–Kecskemét setting and the FamilySearch tree all point that way, but no record names Friderika and Ignác together as siblings. The identification is rated medium-high.'],
    facts=[
        {'label': 'Born', 'value': '25 July 1875 · Bátaszék, Tolna (marriage entry no. 344)', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Grocer (szatócs), Kecskemét, 1902', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Rafael Friedenthal of Mucsi and the late Natália Braun (probable identification with Friderika’s father)', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Matilda Berger · 4 November 1902 · Kecskemét', 'confidence': 'high'},
        {'label': 'Relationship', 'value': 'Probable paternal half-brother of Friderika Friedenthal', 'confidence': 'medium-high'},
    ],
    father='J_Rafael', mother='J_Natalia',
    sources=['X113', 'X112', 'X94', 'X98'], tags=['friedenthal', 'justus'],
    notes='Half-brother link is probable (medium-high), resting on his father’s name and the family setting; no record names the two as siblings.')
_named_spouse('J_Ignac', 'Matilda Berger', '4 November 1902', 'Kecskemét, Hungary', 'Born 9 October 1880, Bánfalva (?), Békés County; daughter of Sámuel Berger', 'documented')

add_person('J_Adolfine', name='Adolfine Taubmann née Rubin', displayName='Adolfine Rubin Taubmann', given='Adolfine', surname='Rubin', sex='F', living=False, generation=5, line='justus', confidence='high',
    birth={'date': '', 'display': 'c. 1871 (age 56 at death; tree: 1871)', 'place': 'Kecskemét (per death entry; tree says Bonyhád)'},
    death={'date': '1927-01-07', 'display': '7 January 1927', 'place': 'Budapest, Hungary'},
    birthPlace='Kecskemét (per death entry; tree says Bonyhád)', deathPlace='Budapest, Hungary',
    summary='Daughter of Adolf Rubin and Verona Goitein; wife of Zoltán Taubmann; Friderika Friedenthal’s maternal half-sister; died in Budapest on 7 January 1927.',
    story=['Adolfine Rubin was born about 1871, the daughter of Adolf Rubin and Verona Goitein before Verona’s marriage to Rafael Friedenthal. She married Zoltán Taubmann and died in Budapest on 7 January 1927, registered on 11 January 1927 as entry no. 90 of the Budapest VI district (Damjanich utca) death register. The entry calls her Taubmann Zoltánné, née Rubin Adolfine, Israelite, aged 56, of Kecskemét, and names her husband Zoltán Taubmann and her parents as the late Rubin Adolf and the late Goitein Veronika.',
        'She was therefore Friderika Friedenthal’s maternal half-sister. The FamilySearch tree gives her dates as 1871–1927 and Bonyhád as her birthplace; the death entry points to Kecskemét.'],
    facts=[
        {'label': 'Born', 'value': 'c. 1871 · Kecskemét (death entry) or Bonyhád (tree)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '7 January 1927 · Budapest (entry no. 90)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Adolf Rubin and Verona Goitein — named in her death entry', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'Zoltán Taubmann', 'confidence': 'high'},
        {'label': 'Relationship', 'value': 'Maternal half-sister of Friderika Friedenthal', 'confidence': 'high'},
    ],
    father='J_AdolfRubin', mother='J_Verona',
    sources=['X114', 'X110', 'X98'], tags=['rubin', 'goitein', 'justus'],
    notes='Death entry proves the parentage and the half-sister relationship. Birthplace conflict: Kecskemét (entry) vs Bonyhád (tree).')
_named_spouse('J_Adolfine', 'Zoltán Taubmann', '', '', 'Husband, named in her 1927 death entry', 'high')

# ---------------------------------------------------------------------------
# 4. George's siblings, their spouses and the Brazilian line
# ---------------------------------------------------------------------------

add_person('J_Ferenc', name='Ferenc Jusztus / Justus', displayName='Ferenc Justus', given='Ferenc', surname='Justus', sex='M', living=False, generation=4, line='justus', confidence='high',
    birth={'date': '1915-03-19', 'display': '19 March 1915', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '2003-11-21', 'display': '21 November 2003 (tree/OFB only)', 'place': 'Budapest, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Budapest, Hungary',
    summary='Construction draftsman (építési rajzoló); son of Lajos Jusztus and Frida Friedenthal; married Etelka Billitzer in Budapest in 1940; labour-battalion serviceman listed missing, then recorded as a DEGOB survivor; said to have died in Budapest in 2003.',
    story=[
        'Ferenc Jusztus/Justus was born at Hőgyész on 19 March 1915, the son of Lajos Jusztus and Frida née Friedenthal. The date and place come from his Budapest marriage entry of 17 December 1940 and are confirmed by his Yad Vashem labour-battalion record (mother Frida, maiden name Friedenthal) and the Hőgyész family book; no 1915 birth-register image has been read.',
        'On 17 December 1940 at Budapest he married Etelka Billitzer, born at Debrecen on 2 August 1916; the entry describes him as a construction draftsman (építési rajzoló) living at Budapest IV, Rákóczi út 60, and names his parents as Jusztus Lajos and Friedenthal Frida. His father is probably the witness recorded in the witness column as Jusztus Lajos of Rákóczi út 40, though the signature reads “Jusztusz János.”',
        'In 1944 the Yad Vashem “Nevek” labour-battalion list records Ferentz Jusztusz (born 19 March 1915, mother Frida née Friedenthal) in forced-labour unit 101/52 TMSZ, status missing; the DEGOB card file of survivors who returned to Hungary in 1945–46 lists Ferencz Jusztusz, born 1915 at Hőgyész, mother Frida, builder, as “survived.” The family book and FamilySearch tree say he died at Budapest on 21 November 2003; no civil death record or obituary has been read. No American emigration was found for him.'
    ],
    facts=[
        {'label': 'Born', 'value': '19 March 1915 · Hőgyész (1940 marriage entry; Yad Vashem; OFB)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Lajos Jusztus/Justus and Frida/Friderika Friedenthal', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Construction draftsman (építési rajzoló), 1940; builder, 1945–46', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Etelka Billitzer · 17 December 1940 · Budapest (entry no. 1644)', 'confidence': 'high'},
        {'label': 'War', 'value': 'Labour battalion 101/52 TMSZ — “missing” on the Nevek list; “survived” on the DEGOB card', 'confidence': 'high'},
        {'label': 'Died', 'value': '21 November 2003 · Budapest (FamilySearch tree and OFB only)', 'confidence': 'medium'},
    ],
    father='J_Lajos', mother='J_Friderica',
    sources=['X111', 'X119', 'X102', 'X96', 'X97'],
    tags=['justus', 'holocaust-survivor'],
    notes='Status conflict kept: “missing” on the labour-battalion list (item 5287725) vs “survived” on the DEGOB survivor card (item 7491654); both can be true in sequence. Death in 2003 rests on the tree/OFB only. The 1940 witness signature read as “Jusztusz János” is not treated as Lajos’s certain signature.')

add_person('J_Etelka', name='Etelka Jusztus née Billitzer', displayName='Etelka Billitzer', given='Etelka', surname='Billitzer', sex='F', living=False, generation=4, line='justus', confidence='medium-high',
    birth={'date': '1916-08-02', 'display': '2 August 1916', 'place': 'Debrecen, Hungary'},
    death={'date': '', 'display': '', 'place': ''},
    birthPlace='Debrecen, Hungary',
    summary='Born at Debrecen on 2 August 1916; married Ferenc Jusztus at Budapest on 17 December 1940; named in his Yad Vashem labour-battalion record as the wife of Ferencz Jusztusz.',
    story=['Etelka Billitzer was born at Debrecen on 2 August 1916. On 17 December 1940 at Budapest (entry no. 1644) she married Ferenc Jusztus, construction draftsman; the entry names her parents as Jónás Billitzer and Julianna Krausz (the mother’s name read tentatively) and gives her residence in Budapest. Her later life and death have not been found.'],
    facts=[
        {'label': 'Born', 'value': '2 August 1916 · Debrecen (Budapest marriage entry no. 1644)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Jónás Billitzer and Julianna Krausz (reading probable)', 'confidence': 'medium'},
        {'label': 'Married', 'value': 'Ferenc Jusztus · 17 December 1940 · Budapest', 'confidence': 'high'},
    ],
    father=None, mother=None, sources=['X111', 'X119'], tags=['justus', 'billitzer'],
    notes='Death details not found; treated as deceased only because no living evidence exists (born 1916).')

add_person('J_Jozsef', name='József Jusztus / Justus', displayName='József Justus', given='József', surname='Justus', sex='M', living=False, generation=4, line='justus', confidence='high',
    birth={'date': '1918-02-10', 'display': '10 February 1918', 'place': 'Pécs, Baranya, Hungary'},
    death={'date': '1976-07-28', 'display': '28 July 1976 (tree/OFB only)', 'place': 'Haifa, Israel'},
    birthPlace='Pécs, Baranya, Hungary (pécsváradi országút 54)', deathPlace='Haifa, Israel',
    summary='Born at Pécs on 10 February 1918, the son of Jusztusz Lajos and Friedenthal Friderika; married Erzsébet in Budapest in 1938; said to have died and been buried at Haifa, Israel, on 28 July 1976.',
    story=[
        'József Jusztus/Justus was born at Pécs on 10 February 1918 and registered there on 27 February 1918, entry no. 124; the register names his parents as Jusztusz Lajos (a steam-mill supervisor, reading uncertain) and Friedenthal Friderika, both aged 28, living at Pécs, pécsváradi országút 54. The entry independently ties him to the same parents as George.',
        'The FamilySearch tree records his marriage in Budapest on 13 November 1938 to Erzsébet (born 30 January 1920, died 25 August 1988; surname not researched). It also says he died and was buried at Haifa, Israel, on 28 July 1976, and the Hőgyész family book agrees on the death date and place; no Israeli record has been read.'
    ],
    facts=[
        {'label': 'Born', 'value': '10 February 1918 · Pécs (birth entry no. 124, registered 27 February 1918)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Jusztusz Lajos and Friedenthal Friderika — named in his birth entry', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Erzsébet · 13 November 1938 · Budapest (FamilySearch tree only)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '28 July 1976 · Haifa, Israel (tree and OFB only)', 'confidence': 'medium'},
    ],
    father='J_Lajos', mother='J_Friderica',
    sources=['X95', 'X102', 'X96', 'X97'], tags=['justus'],
    notes='Birth and parentage proved by the 1918 Pécs birth entry. Marriage and death rest on the FamilySearch tree and Hőgyész family book.')
_named_spouse('J_Jozsef', 'Erzsébet (surname not researched)', '13 November 1938', 'Budapest', 'Born 30 January 1920, died 25 August 1988 — FamilySearch tree only', 'medium')

add_person('J_Janos', name='János (Janos, “Jano”) Justus', displayName='János “Jano” Justus', given='János', surname='Justus', sex='M', living=False, generation=4, line='justus', confidence='medium-high',
    birth={'date': '1920-03-01', 'display': '1 March 1920', 'place': 'Pécs, Baranya, Hungary'},
    death={'date': '2013-06-10', 'display': '10 June 2013', 'place': 'São Paulo, Brazil'},
    birthPlace='Pécs, Baranya, Hungary', deathPlace='São Paulo, Brazil',
    summary='Son of Lajos Justus and Friderica Friedenthal; Holocaust survivor who went to Brazil; civil engineer and construction entrepreneur in São Paulo; husband of Lídia Weiß; probably the father of Roberto Justus; died at São Paulo on 10 June 2013.',
    story=[
        'János — Janos, “Jano” in Brazil — was born at Pécs on 1 March 1920 according to the Hőgyész family book and the FamilySearch tree; no birth-register entry has been read. He was the son of Lajos Justus and Friderica Friedenthal and lived with them at Harc, Tolna County, before the war. His Yad Vashem survivor page names his parents as Lajos (“Laiosh”) and Friderica (“Frederika”) of Harc, records him as alive after the war, and gives his post-war location as Brazil. He also submitted the Pages of Testimony for his parents in São Paulo in October 1984.',
        'In his son Roberto’s memoir, Janos fled Hungary via Paris in 1948 with his wife Lídia, his mother-in-law Helena and his elder daughter Julianne, and reached São Paulo, where in 1952 he set up a new construction company with Lucas Nogueira Garcez. Brazilian press at his death describes him as an engineer and businessman who came from Hungary to Brazil with his wife Lídia after the Second World War. He died at São Paulo on 10 June 2013 aged 92; his funeral began at 9 a.m. on 11 June at the Cemitério Israelita do Butantã and he was buried there at noon, leaving his wife Lídia and children Roberto, Julianne and Catarina.',
        'The identification of the Brazilian Janos with Lajos and Friderika’s son rests on the convergence of his own Yad Vashem survivor page, the Pages of Testimony he submitted for Lajos and Friderica, the Hőgyész family book and the FamilySearch tree; no civil record naming his parents has been read. That he is Roberto Justus’s father is likewise probable: public press, his son’s book and the matching name, wife, dates and burial all agree, but no civil record has been seen. If both links hold, Roberto Justus is George’s nephew.'
    ],
    facts=[
        {'label': 'Born', 'value': '1 March 1920 · Pécs (FamilySearch tree and OFB; no birth entry read)', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Lajos Justus and Friderica Friedenthal (his own Yad Vashem survivor page; Pages of Testimony he submitted for them)', 'confidence': 'high'},
        {'label': 'Wife', 'value': 'Lídia Weiß (1920–2005)', 'confidence': 'medium-high'},
        {'label': 'Wartime residence', 'value': 'Harc, Tolna, Hungary', 'confidence': 'high'},
        {'label': 'Post-war', 'value': 'Brazil — via Paris in 1948 per family memoir; São Paulo from 1952', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '10 June 2013 · São Paulo, aged 92; buried 11 June 2013, Cemitério Israelita do Butantã', 'confidence': 'high'},
        {'label': 'Children', 'value': 'Roberto (b. 1955), Julianne, Catarina — public press/books; relationship probable', 'confidence': 'medium'},
    ],
    father='J_Lajos', mother='J_Friderica',
    sources=['X118', 'X14', 'X15', 'X96', 'X99', 'X100', 'X101', 'X97'],
    tags=['justus', 'brazil', 'holocaust-survivor'],
    notes='Parentage rests on his Yad Vashem survivor page and the Pages of Testimony he submitted for Lajos and Friderica, plus OFB/tree; no birth register naming his parents has been read. The Roberto Justus link is probable, not proved by a civil record. Only public facts are recorded.')

add_person('J_Lidia', name='Lídia Justus née Weiß', displayName='Lídia Weiß', given='Lídia', surname='Weiß', sex='F', living=False, generation=4, line='justus', confidence='medium-high',
    birth={'date': '1920-05-17', 'display': '17 May 1920', 'place': 'Eger, Heves, Hungary'},
    death={'date': '2005-05-27', 'display': '27 May 2005', 'place': 'São Paulo, Brazil'},
    birthPlace='Eger, Heves, Hungary', deathPlace='São Paulo, Brazil',
    summary='Born at Eger on 17 May 1920; wife of János “Jano” Justus; mother of Roberto Justus per public press and books; died at São Paulo on 27 May 2005; submitted Yad Vashem Pages of Testimony for her father Gyula Weisz and her aunt Iren Stern.',
    story=[
        'Lídia Weiß was born at Eger, Heves County, on 17 May 1920, according to the Hőgyész family book, the FamilySearch tree and a family quotation in Brazilian press. She married János (Janos) Justus and went with him via Paris to Brazil; in Roberto Justus’s memoir it is Lídia’s mother Helena who travelled with them. She died at São Paulo on 27 May 2005 aged 85.',
        'At Yad Vashem, a Lidia Justus appears as the daughter who submitted the Page of Testimony for Gyula Weisz (born at Eger on 26 December 1894, died at Felixdorf, Austria, in 1945) and as the niece who submitted the page for Iren Stern née Schvarcz (murdered at Auschwitz). Those submitter rows fit her birthplace and married name but do not name her parents. That she is Roberto Justus’s mother rests on public press and books, not a civil record.'
    ],
    facts=[
        {'label': 'Born', 'value': '17 May 1920 · Eger, Heves, Hungary', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '27 May 2005 · São Paulo, Brazil', 'confidence': 'medium-high'},
        {'label': 'Husband', 'value': 'János (Janos) Justus', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Roberto (b. 1955), Julianne, Catarina — per public press/books (probable)', 'confidence': 'medium'},
        {'label': 'Yad Vashem', 'value': 'Submitter of Pages of Testimony for Gyula Weisz (father) and Iren Stern (aunt) as “Lidia Justus”', 'confidence': 'high'},
    ],
    father=None, mother=None, sources=['X99', 'X96', 'X100', 'X101', 'X123'], tags=['justus', 'brazil', 'weiss'],
    notes='Maiden name given as Weiß/Weiss/Weisz in different sources. Only public facts recorded.')

add_person('J_Roberto', name='Roberto Luiz Justus', displayName='Roberto Luiz Justus', given='Roberto Luiz', surname='Justus', sex='M', living=True, generation=3, line='justus', confidence='medium',
    birth={'date': '1955-04-30', 'display': '30 April 1955', 'place': 'São Paulo, Brazil'},
    death={'date': '', 'display': '', 'place': ''},
    birthPlace='São Paulo, Brazil',
    summary='Brazilian businessman and television presenter, born at São Paulo on 30 April 1955; publicly described as the son of Janos and Lídia Justus, Hungarian Jewish immigrants. If the Janos of São Paulo is Lajos and Friderika’s son, he is George’s nephew — a probable, not proved, link.',
    story=['Roberto Luiz Justus, businessman and television presenter, was born at São Paulo on 30 April 1955. Public press and his own book identify him as the son of Janos (“Jano”) and Lídia Justus, Hungarian Jewish immigrants. If the Janos who died at São Paulo in 2013 is Lajos and Friderika’s son — as his Yad Vashem page, the Hőgyész family book and the FamilySearch tree indicate — then Roberto is a grandson of Lajos and Friderika and a nephew of George, Ferenc and József. No birth or civil record naming Janos’s parents has been read, and the link is marked probable only.',
        'This entry records only public facts: name, birth date and place, occupation and publicly reported parentage. No private or contact details are included, and no contact has been made.'],
    facts=[
        {'label': 'Born', 'value': '30 April 1955 · São Paulo, Brazil (public biography)', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Businessman and television presenter', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Janos and Lídia Justus (public press/books) — probable, no civil record seen', 'confidence': 'medium'},
        {'label': 'Relationship to the archive family', 'value': 'Probably a grandson of Lajos and Friderika; probably George’s nephew — lead/probable only', 'confidence': 'medium'},
    ],
    father='J_Janos', mother='J_Lidia',
    sources=['X100', 'X101', 'X99'], tags=['justus', 'brazil', 'public-figure'],
    notes='Living public figure. Only public facts. Parentage is probable (converging press/books), not proved by a civil record naming Janos’s parents.')

# ---------------------------------------------------------------------------
# 5. Lajos's ten siblings (children of Móricz and Nina) and Miksa's household
# ---------------------------------------------------------------------------

add_person('J_Etel', name='Etel Justus Ungar', displayName='Etel Justus Ungar', given='Etel', surname='Justus', sex='F', living=False, generation=5, line='justus', confidence='medium',
    birth={'date': '1884-04-02', 'display': '2 April 1884', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1942-12-02', 'display': '2 December 1942', 'place': 'Hőgyész, Tolna, Hungary'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Hőgyész, Tolna, Hungary',
    summary='Lajos Justus’s eldest sister; born at Hőgyész in 1884, married Josef Ungar in 1902, died at Hőgyész in 1942.',
    story=['Etel Justus was born at Hőgyész on 2 April 1884, a daughter of Móricz Justus and Nina Guthmann. The Hőgyész family book says she married Josef Ungar in 1902 and died at Hőgyész on 2 December 1942. These details rest on the compiled family book alone; no civil record has been read.'],
    facts=[{'label': 'Born', 'value': '2 April 1884 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Died', 'value': '2 December 1942 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Parents', 'value': 'Móricz Justus and Nina Guthmann (OFB)', 'confidence': 'medium'}, {'label': 'Married', 'value': 'Josef Ungar · 1902 (OFB only)', 'confidence': 'medium'}],
    father='J_Moricz', mother='J_Nina', sources=['X97'], tags=['justus'])
_named_spouse('J_Etel', 'Josef Ungar', '1902', '', 'Husband — Hőgyész family book only', 'medium')

add_person('J_Blanka', name='Berta (Blanka) Justus Fürst', displayName='Blanka (Berta) Justus Fürst', given='Berta (Blanka)', surname='Justus', sex='F', living=False, generation=5, line='justus', confidence='high',
    birth={'date': '1885-09-29', 'display': '29 September 1885', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1944-08-15', 'display': '15 August 1944', 'place': 'Auschwitz, Poland'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Auschwitz, Poland',
    summary='Lajos Justus’s sister; born at Hőgyész in 1885, married Ludwig (Lajos) Fürst in 1907, lived at Nagykónyi; murdered at Auschwitz on 15 August 1944.',
    story=['Berta, also called Blanka, Justus was born at Hőgyész on 29 September 1885, a daughter of Móricz Justus and Nina Guthmann. She married Ludwig (Lajos) Fürst in 1907 and lived at Nagykónyi, Tolna County, according to the Hőgyész family book.',
        'Yad Vashem records Blanka Fuerst née Jusztus, born 1885 at Hőgyész, resident at Nagykónyi, married to Lajos, as murdered at Auschwitz in 1944. Her record names her father Mor and her mother “Lina” née Gutmann — corroborating her parents and linking her to Lajos’s family. The family book gives the death date 15 August 1944, the same date it gives for her sister Paula; the Yad Vashem record says only 1944.'],
    facts=[{'label': 'Born', 'value': '29 September 1885 · Hőgyész (OFB; YV: 1885)', 'confidence': 'high'}, {'label': 'Died', 'value': '15 August 1944 · Auschwitz (OFB; YV: 1944)', 'confidence': 'high'}, {'label': 'Parents', 'value': 'Mor/Móricz Justus and Nina/Lina née Guttmann — named in her Yad Vashem record', 'confidence': 'high'}, {'label': 'Husband', 'value': 'Ludwig (Lajos) Fürst (m. 1907 per OFB)', 'confidence': 'medium'}, {'label': 'Residence', 'value': 'Nagykónyi, Tolna (Yad Vashem)', 'confidence': 'high'}],
    father='J_Moricz', mother='J_Nina', sources=['X108', 'X97', 'X96'], tags=['justus', 'holocaust-victim'])
_named_spouse('J_Blanka', 'Ludwig (Lajos) Fürst', '1907', '', 'Husband; named as Lajos in her Yad Vashem record (m. 1907 per OFB)', 'medium')

add_person('J_Sarolta', name='Charlotte (Sarolta) Justus Deutsch', displayName='Sarolta (Charlotte) Justus Deutsch', given='Charlotte (Sarolta)', surname='Justus', sex='F', living=False, generation=5, line='justus', confidence='high',
    birth={'date': '1887-01-09', 'display': '9 January 1887', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1944', 'display': '1944 (exact date not stated)', 'place': 'Auschwitz, Poland'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Auschwitz, Poland',
    summary='Lajos Justus’s sister; born at Hőgyész in 1887, married Josef (Eugenio) Deutsch in 1909, lived at Hőgyész; murdered at Auschwitz.',
    story=['Charlotte, also called Sarolta, Justus was born at Hőgyész on 9 January 1887, a daughter of Móricz Justus and Nina Guthmann. She married Josef (Eugenio) Deutsch in 1909 and lived at Hőgyész, according to the Hőgyész family book.',
        'Yad Vashem records Sarolta Deutsch née Iusztusz, born at Hőgyész, wife of Eugenio, resident at Hőgyész, as murdered at Auschwitz. The record is a Page of Testimony submitted by her daughter Arpad Deri Deutsch; it does not give a death date.'],
    facts=[{'label': 'Born', 'value': '9 January 1887 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Died', 'value': '1944 · Auschwitz (Yad Vashem; exact date not stated)', 'confidence': 'high'}, {'label': 'Parents', 'value': 'Móricz Justus and Nina Guthmann (OFB; Yad Vashem names her as Iusztusz of Hőgyész)', 'confidence': 'medium-high'}, {'label': 'Husband', 'value': 'Josef (Eugenio) Deutsch (m. 1909 per OFB)', 'confidence': 'medium-high'}],
    father='J_Moricz', mother='J_Nina', sources=['X108', 'X97', 'X96'], tags=['justus', 'holocaust-victim'],
    notes='Parental link rests on the OFB identification of Charlotte/Sarolta Deutsch with Sarolta Justus; the Yad Vashem Page of Testimony (by her daughter) confirms name, husband, residence and Auschwitz.')
_named_spouse('J_Sarolta', 'Josef (Eugenio) Deutsch', '1909', '', 'Husband; named as Eugenio in her Yad Vashem record (m. 1909 per OFB)', 'medium')

add_person('J_Armin', name='Armin Jusztusz / Justus', displayName='Armin Justusz', given='Armin', surname='Jusztusz', sex='M', living=False, generation=5, line='justus', confidence='medium',
    birth={'date': '1888-06-16', 'display': '16 June 1888', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '', 'display': 'Deceased (date unknown)', 'place': ''},
    birthPlace='Hőgyész, Tolna, Hungary',
    summary='Lajos Justus’s brother, born at Hőgyész on 16 June 1888; his later life and death are not recorded beyond “deceased” in the Hőgyész family book.',
    story=['Armin Jusztusz/Justus was born at Hőgyész on 16 June 1888, a son of Móricz Justus and Nina Guthmann. The Hőgyész family book records only that he was deceased; no occupation, marriage, place of death or fate is given, and no other record has been found.'],
    facts=[{'label': 'Born', 'value': '16 June 1888 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Later life', 'value': '“Deceased”; nothing further recorded', 'confidence': 'open'}],
    father='J_Moricz', mother='J_Nina', sources=['X97'], tags=['justus', 'open'])

add_person('J_Adolf', name='Adolf Jusztusz / Justus', displayName='Adolf Justusz', given='Adolf', surname='Jusztusz', sex='M', living=False, generation=5, line='justus', confidence='medium',
    birth={'date': '1893-01-26', 'display': '26 January 1893', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '', 'display': 'Deceased (date unknown)', 'place': ''},
    birthPlace='Hőgyész, Tolna, Hungary',
    summary='Lajos Justus’s brother, born at Hőgyész on 26 January 1893; his later life and death are not recorded beyond “deceased” in the Hőgyész family book.',
    story=['Adolf Jusztusz/Justus was born at Hőgyész on 26 January 1893, a son of Móricz Justus and Nina Guthmann. The Hőgyész family book records only that he was deceased; no occupation, marriage, place of death or fate is given, and no other record has been found.'],
    facts=[{'label': 'Born', 'value': '26 January 1893 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Later life', 'value': '“Deceased”; nothing further recorded', 'confidence': 'open'}],
    father='J_Moricz', mother='J_Nina', sources=['X97'], tags=['justus', 'open'])

add_person('J_Miksa', name='Miksa Jusztusz / Justus', displayName='Miksa Justusz', given='Miksa', surname='Jusztusz', sex='M', living=False, generation=5, line='justus', confidence='medium',
    birth={'date': '1894-04-24', 'display': '24 April 1894', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '', 'display': 'Deceased (date unknown)', 'place': ''},
    birthPlace='Hőgyész, Tolna, Hungary',
    summary='Lajos Justus’s brother; textile merchant at Hőgyész; his wife Erzsébet (Beila) Weiß and children Zsuzsanna, Terézia and György were murdered in 1944–45; he also married Margit Linksz; his own fate is recorded only as “deceased.”',
    story=['Miksa Jusztusz/Justus was born at Hőgyész on 24 April 1894, a son of Móricz Justus and Nina Guthmann, and became a textile merchant. The Hőgyész family book gives his wife as Elisabeth (Beila) Weiß and their children as Zsuzsanna (b. 1922), Terézia (b. 1924) and György (b. 1929); it also names a second wife, Margit Linksz.',
        'Yad Vashem records his wife Erzsébet Beila Jusztusz née Weiss, born 1893, wife of Miksa, in the Hőgyész ghetto and murdered at Auschwitz on 8 July 1944. His daughters Zsuzsanna and Terezia appear on the transport from Auschwitz to Stutthof of 14 August 1944, and his son György died at Mauthausen on 31 March 1945. The Yad Vashem records for György and for Edit (b. 1931, d. Auschwitz 8 July 1944) name the parents as Béla and Beila; that does not match the family book’s Miksa and is kept as a conflict. Miksa’s own fate is recorded only as “deceased”; no date or place of death has been found.'],
    facts=[{'label': 'Born', 'value': '24 April 1894 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Occupation', 'value': 'Textile merchant (OFB)', 'confidence': 'medium'}, {'label': 'Parents', 'value': 'Móricz Justus and Nina Guthmann (OFB)', 'confidence': 'medium'}, {'label': 'Wife', 'value': 'Elisabeth (Beila) Weiß — named as husband Miksa in her Yad Vashem record', 'confidence': 'medium-high'}, {'label': 'Children', 'value': 'Zsuzsanna (b. 1922), Terézia (b. 1924), György (b. 1929) — all murdered 1944–45', 'confidence': 'medium-high'}, {'label': 'Fate', 'value': '“Deceased” (OFB); date and place unknown', 'confidence': 'open'}],
    father='J_Moricz', mother='J_Nina', sources=['X97', 'X122', 'X121'], tags=['justus', 'open'])
_named_spouse('J_Miksa', 'Margit Linksz', '', '', 'Second wife — Hőgyész family book only', 'medium')

add_person('J_Josef', name='Josef Jusztusz / Justus', displayName='Josef Jusztusz (1895–1916)', given='Josef', surname='Jusztusz', sex='M', living=False, generation=5, line='justus', confidence='medium',
    birth={'date': '1895-09-16', 'display': '16 September 1895', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1916-07-16', 'display': '16 July 1916', 'place': 'Hodonín (Hodonin), Moravia'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Hodonín, Moravia',
    summary='Lajos Justus’s brother, born at Hőgyész on 16 September 1895; died at Hodonín, Moravia, on 16 July 1916 during the First World War, according to the Hőgyész family book.',
    story=['Josef Jusztusz/Justus was born at Hőgyész on 16 September 1895, a son of Móricz Justus and Nina Guthmann. The Hőgyész family book records that he died at Hodonín (Hodonin), Moravia, on 16 July 1916, in the middle of the First World War. No military or civil record has been read; the family book is the only source. He is not to be confused with his nephew József, George’s brother, born in 1918.'],
    facts=[{'label': 'Born', 'value': '16 September 1895 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Died', 'value': '16 July 1916 · Hodonín, Moravia (OFB only)', 'confidence': 'medium'}],
    father='J_Moricz', mother='J_Nina', sources=['X97'], tags=['justus'])

add_person('J_Salamon', name='Salamon Jusztusz / Justus', displayName='Salamon Jusztusz', given='Salamon', surname='Jusztusz', sex='M', living=False, generation=5, line='justus', confidence='medium',
    birth={'date': '1897-02-22', 'display': '22 February 1897', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '', 'display': 'Deceased (date unknown)', 'place': ''},
    birthPlace='Hőgyész, Tolna, Hungary',
    summary='Lajos Justus’s brother, born at Hőgyész on 22 February 1897; his later life and death are not recorded beyond “deceased” in the Hőgyész family book.',
    story=['Salamon Jusztusz/Justus was born at Hőgyész on 22 February 1897, a son of Móricz Justus and Nina Guthmann. The Hőgyész family book records only that he was deceased; no occupation, marriage, place of death or fate is given. A Yad Vashem “Sándor Jusztusz” (b. 22 February 1897, waiter, Budapest, survived) shares his birth date, but no record links the two names and they are not merged.'],
    facts=[{'label': 'Born', 'value': '22 February 1897 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Later life', 'value': '“Deceased”; nothing further recorded', 'confidence': 'open'}],
    father='J_Moricz', mother='J_Nina', sources=['X97', 'X121'], tags=['justus', 'open'])

add_person('J_Paula', name='Paula Justus Fürst', displayName='Paula Justus Fürst', given='Paula', surname='Justus', sex='F', living=False, generation=5, line='justus', confidence='high',
    birth={'date': '1898-06-14', 'display': '14 June 1898', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1944-08-15', 'display': '15 August 1944', 'place': 'Auschwitz, Poland'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Auschwitz, Poland',
    summary='Lajos Justus’s youngest sister; born at Hőgyész in 1898, married Simon Fürst in 1919, lived at Dombóvár; murdered at Auschwitz on 15 August 1944.',
    story=['Paula Justus was born at Hőgyész on 14 June 1898, a daughter of Móricz Justus and Nina Guthmann. She married Simon Fürst in 1919 and lived at Dombóvár, according to the Hőgyész family book.',
        'Yad Vashem records Paula Fuerst née Jusztus, born at Hőgyész in 1898, resident at Dombóvár, murdered at Auschwitz in 1944. The record gives her date of birth as 14 June 1898, her father as Mor, her mother as Nina née Guttmann and her husband as Simon — an independent confirmation of her parents’ names. The family book gives the death date 15 August 1944.'],
    facts=[{'label': 'Born', 'value': '14 June 1898 · Hőgyész (OFB; Yad Vashem)', 'confidence': 'high'}, {'label': 'Died', 'value': '15 August 1944 · Auschwitz (OFB; Yad Vashem: 1944)', 'confidence': 'high'}, {'label': 'Parents', 'value': 'Mor/Móricz Justus and Nina née Guttmann — named in her Yad Vashem record', 'confidence': 'high'}, {'label': 'Husband', 'value': 'Simon Fürst (m. 1919 per OFB)', 'confidence': 'high'}, {'label': 'Residence', 'value': 'Dombóvár, Tolna (Yad Vashem)', 'confidence': 'high'}],
    father='J_Moricz', mother='J_Nina', sources=['X108', 'X97', 'X96'], tags=['justus', 'holocaust-victim'])
_named_spouse('J_Paula', 'Simon Fürst', '1919', '', 'Husband; named in her Yad Vashem record (m. 1919 per OFB); of Dombóvár', 'high')

add_person('J_Imre', name='Imre Jusztusz / Justus', displayName='Imre Jusztusz (1902–)', given='Imre', surname='Jusztusz', sex='M', living=False, generation=5, line='justus', confidence='medium',
    birth={'date': '1902-08-09', 'display': '9 August 1902', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '', 'display': 'Died in Boldyrevka, Russia (date not stated)', 'place': 'Boldyrevka, Russia'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Boldyrevka, Russia',
    summary='Lajos Justus’s youngest brother, born at Hőgyész on 9 August 1902; died in Boldyrevka, Russia, on the Soviet forced-labour front, according to the Hőgyész family book.',
    story=['Imre Jusztusz/Justus was born at Hőgyész on 9 August 1902, the youngest child of Móricz Justus and Nina Guthmann. The Hőgyész family book records that he died at Boldyrevka, Russia, on the Soviet forced-labour front, without a date.',
        'He is distinct from his nephew Imre Jusztusz (born 3 July 1910 at Hőgyész, son of Jakob Jonathan Justus and Theresia/Terez Kohn), who appears in the Yad Vashem “Nevek” labour-battalion list (item 5287727, missing at Boldyrevka) and in the family book as the same-name cousin György’s brother. The two Imres are not merged.'],
    facts=[{'label': 'Born', 'value': '9 August 1902 · Hőgyész (OFB)', 'confidence': 'medium'}, {'label': 'Died', 'value': 'Boldyrevka, Russia (OFB; date not stated)', 'confidence': 'medium'}, {'label': 'Distinct from', 'value': 'Nephew Imre Jusztusz (b. 1910), son of Jakob Jonathan Justus — Yad Vashem 5287727', 'confidence': 'high'}],
    father='J_Moricz', mother='J_Nina', sources=['X97', 'X108', 'X98'], tags=['justus'],
    notes='Distinct from nephew Imre Jusztusz (b. 3 July 1910), son of Jakob Jonathan Justus and Theresia Kohn, Yad Vashem 5287727.')

add_person('J_ElisabethBeila', name='Erzsébet (Beila) Jusztusz née Weiss', displayName='Erzsébet “Beila” Jusztusz née Weiss', given='Erzsébet (Beila)', surname='Weiss', sex='F', living=False, generation=5, line='justus', confidence='high',
    birth={'date': '1893', 'display': '1893 (Yad Vashem)', 'place': 'Hőgyész (per Yad Vashem)'},
    death={'date': '1944-07-08', 'display': '8 July 1944', 'place': 'Auschwitz, Poland'},
    birthPlace='Hőgyész (per Yad Vashem)', deathPlace='Auschwitz, Poland',
    summary='Wife of Miksa Jusztusz and mother of Zsuzsanna, Terezia and György; lived in the Hőgyész ghetto; murdered at Auschwitz on 8 July 1944.',
    story=['Erzsébet, called Beila, Jusztusz née Weiss was born in 1893 and was the wife of Miksa Jusztusz, Lajos’s brother. The Hőgyész family book names her as Elisabeth Weiß, mother of Zsuzsanna (b. 1922), Terézia (b. 1924) and György (b. 1929).',
        'A Yad Vashem Page of Testimony submitted by an acquaintance, Chana Hana Vais Weiss, records Erzsébet Beila Jusztusz née Weiss, born 1893, husband Miksa, living at Hőgyész and during the war in the Hőgyész ghetto, murdered at Auschwitz on 8 July 1944. That date fits the arrival of 4,790 Tolna Jews at Auschwitz on 9 July 1944 recorded by Braham.'],
    facts=[{'label': 'Born', 'value': '1893 (Yad Vashem; OFB gives no date) · Hőgyész', 'confidence': 'medium'}, {'label': 'Died', 'value': '8 July 1944 · Auschwitz (Yad Vashem)', 'confidence': 'high'}, {'label': 'Husband', 'value': 'Miksa Jusztusz (named in her Yad Vashem record)', 'confidence': 'high'}, {'label': 'Children', 'value': 'Zsuzsanna (1922), Terezia (1924), György (1929) — OFB', 'confidence': 'medium-high'}],
    father=None, mother=None, sources=['X122', 'X97', 'X127'], tags=['justus', 'weiss', 'holocaust-victim'])

add_person('J_Zsuzsanna', name='Zsuzsanna Jusztusz', displayName='Zsuzsanna Jusztusz', given='Zsuzsanna', surname='Jusztusz', sex='F', living=False, generation=4, line='justus', confidence='medium-high',
    birth={'date': '1922-10-25', 'display': '25 October 1922', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1944', 'display': 'Stutthof (after the transport of 14 August 1944; exact date not stated)', 'place': 'Stutthof concentration camp'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Stutthof concentration camp',
    summary='Daughter of Miksa Jusztusz and Erzsébet (Beila) Weiß; deported from Auschwitz to Stutthof on 14 August 1944 and murdered there; George Justus’s first cousin.',
    story=['Zsuzsanna Jusztusz was born at Hőgyész on 25 October 1922, a daughter of Miksa Jusztusz and Erzsébet (Beila) née Weiss according to the Hőgyész family book. Yad Vashem’s list of persecuted persons places a Zsuzsanna Jusztusz, born 25 October 1922 at Hőgyész, on the transport of mainly Hungarian Jews deported from Auschwitz to Stutthof on 14 August 1944. The family book says she died at Stutthof; no exact death date is given.'],
    facts=[{'label': 'Born', 'value': '25 October 1922 · Hőgyész (OFB; Yad Vashem transport list)', 'confidence': 'high'}, {'label': 'Died', 'value': 'Stutthof, 1944 (after the 14 August 1944 transport)', 'confidence': 'medium-high'}, {'label': 'Parents', 'value': 'Miksa Jusztusz and Erzsébet (Beila) Weiß (OFB)', 'confidence': 'medium-high'}],
    father='J_Miksa', mother='J_ElisabethBeila', sources=['X122', 'X97'], tags=['justus', 'holocaust-victim'])

add_person('J_Terezia', name='Terezia Jusztusz', displayName='Terezia Jusztusz', given='Terezia', surname='Jusztusz', sex='F', living=False, generation=4, line='justus', confidence='medium-high',
    birth={'date': '1924-04-11', 'display': '11 April 1924', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1944', 'display': 'Stutthof (after the transport of 14 August 1944; exact date not stated)', 'place': 'Stutthof concentration camp'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Stutthof concentration camp',
    summary='Daughter of Miksa Jusztusz and Erzsébet (Beila) Weiß; deported from Auschwitz to Stutthof on 14 August 1944 and murdered there; George Justus’s first cousin.',
    story=['Terezia Jusztusz was born at Hőgyész on 11 April 1924, a daughter of Miksa Jusztusz and Erzsébet (Beila) née Weiss according to the Hőgyész family book. Yad Vashem’s list of persecuted persons places a Terezia Jusztusz, born 11 April 1924 at Hőgyész, on the transport of mainly Hungarian Jews deported from Auschwitz to Stutthof on 14 August 1944. The family book says she died at Stutthof; no exact death date is given.'],
    facts=[{'label': 'Born', 'value': '11 April 1924 · Hőgyész (OFB; Yad Vashem transport list)', 'confidence': 'high'}, {'label': 'Died', 'value': 'Stutthof, 1944 (after the 14 August 1944 transport)', 'confidence': 'medium-high'}, {'label': 'Parents', 'value': 'Miksa Jusztusz and Erzsébet (Beila) Weiß (OFB)', 'confidence': 'medium-high'}],
    father='J_Miksa', mother='J_ElisabethBeila', sources=['X122', 'X97'], tags=['justus', 'holocaust-victim'])

add_person('J_GyorgyMiksa', name='György Jusztusz (1929–1945)', displayName='György Jusztusz (1929–1945)', given='György', surname='Jusztusz', sex='M', living=False, generation=4, line='justus', confidence='medium-high',
    birth={'date': '1929', 'display': '1929', 'place': 'Hőgyész, Tolna, Hungary'},
    death={'date': '1945-03-31', 'display': '31 March 1945', 'place': 'Mauthausen concentration camp'},
    birthPlace='Hőgyész, Tolna, Hungary', deathPlace='Mauthausen concentration camp',
    summary='Son of Miksa Jusztusz and Erzsébet (Beila) Weiß per the Hőgyész family book; born at Hőgyész in 1929 and died at Mauthausen on 31 March 1945; George Justus’s first cousin. A Yad Vashem record names his parents as Béla and Beila — a conflict kept.',
    story=['György Jusztusz was born at Hőgyész in 1929, a son of Miksa Jusztusz and Erzsébet (Beila) née Weiss according to the Hőgyész family book. A Yad Vashem Page of Testimony by Erika Ben Mordechay records György Jusztusz, born 1929 at Hőgyész, son of Béla and Beila, in the Hőgyész ghetto, murdered at Mauthausen on 31 March 1945.',
        'The birth year, birthplace, mother’s name and date and place of death match the family book’s György, son of Miksa, but the father’s name differs: Miksa in the family book, Béla in the Yad Vashem Page of Testimony. “Béla” may be an alias or a confusion with the surviving Béla Jusztusz (b. 1899). The discrepancy is kept; the identification is medium-high. Yad Vashem also records an Edit Jusztusz (b. 1931, daughter of Béla and Beila, d. Auschwitz 8 July 1944), not in the family book’s list of Miksa’s children.'],
    facts=[{'label': 'Born', 'value': '1929 · Hőgyész (OFB; Yad Vashem)', 'confidence': 'high'}, {'label': 'Died', 'value': '31 March 1945 · Mauthausen (Yad Vashem)', 'confidence': 'high'}, {'label': 'Parents', 'value': 'Miksa Jusztusz and Beila Weiß (OFB) vs “Béla and Beila” (Yad Vashem) — conflict kept', 'confidence': 'medium'}],
    father='J_Miksa', mother='J_ElisabethBeila', sources=['X122', 'X97'], tags=['justus', 'holocaust-victim'],
    notes='Parent-name conflict kept: OFB says father Miksa; Yad Vashem PoT 13427061 says “Béla and Beila”. Same birth year, mother’s name and death details as the OFB’s György.')

# --- Reciprocal spouse links for the new couples ---
_set_spouse('J_Ferenc', 'J_Etelka', '17 December 1940', 'Budapest, Hungary', 'Married at Budapest, entry no. 1644', 'documented')
_set_spouse('J_Janos', 'J_Lidia', '', 'São Paulo, Brazil', 'Married (date and place not found); parents of Roberto, Julianne and Catarina per public press/books', 'medium-high')
_set_spouse('J_Miksa', 'J_ElisabethBeila', '', 'Hőgyész', 'Husband and wife (Yad Vashem names Miksa as husband); parents of Zsuzsanna, Terezia and György (OFB)', 'medium-high')
_set_spouse('J_Rafael', 'J_Verona', '1880 (23 May, tree only)', 'Hőgyész (tree only)',
            'Named as husband and wife in the 1913 death entry and 1912 marriage entry; the 23 May 1880 marriage is tree-only. Parents of Friderika', 'documented')
_set_spouse('J_Rafael', 'J_Natalia', '', '', 'First wife, deceased by 1902; mother of Ignác (probable)', 'medium-high')
_set_spouse('J_AdolfRubin', 'J_Verona', '31 March 1868 (tree only)', 'Hőgyész (tree only)', 'First husband of Verona; father of Adolfine; marriage date tree-only', 'medium-high')
_set_spouse('J_LajosFriedenthal', 'J_RozaMandel', '', '', 'Parents of Rafael (named in his 1913 death entry)', 'medium-high')
_set_spouse('J_HermannGoitein', 'J_SaroltaTeller', '', '', 'Parents of Benedek (named in his 1921 death entry) and, probably, of Verona', 'medium-high')

# ---------------------------------------------------------------------------
# 6. Places: add Pécs, Kecskemét, São Paulo, New York and Budapest; update Hőgyész and Seattle
# ---------------------------------------------------------------------------
places.extend([
    {'id': 'pecs', 'name': 'Pécs', 'modernName': 'Pécs, Baranya County, Hungary',
     'lat': 46.0727, 'lng': 18.2323, 'dates': '1918–1920',
     'summary': 'The Justus family’s home from about 1918 to 1920: József was born at pécsváradi országút 54 on 10 February 1918, and János is said to have been born here on 1 March 1920.',
     'history': 'Lajos and Friderika Justus moved from Hőgyész to Pécs before February 1918. The Pécs civil birth register (entry no. 124) records the birth of their son József on 10 February 1918 at Pécs, pécsváradi országút 54, and describes Lajos as a steam-mill supervisor (gőzmalmi főügyelő, reading uncertain). The Hőgyész family book and the FamilySearch tree place the birth of their youngest son János at Pécs on 1 March 1920; no register entry for that birth has been read. By 1944 the couple lived at Harc, Tolna County.',
     'personIds': ['J_Lajos', 'J_Friderica', 'J_Jozsef', 'J_Janos'], 'eventIds': ['e_jozsef_birth_1918', 'e_janos_birth_1920'], 'image': ''},
    {'id': 'kecskemet', 'name': 'Kecskemét', 'modernName': 'Kecskemét, Bács-Kiskun County, Hungary',
     'lat': 46.8964, 'lng': 19.6897, 'dates': '1871–1927',
     'summary': 'Home of Rafael Friedenthal and Verona Goitein; Rafael died here on 15 November 1913; Verona was probably born here in 1871 and her half-brother Ignác was a grocer here; Adolfine Rubin Taubmann died in 1927.',
     'history': 'Rafael Friedenthal, a retired merchant, lived at Kecskemét, V. Kurucz körút (?) 9, with his wife Verona Goitein and died there on 15 November 1913 (Kecskemét civil death entry no. 1028). His son Ignác Friedenthal, a grocer born at Bátaszék in 1875, married Matilda Berger at Kecskemét on 4 November 1902 (entry no. 344), naming his father as Rafael of Mucsi. The FamilySearch tree, followed by the Hőgyész family book, says Verona died at Kecskemét in 1920, though no death entry has been read. Adolfine Rubin, Verona’s daughter by her first husband, was born about 1871 (Kecskemét per her death entry, Bonyhád per the tree) and died in Budapest in 1927.',
     'personIds': ['J_Rafael', 'J_Verona', 'J_Natalia', 'J_Ignac', 'J_Adolfine', 'J_AdolfRubin', 'J_Friderica'],
     'eventIds': ['e_rafael_death_1913', 'e_ignac_marriage_1902'], 'image': ''},
    {'id': 'sao_paulo', 'name': 'São Paulo', 'modernName': 'São Paulo, São Paulo State, Brazil',
     'lat': -23.5505, 'lng': -46.6333, 'dates': '1952–2013',
     'summary': 'Brazilian home of János “Jano” Justus and Lídia Weiß; birthplace of Roberto Justus (1955); burial place of Lídia (2005) and János (2013) at the Cemitério Israelita do Butantã.',
     'history': 'János Justus survived the war in Hungary; his Yad Vashem survivor page gives his post-war location as Brazil. In his son Roberto’s memoir, Janos left Hungary via Paris in 1948 with his wife Lídia, his mother-in-law Helena and his daughter Julianne, and in 1952 founded a construction company in São Paulo with Lucas Nogueira Garcez. Lídia died at São Paulo on 27 May 2005, and Janos on 10 June 2013 aged 92; both were buried at the Cemitério Israelita do Butantã. Roberto Luiz Justus, businessman and television presenter, was born at São Paulo on 30 April 1955. The link between this Brazilian family and Lajos and Friderika’s son is probable, resting on converging compiled and press sources and Janos’s own Yad Vashem page, not on a civil record naming his parents.',
     'personIds': ['J_Janos', 'J_Lidia', 'J_Roberto'],
     'eventIds': ['e_janos_brazil_1952', 'e_roberto_birth_1955', 'e_lidia_death_2005', 'e_janos_death_2013'], 'image': ''},
    {'id': 'new_york', 'name': 'New York City', 'modernName': 'New York, New York, USA',
     'lat': 40.7128, 'lng': -74.0060, 'dates': '1948–1956',
     'summary': 'Where the Justus family arrived in 1948 and where sons Peter and Robert were born; 1956 arrival of “Bano Gabor” (probably Gabor Friedenthal Bano).',
     'history': 'The Justus family’s 1948 arrival at New York is described in Docomomo’s biography, family obituaries and the Washington Senate resolution, and is now supported by index rows for “Magdalena Justus”, “Marta Justus” (both in the passenger lists and the M1417 Soundex index) and a probable “Georges Justus”; no manifest, ship or exact date has been read. Their son Peter was born in New York (family date 6 March 1948); the 1950 census records Peter, aged 2, as born in New York. The family moved to Seattle in 1949. In September 1956 “Bano Gabor”, born in Hungary, arrived at New York on the Queen Elizabeth from Southampton — probably Gabor Friedenthal Bano, listed in the FamilySearch tree as a son of Rafael and Verona. Other 1948 Justus arrivals at New York (Max, Stephan, John, Paul, Belle) and a 1947 George Justus family are not linked to this family.',
     'personIds': ['J_George', 'J_Madeleine', 'J_Marta', 'J_Peter', 'J_Robert'],
     'eventIds': ['e_george_madeleine', 'e_gabor_arrival_1956'], 'image': ''},
    {'id': 'budapest', 'name': 'Budapest', 'modernName': 'Budapest, Hungary',
     'lat': 47.4979, 'lng': 19.0402, 'dates': '1921–2003',
     'summary': 'Where Ferenc Jusztus worked and married Etelka Billitzer in 1940, where Benedek Goitein died in 1921 and Adolfine Rubin Taubmann in 1927, and where Ferenc is said to have died in 2003.',
     'history': 'Ferenc Jusztus, a construction draftsman, lived at Budapest IV, Rákóczi út 60, when he married Etelka Billitzer at Budapest on 17 December 1940 (entry no. 1644); his father Lajos Jusztus is named as a witness living at Rákóczi út 40. The FamilySearch tree places József Justus’s marriage to Erzsébet in Budapest on 13 November 1938 and Ferenc’s death at Budapest on 21 November 2003 (tree and Hőgyész family book only). Benedek Goitein, watchmaker, of Budapest VII, Murányi u. 30, died on 6 August 1921 (entry no. 1202), and Adolfine Rubin Taubmann died on 7 January 1927 (entry no. 90).',
     'personIds': ['J_Ferenc', 'J_Etelka', 'J_Jozsef', 'J_Lajos', 'J_Benedek', 'J_Adolfine', 'J_HermannGoitein', 'J_SaroltaTeller'],
     'eventIds': ['e_benedek_death_1921', 'e_adolfine_death_1927', 'e_jozsef_erzsebet_marriage_1938', 'e_ferenc_etelka_marriage_1940', 'e_ferenc_death_2003'], 'image': ''},
])
_place_by_id = {p['id']: p for p in places}
_place_by_id['hovgyesz'].update({
    'dates': '1858–1944',
    'summary': 'Tolna County town of the Justus, Friedenthal and Goitein families: the Hőgyész Jewish mother community (284 souls in 1929, registrar rabbi Goitein), Lajos Justus and Friderika Friedenthal’s marriage (1912, entry no. 34), George’s birth (1913, entry no. 94), and the road to Auschwitz in 1944.',
    'history': 'Hőgyész was the seat of an orthodox Jewish mother community (anyahitközség) of 284 souls in the 1929 Magyar Zsidó Lexikon data, with president Gottlieb Lajos and registrar rabbi Goitein Salamon; its district included Csibrák, Dúzs, Hőgyész, Kalaznó, Kéty, Medina, Mucsi, Mirga, Felső-Nána, Kis-Tormás and Varsád. The 1885–86 register list names district no. 165 with registrar “Goiten E. M.” (Rabbi Elijahu Menahem Goitein). Rabbi Hermann (Zvi Hirsch / Ármin) Goitein (1805–1859/60) served here, and his daughter Verona Goitein married Rafael Friedenthal (per the tree at Hőgyész in 1880). Lajos Jusztus, a cabman son of Móricz Jusztusz and Nina Guthmann, married Friderika Friedenthal at Hőgyész on 3 November 1912 (entry no. 34); their son György (George) was born there on 14 August 1913 (entry no. 94), and Ferenc on 19 March 1915. The family moved to Pécs by 1918 and later to Harc. In April 1944 Tolna County set up eight ghetto centres, no. 6 at Hőgyész for the Simontornya district; in early July 1944 the Jews of the district and of Harc were deported via the Kaposvár entrainment centre to Auschwitz, with 4,790 Tolna Jews arriving on 9 July 1944. Lajos and Friderica Justus, Lajos’s sisters Blanka, Sarolta and Paula, and the wife and children of his brother Miksa were murdered there; the Hőgyész Jewish registers for 1841–1895 survive on microfilm (MILEV).',
    'personIds': ['J_George', 'J_Lajos', 'J_Friderica', 'J_Moricz', 'J_Nina', 'J_Etel', 'J_Blanka', 'J_Sarolta', 'J_Armin', 'J_Adolf', 'J_Miksa', 'J_Josef', 'J_Salamon', 'J_Paula', 'J_Imre', 'J_Rafael', 'J_Verona', 'J_HermannGoitein', 'J_SaroltaTeller', 'J_ElisabethBeila', 'J_Zsuzsanna', 'J_Terezia', 'J_GyorgyMiksa'],
    'eventIds': ['e_george_birth', 'e_lajos_friderika_marriage_1912', 'e_ferenc_birth_1915', 'e_tolna_deportation_1944', 'e_lajos_friderica_murdered', 'e_sisters_auschwitz_1944', 'e_miksa_family_1944', 'e_hogyesz_kehillah_1929'],
    'image': ''})
_place_by_id['seattle'].update({
    'dates': '1899–present',
    'summary': 'Puget Sound home of the Hancocks, Lipscombes and Justuses: the 1926 and 1956 marriages, the Lipscombe family from 1910, the Justus household at 2827 30th Ave W in 1950 (frozen-foods proprietors), George Justus’s cedar-home business, and the Montessori school Madeleine founded.',
    'history': 'Charles and Sarah Lipscombe settled in Seattle with their daughters after arriving at Portland, Maine, in 1907; Winifred married Leo Fix in King County in 1926 with her parents as witnesses, seven weeks before Violet married Sidney Hancock. Sidney’s mother Clara Ahnfeldt Steinbock died in Seattle in 1930. George and Madeleine Justus reached King County in 1949 (George’s obituary: “resided in King Co. since 1949”; a Washington Social Security number was issued in October 1949). On 14 April 1950 the census enumerator found them at 2827 30th Ave W: George R., 36, and Madeline J., 33, both born Hungary and not yet naturalized, each working 78 hours a week as proprietors of a frozen-foods business, with Martha E. (12), Peter G. (2, born New York) and a maid, Hedwig Rengei. George ran Justus Cedar Homes / Justus Solid Cedar Homes and, his 1995 obituary says, was C.E.O. of Spring Valley Montessori School; he died at Federal Way on 30 August 1995. Madeleine founded Spring Valley Montessori School in 1951. Sidney and Violet’s son Robert married Marta Justus in 1956, and Madeleine died on 3 May 2016.',
    'personIds': ['H_Sidney', 'H_Violet', 'H_Robert', 'H_Clarabell', 'H_Charles', 'H_Sarah', 'H_Winifred', 'H_FlorenceMaud', 'J_Marta', 'J_Madeleine', 'J_George', 'J_Peter', 'J_Robert', 'I002', 'I001'],
    'eventIds': ['e_1926_wedding', 'e_winifred_fix_marriage', 'e_clara_death', 'e_1949_seattle', 'e_1950_census', 'e_1951_school', 'e_1956_wedding', 'e_greg_birth', 'e_sarah_lipscombe_death', 'e_charles_lipscombe_death', 'e_1974_sidney_death', 'e_george_death_1995']})

# ---------------------------------------------------------------------------
# 7. Events: 26 new Justus / Friedenthal / Goitein events; refresh existing Justus events
# ---------------------------------------------------------------------------
_new_events = [
    {'id': 'e_lajos_friderika_marriage_1912', 'year': 1912, 'date': '3 November 1912', 'title': 'Lajos Jusztus marries Friderika Friedenthal at Hőgyész',
     'body': 'Lajos Jusztus — bérkocsis (cabman), born 20 September 1889 — marries Friedenthal Friderika — born 3 May 1889 — at Hőgyész on 3 November 1912, entry no. 34 of the Hőgyész marriage register. The entry names the groom’s parents as Jusztus Móricz and Guthmann Nina and the bride’s as Friedenthal Rafael and Goitein Verona; the witnesses are Benő Lazarovics and Mór Friedmann, and the bride signs “Friedenthal Frida.” (The companion Hungary pass misread the entry as 1911 no. 84; the original image shows 1912 no. 34.)',
     'placeId': 'hovgyesz', 'personIds': ['J_Lajos', 'J_Friderica', 'J_Moricz', 'J_Nina', 'J_Rafael', 'J_Verona'], 'sourceIds': ['X94', 'X93', 'X96'], 'line': 'justus', 'image': 'assets/docs/justus_marriage_1912_hogyesz_entry34.jpg', 'confidence': 'high'},
    {'id': 'e_ferenc_birth_1915', 'year': 1915, 'date': '19 March 1915', 'title': 'Ferenc Jusztus is born at Hőgyész',
     'body': 'Ferenc Jusztus/Justus is born at Hőgyész on 19 March 1915, the son of Lajos Jusztus and Frida née Friedenthal. The date and place come from his Budapest marriage entry of 1940 and are confirmed by his Yad Vashem labour-battalion record (mother Frida, maiden name Friedenthal) and the Hőgyész family book; no birth-register image for 1915 has been read.',
     'placeId': 'hovgyesz', 'personIds': ['J_Ferenc', 'J_Lajos', 'J_Friderica'], 'sourceIds': ['X111', 'X119', 'X96', 'X102'], 'line': 'justus', 'image': '', 'confidence': 'high'},
    {'id': 'e_jozsef_birth_1918', 'year': 1918, 'date': '10 February 1918', 'title': 'József Jusztusz is born at Pécs',
     'body': 'József, son of Jusztusz Lajos (a steam-mill supervisor, reading uncertain) and Friedenthal Friderika, both 28, is born at Pécs on 10 February 1918 and registered there on 27 February 1918, entry no. 124. The family lives at Pécs, pécsváradi országút 54.',
     'placeId': 'pecs', 'personIds': ['J_Jozsef', 'J_Lajos', 'J_Friderica'], 'sourceIds': ['X95', 'X102', 'X96'], 'line': 'justus', 'image': 'assets/docs/justus_birth_1918_pecs_entry124.jpg', 'confidence': 'high'},
    {'id': 'e_janos_birth_1920', 'year': 1920, 'date': '1 March 1920', 'title': 'János Justus is born at Pécs',
     'body': 'János — Janos, later “Jano” in Brazil — is born at Pécs on 1 March 1920 according to the Hőgyész family book and the FamilySearch tree. His own Yad Vashem survivor page names his parents Lajos and Friderica of Harc and his post-war location Brazil, but no birth register entry from 1920 has been read; the exact date rests on compiled sources.',
     'placeId': 'pecs', 'personIds': ['J_Janos', 'J_Lajos', 'J_Friderica'], 'sourceIds': ['X96', 'X99', 'X118', 'X14', 'X15'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_ferenc_etelka_marriage_1940', 'year': 1940, 'date': '17 December 1940', 'title': 'Ferenc Jusztus marries Etelka Billitzer in Budapest',
     'body': 'Jusztusz Ferenc, a construction draftsman (építési rajzoló), Israelite, born at Hőgyész on 19 March 1915, living at Budapest IV, Rákóczi út 60, marries Billitzer Etelka, born at Debrecen on 2 August 1916, at Budapest on 17 December 1940, entry no. 1644. The entry names his parents as Jusztus Lajos and Friedenthal Frida, and hers as Jónás Billitzer and Julianna Krausz (reading probable). The witness column names Jusztus Lajos of Rákóczi út 40; the signature read as “Jusztusz János” makes the father’s identification probable rather than certain.',
     'placeId': 'budapest', 'personIds': ['J_Ferenc', 'J_Etelka', 'J_Lajos', 'J_Friderica'], 'sourceIds': ['X111', 'X119'], 'line': 'justus', 'image': 'assets/docs/justus_ferenc_marriage_1940_budapest.jpg', 'confidence': 'high'},
    {'id': 'e_jozsef_erzsebet_marriage_1938', 'year': 1938, 'date': '13 November 1938', 'title': 'József Justus marries Erzsébet in Budapest',
     'body': 'The FamilySearch tree records the marriage of József Justus and Erzsébet (born 30 January 1920, died 25 August 1988) at Budapest on 13 November 1938. The entry has not been read and her surname is not yet known; the date is a tree claim only.',
     'placeId': 'budapest', 'personIds': ['J_Jozsef'], 'sourceIds': ['X102', 'X96'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_george_madeleine_marriage_1936', 'year': 1936, 'date': '28 February 1936', 'title': 'George Justus marries Madeleine',
     'body': 'George R. Justus’s 1995 newspaper obituary states that he “married his wife, Madeleine, on Feb. 28, 1936,” and the Find a Grave memorial repeats “(m. 1936).” No marriage certificate has been found and the place is not stated; the date is family-supplied. Their daughter Marta had been born at Oradea on 5 July 1937.',
     'placeId': '', 'personIds': ['J_George', 'J_Madeleine'], 'sourceIds': ['X90', 'X91', 'X106'], 'line': 'justus', 'image': '', 'confidence': 'family'},
    {'id': 'e_tolna_deportation_1944', 'year': 1944, 'date': 'July 1944', 'title': 'The Jews of Hőgyész and Harc are deported to Auschwitz',
     'body': 'Tolna County set up eight ghetto centres in April 1944, no. 6 at Hőgyész for the Simontornya district. Lajos and Friderica Justus lived at Harc; both were deported in 1944 and murdered at Auschwitz, as were Lajos’s sisters Blanka, Sarolta and Paula and the household of his brother Miksa. Randolph Braham records that Tolna’s Jews were taken via the Kaposvár entrainment centre and that 4,790 Tolna Jews arrived at Auschwitz on 9 July 1944.',
     'placeId': 'hovgyesz', 'personIds': ['J_Lajos', 'J_Friderica', 'J_Blanka', 'J_Sarolta', 'J_Paula', 'J_ElisabethBeila', 'J_Zsuzsanna', 'J_Terezia', 'J_GyorgyMiksa', 'J_Miksa'], 'sourceIds': ['X127', 'X14', 'X15', 'X108', 'X122', 'X120'], 'line': 'justus', 'image': '', 'confidence': 'high'},
    {'id': 'e_lajos_friderica_murdered', 'year': 1944, 'date': '1944', 'title': 'Lajos and Friderica Justus are murdered at Auschwitz',
     'body': 'Lajos Justus (born 1889, Hőgyész) and Friderica Justus née Friedenthal (born 1889, Mucsi) are recorded as deported in 1944 from Harc and murdered at Auschwitz on the Pages of Testimony submitted by their son János Justus in São Paulo in October 1984. The monument-list entries 9330971 and 9330972 also record Lajos and “Frida Jusztus née Friedenthal” as murdered in 1944 (the latter wrongly gives her birth year as 1893). The exact death date is not stated; the Hőgyész family book gives July 1944 for Friderica.',
     'placeId': '', 'personIds': ['J_Lajos', 'J_Friderica', 'J_Janos'], 'sourceIds': ['X14', 'X15', 'X120', 'X96', 'X127'], 'line': 'justus', 'image': 'assets/docs/yad_lajos_justus_page_of_testimony.jpg', 'confidence': 'high'},
    {'id': 'e_sisters_auschwitz_1944', 'year': 1944, 'date': '15 August 1944', 'title': 'Lajos’s sisters Blanka, Sarolta and Paula are murdered at Auschwitz',
     'body': 'Three of Lajos Justus’s sisters are recorded at Yad Vashem as murdered at Auschwitz: Blanka (Berta) Fürst née Jusztus, born at Hőgyész on 29 September 1885, wife of Lajos/Ludwig Fürst, resident at Nagykónyi, died 15 August 1944, her record naming her father Mor and her mother “Lina” née Gutmann; Paula Fürst née Jusztus, born at Hőgyész on 14 June 1898, wife of Simon Fürst of Dombóvár, died 15 August 1944, her record naming her parents Mor and Nina née Guttmann; and Sarolta (Charlotte) Deutsch née Iusztusz, born at Hőgyész, wife of Eugenio Deutsch, resident at Hőgyész, murdered at Auschwitz, remembered in a Page of Testimony by her daughter Arpad Deri Deutsch. The Hőgyész family book identifies Sarolta with Charlotte Deutsch (m. 1909) and Blanka with Berta/Blanka (m. Ludwig Fürst 1907).',
     'placeId': '', 'personIds': ['J_Blanka', 'J_Sarolta', 'J_Paula', 'J_Moricz', 'J_Nina'], 'sourceIds': ['X108', 'X97', 'X96'], 'line': 'justus', 'image': '', 'confidence': 'high'},
    {'id': 'e_miksa_family_1944', 'year': 1944, 'date': '8 July 1944', 'title': 'Miksa Justus’s wife and children are murdered',
     'body': 'Yad Vashem records Erzsébet Beila Jusztusz née Weiss, born 1893, wife of Miksa, living in the Hőgyész ghetto, murdered at Auschwitz on 8 July 1944; her daughters Zsuzsanna (b. 25 October 1922) and Terezia (b. 11 April 1924) were deported from Auschwitz to Stutthof on 14 August 1944; and György, born 1929 at Hőgyész, died at Mauthausen on 31 March 1945. The records for György and for Edit (b. 1931, d. Auschwitz 8 July 1944) name the parents as Béla and Beila, while the Hőgyész family book names Miksa as father of Zsuzsanna, Terézia and György; the discrepancy is kept unresolved. Miksa’s own fate is recorded only as “deceased.”',
     'placeId': 'hovgyesz', 'personIds': ['J_Miksa', 'J_ElisabethBeila', 'J_Zsuzsanna', 'J_Terezia', 'J_GyorgyMiksa'], 'sourceIds': ['X122', 'X97', 'X121'], 'line': 'justus', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_rafael_death_1913', 'year': 1913, 'date': '15 November 1913', 'title': 'Rafael Friedenthal dies at Kecskemét',
     'body': 'Rafael Friedenthal, retired merchant, Israelite, aged 77, dies at Kecskemét on 15 November 1913 at 2:30 a.m. and is registered on 16 November 1913, entry no. 1028. The entry names his wife as Goitein Verona and his parents as the late Friedenthal Lajos and the late Mandel Róza; it gives his address as Kecskemét V. Kurucz körút (?) 9 and the cause as senile exhaustion.',
     'placeId': 'kecskemet', 'personIds': ['J_Rafael', 'J_Verona', 'J_LajosFriedenthal', 'J_RozaMandel', 'J_Friderica'], 'sourceIds': ['X112', 'X113'], 'line': 'justus', 'image': 'assets/docs/rafael_friedenthal_death_1913_kecskemet.jpg', 'confidence': 'high'},
    {'id': 'e_ignac_marriage_1902', 'year': 1902, 'date': '4 November 1902', 'title': 'Ignác Friedenthal marries Matilda Berger at Kecskemét',
     'body': 'Friedenthal Ignác, a grocer (szatócs) born at Bátaszék on 25 July 1875, marries Berger Matilda at Kecskemét on 4 November 1902, entry no. 344. The entry names his father as Friedenthal Rafael, grocer of Mucsi, and his mother as the late wife of Rafael Friedenthal, née Braun Natália (first name read tentatively). Ignác is therefore probably Friderika’s paternal half-brother; the identification rests on the uncommon name and the family’s Mucsi–Kecskemét setting.',
     'placeId': 'kecskemet', 'personIds': ['J_Ignac', 'J_Rafael', 'J_Natalia'], 'sourceIds': ['X113', 'X112'], 'line': 'justus', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_adolfine_death_1927', 'year': 1927, 'date': '7 January 1927', 'title': 'Adolfine Rubin Taubmann dies in Budapest',
     'body': 'Taubmann Zoltánné, née Rubin Adolfine, aged 56, Israelite, of Kecskemét, dies in Budapest on 7 January 1927 and is registered on 11 January 1927, entry no. 90 (Budapest VI district). The entry names her husband as Taubmann Zoltán and her parents as the late Rubin Adolf and the late Goitein Veronika. She was Friderika’s maternal half-sister.',
     'placeId': 'budapest', 'personIds': ['J_Adolfine', 'J_AdolfRubin', 'J_Verona'], 'sourceIds': ['X114'], 'line': 'justus', 'image': '', 'confidence': 'high'},
    {'id': 'e_benedek_death_1921', 'year': 1921, 'date': '6 August 1921', 'title': 'Benedek Goitein, watchmaker, dies in Budapest',
     'body': 'Goitein Benedek, watchmaker (órasműves), Israelite, of Budapest VII, Murányi u. 30, dies on 6 August 1921 at 7 p.m. and is registered on 7 August 1921, entry no. 1202. The entry gives his age as 73, his wife as Goitein Netti, his parents as the late Goitein Ármin and the late Teller Sarolta, and the cause as pneumonia (tüdőlob). He is probably Verona Goitein’s brother, a son of the Hőgyész rabbi Hermann Goitein; the age conflicts with the FamilySearch tree’s birth year 1843.',
     'placeId': 'budapest', 'personIds': ['J_Benedek', 'J_HermannGoitein', 'J_SaroltaTeller', 'J_Verona'], 'sourceIds': ['X115', 'X128', 'X110'], 'line': 'justus', 'image': 'assets/docs/benedek_goitein_death_1921_budapest.jpg', 'confidence': 'high'},
    {'id': 'e_gabor_arrival_1956', 'year': 1956, 'date': '25 September 1956', 'title': '“Bano Gabor” arrives at New York on the Queen Elizabeth',
     'body': 'The passenger list of the s.s. Queen Elizabeth, sailing from Southampton on 20 September 1956 and arriving at New York on 25 September 1956, lists “Bano Gabor” (line 11, born Hungary, U.S. passport 523991, address 540 Park Avenue, New York) and “Bano Gruner A.” (line 12). The FamilySearch tree identifies him as Gabor Friedenthal Bano (b. 1888), son of Rafael Friedenthal and Verona Goitein; the identification is probable, not proved by the list.',
     'placeId': 'new_york', 'personIds': ['J_Rafael', 'J_Verona'], 'sourceIds': ['X116', 'X110', 'X98'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_ferenc_war_1945', 'year': 1944, 'date': '1944–1946', 'title': 'Ferenc Jusztusz: listed missing, then among the survivors',
     'body': 'The Yad Vashem “Nevek” labour-battalion list records Ferentz Jusztusz, born at Hőgyész on 19 March 1915, mother Frida née Friedenthal, in forced-labour unit 101/52 TMSZ, status missing. The DEGOB card file of survivors who returned to Hungary in 1945–46 lists Ferencz Jusztusz, born 1915 at Hőgyész, mother Frida, builder, as “survived.” Both can be true in sequence: missing on the wartime list, returned afterward.',
     'placeId': '', 'personIds': ['J_Ferenc', 'J_Friderica'], 'sourceIds': ['X119'], 'line': 'justus', 'image': '', 'confidence': 'high'},
    {'id': 'e_ferenc_death_2003', 'year': 2003, 'date': '21 November 2003', 'title': 'Ferenc Justus dies in Budapest',
     'body': 'Ferenc Jusztus/Justus is said to have died at Budapest on 21 November 2003. The date comes from the FamilySearch tree and the Hőgyész family book only; no civil death record or obituary has been read.',
     'placeId': 'budapest', 'personIds': ['J_Ferenc', 'J_Etelka'], 'sourceIds': ['X102', 'X96'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_jozsef_haifa_1976', 'year': 1976, 'date': '28 July 1976', 'title': 'József Justus dies at Haifa',
     'body': 'József Justus, born at Pécs on 10 February 1918, is said to have died and been buried at Haifa, Israel, on 28 July 1976. He had married Erzsébet in Budapest on 13 November 1938. The date and burial come from the FamilySearch tree and the Hőgyész family book; no Israeli record has been read.',
     'placeId': '', 'personIds': ['J_Jozsef'], 'sourceIds': ['X102', 'X96'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_janos_brazil_1952', 'year': 1948, 'date': '1948–1952', 'title': 'Janos Justus reaches Brazil and founds a São Paulo construction firm',
     'body': 'Janos Justus survived the war in Hungary; his Yad Vashem survivor page gives his parents as Lajos and Friderica of Harc and his post-war location as Brazil. In his son Roberto’s memoir, Janos fled Hungary via Paris in 1948 with his wife Lídia, his mother-in-law Helena and his elder daughter Julianne, and arrived at São Paulo, where in 1952 he set up a new construction company with Lucas Nogueira Garcez. The identification of the Brazilian Janos with Lajos’s son rests on converging compiled and press sources, not on a civil record naming his parents.',
     'placeId': 'sao_paulo', 'personIds': ['J_Janos', 'J_Lidia'], 'sourceIds': ['X118', 'X100', 'X101', 'X96'], 'line': 'justus', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_janos_death_2013', 'year': 2013, 'date': '10 June 2013', 'title': 'Janos “Jano” Justus dies at São Paulo',
     'body': 'Janos/Jano Justus, engineer and businessman, dies at São Paulo on 10 June 2013 aged 92; his funeral begins at 9 a.m. on 11 June at the Cemitério Israelita do Butantã, where he is buried at noon, leaving his wife Lídia and children Roberto, Julianne and Catarina. The FamilySearch tree and the Hőgyész family book give the same death date and burial and name him as Lajos and Friderika’s son.',
     'placeId': 'sao_paulo', 'personIds': ['J_Janos', 'J_Lidia', 'J_Roberto'], 'sourceIds': ['X100', 'X99', 'X96', 'X101'], 'line': 'justus', 'image': '', 'confidence': 'high'},
    {'id': 'e_lidia_death_2005', 'year': 2005, 'date': '27 May 2005', 'title': 'Lídia Weiß Justus dies at São Paulo',
     'body': 'Lídia Justus née Weiß, born at Eger on 17 May 1920, wife of Janos Justus, dies at São Paulo on 27 May 2005 aged 85, according to the FamilySearch tree, the Hőgyész family book and Brazilian press. She submitted Yad Vashem Pages of Testimony for her father Gyula Weisz and her aunt Iren Stern as “Lidia Justus.”',
     'placeId': 'sao_paulo', 'personIds': ['J_Lidia', 'J_Janos'], 'sourceIds': ['X99', 'X96', 'X100', 'X123'], 'line': 'justus', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_roberto_birth_1955', 'year': 1955, 'date': '30 April 1955', 'title': 'Roberto Luiz Justus is born at São Paulo',
     'body': 'Roberto Luiz Justus, businessman and television presenter, is born at São Paulo on 30 April 1955. Public press and his own book identify him as the son of Janos (“Jano”) and Lídia Justus, Hungarian Jewish immigrants; if the Janos of São Paulo is Lajos and Friderika’s son, Roberto is George’s nephew. No birth record or civil record naming Janos’s parents has been read, so the relationship is probable only.',
     'placeId': 'sao_paulo', 'personIds': ['J_Roberto', 'J_Janos', 'J_Lidia'], 'sourceIds': ['X100', 'X101', 'X99'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_george_death_1995', 'year': 1995, 'date': '30 August 1995', 'title': 'George R. Justus dies at Federal Way',
     'body': 'George R. Justus dies at Federal Way, Washington, on 30 August 1995, aged 82. His obituary in The News Tribune (Tacoma) of 1 September 1995 records his birth at Hogyesz on 14 August 1913, that he “resided in King Co. since 1949,” his marriage to Madeleine on 28 February 1936, and his posts as C.E.O. of Justus Solid Cedar Homes and of Spring Valley Montessori School. It names his children Marta Justus Foldi, Dr. Peter G. Justus of Bellevue and Dr. Robert E. Justus of Okanogan County and eight grandchildren. A memorial service was held on 2 September 1995 at Wayside United Church of Christ, Federal Way; burial place is not stated and Find a Grave records it as unknown.',
     'placeId': 'seattle', 'personIds': ['J_George', 'J_Madeleine', 'J_Marta', 'J_Peter', 'J_Robert'], 'sourceIds': ['X90', 'X91', 'X105'], 'line': 'justus', 'image': 'assets/docs/george_r_justus_obituary_1995.jpg', 'confidence': 'high'},
    {'id': 'e_hogyesz_kehillah_1929', 'year': 1929, 'date': '1929', 'title': 'Hőgyész’s Jewish mother community: 284 souls, rabbi Goitein',
     'body': 'The 1929 Magyar Zsidó Lexikon data record Hőgyész (Tolna County) as an orthodox anyahitközség (mother community) of 284 souls, president Gottlieb Lajos, registrar rabbi Goitein Salamon, whose district included Csibrák, Dúzs, Hőgyész, Kalaznó, Kéty, Medina, Mucsi, Mirga, Felső-Nána, Kis-Tormás and Varsád. The 1885–86 register list names district no. 165, Hőgyész, with registrar “Goiten E. M.” (Rabbi Elijahu Menahem Goitein). This is the community of the Goitein rabbis, of Rafael Friedenthal and Verona Goitein, and of Lajos and Friderica’s children.',
     'placeId': 'hovgyesz', 'personIds': ['J_HermannGoitein', 'J_SaroltaTeller', 'J_Verona', 'J_Rafael', 'J_Lajos', 'J_Friderica'], 'sourceIds': ['X124', 'X125', 'X126'], 'line': 'justus', 'image': '', 'confidence': 'high'},
    {'id': 'e_josef_hodonin_1916', 'year': 1916, 'date': '16 July 1916', 'title': 'Josef Justus, Lajos’s brother, dies at Hodonín',
     'body': 'Josef Justus, born at Hőgyész on 16 September 1895, son of Móricz Justus and Nina Guthmann, is said by the Hőgyész family book to have died at Hodonín (Hodonin), Moravia, on 16 July 1916, during the First World War. No military or civil record has been read; the family book is the only source.',
     'placeId': '', 'personIds': ['J_Josef', 'J_Moricz', 'J_Nina'], 'sourceIds': ['X97'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
]
_existing_event_ids = {e['id'] for e in events}
for _e in _new_events:
    if _e['id'] not in _existing_event_ids:
        events.append(_e)

# refresh existing Justus events with the new evidence
for _e in events:
    if _e['id'] == 'e_george_birth':
        _e.update({'year': 1913, 'date': '14 August 1913', 'title': 'György (George) Justus is born at Hőgyész',
                   'body': 'György (George) Jusztus/Justus is born at Hőgyész on 14 August 1913 and registered there on 20 August 1913 as entry no. 94 of the Hőgyész civil birth register. The entry names his father as Jusztus/Jusztusz Lajos, a bérkocsis (cabman), Israelite, aged 23, and his mother as Friedenthal Friderika, Israelite, aged 22, living at Hőgyész. His parents had married at Hőgyész on 3 November 1912, entry no. 34. The entry proves George’s parentage. (The companion Hungary follow-up report misread this entry as no. 45; the original image shows no. 94.)',
                   'placeId': 'hovgyesz', 'personIds': ['J_George', 'J_Lajos', 'J_Friderica', 'J_Moricz', 'J_Nina', 'J_Rafael', 'J_Verona'],
                   'sourceIds': ['X93', 'X94', 'X90', 'X16', 'X14', 'X15', 'X23'], 'line': 'justus',
                   'image': 'assets/docs/justus_birth_1913_hogyesz_entry94.jpg', 'confidence': 'high'})
    elif _e['id'] == 'e_george_madeleine':
        _e.update({'year': 1948, 'date': '1948', 'title': 'The Justus family reaches New York',
                   'body': 'Madeleine, George and Marta reach New York in 1948, according to Docomomo’s biography, family obituaries and the Washington Senate resolution. New York arrival index rows exist for 1948 for “Magdalena Justus” and “Marta Justus” (passenger lists and the M1417 Soundex index) and for a “Georges Justus” — the last a probable, not proved, match to George; no manifest, ship or exact date has been read. Their son Peter was born in New York (family date 6 March 1948; the 1950 census gives him as two and born in New York). The 1950 census later records the household in Seattle.',
                   'placeId': 'new_york', 'personIds': ['J_Madeleine', 'J_George', 'J_Marta', 'J_Peter'],
                   'sourceIds': ['X92', 'X05', 'X06', 'X10', 'X105', 'X89', 'X90'], 'line': 'justus',
                   'image': 'assets/photos/marta_nano_1948.jpg', 'confidence': 'medium-high'})
    elif _e['id'] == 'e_1949_seattle':
        _e.update({'year': 1949, 'date': '1949', 'title': 'The Justus family settles in Seattle',
                   'body': 'George’s 1995 obituary says he “resided in King Co. since 1949,” a Social Security number was issued to him in Washington in October 1949 (per a derivative SS-5 transcript), and the April 1950 census finds the family in Seattle. Madeleine’s obituary adds a family story that an opportunity for George to work with Boeing on a wind tunnel brought them west; the “first wind tunnel” claim is not verified and is treated as family narrative. George ran a frozen-foods business with Madeleine by April 1950 and later Justus Cedar Homes / Justus Solid Cedar Homes.',
                   'placeId': 'seattle', 'personIds': ['J_Madeleine', 'J_George', 'J_Marta', 'J_Peter'],
                   'sourceIds': ['X90', 'X105', 'X89', 'X16', 'X06', 'X05', 'X106'], 'line': 'justus', 'image': '', 'confidence': 'high'})
    elif _e['id'] == 'e_1950_census':
        _e.update({'year': 1950, 'date': '14 April 1950', 'title': 'The Justus household at 2827 30th Avenue West',
                   'body': 'On 14 April 1950 the census enumerator found George R. Justus, 36, born Hungary, and Madeline J. Justus, 33, born Hungary, at 2827 30th Ave W, Seattle (ED 40-274, sheet 75). Each reported 78 hours the previous week as a proprietor of a frozen-foods business (own business); George and Madeleine, like Madeleine’s daughter Martha E. (12, born Romania), were marked not naturalized. Peter G., 2, was born in New York; a maid, Hedwig Rengei, 61, a widow born in Austria, lived with them. The enumerator spelled the wife and daughter “Madeline” and “Martha.”',
                   'placeId': 'seattle', 'personIds': ['J_George', 'J_Madeleine', 'J_Marta', 'J_Peter'],
                   'sourceIds': ['X89', 'X131', 'X08', 'X90', 'X107'], 'line': 'justus',
                   'image': 'assets/docs/justus_1950_census_seattle_household.jpg', 'confidence': 'high'})
    elif _e['id'] == 'e_1951_school':
        _e.update({'body': 'Madeleine enrolls her first pupils in a preschool at Seattle’s Grosvenor House, launching what becomes Spring Valley Montessori School — the first private Montessori school in the Pacific Northwest. Her husband George’s 1995 obituary describes him as C.E.O. of Spring Valley Montessori School alongside his cedar-home company.',
                   'sourceIds': ['X06', 'X17', 'X10', 'X27', 'X90', 'X106']})
    elif _e['id'] == 'e_madeleine_death':
        _e.update({'year': 2016, 'date': '3 May 2016', 'title': 'Madeleine Joan Justus dies in her hundredth year',
                   'body': 'Madeleine Joan Justus dies on 3 May 2016 aged 99 at Federal Way, Washington, according to her obituary and Find a Grave memorial (an earlier family note said Bellevue). She was the last living person to have met Maria Montessori, according to her family, and had devoted more than seventy years to children and Montessori education.',
                   'placeId': 'seattle', 'personIds': ['J_Madeleine', 'J_George', 'J_Peter', 'J_Robert', 'J_Marta'],
                   'sourceIds': ['X06', 'X07', 'X27', 'X106'], 'line': 'justus',
                   'image': 'assets/photos/nano_2006.jpg', 'confidence': 'high'})

# ---------------------------------------------------------------------------
# 8. Artifacts: 8 new images with transcriptions and context
# ---------------------------------------------------------------------------
_new_artifacts = [
    {'id': 'a_justus_1950_census', 'title': '1950 U.S. Census, Seattle, ED 40-274, sheet 75 — the George R. Justus household, 2827 30th Ave W', 'date': '14 April 1950', 'place': '2827 30th Ave W, Seattle, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/justus_1950_census_seattle_household.jpg', 'thumb': 'assets/thumbs/justus_1950_census_seattle_household.jpg',
     'personIds': ['J_George', 'J_Madeleine', 'J_Marta', 'J_Peter'], 'sourceId': 'X89',
     'transcription': 'United States Census, 1950. Washington, King County, Seattle, ED 40-274, sheet 75, enumerated April 14, 1950; house number 2827, street “30th W.” Line 6: Justus, George R., head, W, M, 36, Mar, Hungary, No, 78 hrs, Proprietor, specialty frozen foods, O (own business). Line 7: —, Madeline J., wife, W, F, 33, Mar, Hungary, No, 78 hrs, Proprietor, frozen foods, O. Line 8: —, Martha E., daughter, W, F, 12, Nev, Romania, No. Line 9: —, Peter G., son, W, M, 2, Nev, New York. Line 10: Rengei, Hedwig, maid, W, F, 61, Wd, Austria, No.',
     'translation': '', 'language': 'English',
     'context': 'The first original document placing the Justuses in Seattle: both George and Madeleine report 78 hours as proprietors of their own frozen-foods business by April 1950, and all three foreign-born household members are still marked not naturalized. Peter G., aged 2, is recorded as born in New York. The enumerator spelled the wife and daughter “Madeline” and “Martha.” NARA’s ED 40-274 definition covers 30th Ave W between W Barrett and W Armour. The full NARA sheet is saved as assets/docs/justus_1950_census_seattle_full.jpg; the Ancestry hint block on Madeleine’s Find a Grave memorial carries the identical image ID.',
     'credit': 'National Archives and Records Administration, 1950 Census, image 43290879-Washington-094862-0024 (NARA IIIF); household crop.', 'featured': True},
    {'id': 'a_george_justus_obituary_1995', 'title': 'Obituary of George R. Justus, The News Tribune (Tacoma), 1 September 1995, page 30', 'date': '1 September 1995', 'place': 'Tacoma, Washington (clipping on Find a Grave memorial 304447471)', 'kind': 'record',
     'image': 'assets/docs/george_r_justus_obituary_1995.jpg', 'thumb': 'assets/thumbs/george_r_justus_obituary_1995.jpg',
     'personIds': ['J_George', 'J_Madeleine', 'J_Marta', 'J_Peter', 'J_Robert'], 'sourceId': 'X90',
     'transcription': 'The News Tribune / Fri, Sep 01, 1995 · Page 30. “George R. Justus. George R. Justus, age 82, of Federal Way, passed away on Aug. 30, 1995. Born in Hogyesz, Hungary, on Aug. 14, 1913. He resided in King Co. since 1949. He married his wife, Madeleine, on Feb. 28, 1936. Mr. Justus was C.E.O. of Justus Solid Cedar Homes and was C.E.O. of Spring Valley Montessori School. Husband of Madeleine J. Justus; father of Marta Justus Foldi, Dr. Peter G. Justus of Bellevue and Dr. Robert E. Justus of Okanogan Co.; grandfather of Gregory, Christopher, Benjamin, Matthew, Alexander, Katherine, David, and Stephen. Services 2 PM, Sat., Sept. 2, 1995 at WAYSIDE UNITED CHURCH OF CHRIST, 2000 Dash Point Road SW, Federal Way. Arrangements by BONNEY-WATSON Federal Way, 1535 SW Dash Point Road. Remembrances to the American Heart Association or Fred Hutchinson Cancer Research Center.”',
     'translation': '', 'language': 'English',
     'context': 'George’s 1995 obituary gives his death date and place, “resided in King Co. since 1949,” the 28 February 1936 marriage date (family-supplied; no certificate found), the business titles Justus Solid Cedar Homes and Spring Valley Montessori School, his three children and eight grandchildren. Burial is not stated. The clipping was photographed for Find a Grave memorial 304447471.',
     'credit': 'The News Tribune (Tacoma), 1 September 1995, p. 30; clipping photo on Find a Grave memorial 304447471.', 'featured': True},
    {'id': 'a_justus_birth_1913_entry94', 'title': 'Hőgyész civil birth register, 1913, entry no. 94 — György (George) Jusztus, born 14 August 1913', 'date': '14 August 1913 (registered 20 August 1913)', 'place': 'Hőgyész, Tolna County, Hungary', 'kind': 'record',
     'image': 'assets/docs/justus_birth_1913_hogyesz_entry94.jpg', 'thumb': 'assets/thumbs/justus_birth_1913_hogyesz_entry94.jpg',
     'personIds': ['J_George', 'J_Lajos', 'J_Friderica'], 'sourceId': 'X93',
     'transcription': 'Folyó szám (entry no.): 94. A bejegyzés ideje: 1913. aug. 20. A születés ideje: 1913. aug. 14. A gyermek utóneve, neme, vallása: György, fiú, izr. (György, male, Israelite). A szülők: Jusztus/Jusztusz Lajos, bérkocsis (cabman), izr., 23; Friedenthal Friderika, izr., 22; lakhely: Hőgyész. (Page marked “16.”; entries 90–95 are August 1913.)',
     'translation': 'Entry no. 94. Registered 20 August 1913; born 14 August 1913; child György, male, Israelite; parents Jusztus Lajos, cabman, Israelite, aged 23, and Friedenthal Friderika, Israelite, aged 22; residence Hőgyész.',
     'language': 'Hungarian',
     'context': 'The original civil record that proves George Robert Justus’s parentage and birth date. The entry number is 94 (not 45, as the companion Hungary report misread it); the crop is from the FamilySearch source image attached to George’s profile L1LP-WRB. The father’s age 23 fits his 20 September 1889 birth; the mother’s age 22 fits May 1889.',
     'credit': 'FamilySearch, “Hungary Civil Registration, 1895–1980”, ark 6VB9-58Q2; original image via ancestors.familysearch.org (profile L1LP-WRB, i/1).', 'featured': True},
    {'id': 'a_justus_marriage_1912_entry34', 'title': 'Hőgyész marriage register, 1912, entry no. 34 — Jusztus Lajos and Friedenthal Friderika, 3 November 1912', 'date': '3 November 1912', 'place': 'Hőgyész, Tolna County, Hungary', 'kind': 'record',
     'image': 'assets/docs/justus_marriage_1912_hogyesz_entry34.jpg', 'thumb': 'assets/thumbs/justus_marriage_1912_hogyesz_entry34.jpg',
     'personIds': ['J_Lajos', 'J_Friderica', 'J_Moricz', 'J_Nina', 'J_Rafael', 'J_Verona'], 'sourceId': 'X94',
     'transcription': 'Folyó szám: 34. A házasságkötés helye és ideje: Hőgyész, 1912. nov. 3. A vőlegény: Jusztus Lajos, bérkocsis (cabman), izr., szül. 1889. szept. 20., lak. Hőgyész; szülei: Jusztus Móricz és Guthmann Nina. A menyasszony: Friedenthal Friderika, izr., szül. 1889. máj. 3., lak. Hőgyész; szülei: Friedenthal Rafael és Goitein Verona. Tanúk: Lazarovics Benő és Friedmann Mór. Az aláírás: “Friedenthal Frida”.',
     'translation': 'Entry no. 34. Place and date of marriage: Hőgyész, 3 November 1912. Groom: Jusztus Lajos, cabman, Israelite, born 20 September 1889, residing Hőgyész; his parents Jusztus Móricz and Guthmann Nina. Bride: Friedenthal Friderika, Israelite, born 3 May 1889, residing Hőgyész; her parents Friedenthal Rafael and Goitein Verona. Witnesses: Benő Lazarovics and Mór Friedmann. Bride’s signature: “Friedenthal Frida”.',
     'language': 'Hungarian',
     'context': 'The primary record of the marriage and of George’s four grandparents. It is entry no. 34 of 3 November 1912 (not 1911 entry no. 84, as the companion Hungary report misread it). It gives the birth dates 20 September 1889 and 3 May 1889 that conflict with the 12 September / 1 May dates in Yad Vashem and the FamilySearch tree; the earlier dates are preferred here, with the conflict kept. The bride signs herself Frida.',
     'credit': 'FamilySearch, “Hungary Civil Registration, 1895–1980”, arks 6VBM-J5DL (Jusztus Lajos), 6VBM-J567 (Friedenthal Friderika), 6VBM-J5DT (Jusztus Móricz), 6VBM-J56M (Guthmann Nina), 6VBM-J564 (Goitein Verona); image attached to profile L1LP-74H.', 'featured': True},
    {'id': 'a_jozsef_birth_1918_entry124', 'title': 'Pécs civil birth register, 1918, entry no. 124 — József Jusztusz, born 10 February 1918', 'date': '10 February 1918 (registered 27 February 1918)', 'place': 'Pécs, Baranya, Hungary (pécsváradi országút 54)', 'kind': 'record',
     'image': 'assets/docs/justus_birth_1918_pecs_entry124.jpg', 'thumb': 'assets/thumbs/justus_birth_1918_pecs_entry124.jpg',
     'personIds': ['J_Jozsef', 'J_Lajos', 'J_Friderica'], 'sourceId': 'X95',
     'transcription': 'Folyó szám: 124. A bejegyzés ideje: 1918. febr. 27. A születés ideje: 1918. febr. 10. A gyermek utóneve, neme, vallása: József, fiú, izr. A szülők: Jusztusz Lajos, gőzmalmi főügyelő (?) (steam-mill supervisor, reading uncertain), izr., 28; Friedenthal Friderika, izr., 28; lakhely: Pécs, pécsváradi országút 54.',
     'translation': 'Entry no. 124. Registered 27 February 1918; born 10 February 1918; child József, male, Israelite; father Jusztusz Lajos, steam-mill supervisor (?), Israelite, aged 28; mother Friedenthal Friderika, Israelite, aged 28; residence Pécs, pécsváradi országút 54.',
     'language': 'Hungarian',
     'context': 'The original entry that ties József to the same parents as George and places the family at Pécs by early 1918. The register page belongs to a book whose surrounding entries use Budapest street names, but column 5 gives the parents’ residence as Pécs.',
     'credit': 'FamilySearch, “Hungary Civil Registration, 1895–1980”, ark 6JB9-C8MY; image attached to profile L1LP-WTM.', 'featured': True},
    {'id': 'a_rafael_friedenthal_death_1913', 'title': 'Kecskemét civil death register, 1913, entry no. 1028 — Rafael Friedenthal, died 15 November 1913', 'date': '15 November 1913 (registered 16 November 1913)', 'place': 'Kecskemét, Bács-Kiskun, Hungary', 'kind': 'record',
     'image': 'assets/docs/rafael_friedenthal_death_1913_kecskemet.jpg', 'thumb': 'assets/thumbs/rafael_friedenthal_death_1913_kecskemet.jpg',
     'personIds': ['J_Rafael', 'J_Verona', 'J_LajosFriedenthal', 'J_RozaMandel', 'J_Friderica'], 'sourceId': 'X112',
     'transcription': 'Folyó szám: 1028. A bejegyzés ideje: 1913. nov. 16. A halálozás ideje: 1913. nov. 15. d.e. ½3 óra. Az elhalt: Friedenthal Rafael, “v. ö. kereskedő” (retired merchant), izr., Kecskemét V. Kurucz körút (?) 9. Életkora: 77 éves. Házastársa: Goitein Verona. Szülei: néhai Friedenthal Lajos és néhai Mandel Róza. A halál oka: aggkori kimerülés és … (senile exhaustion).',
     'translation': 'Entry no. 1028. Registered 16 November 1913; died 15 November 1913 at 2:30 a.m.; Rafael Friedenthal, retired merchant, Israelite, of Kecskemét V. Kurucz körút (?) 9, aged 77; wife Goitein Verona; parents the late Lajos Friedenthal and the late Róza Mandel; cause, senile exhaustion.',
     'language': 'Hungarian',
     'context': 'Friderika’s father’s death entry, naming his wife Verona Goitein and his parents Lajos Friedenthal and Róza Mandel, and so extending the Friedenthal line one more generation. The index record is filed under his wife’s name, “Goitein Friedenthal Verona.” The occupation wording after “kereskedő” and the street reading are uncertain; the age 77 implies a birth about 1836. The image stacks the left half (name, dates, address) above the facing half (wife, age, parents, cause).',
     'credit': 'FamilySearch, “Hungary Civil Registration, 1895–1980”, ark 6JSZ-WBD4; image attached to profile L1LP-3B4, i/0; two original crops stacked.', 'featured': True},
    {'id': 'a_ferenc_etelka_marriage_1940', 'title': 'Budapest civil marriage register, 1940, entry no. 1644 — Jusztusz Ferenc and Billitzer Etelka, 17 December 1940', 'date': '17 December 1940', 'place': 'Budapest IV, Rákóczi út 60 (residence), Hungary', 'kind': 'record',
     'image': 'assets/docs/justus_ferenc_marriage_1940_budapest.jpg', 'thumb': 'assets/thumbs/justus_ferenc_marriage_1940_budapest.jpg',
     'personIds': ['J_Ferenc', 'J_Etelka', 'J_Lajos', 'J_Friderica'], 'sourceId': 'X111',
     'transcription': 'Folyószám: 1644. A házasságkötés helye és ideje: Budapest, 1940. dec. 17. A vőlegény: Jusztusz Ferenc, építési rajzoló (construction draftsman), izr., szül. Hőgyész (Tolna m.) 1915. marc. 19., lak. Budapest IV. Rákóczi út 60.; szülei: Jusztusz Lajos és Friedenthal Frida. A menyasszony: Billitzer Etelka, izr., szül. Debrecen 1916. aug. 2.; szülei: Billitzer Jónás és Krausz Julianna (prob.). Tanúk: Jusztusz Lajos (Budapest IV. Rákóczi út 40.) és Billitzer Dezső.',
     'translation': 'Entry no. 1644. Place and date: Budapest, 17 December 1940. Groom: Ferenc Jusztusz, construction draftsman, Israelite, born at Hőgyész (Tolna County) on 19 March 1915, residing Budapest IV, Rákóczi út 60; parents Lajos Jusztusz and Frida Friedenthal. Bride: Etelka Billitzer, Israelite, born at Debrecen on 2 August 1916; parents Jónás Billitzer and Julianna Krausz (probable). Witnesses: Lajos Jusztusz (Budapest IV, Rákóczi út 40) and Dezső Billitzer.',
     'language': 'Hungarian',
     'context': 'The record linking Ferenc to Lajos and Frida and giving his birth date, place and occupation. The witness column names the father as Lajos Jusztus, but the witness signature looks like “Jusztusz János,” so that identification is probable only. A handwritten note dated 1950 at the foot of the page was not read reliably.',
     'credit': 'FamilySearch, “Hungary Civil Registration, 1895–1980”, arks 6YBD-6YV9, 6YBD-6YVS, 6YBD-6YVM; image attached to profile L1LP-74H, i/0 (left crop).', 'featured': False},
    {'id': 'a_benedek_goitein_death_1921', 'title': 'Budapest VI district civil death register, 1921, entry no. 1202 — Benedek Goitein, watchmaker, died 6 August 1921', 'date': '6 August 1921 (registered 7 August 1921)', 'place': 'Budapest VII, Murányi u. 30, Hungary', 'kind': 'record',
     'image': 'assets/docs/benedek_goitein_death_1921_budapest.jpg', 'thumb': 'assets/thumbs/benedek_goitein_death_1921_budapest.jpg',
     'personIds': ['J_Benedek', 'J_HermannGoitein', 'J_SaroltaTeller', 'J_Verona'], 'sourceId': 'X115',
     'transcription': 'Folyó szám: 1202. A bejegyzés ideje: 1921. aug. 7. A halálozás ideje: 1921. aug. 6. d.u. 7 óra. Az elhalt: Goitein Benedek, órasműves (watchmaker), izr., Budapest VII. Murányi u. 30. Életkora: 73 éves. Házastársa: Goitein Netti. Szülei: néhai Goitein Ármin és néhai Teller Sarolta. A halál oka: tüdőlob (pneumonia).',
     'translation': 'Entry no. 1202. Registered 7 August 1921; died 6 August 1921 at 7 p.m.; Benedek Goitein, watchmaker, Israelite, of Budapest VII, Murányi u. 30, aged 73; wife Netti Goitein; parents the late Ármin Goitein and the late Sarolta Teller; cause pneumonia.',
     'language': 'Hungarian',
     'context': 'Benedek Goitein’s death entry names his parents as Ármin (Hermann) Goitein and Sarolta Teller, the Hőgyész rabbi and his wife, which supports the tree’s place of Verona Goitein among their children. His age 73 implies a birth about 1848, conflicting with the tree’s 22 August 1843. The image stacks the left half (name, dates, address) above the facing half (age, wife, parents, cause).',
     'credit': 'FamilySearch source image attached to profiles L1LP-9WD (Sarolta Teller) and L1LP-W2V (Herman Goitein), i/1; two original crops stacked.', 'featured': False},
]
_existing_artifact_ids = {a['id'] for a in artifacts}
for _a in _new_artifacts:
    if _a['id'] not in _existing_artifact_ids:
        artifacts.append(_a)

# Refresh spouse display names after all renames
for _pid, _p in people.items():
    for _sp in _p.get('spouses', []):
        if _sp.get('id') in people:
            _sp['name'] = people[_sp['id']].get('displayName', _sp.get('name', ''))
