# -*- coding: utf-8 -*-
"""25 December 2026 browser re-pass — "Pass B" integration.

Imported by fd_build.py after fd_browse_dec25.py. Applies the findings from:
  research/hancock2/browse_dec25.md (+ json)
  research/boyer/browse_dec25.md (+ json)
  research/deep-ancestry/browse_dec25.md (+ json)
  research/morton/browse_dec25.md (+ json)

Sources X184–X208; new people (Jack Lipscombe, Harold Nunnold, the
Marsal/Kochert/Schantz parents, Quebec/Anjou ancestors, Nunnold siblings);
12 new artifacts; new/updated events and places.
"""
from fd_core import people, sources, source_ids, add_person
from fd_places_events import places, events
from fd_artifacts import artifacts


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


def _set_fact(p, label, value, confidence='medium-high', replace=False):
    facts = p.setdefault('facts', [])
    for f in facts:
        if f.get('label') == label:
            f['value'] = value
            f['confidence'] = confidence
            return
    facts.append({'label': label, 'value': value, 'confidence': confidence})


def _spouse(a, b, date='', place='', note='', confidence='documented'):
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
                sp['confidence'] = confidence
                found = True
                break
        if not found:
            people[x].setdefault('spouses', []).append(
                {'id': y, 'name': people[y].get('displayName', y), 'date': date, 'place': place,
                 'note': note, 'status': '', 'confidence': confidence})


# ===========================================================================
# 1. New sources X184–X208 (25 sources)
# ===========================================================================
passb_sources = [
    {'id': 'X184',
     'shortTitle': '1950 U.S. Census, Seattle, ED 40-59, house 107 — Sidney and Violet Hancock household (original sheet read)',
     'title': 'United States Census, 1950 — Sidney Hancock household, house 107, Enumeration District 40-59, Seattle, King County, Washington (sheets 5 line 30 and following sheet lines 1–4; original manuscript image read)',
     'publisher': 'FamilySearch, United States Census 1950 (collection 4464515); records 6X14-8QSR (Sidney), 6X14-8QSP (Violet), 6X14-8QSG (Robert), 6X14-8QSL (Jacqueline), 6X14-8QS5 (Ernest); image ark 3QHJ-5QHW-FS45-P',
     'date': '12–13 April 1950; image read 25 December 2026',
     'url': 'https://www.familysearch.org/ark:/61903/3:1:3QHJ-5QHW-FS45-P',
     'type': 'census schedule (original image read)',
     'reliability': 'original manuscript census image reconstructed at full resolution from FamilySearch deepzoom tiles and read directly; person-record pages are the index. One enumerator/index inconsistency: Jacqueline’s sex appears as “M” (indexed as son) while relationship is daughter',
     'accessed': '2026-12-25',
     'quote': 'ED 40-59, house 107, census 12–13 April 1950, Seattle, King, Washington. Line 30, page 5: Sidney Hancock, head, male, 51, married, born 1899 Montana, occupation Contractor, industry Painting, 45 hours. Following sheet: line 1, Violet Hancock, wife, female, 51, married, born 1899 England, occupation Bookkeeping, industry Mail Order House, 40 hours, citizenship status yes; line 2, Robert Hancock, son, male, 16, single, born 1934 Washington; line 3, Ernest Ziegler, son-in-law, male, 21, married, born 1929 Michigan; line 4, Jacqueline Ziegler, daughter, 19, married, born 1931 Washington, occupation Statistical Clerk, industry Telephone Company, 40 hours. No John Hancock child is in the household. The sheet marks Jacqueline’s sex “M”/indexes her as male, while the relationship column reads daughter; the 1940 index records Jacqueline A. as daughter. Crops of evidence_browse/fs_1950_census_ed40-59_sheet1_lines25-30_closeup.png and ..._sheet2_lines1-4_closeup.png are combined in the site artifact.'},
    {'id': 'X185',
     'shortTitle': '1930 and 1940 U.S. Census index — Sidney and Violet Hancock, Seattle; children Jacqueline A. and Robert F. (index only)',
     'title': 'Ancestry public search index: 1940 United States Federal Census (collection 2442) and 1930 United States Federal Census (collection 6224) — Sidney A. and Violet M. Hancock household, Seattle, King, Washington',
     'publisher': 'Ancestry public search index (record pages and images paywalled / redirect to offers)',
     'date': '1930; 1940; index viewed 25 December 2026',
     'url': 'https://www.ancestry.com/search/collections/2442?father=Sidney_Hancock&residence=_seattle-king-washington-usa_65561',
     'type': 'census index (images not viewed)',
     'reliability': 'public index rows only; images paywalled. Shows the children indexed with Sidney A. Hancock in 1940 and the absence of a John child. Conflict: 1940 index “Robert F.” vs 1956 marriage record “Robert S.”',
     'accessed': '2026-12-25',
     'quote': '1940: Sidney A Hancock (record 64872322), b. abt 1900, Montana, Head, spouse Violet M; Violet M Hancock (64872324), b. abt 1899, England, Wife; Jacqueline A Hancock (64872325), b. abt 1931, Washington, Daughter, parents Sidney A and Violet M; Robert F Hancock (64872326), b. abt 1934, Washington, Son, parents Sidney A and Violet M; all Seattle, King, Washington. 1930: Sydney A Hancock (111865235), b. abt 1899, Montana, Head, spouse Violet M; Violet M Hancock (111865239), b. abt 1898, England, Wife; Seattle. A father search for Sidney A. Hancock in 1940 returned only Jacqueline A. and Robert F.; no John. The MyHeritage snippet claiming “3 children: John Hancock and 2 other children” is not supported by the 1940 or 1950 households.'},
    {'id': 'X186',
     'shortTitle': '1920 and 1930 U.S. Census index — Charles and Sarah Lipscombe household with son Jack (index only; 1930 birth year conflict)',
     'title': 'Ancestry public search index: 1920 United States Federal Census (collection 6061, image 4391489_00756) and 1930 United States Federal Census (collection 6224, image 4547441_00824) — Charles and Sarah A. Lipscombe household, Mount View, King County, Washington, including son Jack Lipscombe',
     'publisher': 'Ancestry public search index (images not viewed)',
     'date': '1920; 1930; index viewed 25 December 2026',
     'url': 'https://www.ancestry.com/search/collections/6061/records/71253472',
     'type': 'census index (images not viewed)',
     'reliability': 'public index rows only; images paywalled. 1920 adds the fifth household member (Jack, son, b. abt 1915 Washington); 1930 index gives birth year abt 1925 which conflicts with the proved 1914 birth — likely an age-indexing error, unresolved without the image',
     'accessed': '2026-12-25',
     'quote': '1920: Jack Lipscombe, Son, parents Charles and Sarah A, Mount View, King, Washington, birth year abt 1915, birthplace Washington (record 71253472, immediately following Charles 71253468, Sarah A 71253469, Winifred 71253470, Violet 71253471; image 4391489_00756). 1930: “Jack W Libscombe”, Son, parents Charles and Sarah A, Mount View, King, Washington, birth year abt 1925 [index conflict], birthplace Washington (record 111800948; image 4547441_00824).'},
    {'id': 'X187',
     'shortTitle': 'Jack Wilfred Lipscombe (3 Jul 1914 – 8 Feb 2008) — published obituary and Find a Grave 91538809; fourth child of Charles and Sarah Lipscombe',
     'title': 'Jack Wilfred Lipscombe: published obituary (Dignity Memorial / Weed-Corley-Fish, Austin, Texas; Legacy pid 178422130), Find a Grave memorial 91538809 (Austin Memorial Park Cemetery, Section 1), and the 2023 obituary of his daughter naming her parents and siblings',
     'publisher': 'Dignity Memorial / Austin American-Statesman notice, 7 February 2008; Find a Grave 91538809; a 2023 family obituary',
     'date': 'died 8 February 2008; viewed 25 December 2026',
     'url': 'https://www.dignitymemorial.com/obituaries/austin-tx/jack-lipscombe-8211720',
     'type': 'published obituary and cemetery memorial',
     'reliability': 'published obituary and memorial with links to both parents; birth record not viewed. Identity rests on parents Charles Bromer and Sarah Ann (Burgess) Lipscombe, Seattle birth 3 July 1914, and the 1920/1930 census son Jack in the same household',
     'accessed': '2026-12-25',
     'quote': 'Obituary: “JACK W. LIPSCOMBE … went to be with God Friday, February 8, 2008 … He was born July 3, 1914, in Seattle, Washington to Charles Bromer and Sarah Ann (Burgess) Lipscombe. At Highline High School, he was a world-class track star … During World War II, he proudly served as a U.S. Army Air Corps flight instructor and then as a glider pilot … married [Betty Jo Howard] on July 29, 1946 … children include two daughters and two sons … In 1953 he was hired by Texaco.” Find a Grave 91538809: Jack Wilfred Lipscombe, b. 3 July 1914 Seattle, d. 8 February 2008 (aged 93), buried Austin Memorial Park Cemetery, Austin, Travis County, Texas, plot Sect 1; inscription “1ST LT US ARMY AIR FORCES / WORLD WAR II / GLIDER PILOT”; parents Charles B. Lipscombe 1869–1953 and Sarah Ann Lipscombe 1870–1945; spouse Betty Jo Howard Lipscombe 1926–2022 (m. 1946); son William Charles “Bill” Lipscombe 1963–2012. A 2023 family obituary names her parents Jack Wilfred Lipscombe and Betty Jo Howard Lipscombe; one daughter (d. 2023) and one son William C. Lipscombe (1963–2012) predeceased him. His living children are not named in this public archive.'},
    {'id': 'X188',
     'shortTitle': 'Find a Grave, Evergreen-Washelli Memorial Park, Seattle — Charles B. Lipscombe (25172071), Sarah Ann (25172102), Winifred G. Fix (25172035) and Leo Fix (25172011), shared marker',
     'title': 'Find a Grave memorials at Evergreen-Washelli Memorial Park, Seattle (cemetery 417974): Charles B. Lipscombe 1869–1953 (25172071), Sarah Ann Lipscombe 1870–1945 (25172102), Winifred G. Fix 7 Sep 1895 – 26 Dec 1955 (25172035), Leo Fix 1 Jul 1902 – 16 Sep 1988 (25172011) on one shared bronze marker',
     'publisher': 'Find a Grave (photographs by Nils M. Solsvik Jr.)',
     'date': 'viewed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/25172035/winifred-g-fix',
     'type': 'cemetery memorial with headstone photographs (images viewed)',
     'reliability': 'memorial pages and original headstone photographs viewed and saved; high confidence for dates, names, cemetery and shared marker. Winifred’s identity as Winifred Geraldine Lipscombe rests on matching birth date 7 Sep 1895, the 1926 marriage record and Seattle death',
     'accessed': '2026-12-25',
     'quote': 'Charles B. Lipscombe: “1869 1953”, Evergreen-Washelli Memorial Park, memorial 25172071; children list includes Jack Wilfred Lipscombe 1914–2008. Sarah Ann Lipscombe: “1870 1945”, memorial 25172102; children list includes Jack Wilfred Lipscombe. Winifred G. Fix: b. 7 Sep 1895, d. 26 Dec 1955; Leo Fix: b. 1 Jul 1902, d. 16 Sep 1988; both point to one shared bronze marker photographed and read: “LEO FIX / JULY 1, 1902  SEPT. 16, 1988 / WINIFRED G. FIX / SEPT. 7, 1895  DEC. 26, 1955.” No Find a Grave memorials were returned for Sidney A. Hancock (d. 1974), Violet Hancock (d. 1968), Clara Steinbock (d. 1930) or Harry Steinbock (d. 1949).'},
    {'id': 'X189',
     'shortTitle': 'Hancock re-pass index-only leads and blocked sources — 1871 census John Hancock (Wolfville), 1900 census John A. Hancock (Helena), Paulsen genealogy omits John; GRO, Riksarkivet 503, LOC, FamilySearch/Ancestry walls',
     'title': 'Browser re-pass access record and index-only rows for the John A. Hancock leads: 1871 Census of Canada (record 489458, image 4396322_00255), 1900 U.S. Census (record 44782703, image 4120363_00104), Paulsen Salzmann/Salsman genealogy, and the GRO/Riksarkivet/LOC/Automated Genealogy/FamilySearch/Ancestry blocks',
     'publisher': 'Ancestry public index; Kenneth S. Paulsen, Genealogy of the Salzmann/Saltzman Family of Nova Scotia; access checks 25 December 2026',
     'date': 'index rows viewed 25 December 2026',
     'url': 'https://www.ancestry.com/search/collections/1578/?name=John_Hancock&birth=1858&residence=Nova_Scotia',
     'type': 'census index (images not viewed) and access/negative record',
     'reliability': 'index rows only; images paywalled. Paulsen’s derivative genealogy omits John — a caution, not a disproof. The access blocks are negative access results, not negative evidence',
     'accessed': '2026-12-25',
     'quote': '1871 Canada census index, record 489458, image 4396322_00255: John Hancock, Wolfville, Kings, Nova Scotia, birth year 1859, birthplace Nova Scotia; image paywalled. 1900 U.S. census index, record 44782703, image 4120363_00104: John A Hancock, spouse Clara C, Helena Ward 7, Lewis and Clark, Montana, birth Dec 1862, birthplace Massachusetts, Head; image paywalled. Paulsen, Genealogy of the Salzmann/Saltzman Family of Nova Scotia: Marie Catherine Salsman and Thomas Tyley Hancock have only three children listed (41 Sidney Tyley, 42 Ann Maria, 43 Charles Albert); John is omitted. No Nova Scotia baptism seen. Automated Genealogy returned a SafeLine WAF page. Riksarkivet’s image host lbiiif.riksarkivet.se returned HTTP 503 for the Riseberga C I:9 manifest/info.json. LOC Chronicling America returned its “swamped and our servers are down” page. GRO online index redirected to Login.asp; FamilySearch pre-1950 search redirected to ident.familysearch.org login; Ancestry record pages redirect to /offers/join. “Archibald” as Sidney’s middle name still not found in any primary record.'},
    {'id': 'X190',
     'shortTitle': 'Find a Grave 256898357 — headstone of Christian Marshall (9 Jun 1841 – 16 Nov 1899) and Catherine Mackin his wife (1847–1914), Saint Mary’s Cemetery, Waterloo (image viewed)',
     'title': 'Find a Grave memorials 256898357 (Christian Marshall, 1841–1899, Saint Mary’s Cemetery, Waterloo, Seneca County, New York), duplicate 256898853 (Catherine Mackin Marshall, 1847–1914, Section 4) and older 174227420 (Catherine Mackin Marshall, “born circa 1838”) — headstone photograph viewed',
     'publisher': 'Find a Grave (photograph by T74 Scout, 2023; image in research/boyer/evidence_browse/fg_christian_marshall_headstone.jpg)',
     'date': 'photograph 2023; viewed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/256898357/christian-marshall',
     'type': 'cemetery memorial with headstone photograph (image viewed)',
     'reliability': 'original headstone photograph read directly; resolves Christian’s death date to 16 Nov 1899 and gives Catherine’s birth year as 1847 (the older memorial bio “circa 1838” is unsupported by the stone; conflict kept)',
     'accessed': '2026-12-25',
     'quote': 'Inscription read from the photograph: “CHRISTIAN MARSHALL / JUNE 9, 1841 / NOV 16, 1899 / CATHERINE MACKIN HIS WIFE / 1847 – 1914”; base “MARSHALL”. Find a Grave index fields: Christian Marshall, b. 9 Jun 1841, d. Nov 1899, buried Saint Mary’s Cemetery, Waterloo, Seneca County, New York; duplicate memorial 256898853 gives Catherine Mackin Marshall 1847–1914, “Section 4 in cemetery”; memorial 174227420 gives Catherine Mackin Marshall, b. 1838 (bio “born circa 1838”), d. 23 May 1914, Waterloo, daughter Mary Catherine Marshall Nunnold (1873–1961). The same cemetery has Frederick G. Marshall (d. 8 Dec 1945), Margaret Jane Donahue Marshall (d. 1923), Charles L. Marshall (1882–1891), Frederick G. Marshall (1890–1893), Willie Marshall (1890), Louis Marshall (1855–1934, relationship not stated), Bridget Mackin Maher (1830–1901), John Mackin (1850–), Mrs Margaret M. Mackin (1857–1949), Frank Mackin (1876–1945), Nora A Quail Mackin (1881–1954).'},
    {'id': 'X191',
     'shortTitle': 'Catherine Mackin Marshall obituary clipping (1914) — “widow of Christian Marshall”; daughter “Mrs. Henry Nunnold, of Detroit” (image viewed)',
     'title': 'Find a Grave memorial 174227420, second photograph — newspaper clipping “Mrs. Catherine Marshall” (Waterloo, May 23, 1914): widow of Christian Marshall; surviving children Mrs. Henry Nunnold of Detroit, Mrs. Edgar Camp of New Haven, and five sons Fred G., George L., John W., Charles A. and Leo Marshall',
     'publisher': 'Find a Grave memorial 174227420 (photograph added by Donkey Hoty, 2016; image in research/boyer/evidence_browse/fg_catherine_mackin_marshall_photo2016.jpg); newspaper title and page not shown on the clipping',
     'date': 'May 1914; viewed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/174227420/catherine-marshall',
     'type': 'newspaper obituary clipping (image viewed)',
     'reliability': 'original clipping image read directly; high confidence that Catherine Marshall’s daughter was “Mrs. Henry Nunnold, of Detroit” and that Catherine was the widow of Christian Marshall; the newspaper name and page are not visible',
     'accessed': '2026-12-25',
     'quote': '“Mrs. Catherine Marshall. Waterloo, May 23.—Catherine Marshall, widow of Christian Marshall, late of this village, died Saturday morning at her home in Washington street, following a long illness. She was a native of Ireland, but had lived in Waterloo for about fifty years. She leaves two daughters, Mrs. Henry Nunnold, of Detroit, Mrs. Edgar Camp, of New Haven, Conn., and five sons, Fred G., George L., John W., Charles A. and Leo Marshall, all of Waterloo. The funeral will take place from St. Mary’s Church, Tuesday morning at 9 o’clock, Rev. Father C. F. O’Loughlin officiating. Interment will be in St. Mary’s cemetery.” 23 May 1914 was a Saturday.'},
    {'id': 'X192',
     'shortTitle': 'sortedbyname SSA NUMIDENT/SS-5 extracts — Mary Catherine Nunnold (parents Henry B. Nunnold & Catherine M. Marshall) and Frederick G. Marshall (parents Christian Marshall & Catherine Mackin); images not viewed',
     'title': 'sortedbyname.com extracts of Social Security NUMIDENT / SS-5 records: Mary Catherine Nunnold (also Mary C. Boyer), born 18 September 1916 at Detroit, Wayne Co., Michigan, daughter of Henry B. Nunnold and Catherine M. Marshall; Frederick G. Marshall, born 15 July 1865 at Waterloo, New York, son of Christian Marshall and Catherine Mackin',
     'publisher': 'sortedbyname.com derivative extracts of SSA NUMIDENT/SS-5 records (pages read directly; original SS-5 images not viewed; Social Security numbers omitted here)',
     'date': 'SS-5 forms 1936–1937; pages viewed 25 December 2026',
     'url': 'https://sortedbyname.com/letter_n/nunnold/index_2.html',
     'type': 'derivative index extract (SSA NUMIDENT / SS-5)',
     'reliability': 'derivative transcription of official records; original SS-5 images and the 1880 census household page not viewed. The source file’s “Form SS-5 dated September 1900” is impossible and flagged as a data error',
     'accessed': '2026-12-25',
     'quote': '“NUNNOLD, MARY CATHERINE, also known as MARY C BOYER and MARY CATHERINE BOYER … was born 18 September 1916, in DETROIT WAYN [truncated], daughter of HENRY B NUNNOLD, (father) and CATHERINE M MARSHALL, MARY C MARSHALL, and died 5 August 2001 … Sources: NUMIDENT Death Record dated 15 August 2001; Form SS-5 … dated November 1936; Death Master File.” “MACKIN, CATHERINE, (mother); and CHRISTIAN MARSHALL, had a son, FREDERICK G MARSHALL … who was born 15 July 1865, in WATERLOO NEW [truncated]; and is marked deceased. Source: Form SS-5 … dated May 1937.” Full extracts (with SSNs) in research/boyer/evidence_browse/extracts_sortedbyname.txt.'},
    {'id': 'X193',
     'shortTitle': 'Find a Grave, Holy Sepulchre Cemetery, Rochester — Nunnold family lot (Sec. F, Lot 98): Anna Maria Nunnold (1813–1896), Henry Nunnold (1841–1896), Mary A. Schneider Nunnold (1848–1932) and children; Peter Nunnold (1844–1875) and Louis’s St. Joseph baptism “from Neuhornbach, Pfalz, Bavaria”',
     'title': 'Find a Grave memorials at Holy Sepulchre Cemetery, Rochester (cemetery 64887): Anna Maria Nunnold 172767952 (1813 – 18 Aug 1896, Sec. F Lot 98 Space 7N, children include Henry 1841–1896); Henry Nunnold 172767959 (1841 – 27 May 1896, Sec. F Lot 98 Space 4N, parents Anna Maria Nunnold 1813–1896); Mary A. Schneider Nunnold 172767970 (1848 – 2 Aug 1932); children Jacob Anthony 172767962, John Anthony 172767963, Mary Frances Brown 153970847, Theresa Maria 172767971, Carl/Charles Andrew 172767956; Louis Nunnold 172767966 with St. Joseph baptism; Peter Nunnold 119184808; Jacob Nunnold 144499413; Catherine Nunnold Kolb 69270075; Maria Nunnold Fuchs 144847835; Mary Nunnold 172767967; Mary Nunnold Bayer 173878387',
     'publisher': 'Find a Grave memorial pages (transcriptions of church records on the memorials; register images not viewed)',
     'date': 'viewed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/172767959/henry-nunnold',
     'type': 'cemetery memorials and church-record transcriptions',
     'reliability': 'memorial pages viewed directly; date/plot facts high confidence; family links on Find a Grave are memorial-creator links, not a record naming Henry’s father. The St. Joseph baptism transcription is derivative (register image not viewed)',
     'accessed': '2026-12-25',
     'quote': 'Anna Maria Nunnold, 1813 – 18 Aug 1896, Sec. F Alphabet Lot 98, Space 7N; children: Henry Nunnold 1841–1896. Henry Nunnold, 1841 – 27 May 1896, Sec. F Lot 98, Space 4N; parents Anna Maria Nunnold 1813–1896; spouse Mary A. Schneider Nunnold 1848 – 2 Aug 1932; seven children including Jacob Anthony (16 Feb 1871 – 30 Sep 1945), John Anthony (7 Feb 1873 – 28 Sep 1943), Mary Frances Brown (26 Feb 1877 – 10 Mar 1941), Theresa Maria (28 Feb 1879 – 7 Jul 1933) and Carl/Charles Andrew (22 Oct 1885 – 12 May 1960). Louis Nunnold (8 May 1870 – 17 Feb 1876), memorial 172767966: “In St Joseph Roman Catholic Church; baptised 15 May 1870: Nunold, Louis father: Peter Nunold mother: Katharina Remmel born: 08 May 1870 father from: Neuhornbach, Pfalz, Bavaria mother from: Schifferstadt, Pfalz, Bavaria witnesses: Ludwig Imo & Susanna May.” Peter Nunnold (1844 – 17 Jan 1875, aged 31), Sec. 9 East, lot 127, grave 1 north: “Enlisted July 26, 1864 Rochester, NY; Unit Co. D, 54th NY Infantry; Civil War; Discharged Nov. 10, 1864 Rochester, NY; Died Jan. 17, 1875 aged 31”; child Louis Nunnold 1870–1876. Jacob Nunnold (14 Sep 1834 – 5 May 1888, Sec 9 East, Lot 126, 4N): married Helena Nied 22 Jan 1856 at St. Joseph; children Jacob John (1859), Louis E (1862), Catherine (1864), Anna (1869–1872), George (1873–1876). Catherine Nunnold Kolb (2 Dec 1824 – 21 Dec 1882, Sec 9 East, Plot 127), wife of Jacob; spouse Jakob Kolb 1827–1890. Maria Nunnold Fuchs (6 Mar 1828 – 29 Jul 1882, Sec 9 East, Lot 143, 5N), spouse Ludwig “Lui” Fuchs 1833–1866 (m. 1856).'},
    {'id': 'X194',
     'shortTitle': 'Merkel family tree and WikiTree Nunnold-9 — conflicting parentage for Henry Nunnold (1841–1896): John Nunnold & Anna Maria Dietrich vs Johann Heinrich Nunnold & Anna Maria Bickel of Hornbach',
     'title': 'Merkel TNG family tree (F5813, F5814, F5844, F20950; Peter I60888; Jacob I17806) and WikiTree Nunnold-9 — derivative material on Henry Nunnold (1841–1896), the Hornbach/Neuhornbach family, and Harold/Henry B. Nunnold',
     'publisher': 'merkelsearch.com/gendata (John Merkel); WikiTree Nunnold-9 and Nunnold-8',
     'date': 'viewed 25 December 2026',
     'url': 'https://www.merkelsearch.com/gendata/familygroup.php?familyID=F5813&tree=tree1',
     'type': 'derivative family tree and public wiki profile',
     'reliability': 'derivative, medium at best; the Merkel attribution “John Nunnold & Anna Maria Dietrich” has no dates or sources and conflicts with the Find a Grave/Hornbach material; WikiTree Nunnold-9 (managed by a descendant) lists the Hornbach children but not a Henry b. 1841',
     'accessed': '2026-12-25',
     'quote': 'Merkel F5813: Henry Nunnold, b. 1841 France, d. 27 May 1896, bur. Rochester; father John Nunnold (F5844), mother Anna Maria Dietrich (F5844); married Mary Anna Schneider (b. 15 Feb 1848 Rochester) 17 Nov 1868 Rochester; children include Henry (abt 1870 – 9 Sep 1952 Lucas Co., Ohio; m. Mary Marshall 26 Jun 1900 Rochester), Jacob Anton, John Anton, Mary Francisca, Charles Andrew. F5844 has no dates or places. F20950: Henry Nunnold / Anna Maria Bickel, married 16 Aug 1824 Hornbach, Pfalz, Bayern; children Henry (b. 18 Oct 1829 Hornbach, d. 27 Mar 1901 Rochester), Jacob (b. 14 Sep 1834 Hornbach, d. 1888), Peter (b. 16 Dec 1843 Hornbach; marriage to Catherine Remmel 19 Sep 1867 Rochester). WikiTree Nunnold-9 (Heinrich Nunnold 18 Oct 1829 Hornbach – 27 Mar 1901 Rochester, son of Johann Heinrich Nunnold and Anna Maria Bickel): siblings Catharina, Charlotta, Jacob, Nicolaus, Dorothea, Elisabetha, Peter, Ludovica — no Henry b. 1841. Merkel F5814: Henry Nunnold (abt 1870 – 9 Sep 1952) married Mary Marshall 26 Jun 1900 Rochester; Mary’s father Christian Marshall (F5815), mother Catherine Mackin (F5815).'},
    {'id': 'X195',
     'shortTitle': 'Ancestry public index rows — Nunnold/Marshall/Boyer/Harold Nunnold: NY marriage index (Rochester), 1860–1880 Waterloo censuses, NY death index, 1910 Wayne Co. MI / 1920 Toledo censuses, Michigan birth index Harold, Ohio death index, 1950 Toledo Boyer row, Blade obituary indexes',
     'title': 'Ancestry public search-index rows (images and record pages paywalled): New York State Marriage Index 1881–1967 (Mary C. Marshall record 5383992; Henry B. Nunnold record 5387967 — Rochester); Seneca Co. censuses 1860/1870/1880 (Christian/Catharine/Christain/Catherine Marshall, Waterloo); NY Death Index 1852–1956 (Christian 1899, Catherine 1914); 1910 U.S. Census (Henry B. Nunnold, Wayne Co., Mich., record 12673702); 1920 U.S. Census (Henry B. Nunnold, Toledo Ward 12, record 21362523; Harold Nunnold, same ward, record 21362526); 1930/1940/1950 Harold Nunnold rows; Michigan Births and Christenings (Harold Nunnold, record 122446) and Michigan Birth Records 1867–1914 (record 3318309); Ohio Death Records (Harold, record 1273686, birthplace New York); WWII Draft Card (Harold Willard Nunnold, record 199460936); Blade Obituary Index (Paul J. Boyer, record 29377, residence 2266 Scottwood Ave; Harold, records 201192/460978); 1950 U.S. Census index (Paul Boyer Jr record 210868054; Mary C. Boyer record 210868055; Mary C. Boyer 1950 Toledo; Paul J. Boyer 1930 Toledo record 71102413; 1940 OCR variants)',
     'publisher': 'Ancestry public search listings (masked fields visible in page state; images not viewed)',
     'date': 'index rows viewed 25 December 2026',
     'url': 'https://www.ancestry.com/search/?name=Harold_Nunnold&birth=1902&residence=_toledo-lucas-ohio-usa',
     'type': 'database index rows (images not viewed)',
     'reliability': 'index only; records/images paywalled. Michigan birth index parents are masked (five-letter father, nine-letter mother); the Ohio death index gives Harold’s birthplace as New York, conflicting with the Michigan birth index — conflict kept',
     'accessed': '2026-12-25',
     'quote': 'New York State Marriage Index: Mary C. Marshall and Henry B. Nunnold, both Rochester, records 5383992 and 5387967 (years masked). Harold Nunnold: Michigan Births and Christenings Index, father “xxxxx Nunnold”, mother “xxxxxxxxx Nunnold”, birth 4 Nov 1902, Michigan; 1920 census Toledo Ward 12 (record 21362526, three record numbers from Henry B. Nunnold 21362523); WWII draft card “Harold Willard Nunnold”; Ohio death index “Harold W Nunnold — Birth [masked] New York, USA — Death [masked] 1982 Lucas, Ohio”; Blade Obituary Index “Birth abt 1903; Death 28 Jul 1982”. Paul J. Boyer: Blade Obituary Index “Birth abt 1910 — Death 16 Sep 1971 — Residence 2266 Scottwood Ave.” (record 29377); WWII Draft Cards Young Men “Paul Joseph Boyer … Birth [masked] Greencastle, Putnam, Indiana; Residence Toledo, Lucas, Ohio” (record 200172598); 1950 census index “Paul Boyer Jr” (210868054) immediately before “Mary C Boyer” (210868055), Toledo. Masked 1940/1950 details only; household composition unverified.'},
    {'id': 'X196',
     'shortTitle': 'sortedbyname SSA extracts — Paul J. Boyer NUMIDENT death claim (b. 2 May 1910, d. 16 Sep 1971, Toledo; no parents named) and Harold W. Nunnold (b. 4 Nov 1902, d. 28 Jul 1982; Army 22 Sep 1920 – 21 Sep 1921, same dates as Austin G. Nunnold)',
     'title': 'sortedbyname.com extracts of SSA NUMIDENT / death-claim and VA BIRLS records: Paul J. Boyer (also Paul Boyer), born 2 May 1910, died September 1971; death claim filed 18 October 1971, Toledo OH district office; no parents named. Harold W. Nunnold, born 4 November 1902, entered the U.S. Army 22 September 1920, released 21 September 1921, died 28 July 1982; Austin G. Nunnold has the same enlistment/release dates',
     'publisher': 'sortedbyname.com derivative extracts (pages read directly; original records/images not viewed; Social Security numbers omitted here)',
     'date': 'pages viewed 25 December 2026',
     'url': 'https://sortedbyname.com/letter_b/boyer/index_553.html',
     'type': 'derivative index extract (SSA NUMIDENT / VA BIRLS)',
     'reliability': 'derivative transcription of official index records; no parent names in either extract; a supporting indicator for Harold’s parentage only',
     'accessed': '2026-12-25',
     'quote': '“BOYER, PAUL J, also known as PAUL BOYER … was born 2 May 1910, and died 16 September 1971, in September 1971. Sources: NUMIDENT Claim Record Death claim … dated 18 October 1971 TOLEDO OH DISTRICT OFFICE; NUMIDENT Death Record … dated 30 December 1987; Death Master File.” “NUNNOLD, HAROLD W … was born 4 November 1902, entered the United States Army 22 September 1920, was released 21 September 1921, and he died 28 July 1982.” Austin G. Nunnold’s extract shows the same 22 Sep 1920 – 21 Sep 1921 Army dates (and a second stint 31 Oct 1942 – 10 Jun 1943). Full extracts (with SSNs) in research/boyer/evidence_browse/extracts_sortedbyname.txt.'},
    {'id': 'X197',
     'shortTitle': 'Find a Grave 113191874 — Charles Boyer, Mount Calvary Cemetery, Vincennes: Civil War headstone “CO. C. 143RD IND. INF.”; death 15 Sep 1887 from the 1975 Catholic Cemeteries Book Five (headstone image viewed)',
     'title': 'Find a Grave memorial 113191874 — Charles Boyer, d. 15 Sep 1887, Vincennes, Knox County, Indiana; Mount Calvary Cemetery; VETERAN; inscription “Co. C 143rd Ind Inf”; dates/place from “Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five, 1975”; two headstone photographs viewed (government stone “CHARLES BOYER / CO. C. / 143RD IND. INF.”, no dates on stone)',
     'publisher': 'Find a Grave (photographs in research/boyer/evidence_browse/fg_charles_boyer_1887_headstone.jpg and _photo2.jpg)',
     'date': 'viewed 25 December 2026',
     'url': 'https://www.findagrave.com/memorial/113191874/charles-boyer',
     'type': 'cemetery memorial with headstone photographs (images viewed)',
     'reliability': 'headstone photograph shows company and regiment; the death date/place come from a 1975 cemetery-book transcription quoted on the memorial, not from the stone. No civil or church death record viewed; parentage link still rests on family material',
     'accessed': '2026-12-25',
     'quote': 'Find a Grave 113191874: BIRTH unknown; DEATH 15 Sep 1887, Vincennes, Knox County, Indiana; BURIAL Mount Calvary Cemetery, Vincennes; VETERAN. “[DOD and place of d. provided by member #48827606.] Inscription: Co. C 143rd Ind Inf. Gravesite Details: Information taken from ‘Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five, 1975’.” Headstone photograph read: “CHARLES BOYER / CO. C. / 143RD IND. INF.” (no dates on the stone; a visitor flower says “Co G” but the stone reads Co. C). Mount Calvary Boyer surname list includes John Boyer, 18 Feb 1833 – 5 Apr 1867 (memorial 113191880, Charles’s brother), Julia Ann DeLisle Boyer (1831–1910), Pierre Boyer (1822–1891), Louis Boyer (1852–1907), Elizabeth Duprey Boyer (1832–1911); no memorial found for Gabriel Boyer or Archange Metay.'},
    {'id': 'X198',
     'shortTitle': 'Indiana Civil War Soldier Database Index — Charles Boyer enlisted 28 Jan 1865 Vincennes, discharged 17 Oct 1865; headstone-provision index; Drouin vitals index rows (index only)',
     'title': 'Ancestry public index rows: “Indiana, U.S., Civil War Soldier Database Index, 1861–1865” — Charles Boyer, military 28 January 1865, Vincennes, Indiana, discharge date 17 October 1865 (db 9762, record 141245); “U.S., Headstones Provided for Deceased Union Civil War Veterans, 1861–1904” — Charles Boyer (db 1195, record 169324); “U.S., Civil War Soldier Records and Profiles” (db 1555, record 152961); Drouin Vitals (db 63583, records 1525900 Charles Boyer and 1525898 Charles-Abner Boyer); Find a Grave Index (db 60525, record 69468080); namesakes flagged: 1880 census Charles Boyer, Vincennes (db 6742, record 26890573) and 1900 census Charles Boyer, Vincennes (db 7602, record 1384548) are other men',
     'publisher': 'Ancestry public search index (record pages paywalled)',
     'date': 'index rows viewed 25 December 2026',
     'url': 'https://www.ancestry.com/search/?name=Charles_Boyer&birth=1831&death=1887&keyword=Vincennes',
     'type': 'database index rows (images not viewed)',
     'reliability': 'index only; the underlying Indiana archive entry, 143rd Indiana roster and Drouin/St Francis Xavier register images were not viewed. The 1880 and 1900 “Charles Boyer” census rows are flagged as namesakes and are not attached',
     'accessed': '2026-12-25',
     'quote': '“Web: Indiana, U.S., Civil War Soldier Database Index, 1861–1865: Name Charles Boyer; Military 28 January 1865, Vincennes, Indiana; Discharge Date 17 October 1865.” “U.S., Headstones Provided for Deceased Union Civil War Veterans, 1861–1904: Charles Boyer.” “Canada, Drouin Vitals, 1647–2012: Charles-Abner Boyer, Birth 17 Dec 1873 Vincennes; Death 26 Jun 1933 Toledo; Marriage 14 Sep 1898 Vincennes.” Co. C, 143rd Indiana Infantry (an 1865 regiment raised at Vincennes) matches the headstone. The 1880 and 1900 Charles Boyer rows in Vincennes are namesakes: Charles Abner Boyer was at St. Vincent’s orphanage in June 1880 and his father died in 1887.'},
    {'id': 'X199',
     'shortTitle': 'Fichier Origine — twelve immigrant fiches verified (transcriptions, not original act images): Étienne Boyer, Marie-Thérèse Viel, Gabriel de Celles, Barbe & Jean Poisson, Antoine Émery, Urbain Tessier, François Seguin, Jacques Sauvage, Pierre You, Jean Gateau, Catherine Paulo',
     'title': 'Fichier Origine (Fédération québécoise des sociétés de généalogie / Fédération française de généalogie), repertoire fiches read at fichierorigine.com: 16005 BOYER/LAFONTAINE/LE BOUVIER Étienne; 244071 VIEL Marie-Thérèse; 370013 CELLES (DE)/SCELLES/DUCLOS Gabriel; 243353 POISSON Barbe; 243354 POISSON Jean; 241455 EMERY/CODERRE Antoine; 243904 TESSIER/LAVIGNE Urbain; 243774 SEGUIN/LADEROUTE François; 300048 SAUVAGE Jacques; 350142 YOU/LA DECOUVERTE Pierre; 241693 GASTEAU/GATEAU Jean; 22026 POLEAU/PAULO/POLO Catherine',
     'publisher': 'fichierorigine.com (fiche pages viewed directly; compilations citing DGFQ/Jetté, DGFC, DCB and other published sources; original register images not viewed)',
     'date': 'fiches viewed 25 December 2026',
     'url': 'https://www.fichierorigine.com/fr/repertoire/boyer/-lafontaine/-le-bouvier',
     'type': 'archival research fiches (transcriptions, not original records)',
     'reliability': 'verified against Fichier Origine transcription; original act images and FamilySearch/Drouin registers were not viewed. Fichier Origine is a scholarly compilation citing DGFQ and other sources. Conflicts with earlier WikiTree/Jetté values are recorded (Viel death; Seguin death; You death place; Sauvage mother)',
     'accessed': '2026-12-25',
     'quote': 'Fiche 16005 Étienne Boyer/Lafontaine/Le Bouvier: b. c.1636 Fontaine-Milon (49139 Maine-et-Loire); d. Québec (Hôtel-Dieu) 3 Oct 1700; Carignan-Salières soldier (cie de La Fouille), arrived 1665; m. Marie-Thérèse Viel 26 Oct 1671 Québec (ND); parents Claude LE BOUVIER (boucher) & Sébastienne RAVENEAU; maternal grandparents Gilles RAVENEAU & Marguerite FRANÇOYS (Sébastienne b. 3 Apr 1597, s. 9 Nov 1639; Gilles b. 26 Feb 1600; Élisabeth b. 28 Oct 1602); father buried 20 Nov 1637. Fiche 244071 Marie-Thérèse Viel: bap. 4 Apr 1650 Rouen (St-Cande-le-Vieux); d. after 27 Aug 1699 (Jetté: after 28 Jul 1710 — conflict kept); fille du roi, arrived 1671; m. Étienne Boyer 26 Oct 1671; parents Charles VIEL & Marguerite LECHEVALIER (m. 29 Nov 1646 Rouen St-Herbland; banns 29 Sep 1646); grandparents not mentioned; eight siblings baptized 1648–1661. Fiche 370013 Gabriel de Celles/Scelles/Duclos: b. c.1623 Nonant (St-Martin), Calvados; d. Montréal 15 Dec 1671; arrived 1646; écuyer; m. Barbe Poisson 19 Nov 1651 Montréal (contract 9 Nov 1651 notary Lambert Closse); parents Jean SCELLES (écuyer) & Colette PAGNOT (also “Colette Roquer ou Roquet” in 1651); paternal grandfather Jacques SCELLES; siblings Alliet b. 23 Jul 1606, Raphaël b. 22 Jun 1615, Claude b. 20 Oct 1627, Roulland b. 9 Dec 1629. Fiche 243353 Barbe Poisson: b. c.1631 Mortagne-au-Perche; d. Montréal 7 Jan 1711; arrived 1648; m1 Léonard Lucos dit Barbot 12 Oct 1648 Montréal (ND); parents Jean POISSON & Barbe BROUST (m. 23 Apr 1611 Mortagne St-Jean et St-Malo); siblings Antoine b. 3 Apr 1612, Michel b. 24 Feb 1615, Jean b. 3 Oct 1618, Mathurine b. c.1620, Pierre b. 11 Apr 1622; father buried 22 Jun 1650, mother buried 9 Sep 1654. Fiche 243354 Jean Poisson (son): bap. 3 Oct 1618 Mortagne; d. Québec 18 Aug 1652; m. Jacqueline Chamboy 8 May 1644; parents Jean POISSON & Barbe BROUST; the parents of Jean Poisson the elder and of Barbe Broust are not named. Fiche 241455 Antoine Émery/Coderre: bap. 6 Aug 1643 Sarrazac (St-Hilaire), Dordogne; d. Contrecœur 1715; Carignan-Salières (cie de Contrecœur), 1665; m1 Marie Devault/Desvaux 13 Apr 1674 Contrecœur; parents Mégny EMERY & Marguerite PASQUAU; hamlet Le Couderc; siblings Pierre b. 30 Jul 1628, Françoise b. 8 Feb 1632, Ozay b. 10 May 1637, Geoffroy b. 17 Jun 1640. Fiche 243904 Urbain Tessier/Lavigne: bap. 10 Feb 1626 Breil (Notre-Dame), 49044 Maine-et-Loire; d. Montréal 21 Mar 1689; scieur de long, arrived 1648; m. Marie Archambault 28 Sep 1648 Québec (ND); parents Arthur TESSIER (charpentier) & Jeanne MESME (buried Château-la-Vallière 13 Mar 1648). Fiche 243774 François Seguin/Laderoute: bap. 4 Jul 1644 St-Aubin-en-Bray (Notre-Dame-et-St-Aubin), Oise; d. Montréal 9 May 1704 (WikiTree/dossier c.1701 — conflict); Carignan-Salières (cie de Saint-Ours), 1665; m. Jeanne Petit 31 Oct 1672 Boucherville; parents Laurent SEGUIN (b. c.1626 Hodenc-en-Bray, s. 22 Nov 1706 aged 80, son of Pierre Seguin & Françoise Demeslier) & Marie MASSIEU (s. 12 Feb 1677 aged 58, daughter of Adrien Massieu & Louise Landry; m. 14 Jul 1643 Cuigy-en-Bray). Fiche 300048 Jacques Sauvage: b. c.1655 Paris; d. between 1697 and 1703; arrived 1676; m. Marie-Catherine Jean 10 Jan 1690 Champlain; father Jacques (cordonnier, St-Sauveur, Paris), mother Marie SAJOT (not “Marie Fageau”; parents m. by contract 29 Nov 1638 Me Camuset, Paris); paternal grandparents Claude SAUVAGE (tailleur d’habits) & Thomasse GROULT of Rueil near Meulan; maternal grandparents Allot SAJOT & Jeanne DUBOURG of Paris. Fiche 350142 Pierre You/La Découverte: b. c.1655 La Rochelle (St-Sauveur); d. Montréal (ND) 28 Aug 1718 (dossier/WikiTree said La Rochelle — conflict); arrived 1677; sergeant of the Québec garrison; m. Marie-Madeleine Just 19 Apr 1697 Montréal (ND); father Pierre YOU (maçon et tailleur de pierre, native of St-Denis-la-Chevasse, Vendée, buried aged 62 on 29 Jul 1675 La Rochelle St-Sauveur) & Renée TURCOT (m. 15 Jan 1647 La Rochelle Ste-Marguerite, contract 11 Nov 1646); paternal grandparents André YOU (laboureur) & Suzanne BONNIN; maternal grandparents Vincent TURCOT (maître filassier, buried 1643) & Renée ROBERT; siblings Nicolas b. 1669, Geneviève b. 1673, Anne, Jeanne, Renée, Catherine. Fiche 241693 Jean Gasteau/Gateau: bap. 7 Oct 1627 Clermont (St-Lambert); d. Montréal 3 Feb 1687; engagé 1653; m. Charlotte de Coppequesne 10 Jan 1667 Montréal; parents Mathurin GATEAU & Renée LEFEBVRE — this does NOT name Catherine Gateau (wife of Vivien Jean); Mathurin & Renée are only a LOW hypothesis for her parents. Fiche 22026 Catherine Poleau/Paulo/Polo: b. c.1645 La Rochelle; d. Montréal (ND) 16 Apr 1721; fille du roi, arrived 1663; m. Étienne Campeau 26 Nov 1663 Montréal (ND) (contract 13 Nov 1663 notary Bénigne Basset); parents Pierre POLEAU & Renée COURTETELLE; sister Françoise b. 23 Jun 1644 La Rochelle (Ste-Marguerite). No Fichier Origine fiche found for Pierre Lamoureux/Jean Gabriel Lamoureux/Marie Madeleine de Vienne/Guillaume Richard/Jean Richard & Anne Meusnier/Pierre Favreau/Marie Benoît/Gilles Raveneau’s parents/Charles Viel’s parents. Extracts: research/deep-ancestry/evidence_browse/fichier_origine_extracts.txt; screenshot fiche 16005: fichier_origine_16005_etienne_boyer.png.'},
    {'id': 'X200',
     'shortTitle': 'Geneanet trees (Christian Kiefer “kiefer”; Didier Ott “dott”) — François Charles Marsal b. 16 Feb 1811 Wingen, d. 2 Sep 1887 Waterloo NY; parents Louis Marsal & Marie Madeleine Kochert; Schantz/Dentzel grandparents (derivative, medium)',
     'title': 'Geneanet public member trees “kiefer” (Christian Kiefer) and “dott” (Didier Ott) — François Charles MARSAL (b. 16 Feb 1811 Wingen, Bas-Rhin, acte 4; d. 2 Sep 1887 Waterloo, Seneca Co., New York); parents Louis MARSAL (1769–1848) & Marie Madeleine KOCHERT (1773–1846); grandparents Jean MARSAL (c.1730–1772) & Marie Françoise EYBAND (1740–1773), François Charles KOCHERT (1726–1818/19) & Marie Madeleine KOEHLER (1728–1807/19); m. 22 Sep 1834 Wingen (acte 9) Françoise SCHANTZ (b. 28 Jan 1810), parents Jean-Georges Frédéric SCHANTZ (1771–1834) & Marguerite DENTZEL (1780–1853), grandparents Léonard SCHANTZ (d. before 1803) & Marguerite BREUNER, Christian DENTZEL (b. 1748) & Françoise Éléonore HELBLING (1749–before 1816, m. 1775)',
     'publisher': 'gw.geneanet.org/kiefer and gw.geneanet.org/dott (member trees citing Wingen état civil, Archives du Bas-Rhin; original acts not viewed)',
     'date': 'viewed 25 December 2026',
     'url': 'https://gw.geneanet.org/kiefer?lang=en&n=marsal&p=charles',
     'type': 'derivative family trees (member-contributed)',
     'reliability': 'derivative trees only; two independent trees agree and cite act numbers and witnesses, but no register image was viewed. The archives67.alsace.eu ark link on the dott page resolves to Kriegsheim (“An X – Mariages 1793–1869”, image 1 of 4), not the Wingen act. Confidence medium at best; the older Wingen death attribution is superseded by Waterloo NY',
     'accessed': '2026-12-25',
     'quote': 'Both trees: François Charles MARSAL, born 16 February 1811 at Wingen (Acte No. 4, 21:00; witnesses Léonard Walther, cultivateur, 36, and Sébastien Kochert, cultivateur, 37), laboureur/cultivateur; died 2 September 1887 at Waterloo, Seneca County, New York (dott: “Usa, USA”); parents Louis MARSAL (1769–1848) and Marie Madeleine (Madelaine) KOCHERT (1773–1846); grandparents Jean MARSAL (c.1730–1772) & Marie Françoise EYBAND (1740–1773), François Charles KOCHERT (1726–1818/19) & Marie Madeleine KOEHLER (1728–1807/19); married 22 September 1834 at Wingen (Acte No. 9, 18:00; witnesses Jean Marsal, brother of the groom, tonnelier, 25; André Heichelbech, brother-in-law of the bride; George Frey, cousin of the bride; Léonard Walter, maréchal-ferrant, 33) to Françoise SCHANTZ (b. 1810); children Charles (1835), Françoise (1836), Anne Marie (1838/39), Chrétien/Christian MARSAL (MARSHALL) 1841–1899, Frédéric (1843–1846), Catherine (1846), Marguerithe (1849). Françoise SCHANTZ: born 28 January 1810 Wingen; parents Jean-Georges Frédéric SCHANTZ (1771–1834) & Marguerite DENTZEL (1780–1853); paternal grandparents Léonard SCHANTZ (d. before 1803) & Marguerite BREUNER; maternal grandparents Christian DENTZEL (b. 1748) & Françoise Éléonore HELBLING (1749–before 1816, m. 1775). Archives67 check: dott’s ark link opened Kriegsheim, “An X – Mariages 1793–1869”, image 1/4 — not the Wingen act; no Alsace act image verified. Screenshots: research/deep-ancestry/evidence_browse/geneanet_kiefer_marsal.png, geneanet_dott_marsal.png, archives67_wingen_1986932.png.'},
    {'id': 'X201',
     'shortTitle': 'Michigan Certificate of Death — Anna (Hannah) Goldstein, 19 May 1940, Detroit; State File 265265, Local File 5717; digital file 005362053_02118 (original image read)',
     'title': 'Michigan Department of Health, Certificate of Death — Anna Goldstein, died 19 May 1940 at Providence Hospital, Detroit; State File No. 265265, Local File No. 5717; Archives of Michigan digital file 005362053_02118',
     'publisher': 'Archives of Michigan, Death Certificates 1897–1952 (Preservica), IO_f2066d86-aeee-4848-b788-acf8bee94235',
     'date': 'died 19 May 1940; filed 20 May 1940; read 25 December 2026',
     'url': 'https://michigan.access.preservica.com/uncategorized/IO_f2066d86-aeee-4848-b788-acf8bee94235/',
     'type': 'civil death certificate (original image read)',
     'reliability': 'original certificate image read directly; primary record. Father anglicised as David Jacobs (for Mordechai David); mother’s maiden name read Rose Prumnicki; informant line and attending-physician signature read “Dr. David S. Morton”, evidently her son Dr. David G. Morton',
     'accessed': '2026-12-25',
     'quote': 'FULL NAME: Anna Goldstein. PLACE OF DEATH: Wayne, Detroit, Providence Hospital; usual residence 3338 Calvert, Detroit; “In this community 19 years”. Married; name of husband: Israel Goldstein, age 61. Birth date: July 10, 1883; age 56 yrs 10 mos 9 days. Birthplace Poland; housewife. Father’s name: David Jacobs (birthplace Poland). Mother’s maiden name: Rose Prumnicki (birthplace Poland). Informant: Dr. David S. Morton, 15336 Virginia Park. Burial place “Hebrew”; cemetery “Clover Hill”; date May 21, 1940. Funeral director Lewis Bros. Cause: chronic myocarditis, acute peritonitis; operation 5-13-40 for cholelithiasis & cholecystitis. Filed May 20 1940. State File No. 265265; Local File No. 5717. Attending physician’s signature “David S. Morton M.D.” (or G.), 8062 Twelfth.'},
    {'id': 'X202',
     'shortTitle': 'Michigan Certificate of Death — Abraham Jakubowitz, 21 August 1948, Detroit; State File 384007, Local File 10163; digital file 005362502_02011 (original image read)',
     'title': 'Michigan Department of Health, Certificate of Death — Abraham Jakubowitz, died 21 August 1948 at 4226 Buena Vista, Detroit; State File No. 384007, Local File No. 10163; Archives of Michigan digital file 005362502_02011',
     'publisher': 'Archives of Michigan, Death Certificates 1897–1952 (Preservica), IO_7b0a6531-72b4-4da2-af63-54157e935851',
     'date': 'died 21 August 1948; read 25 December 2026',
     'url': 'https://michigan.access.preservica.com/uncategorized/IO_7b0a6531-72b4-4da2-af63-54157e935851/',
     'type': 'civil death certificate (original image read)',
     'reliability': 'original certificate image read directly; primary record. Mother’s maiden name not known to the informant (“Rose ?”); father given as Morris Jakubowitz (for Mordechai); attending physician Dr. David G. Morton',
     'accessed': '2026-12-25',
     'quote': 'FULL NAME: Abraham Jakubowitz. PLACE OF DEATH: Wayne, Detroit, 4226 Buena Vista; usual residence 4226 Buena Vista, Detroit; “In this community 42 yrs.” Married; wife Dora, age 69. Birth date 12/15/1878; age 69 yrs 8 mos 6 days. Birthplace Poland; retired. Father’s name: Morris Jakubowitz (birthplace Poland). Mother’s maiden name: Rose ? (birthplace Poland). Informant: Mrs. Louis Davis, 15769 Turner. Burial: Oakland County, cemetery Machpelah, date 8/22/1948. Funeral director Ira Kaufman, 9419 Dexter. Died 21 August 1948, 10:30 p.m.; cause coronary thrombosis (4 yrs), carcinoma of cecum, diabetes mellitus. Filed Aug 21 1948. State File No. 384007; Local File No. 10163. Signature “David S. Morton M.D.” (or G.), 16901 W. McNichols Rd.'},
    {'id': 'X203',
     'shortTitle': 'Michigan Certificate of Death — Israel Goldstein, 14 September 1943, Detroit; Local File 11560; digital file 005362076_00535 (original image read)',
     'title': 'Michigan Department of Health, Certificate of Death — Israel Goldstein, died 14 September 1943 at 11354 North Martindale, Detroit; usual residence 3338 Calvert, Detroit; Local File No. 11560; Archives of Michigan digital file 005362076_00535',
     'publisher': 'Archives of Michigan, Death Certificates 1897–1952 (Preservica), IO_881716bb-7e67-4e2e-b1f2-e6f83fdc210e',
     'date': 'died 14 September 1943; read 25 December 2026',
     'url': 'https://michigan.access.preservica.com/uncategorized/IO_881716bb-7e67-4e2e-b1f2-e6f83fdc210e/',
     'type': 'civil death certificate (original image read)',
     'reliability': 'original certificate image read directly; primary record. Certificate birth 10 Sep 1879 conflicts with gravestone/JRI 1873 (kept 1873); mother’s maiden name reading “Sarah Malamud” is uncertain (Preservica index: unknown); wife at death “Rebecca Krasner” [or Krasnow], evidently a second marriage after Hannah’s 1940 death',
     'accessed': '2026-12-25',
     'quote': 'FULL NAME: Israel Goldstein. PLACE OF DEATH: Wayne, Detroit, 11354 North Martindale; usual residence 3338 Calvert, Detroit; “In this community 23 yrs.” Married; name of wife: Rebecca Krasner [or Krasnow], age 60. Birth date: Sept. 10, 1879; age 64 yrs 0 mos 4 days. Birthplace Poland; usual occupation Baker. Father’s name: Moses Aaron Goldstein (birthplace Poland). Mother’s maiden name: Sarah Malamud [handwriting uncertain; Preservica metadata “unknown”] (birthplace Poland). Informant: Mr. Arthur Goldstein, 3309 Calvert. Burial: place “Hebrew”; cemetery Workmen’s Circle; date Sept 16, 1943. Funeral director Lewis Bros, 7739 John R. Died Sept 14, 1943, 11 p.m.; cause coronary thrombosis. Filed Sep 16 1943. Local File No. 11560; State File No. 3120?3 (faint).'},
    {'id': 'X204',
     'shortTitle': 'Detroit Jewish News, 24 September 1943, p. 15 — Israel Goldstein obituary: Goldstein’s Bakery on Dexter Blvd; wife Rebecca; Capt. David G. Morton; Workmen’s Circle Cemetery (page image + OCR)',
     'title': 'Detroit Jewish News, 24 September 1943, page 15 — “Israel Goldstein” obituary (owner of Goldstein’s Bakery on Dexter Blvd.; buried Workmen’s Circle Cemetery 16 September after services at Lewis Bros.; wife Rebecca; sons Jonas, Arthur, Seymour, Capt. David G. Morton, Herman, Carl and Morton; daughter Mrs. Harry Jacobs)',
     'publisher': 'Bentley Historical Library, University of Michigan — Detroit Jewish News digital archive (djn.1943.09.24.001/15)',
     'date': '24 September 1943; viewed 25 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.1943.09.24.001/15',
     'type': 'digitised newspaper page (OCR and page image viewed)',
     'reliability': 'near-contemporary newspaper; high confidence for the quoted obituary. Cemetery “Workmen’s Circle” conflicts with Find a Grave’s Clover Hill Park Cemetery (headstone photo); conflict kept unresolved',
     'accessed': '2026-12-25',
     'quote': '“Israel Goldstein, owner of Goldstein’s Bakery on Dexter Blvd., was buried in Workmen’s Circle Cemetery, Sept. 16 after services at Lewis Bros. Chapel. Rabbis Moses Fischer and Weiss officiated. He died on Sept. 14. Survivors are his wife, Rebecca; Jonas, Arthur, Seymour, Capt. David G. Morton, Herman, Carl and Morton, sons; Mrs. Harry Jacobs, daughter.”'},
    {'id': 'X205',
     'shortTitle': 'Detroit Jewish News, 27 August 1948, p. 14 — Abraham Jakubowitz obituary: wife Dora; children; siblings Mrs. D. Brame of Toledo and M. A. Jacobs of New York (page image + OCR)',
     'title': 'Detroit Jewish News, 27 August 1948, page 14 — “Abraham Jakubowitz” obituary (4226 Buena Vista, died Aug. 21; wife Dora; sons Samuel, Alfred of Los Angeles, Maury Jacobs of New York; daughters Mrs. David Morton, Mrs. Louis Davis, Mrs. Albert Mankoff, Mrs. Eddy Gelberg; sister Mrs. D. Brame of Toledo; brother M. A. Jacobs of New York; interment Machpelah)',
     'publisher': 'Bentley Historical Library, University of Michigan — Detroit Jewish News digital archive (djn.1948.08.27.001/14)',
     'date': '27 August 1948; viewed 25 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.1948.08.27.001/14',
     'type': 'digitised newspaper page (OCR and page image viewed)',
     'reliability': 'near-contemporary newspaper; high confidence for the quoted obituary. Names two previously unknown siblings of Abraham (Mrs. D. Brame, M. A. Jacobs); no dates or death evidence, so kept as research leads, not added as people. Hannah, who died in 1940, is not named',
     'accessed': '2026-12-25',
     'quote': '“ABRAHAM JAKUBOWITZ, 4226 Buena Vista, died Aug. 21. Services were held at Kaufman Chapel with Rabbi Louis Goldman officiating. He is survived by his wife, Dora; three sons, Samuel, Alfred of Los Angeles, Maury Jacobs of New York; four daughters, Mrs. David Morton, Mrs. Louis Davis, Mrs. Albert Mankoff, Mrs. Eddy Gelberg; a sister, Mrs. D. Brame of Toledo; one brother, M. A. Jacobs of New York. Interment, Machpelah Cemetery.”'},
    {'id': 'X206',
     'shortTitle': 'Detroit Jewish News obituaries — Herman Goldstein (18 Nov 1949, p. 22), Dora Jakubowitz (14 Aug 1964, p. 46), Rose J. Mankoff (20 Aug 1954, p. 19) (OCR read)',
     'title': 'Detroit Jewish News obituaries (OCR read in the Bentley digitised paper): Herman Goldstein, 18 November 1949, p. 22; Dora Jakubowitz, 14 August 1964, p. 46; Rose J. Mankoff, 20 August 1954, p. 19',
     'publisher': 'Bentley Historical Library, University of Michigan — Detroit Jewish News digital archive',
     'date': '1949; 1954; 1964; viewed 25 December 2026',
     'url': 'https://digital.bentley.umich.edu/djnews/djn.1949.11.18.001/22',
     'type': 'digitised newspaper obituaries (OCR read)',
     'reliability': 'OCR text of digitised newspaper pages read; near-contemporary and high confidence for the named survivors; page images were not all saved for these three (OCR transcripts in research/morton/evidence_browse/)',
     'accessed': '2026-12-25',
     'quote': 'Herman Goldstein (18 Nov 1949, p. 22): “HERMAN GOLDSTEIN, 39, of 4211 Richton, died Nov. 13. Funeral services were at Lewis Bros. Burial, Workmen’s Circle Cemetery. He is survived by his wife, Betty; sons, David and Herschel; brothers, Joe, Arthur, Seymour, Dave, Carl and Morris, and a sister, Mrs. Harry Jacobs.” Dora Jakubowitz (14 Aug 1964, p. 46): “DORA JAKUBOWITZ, 11501 Petoskey, died Aug. 12. She leaves three sons, Samuel, Alfred and Maury Jacobs; three daughters, Mrs. David (Goldie) Morton; Mrs. Louis (Sara) Davis; and Mrs. Victor (Mollie) Gelber; 13 grandchildren and 10 great-grandchildren.” Rose J. Mankoff (20 Aug 1954, p. 19): “ROSE J. MANKOFF, 18491 Lauder, died Aug. 12. Services at Ira Kaufman Chapel. She leaves her husband, Albert; two sons, Howard and Daniel; her mother, Mrs. Dora Jacobs; three brothers and three sisters.”'},
    {'id': 'X207',
     'shortTitle': 'JRI-Poland index — Częstochowa 1901 marriage act 51 GOLDSZTEJN Izrajel & JAKUBOWICZ Chana; births Jonas 1902 (111), Abram Icyk 1905 (245), Szyia 1906 (35), Mordka Dawid 1907 (587), Chaim 1910 (166), Sura Rojza 1912 (96) (index rows only; no images)',
     'title': 'JRI-Poland Legacy Search — Częstochowa PSA Births, Marriages, Deaths 1826–1914 index rows for GOLDSZTEJN: 1901 marriage act 51 (Izrajel GOLDSZTEJN & Chana JAKUBOWICZ); births 1902 act 111 Jonas; 1905 act 245 Abram Icyk; 1906 act 35 Szyia; 1907 act 587 Mordka Dawid; 1910 act 166 Chaim; 1912 act 96 Sura Rojza',
     'publisher': 'JRI-Poland Legacy Search (jriplweb-legacy), query GOLDSZTEJN starts with + CZESTOCHOWA starts with (234 matches)',
     'date': 'index rows retrieved 25 December 2026',
     'url': 'https://legacy.jri-poland.org/jriplweb-legacy.htm',
     'type': 'vital-record index rows (images not viewed)',
     'reliability': 'index rows only; no record images viewed and the index gives no parents. The indexed register ends in 1914, so there is no Częstochowa row for Carl (1917) or Morris (1920). Identifications: high for Szyia/Seymour, Mordka Dawid/David, Chaim/Herman, Sura Rojza/Rose; probable for Jonas (index 1902 vs memorial 27 Feb 1903); possible for Abram Icyk = Arthur/Abram Gould (1905 vs memorial 1904)',
     'accessed': '2026-12-25',
     'quote': '1901, Marriage, act 51: GOLDSZTEJN Izrajel and JAKUBOWICZ Chana (Częstochowa). Births: Jonas 1902, act 111; Abram Icyk 1905, act 245; Szyia 1906, act 35; Mordka Dawid 1907, act 587; Chaim 1910, act 166; Sura Rojza 1912, act 96. Selected rows saved in research/morton/evidence_browse/jri_czestochowa_goldsztejn_1870-1914_selected.json. The 1901 marriage act should name Hannah’s parents and remains the key unviewed record for the Hannah–Abraham sibling question.'},
    {'id': 'X208',
     'shortTitle': 'Morton re-pass negative searches — Yad Vashem with new names (Prumnicki; Goldstein/Moshe Aaron/Sarah; Jakubowicz Częstochowa) no relative; no Page of Testimony by a Detroit Morton; DJC/DJN obituary negatives; JRI Prumnicki no link; FamilySearch 401 / Ancestry paywall',
     'title': 'Morton re-pass negative searches (25 December 2026): Yad Vashem advanced searches with Prumnicki variants (no results), Goldstein + Moshe Aaron + Sarah (only the known unlinked Maria Goldstein Akhiram household), Jakubowicz born Częstochowa with father Mordechai/David or mother Rose (small sets read, none matches Mordechai David & Rose), submitter searches (no Detroit Morton); JRI-Poland PRUMNICKI phonetic (213 rows, none Częstochowa/Rose); Detroit Jewish Chronicle 1932 no Jakubowitz wedding notice and 1940 no Hannah obituary; DJN 1971/1987 no Goldie or David obituary; Find a Grave no Marian Morton (1978) or Hannah Martin memorial; FamilySearch 1930/1940 API HTTP 401; Ancestry record pages paywalled',
     'publisher': 'Yad Vashem Collections; JRI-Poland Legacy Search; Bentley Historical Library DJN/DJC; Find a Grave; Ancestry/FamilySearch access checks',
     'date': 'searched 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/search-results?page=1&s_mother_maiden_name_search_en=Prumnicki',
     'type': 'negative database searches and access record',
     'reliability': 'negative searches only; OCR of the 1940 DJC and of the DJN obituary pages may be imperfect; no Holocaust victim is proved to be a relative and no new candidate is added. The unlinked clusters already on file remain unlinked leads only',
     'accessed': '2026-12-25',
     'quote': 'Yad Vashem: mother’s-maiden-name “Prumnicki” (and Prumnitzki, Prumnitzky, Pruminitzky, Prumnowicz) — no matching results. Goldstein with father Moshe Aaron and mother Sarah — one result, Maria Goldstein Akhiram, Częstochowa, alive postwar (the existing unlinked household). Jakubowicz born Częstochowa with father Mordechai (3 results), father David (10 results) or mother Rose (4 results) — no match to Mordechai David and Rose. Submitter “Morton” + David gave only three Mroczkowski of Trzcianne; “Morton” + Seymour/Morris none. JRI-Poland PRUMNICKI: 213 records, no Częstochowa row and no Rose/Roza. Detroit Jewish Chronicle 1932: no Jakubowitz wedding notice; 24/31 May 1940: no Hannah/Anna Goldstein obituary located. DJN 1971 and 1987: no Goldie Morton or David G. Morton obituary found. Find a Grave: no matching Marian Morton (d. 1978) or Hannah Martin memorial. Ancestry record detail pages redirect to /offers/join (David’s Declaration 61201/206234 image 007792452_01182; final papers 1192/554163; Ontario marriage 7921/24389134; Israel’s Canadian arrival CANIMM1913PLIST_2000908420-00336); FamilySearch 1930/1940 collection queries returned HTTP 401.'},
]

for _s in passb_sources:
    if _s['id'] not in source_ids:
        sources.append(_s)
        source_ids.add(_s['id'])

# --- Update existing sources whose text is superseded ---
_upd_source('X45',
    quote='“John A. Hancock,” spouse/family “Clara C,” Helena Ward 7, Lewis and Clark, Montana, birth date Dec 1862, birthplace Massachusetts, Head (record 44782703; image 4120363_00104, paywalled and not viewed); son “Sydney A.” (record 44782705), born May 1899, Montana. Re-pass 25 December 2026: occupation, years married, Clara’s arrival year and parents’ birthplaces remain unread because the image is paywalled.')
_upd_source('X46',
    quote='Ancestry 1871 Census of Canada, record 489458, image 4396322_00255: John Hancock, Wolfville, Kings, Nova Scotia, birth year 1859, birthplace Nova Scotia (image paywalled and not viewed; Automated Genealogy blocked by a SafeLine WAF challenge). (FamilySearch Tree states John lived in Wolfville, Kings, Nova Scotia in 1871 in the household of Charles A. Hancock.) Kenneth S. Paulsen’s Salzmann/Salsman genealogy lists only three children of Marie Catherine Salsman and Thomas Tyley Hancock (Sidney Tyley, Ann Maria, Charles Albert) and omits John — a caution on the family-tree attribution, not a disproof.')
_upd_source('X83',
    quote='Israel Goldstein — birth date 10 September 1879 (index/certificate error; gravestone and JRI-Poland give 1873), death 14 September 1943, Detroit, Wayne; parents “Moses Aaron, Sarah” (record 60872/3427306). Anna Goldstein — birth date 10 July 1883, death 19 May 1940, Detroit, Wayne; parents “David, Rose” (record 60872/990948). The original certificates were read on 25 December 2026 (X201, X203): Anna’s mother’s maiden name is Rose Prumnicki; Israel’s wife at death is Rebecca Krasner/Krasnow.')
_upd_source('X84',
    quote='Abraham Jakubowitz — birth date 15 December 1878, death 21 August 1948, Detroit, Wayne; parents “Morris, Rose” (record 60872/3176395). Dora Jakubowitz — death 12 August 1964, Wayne (record 60872/3864307). Goldie Morton — birth date 9 March 1910, death 8 June 1971, Oakland (record 60872/4457171). Abraham’s original certificate was read on 25 December 2026 (X202): born 15 Dec 1878, died 21 Aug 1948, mother recorded only as “Rose ?”.')
_upd_source('X88',
    quote='No Yad Vashem record was found naming any person as a sibling, parent, spouse or child of Israel Goldstein (son of Moses Aaron), Hannah Goldstein (daughter of Mordechai David), Abraham Jakubowitz (son of Mordechai David) or Dora Jakubowitz (daughter of Yisrael Baruch). Re-searched on 25 December 2026 with the new names (mother’s maiden name Prumnicki and variants; Goldstein with Moshe Aaron/Sarah; Jakubowicz born Częstochowa with Mordechai/David/Rose): no new candidate and no relative proved (X208). Unlinked leads only: (1) Częstochowa Birenholc family of Baruch Birenholc and Mindl Nyberg/Neiberg — sons David (b. 1910; YV 9420519), Yaakov Moshe (b. 1909; YV 1357441, 8766873) and Avraham David (b. 1911; YV 1343996, 8766874) murdered in the Shoah; no record shows Baruch was Dora’s brother. (2) Częstochowa household of Moshe Aaron Goldstein and Hela Steinhauer — daughter Sonia (b. 1931; YV 1947396, murdered at Treblinka), Aaron Goldstein (b. 1900; YV 1898007), Haja/Hela Dvora Goldstein (b. 1902; YV 1897156), Maria Goldshtein/Akhiram (alive after the war; YV 16891087); nothing ties this household to Piotrków or to Israel.')

# ===========================================================================
# 2. Hancock / Lipscombe updates
# ===========================================================================

# --- Jack Wilfred Lipscombe: fourth child of Charles and Sarah ---
add_person('H_Jack',
    name='Jack Wilfred Lipscombe', displayName='Jack Wilfred Lipscombe',
    given='Jack Wilfred', surname='Lipscombe', sex='M', living=False, generation=5, line='hancock',
    confidence='high',
    birth={'date': '1914-07-03', 'display': '3 July 1914', 'place': 'Seattle, King County, Washington'},
    death={'date': '2008-02-08', 'display': '8 February 2008', 'place': 'Austin, Travis County, Texas'},
    birthPlace='Seattle, King County, Washington', deathPlace='Austin, Travis County, Texas',
    father='H_Charles', mother='H_Sarah',
    summary='Fourth child of Charles Bromes Lipscombe and Sarah Ann Burgess, born in Seattle on 3 July 1914; Highline High School track star, University of Washington football player, U.S. Army Air Forces glider pilot and instructor in the Second World War, Boeing engineer and Texaco executive from 1953; died on 8 February 2008 and is buried at Austin Memorial Park Cemetery, Texas.',
    story=[
        'Jack Wilfred Lipscombe was born in Seattle on 3 July 1914, the fourth child and younger son of Charles Bromes Lipscombe and Sarah Ann Burgess. The 1920 census lists him as their son, aged about five, in the Mount View household with his parents and sisters Winifred and Violet; the 1930 index also lists “Jack W. Libscombe” as their son in Mount View, though its birth year of about 1925 conflicts with the 1914 birth and is treated as an indexing error (the image has not been viewed). His published obituary names his parents as “Charles Bromer and Sarah Ann (Burgess) Lipscombe” — the distinctive Bromer form also found on Charles’s 1953 death certificate.',
        'He attended Highline High School, where he was a track star, and played football at the University of Washington. During the Second World War he served in the U.S. Army Air Forces as a flight instructor and then as a glider pilot; his headstone reads “1st Lt US Army Air Forces / World War II / Glider Pilot.” He worked as a Boeing engineer and in 1953 was hired by Texaco. On 29 July 1946 he married Betty Jo Howard (1926–2022). The couple had four children; a daughter (d. 2023) and a son William Charles “Bill” Lipscombe (1963–2012) predeceased him. Living children are not named in this archive.',
        'Jack died on 8 February 2008 aged 93 and is buried in Section 1 of Austin Memorial Park Cemetery, Austin, Texas (Find a Grave 91538809). His parents’ own headstones at Evergreen-Washelli in Seattle (Find a Grave 25172071 and 25172102) list Jack Wilfred Lipscombe among their children. The earlier account that counted only Florence, Winifred and Violet is corrected.'
    ],
    facts=[
        {'label': 'Born', 'value': '3 July 1914 · Seattle, King County, Washington', 'confidence': 'high'},
        {'label': 'Died', 'value': '8 February 2008 · Austin, Travis County, Texas (aged 93)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Charles Bromes (“Bromer”) Lipscombe and Sarah Ann Burgess', 'confidence': 'high'},
        {'label': 'Siblings', 'value': 'Florence Maud Lipscombe Bacon (b. 1891), Winifred Geraldine Lipscombe Fix (1895–1955), Violet May Lipscombe Hancock (1898–1968)', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Betty Jo Howard · 29 July 1946 (Betty Jo Howard Lipscombe, 1926–2022)', 'confidence': 'high'},
        {'label': 'Military', 'value': '1st Lt, U.S. Army Air Forces, World War II — flight instructor and glider pilot', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Austin Memorial Park Cemetery, Austin, Texas, Section 1 (Find a Grave 91538809)', 'confidence': 'high'},
        {'label': 'Census conflict', 'value': '1930 census index gives birth year abt 1925; conflicts with 3 July 1914 (probably an indexing/age error; image not viewed)', 'confidence': 'medium'}
    ],
    sources=['X187', 'X188', 'X186', 'X02', 'X71', 'X72'],
    tags=['lipscombe', 'seattle', 'austin', 'veteran'],
    notes='Fourth child of Charles and Sarah Lipscombe, correcting the earlier three-daughter account. 1920 census index (record 71253472) lists Jack, son, aged abt 15? (birth abt 1915), Washington; 1930 index (111800948) lists “Jack W Libscombe”, son, birth year abt 1925 — a conflict with 1914 noted and unresolved without the image. Obituary (Dignity Memorial/Legacy) and Find a Grave 91538809 name parents, wife Betty Jo Howard (1926–2022, m. 29 July 1946), and a son William Charles “Bill” Lipscombe (1963–2012). The 2023 obituary of his daughter names four children; two living children are deliberately not named in the public archive. Birth record not viewed.')
_people_jack = people['H_Jack']
_people_jack['spouses'] = [{'name': 'Betty Jo Howard', 'date': '29 July 1946', 'place': '', 'note': 'Betty Jo Howard Lipscombe, 1926–2022; named as his wife on Find a Grave 91538809 and in his obituary. Not otherwise researched here.', 'status': '', 'confidence': 'documented'}]

# --- Winifred Geraldine Lipscombe Fix: death 26 Dec 1955, shared marker ---
_w = _P('H_Winifred')
_w.update({
    'birth': {'date': '1895-09-07', 'display': '7 September 1895 (FreeBMD: December quarter 1895)', 'place': 'Mile End, London, England'},
    'death': {'date': '1955-12-26', 'display': '26 December 1955', 'place': 'Seattle, Washington'},
    'deathPlace': 'Seattle, King County, Washington',
    'summary': 'Daughter of Charles Bromes Lipscombe and Sarah Ann Burgess, born at Mile End on 7 September 1895 (registered December quarter); emigrated to America in 1907; married Leo Fix in King County in 1926 with her parents as witnesses; died in Seattle on 26 December 1955 and is buried with Leo under a shared marker at Evergreen-Washelli.',
    'notes': 'Winifred’s own 1926 marriage certificate names her parents as witnesses, linking the Mile End child to Charles and Sarah directly. Find a Grave 25172035 and 25172011 (photograph read) give Winifred G. Fix, 7 Sep 1895 – 26 Dec 1955, and Leo Fix, 1 Jul 1902 – 16 Sep 1988, on one shared bronze marker at Evergreen-Washelli Memorial Park, Seattle.'
})
_w['story'] = list(_w.get('story', [])) + [
    'Winifred died on 26 December 1955 in the Seattle area and is buried with her husband Leo Fix (1902–1988) under a shared bronze marker at Evergreen-Washelli Memorial Park, Seattle: “Leo Fix / July 1, 1902 – Sept. 16, 1988 / Winifred G. Fix / Sept. 7, 1895 – Dec. 26, 1955” (Find a Grave 25172035 and 25172011, photograph read). The marker’s 7 September 1895 birth date refines the December-quarter registration.'
]
_set_fact(_w, 'Born', '7 September 1895 · Mile End, London, England (FreeBMD registration December quarter 1895)', 'high')
_set_fact(_w, 'Died', '26 December 1955 · Seattle, Washington', 'high')
_set_fact(_w, 'Burial', 'Evergreen-Washelli Memorial Park, Seattle — shared bronze marker with Leo Fix (1902–1988), Find a Grave 25172035 / 25172011', 'high')
_set_fact(_w, 'Married', 'Leo Fix (1 July 1902 – 16 September 1988) · 25 July 1926 · Highland Park M.E. Church, King County, Washington', 'high')
_add_sources(_w, 'X188')
_w['spouses'] = [{'name': 'Leo Fix', 'date': '25 July 1926', 'place': 'Highland Park M.E. Church, King County, Washington', 'note': 'Leo Fix, 1 July 1902 – 16 September 1988; buried with Winifred under a shared marker at Evergreen-Washelli (Find a Grave 25172011).', 'status': '', 'confidence': 'documented'}]

# --- Charles & Sarah: four children incl. Jack; Evergreen-Washelli headstones ---
_c = _P('H_Charles')
_c['story'] = [
    s.replace('Their daughters were Florence Maud (born 1891, Poplar), Winifred Geraldine (born 1895, Mile End) and Violet May (born 1898, Mile End).',
              'They had four children: Florence Maud (born 1891, Poplar), Winifred Geraldine (born 1895, Mile End), Violet May (born 1898, Mile End) and Jack Wilfred (born in Seattle on 3 July 1914).')
    for s in _c.get('story', [])
]
_c['story'].append('His headstone at Evergreen-Washelli Memorial Park, Seattle, reads “Charles B. Lipscombe / 1869 1953” and lists Jack Wilfred Lipscombe (1914–2008) among his children (Find a Grave 25172071, photograph read).')
_set_fact(_c, 'Children', 'Florence Maud Lipscombe Bacon (b. 1891), Winifred Geraldine Lipscombe Fix (1895–1955), Violet May Lipscombe Hancock (1898–1968) and Jack Wilfred Lipscombe (1914–2008)', 'high')
_set_fact(_c, 'Burial', 'Evergreen-Washelli Memorial Park, Seattle (Washelli; Find a Grave 25172071) — removed by A. A. Wright & Son, 4 March 1953', 'high')
_c['notes'] = 'Paternal grandparents John Lipscomb (b. c. 1808, Norton, Middlesex) and Mary Ann (b. c. 1807, Spitalfields) from the 1851 census. Middle name conflict Bromes/Bromer preserved. Four children, not three: Jack Wilfred Lipscombe (b. 3 July 1914 Seattle, d. 8 Feb 2008 Austin, Texas) was omitted in the earlier pass and is documented by the 1920 census index, his obituary and Find a Grave 91538809; his parents’ headstones (25172071, 25172102) list him.'
_add_sources(_c, 'X186', 'X187', 'X188')

_sr = _P('H_Sarah')
_sr['story'] = [
    s.replace('In 1901 they lived at Mile End Old Town with their daughters Florence, Winifred and Violet.',
              'In 1901 they lived at Mile End Old Town with their daughters Florence, Winifred and Violet; they had four children, for their son Jack Wilfred was born in Seattle on 3 July 1914.')
    for s in _sr.get('story', [])
]
_sr['story'].append('Her headstone at Evergreen-Washelli Memorial Park, Seattle, reads “Sarah Ann Lipscombe / 1870 1945” and lists Jack Wilfred Lipscombe (1914–2008) among her children (Find a Grave 25172102, photograph read).')
_set_fact(_sr, 'Children', 'Florence Maud Lipscombe Bacon (b. 1891), Winifred Geraldine Lipscombe Fix (1895–1955), Violet May Lipscombe Hancock (1898–1968) and Jack Wilfred Lipscombe (1914–2008)', 'high')
_set_fact(_sr, 'Burial', 'Evergreen-Washelli Memorial Park, Seattle (Washelli; Find a Grave 25172102) — removed 27 August 1945', 'high')
_sr['notes'] = 'Father’s forename conflict (William Henry vs William Dawe) is unresolved and recorded; mother Edith Short is high confidence. Sarah’s birth index has middle initial S, unexplained. Four children, not three: Jack Wilfred Lipscombe (1914–2008), born in Seattle, is listed on her Evergreen-Washelli headstone (Find a Grave 25172102).'
_add_sources(_sr, 'X186', 'X187', 'X188')

# --- Sidney A. Hancock: 1930/1940/1950 households; no John child ---
_hs = _P('H_Sidney')
_hs['summary'] = 'Born in Montana on 19 May 1899, died on his wedding anniversary in Seattle in 1974; a painting contractor, husband of Violet Lipscombe, and father of Jacqueline, Robert and (according to the 1940/1950 censuses) no John.'
_hs['story'] = list(_hs.get('story', [])) + [
    'The census households are now read. In 1930 Sidney (indexed Sydney A.) and Violet were alone in Seattle. In 1940 the household held their daughter Jacqueline A. (born about 1931, Washington) and son Robert F. (born about 1934, Washington). The 1950 census sheet for Enumeration District 40-59, house 107, read on the original image, records Sidney Hancock, 51, married, born 1899 in Montana, a contractor in painting working 45 hours; his wife Violet, 51, born 1899 in England, doing bookkeeping for a mail-order house for 40 hours and recorded as a citizen; their son Robert, 16, born 1934 in Washington; their married daughter Jacqueline Ziegler, 19, born 1931 in Washington, a statistical clerk for a telephone company; and her husband Ernest Ziegler, 21, born in Michigan. There is no John Hancock child in either household. The MyHeritage snippet claiming “3 children: John Hancock and 2 other children” is therefore unsupported; a child of that name could only have died or lived elsewhere, and no record of him was found. The sheet’s sex column for Jacqueline appears to read “M” and the index lists her as a son, while the relationship column reads daughter; it is recorded here as an enumerator/index inconsistency, not smoothed over. The 1940 index gives the son’s middle initial as F., while the 1956 marriage record says Robert S. — an unresolved conflict. “Archibald” still appears in no primary record; the census indexes give only “A.”'
]
_set_fact(_hs, '1930 census', 'Seattle, King, Washington — Sidney A. (indexed Sydney A.) Hancock, 31, born about 1899 Montana, with wife Violet M., 32, born about 1898 England (Ancestry index only)', 'medium')
_set_fact(_hs, '1940 census', 'Seattle, King, Washington — Sidney A. Hancock (b. about 1900, Montana), wife Violet M., daughter Jacqueline A. (b. about 1931, Washington) and son Robert F. (b. about 1934, Washington); no John child indexed (index only)', 'medium')
_set_fact(_hs, '1950 census', 'Seattle, ED 40-59, house 107 — Sidney Hancock, 51, married, b. 1899 Montana, Contractor / Painting, 45 hrs; Violet, 51, b. 1899 England, Bookkeeping / Mail Order House, 40 hrs, citizen; Robert, 16, b. 1934 Washington; daughter Jacqueline Ziegler, 19, married, b. 1931 Washington, Statistical Clerk / Telephone Company; son-in-law Ernest Ziegler, 21, b. Michigan; no John Hancock child (original sheet read)', 'high')
_set_fact(_hs, 'Middle name', '“Archibald” still not found in any primary record; 1930/1940/1950 census indexes give only “A.” (derivative MyHeritage lead only)', 'low')
_hs['notes'] = 'Death certificate gives parents John Hancock and Clarabell Ahnsefeldt. The 1950 census original sheet (ED 40-59, house 107) shows Sidney, Violet, son Robert (16) and daughter Jacqueline Ziegler with husband Ernest; no John child. 1940 index lists children Jacqueline A. and Robert F. — conflict with “Robert S.” on the 1956 marriage record, unresolved. The 1950 sheet marks Jacqueline’s sex “M”/indexes her as a son while the relationship is daughter — an enumerator/index inconsistency. “Archibald” still not found in any primary record.'
_add_sources(_hs, 'X184', 'X185')

# --- Violet May Lipscombe: 1950 census, siblings incl. Jack ---
_hv = _P('H_Violet')
_hv['story'] = [
    s.replace('She was the youngest of the three daughters of Charles Bromes Lipscombe and Sarah Ann Burgess: Florence Maud (born 1891, Poplar), Winifred Geraldine (born 1895, Mile End) and Violet.',
              'She was the youngest of the four children of Charles Bromes Lipscombe and Sarah Ann Burgess: Florence Maud (born 1891, Poplar), Winifred Geraldine (born 1895, Mile End), Jack Wilfred (born in Seattle in 1914) and Violet. The earlier account counted only the three daughters.')
    for s in _hv.get('story', [])
]
_hv['story'].append('In April 1950 the census enumerator for Seattle ED 40-59, house 107, recorded Violet Hancock, 51, born in England, doing bookkeeping for a mail-order house for 40 hours a week and recorded as a citizen, with her husband Sidney, 51, a painting contractor, their son Robert, 16, and their married daughter Jacqueline Ziegler, 19, a telephone-company statistical clerk, with her husband Ernest Ziegler, 21. No John Hancock child was in the household.')
_set_fact(_hv, 'Siblings', 'Florence Maud Lipscombe Bacon (b. 1891), Winifred Geraldine Lipscombe Fix (1895–1955) and Jack Wilfred Lipscombe (1914–2008)', 'high')
_set_fact(_hv, '1950 census', 'Seattle, ED 40-59, house 107 — Violet Hancock, 51, born 1899 England, Bookkeeping / Mail Order House, 40 hrs, citizenship yes; with Sidney, Robert (16) and the Zieglers (original sheet read)', 'high')
_set_fact(_hv, '1940 census', 'Seattle — Violet M. Hancock, b. about 1899 England, with Sidney and children Jacqueline A. and Robert F. (index only)', 'medium')
_add_sources(_hv, 'X184', 'X185', 'X186', 'X187', 'X188')
_hv['notes'] = 'Birth registered December quarter 1898 though born 11 September; late registration. Parents and siblings (Florence, Winifred and brother Jack, b. 1914) documented from GRO indexes, censuses, passenger lists and the parents’ and Winifred’s records. 1950 census (original sheet): age 51, b. 1899 England, bookkeeping/mail-order house, citizen; household includes Robert (16) and daughter Jacqueline Ziegler with husband Ernest; no John child.'

# --- Robert S. Hancock: 1940/1950 census, middle-initial conflict ---
_hr = _P('H_Robert')
_hr['story'] = list(_hr.get('story', [])) + [
    'The 1940 census index lists him as Robert F. Hancock, son, aged about six, born about 1934 in Washington; the 1950 census sheet for Seattle ED 40-59, house 107, read on the original image, records Robert Hancock, son, 16, single, born 1934 in Washington. These place him in his parents’ household but leave the middle initial unresolved: the 1940 index says F., while the 1956 marriage record says Robert S.'
]
_set_fact(_hr, '1940 census', 'Robert F. Hancock, son, age about 6, born about 1934 Washington, in Sidney and Violet’s Seattle household (index only)', 'medium')
_set_fact(_hr, '1950 census', 'Robert Hancock, son, 16, single, born 1934 Washington, in Sidney and Violet’s household, ED 40-59, house 107 (original sheet read)', 'high')
_set_fact(_hr, 'Middle initial conflict', '1940 index “Robert F.” vs 1956 marriage record “Robert S.” — unresolved until the 1940 image and the certificate are compared', 'medium')
_hr['notes'] = 'Middle name Sidney is family-reported; the 1956 marriage record gives “Robert S. Hancock”. The 1940 census index gives “Robert F.” (conflict kept, unresolved). Paternity is supported by the 1940/1950 census households, the 1974 death-certificate informant and family report; no birth record naming parents located. 1950: age 16, born 1934 Washington.'
_add_sources(_hr, 'X184', 'X185')

# --- John A. Hancock: index-only leads and blocks ---
_hj = _P('H_John')
_hj['story'] = list(_hj.get('story', [])) + [
    'The re-pass added index rows but no image. An Ancestry 1871 Canada census index row (record 489458, image 4396322_00255, paywalled) reads John Hancock, Wolfville, Kings, Nova Scotia, born 1859 in Nova Scotia; no Nova Scotia baptism was seen, and Kenneth S. Paulsen’s Salzmann/Salsman genealogy lists only three children of Marie Catherine Salsman and Thomas Tyley Hancock (Sidney Tyley, Ann Maria, Charles Albert), omitting John — a caution on the family-tree attribution, not a disproof. A 1900 U.S. census index row (record 44782703, image 4120363_00104, paywalled) gives John A. Hancock, spouse Clara C., Helena Ward 7, Lewis and Clark, Montana, born December 1862 in Massachusetts. Because both images are paywalled, occupation, years married, Clara’s arrival year and the parents’ birthplaces remain unread. No primary record yet gives Sidney’s middle name as Archibald.'
]
_hj['notes'] = _hj.get('notes', '') + ' 25 Dec 2026: 1871 Canada census index (record 489458) gives John Hancock, Wolfville, Kings, NS, b. 1859 NS (image paywalled; Paulsen Salzmann genealogy omits John — caution, not disproof); 1900 US census index (record 44782703) gives John A. Hancock + Clara C., Helena Ward 7, Lewis and Clark, Montana, b. Dec 1862 Massachusetts (image paywalled). No Nova Scotia baptism seen. GRO, Riksarkivet (HTTP 503), LOC, Automated Genealogy (SafeLine WAF), FamilySearch pre-1950 search and Ancestry record images remain blocked.'
_set_fact(_hj, '1871 census index', 'John Hancock, Wolfville, Kings, Nova Scotia, b. 1859, birthplace Nova Scotia (Ancestry record 489458, image 4396322_00255 paywalled; index only)', 'low')
_set_fact(_hj, '1900 census index', 'John A. Hancock, spouse Clara C., Helena Ward 7, Lewis and Clark, Montana, b. December 1862, Massachusetts (Ancestry record 44782703, image paywalled; index only)', 'medium')
_add_sources(_hj, 'X189')
_hcb = _P('H_Clarabell')
_hcb['notes'] = _hcb.get('notes', '') + ' 25 Dec 2026: Riksarkivet image host returned HTTP 503 for the Riseberga C I:9 manifest; no Swedish household-examination, confirmation or emigration record viewed.'
_add_sources(_hcb, 'X189')

# ===========================================================================
# 3. Boyer / Nunnold / Marshall / deep ancestry
# ===========================================================================

# --- New Marsal / Kochert / Schantz ancestors (Geneanet derivative, medium) ---
add_person('I_MarsalLouis', name='Louis Marsal', displayName='Louis Marsal', given='Louis', surname='Marsal', sex='M', living=False, generation=8, line='boyer', confidence='medium',
    birth={'date': '1769', 'display': '1769', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': '1848', 'display': '1848', 'place': 'Wingen, Bas-Rhin, Alsace'},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='Wingen, Bas-Rhin, Alsace',
    summary='Father of François Charles Marsal (b. 1811 Wingen) and husband of Marie Madeleine Kochert, per two Geneanet member trees (derivative, medium; original acts not viewed).',
    story=['Louis Marsal (1769–1848) of Wingen, Bas-Rhin, is given as the father of François Charles Marsal (b. 16 February 1811) in two independent Geneanet member trees (Christian Kiefer and Didier Ott), which cite the Wingen civil registers. His parents are given as Jean Marsal (c. 1730–1772) and Marie Françoise Eyband (1740–1773). The original acts have not been viewed; confidence is medium (derivative).'],
    facts=[{'label': 'Born', 'value': '1769 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
           {'label': 'Died', 'value': '1848 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
           {'label': 'Parents', 'value': 'Jean Marsal and Marie Françoise Eyband (Geneanet trees only)', 'confidence': 'medium'},
           {'label': 'Child', 'value': 'François Charles Marsal (1811–1887)', 'confidence': 'medium'}],
    sources=['X200'], tags=['marsal', 'wingen'], notes='Geneanet trees “kiefer” and “dott”; derivative only, original Wingen acts not viewed.')
add_person('I_MarsalMarieMadeleineKochert', name='Marie Madeleine Kochert', displayName='Marie Madeleine Kochert', given='Marie Madeleine', surname='Kochert', sex='F', living=False, generation=8, line='boyer', confidence='medium',
    birth={'date': '1773', 'display': '1773', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': '1846', 'display': '1846', 'place': 'Wingen, Bas-Rhin, Alsace'},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='Wingen, Bas-Rhin, Alsace',
    summary='Wife of Louis Marsal and mother of François Charles Marsal, per two Geneanet member trees (derivative, medium).',
    story=['Marie Madeleine (Madelaine) Kochert (1773–1846) of Wingen is given as the wife of Louis Marsal and mother of François Charles Marsal in the Geneanet trees of Christian Kiefer and Didier Ott. Her parents are given as François Charles Kochert (1726–1818/19) and Marie Madeleine Koehler (1728–1807/19). Derivative only; original acts not viewed.'],
    facts=[{'label': 'Born', 'value': '1773 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
           {'label': 'Died', 'value': '1846 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
           {'label': 'Parents', 'value': 'François Charles Kochert and Marie Madeleine Koehler (Geneanet trees only)', 'confidence': 'medium'},
           {'label': 'Child', 'value': 'François Charles Marsal (1811–1887)', 'confidence': 'medium'}],
    sources=['X200'], tags=['kochert', 'wingen'], notes='Geneanet trees “kiefer” and “dott”; derivative only, original Wingen acts not viewed.')
add_person('I_MarsalJean', name='Jean Marsal', displayName='Jean Marsal', given='Jean', surname='Marsal', sex='M', living=False, generation=9, line='boyer', confidence='low',
    birth={'date': 'c. 1730', 'display': 'c. 1730', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': '1772', 'display': '1772', 'place': 'Wingen, Bas-Rhin, Alsace'},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='Wingen, Bas-Rhin, Alsace',
    summary='Father of Louis Marsal, per Geneanet member trees (derivative, low-medium).',
    story=['Jean Marsal (c. 1730–1772) is given as the father of Louis Marsal (1769–1848) in Geneanet member trees; no original act was viewed.'],
    facts=[{'label': 'Born', 'value': 'c. 1730', 'confidence': 'low'}, {'label': 'Died', 'value': '1772', 'confidence': 'low'},
           {'label': 'Child', 'value': 'Louis Marsal (1769–1848)', 'confidence': 'low'}],
    sources=['X200'], tags=['marsal', 'wingen'], notes='Geneanet trees only; derivative.')
add_person('I_MarsalMarieFrancoiseEyband', name='Marie Françoise Eyband', displayName='Marie Françoise Eyband', given='Marie Françoise', surname='Eyband', sex='F', living=False, generation=9, line='boyer', confidence='low',
    birth={'date': '1740', 'display': '1740', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': '1773', 'display': '1773', 'place': 'Wingen, Bas-Rhin, Alsace'},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='Wingen, Bas-Rhin, Alsace',
    summary='Wife of Jean Marsal and mother of Louis Marsal, per Geneanet member trees (derivative, low).',
    story=['Marie Françoise Eyband (1740–1773) is given as the wife of Jean Marsal and mother of Louis Marsal in Geneanet member trees; no original act was viewed.'],
    facts=[{'label': 'Born', 'value': '1740', 'confidence': 'low'}, {'label': 'Died', 'value': '1773', 'confidence': 'low'},
           {'label': 'Child', 'value': 'Louis Marsal (1769–1848)', 'confidence': 'low'}],
    sources=['X200'], tags=['eyband', 'wingen'], notes='Geneanet trees only; derivative.')
add_person('I_KochertFrancoisCharles', name='François Charles Kochert', displayName='François Charles Kochert', given='François Charles', surname='Kochert', sex='M', living=False, generation=9, line='boyer', confidence='low',
    birth={'date': '1726', 'display': '1726', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': '1818/1819', 'display': '1818/1819', 'place': 'Wingen, Bas-Rhin, Alsace'},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='Wingen, Bas-Rhin, Alsace',
    summary='Father of Marie Madeleine Kochert, per Geneanet member trees (derivative, low).',
    story=['François Charles Kochert (1726–1818/19) is given as the father of Marie Madeleine Kochert (1773–1846) in Geneanet member trees; no original act was viewed.'],
    facts=[{'label': 'Born', 'value': '1726', 'confidence': 'low'}, {'label': 'Died', 'value': '1818/1819', 'confidence': 'low'},
           {'label': 'Child', 'value': 'Marie Madeleine Kochert (1773–1846)', 'confidence': 'low'}],
    sources=['X200'], tags=['kochert', 'wingen'], notes='Geneanet trees only; derivative.')
add_person('I_KochertMarieMadeleineKoehler', name='Marie Madeleine Koehler', displayName='Marie Madeleine Koehler', given='Marie Madeleine', surname='Koehler', sex='F', living=False, generation=9, line='boyer', confidence='low',
    birth={'date': '1728', 'display': '1728', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': '1807/1819', 'display': '1807/1819', 'place': 'Wingen, Bas-Rhin, Alsace'},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='Wingen, Bas-Rhin, Alsace',
    summary='Wife of François Charles Kochert and mother of Marie Madeleine Kochert, per Geneanet member trees (derivative, low).',
    story=['Marie Madeleine Koehler (1728–1807/19) is given as the wife of François Charles Kochert and mother of Marie Madeleine Kochert in Geneanet member trees; no original act was viewed.'],
    facts=[{'label': 'Born', 'value': '1728', 'confidence': 'low'}, {'label': 'Died', 'value': '1807/1819', 'confidence': 'low'},
           {'label': 'Child', 'value': 'Marie Madeleine Kochert (1773–1846)', 'confidence': 'low'}],
    sources=['X200'], tags=['koehler', 'wingen'], notes='Geneanet trees only; derivative.')
add_person('I_SchantzLeonard', name='Léonard Schantz', displayName='Léonard Schantz', given='Léonard', surname='Schantz', sex='M', living=False, generation=9, line='boyer', confidence='low',
    birth={'date': '', 'display': 'Unknown', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': 'before 1803', 'display': 'before 1803', 'place': ''},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='',
    summary='Father of Jean-Georges Frédéric Schantz (1771–1834), per Geneanet member trees (derivative, low).',
    story=['Léonard Schantz (died before 1803) is given as the father of Jean-Georges Frédéric Schantz and husband of Marguerite Breuner in Geneanet member trees; no original act was viewed.'],
    facts=[{'label': 'Died', 'value': 'before 1803', 'confidence': 'low'}, {'label': 'Wife', 'value': 'Marguerite Breuner', 'confidence': 'low'},
           {'label': 'Child', 'value': 'Jean-Georges Frédéric Schantz (1771–1834)', 'confidence': 'low'}],
    sources=['X200'], tags=['schantz', 'wingen'], notes='Geneanet trees only; derivative.')
add_person('I_SchantzMargueriteBreuner', name='Marguerite Breuner', displayName='Marguerite Breuner', given='Marguerite', surname='Breuner', sex='F', living=False, generation=9, line='boyer', confidence='low',
    birth={'date': '', 'display': 'Unknown', 'place': 'Wingen, Bas-Rhin, Alsace'}, death={'date': '', 'display': '', 'place': ''},
    birthPlace='Wingen, Bas-Rhin, Alsace', deathPlace='',
    summary='Wife of Léonard Schantz and mother of Jean-Georges Frédéric Schantz, per Geneanet member trees (derivative, low).',
    story=['Marguerite Breuner is given as the wife of Léonard Schantz and mother of Jean-Georges Frédéric Schantz in Geneanet member trees; no original act was viewed.'],
    facts=[{'label': 'Husband', 'value': 'Léonard Schantz', 'confidence': 'low'}, {'label': 'Child', 'value': 'Jean-Georges Frédéric Schantz (1771–1834)', 'confidence': 'low'}],
    sources=['X200'], tags=['breuner', 'wingen'], notes='Geneanet trees only; derivative.')

# --- Mary Catherine Marshall (Nunnold) — parentage proof ---
_mm = _P('I011')
_mm.update({
    'confidence': 'medium-high',
    'summary': 'Born at Waterloo, Seneca County, New York, in 1873, daughter of Christian Marshall and Catherine Mackin; married Henry B. Nunnold in Rochester on 26 June 1900; mother of Mary Catherine (Nunnold) Boyer; died in Toledo on 27 February 1961.',
    'story': [
        'Mary Catherine Marshall was born in 1873 at Waterloo, Seneca County, New York, the daughter of Christian Marshall — a cooper born at Wingen in Alsace on 9 June 1841 — and Catherine Mackin, an Irish immigrant. Her father died at Waterloo on 16 November 1899 and her mother on 23 May 1914; both lie under one headstone at Saint Mary’s Cemetery, Waterloo, which reads “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914.”',
        'The parentage is proved at the level of derivative and transcribed direct records and two images viewed, not yet by the original registers. The headstone photograph was viewed. Catherine’s 1914 obituary clipping names her surviving daughter “Mrs. Henry Nunnold, of Detroit” and calls Catherine the widow of Christian Marshall. Social Security NUMIDENT/SS-5 extracts name Mary Catherine Nunnold’s parents as Henry B. Nunnold and Catherine M. Marshall, and those of her brother Frederick G. Marshall name his parents as Christian Marshall and Catherine Mackin. The 1880 census household page, the SS-5 images and the St Mary’s Waterloo baptism and marriage registers have not been viewed.',
        'She married Henry B. Nunnold at Rochester, Monroe County, New York, on 26 June 1900; the date comes from the Merkel family tree and is consistent with New York State Marriage Index entries for both Mary C. Marshall and Henry B. Nunnold at Rochester (index rows only; the certificate was not viewed). They lived in Wayne County, Michigan by 1910 and in Toledo, Ohio by 1920. Her husband died in 1952 and Mary Catherine died in Toledo on 27 February 1961; she is buried at Calvary Cemetery, Toledo, Section 1, Lot 161.'
    ],
    'notes': 'Daughter of Christian Marshall (9 Jun 1841 – 16 Nov 1899) and Catherine Mackin (1847 – 23 May 1914) of Waterloo, NY. Proved at the level of derivative/transcribed direct records and two images viewed: the headstone photograph (X190), Catherine’s 1914 obituary naming “Mrs. Henry Nunnold, of Detroit” (X191), and SS-5/NUMIDENT extracts for Mary Catherine Nunnold (parents Henry B. Nunnold & Catherine M. Marshall) and Frederick G. Marshall (parents Christian Marshall & Catherine Mackin) (X192). The original SS-5 images, the 1880 census household page and the St Mary’s Waterloo registers have not been viewed. Marriage 26 June 1900 Rochester per Merkel tree and NY State Marriage Index entries (index only).'
})
_mm['facts'] = [
    {'label': 'Born', 'value': '1873 · Waterloo, Seneca Co., New York', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '27 February 1961 · Toledo, Lucas Co., Ohio', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Christian Marshall (9 June 1841 – 16 November 1899) and Catherine Mackin (1847 – 23 May 1914) — headstone image, 1914 obituary clipping, and SS-5 extracts; original SS-5/census images not viewed', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Henry B. Nunnold · 26 June 1900 · Rochester, Monroe Co., New York (Merkel tree and NY State Marriage Index rows; certificate not viewed)', 'confidence': 'medium-high'},
    {'label': 'Burial', 'value': 'Calvary Cemetery, Toledo, Section 1, Lot 161', 'confidence': 'medium-high'}
]
_add_sources(_mm, 'X190', 'X191', 'X192', 'X194', 'X195')
_spouse('I010', 'I011', '26 June 1900', 'Rochester, Monroe Co., New York', 'Married 26 June 1900 per Merkel family tree and NY State Marriage Index rows; certificate not viewed', 'medium-high')

# --- Henry B. Nunnold (1870–1952) ---
_nb = _P('I010')
_nb['story'] = list(_nb.get('story', [])) + [
    'He was born at Rochester in 1870, son of Henry Nunnold (1841–1896) and Mary A. Schneider (1848–1932), and married Mary Catherine Marshall at Rochester on 26 June 1900 (Merkel tree; New York State Marriage Index rows only). By 1910 the family was in Wayne County, Michigan and by 1920 in Toledo. Their children were Austin George Nunnold (1901–1986) and Mary Catherine Nunnold Boyer (1916–2001); Harold W. Nunnold (1902–1982), whose Michigan birth-index entry has masked parents and whose 1920 census row sits beside Henry’s in Toledo Ward 12, is probably a third child (X195, X196).'
]
_nb['notes'] = 'm. Mary Catherine Marshall 26 June 1900, Rochester (derivative/index only); children Austin George (1901–1986), Mary Catherine (1916–2001) and probably Harold W. (1902–1982).'
_nb['facts'] = [
    {'label': 'Birth', 'value': '1870 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
    {'label': 'Death', 'value': '9 September 1952 · Lucas Co., Ohio', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Mary Catherine Marshall · 26 June 1900 · Rochester, Monroe Co., New York (derivative/index only)', 'confidence': 'medium-high'},
    {'label': 'Children', 'value': 'Austin George (1901–1986), Mary Catherine (1916–2001), and probably Harold W. Nunnold (1902–1982)', 'confidence': 'medium'},
    {'label': 'Places', 'value': 'b. Rochester, Monroe Co., New York; d. Lucas Co., Ohio; bur. Calvary Cemetery, Toledo (Sec 1, Lot 160)', 'confidence': 'medium-high'}
]
_add_sources(_nb, 'X192', 'X194', 'X195', 'X196')

# --- Mary Catherine Nunnold (Boyer) ---
_mn = _P('I007')
_mn.update({
    'birth': {'date': '1916-09-18', 'display': '18 September 1916', 'place': 'Detroit, Wayne County, Michigan'},
    'birthPlace': 'Detroit, Wayne County, Michigan'
})
_mn['notes'] = 'Born 18 September 1916 at Detroit, Wayne County, Michigan (SS-5/NUMIDENT extract; Ohio death index gives Michigan); daughter of Henry B. Nunnold and Catherine M. Marshall. m. Paul J. Boyer 7 October 1939, Lucas Co., Ohio. Siblings: Austin George Nunnold (1901–1986) and probably Harold W. Nunnold (1902–1982).'
_mn['story'] = [
    'Mary Catherine Nunnold was born on 18 September 1916 in Detroit, Wayne County, Michigan, the daughter of Henry B. Nunnold and Mary Catherine Marshall (her SS-5/NUMIDENT extract names both parents; the Ohio death index also gives Michigan as her birthplace). She married Paul Joseph Boyer in Lucas County, Ohio, on 7 October 1939, and they raised ten children in Toledo. She died on 5 August 2001 and is buried with Paul at Calvary Cemetery, Toledo, Section 47, Lot 217, Grave 2.'
]
_mn['facts'] = [
    {'label': 'Birth', 'value': '18 September 1916 · Detroit, Wayne County, Michigan (SS-5 extract; Ohio death index gives Michigan)', 'confidence': 'medium-high'},
    {'label': 'Death', 'value': '5 August 2001 · Toledo, Lucas Co., Ohio', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Henry B. Nunnold and Mary Catherine Marshall (named in her SS-5/NUMIDENT extract)', 'confidence': 'high'},
    {'label': 'Married', 'value': 'Paul Joseph Boyer · 7 October 1939 · Lucas Co., Ohio', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Calvary Cemetery, Toledo, Sec 47, Lot 217, Grave 2', 'confidence': 'high'}
]
_add_sources(_mn, 'X192', 'X195', 'X196')

# --- Henry Nunnold (1841–1896), Anna Maria Nunnold, Mary A. Schneider ---
_hn = _P('I016')
_hn.update({
    'confidence': 'medium-high',
    'birth': {'date': '1841', 'display': '1841', 'place': 'Germany or New York (undocumented)'},
    'death': {'date': '1896-05-27', 'display': '27 May 1896', 'place': 'Rochester, Monroe County, New York'},
    'deathPlace': 'Rochester, Monroe County, New York',
    'summary': 'Born in 1841, probably in the Hornbach/Neuhornbach (Pfalz) Nunnold family; lived and died in Rochester, New York (27 May 1896), buried in the family lot at Holy Sepulchre Cemetery with Anna Maria Nunnold; husband of Mary A. Schneider; father of Henry B., Jacob Anthony, John Anthony, Mary Frances, Theresa Maria, Joseph Jacob and Charles Andrew. No record names his father.',
    'story': [
        'Henry Nunnold was born in 1841 and died in Rochester, New York, on 27 May 1896, aged 54 or 55. He is buried in Section F, Lot 98, Space 4N of Holy Sepulchre Cemetery, Rochester, the same lot as Anna Maria Nunnold (1813 – 18 August 1896, Space 7N), whose Find a Grave memorial lists Henry as her son; the family link on the memorial is the memorial creator’s, not a record naming her. He married Mary A. Schneider (1848 – 2 August 1932, Space 5N); their children were Henry B. (1870–1952), Jacob Anthony (1871–1945), John Anthony (1873–1943), Mary Frances Brown (1877–1941), Theresa Maria (1879–1933), Joseph Jacob (1881, infant) and Charles Andrew (1885–1960).',
        'The family’s origin is tied to Neuhornbach in the Palatinate by a church-record transcription on the memorial of Louis Nunnold (1870–1876): the St. Joseph Roman Catholic Church baptism of 15 May 1870 names his father Peter Nunold and says Peter was “from Neuhornbach, Pfalz, Bavaria,” his mother Katharina Remmel “from Schifferstadt, Pfalz, Bavaria.” Peter Nunnold (1844 – 17 January 1875), a Civil War veteran of Company D, 54th New York Infantry, and Jacob Nunnold (1834–1888), Catherine Nunnold Kolb (1824–1882) and Maria Nunnold Fuchs (1828–1882) are buried in Rochester as Nunnolds, and the findagrave/WikiTree/Merkel Hornbach family of Heinrich Nunnold (b. 18 Oct 1829 Hornbach) has this same sibling set — but not Henry b. 1841.',
        'No single record names Henry’s father. The Merkel tree’s attribution to “John Nunnold and Anna Maria Dietrich” has no dates or sources and conflicts with the Find a Grave and Hornbach material; Johann Heinrich Nunnold and Anna Maria Bickel of Hornbach (married 16 August 1824) are a better-fitting family but their known child list omits Henry. Henry’s membership in the Hornbach/Neuhornbach family, and Anna Maria Nunnold (1813–1896) as his mother, are therefore probable (medium-high), resting on the shared burial lot, the memorial’s family link, the St. Joseph baptism naming Neuhornbach for Peter, and the matching sibling set.'
    ],
    'notes': 'Parents: mother Anna Maria Nunnold (1813 – 18 Aug 1896) per Find a Grave family link and shared Holy Sepulchre lot (Sec. F, Lot 98: Henry Space 4N, Anna Maria Space 7N); father not named in any record. The Hornbach/Neuhornbach (Pfalz) sibling group is probable (medium-high): Peter Nunnold’s son Louis’s St. Joseph baptism (1870) says Peter was “from Neuhornbach, Pfalz, Bavaria”; the Neuhornbach link does not itself name Henry’s father. Merkel tree “John Nunnold & Anna Maria Dietrich” is unsourced and conflicts with Find a Grave/WikiTree — kept unresolved. Wife Mary A. Schneider (1848 – 2 Aug 1932).',
})
_hn['facts'] = [
    {'label': 'Born', 'value': '1841 · Germany or New York (undocumented)', 'confidence': 'medium'},
    {'label': 'Died', 'value': '27 May 1896 · Rochester, Monroe Co., New York', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 4N (Find a Grave 172767959)', 'confidence': 'high'},
    {'label': 'Mother', 'value': 'Anna Maria Nunnold (1813 – 18 August 1896), buried in the same lot (Space 7N); listed as his mother on Find a Grave; memorial family link, not a record', 'confidence': 'medium'},
    {'label': 'Father', 'value': 'Not named in any record. Probably a member of the Hornbach/Neuhornbach (Pfalz) Nunnold family; Merkel tree’s “John Nunnold & Anna Maria Dietrich” is unsourced — conflict kept', 'confidence': 'medium'},
    {'label': 'Siblings (probable)', 'value': 'Catherine Nunnold Kolb (1824–1882), Maria Nunnold Fuchs (1828–1882), Jacob Nunnold (1834–1888), Peter Nunnold (1844–1875); supported by shared Rochester burial and the Neuhornbach baptism of Peter’s son Louis', 'confidence': 'medium'},
    {'label': 'Wife', 'value': 'Mary A. Schneider · 1848 – 2 August 1932 (buried with him, Space 5N)', 'confidence': 'high'},
    {'label': 'Children', 'value': 'Henry B. (1870–1952), Jacob Anthony (1871–1945), John Anthony (1873–1943), Mary Frances Brown (1877–1941), Theresa Maria (1879–1933), Joseph Jacob (1881, infant), Charles/Andrew Carl (1885–1960)', 'confidence': 'high'}
]
_add_sources(_hn, 'X193', 'X194', 'X195')

_nw = _P('I017')
_nw.update({
    'birth': {'date': '1848', 'display': '1848', 'place': 'Rochester, Monroe County, New York'},
    'death': {'date': '1932-08-02', 'display': '2 August 1932', 'place': 'Rochester, Monroe County, New York'},
    'birthPlace': 'Rochester, Monroe County, New York', 'deathPlace': 'Rochester, Monroe County, New York',
    'notes': 'Daughter of Anton Schneider and Catherine Lambert per Merkel tree; married Henry Nunnold 17 November 1868, Rochester (Merkel, derivative). Buried Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 5N (Find a Grave 172767970).',
    'summary': 'Wife of Henry Nunnold (1841–1896), 1848 – 2 August 1932, buried in the same Holy Sepulchre lot (Sec. F, Lot 98, Space 5N).'
})
_nw['facts'] = [
    {'label': 'Born', 'value': '1848 · Rochester, Monroe Co., New York (Merkel tree; Find a Grave gives 1848)', 'confidence': 'medium'},
    {'label': 'Died', 'value': '2 August 1932 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
    {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 5N (Find a Grave 172767970)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Anton Schneider and Catherine Lambert (Merkel tree only)', 'confidence': 'low'},
    {'label': 'Husband', 'value': 'Henry Nunnold (1841–1896)', 'confidence': 'high'}
]
_add_sources(_nw, 'X193', 'X194')
_hn['spouses'] = [{'id': 'I017', 'name': 'Mary A. Schneider (Nunnold)', 'date': '', 'place': '', 'note': 'Wife; buried in the same Holy Sepulchre lot (Sec. F, Lot 98, Space 5N)', 'status': '', 'confidence': 'documented'}]
_nw['spouses'] = [{'id': 'I016', 'name': 'Henry Nunnold', 'date': '', 'place': '', 'note': 'Husband; buried in the same Holy Sepulchre lot (Sec. F, Lot 98, Space 4N)', 'status': '', 'confidence': 'documented'}]

_an = _P('I026')
_an.update({
    'death': {'date': '1896-08-18', 'display': '18 August 1896', 'place': 'Rochester, Monroe County, New York'},
    'deathPlace': 'Rochester, Monroe County, New York',
    'birthPlace': 'Germany (Pfalz?) or New York (undocumented)',
    'score': None,
    'summary': 'Anna Maria Nunnold (1813 – 18 August 1896), buried Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 7N, in the same lot as Henry Nunnold (1841–1896), whose Find a Grave memorial links him to her as son. The link is a memorial family link, not a record naming her; probably the mother of the Hornbach/Neuhornbach Nunnold sibling group.',
    'story': [
        'Anna Maria Nunnold (1813 – 18 August 1896) lies in Section F, Lot 98, Space 7N of Holy Sepulchre Cemetery, Rochester, in the same family lot as Henry Nunnold (1841–1896, Space 4N), Mary A. Schneider Nunnold (1848–1932, Space 5N) and four of Henry’s children. Her Find a Grave memorial (172767952) does not name a husband or parents; it lists Henry Nunnold as a child.',
        'The probable wider family is the Hornbach/Neuhornbach Nunnold group of the Palatinate: Peter Nunnold (1844–1875), buried in Rochester, is named in the St. Joseph baptism (1870) of his son Louis as “from Neuhornbach, Pfalz, Bavaria,” and the Rochester Nunnold graves match the sibling set given for the Hornbach family in derivative trees. No record names Anna Maria’s husband or proves her children, so the relationships are probable only (medium-high). The Merkel tree gives Henry a different mother, Anna Maria Dietrich — unsourced and in conflict; kept unresolved.'
    ],
    'notes': 'Find a Grave 172767952: Anna Maria Nunnold, 1813 – 18 Aug 1896, Sec. F Alphabet Lot 98, Space 7N; children: Henry Nunnold 1841–1896. Relationship is a memorial-created family link; no record naming her as Henry’s mother was viewed. The Hornbach/Neuhornbach link is probable (shared Rochester burial, Peter’s son’s St. Joseph baptism).'
})
_an.pop('score', None)
_an['facts'] = [
    {'label': 'Born', 'value': '1813', 'confidence': 'medium'},
    {'label': 'Died', 'value': '18 August 1896 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
    {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. F, Lot 98, Space 7N (Find a Grave 172767952)', 'confidence': 'high'},
    {'label': 'Child', 'value': 'Henry Nunnold (1841–1896), per Find a Grave family link — not a record naming her', 'confidence': 'medium'},
    {'label': 'Wider family', 'value': 'Probably the Hornbach/Neuhornbach (Pfalz) Nunnold group; no husband or parents named in any record viewed', 'confidence': 'medium'}
]
_add_sources(_an, 'X193', 'X194')

# --- New Nunnold siblings (probable; unlinked because parentage not proved) ---
add_person('I_CatherineNunnoldKolb', name='Catherine Nunnold Kolb', displayName='Catherine Nunnold Kolb', given='Catherine', surname='Nunnold Kolb', sex='F', living=False, generation=6, line='boyer', confidence='medium-high',
    birth={'date': '1824-12-02', 'display': '2 December 1824', 'place': ''}, death={'date': '1882-12-21', 'display': '21 December 1882', 'place': 'Rochester, Monroe County, New York'},
    deathPlace='Rochester, Monroe County, New York',
    summary='Probable sister of Henry Nunnold (1841–1896); buried Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Plot 127; wife of Jakob Kolb (1827–1890).',
    story=['Catherine Nunnold Kolb, born 2 December 1824 and died 21 December 1882, is buried in Section 9 East, Plot 127 of Holy Sepulchre Cemetery, Rochester. Her stone reads “Catherine, wife of Jacob; d 21 Dec 1882 aged 58y 19d.” She is one of the Rochester Nunnolds who match the Hornbach/Neuhornbach sibling set, and is probably a sister of Henry Nunnold (1841–1896); no record names her parents, so the link is probable only and she is not attached to parents in this archive.'],
    facts=[{'label': 'Born', 'value': '2 December 1824 (stone: died aged 58y 19d)', 'confidence': 'medium-high'},
           {'label': 'Died', 'value': '21 December 1882 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
           {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Plot 127 (Find a Grave 69270075)', 'confidence': 'high'},
           {'label': 'Spouse', 'value': 'Jakob (Jacob) Kolb, 1827–1890', 'confidence': 'medium-high'},
           {'label': 'Sibling', 'value': 'Probably sister of Henry Nunnold (1841–1896) and of Peter, Jacob and Maria Nunnold; unlinked pending a record', 'confidence': 'medium'}],
    sources=['X193'], tags=['boyer', 'nunnold', 'rochester'], notes='Find a Grave 69270075; probable sibling of Henry Nunnold, parentage not proved, not linked to parents.')
add_person('I_MariaNunnoldFuchs', name='Maria Nunnold Fuchs', displayName='Maria Nunnold Fuchs', given='Maria', surname='Nunnold Fuchs', sex='F', living=False, generation=6, line='boyer', confidence='medium-high',
    birth={'date': '1828-03-06', 'display': '6 March 1828', 'place': ''}, death={'date': '1882-07-29', 'display': '29 July 1882', 'place': 'Rochester, Monroe County, New York'},
    deathPlace='Rochester, Monroe County, New York',
    summary='Probable sister of Henry Nunnold (1841–1896); buried Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 143, 5N; wife of Ludwig “Lui” Fuchs (1833–1866), married 1856.',
    story=['Maria Nunnold Fuchs, born 6 March 1828 and died 29 July 1882, is buried in Section 9 East, Lot 143, 5N of Holy Sepulchre Cemetery, Rochester. She married Ludwig “Lui” Fuchs (1833–1866) in 1856. She is one of the Rochester Nunnolds matching the Hornbach/Neuhornbach sibling set and probably a sister of Henry Nunnold (1841–1896); no record names her parents, so she is not attached to parents here.'],
    facts=[{'label': 'Born', 'value': '6 March 1828', 'confidence': 'medium-high'},
           {'label': 'Died', 'value': '29 July 1882 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
           {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 143, 5N (Find a Grave 144847835)', 'confidence': 'high'},
           {'label': 'Spouse', 'value': 'Ludwig “Lui” Fuchs (1833–1866), married 1856', 'confidence': 'medium'},
           {'label': 'Sibling', 'value': 'Probably sister of Henry Nunnold (1841–1896); unlinked pending a record', 'confidence': 'medium'}],
    sources=['X193'], tags=['boyer', 'nunnold', 'rochester'], notes='Find a Grave 144847835; probable sibling of Henry Nunnold, parentage not proved.')
add_person('I_JacobNunnold', name='Jacob Nunnold', displayName='Jacob Nunnold', given='Jacob', surname='Nunnold', sex='M', living=False, generation=6, line='boyer', confidence='medium-high',
    birth={'date': '1834-09-14', 'display': '14 September 1834', 'place': ''}, death={'date': '1888-05-05', 'display': '5 May 1888', 'place': 'Rochester, Monroe County, New York'},
    deathPlace='Rochester, Monroe County, New York',
    summary='Probable brother of Henry Nunnold (1841–1896); buried Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 126, 4N; married Helena Nied at St. Joseph on 22 January 1856; children Jacob John, Louis E., Catherine, Anna and George.',
    story=['Jacob Nunnold, born 14 September 1834 and died 5 May 1888, is buried in Section 9 East, Lot 126, 4N of Holy Sepulchre Cemetery, Rochester. He married Helena Nied at St. Joseph on 22 January 1856; their children were Jacob John (1859), Louis E. (1862), Catherine (1864), Anna (1869–1872) and George (1873–1876). Derivative trees make him a son of Heinrich Nunnold and Anna Maria Bickel of Hornbach, and he is probably a brother of Henry Nunnold (1841–1896); no record names Henry’s parents, so he is not linked to parents here.'],
    facts=[{'label': 'Born', 'value': '14 September 1834', 'confidence': 'medium-high'},
           {'label': 'Died', 'value': '5 May 1888 · Rochester, Monroe Co., New York', 'confidence': 'medium-high'},
           {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 126, 4N (Find a Grave 144499413)', 'confidence': 'high'},
           {'label': 'Spouse', 'value': 'Helena Nied, married 22 January 1856 at St. Joseph', 'confidence': 'medium'},
           {'label': 'Children', 'value': 'Jacob John (1859), Louis E. (1862), Catherine (1864), Anna (1869–1872), George (1873–1876)', 'confidence': 'medium'},
           {'label': 'Sibling', 'value': 'Probably brother of Henry Nunnold (1841–1896); unlinked pending a record', 'confidence': 'medium'}],
    sources=['X193', 'X194'], tags=['boyer', 'nunnold', 'rochester'], notes='Find a Grave 144499413; Merkel I17806/WikiTree make him son of Heinrich Nunnold & Anna Maria Bickel (derivative). Probable sibling of Henry Nunnold.')
add_person('I_PeterNunnold', name='Peter Nunnold', displayName='Peter Nunnold', given='Peter', surname='Nunnold', sex='M', living=False, generation=6, line='boyer', confidence='medium-high',
    birth={'date': '1844', 'display': '1844', 'place': ''}, death={'date': '1875-01-17', 'display': '17 January 1875', 'place': 'Rochester, Monroe County, New York'},
    deathPlace='Rochester, Monroe County, New York',
    summary='Civil War veteran of Co. D, 54th New York Infantry; buried Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 127, grave 1 north; his son Louis’s St. Joseph baptism (1870) names Peter as “from Neuhornbach, Pfalz, Bavaria.” Probably a brother of Henry Nunnold.',
    story=['Peter Nunnold (1844 – 17 January 1875, aged 31) served in Company D, 54th New York Infantry during the Civil War, enlisting at Rochester on 26 July 1864 and being discharged there on 10 November 1864. He is buried in Section 9 East, Lot 127, grave 1 north of Holy Sepulchre Cemetery, Rochester. His son Louis Nunnold (8 May 1870 – 17 February 1876) was baptized at St. Joseph Roman Catholic Church on 15 May 1870; the baptism transcription on Louis’s memorial names his father Peter Nunold and his mother Katharina Remmel, both “from Neuhornbach, Pfalz, Bavaria” and “Schifferstadt, Pfalz, Bavaria” respectively. That record ties the Rochester Nunnolds to Neuhornbach. Peter is probably a brother of Henry Nunnold (1841–1896); no record names their parents, so he is not linked to parents here.'],
    facts=[{'label': 'Born', 'value': '1844', 'confidence': 'medium'},
           {'label': 'Died', 'value': '17 January 1875 · Rochester, Monroe Co., New York (aged 31)', 'confidence': 'high'},
           {'label': 'Burial', 'value': 'Holy Sepulchre Cemetery, Rochester, Sec. 9 East, Lot 127, grave 1 north (Find a Grave 119184808)', 'confidence': 'high'},
           {'label': 'Military', 'value': 'Co. D, 54th New York Infantry, Civil War — enlisted 26 July 1864 Rochester, discharged 10 November 1864 Rochester', 'confidence': 'high'},
           {'label': 'Origin', 'value': 'From Neuhornbach, Pfalz, Bavaria (St. Joseph baptism transcription of his son Louis, 1870; register image not viewed)', 'confidence': 'medium-high'},
           {'label': 'Child', 'value': 'Louis Nunnold (8 May 1870 – 17 February 1876)', 'confidence': 'medium-high'},
           {'label': 'Sibling', 'value': 'Probably brother of Henry Nunnold (1841–1896); unlinked pending a record', 'confidence': 'medium'}],
    sources=['X193', 'X194'], tags=['boyer', 'nunnold', 'rochester', 'civil-war'], notes='Find a Grave 119184808 and 172767966; St. Joseph baptism transcription is derivative (register image not viewed). Key Neuhornbach link but does not name Henry’s father.')

# --- Harold W. Nunnold: probable son of Henry B. and Mary Catherine ---
add_person('I_HaroldNunnold', name='Harold W. Nunnold', displayName='Harold W. Nunnold', given='Harold W.', surname='Nunnold', sex='M', living=False, generation=4, line='boyer', confidence='lead',
    birth={'date': '1902-11-04', 'display': '4 November 1902', 'place': 'Michigan (birth index; Ohio death index says New York)'},
    death={'date': '1982-07-28', 'display': '28 July 1982', 'place': 'Toledo, Lucas County, Ohio'},
    birthPlace='Michigan (birth index; Ohio death index says New York)', deathPlace='Toledo, Lucas County, Ohio',
    father='I010', mother='I011',
    summary='Probably a son of Henry B. Nunnold and Mary Catherine Marshall, born 4 November 1902 in Michigan and died 28 July 1982 in Toledo, Ohio. The link is probable, not proved: the Michigan birth index has masked parents, his 1920 census row sits beside Henry B. Nunnold’s in Toledo Ward 12, and his Army dates match those of Henry’s son Austin G. Nunnold.',
    story=['Harold W. Nunnold was born on 4 November 1902 (Michigan birth index, where the parents’ names are masked: five letters for the father, nine for the mother, compatible with Henry and Catherine) and died in Toledo, Ohio, on 28 July 1982. The Ohio death index gives his birthplace as New York, which conflicts with the Michigan birth index and with his sister Mary Catherine’s 1916 Detroit birth; both are kept. He served in the U.S. Army from 22 September 1920 to 21 September 1921 — the same enlistment and release dates as Austin G. Nunnold, another hint that he was Henry and Mary Catherine’s son — and married Thelma K. Sheldon on 19 October 1953. The 1920 census index places him in Toledo Ward 12, three record numbers from Henry B. Nunnold in the same ward. The parentage is therefore probable (medium-high) but not proved: the birth-record image and his 1982 obituary have not been viewed.'],
    facts=[
        {'label': 'Born', 'value': '4 November 1902 · Michigan (birth index) or New York (Ohio death index) — conflict kept', 'confidence': 'medium'},
        {'label': 'Died', 'value': '28 July 1982 · Toledo, Lucas Co., Ohio', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Probably Henry B. Nunnold and Mary Catherine Marshall (Michigan birth index parents masked; 1920 census row beside Henry’s; Army dates match Austin’s)', 'confidence': 'medium'},
        {'label': 'Military', 'value': 'U.S. Army 22 September 1920 – 21 September 1921 (same dates as Austin G. Nunnold)', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Thelma K. Sheldon · 19 October 1953', 'confidence': 'medium'}
    ],
    sources=['X195', 'X196'], tags=['boyer', 'nunnold', 'toledo'], notes='Probable son of Henry B. Nunnold and Mary Catherine Marshall (confidence lead / medium-high). Parents masked on Michigan birth index; 1920 census Toledo Ward 12 adjacent; Ohio death index birthplace New York conflicts with Michigan birth index; no birth-record image or 1982 Blade obituary read.')

# --- Paul Joseph Boyer (I006) ---
_pb = _P('I006')
_pb['story'] = list(_pb.get('story', [])) + [
    'His full name was Paul Joseph Boyer: a World War II draft-card index row gives “Paul Joseph Boyer,” born at Greencastle, Indiana, living in Toledo (record image not viewed). A Social Security NUMIDENT death-claim extract (no parents named) records his birth on 2 May 1910 and death in September 1971, with the claim filed at the Toledo, Ohio, district office on 18 October 1971. The Lucas County Blade obituary index gives his residence at death as 2266 Scottwood Avenue, Toledo; his occupation and obituary text have not yet been found. In the 1950 census index a “Paul Boyer Jr” appears immediately beside “Mary C. Boyer” in Toledo, probably the same household with “Jr” an index artifact (unverified). His Social Security number is omitted from this archive.'
]
_pb['notes'] = 'Full name Paul Joseph Boyer (WWII draft-card index); m. Mary Catherine Nunnold 7 October 1939, Lucas Co., Ohio; residence at death 2266 Scottwood Ave., Toledo (Blade Obituary Index); occupation and 1971 obituary still not obtained (Blade archive paywalled/library-only). NUMIDENT claim record names no parents. SSN intentionally omitted from the public archive. 1950 census index: “Paul Boyer Jr” beside “Mary C. Boyer” (probably same household; unverified).'
_pb['altNames'] = ['Paul Joseph Boyer']
_set_fact(_pb, 'Full name', 'Paul Joseph Boyer (WWII draft-card index; otherwise Paul J. Boyer)', 'medium-high')
_set_fact(_pb, 'Address at death', '2266 Scottwood Avenue, Toledo, Ohio (Lucas County Blade Obituary Index, 1971)', 'medium-high')
_set_fact(_pb, 'Death record', 'Social Security NUMIDENT death claim filed 18 October 1971, Toledo OH district office (no parents named; SSN omitted)', 'medium-high')
_set_fact(_pb, 'Occupation', 'Not yet documented', 'open')
_add_sources(_pb, 'X195', 'X196')
_set_fact(_pb, 'Places', 'b. 2 May 1910, Greencastle, Putnam Co., Indiana; d. 16 September 1971, Toledo, Lucas Co., Ohio; bur. Calvary Cemetery, Toledo (Sec 47, Lot 217, Grave 1)', 'high')

# --- Charles Boyer (1831–1887) and Charles Abner ---
_cb = _P('I012')
_cb.update({
    'birth': {'date': '1831-10-30', 'display': '30 October 1831', 'place': 'Vincennes, Knox County, Indiana (christened 22 April 1832)'},
    'death': {'date': '1887-09-15', 'display': '15 September 1887', 'place': 'Vincennes, Knox County, Indiana'},
    'deathPlace': 'Vincennes, Knox County, Indiana (buried Mount Calvary Cemetery)',
    'summary': 'Born at Vincennes on 30 October 1831, son (probably) of Gabriel Boyer and Archange Metay; married the widow Frances Louise Robineau in 1872 and had one son, Charles Abner Boyer; served in Company C, 143rd Indiana Infantry (enlisted 28 January 1865, discharged 17 October 1865); died at Vincennes on 15 September 1887 and is buried at Mount Calvary Cemetery under a Civil War headstone.',
    'story': [
        'Charles Boyer was born at Vincennes, Knox County, Indiana, on 30 October 1831 and christened there on 22 April 1832, according to the FamilySearch tree; Find a Grave’s older biography gives 1832. He was a son of Gabriel Boyer and Archange Metay — a relationship that rests on family material and the public tree rather than on any record naming him as their child, and is therefore probable only.',
        'On 8 October 1872 he married, as her second husband, Frances Louise Robineau, the widow Rassicot, at St. Francis Xavier Church, Vincennes. Their only child was Charles Abner Boyer, born on 17 December 1873. Frances died on 17 December 1874, and on 12 October 1875 the boy was placed in St. Vincent’s Boys Orphanage at Vincennes.',
        'During the Civil War he served in Company C, 143rd Indiana Infantry: the Indiana Civil War Soldier Database Index records his enlistment at Vincennes on 28 January 1865 and discharge on 17 October 1865 (index only), and his government headstone at Mount Calvary Cemetery, Vincennes, reads “Charles Boyer / Co. C. / 143rd Ind. Inf.” — it carries no dates. The death date and place, 15 September 1887 at Vincennes, come from the memorial’s transcription of the 1975 “Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five”; no civil death record or church burial register has been viewed, and the earlier FamilySearch estimate of 1873–1880 is superseded. Two census entries for a Charles Boyer in Vincennes in 1880 and 1900 are namesakes, not this man, and are not attached (Charles Abner was in the orphanage in 1880, and his father died in 1887).'
    ],
    'notes': 'm. (2) Frances Louise Robineau 8 Oct 1872, St. Francis Xavier, Vincennes; one son Charles Abner (1873). Civil War: Co. C, 143rd Indiana Infantry, enlisted 28 Jan 1865 Vincennes, discharged 17 Oct 1865 (Indiana Civil War Soldier Database Index, index only; headstone image). Death 15 Sep 1887 at Vincennes and burial at Mount Calvary Cemetery (Find a Grave 113191874, sourced to the 1975 Catholic Cemeteries Book Five; headstone has no dates; no civil/church death record viewed). Parentage (Gabriel Boyer & Archange Metay) still probable only. 1880/1900 census Charles Boyers in Vincennes are namesakes, not attached.',
})
_cb['facts'] = [
    {'label': 'Birth', 'value': '30 October 1831 · Vincennes, Knox Co., Indiana (chr. 22 April 1832)', 'confidence': 'medium'},
    {'label': 'Death', 'value': '15 September 1887 · Vincennes, Knox Co., Indiana — Find a Grave memorial sourced to 1975 Catholic Cemeteries Book Five; no civil/church death record viewed', 'confidence': 'medium-high'},
    {'label': 'Burial', 'value': 'Mount Calvary Cemetery, Vincennes — Civil War government stone “CHARLES BOYER / CO. C. / 143RD IND. INF.” (no dates on stone); Find a Grave 113191874', 'confidence': 'high'},
    {'label': 'Civil War', 'value': 'Company C, 143rd Indiana Infantry — enlisted 28 January 1865, Vincennes; discharged 17 October 1865 (Indiana Civil War Soldier Database Index, index only)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Gabriel Boyer (1796–1841) and Archange Metay (1803–before 1851) — probable; no record names them', 'confidence': 'medium'},
    {'label': 'Married', 'value': 'Frances Louise Robineau (widow Rassicot) · 8 October 1872 · St. Francis Xavier, Vincennes', 'confidence': 'medium-high'},
    {'label': 'Son', 'value': 'Charles Abner Boyer (17 December 1873 – 26 June 1933)', 'confidence': 'high'}
]
_add_sources(_cb, 'X197', 'X198')
_cb['spouses'] = [{'id': 'I013', 'name': 'Frances Louise Robineau (Rassicot, Boyer)', 'date': '8 October 1872', 'place': 'St. Francis Xavier Church, Vincennes', 'note': 'Parents of Charles Abner Boyer', 'status': '', 'confidence': 'documented'}]

_cab = _P('I008')
_cab['story'] = list(_cab.get('story', [])) + [
    'Caution against namesakes: an 1880 census Charles Boyer of Vincennes and a 1900 census Charles Boyer of Vincennes are other men; in June 1880 Charles Abner was still at St. Vincent’s orphanage, and his father died in 1887 (X198).'
]
_cab['notes'] = _cab.get('notes', '') + ' 1880 and 1900 census entries for a Charles Boyer in Vincennes are other men, not his father (1880: Charles Abner at St. Vincent’s orphanage; father died 1887).'
_add_sources(_cab, 'X197', 'X198')

# --- Christian Marshall / Catherine Mackin / Marsal parents ---
_cm = _P('I018')
_cm.update({
    'birth': {'date': '1841-06-09', 'display': '9 June 1841', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'death': {'date': '1899-11-16', 'display': '16 November 1899', 'place': 'Waterloo, Seneca County, New York'},
    'deathPlace': 'Waterloo, Seneca County, New York (buried Saint Mary’s Cemetery)',
    'summary': 'Born at Wingen in Alsace on 9 June 1841, son of François Charles Marsal and Françoise Schantz; a cooper at Waterloo, Seneca County, New York, where he married Catherine Mackin; died at Waterloo on 16 November 1899 and is buried at Saint Mary’s Cemetery under a headstone naming both of them.',
    'story': [
        'Christian Marshall was born at Wingen in Bas-Rhin, Alsace, on 9 June 1841, the son of François Charles Marsal (Marxal/Marsal) and Françoise Schantz, according to Geneanet member trees and earlier family research; the Wingen birth act itself has not been viewed. The family surname became Marshall in America. He worked as a cooper at Waterloo, Seneca County, New York, and in 1894 the Boyd directory lists his factory on Washington Street.',
        'He married Catherine Mackin, an Irish immigrant, probably about 1865 at St Mary’s Church, Waterloo (the register has not been viewed). Their daughter Mary Catherine Marshall was born in 1873. Their headstone at Saint Mary’s Cemetery, Waterloo — photographed and read directly — says “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914,” with “MARSHALL” at the base. It settles his death date as 16 November 1899 and places his death at Waterloo, not Wingen as an earlier WikiTree summary had it. Catherine’s 1914 obituary calls her the widow of Christian Marshall, “late of this village.”',
        'His father’s origins are traced one generation further in two agreeing Geneanet member trees (derivative, medium confidence; no original Alsace act viewed): François Charles Marsal, born 16 February 1811 at Wingen, son of Louis Marsal (1769–1848) and Marie Madeleine Kochert (1773–1846); he married Françoise Schantz at Wingen on 22 September 1834 and died at Waterloo, New York, on 2 September 1887. Françoise Schantz’s parents are given as Jean-Georges Frédéric Schantz and Marguerite Dentzel.'
    ],
    'notes': 'Alsace-born cooper of Waterloo village, Seneca Co., NY; surname Marsal in Alsace, Marshall in America. Headstone at Saint Mary’s Cemetery, Waterloo reads “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847–1914” (image viewed). Death 16 Nov 1899 at Waterloo (resolves Find a Grave index “Nov 1899”; WikiTree’s Wingen death is an error). Parents François Charles Marsal (1811–1887) and Françoise Schantz; paternal grandparents Louis Marsal & Marie Madeleine Kochert; maternal grandparents Jean-Georges Frédéric Schantz & Marguerite Dentzel — two Geneanet trees, derivative, medium; original acts not viewed.',
})
_cm['facts'] = [
    {'label': 'Birth', 'value': '9 June 1841 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium-high'},
    {'label': 'Death', 'value': '16 November 1899 · Waterloo, Seneca Co., New York (headstone image; earlier “Nov 1899” resolved)', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Saint Mary’s Cemetery, Waterloo, Seneca Co., New York — headstone with Catherine Mackin (Find a Grave 256898357; image viewed)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'François Charles Marsal (1811–1887) and Françoise Schantz (b. 1810) — Geneanet derivative trees; Wingen acts not viewed', 'confidence': 'medium'},
    {'label': 'Occupation', 'value': 'Cooper at Waterloo, New York (1894 Boyd directory)', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Catherine Mackin (c. 1847 – 23 May 1914), probably c. 1865 at St Mary’s, Waterloo (register not viewed)', 'confidence': 'medium'}
]
_add_sources(_cm, 'X190', 'X191', 'X192', 'X200')

_ck = _P('I019')
_ck.update({
    'confidence': 'medium-high',
    'birth': {'date': '1847', 'display': 'c. 1847 (headstone; older memorial bio says c. 1838)', 'place': 'Ireland'},
    'death': {'date': '1914-05-23', 'display': '23 May 1914', 'place': 'Waterloo, Seneca County, New York'},
    'deathPlace': 'Waterloo, Seneca County, New York (buried Saint Mary’s Cemetery)',
    'summary': 'Irish-born wife of Christian Marshall of Waterloo, Seneca County, New York; died at Waterloo on 23 May 1914 and is buried beside him at Saint Mary’s Cemetery under a headstone giving her years as 1847–1914. Her 1914 obituary names her daughters Mrs. Henry Nunnold of Detroit and Mrs. Edgar Camp of New Haven, and five sons.',
    'story': [
        'Catherine Mackin was born in Ireland, according to the headstone and her 1914 obituary; the headstone gives her years as 1847–1914, while an older Find a Grave biography says “born circa 1838” (a conflict kept; the stone and the cemetery-section duplicate say 1847). She married Christian Marshall, a cooper of Waterloo, Seneca County, New York, probably about 1865 at St Mary’s Church (register not viewed). Her siblings listed on Find a Grave are Bridget Mackin Maher (1830–1901), Ellen Mackin Buckner (b. 1840) and John Mackin (b. 1850); her parents’ names are not recorded.',
        'She died at her home on Washington Street, Waterloo, on Saturday 23 May 1914, after a long illness, and was buried in Saint Mary’s Cemetery. The obituary clipping preserved on her Find a Grave memorial reads: “Mrs. Catherine Marshall. Waterloo, May 23.—Catherine Marshall, widow of Christian Marshall, late of this village, died Saturday morning at her home in Washington street, following a long illness. She was a native of Ireland, but had lived in Waterloo for about fifty years. She leaves two daughters, Mrs. Henry Nunnold, of Detroit, Mrs. Edgar Camp, of New Haven, Conn., and five sons, Fred G., George L., John W., Charles A. and Leo Marshall, all of Waterloo.” The newspaper’s name and page are not visible on the clipping.',
        'The headstone she shares with Christian, photographed in 2023 at Saint Mary’s Cemetery, reads “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914.” Together with the obituary and the SS-5 extracts for her daughter and son, it establishes Mary Catherine Marshall as her daughter.'
    ],
    'notes': 'Birth: headstone and duplicate Find a Grave 256898853 give 1847; older bio 174227420 says “born circa 1838” — both recorded, stone preferred. Death 23 May 1914 at Washington Street, Waterloo; buried Saint Mary’s Cemetery, Section 4 (FG 256898853). Obituary clipping (image viewed, X191) names daughters Mrs. Henry Nunnold of Detroit and Mrs. Edgar Camp of New Haven, Conn., and sons Fred G., George L., John W., Charles A. and Leo Marshall. Parents: surname Mackin only; father’s given name and mother’s name not recorded. Siblings per Find a Grave: Bridget Mackin Maher (1830–1901), Ellen Mackin Buckner (b. 1840), John Mackin (b. 1850).'
})
_ck['facts'] = [
    {'label': 'Birth', 'value': 'c. 1847 · Ireland (headstone “1847–1914”; older memorial bio “born circa 1838” unsupported by the stone — conflict kept)', 'confidence': 'medium'},
    {'label': 'Death', 'value': '23 May 1914 · Waterloo, Seneca Co., New York', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Saint Mary’s Cemetery, Waterloo, Section 4 — shared headstone with Christian Marshall (Find a Grave 256898357 / 256898853)', 'confidence': 'high'},
    {'label': 'Children', 'value': 'Daughters Mrs. Henry Nunnold (Mary Catherine) of Detroit and Mrs. Edgar Camp of New Haven, Conn.; sons Fred G., George L., John W., Charles A. and Leo Marshall, all of Waterloo (1914 obituary)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Unknown — father surnamed Mackin only; mother’s name not recorded', 'confidence': 'open'},
    {'label': 'Siblings', 'value': 'Bridget Mackin Maher (1830–1901), Ellen Mackin Buckner (b. 1840), John Mackin (b. 1850) (Find a Grave)', 'confidence': 'medium'}
]
_add_sources(_ck, 'X190', 'X191', 'X192')

_fm = _P('I027')
_fm.update({
    'confidence': 'medium',
    'birth': {'date': '1811-02-16', 'display': '16 February 1811', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'death': {'date': '1887-09-02', 'display': '2 September 1887', 'place': 'Waterloo, Seneca County, New York'},
    'birthPlace': 'Wingen, Bas-Rhin, Alsace', 'deathPlace': 'Waterloo, Seneca County, New York',
    'father': 'I_MarsalLouis', 'mother': 'I_MarsalMarieMadeleineKochert',
    'summary': 'Born at Wingen, Bas-Rhin, on 16 February 1811, son of Louis Marsal and Marie Madeleine Kochert; laboureur/cultivateur; married Françoise Schantz at Wingen on 22 September 1834; emigrated to Waterloo, Seneca County, New York, where he died on 2 September 1887. Father of Christian Marshall (Marsal) (1841–1899).',
    'story': ['François Charles Marsal was born at Wingen, Bas-Rhin, on 16 February 1811 (Acte No. 4, recorded at 21:00; witnesses Léonard Walther and Sébastien Kochert), a laboureur/cultivateur, son of Louis Marsal (1769–1848) and Marie Madeleine Kochert (1773–1846). He married Françoise Schantz at Wingen on 22 September 1834 (Acte No. 9). He emigrated to Waterloo, Seneca County, New York, where he died on 2 September 1887 — the same village where his son Christian Marshall died in 1899. These details come from two agreeing Geneanet member trees citing the Wingen registers; the original acts have not been viewed, and the archive link on one tree resolves to the wrong commune (Kriegsheim), so confidence is medium (derivative).'],
    'notes': 'Geneanet trees “kiefer” and “dott”: b. 16 Feb 1811 Wingen (acte 4), d. 2 Sep 1887 Waterloo, Seneca Co., NY (NOT Wingen); parents Louis Marsal (1769–1848) & Marie Madeleine Kochert (1773–1846); grandparents Jean Marsal (c.1730–1772) & Marie Françoise Eyband (1740–1773), François Charles Kochert (1726–1818/19) & Marie Madeleine Koehler (1728–1807/19); m. 22 Sep 1834 Wingen (acte 9) Françoise Schantz. Derivative only; no Alsace act image verified.',
})
_fm['facts'] = [
    {'label': 'Born', 'value': '16 February 1811 · Wingen, Bas-Rhin, Alsace (Acte No. 4 per Geneanet trees)', 'confidence': 'medium'},
    {'label': 'Died', 'value': '2 September 1887 · Waterloo, Seneca Co., New York (Geneanet trees; not Wingen)', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Louis Marsal (1769–1848) and Marie Madeleine Kochert (1773–1846) — Geneanet trees, derivative', 'confidence': 'medium'},
    {'label': 'Grandparents', 'value': 'Jean Marsal (c.1730–1772) & Marie Françoise Eyband (1740–1773); François Charles Kochert (1726–1818/19) & Marie Madeleine Koehler (1728–1807/19)', 'confidence': 'low'},
    {'label': 'Occupation', 'value': 'Laboureur / cultivateur', 'confidence': 'medium'},
    {'label': 'Married', 'value': 'Françoise Schantz · 22 September 1834 · Wingen (Acte No. 9)', 'confidence': 'medium'},
    {'label': 'Child', 'value': 'Christian Marshall / Marsal (1841–1899)', 'confidence': 'medium'}
]
_add_sources(_fm, 'X200', 'X190')
_fs = _P('I028')
_fs.update({
    'birth': {'date': '1810-01-28', 'display': '28 January 1810', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'birthPlace': 'Wingen, Bas-Rhin, Alsace', 'deathPlace': 'Wingen, Bas-Rhin, Alsace',
    'father': 'I032', 'mother': 'I033',
    'summary': 'Born at Wingen on 28 January 1810, daughter of Jean-Georges Frédéric Schantz (1771–1834) and Marguerite Dentzel (1780–1853); married François Charles Marsal at Wingen on 22 September 1834; mother of Christian Marshall.',
    'story': ['Françoise Schantz was born at Wingen, Bas-Rhin, on 28 January 1810, daughter of Jean-Georges Frédéric Schantz (1771–1834) and Marguerite Dentzel (1780–1853). She married François Charles Marsal at Wingen on 22 September 1834 (Acte No. 9) and was the mother of Christian Marshall (Marsal) (1841–1899), who emigrated to Waterloo, New York. The details come from two agreeing Geneanet member trees citing the Wingen registers (derivative, medium); no original act was viewed.'],
    'notes': 'Geneanet tree “dott”: b. 28 Jan 1810 Wingen; parents Jean-Georges Frédéric Schantz (1771–1834) & Marguerite Dentzel (1780–1853); paternal grandparents Léonard Schantz (d. before 1803) & Marguerite Breuner; maternal grandparents Christian Dentzel (b. 1748) & Françoise Éléonore Helbling (1749–before 1816), married 1775. m. François Charles Marsal 22 Sep 1834, Wingen. Derivative only.'
})
_fs['facts'] = [
    {'label': 'Born', 'value': '28 January 1810 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Jean-Georges Frédéric Schantz (1771–1834) and Marguerite Dentzel (1780–1853)', 'confidence': 'medium'},
    {'label': 'Grandparents', 'value': 'Léonard Schantz (d. before 1803) & Marguerite Breuner; Christian Dentzel (b. 1748) & Françoise Éléonore Helbling (1749–before 1816)', 'confidence': 'low'},
    {'label': 'Married', 'value': 'François Charles Marsal · 22 September 1834 · Wingen', 'confidence': 'medium'},
    {'label': 'Places', 'value': 'Wingen, Bas-Rhin, Alsace, France', 'confidence': 'medium'}
]
_add_sources(_fs, 'X200')
_fs['spouses'] = [{'id': 'I027', 'name': 'François Charles Marsal', 'date': '22 September 1834', 'place': 'Wingen, Bas-Rhin, Alsace', 'note': 'Parents of Christian Marshall (Marsal); Acte No. 9, 22 September 1834, per Geneanet trees', 'status': '', 'confidence': 'medium'}]
_fm['spouses'] = [{'id': 'I028', 'name': 'Françoise Schantz', 'date': '22 September 1834', 'place': 'Wingen, Bas-Rhin, Alsace', 'note': 'Parents of Christian Marshall (Marsal); Acte No. 9, 22 September 1834, per Geneanet trees', 'status': '', 'confidence': 'medium'}]

_s1 = _P('I032')
_s1.update({
    'birth': {'date': '1771', 'display': '1771', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'death': {'date': '1834', 'display': '1834', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'birthPlace': 'Wingen, Bas-Rhin, Alsace', 'deathPlace': 'Wingen, Bas-Rhin, Alsace',
    'father': 'I_SchantzLeonard', 'mother': 'I_SchantzMargueriteBreuner',
    'confidence': 'medium',
    'summary': 'Jean-Georges Frédéric Schantz (1771–1834) of Wingen, husband of Marguerite Dentzel (1780–1853) and father of Françoise Schantz (b. 1810); son of Léonard Schantz and Marguerite Breuner (Geneanet tree, derivative).',
    'story': ['Jean-Georges Frédéric Schantz (1771–1834) of Wingen, Bas-Rhin, married Marguerite Dentzel (1780–1853) and was the father of Françoise Schantz (b. 28 January 1810). His parents are given as Léonard Schantz (d. before 1803) and Marguerite Breuner in the Geneanet tree of Didier Ott (derivative, medium; original acts not viewed).'],
    'notes': 'Geneanet “dott”: b. 1771, d. 1834; parents Léonard Schantz (d. before 1803) & Marguerite Breuner; m. Marguerite Dentzel 20 Jun 1803 (older ott.fr Dentzel tree). Derivative only.'
})
_s1['facts'] = [
    {'label': 'Born', 'value': '1771 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
    {'label': 'Died', 'value': '1834 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Léonard Schantz (d. before 1803) and Marguerite Breuner', 'confidence': 'low'},
    {'label': 'Wife', 'value': 'Marguerite Dentzel (1780–1853)', 'confidence': 'medium'},
    {'label': 'Child', 'value': 'Françoise Schantz (1810–?)', 'confidence': 'medium'}
]
_add_sources(_s1, 'X200')
_s2 = _P('I033')
_s2['facts'] = [
    {'label': 'Born', 'value': '1780 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
    {'label': 'Died', 'value': '1853 · Wingen, Bas-Rhin, Alsace', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Christian Dentzel (b. 1748) and Françoise Éléonore Helbling (1749–before 1816, m. 1775)', 'confidence': 'low'},
    {'label': 'Husband', 'value': 'Jean-Georges Frédéric Schantz (1771–1834)', 'confidence': 'medium'},
    {'label': 'Places', 'value': 'Wingen, Bas-Rhin, Alsace, France', 'confidence': 'medium'}
]
_add_sources(_s2, 'X200')
_dz = _P('I038')
_dz.update({
    'birth': {'date': '1748', 'display': '1748', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'birthPlace': 'Wingen, Bas-Rhin, Alsace',
    'notes': 'Father of Marguerite Dentzel; Geneanet “dott” tree: b. 1748; married Françoise Éléonore Helbling in 1775. Derivative only.'
})
_add_sources(_dz, 'X200')
_hl = _P('I039')
_hl.update({
    'birth': {'date': '1749', 'display': '1749', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'death': {'date': 'before 1816', 'display': 'before 1816', 'place': 'Wingen, Bas-Rhin, Alsace'},
    'birthPlace': 'Wingen, Bas-Rhin, Alsace', 'deathPlace': 'Wingen, Bas-Rhin, Alsace',
    'notes': 'Mother of Marguerite Dentzel; Geneanet “dott” tree: 1749–before 1816, married Christian Dentzel in 1775. Derivative only.'
})
_add_sources(_hl, 'X200')

# ===========================================================================
# 4. Deep ancestry — Fichier Origine (X199) updates & new ancestors
# ===========================================================================

# --- New ancestors: Tessier, You, Paulo ---
add_person('I_ArthurTessier', name='Arthur Tessier', displayName='Arthur Tessier', given='Arthur', surname='Tessier', sex='M', living=False, generation=14, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'Breil (Notre-Dame), Anjou (now Maine-et-Loire)'}, death={'date': '', 'display': '', 'place': ''},
    birthPlace='Breil (Notre-Dame), Anjou (now Maine-et-Loire)', deathPlace='',
    summary='Carpenter (charpentier) of Breil (Notre-Dame), Anjou, father of Urbain Tessier dit Lavigne (baptized 10 February 1626), per Fichier Origine fiche 243904 (transcription; original act not viewed).',
    story=['Arthur Tessier, a carpenter (charpentier), and Jeanne Mesme are named as the parents of Urbain Tessier dit Lavigne (baptized 10 February 1626 at Breil, Notre-Dame, Anjou) in Fichier Origine fiche 243904, compiled from the original parish act and citing DGFQ p. 1066. The fiche was read directly; the original act image was not viewed.'],
    facts=[{'label': 'Occupation', 'value': 'Charpentier (carpenter)', 'confidence': 'medium-high'},
           {'label': 'Child', 'value': 'Urbain Tessier dit Lavigne (bap. 10 February 1626 Breil – 21 March 1689 Montréal)', 'confidence': 'medium-high'},
           {'label': 'Source', 'value': 'Fichier Origine fiche 243904 (transcription)', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'tessier', 'anjou'], notes='Fichier Origine 243904; original act not viewed; no dates found.')
add_person('I_JeanneMesme', name='Jeanne Mesme', displayName='Jeanne Mesme', given='Jeanne', surname='Mesme', sex='F', living=False, generation=14, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'Anjou'}, death={'date': '1648-03-13', 'display': 'buried 13 March 1648', 'place': 'Château-la-Vallière, Anjou'},
    deathPlace='Château-la-Vallière, Anjou',
    summary='Wife of Arthur Tessier and mother of Urbain Tessier dit Lavigne; buried at Château-la-Vallière on 13 March 1648, per Fichier Origine fiche 243904.',
    story=['Jeanne Mesme, wife of the carpenter Arthur Tessier and mother of Urbain Tessier dit Lavigne, was buried at Château-la-Vallière on 13 March 1648 according to Fichier Origine fiche 243904 (transcription; original act not viewed).'],
    facts=[{'label': 'Died', 'value': 'buried 13 March 1648 · Château-la-Vallière, Anjou', 'confidence': 'medium-high'},
           {'label': 'Husband', 'value': 'Arthur Tessier', 'confidence': 'medium-high'},
           {'label': 'Child', 'value': 'Urbain Tessier dit Lavigne', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'mesme', 'anjou'], notes='Fichier Origine 243904; original act not viewed.')
# link Tessier parents
_t = _P('I099')
_t.update({
    'confidence': 'medium-high',
    'father': 'I_ArthurTessier', 'mother': 'I_JeanneMesme',
    'birth': {'date': '1626-02-10', 'display': '10 February 1626', 'place': 'Breil (Notre-Dame), Anjou (now Maine-et-Loire), France'},
    'death': {'date': '1689-03-21', 'display': '21 March 1689', 'place': 'Montréal, Canada'},
    'birthPlace': 'Breil (Notre-Dame), Anjou (now Maine-et-Loire), France', 'deathPlace': 'Montréal, Canada',
    'summary': 'Born at Breil (Notre-Dame), Anjou, baptized 10 February 1626, son of Arthur Tessier and Jeanne Mesme; a sawyer (scieur de long), arrived in New France in 1648 and married Marie Archambault at Québec on 28 September 1648; died at Montréal on 21 March 1689. Father of Agnès Tessier dite Lavigne.',
    'story': ['Urbain Tessier dit Lavigne was baptized on 10 February 1626 at Breil (Notre-Dame), in what is now Maine-et-Loire (Anjou), the son of Arthur Tessier, a carpenter, and Jeanne Mesme (buried at Château-la-Vallière on 13 March 1648). A sawyer (scieur de long), he arrived in New France in 1648 and married Marie Archambault at Notre-Dame de Québec on 28 September 1648. He died at Montréal on 21 March 1689. These details are verified against Fichier Origine fiche 243904 (a research compilation citing DGFQ p. 1066); the original parish act image was not viewed. He was the father of Agnès Tessier dite Lavigne, who married Guillaume Richard dit Lafleur.'],
    'notes': 'Verified against Fichier Origine fiche 243904 (transcription; original act not viewed): bap. 10 Feb 1626 Breil (Notre-Dame), 49044 Maine-et-Loire; d. Montréal 21 Mar 1689; scieur de long; arrived 1648; m. Marie Archambault 28 Sep 1648 Québec (ND); parents Arthur Tessier (charpentier) and Jeanne Mesme (buried Château-la-Vallière 13 Mar 1648).',
})
_t['facts'] = [
    {'label': 'Born', 'value': 'baptized 10 February 1626 · Breil (Notre-Dame), Anjou (now Maine-et-Loire), France', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '21 March 1689 · Montréal, Canada', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Arthur Tessier (charpentier) and Jeanne Mesme — Fichier Origine 243904', 'confidence': 'medium-high'},
    {'label': 'Occupation', 'value': 'Scieur de long (sawyer)', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Marie Archambault · 28 September 1648 · Notre-Dame de Québec', 'confidence': 'medium-high'}
]
_add_sources(_t, 'X199')

add_person('I_PierreYouPere', name='Pierre You', displayName='Pierre You (père)', given='Pierre', surname='You', sex='M', living=False, generation=13, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'Saint-Denis-la-Chevasse, Vendée, France'}, death={'date': '1675-07-29', 'display': 'buried 29 July 1675, aged 62', 'place': 'La Rochelle (Saint-Sauveur), France'},
    birthPlace='Saint-Denis-la-Chevasse, Vendée, France', deathPlace='La Rochelle (Saint-Sauveur), France',
    summary='Maçon and tailleur de pierre, native of Saint-Denis-la-Chevasse (Vendée); buried aged 62 at La Rochelle (Saint-Sauveur) on 29 July 1675; married Renée Turcot at La Rochelle (Sainte-Marguerite) on 15 January 1647; father of Pierre You de La Découverte.',
    story=['Pierre You, a stonecutter and mason (maçon et tailleur de pierre) native of Saint-Denis-la-Chevasse in the Vendée, married Renée Turcot at La Rochelle (Sainte-Marguerite) on 15 January 1647 (contract 11 November 1646). He was buried aged 62 at La Rochelle (Saint-Sauveur) on 29 July 1675. He was the father of Pierre You de La Découverte, the fur trader and associate of La Salle. Details verified against Fichier Origine fiche 350142 (transcription; original act not viewed).'],
    facts=[{'label': 'Born', 'value': 'Saint-Denis-la-Chevasse, Vendée, France', 'confidence': 'medium-high'},
           {'label': 'Died', 'value': 'buried 29 July 1675, aged 62 · La Rochelle (Saint-Sauveur)', 'confidence': 'medium-high'},
           {'label': 'Occupation', 'value': 'Maçon et tailleur de pierre', 'confidence': 'medium-high'},
           {'label': 'Parents', 'value': 'André You (laboureur) and Suzanne Bonnin', 'confidence': 'medium-high'},
           {'label': 'Married', 'value': 'Renée Turcot · 15 January 1647 · La Rochelle (Sainte-Marguerite)', 'confidence': 'medium-high'},
           {'label': 'Child', 'value': 'Pierre You de La Découverte (c. 1655 – 1718)', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'you', 'vendee'], notes='Fichier Origine 350142; original act not viewed.')
add_person('I_ReneeTurcot', name='Renée Turcot', displayName='Renée Turcot', given='Renée', surname='Turcot', sex='F', living=False, generation=13, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'La Rochelle, France'}, death={'date': '', 'display': '', 'place': ''},
    birthPlace='La Rochelle, France', deathPlace='',
    summary='Daughter of Vincent Turcot (maître filassier) and Renée Robert; married Pierre You at La Rochelle (Sainte-Marguerite) on 15 January 1647; mother of Pierre You de La Découverte.',
    story=['Renée Turcot, daughter of Vincent Turcot (maître filassier, buried in 1643) and Renée Robert, married Pierre You at La Rochelle (Sainte-Marguerite) on 15 January 1647 (contract 11 November 1646). She was the mother of Pierre You de La Découverte. Details verified against Fichier Origine fiche 350142 (transcription; original act not viewed).'],
    facts=[{'label': 'Parents', 'value': 'Vincent Turcot (maître filassier, buried 1643) and Renée Robert', 'confidence': 'medium-high'},
           {'label': 'Husband', 'value': 'Pierre You (père)', 'confidence': 'medium-high'},
           {'label': 'Child', 'value': 'Pierre You de La Découverte', 'confidence': 'medium-high'},
           {'label': 'Places', 'value': 'La Rochelle, France', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'turcot', 'larochelle'], notes='Fichier Origine 350142; original act not viewed.')
add_person('I_AndreYou', name='André You', displayName='André You', given='André', surname='You', sex='M', living=False, generation=14, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'Saint-Denis-la-Chevasse, Vendée'}, death={'date': '', 'display': '', 'place': ''},
    birthPlace='Saint-Denis-la-Chevasse, Vendée', deathPlace='',
    summary='Laboureur of Saint-Denis-la-Chevasse, father of Pierre You (père), per Fichier Origine fiche 350142.',
    story=['André You, a laboureur of Saint-Denis-la-Chevasse in the Vendée, and Suzanne Bonnin are named as the parents of Pierre You (père) in Fichier Origine fiche 350142 (transcription; original act not viewed).'],
    facts=[{'label': 'Occupation', 'value': 'Laboureur', 'confidence': 'medium-high'},
           {'label': 'Wife', 'value': 'Suzanne Bonnin', 'confidence': 'medium-high'},
           {'label': 'Child', 'value': 'Pierre You (père)', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'you'], notes='Fichier Origine 350142; original act not viewed.')
add_person('I_SuzanneBonnin', name='Suzanne Bonnin', displayName='Suzanne Bonnin', given='Suzanne', surname='Bonnin', sex='F', living=False, generation=14, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'Vendée'}, death={'date': '', 'display': '', 'place': ''},
    birthPlace='Vendée', deathPlace='',
    summary='Wife of André You and mother of Pierre You (père), per Fichier Origine fiche 350142.',
    story=['Suzanne Bonnin, wife of André You and mother of Pierre You (père), is named in Fichier Origine fiche 350142 (transcription; original act not viewed).'],
    facts=[{'label': 'Husband', 'value': 'André You', 'confidence': 'medium-high'}, {'label': 'Child', 'value': 'Pierre You (père)', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'bonnin'], notes='Fichier Origine 350142; original act not viewed.')
add_person('I_VincentTurcot', name='Vincent Turcot', displayName='Vincent Turcot', given='Vincent', surname='Turcot', sex='M', living=False, generation=14, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': ''}, death={'date': '1643', 'display': 'buried 1643', 'place': ''},
    summary='Maître filassier, buried in 1643, father of Renée Turcot, per Fichier Origine fiche 350142.',
    story=['Vincent Turcot, a maître filassier buried in 1643, and Renée Robert are named as the parents of Renée Turcot in Fichier Origine fiche 350142 (transcription; original act not viewed).'],
    facts=[{'label': 'Died', 'value': 'buried 1643', 'confidence': 'medium-high'},
           {'label': 'Occupation', 'value': 'Maître filassier', 'confidence': 'medium-high'},
           {'label': 'Wife', 'value': 'Renée Robert', 'confidence': 'medium-high'},
           {'label': 'Child', 'value': 'Renée Turcot', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'turcot'], notes='Fichier Origine 350142; original act not viewed.')
add_person('I_ReneeRobert', name='Renée Robert', displayName='Renée Robert', given='Renée', surname='Robert', sex='F', living=False, generation=14, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': ''}, death={'date': '', 'display': '', 'place': ''},
    summary='Wife of Vincent Turcot and mother of Renée Turcot, per Fichier Origine fiche 350142.',
    story=['Renée Robert, wife of Vincent Turcot and mother of Renée Turcot, is named in Fichier Origine fiche 350142 (transcription; original act not viewed).'],
    facts=[{'label': 'Husband', 'value': 'Vincent Turcot', 'confidence': 'medium-high'}, {'label': 'Child', 'value': 'Renée Turcot', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'robert'], notes='Fichier Origine 350142; original act not viewed.')
# link You parents
_you = _P('I076')
_you.update({
    'confidence': 'medium-high',
    'father': 'I_PierreYouPere', 'mother': 'I_ReneeTurcot',
    'birth': {'date': 'c. 1655', 'display': 'c. 1655', 'place': 'La Rochelle (Saint-Sauveur), France'},
    'death': {'date': '1718-08-28', 'display': '28 August 1718', 'place': 'Montréal (Notre-Dame), Canada'},
    'birthPlace': 'La Rochelle (Saint-Sauveur), France', 'deathPlace': 'Montréal (Notre-Dame), Canada',
    'summary': 'Born about 1655 at La Rochelle (Saint-Sauveur), son of Pierre You (maçon) and Renée Turcot; a sergeant of the Québec garrison, arrived in New France in 1677, associate of La Salle on the 1682 Mississippi expedition, partner of Élisabeth, a Miami/Wea woman, later married Madeleine Just at Montréal in 1697; died at Montréal on 28 August 1718.',
    'story': ['Pierre You de La Découverte was born about 1655 at La Rochelle (Saint-Sauveur), the son of Pierre You, a maçon and tailleur de pierre from Saint-Denis-la-Chevasse in the Vendée, and Renée Turcot. His father’s parents were André You (laboureur) and Suzanne Bonnin; his mother’s, Vincent Turcot (maître filassier, buried 1643) and Renée Robert. A sergeant of the Québec garrison, he arrived in New France in 1677, was an associate of La Salle on the 1682 Mississippi expedition, and was the partner of Élisabeth, a Miami/Wea woman, by whom he had Marie-Anne You; he later married Madeleine Just at Montréal on 19 April 1697. Fichier Origine fiche 350142 (verified transcription; original act not viewed) places his death at Montréal (Notre-Dame) on 28 August 1718, not at La Rochelle as an earlier WikiTree-derived note said — the conflict is kept.'],
    'notes': 'Verified against Fichier Origine fiche 350142 (transcription; original act not viewed): b. c.1655 La Rochelle (St-Sauveur); d. Montréal (ND) 28 Aug 1718 (earlier dossier/WikiTree said La Rochelle — conflict kept); sergeant of the Québec garrison, arrived 1677; father Pierre You (maçon et tailleur de pierre, native of St-Denis-la-Chevasse, Vendée, buried aged 62 on 29 Jul 1675 La Rochelle St-Sauveur) & mother Renée Turcot (m. 15 Jan 1647 La Rochelle Ste-Marguerite, contract 11 Nov 1646); paternal grandparents André You (laboureur) & Suzanne Bonnin; maternal grandparents Vincent Turcot (maître filassier, buried 1643) & Renée Robert. Partner of Élisabeth (Miami/Wea); m. Marie-Madeleine Just 19 Apr 1697 Montréal (ND).'
})
_you['facts'] = [
    {'label': 'Birth', 'value': 'c. 1655 · La Rochelle (Saint-Sauveur), France', 'confidence': 'medium-high'},
    {'label': 'Death', 'value': '28 August 1718 · Montréal (Notre-Dame), Canada (Fichier Origine; earlier WikiTree said La Rochelle — conflict kept)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Pierre You (maçon et tailleur de pierre) and Renée Turcot', 'confidence': 'medium-high'},
    {'label': 'Grandparents', 'value': 'André You & Suzanne Bonnin; Vincent Turcot & Renée Robert', 'confidence': 'medium-high'},
    {'label': 'Occupation', 'value': 'Sergeant of the Québec garrison; fur trader; associate of La Salle (1682)', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Madeleine Just · 19 April 1697 · Montréal (Notre-Dame)', 'confidence': 'medium-high'},
    {'label': 'Places', 'value': 'b. La Rochelle (Saint-Sauveur); d. Montréal (Notre-Dame)', 'confidence': 'medium-high'}
]
_add_sources(_you, 'X199')

# parent and spouse links for the new You / Turcot / Poleau ancestors
_people = people
_people['I_PierreYouPere']['father'] = 'I_AndreYou'
_people['I_PierreYouPere']['mother'] = 'I_SuzanneBonnin'
_people['I_ReneeTurcot']['father'] = 'I_VincentTurcot'
_people['I_ReneeTurcot']['mother'] = 'I_ReneeRobert'
_people['I_PierreYouPere']['spouses'] = [{'id': 'I_ReneeTurcot', 'name': 'Renée Turcot', 'date': '15 January 1647', 'place': 'La Rochelle (Sainte-Marguerite)', 'note': 'Contract 11 November 1646; Fichier Origine 350142', 'status': '', 'confidence': 'medium-high'}]
_people['I_ReneeTurcot']['spouses'] = [{'id': 'I_PierreYouPere', 'name': 'Pierre You (père)', 'date': '15 January 1647', 'place': 'La Rochelle (Sainte-Marguerite)', 'note': 'Contract 11 November 1646; Fichier Origine 350142', 'status': '', 'confidence': 'medium-high'}]
_people['I_AndreYou']['spouses'] = [{'id': 'I_SuzanneBonnin', 'name': 'Suzanne Bonnin', 'date': '', 'place': '', 'note': 'Parents of Pierre You (père); Fichier Origine 350142', 'status': '', 'confidence': 'medium-high'}]
_people['I_SuzanneBonnin']['spouses'] = [{'id': 'I_AndreYou', 'name': 'André You', 'date': '', 'place': '', 'note': 'Parents of Pierre You (père); Fichier Origine 350142', 'status': '', 'confidence': 'medium-high'}]
_people['I_VincentTurcot']['spouses'] = [{'id': 'I_ReneeRobert', 'name': 'Renée Robert', 'date': '', 'place': '', 'note': 'Parents of Renée Turcot; Fichier Origine 350142', 'status': '', 'confidence': 'medium-high'}]
_people['I_ReneeRobert']['spouses'] = [{'id': 'I_VincentTurcot', 'name': 'Vincent Turcot', 'date': '', 'place': '', 'note': 'Parents of Renée Turcot; Fichier Origine 350142', 'status': '', 'confidence': 'medium-high'}]

add_person('I_PierrePoleau', name='Pierre Poleau', displayName='Pierre Poleau', given='Pierre', surname='Poleau', sex='M', living=False, generation=13, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'La Rochelle, France'}, death={'date': '', 'display': '', 'place': ''},
    birthPlace='La Rochelle, France', deathPlace='',
    summary='Father of Catherine Paulo (Paulo/Poleau, b. c. 1645 La Rochelle) and of Françoise (b. 23 June 1644), with Renée Courtetelle, per Fichier Origine fiche 22026.',
    story=['Pierre Poleau and Renée Courtetelle of La Rochelle are named as the parents of Catherine Paulo (Catherine Poleau/Polo), fille du roi and wife of Étienne Campeau, in Fichier Origine fiche 22026 (transcription; original act not viewed). A sister, Françoise, was baptized on 23 June 1644 at La Rochelle (Sainte-Marguerite); Catherine was born about 1645.'],
    facts=[{'label': 'Wife', 'value': 'Renée Courtetelle', 'confidence': 'medium-high'},
           {'label': 'Children', 'value': 'Françoise (b. 23 June 1644 La Rochelle, Ste-Marguerite) and Catherine (b. c. 1645)', 'confidence': 'medium-high'},
           {'label': 'Places', 'value': 'La Rochelle, France', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'poleau', 'larochelle'], notes='Fichier Origine 22026; original act not viewed.')
add_person('I_ReneeCourtetelle', name='Renée Courtetelle', displayName='Renée Courtetelle', given='Renée', surname='Courtetelle', sex='F', living=False, generation=13, line='boyer', confidence='medium-high',
    birth={'date': '', 'display': 'Unknown', 'place': 'La Rochelle, France'}, death={'date': '', 'display': '', 'place': ''},
    birthPlace='La Rochelle, France', deathPlace='',
    summary='Wife of Pierre Poleau and mother of Catherine Paulo, per Fichier Origine fiche 22026.',
    story=['Renée Courtetelle, wife of Pierre Poleau and mother of Catherine Paulo, is named in Fichier Origine fiche 22026 (transcription; original act not viewed).'],
    facts=[{'label': 'Husband', 'value': 'Pierre Poleau', 'confidence': 'medium-high'}, {'label': 'Child', 'value': 'Catherine Paulo (b. c. 1645)', 'confidence': 'medium-high'}],
    sources=['X199'], tags=['boyer', 'courtetelle'], notes='Fichier Origine 22026; original act not viewed.')
_people['I_PierrePoleau']['spouses'] = [{'id': 'I_ReneeCourtetelle', 'name': 'Renée Courtetelle', 'date': '', 'place': '', 'note': 'Parents of Catherine Paulo; Fichier Origine 22026', 'status': '', 'confidence': 'medium-high'}]
_people['I_ReneeCourtetelle']['spouses'] = [{'id': 'I_PierrePoleau', 'name': 'Pierre Poleau', 'date': '', 'place': '', 'note': 'Parents of Catherine Paulo; Fichier Origine 22026', 'status': '', 'confidence': 'medium-high'}]
_cp = _P('I087')
_cp.update({    'confidence': 'medium-high',
    'father': 'I_PierrePoleau', 'mother': 'I_ReneeCourtetelle',
    'birth': {'date': 'c. 1645', 'display': 'c. 1645', 'place': 'La Rochelle, France'},
    'death': {'date': '1721-04-16', 'display': '16 April 1721', 'place': 'Montréal (Notre-Dame), Canada'},
    'birthPlace': 'La Rochelle, France', 'deathPlace': 'Montréal (Notre-Dame), Canada',
    'summary': 'Born about 1645 at La Rochelle, daughter of Pierre Poleau and Renée Courtetelle; a fille du roi, arrived in New France in 1663 and married Étienne Campeau at Montréal on 26 November 1663; died at Montréal on 16 April 1721.',
    'story': ['Catherine Paulo — Catherine Poleau, Paulo or Polo — was born about 1645 at La Rochelle, the daughter of Pierre Poleau and Renée Courtetelle and sister of Françoise (baptized 23 June 1644 at La Rochelle, Sainte-Marguerite). A fille du roi, she arrived in New France in 1663 and married Étienne Campeau at Montréal (Notre-Dame) on 26 November 1663, the marriage contract dated 13 November 1663 before notary Bénigne Basset. She died at Montréal on 16 April 1721. Details are verified against Fichier Origine fiche 22026 (transcription; original act not viewed). She was the mother of Jacques Campeau.'],
    'notes': 'Verified against Fichier Origine fiche 22026 (transcription; original register not viewed): b. c.1645 La Rochelle; d. Montréal (ND) 16 Apr 1721; fille du roi, arrived 1663; m. Étienne Campeau 26 Nov 1663 Montréal (ND), contract 13 Nov 1663 notary Bénigne Basset; parents Pierre Poleau & Renée Courtetelle; sister Françoise b. 23 Jun 1644 La Rochelle (Ste-Marguerite).',
})
_cp['facts'] = [
    {'label': 'Born', 'value': 'c. 1645 · La Rochelle, France', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '16 April 1721 · Montréal (Notre-Dame), Canada', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Pierre Poleau and Renée Courtetelle — Fichier Origine 22026', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Étienne Campeau · 26 November 1663 · Montréal (Notre-Dame), contract 13 November 1663', 'confidence': 'medium-high'},
    {'label': 'Sister', 'value': 'Françoise Paulo, baptized 23 June 1644 La Rochelle (Sainte-Marguerite)', 'confidence': 'medium-high'}
]
_add_sources(_cp, 'X199')
_cp['spouses'] = [{'id': 'I086', 'name': 'Étienne Campeau', 'date': '26 November 1663', 'place': 'Montréal (Notre-Dame)', 'note': 'Marriage contract 13 November 1663, notary Bénigne Basset (Fichier Origine 22026)', 'status': '', 'confidence': 'medium-high'}]

# --- Étienne Boyer / parents & grandparents (FO confirmation) ---
_eb = _P('I048')
_eb['story'] = [
    'Étienne Boyer dit Lafontaine — also Le Bouvier — was born about 1636 at Fontaine-Milon in Anjou (now Mazé-Milon, Maine-et-Loire), the son of Claude Le Bouvier, a butcher (boucher), and Sébastienne Raveneau. His mother’s parents were Gilles Raveneau and Marguerite Françoys; siblings baptized at Fontaine-Milon were Claude (1621–1639), Renée (b. about 1624), Michel (1627–1628), René (b. about 1628) and Marguerite (1629–1639). His father was buried at Fontaine-Milon on 20 November 1637.',
    'A soldier of the Carignan-Salières regiment, compagnie La Fouille, he arrived in New France in 1665 and married Marie-Thérèse Viel at Notre-Dame de Québec on 26 October 1671 (contract 20 October 1671, notary Romain Becquet). He died at the Hôtel-Dieu de Québec on 3 October 1700. These details are verified against Fichier Origine fiche 16005 (a research compilation citing DGFQ p. 161, DGFC and other sources); the original registers were not viewed.'
]
_eb['notes'] = 'Carignan-Salières soldier (compagnie La Fouille; arrived 1665); m. Marie-Thérèse Viel 26 Oct 1671, Notre-Dame de Québec (contract 20 Oct 1671, notary Romain Becquet). Verified against Fichier Origine fiche 16005 (transcription; original acts not viewed): b. c.1636 Fontaine-Milon; d. Québec (Hôtel-Dieu) 3 Oct 1700; parents Claude Le Bouvier (boucher) & Sébastienne Raveneau; maternal grandparents Gilles Raveneau & Marguerite Françoys; father buried 20 Nov 1637.'
_set_fact(_eb, 'Parents', 'Claude Le Bouvier (boucher) and Sébastienne Raveneau — Fichier Origine 16005', 'medium-high')
_set_fact(_eb, 'Grandparents', 'Gilles Raveneau and Marguerite Françoys (maternal) — Fichier Origine 16005', 'medium-high')
_add_sources(_eb, 'X199')
_clb = _P('I062')
_clb['notes'] = 'Merchant butcher (“boucher”) of Fontaine-Milon; named (deceased) in son Étienne’s 1671 marriage contract; Fichier Origine 16005: buried 20 Nov 1637; father of Claude (1621–1639), Renée (b. c.1624), Michel (1627–1628), René (b. c.1628), Marguerite (1629–1639) and Étienne (b. c.1636).'
_add_sources(_clb, 'X199')
_sr1 = _P('I063')
_sr1['notes'] = 'Baptized 3 Apr 1597, buried 9 Nov 1639; daughter of Gilles Raveneau and Marguerite Françoys; Fichier Origine 16005 (transcription; original acts not viewed).'
_set_fact(_sr1, 'Parents', 'Gilles Raveneau (b. 26 Feb 1600) and Marguerite Françoys; siblings Gilles (b. 26 Feb 1600) and Élisabeth (b. 28 Oct 1602) — Fichier Origine 16005', 'medium-high')
_add_sources(_sr1, 'X199')
_gj = _P('I088')
_gj.update({'birth': {'date': '1600-02-26', 'display': '26 February 1600', 'place': 'Fontaine-Milon, Anjou, France'}, 'birthPlace': 'Fontaine-Milon, Anjou, France',
            'confidence': 'medium-high',
            'notes': 'Named in Fichier Origine 16005 as father of Sébastienne (b. 3 Apr 1597) and of Gilles (b. 26 Feb 1600) and Élisabeth (b. 28 Oct 1602); his own parents are not given. Husband of Marguerite Françoys.'})
_gj['facts'] = [{'label': 'Born', 'value': '26 February 1600 · Fontaine-Milon, Anjou', 'confidence': 'medium'}, {'label': 'Wife', 'value': 'Marguerite Françoys', 'confidence': 'medium-high'}, {'label': 'Children', 'value': 'Sébastienne (b. 3 Apr 1597, buried 9 Nov 1639), Gilles (b. 26 Feb 1600), Élisabeth (b. 28 Oct 1602)', 'confidence': 'medium-high'}, {'label': 'Places', 'value': 'Fontaine-Milon, Anjou, France', 'confidence': 'medium'}]
_add_sources(_gj, 'X199')
_mf = _P('I089')
_mf['notes'] = 'Wife of Gilles Raveneau and mother of Sébastienne, Gilles and Élisabeth, named in Fichier Origine 16005 (via the Boyer fiche).'
_add_sources(_mf, 'X199')

# --- Marie-Thérèse Viel death conflict & parents' marriage ---
_v = _P('I049')
_v.update({
    'death': {'date': 'after 1699-08-27', 'display': 'after 27 August 1699 (Fichier Origine) / after 28 July 1710 (Jetté)', 'place': 'Canada (date and place unknown)'},
    'notes': 'Fille du Roi; arrived Québec 30 Jul 1671 on Le Prince-Maurice; signed “Marie Vyel”. Verified against Fichier Origine fiche 244071 (transcription; original act not viewed): bap. 4 Apr 1650 Rouen (St-Cande-le-Vieux); parents Charles Viel & Marguerite Lechevalier (m. 29 Nov 1646 Rouen St-Herbland; banns 29 Sep 1646); eight siblings baptized at St-Candé-le-Vieux 1648–1661; paternal and maternal grandparents not mentioned. Death conflict: Fichier Origine “après le 27-08-1699” vs Jetté “after 28 Jul 1710” (dossier/WikiTree) — unresolved, both recorded.',
    'story': ['Marie-Thérèse Viel was baptized on 4 April 1650 at Saint-Candé-le-Vieux, Rouen, the daughter of Charles Viel and Marguerite Lechevalier, who had married at Saint-Herbland, Rouen, on 29 November 1646; eight siblings were baptized at Saint-Candé-le-Vieux between 1648 and 1661. A fille du roi, she arrived at Québec in 1671 on Le Prince-Maurice and married Étienne Boyer dit Lafontaine at Notre-Dame de Québec on 26 October 1671. She died after 27 August 1699 according to Fichier Origine fiche 244071, while Jetté gives after 28 July 1710 — the conflict is kept. The fiche is a transcription; the original act was not viewed.'],
    'facts': [
        {'label': 'Birth', 'value': 'baptized 4 April 1650 · Saint-Candé-le-Vieux, Rouen, Normandie, France', 'confidence': 'medium-high'},
        {'label': 'Death', 'value': 'after 27 August 1699 (Fichier Origine) or after 28 July 1710 (Jetté) — conflict kept, unresolved', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Charles Viel and Marguerite Lechevalier of Rouen (Fichier Origine 244071)', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Étienne Boyer dit Lafontaine · 26 October 1671 · Notre-Dame de Québec', 'confidence': 'medium-high'}
    ]
})
_add_sources(_v, 'X199')
_cv = _P('I064')
_cv['notes'] = 'Of Rouen; married Marguerite Lechevalier at Saint-Herbland, Rouen, on 29 Nov 1646 (banns 29 Sep 1646); eight children baptized at Saint-Candé-le-Vieux 1648–1661; their own parents are not mentioned in Fichier Origine 244071.'
_add_sources(_cv, 'X199')
_lc = _P('I065')
_lc['notes'] = 'Wife of Charles Viel, married at Saint-Herbland, Rouen, 29 Nov 1646; parents not mentioned in Fichier Origine 244071.'
_add_sources(_lc, 'X199')

# --- Antoine Émery ---
_ae = _P('I052')
_ae['story'] = ['Antoine (Thony) Émery dit Coderre was baptized on 6 August 1643 at Sarrazac (Saint-Hilaire) in the Périgord (Dordogne), the son of Mégny Emery and Marguerite Pasquau; the family lived at the hamlet of Le Couderc. His siblings were Pierre (b. 30 July 1628), Françoise (b. 8 February 1632), Ozay (b. 10 May 1637) and Geoffroy (b. 17 June 1640). A soldier of the Carignan-Salières regiment, compagnie de Contrecœur, he arrived in New France in 1665, married first Marie Devault/Desvaux (contract 13 April 1674) and second Marie-Anne Favreau at Boucherville on 5 June 1688, and died at Contrecœur about 1715. Details are verified against Fichier Origine fiche 241455 (transcription; original act not viewed).']
_ae['notes'] = 'Carignan-Salières soldier, compagnie de Contrecœur (arrived 1665); m1 Marie Devault (contract 13 Apr 1674); m2 Marie-Anne Favreau 5 Jun 1688, Boucherville. Verified against Fichier Origine fiche 241455 (transcription; original act not viewed): bap. 6 Aug 1643 Sarrazac (St-Hilaire), Dordogne; d. Contrecœur 1715; parents Mégny Emery & Marguerite Pasquau; siblings Pierre b. 30 Jul 1628, Françoise b. 8 Feb 1632, Ozay b. 10 May 1637, Geoffroy b. 17 Jun 1640.'
_add_sources(_ae, 'X199')
_add_sources(_P('I070'), 'X199')
_add_sources(_P('I071'), 'X199')

# --- François Séguin ---
_seg = _P('I056')
_seg.update({
    'confidence': 'medium-high',
    'birth': {'date': '1644-07-04', 'display': '4 July 1644 (baptized)', 'place': 'Saint-Aubin-en-Bray (Notre-Dame-et-Saint-Aubin), Oise, France'},
    'death': {'date': '1704-05-09', 'display': '9 May 1704', 'place': 'Montréal, Canada'},
    'birthPlace': 'Saint-Aubin-en-Bray (Notre-Dame-et-Saint-Aubin), Oise, France', 'deathPlace': 'Montréal, Canada',
    'summary': 'Baptized 4 July 1644 at Saint-Aubin-en-Bray (Oise), son of Laurent Seguin and Marie Massieu; a soldier of the Carignan-Salières regiment (compagnie de Saint-Ours), arrived 1665; married Jeanne Petit at Boucherville on 31 October 1672; died at Montréal on 9 May 1704. Father of Joseph Seguin.',
    'story': ['François Seguin dit Laderoute was baptized on 4 July 1644 at Saint-Aubin-en-Bray (Notre-Dame-et-Saint-Aubin) in the Oise, the son of Laurent Seguin (b. about 1626 at Hodenc-en-Bray, buried 22 November 1706 aged 80, son of Pierre Seguin and Françoise Demeslier) and Marie Massieu (buried 12 February 1677 aged 58, daughter of Adrien Massieu and Louise Landry; married 14 July 1643 at Cuigy-en-Bray). A soldier of the Carignan-Salières regiment, compagnie de Saint-Ours, he arrived in New France in 1665 and married Jeanne Petit at Boucherville on 31 October 1672. Fichier Origine fiche 243774 (transcription; original act not viewed) gives his death at Montréal on 9 May 1704; the earlier WikiTree-derived date of about 1701 is kept as a conflict.'],
    'notes': 'Verified against Fichier Origine fiche 243774 (transcription; original act not viewed): bap. 4 Jul 1644 St-Aubin-en-Bray (Notre-Dame-et-St-Aubin), 60567 Oise; d. Montréal 9 May 1704 (dossier/WikiTree said c.1701 — conflict kept); Carignan-Salières, cie de Saint-Ours, 1665; m. Jeanne Petit 31 Oct 1672 Boucherville; parents Laurent Seguin (b. c.1626 Hodenc-en-Bray, s. 22 Nov 1706 aged 80, son of Pierre Seguin & Françoise Demeslier) & Marie Massieu (s. 12 Feb 1677 aged 58, daughter of Adrien Massieu & Louise Landry; m. 14 Jul 1643 Cuigy-en-Bray).'
})
_seg['facts'] = [
    {'label': 'Birth', 'value': 'baptized 4 July 1644 · Saint-Aubin-en-Bray (Notre-Dame-et-Saint-Aubin), Oise, France', 'confidence': 'medium-high'},
    {'label': 'Death', 'value': '9 May 1704 · Montréal, Canada (Fichier Origine; earlier estimate c. 1701 — conflict kept)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Laurent Seguin (b. c.1626 Hodenc-en-Bray – bur. 22 Nov 1706) and Marie Massieu (bur. 12 Feb 1677) — Fichier Origine 243774', 'confidence': 'medium-high'},
    {'label': 'Grandparents', 'value': 'Pierre Seguin & Françoise Demeslier; Adrien Massieu & Louise Landry', 'confidence': 'medium-high'},
    {'label': 'Military', 'value': 'Soldier, Carignan-Salières regiment, compagnie de Saint-Ours, 1665', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Jeanne Petit · 31 October 1672 · Boucherville', 'confidence': 'medium-high'}
]
_add_sources(_seg, 'X199')
_ls = _P('I078')
_ls.update({
    'confidence': 'medium-high',
    'birth': {'date': 'c. 1626', 'display': 'c. 1626', 'place': 'Hodenc-en-Bray, Oise, France'},
    'death': {'date': '1706-11-22', 'display': 'buried 22 November 1706, aged 80', 'place': ''},
    'birthPlace': 'Hodenc-en-Bray, Oise, France',
    'notes': 'Fichier Origine 243774 (via son François’s fiche): b. c.1626 Hodenc-en-Bray, s. 22 Nov 1706 aged 80; son of Pierre Seguin & Françoise Demeslier; m. Marie Massieu 14 Jul 1643 Cuigy-en-Bray (Oise).',
    'story': ['Laurent Seguin was born about 1626 at Hodenc-en-Bray in the Oise, son of Pierre Seguin and Françoise Demeslier, and was buried on 22 November 1706 aged 80. He married Marie Massieu at Cuigy-en-Bray on 14 July 1643. Fichier Origine 243774 (via his son François’s fiche; transcription, original act not viewed).']
})
_ls['facts'] = [
    {'label': 'Born', 'value': 'c. 1626 · Hodenc-en-Bray, Oise, France', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': 'buried 22 November 1706, aged 80', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Pierre Seguin and Françoise Demeslier', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Marie Massieu · 14 July 1643 · Cuigy-en-Bray (Oise)', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'François Seguin (1644–1704)', 'confidence': 'medium-high'}
]
_add_sources(_ls, 'X199')
_lm = _P('I079')
_lm.update({
    'confidence': 'medium-high',
    'birth': {'date': '', 'display': 'Unknown', 'place': 'Oise, France'},
    'death': {'date': '1677-02-12', 'display': 'buried 12 February 1677, aged 58', 'place': ''},
    'birthPlace': 'Oise, France',
    'notes': 'Fichier Origine 243774: buried 12 Feb 1677 aged 58; daughter of Adrien Massieu & Louise Landry; m. Laurent Seguin 14 Jul 1643 Cuigy-en-Bray. Earlier WikiTree-derived death date 25 Oct 1672 is superseded (recorded conflict).'
})
_lm['facts'] = [
    {'label': 'Born', 'value': 'Oise, France (date unknown)', 'confidence': 'medium'},
    {'label': 'Died', 'value': 'buried 12 February 1677, aged 58 (Fichier Origine; earlier WikiTree date 25 Oct 1672 superseded)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Adrien Massieu and Louise Landry', 'confidence': 'medium-high'},
    {'label': 'Husband', 'value': 'Laurent Seguin (m. 14 July 1643 Cuigy-en-Bray)', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'François Seguin (1644–1704)', 'confidence': 'medium-high'}
]
_add_sources(_lm, 'X199')

# --- Jacques Sauvage / Marie Sajot correction ---
_js = _P('I058')
_js.update({
    'confidence': 'medium-high',
    'death': {'date': '1697/1703', 'display': 'between 1697 and 1703', 'place': 'Canada'},
    'summary': 'Born about 1655 in Paris, son of Jacques Sauvage, a shoemaker (cordonnier) of Saint-Sauveur, and Marie Sajot; arrived in New France in 1676 and married Marie-Catherine Jean at Champlain on 10 January 1690; died between 1697 and 1703. Father of Marie Françoise Sauvage.',
    'story': ['Jacques Sauvage was born about 1655 in Paris, the son of Jacques Sauvage, a shoemaker (cordonnier) living in the parish of Saint-Sauveur, and Marie Sajot, who had married by contract on 29 November 1638 before Me Camuset in Paris. His paternal grandparents were Claude Sauvage, a tailor (tailleur d’habits), and Thomasse Groult of Rueil near Meulan; his maternal grandparents were Allot Sajot and Jeanne Dubourg of Paris. He arrived in New France in 1676 and married Marie-Catherine Jean at Champlain on 10 January 1690. Fichier Origine fiche 300048 (transcription; original act not viewed) places his death between 1697 and 1703; the earlier WikiTree-derived date of about 1724 is kept as a conflict. The fiche corrects the WikiTree name “Marie Fageau” to Marie Sajot. He was the father of Marie Françoise Sauvage, who married Joseph Seguin.'],
    'notes': 'Verified against Fichier Origine fiche 300048 (transcription; original act not viewed): b. c.1655 Paris; d. between 1697 and 1703 (WikiTree said c.1724 — conflict kept); arrived 1676; m. Marie-Catherine Jean 10 Jan 1690 Champlain; father Jacques Sauvage (cordonnier, St-Sauveur, Paris), mother Marie Sajot (parents m. by contract 29 Nov 1638 Me Camuset, Paris); paternal grandparents Claude Sauvage (tailleur d’habits) & Thomasse Groult of Rueil near Meulan; maternal grandparents Allot Sajot & Jeanne Dubourg of Paris.'
})
_js['facts'] = [
    {'label': 'Born', 'value': 'c. 1655 · Paris (Saint-Sauveur), France', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': 'between 1697 and 1703 (Fichier Origine; earlier WikiTree said c. 1724 — conflict kept)', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Jacques Sauvage (cordonnier) and Marie Sajot — Fichier Origine 300048 (not “Marie Fageau”)', 'confidence': 'medium-high'},
    {'label': 'Grandparents', 'value': 'Claude Sauvage & Thomasse Groult (Rueil near Meulan); Allot Sajot & Jeanne Dubourg (Paris)', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Marie-Catherine Jean · 10 January 1690 · Champlain', 'confidence': 'medium-high'},
    {'label': 'Places', 'value': 'b. Paris; d. Canada', 'confidence': 'medium-high'}
]
_add_sources(_js, 'X199')
_jsf = _P('I082')
_jsf.update({
    'confidence': 'medium',
    'birth': {'date': '1615', 'display': 'c. 1615 (earlier tree; Fichier Origine gives no date)', 'place': 'Saint-Sauveur, Paris, France'},
    'notes': 'Shoemaker (cordonnier) of the parish of Saint-Sauveur, Paris; married Marie Sajot by contract 29 Nov 1638 before Me Camuset, Paris; son of Claude Sauvage (tailleur d’habits) and Thomasse Groult of Rueil near Meulan (Fichier Origine 300048). Earlier WikiTree block had no occupation and called his wife “Marie Fageau”.'
})
_jsf['facts'] = [
    {'label': 'Born', 'value': 'c. 1615 (earlier tree; Fichier Origine gives no date)', 'confidence': 'low'},
    {'label': 'Occupation', 'value': 'Cordonnier (shoemaker), parish of Saint-Sauveur, Paris', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Claude Sauvage (tailleur d’habits) and Thomasse Groult of Rueil near Meulan', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Marie Sajot · contract 29 November 1638 · Me Camuset, Paris', 'confidence': 'medium-high'},
    {'label': 'Places', 'value': 'Saint-Sauveur, Paris, France', 'confidence': 'medium'}
]
_add_sources(_jsf, 'X199', 'X47')
_jsf['spouses'] = [{'id': 'I083', 'name': 'Marie Sajot (formerly indexed Fageau)', 'date': '29 November 1638', 'place': 'Paris (contract before Me Camuset)', 'note': 'Parents of Jacques Sauvage; Fichier Origine 300048 gives the mother as Marie Sajot, correcting “Marie Fageau”', 'status': '', 'confidence': 'medium-high'}]
_ms = _P('I083')
_ms.update({
    'name': 'Marie Sajot', 'displayName': 'Marie Sajot (formerly indexed Fageau)', 'given': 'Marie', 'surname': 'Sajot',
    'altNames': ['Marie Fageau'],
    'confidence': 'medium',
    'summary': 'Daughter of Allot Sajot and Jeanne Dubourg of Paris; married Jacques Sauvage, a shoemaker of Saint-Sauveur, by contract on 29 November 1638 before Me Camuset, Paris; mother of Jacques Sauvage (b. c. 1655). Fichier Origine 300048 names her Marie Sajot, correcting the earlier “Marie Fageau”.',
    'story': ['Marie Sajot, daughter of Allot Sajot and Jeanne Dubourg of Paris, married Jacques Sauvage, a shoemaker of the parish of Saint-Sauveur, by contract on 29 November 1638 before Me Camuset in Paris. She was the mother of Jacques Sauvage (b. about 1655), who emigrated to New France. Fichier Origine fiche 300048 (transcription; original act not viewed) gives her name as Marie Sajot; the earlier WikiTree citation “Marie Fageau” appears to be a garbling and is kept only as an alternate form.'],
    'notes': 'Fichier Origine 300048: mother of Jacques Sauvage (b. c.1655) is Marie SAJOT, daughter of Allot Sajot & Jeanne Dubourg of Paris; parents married by contract 29 Nov 1638 before Me Camuset, Paris. Earlier WikiTree block called her “Marie Fageau” — corrected, kept as alternate.'
})
_ms['facts'] = [
    {'label': 'Name', 'value': 'Marie Sajot (earlier WikiTree: “Marie Fageau” — corrected by Fichier Origine 300048)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Allot Sajot and Jeanne Dubourg of Paris', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Jacques Sauvage · by contract 29 November 1638 · Me Camuset, Paris', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'Jacques Sauvage (b. c. 1655 Paris – d. 1697/1703)', 'confidence': 'medium-high'},
    {'label': 'Places', 'value': 'Paris, France', 'confidence': 'medium'}
]
_ms['spouses'] = [{'id': 'I082', 'name': 'Jacques Sauvage', 'date': '29 November 1638', 'place': 'Paris (contract before Me Camuset)', 'note': 'Parents of Jacques Sauvage', 'status': '', 'confidence': 'medium-high'}]
_add_sources(_ms, 'X199')
_cs = _P('I105')
_cs['notes'] = 'Tailor (tailleur d’habits) of Rueil near Meulan; died before 29 November 1638 (the date of his son Jacques’s marriage contract); husband of Thomasse Groult; father of Jacques Sauvage the shoemaker (Fichier Origine 300048).'
_add_sources(_cs, 'X199')
_tg = _P('I106')
_tg['notes'] = 'Wife of Claude Sauvage and mother of Jacques Sauvage the shoemaker; living after 29 November 1638 (Fichier Origine 300048).'
_add_sources(_tg, 'X199')
_asj = _P('I107')
_asj['spouses'] = [{'id': 'I108', 'name': 'Jeanne Dubourg', 'date': 'before 1638', 'place': 'Paris', 'note': 'Parents of Marie Sajot', 'status': '', 'confidence': 'medium-high'}]
_asj['notes'] = 'Of Paris; husband of Jeanne Dubourg and father of Marie Sajot (Fichier Origine 300048; not “Marie Fageau”).'
_add_sources(_asj, 'X199')
_jd = _P('I108')
_jd['spouses'] = [{'id': 'I107', 'name': 'Allot Sajot', 'date': 'before 1638', 'place': 'Paris', 'note': 'Parents of Marie Sajot', 'status': '', 'confidence': 'medium-high'}]
_jd['notes'] = 'Of Paris; wife of Allot Sajot and mother of Marie Sajot (Fichier Origine 300048).'
_add_sources(_jd, 'X199')

# --- Gabriel de Celles / Barbe Poisson / Jean & Barbe Poisson ---
_gc = _P('I068')
_gc['story'] = ['Gabriel de Celles — Scelles or Duclos — was born about 1623 at Nonant (Saint-Martin) in the Calvados, Normandy, the son of Jean Scelles, an écuyer, and Colette Pagnot (also called “Colette Roquer ou Roquet” in the 1651 marriage record). His paternal grandfather was Jacques Scelles; his siblings were Alliet (b. 23 July 1606), Raphaël (b. 22 June 1615), Claude (b. 20 October 1627) and Roulland (b. 9 December 1629). Sieur de Sailly, a lawyer and judge civil and criminal at Montréal, he arrived in New France in 1646 and married Barbe Poisson at Notre-Dame, Montréal, on 19 November 1651 (contract 9 November 1651, notary Lambert Closse). He died at Montréal on 15 December 1671. Details are verified against Fichier Origine fiche 370013 (transcription; original act not viewed). He was the father of Barbe Celle dite Duclos.']
_gc['notes'] = 'Sieur de Sailly; lawyer/écuyer; civil and criminal judge at Montréal; arrived 1646; m. Barbe Poisson 19 Nov 1651, Notre-Dame, Montréal (contract 9 Nov 1651 notary Lambert Closse). Fichier Origine 370013 (transcription; original act not viewed): b. c.1623 Nonant (St-Martin), Calvados; d. Montréal 15 Dec 1671; parents Jean Scelles (écuyer) & Colette Pagnot (also “Colette Roquer ou Roquet” in 1651); paternal grandfather Jacques Scelles; siblings Alliet b. 23 Jul 1606, Raphaël b. 22 Jun 1615, Claude b. 20 Oct 1627, Roulland b. 9 Dec 1629.'
_set_fact(_gc, 'Parents', 'Jean Scelles (écuyer) and Colette Pagnot (also “Colette Roquer ou Roquet”) — Fichier Origine 370013', 'medium-high')
_set_fact(_gc, 'Grandfather', 'Jacques Scelles (paternal) — Fichier Origine 370013', 'medium-high')
_add_sources(_gc, 'X199')
_add_sources(_P('I090'), 'X199')
_add_sources(_P('I091'), 'X199')
_add_sources(_P('I113'), 'X199')
_bp = _P('I069')
_bp['story'] = ['Barbe Poisson was born about 1631 at Mortagne-au-Perche (Saint-Jean), in the Perche, the daughter of Jean Poisson and Barbe Broust, who had married at Mortagne (Saint-Jean et Saint-Malo) on 23 April 1611. Her siblings were Antoine (b. 3 April 1612), Michel (b. 24 February 1615), Jean (b. 3 October 1618, the pioneer), Mathurine (b. about 1620) and Pierre (b. 11 April 1622); her father was buried on 22 June 1650 and her mother on 9 September 1654. She arrived in New France in 1648, married first Léonard Lucos dit Barbot at Montréal (Notre-Dame) on 12 October 1648, and second Gabriel de Celles at Montréal on 19 November 1651. She died at Montréal on 7 January 1711. Details are verified against Fichier Origine fiche 243353 (transcription; original act not viewed).']
_bp['notes'] = 'm1 Léonard Lucos dit Barbot 12 Oct 1648, Montréal; m2 Gabriel Celles 19 Nov 1651; Fichier Origine 243353 (transcription; original act not viewed): b. c.1631 Mortagne-au-Perche; d. Montréal 7 Jan 1711; arrived 1648; parents Jean Poisson & Barbe Broust (m. 23 Apr 1611 Mortagne St-Jean et St-Malo); siblings Antoine b. 3 Apr 1612, Michel b. 24 Feb 1615, Jean b. 3 Oct 1618, Mathurine b. c.1620, Pierre b. 11 Apr 1622; father buried 22 Jun 1650, mother buried 9 Sep 1654.'
_set_fact(_bp, 'Parents', 'Jean Poisson and Barbe Broust, married 23 April 1611 at Mortagne-au-Perche (Saint-Jean et Saint-Malo) — Fichier Origine 243353', 'medium-high')
_add_sources(_bp, 'X199')
_add_sources(_P('I092'), 'X199')
_add_sources(_P('I093'), 'X199')
_jp2 = _P('I092')
_jp2['notes'] = 'Served Samuel de Champlain (named in Champlain’s will 17 Nov 1635); m. Barbe Broust 23 Apr 1611, Mortagne; buried 22 Jun 1650. Fichier Origine 243353/243354 confirm him as father of Barbe and Jean Poisson (the son), but do not name his own parents; the WikiTree parents (I114/I115) remain LOW confidence.'
_jpb = _P('I093')
_jpb['notes'] = 'Married Jean Poisson 23 Apr 1611, Mortagne (Saint-Jean et Saint-Malo); buried 9 Sep 1654; mother of Barbe and Jean Poisson. Fichier Origine 243353/243354 do not name her parents; the WikiTree/PREFEN parents (I116/I117) remain LOW confidence.'

# --- Catherine Gateau caveat ---
_cg = _P('I085')
_cg['notes'] = 'WikiTree family block only. Fichier Origine 241693 (Jean Gateau, b. 1627 Clermont, son of Mathurin Gateau & Renée Lefebvre) does NOT name Catherine Gateau (b. c.1651, wife of Vivien Jean); she is not placed by that fiche. Mathurin Gateau & Renée Lefebvre are only a LOW hypothesis for her parents; the existing WikiTree parents (Odart Gateau & Genevieve Doucet) are not confirmed by Fichier Origine.'
_cg['story'] = ['Catherine Gateau (b. about 1651), wife of Vivien Jean, rests on the WikiTree Goder-31 family block only. Fichier Origine fiche 241693 verifies Jean Gateau (baptized 7 October 1627 at Clermont, son of Mathurin Gateau and Renée Lefebvre), but it does not name Catherine; that she was another child of Mathurin Gateau and Renée Lefebvre is a hypothesis only (low). Her parents are therefore not established.']
_set_fact(_cg, 'Parents', 'Not established — Fichier Origine 241693 does not name Catherine Gateau; Mathurin Gateau & Renée Lefebvre only a LOW hypothesis', 'open')
_add_sources(_cg, 'X199')

# ===========================================================================
# 5. Morton / Goldstein / Jakubowitz updates
# ===========================================================================

# --- Hannah Jacobs Goldstein ---
_hg = _P('M_HannahG')
_hg.update({
    'death': {'date': '1940-05-19', 'display': '19 May 1940', 'place': 'Detroit, Wayne County, Michigan'},
    'deathPlace': 'Detroit, Wayne County, Michigan (Providence Hospital)',
    'summary': 'Born Chana Jakubowicz on 10 July 1883 in Kraszewice, Poland, daughter of Mordechai David (recorded as David Jacobs) and Rose Prumnicki; married Israel Goldstein in Częstochowa in 1901; emigrated with her eight children on the S.S. Finland in 1921; died at Providence Hospital, Detroit, on 19 May 1940 and is buried at Clover Hill; probably the sister of Abraham Jakubowitz (probable, strong — not proved by any single record).',
})
_hg['story'] = [
    'Hannah — Chana in Hebrew — was born on 10 July 1883 in Kraszewice, Poland, the daughter of Mordechai David and Rose Prumnicki. Her gravestone at Clover Hill Park Cemetery reads “Beloved Mother / Hannah Goldstein / May 19, 1940 – Age 62,” with the Hebrew Chana bat Mordechai David (“Hannah daughter of Mordechai David”). Her Michigan death certificate, viewed as the original image, records her as Anna Goldstein, died on 19 May 1940 at Providence Hospital, Detroit, aged 56 years 10 months 9 days, wife of Israel Goldstein (age 61), resident of 3338 Calvert for 19 years. It names her father as David Jacobs (an anglicisation of Mordechai David) and her mother as Rose Prumnicki — a new name in the record — and her burial on 21 May 1940 at Clover Hill through Lewis Bros. Her son Dr. David S. [G.] Morton, of 15336 Virginia Park, was both informant and attending physician; she died of chronic myocarditis and acute peritonitis after a cholecystectomy on 13 May 1940.',
    'She married Israel Goldstein in 1901; JRI-Poland indexes the marriage at Częstochowa as act 51 (GOLDSZTEJN Izrajel and JAKUBOWICZ Chana — index row only, no image or parents shown). She bore eight children: Jonas, Arthur, Seymour, David, Herman, Rose, Carl and Morris. On 13 June 1921 she arrived at Ellis Island aboard the S.S. Finland with all eight children, from Antwerp via Southampton, as Chana, Abram, Szyja, Mordka, Chaim, Sura, Kopel, Moszek and Jonas Goldstein. The manifest gives her age as 42 (born about 1879), which conflicts with her known 1883 birth date; 1883 is kept. JRI-Poland’s Częstochowa birth index (no parents shown) has matching rows for Jonas (1902, act 111), Szyja (1906, act 35), Mordka Dawid (1907, act 587), Chaim (1910, act 166) and Sura Rojza (1912, act 96), and a candidate Abram Icyk (1905, act 245) for Arthur; the register index ends in 1914, so there is no row for Carl or Morris.',
    'Hannah and Abraham Jakubowitz were probably brother and sister — rated probable (strong), not proved. The case now rests on three primary record images and two Hebrew stones: Hannah’s 1940 death certificate (father David Jacobs, mother Rose Prumnicki), Abraham’s 1948 death certificate (father Morris Jakubowitz, mother “Rose ?”), and Israel’s 1943 certificate; the Hebrew stones give Hannah as Chana bat Mordechai David and Abraham as Avraham ben R’ Mordechai David, the same father, and both certificates name their mother Rose. No single record calls them siblings. Abraham’s 1948 obituary names his living siblings — a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York — and does not name Hannah, who had died in 1940; neither sibling has dates or death evidence and they remain research leads, not archive people. If the link holds, their children David Morton and Goldie Jakubowitz were first cousins. The 1901 Częstochowa marriage act, once viewed, should name Hannah’s parents directly.',
    'The 1930 census finds Hannah (indexed Anna Goldstien) in Detroit with Israel and five of the children, and in 1940 with Israel, Carl and Morris. She died on 19 May 1940 and is buried at Clover Hill Park Cemetery, Birmingham, Michigan. Yad Vashem was searched again with the new names (Prumnicki variants; Goldstein with Moshe Aaron and Sarah; Jakubowicz born Częstochowa with Mordechai David or Rose) and returned no relative; no Holocaust victim is proved to be a family member.'
]
_hg['notes'] = 'Find a Grave 233695706. Hebrew name Chana bat Mordechai David. 1940 Michigan death certificate (image read, X201): Anna Goldstein, d. 19 May 1940 Providence Hospital, Detroit; residence 3338 Calvert; in community 19 years; husband Israel Goldstein (61); born 10 July 1883 Poland; father David Jacobs (= Mordechai David); mother Rose Prumnicki (new name); informant and attending physician Dr. David S. [G.] Morton, 15336 Virginia Park; buried Clover Hill 21 May 1940, Lewis Bros.; chronic myocarditis/acute peritonitis after cholecystectomy 13 May 1940. Probable (strong) sister of Abraham Jakubowitz — no single record states it; three primary record images plus two Hebrew stones; mother’s maiden name Prumnicki comes only from Hannah’s certificate. Israel married Rebecca Krasner/Krasnow after Hannah’s death (unresolved lead). 1901 Częstochowa marriage act 51 (index only).'
_hg['facts'] = [
    {'label': 'Born', 'value': '10 July 1883 · Kraszewice, Poland', 'confidence': 'high'},
    {'label': 'Died', 'value': '19 May 1940 · Providence Hospital, Detroit, Michigan; residence 3338 Calvert; in community 19 years; aged 56 yrs 10 mos 9 days', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Mordechai David (recorded as David Jacobs on her death certificate) and Rose Prumnicki (mother’s maiden name on her death certificate); Hebrew stone: Chana bat Mordechai David', 'confidence': 'high'},
    {'label': 'Cause', 'value': 'Chronic myocarditis and acute peritonitis after a cholecystectomy on 13 May 1940', 'confidence': 'high'},
    {'label': 'Informant / burial', 'value': 'Dr. David S. [G.] Morton, 15336 Virginia Park (her son and attending physician); buried 21 May 1940, Clover Hill, Lewis Bros. (certificate and stone)', 'confidence': 'high'},
    {'label': 'Husband', 'value': 'Israel Goldstein · married 1901 in Częstochowa (JRI-Poland marriage act 51, index only)', 'confidence': 'medium-high'},
    {'label': 'Children', 'value': 'Eight: Jonas, Arthur, Seymour, David, Herman, Rose, Carl and Morris', 'confidence': 'high'},
    {'label': 'Emigration', 'value': 'S.S. Finland, arrived 13 June 1921, with all eight children (manifest “Chana Goldstein,” age 42)', 'confidence': 'high'},
    {'label': 'Sibling', 'value': 'Probably sister of Abraham Jakubowitz (probable, strong): same father’s Hebrew name Mordechai David and both mothers named Rose; no single record names them siblings', 'confidence': 'medium-high'}
]
_add_sources(_hg, 'X201', 'X207', 'X208')
# spouse records for Israel/Hannah marriage
_hg['spouses'] = [{'id': 'M_Israel', 'name': 'Israel Goldstein', 'date': '1901', 'place': 'Częstochowa, Poland (marriage act 51, index only)', 'note': 'Married 1901 in Częstochowa; JRI-Poland marriage act 51 (index only)', 'status': '', 'confidence': 'medium-high'}]

# --- Israel Goldstein ---
_ig = _P('M_Israel')
_ig.update({
    'death': {'date': '1943-09-14', 'display': '14 September 1943', 'place': 'Detroit, Wayne County, Michigan'},
    'deathPlace': 'Detroit, Wayne County, Michigan',
    'summary': 'Born Israel Goldsztaejn in Piotrków Trybunalski on 10 September 1873, son of Moshe Aaron and Sarah Goldstein; married Hannah Jakubowicz in Częstochowa in 1901; a baker and later owner of Goldstein’s Bakery on Dexter Blvd., Detroit; died in Detroit on 14 September 1943 and was buried (Workmen’s Circle Cemetery per certificate and obituary; Find a Grave places his stone at Clover Hill Park — conflict kept).'
})
_ig['story'] = [
    'Israel Goldstein — born Israel Goldsztaejn — was born on 10 September 1873 in Piotrków Trybunalski, Poland, the son of Moshe Aaron and Sarah Goldstein. His gravestone reads “Beloved Father / Israel Goldstein / Sept. 14, 1943 – Age 70,” with the Hebrew Yisrael bar Moshe Aharon, and JRI-Poland indexes his birth as GOLDSZTEJN, Izrael, 1873, act 97. His 1943 Michigan death certificate, read as the original image, states his birth as 10 September 1879 (age 64 years 0 months 4 days) — the date supplied by his son Arthur, conflicting with the gravestone and the 1873 birth act; 1873 is kept and the certificate date noted as an error. The certificate names his father Moses Aaron Goldstein and his mother’s maiden name as “Sarah Malamud” (an uncertain handwriting reading; Preservica’s index says unknown), records him a baker, and places his death at 11354 North Martindale, Detroit, with his usual residence at 3338 Calvert for 23 years. His informant was his son Arthur Goldstein of 3309 Calvert; he was buried on 16 September 1943 through Lewis Bros.',
    'He married Hannah Jakubowicz in 1901; JRI-Poland indexes the marriage at Częstochowa as act 51 (index only). Their eight children were born in the Częstochowa area: Jonas, Arthur, Seymour, David, Herman, Rose, Carl and Morris. The 1930 census finds Israel and Hannah in Detroit (indexed as Isadel and Anna Goldstien) with their sons David, Herman, Carl and Morris and daughter Rose; David is recorded as “Morton” while the rest of the household is Goldstien. In America three sons took the name Morton, one took Gould, and three kept Goldstein; the use of Morton began before the Nazi era.',
    'His 1943 death certificate names his wife at death as Rebecca Krasner [or Krasnow], aged 60, and his Detroit Jewish News obituary of 24 September 1943 likewise names “his wife, Rebecca.” Since Hannah had died in 1940, Rebecca was evidently a second wife or companion; no marriage record has been found and she is not added as an archive person. The obituary calls him the owner of Goldstein’s Bakery on Dexter Blvd., names his sons Jonas, Arthur, Seymour, “Capt. David G. Morton,” Herman, Carl and Morton and his daughter Mrs. Harry Jacobs, and says he was buried in Workmen’s Circle Cemetery on 16 September 1943 — the cemetery named on the death certificate too. Find a Grave 233695715, however, places his headstone at Clover Hill Park Cemetery, Section 17, Lot 137, Space 3; the conflict is kept unresolved (perhaps a Workmen’s Circle section or the society’s name used by the funeral home).',
    'A Canadian passenger index entry for “Israel Goldestein,” born about 1872, arriving at Montreal on 19 December 1920, remains a possible but unproved record of his earlier journey; the certificate’s “in this community 23 yrs” would fit an arrival about 1920. No Holocaust victim has been proved to be his relative; Yad Vashem’s unlinked candidate clusters are recorded in research notes only.'
]
_ig['notes'] = 'Find a Grave 233695715; Hebrew name Yisrael bar Moshe Aharon. Birth 1873 confirmed by gravestone age and JRI-Poland act 97; 1943 death certificate gives 10 Sep 1879 (error, kept). 1943 Michigan death certificate (image read, X203): died 14 Sep 1943, 11354 N. Martindale, Detroit; residence 3338 Calvert; in community 23 yrs; baker; father Moses Aaron Goldstein; mother “Sarah Malamud” (uncertain reading; Preservica index unknown); wife at death Rebecca Krasner/Krasnow, age 60 (probably a second marriage after Hannah’s 1940 death; unresolved, not added); informant Arthur Goldstein, 3309 Calvert; buried Workmen’s Circle 16 Sep 1943, Lewis Bros. DJN obituary 24 Sep 1943 p.15: owner of Goldstein’s Bakery on Dexter Blvd.; wife Rebecca; sons Jonas, Arthur, Seymour, Capt. David G. Morton, Herman, Carl and Morton; daughter Mrs. Harry Jacobs. Burial conflict: certificate and obituary Workmen’s Circle vs Find a Grave Clover Hill Park (Section 17, Lot 137, Space 3) — kept.'
_ig['facts'] = [
    {'label': 'Born', 'value': '10 September 1873 · Piotrków Trybunalski, Poland (JRI-Poland birth act 97; gravestone age 70; 1943 certificate’s 10 September 1879 is an error)', 'confidence': 'high'},
    {'label': 'Born name', 'value': 'Israel Goldsztaejn', 'confidence': 'high'},
    {'label': 'Died', 'value': '14 September 1943 · 11354 North Martindale, Detroit; usual residence 3338 Calvert; in community 23 years; aged 64 yrs 0 mos 4 days per certificate', 'confidence': 'high'},
    {'label': 'Occupation', 'value': 'Baker; owner of Goldstein’s Bakery on Dexter Blvd. (1943 obituary)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Moses Aaron Goldstein and Sarah — mother’s maiden name written “Sarah Malamud” (uncertain reading; Preservica index says unknown)', 'confidence': 'medium-high'},
    {'label': 'Wife', 'value': 'Hannah Jakubowicz (Jacobs) · married 1901 in Częstochowa (act 51, index only)', 'confidence': 'medium-high'},
    {'label': 'Wife at death', 'value': 'Rebecca Krasner [or Krasnow], age 60, named on the 1943 death certificate and in his 1943 obituary — probably a second marriage after Hannah’s 1940 death; unresolved, no marriage record found', 'confidence': 'medium'},
    {'label': 'Children', 'value': 'Eight: Jonas, Arthur, Seymour, David, Capt. David G. Morton, Herman, Carl and Morris', 'confidence': 'high'},
    {'label': 'Informant', 'value': 'Arthur Goldstein, 3309 Calvert (son)', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Workmen’s Circle Cemetery, 16 September 1943, Lewis Bros. (certificate and DJN obituary) — conflicts with Find a Grave 233695715’s Clover Hill Park Cemetery, Sec. 17, Lot 137, Space 3 (headstone photograph); conflict unresolved', 'confidence': 'medium'},
    {'label': 'Emigration', 'value': 'Possible Canadian arrival as “Israel Goldestein,” Montreal, 19 December 1920 — unconfirmed', 'confidence': 'low'}
]
_add_sources(_ig, 'X203', 'X204', 'X208')
_ig['spouses'] = [{'id': 'M_HannahG', 'name': 'Hannah Jacobs Goldstein', 'date': '1901', 'place': 'Częstochowa, Poland (marriage act 51, index only)', 'note': 'Married 1901 in Częstochowa; JRI-Poland marriage act 51 (index only)', 'status': '', 'confidence': 'medium-high'}]

# --- Abraham Jakubowitz ---
_ab = _P('M_Abraham')
_ab.update({
    'birth': {'date': '1878-11-15', 'display': '15 December 1878 per death certificate (stone and memorial: 15 November 1878)', 'place': 'Niedośpielin, Poland'},
    'death': {'date': '1948-08-21', 'display': '21 August 1948 (Find a Grave’s 22 August is the burial date)', 'place': 'Detroit, Wayne County, Michigan'},
    'deathPlace': 'Detroit, Wayne County, Michigan (4226 Buena Vista)',
    'summary': 'Born in Poland in 1878, son of Mordechai (Morris) Jakubowitz and Rose; married Dora Zyslja Birencholc at Szczekociny in 1900 (act 12); father of Goldie Jakubowitz Morton and five other children; probably the brother of Hannah Goldstein (probable, strong — not proved by any single record); died in Detroit on 21 August 1948 and is buried at Machpelah.'
})
_ab['story'] = [
    'Abraham Jakubowitz was born in Poland — his Michigan death certificate gives 15 December 1878 at age 69 years 8 months 6 days — the son of Mordechai David and Rose. His joint gravestone with Dora reads “Beloved Father / Abraham / 1878–1948,” with the Hebrew Avraham ben R’ Mordechai David, “Abraham son of Rabbi Mordechai David.” His 1948 Michigan death certificate, read as the original image, names his father as Morris Jakubowitz (an anglicisation of Mordechai) and his mother only as “Rose ?”, her maiden name not known to the informant; he was retired, died at 4226 Buena Vista, Detroit, on 21 August 1948 at 10:30 p.m., after 42 years in the community, and was buried the next day, 22 August 1948, at Machpelah, Oakland County, through Ira Kaufman. His daughter-in-law Mrs. Louis Davis was the informant; Dr. David [G./S.] Morton, of 16901 W. McNichols, was the attending physician. The death date is 21 August 1948 (certificate, obituary and death index); Find a Grave’s 22 August is the burial date.',
    'In 1900 he married Dora Zyslja Birencholc at Szczekociny; JRI-Poland indexes the marriage as act 12, naming Abram Jakubowicz and Dwojra Zysla Birencholc. Their children were Samuel and Alfred Jacobs, Rose Mankoff, Goldie Morton, Sarah Davis and Mollie Gelberg; a son Maury Jacobs of New York is named in Abraham’s 1948 and Dora’s 1964 obituaries. The family lived for a time in Toronto, where Goldie was born in 1910, and settled in Detroit.',
    'Abraham’s 1948 obituary in the Detroit Jewish News (27 August 1948, p. 14) names his survivors: his wife Dora; sons Samuel, Alfred of Los Angeles and Maury Jacobs of New York; daughters Mrs. David Morton, Mrs. Louis Davis, Mrs. Albert Mankoff and Mrs. Eddy Gelberg; and his siblings — “a sister, Mrs. D. Brame of Toledo; one brother, M. A. Jacobs of New York.” Hannah Goldstein, who died in 1940, is not named. Brame and M. A. Jacobs are new named siblings, probably also of Hannah; they have no dates or death evidence in this pass and remain research leads, not archive people.',
    'Abraham’s father, Mordechai David, is the same father named on the Hebrew gravestone of Hannah Goldstein (Chana bat Mordechai David), and both 1940 and 1948 death certificates name their mother Rose. Hannah and Abraham were therefore probably brother and sister — rated probable (strong) on three primary record images and two Hebrew stones, though no single record calls them siblings — making their children David Morton and Goldie Jakubowitz first cousins before their 1932 marriage.'
]
_ab['notes'] = 'Find a Grave 51688133 (shared stone with Dora). No Holocaust victim is proved to be a relative; Yad Vashem re-searches with the new names found none. Hebrew inscription Avraham ben R’ Mordechai David. 1948 Michigan death certificate (image read, X202): d. 21 Aug 1948, 10:30 p.m., 4226 Buena Vista, Detroit; in community 42 yrs; wife Dora (69); b. 15 Dec 1878 Poland; retired; father Morris Jakubowitz; mother “Rose ?” (maiden name not known to informant); informant Mrs. Louis Davis, 15769 Turner; buried Machpelah, Oakland County, 22 Aug 1948, Ira Kaufman; attending physician Dr. David G. Morton. DJN obituary 27 Aug 1948 p.14 names sons Samuel, Alfred (Los Angeles), Maury Jacobs (New York), daughters Mrs. David Morton, Mrs. Louis Davis, Mrs. Albert Mankoff, Mrs. Eddy Gelberg, sister Mrs. D. Brame of Toledo, brother M. A. Jacobs of New York. Probable (strong) brother of Hannah Goldstein; no single record states it. Death 21 Aug 1948; FG 22 Aug = burial date.'
_ab['facts'] = [
    {'label': 'Born', 'value': '15 December 1878 per death certificate (stone/memorial: 15 November 1878) · Poland', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '21 August 1948, 10:30 p.m. · 4226 Buena Vista, Detroit; in community 42 years; buried 22 August (Find a Grave’s 22 August is the burial date)', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Morris (Mordechai) Jakubowitz and Rose — mother’s maiden name not known to the informant (recorded “Rose ?”); Hebrew stone: Avraham ben R’ Mordechai David', 'confidence': 'high'},
    {'label': 'Hebrew name', 'value': 'Avraham ben R’ Mordechai David', 'confidence': 'high'},
    {'label': 'Wife', 'value': 'Dora Zyslja Birencholc · married 1900 at Szczekociny (JRI-Poland act 12)', 'confidence': 'high'},
    {'label': 'Children', 'value': 'Samuel, Alfred, Maury Jacobs; Rose Mankoff, Goldie Morton, Sarah Davis, Mollie Gelberg (1948 obituary adds Maury Jacobs of New York)', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Machpelah Cemetery, Oakland County (Ferndale), 22 August 1948, Ira Kaufman', 'confidence': 'high'},
    {'label': 'Sibling', 'value': 'Probably brother of Hannah Goldstein (probable, strong — three primary record images plus two Hebrew stones; no single record states it); his 1948 obituary names a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York (leads, not added as people)', 'confidence': 'medium-high'}
]
_add_sources(_ab, 'X202', 'X205', 'X208')

# --- Rose (Prumnicki) and Mordechai David ---
_rj = _P('M_RoseJak')
_rj.update({
    'name': 'Rose Prumnicki (Jakubowicz)', 'displayName': 'Rose Prumnicki (Jakubowicz)', 'given': 'Rose', 'surname': 'Prumnicki',
    'altNames': ['Rose Jakubowicz', 'Rose Prumnicki'],
    'summary': 'Wife of Mordechai David Jakubowicz and mother of Hannah Goldstein and (probably) Abraham Jakubowitz. Hannah’s 1940 death certificate gives her maiden name as Rose Prumnicki; Abraham’s 1948 certificate names his mother only as “Rose ?”. Her dates, parents and birthplace are unknown.',
    'story': ['Rose is named as the mother of Hannah Goldstein (“David, Rose”) and of Abraham Jakubowitz (“Morris, Rose”) in the Michigan death indexes. Hannah’s 1940 death certificate, read as the original image, gives her mother’s maiden name as Rose Prumnicki; Abraham’s 1948 certificate names his mother only as “Rose ?”, her maiden name not known to the informant. Together with the matching father’s name Mordechai David on the two gravestones, that makes Hannah and Abraham probably siblings (probable, strong). Rose’s own parents, dates and birthplace are unknown. JRI-Poland’s Prumnicki records show no Częstochowa link.'],
    'notes': 'ID M_RoseJak used because M_RoseJ is already Goldie’s sister Rose Jacobs Jakubowitz Mankoff. Maiden name Prumnicki comes from Hannah’s 1940 Michigan death certificate (image read, X201); Abraham’s 1948 certificate (X202) records the mother only as “Rose ?”. Parents, dates and birthplace unknown.'
})
_rj['facts'] = [
    {'label': 'Name', 'value': 'Rose Prumnicki (maiden name from Hannah’s 1940 death certificate; Abraham’s certificate gives only “Rose ?”)', 'confidence': 'medium-high'},
    {'label': 'Husband', 'value': 'Mordechai David Jakubowicz', 'confidence': 'medium-high'},
    {'label': 'Children', 'value': 'Hannah Goldstein and Abraham Jakubowitz, probably siblings', 'confidence': 'medium-high'},
    {'label': 'Maiden name', 'value': 'Prumnicki (as written on Hannah Goldstein’s 1940 death certificate; spelling as read)', 'confidence': 'medium-high'},
    {'label': 'Dates and parents', 'value': 'Unknown', 'confidence': 'open'}
]
_add_sources(_rj, 'X201', 'X202', 'X208')

_md = _P('M_MordechaiDavid')
_md['story'] = [
    'Mordechai David Jakubowicz is named as the father of Hannah Goldstein in the Hebrew on her gravestone — Chana bat Mordechai David — and as the father of Abraham Jakubowitz on his joint stone — Avraham ben R’ Mordechai David. His children’s death certificates give his name in anglicised form: Hannah’s 1940 certificate calls him David Jacobs, and Abraham’s 1948 certificate calls him Morris Jakubowitz. Morris is an anglicised form of Mordechai; the American surname Jacobs/Jakubowitz varies between the children.',
    'Hannah’s certificate gives her mother as Rose Prumnicki; Abraham’s gives his mother only as “Rose ?”. The shared father’s Hebrew name, the shared mother’s name Rose, the same Radomsko-area district (Kraszewice and Niedośpielin) and the shared destination of Detroit make Hannah and Abraham probably brother and sister (probable, strong), but no record explicitly states the relationship. Abraham’s 1948 obituary names two further siblings — a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York — kept as leads only, since no dates or death records were found. Mordechai David’s own dates, parents and birthplace are unknown.'
]
_md['notes'] = 'Surname Jakubowicz inferred from the children’s variants (Jakubowicz/Jakubowitz/Jacobs); not directly recorded for the father. 1940 death certificate of Hannah calls him David Jacobs; 1948 death certificate of Abraham calls him Morris Jakubowitz; Hebrew stones: Mordechai David. Abraham’s 1948 obituary names a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York — leads, not added as people.'
_md['facts'] = [
    {'label': 'Name', 'value': 'Mordechai David Jakubowicz (anglicised as David Jacobs on Hannah’s 1940 certificate and Morris Jakubowitz on Abraham’s 1948 certificate)', 'confidence': 'medium-high'},
    {'label': 'Wife', 'value': 'Rose Prumnicki (named Rose on both children’s certificates)', 'confidence': 'medium-high'},
    {'label': 'Children', 'value': 'Hannah Goldstein and Abraham Jakubowitz, probably siblings; Abraham’s 1948 obituary also names a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York (leads only)', 'confidence': 'medium-high'},
    {'label': 'Dates', 'value': 'Unknown', 'confidence': 'open'}
]
_add_sources(_md, 'X201', 'X202', 'X205', 'X208')
_md['spouses'] = [{'id': 'M_RoseJak', 'name': 'Rose Prumnicki (Jakubowicz)', 'date': '', 'place': '', 'note': 'Parents of Hannah Goldstein and, probably, Abraham Jakubowitz', 'status': '', 'confidence': 'medium-high'}]
_rj['spouses'] = [{'id': 'M_MordechaiDavid', 'name': 'Mordechai David Jakubowicz', 'date': '', 'place': '', 'note': 'Parents of Hannah Goldstein and, probably, Abraham Jakubowitz', 'status': '', 'confidence': 'medium-high'}]

# --- Moshe Aaron / Sarah ---
_msa = _P('M_MosheAharon')
_msa['notes'] = 'Named on son’s gravestone (Yisrael bar Moshe Aharon), in his Michigan death index entry, and on Israel’s 1943 death certificate as Moses Aaron Goldstein; husband of Sarah. Dates and parents unknown.'
_add_sources(_msa, 'X203')
_sg = _P('M_SarahG')
_sg['notes'] = 'Surname Goldstein assumed from husband and son; maiden name unknown in the earlier record. Israel’s 1943 death certificate gives his mother’s maiden name as “Sarah Malamud” (handwriting uncertain; Preservica metadata says unknown) — recorded as a possible reading only.'
_sg['facts'] = [
    {'label': 'Name', 'value': 'Sarah Goldstein (mother’s maiden name possibly “Malamud” — uncertain reading on Israel’s 1943 death certificate; Preservica index says unknown)', 'confidence': 'medium'},
    {'label': 'Husband', 'value': 'Moshe Aaron Goldstein', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'Israel Goldstein (Goldsztaejn), b. 1873 Piotrków Trybunalski', 'confidence': 'medium-high'},
    {'label': 'Maiden name', 'value': 'Unknown — possibly Malamud (uncertain handwriting)', 'confidence': 'open'}
]
_add_sources(_sg, 'X203')
_msa['facts'] = [
    {'label': 'Name', 'value': 'Moshe Aaron (Moses Aaron) Goldstein', 'confidence': 'medium-high'},
    {'label': 'Wife', 'value': 'Sarah (maiden name unknown; possibly Malamud per the uncertain 1943 certificate reading)', 'confidence': 'medium-high'},
    {'label': 'Child', 'value': 'Israel Goldstein (Goldsztaejn), b. 1873 Piotrków Trybunalski', 'confidence': 'medium-high'},
    {'label': 'Dates', 'value': 'Unknown', 'confidence': 'open'}
]

# --- Dora Jakubowitz ---
_dj = _P('M_Dora')
_dj['story'] = list(_dj.get('story', [])) + [
    'Dora died on 12 August 1964 at 11501 Petoskey, Detroit. Her obituary in the Detroit Jewish News (14 August 1964, p. 46) names her children: sons Samuel, Alfred and Maury Jacobs; daughters Mrs. David (Goldie) Morton, Mrs. Louis (Sara) Davis and Mrs. Victor (Mollie) Gelber; and 13 grandchildren and 10 great-grandchildren. Her daughter Rose Mankoff had died in 1954.'
]
_dj['notes'] = 'Find a Grave 51688138 (same joint stone as 51688133). Father Yisrael Baruch; mother unknown. Stone year 1878 conflicts with birth index 1876; 1876 kept. 1964 DJN obituary names sons Samuel, Alfred and Maury Jacobs; daughters Goldie Morton, Sara Davis and Mollie Gelber.'
_dj['facts'] = [
    {'label': 'Born', 'value': '29 May 1876 · Szczekociny, Poland (JRI-Poland birth act 50; gravestone 1878 is treated as an error)', 'confidence': 'high'},
    {'label': 'Died', 'value': '12 August 1964 · 11501 Petoskey, Detroit, Michigan', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Yisrael Baruch Birencholc and an unknown mother', 'confidence': 'medium-high'},
    {'label': 'Hebrew name', 'value': 'Dvora Zisl bat R’ Yisrael Baruch', 'confidence': 'high'},
    {'label': 'Husband', 'value': 'Abraham Jakubowitz · married 1900 at Szczekociny (JRI-Poland act 12)', 'confidence': 'high'},
    {'label': 'Children', 'value': 'Samuel, Alfred and Maury Jacobs; Goldie (Mrs. David Morton), Sara (Mrs. Louis Davis), Mollie (Mrs. Victor Gelber); Rose Mankoff predeceased her', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Machpelah Cemetery, Ferndale, Michigan (joint stone with Abraham)', 'confidence': 'high'}
]
_add_sources(_dj, 'X206')

# --- Herman Goldstein ---
_hm = _P('M_Herman')
_hm['story'] = list(_hm.get('story', [])) + [
    'His Detroit Jewish News obituary of 18 November 1949 records that he died on 13 November at 4211 Richton, aged 39; funeral services were at Lewis Bros. and burial was at Workmen’s Circle Cemetery. He was survived by his wife Betty, sons David and Herschel, his brothers Joe, Arthur, Seymour, Dave, Carl and Morris, and his sister Mrs. Harry Jacobs.'
]
_hm['notes'] = _hm.get('notes', '') + ' DJN obituary 18 Nov 1949 p.22: died 13 Nov at 4211 Richton, aged 39; wife Betty; sons David and Herschel; brothers Joe, Arthur, Seymour, Dave, Carl and Morris; sister Mrs. Harry Jacobs; burial Workmen’s Circle Cemetery. JRI-Poland: Chaim, 1910, birth act 166 (matches b. 28 Mar 1910).'
_hm['facts'] = [
    {'label': 'Born', 'value': '28 March 1910 · Częstochowa, Poland (JRI-Poland birth act 166, Chaim; memorial and 1921 manifest agree)', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '13 November 1949 · 4211 Richton, Detroit, Michigan, aged 39 (DJN obituary 18 Nov 1949)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Israel Goldstein and Hannah Jacobs Goldstein', 'confidence': 'medium-high'},
    {'label': 'Family', 'value': 'Wife Betty; sons David and Herschel (DJN obituary 1949)', 'confidence': 'medium'},
    {'label': 'Burial', 'value': 'Workmen’s Circle Cemetery (DJN obituary); Find a Grave 233695725 places the stone at Clover Hill Park, Sec. 17, Lot 137, Space 5', 'confidence': 'medium'}
]
_add_sources(_hm, 'X206', 'X207')

# --- Rose J. Mankoff ---
_rm = _P('M_RoseJ')
_rm.update({
    'death': {'date': '1954-08-12', 'display': '12 August 1954', 'place': 'Detroit, Michigan'},
    'deathPlace': 'Detroit, Michigan',
    'summary': 'Sister of Goldie Jakubowitz Morton, child of Abraham Jakubowitz and Dora Zyslja Birencholc; married Albert Mankoff; mother of Howard and Daniel; died in Detroit on 12 August 1954.'
})
_rm['story'] = ['One of the six children of Abraham Jakubowitz and Dora Zyslja Birencholc; married name Mankoff. Her Detroit Jewish News obituary of 20 August 1954 records that she died on 12 August at 18491 Lauder; services were at Ira Kaufman Chapel; she left her husband Albert, two sons, Howard and Daniel, her mother Mrs. Dora Jacobs, and three brothers and three sisters. Her birth year 1908 is from the family memorials and has not been confirmed by a record.']
_rm['notes'] = 'Find a Grave sibling list on Goldie Jakubowitz Morton memorial 229410052 and Abraham/Dora memorials. DJN obituary 20 Aug 1954 p.19: died 12 Aug, 18491 Lauder; husband Albert; sons Howard and Daniel; mother Mrs. Dora Jacobs; three brothers and three sisters. Birth year 1908 from memorials only.'
_rm['facts'] = [
    {'label': 'Born', 'value': '1908 (family memorials only; not confirmed by a record)', 'confidence': 'medium'},
    {'label': 'Died', 'value': '12 August 1954 · 18491 Lauder, Detroit, Michigan', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'Abraham Jakubowitz and Dora Zyslja Birencholc', 'confidence': 'medium-high'},
    {'label': 'Family', 'value': 'Husband Albert Mankoff; sons Howard and Daniel (DJN obituary 1954)', 'confidence': 'medium-high'}
]
_add_sources(_rm, 'X206')

# --- Children of Israel & Hannah: JRI index identifications ---
_jn = _P('M_Jonas')
_jn['notes'] = 'Find a Grave 233696037; Section-17 Lot-136 Space-2. S.S. Finland manifest (13 June 1921), line entry: Jonas Goldstein (line 23, age 18, b. 1903). JRI-Poland Częstochowa birth index: Jonas, 1902, act 111 — one-year conflict with the memorial’s 27 February 1903; kept.'
_jn['facts'] = [
    {'label': 'Born', 'value': '27 February 1903 · Częstochowa, Poland (memorial; JRI-Poland indexes a Jonas birth in 1902, act 111 — conflict kept)', 'confidence': 'medium'},
    {'label': 'Died', 'value': '18 September 1970', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Israel Goldstein and Hannah Jacobs Goldstein', 'confidence': 'medium-high'}
]
_add_sources(_jn, 'X207')

_ar = _P('M_Arthur')
_ar['notes'] = 'Find a Grave 239897423. S.S. Finland manifest (13 June 1921), line entry: Abram Goldstein (line 16, age 17, b. 1904). JRI-Poland Częstochowa birth index: Abram Icyk, 1905, act 245 — index candidate only for Arthur A. “Abram” Gould (memorial says b. 1904); not proved.'
_ar['facts'] = [
    {'label': 'Born', 'value': '1904 (memorial and manifest); JRI-Poland Abram Icyk, 1905, act 245 — index candidate only', 'confidence': 'medium'},
    {'label': 'Died', 'value': '2 December 1959', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Israel Goldstein and Hannah Jacobs Goldstein', 'confidence': 'medium-high'}
]
_add_sources(_ar, 'X207')

_sy = _P('M_Seymour')
_sy['notes'] = _sy.get('notes', '') + ' JRI-Poland Częstochowa birth index: Szyia, 1906, act 35 (matches b. 25 January 1906).'
_sy['facts'] = [
    {'label': 'Born', 'value': '25 January 1906 · Częstochowa, Poland (JRI-Poland birth act 35, Szyia)', 'confidence': 'medium-high'},
    {'label': 'Died', 'value': '23 June 1987 · Royal Oak, Michigan', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Israel Goldstein and Hannah Jacobs Goldstein', 'confidence': 'medium-high'}
]
_add_sources(_sy, 'X207')

_dm = _P('M_David')
_dm['story'] = list(_dm.get('story', [])) + [
    'His birth is indexed by JRI-Poland at Częstochowa in 1907 (Mordka Dawid, birth act 587). He was the informant and attending physician on his mother Hannah’s 1940 death certificate (written “Dr. David S. Morton,” 15336 Virginia Park) and attending physician on Abraham Jakubowitz’s 1948 certificate (16901 W. McNichols). His father’s 1943 obituary calls him “Capt. David G. Morton,” corroborating his wartime medical service; he was not the informant on that certificate (his brother Arthur was). In 1948 he signed as “David S. Morton,” evidently using G. in other records.'
]
_dm['notes'] = _dm.get('notes', '') + ' JRI-Poland Częstochowa birth index: Mordka Dawid, 1907, birth act 587. Informant/attending physician on Hannah’s 1940 death certificate (as Dr. David S. Morton, 15336 Virginia Park) and attending physician on Abraham’s 1948 certificate (16901 W. McNichols); named “Capt. David G. Morton” in Israel’s 1943 obituary.'
_dm['facts'] = [
    {'label': 'Born', 'value': '15 November 1907 · Częstochowa, Poland (JRI-Poland birth act 587, Mordka Dawid)', 'confidence': 'high'},
    {'label': 'Birth name', 'value': 'Mordka (Mordechai David) Goldstein', 'confidence': 'high'},
    {'label': 'Died', 'value': '8 December 1987 · Boca Raton, Florida', 'confidence': 'high'},
    {'label': 'Occupation', 'value': 'Physician (Detroit); Capt., Medical Corps (named “Capt. David G. Morton” in 1943)', 'confidence': 'high'},
    {'label': 'Arrived U.S.', 'value': '13 June 1921 · Ellis Island, S.S. Finland, as Mordka Goldstein, age 14', 'confidence': 'high'},
    {'label': 'Naturalization', 'value': 'Declaration of Intention 28 June 1926, Detroit, as Morton David Goldstein; later petition unconfirmed', 'confidence': 'high'},
    {'label': 'Married', 'value': 'Goldie Jakubowitz · 16 August 1932 · Windsor, Essex County, Ontario', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz (Jacobs)', 'confidence': 'high'},
    {'label': 'Cousins', 'value': 'Probably first cousins: his mother Hannah and Goldie’s father Abraham were probably siblings (probable, strong)', 'confidence': 'medium-high'},
    {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'high'}
]
_add_sources(_dm, 'X201', 'X202', 'X204', 'X207')

# ===========================================================================
# 6. New artifacts (12)
# ===========================================================================
_existing_artifact_ids = {a['id'] for a in artifacts}
_new_artifacts = [
    {'id': 'a_hancock_1950_census', 'title': '1950 U.S. Census, Seattle, ED 40-59, house 107 — the Sidney and Violet Hancock household (Sidney, Violet, Robert, Ernest and Jacqueline Ziegler)',
     'date': '12–13 April 1950; original sheet read 25 December 2026', 'place': 'Seattle, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/hancock_1950_census_ed40-59_household.jpg', 'thumb': 'assets/thumbs/hancock_1950_census_ed40-59_household.jpg',
     'personIds': ['H_Sidney', 'H_Violet', 'H_Robert'], 'sourceId': 'X184',
     'transcription': 'ED 40-59, house 107, Seattle, King, Washington. Sheet 1, line 30, page 5: Sidney Hancock, head, male, 51, married, born 1899 Montana, Contractor, Painting, 45 hours. Sheet 2: line 1, Violet Hancock, wife, female, 51, married, born 1899 England, Bookkeeping, Mail Order House, 40 hours, citizenship yes; line 2, Robert Hancock, son, male, 16, single, born 1934 Washington; line 3, Ernest Ziegler, son-in-law, male, 21, married, born 1929 Michigan; line 4, Jacqueline Ziegler, daughter, 19, married, born 1931 Washington, Statistical Clerk, Telephone Company, 40 hours. No John Hancock child is in the household.',
     'translation': '',
     'language': 'English (manuscript census)',
     'context': 'Reconstructed from FamilySearch public deepzoom tiles (image ark 3QHJ-5QHW-FS45-P); person records 6X14-8QSR (Sidney), 6X14-8QSP (Violet), 6X14-8QSG (Robert), 6X14-8QSL (Jacqueline), 6X14-8QS5 (Ernest). The crop stacks the close-ups of sheet 1 lines 25–30 and sheet 2 lines 1–4. The sex column for Jacqueline appears to read “M” and the index lists her as a son, while the relationship column reads daughter — an enumerator/index inconsistency recorded, not smoothed over.',
     'credit': 'FamilySearch, United States Census 1950, ED 40-59, Seattle; crops in research/hancock2/evidence_browse/.', 'featured': True},
    {'id': 'a_lipscombe_charles_sarah_headstones', 'title': 'Headstones of Charles B. Lipscombe (1869–1953) and Sarah Ann Lipscombe (1870–1945), Evergreen-Washelli Memorial Park, Seattle',
     'date': 'photographs viewed 25 December 2026', 'place': 'Seattle, King County, Washington', 'kind': 'photograph',
     'image': 'assets/docs/lipscombe_charles_sarah_headstones.jpg', 'thumb': 'assets/thumbs/lipscombe_charles_sarah_headstones.jpg',
     'personIds': ['H_Charles', 'H_Sarah', 'H_Jack'], 'sourceId': 'X188',
     'transcription': 'Left: “CHARLES B. LIPSCOMBE / 1869 1953”. Right: “SARAH ANN LIPSCOMBE / 1870 1945”. Each Find a Grave memorial lists Jack Wilfred Lipscombe 1914–2008 among their children.',
     'translation': '',
     'language': 'English (gravestone inscriptions)',
     'context': 'Find a Grave memorials 25172071 (Charles B. Lipscombe) and 25172102 (Sarah Ann Lipscombe), Evergreen-Washelli Memorial Park, Seattle; photographs by Nils M. Solsvik Jr., placed side by side from the saved evidence photographs.',
     'credit': 'Find a Grave memorials 25172071 and 25172102; photographs courtesy of Nils M. Solsvik Jr.; images in research/hancock2/evidence_browse/.', 'featured': True},
    {'id': 'a_lipscombe_fix_winifred_leo_marker', 'title': 'Shared bronze marker of Leo Fix (1 July 1902 – 16 September 1988) and Winifred G. Fix née Lipscombe (7 September 1895 – 26 December 1955), Evergreen-Washelli Memorial Park',
     'date': 'photograph viewed 25 December 2026', 'place': 'Seattle, King County, Washington', 'kind': 'photograph',
     'image': 'assets/docs/lipscombe_fix_winifred_leo_marker.jpg', 'thumb': 'assets/thumbs/lipscombe_fix_winifred_leo_marker.jpg',
     'personIds': ['H_Winifred'], 'sourceId': 'X188',
     'transcription': 'LEO FIX / JULY 1, 1902  SEPT. 16, 1988 / WINIFRED G. FIX / SEPT. 7, 1895  DEC. 26, 1955',
     'translation': '',
     'language': 'English (gravestone inscription)',
     'context': 'Find a Grave memorials 25172035 (Winifred G. Fix) and 25172011 (Leo Fix) both point to this one shared marker photograph. The marker confirms Winifred Geraldine (Lipscombe) Fix’s death on 26 December 1955 and her burial with her husband; identity with Winifred Geraldine Lipscombe rests on the matching 7 September 1895 birth date and the 1926 marriage record.',
     'credit': 'Find a Grave memorials 25172035 and 25172011; photograph by Nils M. Solsvik Jr.; image in research/hancock2/evidence_browse/.', 'featured': True},
    {'id': 'a_marshall_mackin_headstone', 'title': 'Headstone of Christian Marshall (9 June 1841 – 16 November 1899) and “Catherine Mackin his wife” (1847–1914), Saint Mary’s Cemetery, Waterloo, New York',
     'date': 'photograph 2023; viewed 25 December 2026', 'place': 'Waterloo, Seneca County, New York', 'kind': 'photograph',
     'image': 'assets/docs/marshall_mackin_headstone_waterloo.jpg', 'thumb': 'assets/thumbs/marshall_mackin_headstone_waterloo.jpg',
     'personIds': ['I018', 'I019', 'I011'], 'sourceId': 'X190',
     'transcription': 'CHRISTIAN MARSHALL / JUNE 9, 1841 / NOV 16, 1899 / CATHERINE MACKIN HIS WIFE / 1847 – 1914; base: MARSHALL',
     'translation': '',
     'language': 'English (gravestone inscription)',
     'context': 'Find a Grave 256898357 (photograph by T74 Scout, 2023), Saint Mary’s Cemetery, Waterloo, Seneca County, New York; a duplicate memorial 256898853 gives 1847–1914, Section 4. The stone fixes Christian Marshall’s death as 16 November 1899 and Catherine’s birth year as 1847 (the older memorial bio “born circa 1838” is unsupported; conflict kept).',
     'credit': 'Find a Grave memorial 256898357; photograph by T74 Scout, 2023; image in research/boyer/evidence_browse/.', 'featured': True},
    {'id': 'a_marshall_catherine_obituary_1914', 'title': 'Obituary clipping of Catherine Mackin Marshall, Waterloo, 23 May 1914 — “widow of Christian Marshall”; daughter “Mrs. Henry Nunnold, of Detroit”',
     'date': '23 May 1914; clipping viewed 25 December 2026', 'place': 'Waterloo, Seneca County, New York', 'kind': 'record',
     'image': 'assets/docs/marshall_catherine_mackin_obituary_1914.jpg', 'thumb': 'assets/thumbs/marshall_catherine_mackin_obituary_1914.jpg',
     'personIds': ['I019', 'I011', 'I018'], 'sourceId': 'X191',
     'transcription': 'Mrs. Catherine Marshall. Waterloo, May 23.—Catherine Marshall, widow of Christian Marshall, late of this village, died Saturday morning at her home in Washington street, following a long illness. She was a native of Ireland, but had lived in Waterloo for about fifty years. She leaves two daughters, Mrs. Henry Nunnold, of Detroit, Mrs. Edgar Camp, of New Haven, Conn., and five sons, Fred G., George L., John W., Charles A. and Leo Marshall, all of Waterloo. The funeral will take place from St. Mary’s Church, Tuesday morning at 9 o’clock, Rev. Father C. F. O’Loughlin officiating. Interment will be in St. Mary’s cemetery.',
     'translation': '',
     'language': 'English',
     'context': 'Newspaper clipping photographed on Find a Grave memorial 174227420 (added by Donkey Hoty, 2016); the newspaper title and page are not visible on the clipping. It names Catherine’s daughter as Mrs. Henry Nunnold of Detroit and calls Catherine the widow of Christian Marshall — a key item in proving Mary Catherine Marshall’s parentage (with the headstone and the SS-5 extracts). No earlier record in this archive had called Catherine “Mackin” on a headstone.',
     'credit': 'Find a Grave memorial 174227420 (photo added by Donkey Hoty, 2016); image in research/boyer/evidence_browse/.', 'featured': True},
    {'id': 'a_charles_boyer_civil_war_headstone', 'title': 'Civil War headstone of Charles Boyer, “Co. C. / 143rd Ind. Inf.”, Mount Calvary Cemetery, Vincennes — death 15 September 1887 per the 1975 Catholic Cemeteries book',
     'date': 'photograph viewed 25 December 2026', 'place': 'Vincennes, Knox County, Indiana', 'kind': 'photograph',
     'image': 'assets/docs/charles_boyer_civil_war_headstone_1887.jpg', 'thumb': 'assets/thumbs/charles_boyer_civil_war_headstone_1887.jpg',
     'personIds': ['I012'], 'sourceId': 'X197',
     'transcription': 'CHARLES BOYER / CO. C. / 143RD IND. INF. (no dates on the stone)',
     'translation': '',
     'language': 'English (gravestone inscription)',
     'context': 'Find a Grave memorial 113191874 (Charles Boyer, d. 15 Sep 1887, Vincennes; Mount Calvary Cemetery; VETERAN), whose death date and place come from “Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five, 1975.” The government stone confirms Company C, 143rd Indiana Infantry; the Indiana Civil War Soldier Database Index gives his enlistment at Vincennes on 28 January 1865 and discharge on 17 October 1865 (index only).',
     'credit': 'Find a Grave memorial 113191874; headstone photographs in research/boyer/evidence_browse/.', 'featured': True},
    {'id': 'a_fichier_origine_etienne_boyer', 'title': 'Fichier Origine fiche 16005 — Étienne Boyer / Lafontaine / Le Bouvier, Fontaine-Milon (Anjou), son of Claude Le Bouvier and Sébastienne Raveneau',
     'date': 'fiche read 25 December 2026', 'place': 'Fontaine-Milon, Anjou, France', 'kind': 'record',
     'image': 'assets/docs/fichier_origine_16005_etienne_boyer.jpg', 'thumb': 'assets/thumbs/fichier_origine_16005_etienne_boyer.jpg',
     'personIds': ['I048', 'I062', 'I063', 'I088', 'I089'], 'sourceId': 'X199',
     'transcription': 'Fichier Origine 16005 — BOYER / LAFONTAINE / LE BOUVIER, Étienne; origin Fontaine-Milon, 49139, Maine-et-Loire; born c. 1636; died Québec (Hôtel-Dieu) 3 October 1700; soldier of the régiment de Carignan-Salières, compagnie La Fouille, arrived 1665; married Marie-Thérèse Viel, 26 October 1671, Québec (Notre-Dame); father Claude LE BOUVIER (boucher), mother Sébastienne RAVENEAU; maternal grandparents Gilles RAVENEAU and Marguerite FRANÇOYS; father buried 20 November 1637. Cites DGFQ p. 161; DGFC vol. 1 p. 84, vol. 2 p. 443.',
     'translation': 'Transcribed from the French fiche; this is a research compilation (transcription), not the original parish register image.',
     'language': 'French (web fiche); English summary',
     'context': 'Fichier Origine (Fédération québécoise des sociétés de généalogie / Fédération française de généalogie), fiche 16005 read at fichierorigine.com on 25 December 2026; 11 other fiches were read in the same pass (X199). The fiche cites published compilations (DGFQ/Jetté, DGFC); the original acts were not viewed.',
     'credit': 'fichierorigine.com, fiche 16005; screenshot in research/deep-ancestry/evidence_browse/fichier_origine_16005_etienne_boyer.png.', 'featured': False},
    {'id': 'a_mi_death_1940_anna_goldstein', 'title': 'Michigan Certificate of Death — Anna (Hannah) Goldstein, 19 May 1940, Providence Hospital, Detroit; State File 265265, Local File 5717 (file 005362053_02118)',
     'date': 'died 19 May 1940; image read 25 December 2026', 'place': 'Detroit, Wayne County, Michigan', 'kind': 'record',
     'image': 'assets/docs/mi_death_1940_anna_goldstein.jpg', 'thumb': 'assets/thumbs/mi_death_1940_anna_goldstein.jpg',
     'personIds': ['M_HannahG', 'M_David', 'M_RoseJak', 'M_MordechaiDavid'], 'sourceId': 'X201',
     'transcription': 'Anna Goldstein; died 19 May 1940, Providence Hospital, Detroit; usual residence 3338 Calvert, Detroit; “In this community 19 years”; married; husband Israel Goldstein, age 61; born 10 July 1883, Poland; housewife; father David Jacobs (born Poland); mother’s maiden name Rose Prumnicki (born Poland); informant Dr. David S. Morton, 15336 Virginia Park; burial Hebrew, Clover Hill, 21 May 1940, Lewis Bros.; cause chronic myocarditis and acute peritonitis after an operation 13 May 1940 for cholelithiasis and cholecystitis; filed 20 May 1940; State File 265265, Local File 5717; attending physician Dr. David S. Morton, 8062 Twelfth.',
     'translation': '',
     'language': 'English (typed form with handwritten entries)',
     'context': 'Archives of Michigan, Death Certificates 1897–1952 (Preservica), digital file 005362053_02118, IO_f2066d86-aeee-4848-b788-acf8bee94235. Primary certificate image read directly. Adds Hannah’s mother’s maiden name Rose Prumnicki and confirms father “David Jacobs” (Mordechai David); the informant and attending physician is her son Dr. David G. Morton (written S.).',
     'credit': 'Archives of Michigan, Death Certificates 1897–1952, digital file 005362053_02118; image in research/morton/evidence_browse/.', 'featured': True},
    {'id': 'a_mi_death_1948_abraham_jakubowitz', 'title': 'Michigan Certificate of Death — Abraham Jakubowitz, 21 August 1948, 4226 Buena Vista, Detroit; State File 384007, Local File 10163 (file 005362502_02011)',
     'date': 'died 21 August 1948; image read 25 December 2026', 'place': 'Detroit, Wayne County, Michigan', 'kind': 'record',
     'image': 'assets/docs/mi_death_1948_abraham_jakubowitz.jpg', 'thumb': 'assets/thumbs/mi_death_1948_abraham_jakubowitz.jpg',
     'personIds': ['M_Abraham', 'M_Dora', 'M_David', 'M_RoseJak', 'M_MordechaiDavid'], 'sourceId': 'X202',
     'transcription': 'Abraham Jakubowitz; died 21 August 1948, 10:30 p.m., 4226 Buena Vista, Detroit; “In this community 42 yrs.”; married; wife Dora, age 69; born 15 December 1878, Poland; retired; father Morris Jakubowitz (born Poland); mother’s maiden name “Rose ?” (born Poland); informant Mrs. Louis Davis, 15769 Turner; burial Oakland County, cemetery Machpelah, 22 August 1948; funeral director Ira Kaufman, 9419 Dexter; cause coronary thrombosis, carcinoma of cecum, diabetes mellitus; filed 21 August 1948; State File 384007, Local File 10163; attending physician Dr. David [G./S.] Morton, 16901 W. McNichols.',
     'translation': '',
     'language': 'English (typed form with handwritten entries)',
     'context': 'Archives of Michigan, Death Certificates 1897–1952 (Preservica), digital file 005362502_02011, IO_7b0a6531-72b4-4da2-af63-54157e935851. Primary certificate image read directly. Confirms death on 21 August 1948 (burial 22 August), parents Morris Jakubowitz and “Rose ?”, and burial at Machpelah, Oakland County.',
     'credit': 'Archives of Michigan, Death Certificates 1897–1952, digital file 005362502_02011; image in research/morton/evidence_browse/.', 'featured': True},
    {'id': 'a_mi_death_1943_israel_goldstein', 'title': 'Michigan Certificate of Death — Israel Goldstein, 14 September 1943, 11354 North Martindale, Detroit; Local File 11560 (file 005362076_00535)',
     'date': 'died 14 September 1943; image read 25 December 2026', 'place': 'Detroit, Wayne County, Michigan', 'kind': 'record',
     'image': 'assets/docs/mi_death_1943_israel_goldstein.jpg', 'thumb': 'assets/thumbs/mi_death_1943_israel_goldstein.jpg',
     'personIds': ['M_Israel', 'M_MosheAharon', 'M_SarahG', 'M_HannahG'], 'sourceId': 'X203',
     'transcription': 'Israel Goldstein; died 14 September 1943, 11 p.m., 11354 North Martindale, Detroit; usual residence 3338 Calvert, Detroit; “In this community 23 yrs.”; married; wife Rebecca Krasner [or Krasnow], age 60; born 10 September 1879 [certificate; conflicts with gravestone/JRI 1873], age 64 yrs 0 mos 4 days, Poland; occupation Baker; father Moses Aaron Goldstein (born Poland); mother’s maiden name “Sarah Malamud” [handwriting uncertain; Preservica metadata says unknown]; informant Arthur Goldstein, 3309 Calvert; burial Hebrew, Workmen’s Circle, 16 September 1943, Lewis Bros.; cause coronary thrombosis; filed 16 September 1943; Local File 11560; State File 3120?3 (faint).',
     'translation': '',
     'language': 'English (typed form with handwritten entries)',
     'context': 'Archives of Michigan, Death Certificates 1897–1952 (Preservica), digital file 005362076_00535, IO_881716bb-7e67-4e2e-b1f2-e6f83fdc210e. Primary certificate image read directly. The certificate gives 1879 instead of 1873 (kept as an error), names a wife Rebecca Krasner/Krasnow (probably a second marriage after Hannah’s 1940 death), and gives the burial as Workmen’s Circle Cemetery, conflicting with Find a Grave’s Clover Hill Park Cemetery (kept unresolved).',
     'credit': 'Archives of Michigan, Death Certificates 1897–1952, digital file 005362076_00535; image in research/morton/evidence_browse/.', 'featured': True},
    {'id': 'a_djn_1943_israel_goldstein_obituary', 'title': 'Detroit Jewish News, 24 September 1943, p. 15 — obituary of Israel Goldstein, owner of Goldstein’s Bakery on Dexter Blvd.',
     'date': '24 September 1943; viewed 25 December 2026', 'place': 'Detroit, Michigan', 'kind': 'record',
     'image': 'assets/docs/djn_1943-09-24_p15_israel_goldstein_obituary.jpg', 'thumb': 'assets/thumbs/djn_1943-09-24_p15_israel_goldstein_obituary.jpg',
     'personIds': ['M_Israel', 'M_HannahG', 'M_David'], 'sourceId': 'X204',
     'transcription': 'Israel Goldstein, owner of Goldstein’s Bakery on Dexter Blvd., was buried in Workmen’s Circle Cemetery, Sept. 16 after services at Lewis Bros. Chapel. Rabbis Moses Fischer and Weiss officiated. He died on Sept. 14. Survivors are his wife, Rebecca; Jonas, Arthur, Seymour, Capt. David G. Morton, Herman, Carl and Morton, sons; Mrs. Harry Jacobs, daughter.',
     'translation': '',
     'language': 'English',
     'context': 'Bentley Historical Library, University of Michigan, Detroit Jewish News digital archive, djn.1943.09.24.001/15 (page image and OCR read). Names the bakery on Dexter Blvd., confirms “Capt. David G. Morton” as a son, names the wife at death as Rebecca, and calls the cemetery Workmen’s Circle — the same as the death certificate, but conflicting with Find a Grave’s Clover Hill Park (kept unresolved).',
     'credit': 'Bentley Historical Library, Detroit Jewish News, 24 September 1943, p. 15; page image in research/morton/evidence_browse/.', 'featured': False},
    {'id': 'a_djn_1948_abraham_jakubowitz_obituary', 'title': 'Detroit Jewish News, 27 August 1948, p. 14 — obituary of Abraham Jakubowitz; names siblings Mrs. D. Brame of Toledo and M. A. Jacobs of New York',
     'date': '27 August 1948; viewed 25 December 2026', 'place': 'Detroit, Michigan', 'kind': 'record',
     'image': 'assets/docs/djn_1948-08-27_p14_abraham_jakubowitz_obituary.jpg', 'thumb': 'assets/thumbs/djn_1948-08-27_p14_abraham_jakubowitz_obituary.jpg',
     'personIds': ['M_Abraham', 'M_Dora', 'M_Goldie'], 'sourceId': 'X205',
     'transcription': 'ABRAHAM JAKUBOWITZ, 4226 Buena Vista, died Aug. 21. Services were held at Kaufman Chapel with Rabbi Louis Goldman officiating. He is survived by his wife, Dora; three sons, Samuel, Alfred of Los Angeles, Maury Jacobs of New York; four daughters, Mrs. David Morton, Mrs. Louis Davis, Mrs. Albert Mankoff, Mrs. Eddy Gelberg; a sister, Mrs. D. Brame of Toledo; one brother, M. A. Jacobs of New York. Interment, Machpelah Cemetery.',
     'translation': '',
     'language': 'English',
     'context': 'Bentley Historical Library, University of Michigan, Detroit Jewish News digital archive, djn.1948.08.27.001/14 (page image and OCR read). Confirms death on 21 August (not 22), Machpelah interment and the children’s names, and names two otherwise unknown siblings of Abraham — Mrs. D. Brame of Toledo and M. A. Jacobs of New York (leads only, not added as people). Hannah Goldstein, d. 1940, is not named.',
     'credit': 'Bentley Historical Library, Detroit Jewish News, 27 August 1948, p. 14; page image in research/morton/evidence_browse/.', 'featured': False},
]
for _a in _new_artifacts:
    if _a['id'] not in _existing_artifact_ids:
        artifacts.append(_a)

# small context update on Winifred's marriage artifact
try:
    _upd_artifact('a_winifred_lipscombe_fix_marriage_1926',
        context='King County marriage certificate 97094, filed 30 July 1926: Leo Fix and Winifred Geraldine Lipscombe married at Highland Park M.E. Church on 25 July 1926, witnesses Charles Lipscombe and Sarah Anne Lipscombe, officiant William C. Bowman. Winifred died on 26 December 1955 and is buried with Leo Fix (1902–1988) under a shared marker at Evergreen-Washelli Memorial Park, Seattle (Find a Grave 25172035 / 25172011, photograph read).')
except SystemExit:
    pass

# ===========================================================================
# 7. Events: update existing and add new
# ===========================================================================
_set_event('e_etienne_born',
    body='Étienne Boyer dit Lafontaine (also Le Bouvier) is born about 1636 at Fontaine-Milon, Anjou, to Claude Le Bouvier, a butcher (boucher), and Sébastienne Raveneau; his maternal grandparents are Gilles Raveneau and Marguerite Françoys. Verified against Fichier Origine fiche 16005 (transcription; original act not viewed). He would sail to New France and found the Boyer line in North America.',
    sourceIds=['S33', 'S35', 'S36', 'X199'], personIds=['I048', 'I062', 'I063', 'I088', 'I089'])
_set_event('e_john_wolfville_1871',
    body='An Ancestry 1871 Canada census index row (record 489458, image 4396322_00255, paywalled and not viewed) reads John Hancock, Wolfville, Kings, Nova Scotia, birth year 1859, birthplace Nova Scotia. No Nova Scotia baptism was seen. Kenneth S. Paulsen’s Salzmann/Salsman genealogy lists only three children of Marie Catherine Salsman and Thomas Tyley Hancock (Sidney Tyley, Ann Maria, Charles Albert) and omits John — a caution on the family-tree attribution, not a disproof. Automated Genealogy was blocked by a SafeLine WAF challenge.',
    sourceIds=['X46', 'X189'])
_set_event('e_marshall_mackin',
    year=1865, date='1860s–1914',
    body='Christian Marshall, a cooper born at Wingen, Alsace, on 9 June 1841 and son of François Charles Marsal and Françoise Schantz, and Catherine Mackin, an Irish immigrant, raise their family at Waterloo, Seneca County, New York. Their daughter Mary Catherine Marshall is born in 1873. The headstone they share at Saint Mary’s Cemetery, Waterloo (image viewed), reads “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914,” settling Christian’s death on 16 November 1899 at Waterloo. Catherine’s 1914 obituary clipping names her surviving daughter “Mrs. Henry Nunnold, of Detroit” and calls Catherine the widow of Christian Marshall; SS-5 extracts for Mary Catherine Nunnold and her brother Frederick G. Marshall name the same parents. The parentage is proved at the level of derivative/transcribed records and two images viewed; the original SS-5 images, the 1880 census page and the St Mary’s registers have not been viewed.',
    sourceIds=['S11', 'S59', 'S61', 'S62', 'X190', 'X191', 'X192', 'X200'],
    personIds=['I018', 'I019', 'I011', 'I027', 'I028'], confidence='medium-high',
    image='assets/docs/marshall_mackin_headstone_waterloo.jpg')
_set_event('e_sarah_lipscombe_death',
    body='Sarah Ann Burgess Lipscombe dies at 8051 19th N.E., Seattle, on 22 August 1945, her seventy-fifth birthday, after 38 years in Washington; her informant was “Family Records” and she was removed by A. A. Wright & Son to Washelli (Evergreen-Washelli) on 27 August 1945. Her headstone at Evergreen-Washelli reads “Sarah Ann Lipscombe / 1870 1945” and lists her son Jack Wilfred Lipscombe (1914–2008) among her children (Find a Grave 25172102).',
    sourceIds=['X72', 'X188', 'X186', 'X187'])
_set_event('e_charles_lipscombe_death',
    body='Charles Bromes (“Bromer”) Lipscombe dies in Seattle on 2 March 1953, aged 83, at 8523 12th N.W., and is removed by A. A. Wright & Son to Washelli (Evergreen-Washelli). His headstone there reads “Charles B. Lipscombe / 1869 1953” and lists his son Jack Wilfred Lipscombe (1914–2008) among his children (Find a Grave 25172071). His four children were Florence Maud, Winifred Geraldine, Violet May and Jack Wilfred.',
    sourceIds=['X71', 'X188', 'X186', 'X187'])
_set_event('e_1940_hannah_goldstein_death',
    title='Hannah Jacobs Goldstein dies at Providence Hospital, Detroit',
    body='Hannah (Anna) Goldstein, born Chana Jakubowicz on 10 July 1883 in Kraszewice, Poland, dies at Providence Hospital, Detroit, on 19 May 1940, aged 56 years 10 months 9 days, after a cholecystectomy on 13 May 1940 (chronic myocarditis and acute peritonitis). Her usual residence was 3338 Calvert; she had been in the community 19 years. The certificate names her husband Israel Goldstein (age 61), her father David Jacobs (anglicised for Mordechai David), her mother Rose Prumnicki (a new name), and her burial on 21 May 1940 at Clover Hill through Lewis Bros. Her son Dr. David S. [G.] Morton, 15336 Virginia Park, was informant and attending physician.',
    sourceIds=['X201', 'X33', 'X83', 'X85', 'X75', 'X76', 'X208'],
    personIds=['M_HannahG', 'M_Israel', 'M_David'], confidence='high',
    image='assets/docs/mi_death_1940_anna_goldstein.jpg')
_set_event('e_1943_israel_goldstein_death',
    body='Israel Goldstein (Goldsztaejn), born in Piotrków Trybunalski on 10 September 1873 to Moshe Aaron and Sarah Goldstein, dies in Detroit on 14 September 1943 at 11354 North Martindale, aged 64 per his death certificate (which gives his birth as 1879, an error). His ordinary residence was 3338 Calvert and he had been in the community 23 years; he was a baker. The certificate names his father Moses Aaron Goldstein and mother “Sarah Malamud” (uncertain reading), his wife at death Rebecca Krasner [or Krasnow], age 60, his informant Arthur Goldstein of 3309 Calvert, and burial at Workmen’s Circle Cemetery on 16 September 1943 through Lewis Bros. His Detroit Jewish News obituary of 24 September 1943 calls him owner of Goldstein’s Bakery on Dexter Blvd. and names “Capt. David G. Morton” among his sons; it also names his wife Rebecca. Find a Grave places his headstone at Clover Hill Park Cemetery — a conflict with the certificate and obituary kept unresolved. His children kept Goldstein, took Morton, or became Gould.',
    sourceIds=['X203', 'X204', 'X33', 'X83', 'X85', 'X86', 'X208'],
    personIds=['M_Israel', 'M_MosheAharon', 'M_SarahG', 'M_HannahG', 'M_David'], confidence='high',
    image='assets/docs/mi_death_1943_israel_goldstein.jpg')
_set_event('e_1948_abraham_jakubowitz_death',
    date='21 August 1948',
    title='Abraham Jakubowitz dies in Detroit',
    body='Abraham Jakubowitz, born in Poland on 15 December 1878 and father of Goldie Jakubowitz Morton, dies at 4226 Buena Vista, Detroit, on 21 August 1948 at 10:30 p.m., aged 69 years 8 months 6 days, after 42 years in the community. His death certificate names his father Morris Jakubowitz and his mother only as “Rose ?” (maiden name unknown to the informant), his wife Dora, informant Mrs. Louis Davis, attending physician Dr. David [G./S.] Morton, and burial at Machpelah, Oakland County, on 22 August 1948 via Ira Kaufman (Find a Grave’s 22 August is the burial date). His Hebrew stone reads Avraham ben R’ Mordechai David. His Detroit Jewish News obituary of 27 August 1948 names his children and two siblings: a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York. He is probably the brother of Hannah Goldstein (probable, strong; no single record states it).',
    sourceIds=['X202', 'X205', 'X33', 'X84', 'X85', 'X86', 'X208'],
    personIds=['M_Abraham', 'M_Dora', 'M_Goldie', 'M_RoseJak', 'M_MordechaiDavid'], confidence='high',
    image='assets/docs/mi_death_1948_abraham_jakubowitz.jpg')

_new_events = [
    {'id': 'e_hancock_1950_census', 'year': 1950, 'date': '12–13 April 1950',
     'title': 'The Hancocks in the 1950 census: Sidney, Violet, Robert and the Zieglers',
     'body': 'The 1950 census sheet for Seattle, ED 40-59, house 107 (read on the original image), records Sidney Hancock, 51, married, born 1899 Montana, a contractor in painting working 45 hours; Violet Hancock, 51, born 1899 England, doing bookkeeping for a mail-order house for 40 hours and recorded as a citizen; their son Robert Hancock, 16, born 1934 Washington; their married daughter Jacqueline Ziegler, 19, born 1931 Washington, a statistical clerk for a telephone company; and her husband Ernest Ziegler, 21, born in Michigan. There is no John Hancock child in the household. The sheet marks Jacqueline’s sex “M” and indexes her as a son while the relationship column reads daughter — recorded as an enumerator/index inconsistency. The 1940 index had listed daughter Jacqueline A. and son Robert F. (conflict with “Robert S.” on the 1956 marriage record).',
     'placeId': 'seattle', 'personIds': ['H_Sidney', 'H_Violet', 'H_Robert'], 'sourceIds': ['X184', 'X185'],
     'line': 'hancock', 'image': 'assets/docs/hancock_1950_census_ed40-59_household.jpg', 'confidence': 'high'},
    {'id': 'e_jack_lipscombe_birth', 'year': 1914, 'date': '3 July 1914',
     'title': 'Jack Wilfred Lipscombe is born in Seattle — the fourth child of Charles and Sarah',
     'body': 'Jack Wilfred Lipscombe is born in Seattle on 3 July 1914 to Charles Bromes Lipscombe and Sarah Ann Burgess, the younger brother of Florence, Winifred and Violet. The 1920 census lists him as their son aged about five. His published obituary and Find a Grave memorial 91538809 name his parents (Charles Bromer and Sarah Ann Burgess Lipscombe), his marriage to Betty Jo Howard on 29 July 1946, his service as an Army Air Forces glider pilot and instructor, his career with Boeing and Texaco from 1953, and his death on 8 February 2008. The 1930 census index birth year of about 1925 conflicts with 1914 and is treated as an indexing error.',
     'placeId': 'seattle', 'personIds': ['H_Jack', 'H_Charles', 'H_Sarah'], 'sourceIds': ['X186', 'X187'],
     'line': 'hancock', 'image': '', 'confidence': 'high'},
    {'id': 'e_jack_lipscombe_death', 'year': 2008, 'date': '8 February 2008',
     'title': 'Jack Wilfred Lipscombe dies and is buried at Austin, Texas',
     'body': 'Jack Wilfred Lipscombe, born in Seattle on 3 July 1914, dies on 8 February 2008 aged 93 and is buried in Section 1 of Austin Memorial Park Cemetery, Austin, Travis County, Texas. His headstone reads “1st Lt US Army Air Forces / World War II / Glider Pilot.” His parents’ headstones at Evergreen-Washelli, Seattle (Find a Grave 25172071 and 25172102), list him among their children.',
     'placeId': 'austin', 'personIds': ['H_Jack'], 'sourceIds': ['X187', 'X188'],
     'line': 'hancock', 'image': '', 'confidence': 'high'},
    {'id': 'e_winifred_fix_death', 'year': 1955, 'date': '26 December 1955',
     'title': 'Winifred Geraldine Lipscombe Fix dies in Seattle',
     'body': 'Winifred Geraldine Lipscombe, born at Mile End, London, on 7 September 1895 and married to Leo Fix in King County in 1926, dies in the Seattle area on 26 December 1955 aged 60 and is buried with Leo Fix (1 July 1902 – 16 September 1988) under one shared bronze marker at Evergreen-Washelli Memorial Park, Seattle: “Leo Fix / July 1, 1902 – Sept. 16, 1988 / Winifred G. Fix / Sept. 7, 1895 – Dec. 26, 1955” (Find a Grave 25172035 and 25172011, photograph read).',
     'placeId': 'seattle', 'personIds': ['H_Winifred'], 'sourceIds': ['X188', 'X73'],
     'line': 'hancock', 'image': 'assets/docs/lipscombe_fix_winifred_leo_marker.jpg', 'confidence': 'high'},
    {'id': 'e_nunnold_marshall_marriage', 'year': 1900, 'date': '26 June 1900',
     'title': 'Henry B. Nunnold marries Mary Catherine Marshall at Rochester',
     'body': 'Henry B. Nunnold, born at Rochester in 1870 to Henry Nunnold (1841–1896) and Mary A. Schneider, marries Mary Catherine Marshall, born at Waterloo in 1873 to Christian Marshall and Catherine Mackin, at Rochester, Monroe County, New York, on 26 June 1900. The date comes from the Merkel family tree and is consistent with New York State Marriage Index entries for both Mary C. Marshall and Henry B. Nunnold at Rochester (index rows only; the certificate was not viewed). They moved to Wayne County, Michigan by 1910 and to Toledo, Ohio by 1920.',
     'placeId': 'rochester', 'personIds': ['I010', 'I011'], 'sourceIds': ['X192', 'X194', 'X195', 'X190', 'X191'],
     'line': 'boyer', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_harold_nunnold_birth', 'year': 1902, 'date': '4 November 1902',
     'title': 'Harold W. Nunnold is born — probably a son of Henry B. and Mary Catherine',
     'body': 'Harold W. Nunnold is born on 4 November 1902 in Michigan according to the Michigan birth index, where the parents’ names are masked (five letters for the father, nine for the mother, compatible with Henry and Catherine). The Ohio death index gives New York as his birthplace — a conflict kept. His 1920 census row is in Toledo Ward 12, three record numbers from Henry B. Nunnold; his Army service from 22 September 1920 to 21 September 1921 matches the dates of Henry’s son Austin G. Nunnold. He died in Toledo on 28 July 1982. The parentage is probable (medium-high), not proved; the birth-record image and his 1982 obituary have not been viewed.',
     'placeId': '', 'personIds': ['I_HaroldNunnold', 'I010', 'I011'], 'sourceIds': ['X195', 'X196'],
     'line': 'boyer', 'image': '', 'confidence': 'medium'},
    {'id': 'e_charles_boyer_civil_war', 'year': 1865, 'date': '28 January 1865',
     'title': 'Charles Boyer enlists in Company C, 143rd Indiana Infantry',
     'body': 'Charles Boyer, born at Vincennes on 30 October 1831, enlists at Vincennes, Indiana, on 28 January 1865 in Company C, 143rd Indiana Infantry, and is discharged on 17 October 1865 (Indiana Civil War Soldier Database Index, index only). His government headstone at Mount Calvary Cemetery, Vincennes, reads “Charles Boyer / Co. C. / 143rd Ind. Inf.” (image viewed); it carries no dates.',
     'placeId': 'vincennes', 'personIds': ['I012'], 'sourceIds': ['X198', 'X197'],
     'line': 'boyer', 'image': 'assets/docs/charles_boyer_civil_war_headstone_1887.jpg', 'confidence': 'medium-high'},
    {'id': 'e_charles_boyer_death', 'year': 1887, 'date': '15 September 1887',
     'title': 'Charles Boyer dies at Vincennes and is buried at Mount Calvary',
     'body': 'Charles Boyer, born at Vincennes on 30 October 1831 and a Civil War veteran of Company C, 143rd Indiana Infantry, dies at Vincennes, Knox County, Indiana, on 15 September 1887 and is buried at Mount Calvary Cemetery under a government stone reading “Charles Boyer / Co. C. / 143rd Ind. Inf.” The death date and place come from Find a Grave 113191874, sourced to the 1975 “Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five”; no civil death record or church burial register has been viewed, and the earlier FamilySearch estimate of 1873–1880 is superseded. His parents Gabriel Boyer and Archange Metay remain probable only; two Vincennes census entries for other Charles Boyers (1880, 1900) are not attached.',
     'placeId': 'vincennes', 'personIds': ['I012', 'I008'], 'sourceIds': ['X197', 'X198', 'S06'],
     'line': 'boyer', 'image': 'assets/docs/charles_boyer_civil_war_headstone_1887.jpg', 'confidence': 'medium-high'},
    {'id': 'e_mary_catherine_nunnold_birth', 'year': 1916, 'date': '18 September 1916',
     'title': 'Mary Catherine Nunnold is born in Detroit',
     'body': 'Mary Catherine Nunnold, daughter of Henry B. Nunnold and Mary Catherine Marshall, is born on 18 September 1916 in Detroit, Wayne County, Michigan, according to her SSA NUMIDENT/SS-5 extract (the Ohio death index also gives Michigan as her birthplace). She married Paul Joseph Boyer in Lucas County, Ohio, on 7 October 1939 and died in Toledo on 5 August 2001.',
     'placeId': 'detroit', 'personIds': ['I007', 'I010', 'I011'], 'sourceIds': ['X192', 'X195'],
     'line': 'boyer', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_urbain_tessier_born', 'year': 1626, 'date': '10 February 1626',
     'title': 'Urbain Tessier dit Lavigne is baptized at Breil, Anjou',
     'body': 'Urbain Tessier dit Lavigne is baptized on 10 February 1626 at Breil (Notre-Dame) in Anjou (now Maine-et-Loire), the son of Arthur Tessier, a carpenter (charpentier), and Jeanne Mesme (buried at Château-la-Vallière on 13 March 1648). A sawyer (scieur de long), he arrived in New France in 1648, married Marie Archambault at Québec on 28 September 1648, and died at Montréal on 21 March 1689. Verified against Fichier Origine fiche 243904 (transcription; original act not viewed). He was the father of Agnès Tessier dite Lavigne.',
     'placeId': 'anjou', 'personIds': ['I099', 'I_ArthurTessier', 'I_JeanneMesme'], 'sourceIds': ['X199', 'S49'],
     'line': 'boyer', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_pierre_you_death', 'year': 1718, 'date': '28 August 1718',
     'title': 'Pierre You de La Découverte dies at Montréal',
     'body': 'Pierre You de La Découverte, born about 1655 at La Rochelle to Pierre You (maçon and tailleur de pierre) and Renée Turcot, died at Montréal (Notre-Dame) on 28 August 1718 according to Fichier Origine fiche 350142 (transcription; original act not viewed). An earlier WikiTree-derived note put his death at La Rochelle — the conflict is kept. A sergeant of the Québec garrison, associate of La Salle on the 1682 Mississippi expedition and partner of Élisabeth, a Miami/Wea woman, he married Madeleine Just at Montréal on 19 April 1697.',
     'placeId': 'montreal', 'personIds': ['I076', 'I_PierreYouPere', 'I_ReneeTurcot'], 'sourceIds': ['X199', 'S55', 'S54'],
     'line': 'boyer', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_goldstein_czestochowa_marriage_1901', 'year': 1901, 'date': '1901',
     'title': 'Israel Goldsztejn and Chana Jakubowicz marry at Częstochowa (marriage act 51)',
     'body': 'JRI-Poland’s index of Częstochowa registers (1826–1914) records the marriage in 1901, act 51, of GOLDSZTEJN Izrajel and JAKUBOWICZ Chana — locating the marriage at Częstochowa and confirming Hannah’s maiden name (index rows only; the act image was not viewed and no parents are shown in the index). The same index has birth rows for their children: Jonas (1902, act 111), Abram Icyk (1905, act 245), Szyia (1906, act 35), Mordka Dawid (1907, act 587), Chaim (1910, act 166) and Sura Rojza (1912, act 96); the indexed register ends in 1914, so there is no row for Carl or Morris. The 1901 marriage act should name Hannah’s parents and is the key record for testing the Hannah–Abraham sibling link.',
     'placeId': 'czestochowa', 'personIds': ['M_Israel', 'M_HannahG'], 'sourceIds': ['X207', 'X33', 'X86'],
     'line': 'morton', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_herman_goldstein_death_1949', 'year': 1949, 'date': '13 November 1949',
     'title': 'Herman Goldstein dies in Detroit',
     'body': 'Herman Goldstein, born at Częstochowa on 28 March 1910 (JRI-Poland birth act 166, Chaim), son of Israel and Hannah Goldstein, dies in Detroit on 13 November 1949 at 4211 Richton, aged 39. His Detroit Jewish News obituary (18 November 1949, p. 22) records funeral services at Lewis Bros. and burial at Workmen’s Circle Cemetery, and names his wife Betty and sons David and Herschel, his brothers Joe, Arthur, Seymour, Dave, Carl and Morris, and his sister Mrs. Harry Jacobs.',
     'placeId': 'detroit', 'personIds': ['M_Herman', 'M_Israel', 'M_HannahG'], 'sourceIds': ['X206', 'X207', 'X33'],
     'line': 'morton', 'image': '', 'confidence': 'medium-high'},
    {'id': 'e_dora_jakubowitz_death_1964', 'year': 1964, 'date': '12 August 1964',
     'title': 'Dora Jakubowitz dies in Detroit',
     'body': 'Dora Zyslja Birencholc Jakubowitz, born at Szczekociny on 29 May 1876 (JRI-Poland birth act 50) and widow of Abraham Jakubowitz, dies at 11501 Petoskey, Detroit, on 12 August 1964. Her Detroit Jewish News obituary (14 August 1964, p. 46) names her children: sons Samuel, Alfred and Maury Jacobs; daughters Mrs. David (Goldie) Morton, Mrs. Louis (Sara) Davis and Mrs. Victor (Mollie) Gelber; and 13 grandchildren and 10 great-grandchildren.',
     'placeId': 'detroit', 'personIds': ['M_Dora', 'M_Abraham'], 'sourceIds': ['X206', 'X33', 'X84'],
     'line': 'morton', 'image': '', 'confidence': 'high'},
    {'id': 'e_rose_mankoff_death_1954', 'year': 1954, 'date': '12 August 1954',
     'title': 'Rose J. Mankoff dies in Detroit',
     'body': 'Rose J. Mankoff, daughter of Abraham Jakubowitz and Dora Zyslja Birencholc and sister of Goldie Jakubowitz Morton, dies at 18491 Lauder, Detroit, on 12 August 1954. Her Detroit Jewish News obituary (20 August 1954, p. 19) records services at Ira Kaufman Chapel and names her husband Albert, sons Howard and Daniel, her mother Mrs. Dora Jacobs, and three brothers and three sisters.',
     'placeId': 'detroit', 'personIds': ['M_RoseJ', 'M_Dora', 'M_Abraham'], 'sourceIds': ['X206', 'X33'],
     'line': 'morton', 'image': '', 'confidence': 'medium-high'},
]
_existing_event_ids = {e['id'] for e in events}
for _e in _new_events:
    if _e['id'] not in _existing_event_ids:
        events.append(_e)

# ===========================================================================
# 8. Places: new Austin; updates to existing places
# ===========================================================================
places.append({
    'id': 'austin', 'name': 'Austin', 'modernName': 'Austin, Travis County, Texas, USA',
    'lat': 30.2672, 'lng': -97.7431, 'dates': '2008',
    'summary': 'Where Jack Wilfred Lipscombe (3 July 1914 – 8 February 2008), the fourth child of Charles and Sarah Lipscombe of Seattle, died and is buried in Section 1 of Austin Memorial Park Cemetery.',
    'history': 'Jack Wilfred Lipscombe was born in Seattle on 3 July 1914, the younger brother of Florence, Winifred and Violet. He attended Highline High School and played football at the University of Washington; in the Second World War he served in the U.S. Army Air Forces as a flight instructor and glider pilot (1st Lt). He worked as a Boeing engineer and was hired by Texaco in 1953, settling in Austin, Texas. He married Betty Jo Howard (1926–2022) on 29 July 1946. He died on 8 February 2008 aged 93 and is buried in Section 1 of Austin Memorial Park Cemetery (Find a Grave 91538809).',
    'personIds': ['H_Jack'], 'eventIds': ['e_jack_lipscombe_death'], 'image': ''
})

_pl = _place('seattle')
_pl['history'] = _pl.get('history', '') + ' The browser re-pass of 25 December 2026 adds the 1950 census sheet for Sidney and Violet Hancock at house 107, ED 40-59: Sidney, 51, born 1899 Montana, contractor in painting; Violet, 51, born 1899 England, bookkeeping for a mail-order house and a citizen; son Robert, 16, born 1934 Washington; married daughter Jacqueline Ziegler, 19, born 1931 Washington, a telephone-company statistical clerk, with her husband Ernest Ziegler, 21, born Michigan — and no John Hancock child. Jacqueline’s sex is marked “M” on the sheet while her relationship is daughter (an enumerator/index inconsistency). Winifred Geraldine Lipscombe Fix died on 26 December 1955 and is buried with Leo Fix under a shared marker at Evergreen-Washelli Memorial Park, where Charles B. and Sarah Ann Lipscombe also lie (Find a Grave 25172071, 25172102, 25172035, 25172011). Charles and Sarah’s son Jack Wilfred Lipscombe (1914–2008), born in Seattle, is listed on their headstones and is buried at Austin, Texas.'
_pl['summary'] = 'Puget Sound home of the Hancocks, Lipscombes and Justuses: the 1926 and 1956 marriages, the Lipscombe family from 1910 and their Evergreen-Washelli graves, the Hancock household at ED 40-59 house 107 in the 1950 census, the Justus household at 2827 30th Ave W in 1950 (frozen-foods proprietors), George Justus’s cedar-home business, and the Montessori school Madeleine founded.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['H_Jack', 'H_Winifred', 'H_Robert', 'H_Violet']))
_pl['eventIds'] = list(dict.fromkeys(list(_pl.get('eventIds', [])) + ['e_hancock_1950_census', 'e_winifred_fix_death', 'e_jack_lipscombe_birth']))

_pl = _place('waterloo')
_pl['summary'] = 'Seneca County village where Christian Marshall (Marsal), a cooper from Wingen in Alsace, and Catherine Mackin raised their family; the headstone they share at Saint Mary’s Cemetery gives Christian 9 June 1841 – 16 November 1899 and Catherine Mackin his wife 1847–1914, and Catherine’s 1914 obituary names their daughter Mrs. Henry Nunnold of Detroit.'
_pl['history'] = _pl.get('history', '') + ' The 25 December 2026 re-pass viewed the headstone photograph at Saint Mary’s Cemetery, Waterloo (Find a Grave 256898357): “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914.” It resolves Christian’s death as 16 November 1899 at Waterloo (not Wingen) and Catherine’s birth year as 1847 (an older memorial bio “circa 1838” conflicts; kept). Catherine’s 1914 obituary clipping (image viewed) calls her the widow of Christian Marshall, “late of this village,” and names her surviving children: Mrs. Henry Nunnold of Detroit, Mrs. Edgar Camp of New Haven, Conn., and five sons, Fred G., George L., John W., Charles A. and Leo Marshall. SS-5 extracts for Mary Catherine Nunnold and Frederick G. Marshall name Christian Marshall and Catherine Mackin as their parents. Geneanet trees (derivative) give Christian’s parents François Charles Marsal (1811–1887; died at Waterloo) and Françoise Schantz (b. 1810).'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['I018', 'I019', 'I011', 'I027', 'I028']))
_pl['eventIds'] = list(dict.fromkeys(list(_pl.get('eventIds', [])) + ['e_marshall_mackin']))
_pl['image'] = 'assets/docs/marshall_mackin_headstone_waterloo.jpg'

_pl = _place('rochester')
_pl['history'] = _pl.get('history', '') + ' Henry Nunnold (1841–1896) lies in Section F, Lot 98, Space 4N of Holy Sepulchre Cemetery, Rochester, in the same lot as Anna Maria Nunnold (1813 – 18 August 1896, Space 7N), whose memorial lists him as her son, and Mary A. Schneider Nunnold (1848 – 2 August 1932, Space 5N); his children Jacob Anthony, John Anthony, Mary Frances Brown, Theresa Maria and Carl/Charles Andrew lie there too. The probable sibling set in Rochester — Catherine Nunnold Kolb (1824–1882), Maria Nunnold Fuchs (1828–1882), Jacob Nunnold (1834–1888) and Peter Nunnold (1844–1875, Co. D, 54th New York Infantry) — matches the Hornbach/Neuhornbach family; the St. Joseph baptism (1870) of Peter’s son Louis states Peter was “from Neuhornbach, Pfalz, Bavaria.” No record names Henry’s father; the Merkel tree’s “John Nunnold & Anna Maria Dietrich” conflicts with the Find a Grave/Hornbach material and is kept unresolved. Henry B. Nunnold married Mary Catherine Marshall at Rochester on 26 June 1900 (derivative/index evidence), and their probable son Harold W. Nunnold was born on 4 November 1902.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['I010', 'I011', 'I016', 'I017', 'I026', 'I_CatherineNunnoldKolb', 'I_MariaNunnoldFuchs', 'I_JacobNunnold', 'I_PeterNunnold', 'I_HaroldNunnold']))
_pl['eventIds'] = list(dict.fromkeys(list(_pl.get('eventIds', [])) + ['e_nunnold_marshall_marriage', 'e_harold_nunnold_birth']))

_pl = _place('wingen')
_pl['history'] = _pl.get('history', '') + ' Two agreeing Geneanet member trees (derivative, medium) give François Charles Marsal as born at Wingen on 16 February 1811 (acte 4), son of Louis Marsal (1769–1848) and Marie Madeleine Kochert (1773–1846); he married Françoise Schantz (b. 28 January 1810, daughter of Jean-Georges Frédéric Schantz and Marguerite Dentzel) at Wingen on 22 September 1834 (acte 9), and died at Waterloo, Seneca County, New York, on 2 September 1887. The Wingen birth, marriage and death acts were not viewed; the archives67 link on one Geneanet page resolves to Kriegsheim, not Wingen.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['I027', 'I028', 'I018', 'I_MarsalLouis', 'I_MarsalMarieMadeleineKochert', 'I_MarsalJean', 'I_MarsalMarieFrancoiseEyband', 'I_KochertFrancoisCharles', 'I_KochertMarieMadeleineKoehler', 'I_SchantzLeonard', 'I_SchantzMargueriteBreuner', 'I032', 'I033', 'I038', 'I039']))

_pl = _place('vincennes')
_pl['history'] = _pl.get('history', '') + ' Charles Boyer (b. 30 October 1831, Vincennes) served in Company C, 143rd Indiana Infantry — enlisted at Vincennes on 28 January 1865, discharged 17 October 1865 (Indiana Civil War Soldier Database Index, index only) — and died at Vincennes on 15 September 1887; he is buried at Mount Calvary Cemetery under a government stone reading “Charles Boyer / Co. C. / 143rd Ind. Inf.” (no dates; death date from the 1975 Catholic Cemeteries Book Five via Find a Grave 113191874). His parents Gabriel Boyer and Archange Metay remain probable only. His brother John Baptist Boyer (1833–1867) lies in the same cemetery.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['I012', 'I008', 'I020', 'I021']))
_pl['eventIds'] = list(dict.fromkeys(list(_pl.get('eventIds', [])) + ['e_charles_boyer_civil_war', 'e_charles_boyer_death']))
_pl['image'] = 'assets/docs/charles_boyer_civil_war_headstone_1887.jpg'

_pl = _place('detroit')
_pl['history'] = _pl.get('history', '') + ' The 25 December 2026 re-pass read three original Michigan death certificates: Hannah (Anna) Goldstein died on 19 May 1940 at Providence Hospital, Detroit, residence 3338 Calvert, in community 19 years, parents David Jacobs (= Mordechai David) and Rose Prumnicki, buried Clover Hill on 21 May 1940; her son Dr. David S. [G.] Morton of 15336 Virginia Park was informant and attending physician. Israel Goldstein died on 14 September 1943 at 11354 North Martindale, residence 3338 Calvert, a baker, father Moses Aaron Goldstein, mother “Sarah Malamud” (uncertain), wife at death Rebecca Krasner/Krasnow, buried Workmen’s Circle on 16 September; his Detroit Jewish News obituary (24 September 1943) calls him owner of Goldstein’s Bakery on Dexter Blvd. and names “Capt. David G. Morton” among his sons. Abraham Jakubowitz died on 21 August 1948 at 4226 Buena Vista, in community 42 years, father Morris Jakubowitz, mother “Rose ?”, buried Machpelah, Oakland County, on 22 August; his obituary (27 August 1948) names children and two siblings, Mrs. D. Brame of Toledo and M. A. Jacobs of New York. Herman Goldstein (d. 13 November 1949), Dora Jakubowitz (d. 12 August 1964) and Rose J. Mankoff (d. 12 August 1954) have Detroit Jewish News obituaries. Hannah and Abraham remain probably (strong) but not proved siblings; no Holocaust victim is proved a relative.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['M_HannahG', 'M_Israel', 'M_Abraham', 'M_Dora', 'M_Herman', 'M_RoseJ', 'M_David', 'M_MosheAharon', 'M_SarahG', 'M_MordechaiDavid', 'M_RoseJak', 'I007', 'I010', 'I011', 'I_HaroldNunnold']))
_pl['eventIds'] = list(dict.fromkeys(list(_pl.get('eventIds', [])) + ['e_herman_goldstein_death_1949', 'e_dora_jakubowitz_death_1964', 'e_rose_mankoff_death_1954', 'e_mary_catherine_nunnold_birth']))

_pl = _place('czestochowa')
_pl['history'] = _pl.get('history', '') + ' JRI-Poland’s index of the Częstochowa registers (1826–1914; index rows only, no images, no parents shown) records the 1901 marriage, act 51, of GOLDSZTEJN Izrajel and JAKUBOWICZ Chana, and birth rows for their children: Jonas (1902, act 111), Abram Icyk (1905, act 245; candidate for Arthur/Abram Gould), Szyia (1906, act 35; Seymour), Mordka Dawid (1907, act 587; David G. Morton), Chaim (1910, act 166; Herman) and Sura Rojza (1912, act 96; Rose Sarah Jacobs). The indexed register ends in 1914, so there is no row for Carl (1917) or Morris (1920). The 1901 marriage act image has not been viewed; it should name Hannah’s parents.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['M_Israel', 'M_HannahG', 'M_Jonas', 'M_Arthur', 'M_Seymour', 'M_David', 'M_Herman', 'M_Rose']))
_pl['eventIds'] = list(dict.fromkeys(list(_pl.get('eventIds', [])) + ['e_goldstein_czestochowa_marriage_1901']))

_pl = _place('toledo')
_pl['history'] = _pl.get('history', '') + ' The 25 December 2026 re-pass adds: Paul Joseph Boyer’s address at death was 2266 Scottwood Avenue, Toledo (Lucas County Blade Obituary Index, 1971; occupation and obituary text still not obtained); his Social Security NUMIDENT death claim was filed at the Toledo district office on 18 October 1971 with no parents named. Mary Catherine Nunnold was born in Detroit in 1916 and married Paul Boyer in Lucas County on 7 October 1939. Harold W. Nunnold (4 Nov 1902 – 28 Jul 1982), probably a son of Henry B. and Mary Catherine Nunnold, lived in Toledo (1920 census Ward 12, 1930–1950 rows) and died there.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['I006', 'I007', 'I010', 'I011', 'I_HaroldNunnold']))

_pl = _place('montreal')
_pl['history'] = _pl.get('history', '') + ' The browser re-pass verified against Fichier Origine transcriptions that Pierre You de La Découverte (b. c. 1655 La Rochelle) died at Montréal (Notre-Dame) on 28 August 1718, not at La Rochelle; that Gabriel de Celles (d. Montréal 15 December 1671) was the son of Jean Scelles and Colette Pagnot; and that Urbain Tessier dit Lavigne (bap. 10 February 1626 Breil) was the son of Arthur Tessier and Jeanne Mesme. The original act images were not viewed.'
_pl['personIds'] = list(dict.fromkeys(list(_pl.get('personIds', [])) + ['I076', 'I099', 'I068', 'I069', 'I_ArthurTessier', 'I_JeanneMesme', 'I_PierreYouPere', 'I_ReneeTurcot']))
_pl['eventIds'] = list(dict.fromkeys(list(_pl.get('eventIds', [])) + ['e_urbain_tessier_born', 'e_pierre_you_death']))

# Refresh spouse display names after all renames
for _pid, _p in people.items():
    for _sp in _p.get('spouses', []):
        if _sp.get('id') in people:
            _sp['name'] = people[_sp['id']].get('displayName', _sp.get('name', ''))
