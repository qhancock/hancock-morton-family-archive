# -*- coding: utf-8 -*-
"""Update research/story_chapters.json with the 25 December 2026 browser re-pass
("Pass B") findings for the Hancock/Lipscombe, Boyer/Nunnold/Marshall, deep-ancestry
and Morton/Goldstein/Jakubowitz chapters.

Run: python -X utf8 tools/patch_story_browse_dec25_passb.py
Then: python -X utf8 tools/sync_story_md.py
"""
import json
import os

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
        raise SystemExit(f'paragraph not found in {c["id"]}: {prefix[:70]}')


def replace_para_exact(c, old, new):
    for i, p in enumerate(c['paragraphs']):
        if p == old:
            c['paragraphs'][i] = new
            return
    if new not in c['paragraphs']:
        raise SystemExit(f'exact paragraph not found in {c["id"]}: {old[:70]}')


def append_source_line(c, extra):
    for i, p in enumerate(c['paragraphs']):
        if p.startswith('*Sources & notes:*'):
            if extra.strip()[:50] not in p:
                c['paragraphs'][i] = p.rstrip() + extra
            return
    raise SystemExit('sources line not found in ' + c['id'])


def add_ids(c, people=None, sources=None):
    if people:
        c['personIds'] = sorted(set(c.get('personIds', [])) | set(people))
    if sources:
        c['sourceIds'] = sorted(set(c.get('sourceIds', [])) | set(sources))


# ===========================================================================
# Chapter 1 — Hancock / Lipscombe
# ===========================================================================
c1 = ch['ch1']

c1_p6 = (
    'A Kings County, Nova Scotia scrapbook clipping reprinting the Butte Miner of 17 January 1909 calls him “a brother of Thomas Hancock, Greenwich and Charles Hancock of White Rock,” says he left home about thirty years earlier, and gives his age as 51. '
    'Those places belong to the family of Thomas Tyley Hancock (1799–1869), a sea captain and Justice of the Peace of Wolfville, and Maria Catherine Salsman (1818–1894), whose children included Charles Albert, Thomas Tyley Jr., Sidney Tyley Thomas, Sarah Jane, Martha Emily and John. '
    'A 1871 Canada census index row (record 489458, image paywalled and not viewed) reads John Hancock, Wolfville, Kings, Nova Scotia, born 1859 in Nova Scotia; Find a Grave and a FamilySearch tree place him as their son. '
    'No baptism, birth registration or probate record names his parents, however, and Kenneth S. Paulsen’s Salzmann/Salsman genealogy lists only three children for Thomas Tyley Hancock and Maria Catherine Salsman — Sidney Tyley, Ann Maria and Charles Albert — omitting John; that is a caution on the family-tree attribution, not a disproof. '
    'The parentage is therefore rated medium-high, not proved. His birth year varies — 1858 on the memorial, 14 December 1860 on the headstone, December 1862 in the 1900 census, 1859 in the 1871 index, about 1861 from his age at death — and the month is December in every version that gives one. '
    'His birthplace conflicts too: his Montana records say Boston or Massachusetts, while the 1871 index and the family-side records point to Nova Scotia. A 1900 census index row for John A. Hancock, spouse Clara C., in Helena Ward 7, Lewis and Clark, Montana, gives his birth as December 1862 in Massachusetts; because the image is paywalled, his occupation, years married, Clara’s arrival year and the parents’ birthplaces remain unread.'
)
replace_para_starting(c1, 'A Kings County, Nova Scotia scrapbook clipping', c1_p6)

c1_p7 = (
    'Violet’s English family is now documented on both sides, and it includes a brother as well as three sisters. Her father was Charles Bromes Lipscombe, born in London on 30 August 1869, son of Frederick George Lipscomb and Mary Ann Wild Law; a sewing-machine mechanic, he died in Seattle on 2 March 1953. '
    'Her mother was Sarah Ann Burgess, born in Bristol on 22 August 1870, daughter of William Burgess and Edith Short; she died in Seattle on 22 August 1945, her seventy-fifth birthday. '
    'Charles and Sarah married on 28 September 1890 at St Thomas, Bethnal Green. In 1901 they lived at Mile End Old Town with their three daughters: Florence Maud, born at Poplar in 1891; Winifred Geraldine, born at Mile End on 7 September 1895; and Violet, born at Mile End on 11 September 1898. '
    'A fourth child, Jack Wilfred Lipscombe, was born in Seattle on 3 July 1914. The earlier account counted the three daughters and missed Jack; that is corrected. The 1920 census lists Jack, aged about five, as Charles and Sarah’s son in the Mount View household; the 1930 index also lists him there as their son, though its birth year of about 1925 conflicts with 1914 and is treated as an indexing error. '
    'The family sailed to Portland, Maine, in April 1907 and were in Seattle by 1910. Winifred married Leo Fix in King County on 25 July 1926, with Charles and Sarah Anne Lipscombe as witnesses; seven weeks earlier, at Violet’s wedding, the witness “Winifred S. Lipscombe” had been her sister, under the same officiant. Winifred Geraldine Lipscombe Fix died in Seattle on 26 December 1955 and lies with Leo Fix (1902–1988) under one shared bronze marker at Evergreen-Washelli Memorial Park, where Charles B. Lipscombe (1869–1953) and Sarah Ann Lipscombe (1870–1945) also have headstones listing Jack among their children. '
    'Florence married S. E. Bacon in Kitsap County in 1917. Jack Wilfred Lipscombe was a Highline High School track star and University of Washington football player, served in the U.S. Army Air Forces as a flight instructor and glider pilot in the Second World War, worked as a Boeing engineer and joined Texaco in 1953. He married Betty Jo Howard (1926–2022) on 29 July 1946, died on 8 February 2008 aged 93, and is buried in Section 1 of Austin Memorial Park Cemetery, Austin, Texas; his four children include two who predeceased him (a daughter in 2023 and a son in 2012), and the living children are not named in this archive. '
    'Sarah’s father is a small unresolved point: her 1890 marriage index says William Henry Burgess, while the 1871 Clifton marriage index for Edith Short says William Dawe Burgess; the 1945 death certificate says only William.'
)
replace_para_starting(c1, 'Violet’s English family is now documented on both sides.', c1_p7)

c1_census = (
    'The 1940 and 1950 censuses name Sidney and Violet’s children and close the question of a possible son John. The 1930 census index places Sidney and Violet alone in Seattle. In 1940 the household index lists their daughter Jacqueline A. (born about 1931, Washington) and son Robert F. (born about 1934, Washington); no child John is indexed with them. '
    'The 1950 census sheet for Seattle, Enumeration District 40-59, house 107, read on the original manuscript image, records Sidney Hancock, 51, married, born 1899 in Montana, a contractor in painting working 45 hours a week; his wife Violet, 51, born 1899 in England, doing bookkeeping for a mail-order house for 40 hours and recorded as a citizen; their son Robert, 16, born 1934 in Washington; their married daughter Jacqueline Ziegler, 19, born 1931 in Washington, a statistical clerk for a telephone company; and her husband Ernest Ziegler, 21, born in Michigan. '
    'There is no John Hancock child in the household. The MyHeritage snippet’s “3 children: John Hancock and 2 other children” is therefore unsupported by both the 1940 and 1950 households; if a child John existed he must have died or lived elsewhere, and no record of him was found. Two conflicts are recorded rather than smoothed over. The 1950 sheet appears to mark Jacqueline’s sex “M” and FamilySearch indexes her as a son, while the relationship column plainly reads daughter, the 1931 birth year fits, and the 1940 index records her as daughter — an enumerator/index inconsistency. And the 1940 index gives the son’s middle initial as F., whereas the 1956 marriage record says Robert S.; the 1940 image and the certificate have not been compared. Sidney’s middle name “Archibald” still appears in no primary record; the 1930, 1940 and 1950 indexes give only “A.”'
)
# insert after the 1956 marriage paragraph
idx = next(i for i, p in enumerate(c1['paragraphs']) if p.startswith('On 31 August 1956 at 8 p.m., Robert S. Hancock married Marta Justus'))
if c1_census not in c1['paragraphs']:
    c1['paragraphs'].insert(idx + 1, c1_census)

c1_p10 = (
    'The wall now reaches further back. Behind John A. Hancock are Thomas Tyley Hancock and Maria Catherine Salsman of Wolfville and Greenwich, Nova Scotia — medium-high, with the Boston birthplace conflict still open, the 1871 census row giving 1859, and the Paulsen genealogy omitting John as a caution. Behind Clara Ahnfeldt are Carl Ahnfeldt and Anna Anderson, and probably the Anna Andersson of Barkåkra whose daughter Clara Elise was born at Riseberga in 1876; how Clara acquired the name Ahnfeldt is not yet known. Behind Violet Lipscombe are Charles Bromes Lipscombe and Sarah Ann Burgess, Frederick George Lipscomb and Mary Ann Wild Law, William Burgess and Edith Short, John Lipscomb and Mary Ann, Charles Law, and Violet’s three sisters and brother — Florence, Winifred, Violet and Jack. A Nova Scotia baptism for John, the exact name of Sarah’s father, the English parish registers behind the 1890 marriage, Clara’s path from Riseberga to Montana, and Sidney’s middle name are the next records to seek.'
)
replace_para_starting(c1, 'The wall now reaches further back.', c1_p10)

append_source_line(c1,
    ' Browser re-pass of 25 December 2026: 1950 U.S. Census, Seattle ED 40-59, house 107 (original sheet read; X184); 1930/1940 U.S. Census indexes (X185); 1920/1930 census indexes for the Lipscombe household with son Jack (X186); Jack Wilfred Lipscombe obituary and Find a Grave 91538809 (X187); Find a Grave 25172071, 25172102, 25172035 and 25172011 at Evergreen-Washelli (X188); 1871/1900 census index leads and blocked sources (X189); `research/hancock2/browse_dec25.md`, `browse_dec25_findings.json`.')
add_ids(c1, people=['H_Jack'], sources=['X184', 'X185', 'X186', 'X187', 'X188', 'X189'])

# ===========================================================================
# Chapter 5 — Morton / Goldstein / Jakubowitz
# ===========================================================================
c5 = ch['ch5']

c5_p5 = (
    'Goldie was born on 9 March 1910, the daughter of Abraham Jakubowitz and Dora Zyslja Birencholc, Polish Jews who married at Szczekociny in 1900 (JRI-Poland marriage act 12). Her gravestone and memorial give Toronto as her birthplace; the 1940 and 1950 censuses say Michigan, and no Ontario birth record has been found. Toronto stands in this archive, with the conflict kept visible. '
    'Her father Abraham was born in Poland in 1878, son of Mordechai David (recorded as Morris Jakubowitz on his death certificate) and Rose; his Hebrew stone reads Avraham ben R’ Mordechai David. His 1948 Michigan death certificate gives 15 December 1878 (the stone says 15 November), records him as retired, widowed of Dora who was then 69, and names his mother only as “Rose ?”, her maiden name not known to the informant. '
    'Her mother Dora was born at Szczekociny in 1876 (JRI-Poland birth act 50), daughter of Yisrael Baruch, and died in Detroit on 12 August 1964; her stone says 1878, which is treated as an error. Goldie’s siblings were Samuel and Alfred Jacobs, Rose Mankoff, Sarah Davis and Mollie Gelberg, and a son Maury Jacobs of New York named in his parents’ obituaries. She died on 8 June 1971 in Southfield, Michigan.'
)
replace_para_starting(c5, 'Goldie was born on 9 March 1910, the daughter of Abraham Jakubowitz', c5_p5)

c5_p6 = (
    'The two families were probably one, and the case is stronger than it was, but still short of proof. Hannah Goldstein’s gravestone reads Chana bat Mordechai David, and Abraham Jakubowitz’s reads Avraham ben R’ Mordechai David — the same father. Three original Michigan death certificates now add their parents as recorded: Hannah’s 1940 certificate names her father David Jacobs (an anglicisation of Mordechai David) and her mother Rose Prumnicki; Abraham’s 1948 certificate names his father Morris Jakubowitz and his mother only as “Rose ?”; Israel’s 1943 certificate is the third. The shared father’s Hebrew name, the shared mother’s given name Rose, the same Radomsko-area district and the same destination of Detroit make Hannah and Abraham probably brother and sister — rated probable (strong) — which would make David and Goldie first cousins. '
    'No single record states the relationship. Abraham’s Detroit Jewish News obituary of 27 August 1948 names his living siblings — “a sister, Mrs. D. Brame of Toledo; one brother, M. A. Jacobs of New York” — and does not name Hannah because she had died in 1940; neither sibling has dates or a death record in this pass, so they remain research leads, unlinked leads only, not as family members. JRI-Poland indexes the marriage of Israel Goldsztejn and Chana Jakubowicz at Częstochowa in 1901, act 51 (index only), which locates the marriage and confirms Hannah’s maiden name; that act, once viewed, should name her parents and may settle the sibling question. '
    'Family memory holds that some Goldstein relatives were killed in the Holocaust. No victim has yet been matched to the family by name, and Yad Vashem was searched again with the new names — Prumnicki and its variants, Goldstein with Moshe Aaron and Sarah, Jakubowicz born at Częstochowa with Mordechai David or Rose — without turning up a relative. The Częstochowa Birenholc family and the Moshe Aaron Goldstein household remain unlinked leads only, not family members.'
)
replace_para_starting(c5, 'The two families were probably one.', c5_p6)

c5_p7 = (
    'Israel’s origins are partly recovered and his last years are now documented. His gravestone gives his age as 70 in 1943 and the Hebrew Yisrael bar Moshe Aharon; JRI-Poland indexes his birth at Piotrków Trybunalski in 1873, act 97. His 1943 Michigan death certificate, read on the original image, gives 10 September 1879 instead — the date supplied by his son Arthur — but the gravestone and the 1873 birth act are preferred and the certificate date is kept as an error. The certificate names his father Moses Aaron Goldstein and his mother’s maiden name as “Sarah Malamud” (an uncertain handwriting reading; the archive’s index says unknown), records him a baker, and places his death on 14 September 1943 at 11354 North Martindale, Detroit, with his usual residence at 3338 Calvert for twenty-three years. '
    'His Detroit Jewish News obituary of 24 September 1943 calls him the owner of Goldstein’s Bakery on Dexter Blvd., names “Capt. David G. Morton” among his sons and Mrs. Harry Jacobs as his daughter, says he was buried in Workmen’s Circle Cemetery on 16 September after services at Lewis Bros. — the cemetery the death certificate gives too — and lists his wife at death as Rebecca. The certificate names her as Rebecca Krasner [or Krasnow], aged 60. Since Hannah had died in 1940, Rebecca was evidently a second wife or companion; no marriage record has been found, and she is not added to the archive. Find a Grave, however, places Israel’s headstone at Clover Hill Park Cemetery, Section 17, Lot 137, Space 3; the conflict between Workmen’s Circle and Clover Hill is kept unresolved. '
    'Hannah died at Providence Hospital, Detroit, on 19 May 1940, after a cholecystectomy on 13 May, aged 56 years 10 months 9 days. Her death certificate gives 3338 Calvert, nineteen years in the community, her husband Israel aged 61, her father David Jacobs, her mother Rose Prumnicki, and burial at Clover Hill on 21 May 1940 through Lewis Bros. It was her son Dr. David S. [G.] Morton of 15336 Virginia Park who was both informant and attending physician. '
    'The 1930 and 1940 censuses place the family in Detroit, and the 1921 ship manifest explains how most of them got there. JRI-Poland’s Częstochowa birth index — index rows only, no parents shown — has matching entries for the children: Jonas (1902, act 111; the memorial says 27 February 1903, a one-year conflict kept), a candidate Abram Icyk (1905, act 245) for Arthur (memorial 1904), Szyia (1906, act 35; Seymour), Mordka Dawid (1907, act 587; David), Chaim (1910, act 166; Herman) and Sura Rojza (1912, act 96; Rose). The indexed register ends in 1914, so there is no row for Carl or Morris.'
)
replace_para_starting(c5, 'Israel’s origins are partly recovered.', c5_p7)

c5_p10 = (
    'The 1950 census, the 1949 booklet and the gravestones at Clover Hill answer the question that stood open in the first edition of this book. The arrival, the name change, the marriage and three of the four grandparents’ parents are now documented; the probable cousin marriage between David and Goldie is still labelled probable (strong), not proved. The three original Michigan death certificates, the Detroit Jewish News obituaries and the JRI-Poland indexes add Hannah’s mother Rose Prumnicki, Israel’s bakery and likely second wife Rebecca, Abraham’s siblings Mrs. D. Brame and M. A. Jacobs, and the Częstochowa marriage act 51 of 1901. What remains is the earlier Polish record and the Holocaust: images of the Częstochowa marriage and birth acts (to name Hannah’s parents together), the full pages of the 1921 manifest, the Brame and Jacobs families, and the identities of the Goldstein relatives who stayed behind and died.'
)
replace_para_starting(c5, 'The 1950 census, the 1949 booklet and the gravestones at Clover Hill', c5_p10)

append_source_line(c5,
    ' Browser re-pass of 25 December 2026: Michigan death certificates of Anna Goldstein (1940, file 005362053_02118; X201), Abraham Jakubowitz (1948, file 005362502_02011; X202) and Israel Goldstein (1943, file 005362076_00535; X203); Detroit Jewish News obituaries, Israel Goldstein 24 September 1943 p. 15 (X204), Abraham Jakubowitz 27 August 1948 p. 14 (X205), Herman Goldstein 18 November 1949 p. 22, Rose J. Mankoff 20 August 1954 p. 19 and Dora Jakubowitz 14 August 1964 p. 46 (X206); JRI-Poland Częstochowa 1901 marriage act 51 and births 1902–1912 (X207); negative searches (X208); `research/morton/browse_dec25.md`, `browse_dec25_findings.json`.')
add_ids(c5, people=['M_Herman', 'M_RoseJ', 'M_Jonas', 'M_Arthur', 'M_Seymour', 'M_MosheAharon', 'M_SarahG', 'M_MordechaiDavid', 'M_RoseJak', 'M_Dora'],
        sources=['X201', 'X202', 'X203', 'X204', 'X205', 'X206', 'X207', 'X208'])

# ===========================================================================
# Chapter 6 — Boyer / Nunnold / Marshall / deep ancestry
# ===========================================================================
c6 = ch['ch6']

c6_p0 = (
    "Sharon's father, Paul Joseph Boyer, was born on 2 May 1910 in Greencastle, Indiana, and died on 16 September 1971 in Toledo, at 2266 Scottwood Avenue according to the Lucas County Blade obituary index; his occupation and obituary text are still not found. He married Mary Catherine Nunnold in Lucas County on 7 October 1939. Mary Catherine was born on 18 September 1916 in Detroit, Michigan, to Henry B. Nunnold and Mary Catherine Marshall, and died on 5 August 2001. They raised ten children near the South End and then in West Toledo, and lie in the same lot at Calvary Cemetery; their name survives in a scholarship at St. Francis de Sales High School."
)
replace_para_starting(c6, "Sharon's father, Paul J. Boyer, was born on 2 May 1910", c6_p0)

c6_p2 = (
    'The Boyer line runs back through Charles Boyer (born Vincennes, 30 October 1831) to Gabriel Boyer and Archange Metay; through Gabriel to François Boyer and Barbe Catherine Seguin; through François to Louis-Hector Boyer and Marie Anne Gauder, married at St. Francis Xavier in January 1758. Louis-Hector was baptized on 17 September 1725 at Sainte-Anne-de-Bellevue on Montreal island, son of Jean Étienne Boyer and Barbe Lamoureux. He signed the Vincennes oath of allegiance in 1778 and is DAR patriot A004154. Jean Étienne was born at L’Ancienne-Lorette in 1680; his father, Étienne Boyer, born about 1636 at Fontaine-Milon in Anjou, served in the Carignan-Salières regiment and reached Quebec in 1665. In 1671 he married Marie Thérèse Viel, who had come from Rouen that summer as a *fille du Roi*. '
    'Charles Boyer’s own last years are now documented. He served in Company C, 143rd Indiana Infantry, enlisting at Vincennes on 28 January 1865 and being discharged on 17 October 1865 (Indiana Civil War Soldier Database Index, index only); his government headstone at Mount Calvary Cemetery, Vincennes, reads “Charles Boyer / Co. C. / 143rd Ind. Inf.” and carries no dates. The death date and place, 15 September 1887 at Vincennes, come from the memorial’s transcription of the 1975 “Indiana Knox County Vincennes City—Catholic Cemeteries, Book Five”; no civil or church death record has been viewed. That this Charles is the son of Gabriel Boyer and Archange Metay and the father of Charles Abner remains probable, not proved by a record naming those links; two Vincennes census entries for other Charles Boyers in 1880 and 1900 are namesakes and are not attached.'
)
replace_para_starting(c6, 'The Boyer line runs back through Charles Boyer', c6_p2)

c6_fo = (
    'The deep generations were checked against Fichier Origine, the Quebec research compilation that transcribes and cites the original acts — not against the act images themselves. Twelve immigrant fiches were read. Étienne Boyer’s fiche (16005) confirms his parents Claude Le Bouvier, a butcher, and Sébastienne Raveneau, and adds her parents Gilles Raveneau and Marguerite Françoys; Marie-Thérèse Viel’s (244071) confirms Charles Viel and Marguerite Lechevalier, married at Rouen in 1646, and gives her death as after 27 August 1699 where Jetté says after 28 July 1710 — a conflict kept. Gabriel de Celles’s fiche (370013) confirms Jean Scelles and Colette Pagnot and adds the grandfather Jacques Scelles; Barbe Poisson’s (243353) confirms Jean Poisson and Barbe Broust; Antoine Émery’s (241455) confirms Mégny Emery and Marguerite Pasquau; François Seguin’s (243774) confirms Laurent Seguin and Marie Massieu and moves his death to Montréal on 9 May 1704 (the earlier estimate about 1701 is kept as a conflict). '
    'Three fiches add generations: Urbain Tessier dit Lavigne (243904) is the son of Arthur Tessier, a carpenter, and Jeanne Mesme; Jacques Sauvage (300048) is the son of Jacques Sauvage, a Paris shoemaker, and Marie Sajot — the earlier WikiTree “Marie Fageau” is a garbling — with grandparents Claude Sauvage and Thomasse Groult, Allot Sajot and Jeanne Dubourg; Pierre You de La Découverte (350142) is the son of Pierre You, a stonecutter from Saint-Denis-la-Chevasse in the Vendée, and Renée Turcot, with grandparents André You and Suzanne Bonnin, Vincent Turcot and Renée Robert, and died at Montréal on 28 August 1718, not at La Rochelle; and Catherine Paulo (22026) is the daughter of Pierre Poleau and Renée Courtetelle. Jean Gateau’s fiche (241693) names Mathurin Gateau and Renée Lefebvre as his parents but does not name Catherine Gateau, so they remain only a low hypothesis for her parents. No Fichier Origine fiche was found for the parents of Jean Poisson the elder, Barbe Broust, Charles Viel, Marguerite Lechevalier or Claude Le Bouvier, or for the Lamoureux, Richard, Favreau, Gaudreau, Sauvage and Petit couples named in earlier chapters.'
)
# insert after the Pierre You / Agnès Richard paragraph
idx6 = next(i for i, p in enumerate(c6['paragraphs']) if p.startswith('One line reaches across the boundary'))
if c6_fo not in c6['paragraphs']:
    c6['paragraphs'].insert(idx6 + 1, c6_fo)

c6_p4 = (
    'Mary Catherine Nunnold was born on 18 September 1916 in Detroit and died on 5 August 2001. Her parents were Henry B. Nunnold (1870–1952), born in Rochester, New York, and Mary Catherine Marshall (1873–1961), born in Waterloo, New York, married at Rochester on 26 June 1900 and buried in Toledo. Henry’s parents were Henry Nunnold (1841–1896), who died in Rochester on 27 May 1896, and Mary A. Schneider (1848–1932). Henry Nunnold lies in Section F, Lot 98 of Holy Sepulchre Cemetery, Rochester, in the same lot as Anna Maria Nunnold (1813 – 18 August 1896), whose memorial lists him as her son, and four of his children; his children were Henry B., Jacob Anthony, John Anthony, Mary Frances Brown, Theresa Maria, Joseph Jacob and Carl/Charles Andrew. Nunnold is a rare name centered on Rochester, with roots in Hornbach and Neuhornbach in the Palatinate: Peter Nunnold (1844–1875), a Civil War veteran of the 54th New York Infantry buried in Rochester, is named in the St. Joseph baptism (1870) of his son Louis as “from Neuhornbach, Pfalz, Bavaria.” The Rochester sibling set — Catherine Nunnold Kolb, Maria Nunnold Fuchs, Jacob, Peter and Henry — matches the Hornbach family of Heinrich Nunnold (b. 1829), so Henry’s membership in that family and Anna Maria as his mother are probable (medium-high). No record names Henry’s father; the Merkel tree’s “John Nunnold & Anna Maria Dietrich” is unsourced and conflicts with the Find a Grave and Hornbach material, and is kept unresolved. Henry B. and Mary Catherine’s son Harold W. Nunnold (4 November 1902 – 28 July 1982) is probably a third child: the Michigan birth index has masked parents, his 1920 census row sits three lines from Henry’s in Toledo Ward 12, and his Army dates match those of Henry’s son Austin. The link is probable, not proved.'
)
replace_para_starting(c6, 'Mary Catherine Nunnold was born on 18 September 1916', c6_p4)

c6_p5 = (
    'Mary Catherine Marshall’s parentage is now proved at the level of derivative and transcribed direct records and two images viewed, though not yet by the original registers. The headstone she shares with her parents at Saint Mary’s Cemetery, Waterloo — photographed and read directly — says “Christian Marshall / June 9, 1841 / Nov 16, 1899 / Catherine Mackin his wife / 1847 – 1914.” Catherine’s 1914 obituary clipping names her surviving daughter “Mrs. Henry Nunnold, of Detroit” and calls Catherine the widow of Christian Marshall, “late of this village.” Social Security NUMIDENT/SS-5 extracts name Mary Catherine Nunnold’s parents as Henry B. Nunnold and Catherine M. Marshall, and those of her brother Frederick G. Marshall name Christian Marshall and Catherine Mackin. '
    'The stone fixes Christian’s death as 16 November 1899 at Waterloo (not Wingen in Alsace, as an earlier tree said) and Catherine’s birth year as about 1847 (the older memorial bio’s “circa 1838” is unsupported by the stone and is kept only as a conflict). Christian was a cooper in Waterloo; the 1894 directory lists his children Anna, Frederick, George, John and Kate. His parents were François Charles Marsal and Françoise Schantz, married at Wingen in 1834. Two agreeing Geneanet member trees (derivative, medium) add his grandparents: Louis Marsal (1769–1848) and Marie Madeleine Kochert (1773–1846), with Jean Marsal and Marie Françoise Eyband, and François Charles Kochert and Marie Madeleine Koehler above them; and for Françoise Schantz, Jean-Georges Frédéric Schantz (1771–1834) and Marguerite Dentzel (1780–1853). Those trees give François Charles Marsal’s birth at Wingen on 16 February 1811 and his death at Waterloo, New York, on 2 September 1887. The Wingen acts themselves were not viewed, and the one archive link on a tree resolved to the wrong village (Kriegsheim). What is still missing are the original SS-5 images, the 1880 census household page and the St Mary’s Waterloo baptism and marriage registers.'
)
replace_para_starting(c6, "Mary Catherine Marshall's father was long a blank.", c6_p5)

replace_para_starting(c6, '*Sources & notes:*',
    '*Sources & notes:* `research/boyer/dossier.md`, `browse_dec25.md`, `browse_dec25_findings.json`; `research/deep-ancestry/dossier.md`, `browse_dec25.md`, `browse_dec25_findings.json`; deep-ancestry expansion, `research/deep-ancestry/facts.json`; Find a Grave memorials 90459215, 5695501, 90463210, 90464664, 58859957, 249870242, 249870261, 174227420, 256898357, 256898853, 113191874, 172767952, 172767959, 172767970, 172767966, 119184808, 144499413, 69270075, 144847835; FamilySearch public profiles PXHN-1KH, K2DG-P31, 9MC2-CRG; 1894 Boyd Directory of Waterloo Village; Fichier Origine fiches 16005, 244071, 370013, 243353, 243354, 241455, 243904, 243774, 300048, 350142, 241693, 22026 (X199); Geneanet trees “kiefer” and “dott” (X200); Michigan death certificates of Hannah Goldstein 1940 (X201) and Abraham Jakubowitz 1948 (X202) and Israel Goldstein 1943 (X203); Detroit Jewish News obituaries (X204–X206); JRI-Poland Częstochowa index rows (X207); sortedbyname SS-5/NUMIDENT extracts (X192, X196); Ancestry public indexes for the Marshall, Nunnold and Boyer families (X194, X195, X198); WikiTree Boyer-5044, Boyer-659, Boyer-643, Seguin-521, Richard-1628; *Dictionary of Canadian Biography*, "Richard dit Lafleur, Guillaume" (`biographi.ca`).')
add_ids(c6, people=['I007', 'I010', 'I011', 'I012', 'I016', 'I018', 'I019', 'I026', 'I027', 'I028', 'I048', 'I049', 'I052', 'I056', 'I058', 'I068', 'I069', 'I076', 'I083', 'I087', 'I099', 'I_ArthurTessier', 'I_JeanneMesme', 'I_PierreYouPere', 'I_ReneeTurcot', 'I_PierrePoleau', 'I_ReneeCourtetelle', 'I_HaroldNunnold', 'I_PeterNunnold', 'I_JacobNunnold', 'I_CatherineNunnoldKolb', 'I_MariaNunnoldFuchs', 'I_MarsalLouis', 'I_MarsalMarieMadeleineKochert'],
        sources=['X190', 'X191', 'X192', 'X193', 'X194', 'X195', 'X196', 'X197', 'X198', 'X199', 'X200'])

# ===========================================================================
# Chapter 7 — Names That Outlast Empires
# ===========================================================================
c7 = ch['ch7']
c7_p4 = (
    '**Mile End and the East End.** Three sisters were born in London’s East End: Florence Maud at Poplar in 1891, Winifred Geraldine at Mile End in 1895 and Violet May at Mile End in 1898. A brother, Jack Wilfred, was born after the family reached Seattle, on 3 July 1914. Their parents, Charles Bromes Lipscombe and Sarah Ann Burgess, married at Bethnal Green in 1890 and lived at Mile End Old Town in 1901. In 1907 all five sailed to Portland, Maine, and by 1910 they were in Seattle; that November the parents and two youngest daughters went back to England and returned through Quebec. Winifred married in King County in 1926 with her parents as witnesses, seven weeks before Violet married Sidney Hancock under the same minister. Winifred died in Seattle on 26 December 1955 and lies with her husband Leo Fix under a shared marker at Evergreen-Washelli, where Charles and Sarah’s headstones also stand. Jack served as a glider pilot in the Second World War and lies at Austin, Texas. Sarah died in Seattle in 1945 and Charles in 1953.'
)
replace_para_starting(c7, '**Mile End and the East End.**', c7_p4)

c7_p7 = (
    '**Częstochowa, Piotrków and Toronto.** Israel Goldsztaejn was born at Piotrków Trybunalski in 1873, son of Moshe Aaron and Sarah; Hannah Jakubowicz at Kraszewice in 1883, daughter of Mordechai David and Rose Prumnicki; Abraham Jakubowitz at Niedośpielin in 1878; Dora Zyslja Birencholc at Szczekociny in 1876. A JRI-Poland index row records the marriage of Israel Goldsztejn and Chana Jakubowicz at Częstochowa in 1901, act 51. Hannah and Abraham were probably brother and sister — three Michigan death certificates and two Hebrew stones make it probable (strong), not proved. Hannah and her eight children crossed the Atlantic on the S.S. Finland in June 1921; David, as Mordka, became Morton before 1926; Goldie was born at Toronto in 1910 and married David across the river at Windsor in 1932. In America the Goldsteins became Mortons and Goulds; in Detroit their son Carl became a doctor like his father, and Hannah and Israel lie at Clover Hill. The 1940, 1943 and 1948 Michigan death certificates add Hannah’s mother’s maiden name Prumnicki, Israel’s bakery on Dexter Blvd. and wife Rebecca Krasnow/Krasner, and Abraham’s burial at Machpelah.'
)
replace_para_starting(c7, '**Częstochowa, Piotrków and Toronto.**', c7_p7)

c7_p8 = (
    '**Puget Sound.** The addresses are still there: the bride’s home at 9642, 18 S.W., where the 1926 wedding took place; 107 N.W. 83rd Street; house 107 in the 1950 census enumeration district 40-59, where Sidney and Violet Hancock lived with their son Robert and daughter Jacqueline Ziegler and her husband Ernest; 2827 30th Avenue W., where the same census found George and Madeleine working as frozen-foods proprietors; the fourteen acres on Hylebos Creek in Federal Way. Cedar houses from Tacoma went out to the world. A creek with salmon in it ran through the school.'
)
replace_para_starting(c7, '**Puget Sound.**', c7_p8)

c7_p9 = (
    '**Detroit, Toledo, Honolulu.** Eastern Avenue in the South End, the parish school, Calvary Cemetery; 18317 Sorrento in Detroit, where the 1950 census found David, Goldie, Carl, Marian and Hannah; Clover Hill Park Cemetery in Birmingham, where David, Goldie and Hannah lie, and Machpelah in Ferndale, where Abraham and Dora lie; 2266 Scottwood Avenue in Toledo, where Paul Boyer died; Honolulu, where Carl and Sharon spent forty years; then Toledo again, where both died in 2026. One move was for school, one for medicine, the last for home.'
)
replace_para_starting(c7, '**Detroit, Toledo, Honolulu.**', c7_p9)

append_source_line(c7,
    ' Browser re-pass of 25 December 2026: 1950 U.S. Census, Seattle ED 40-59, house 107 (X184); 1930/1940 census indexes (X185); Lipscombe census indexes with Jack (X186); Jack Lipscombe obituary and Find a Grave 91538809 (X187); Evergreen-Washelli headstones (X188); 1871/1900 index leads (X189); Marshall/Mackin headstone and obituary (X190, X191); SS-5 extracts (X192); Holy Sepulchre Nunnold lot (X193); Fichier Origine fiches (X199); Geneanet Marsal/Schantz trees (X200); Michigan death certificates (X201–X203); Detroit Jewish News obituaries (X204–X206); JRI-Poland Częstochowa index (X207); `research/hancock2/browse_dec25.md`, `research/boyer/browse_dec25.md`, `research/deep-ancestry/browse_dec25.md`, `research/morton/browse_dec25.md` and their findings JSON.')
add_ids(c7, people=['H_Jack', 'H_Winifred', 'I016', 'I018', 'I019', 'I012'],
        sources=['X184', 'X185', 'X186', 'X187', 'X188', 'X189', 'X190', 'X191', 'X192', 'X193', 'X199', 'X200', 'X201', 'X202', 'X203', 'X204', 'X205', 'X206', 'X207', 'X208'])

# ===========================================================================
# Chapter 8 — How We Know
# ===========================================================================
c8 = ch['ch8']

# Extend paragraph 0 (append to existing text)
for i, p in enumerate(c8['paragraphs']):
    if p.startswith('This book rests on paper and on people'):
        add = (' The browser re-pass of 25 December 2026 added more original images: the 1950 census sheet for Sidney and Violet Hancock at Seattle, ED 40-59, house 107; three original Michigan death certificates — Hannah (Anna) Goldstein, 1940 (State File 265265, Local File 5717), Israel Goldstein, 1943 (Local File 11560) and Abraham Jakubowitz, 1948 (State File 384007, Local File 10163); the shared headstone of Christian Marshall and Catherine Mackin at Waterloo and Catherine’s 1914 obituary clipping; the Evergreen-Washelli headstones of Charles and Sarah Lipscombe and of Winifred and Leo Fix; the Civil War headstone of Charles Boyer at Mount Calvary; the Detroit Jewish News obituary pages for Israel Goldstein (24 September 1943, p. 15) and Abraham Jakubowitz (27 August 1948, p. 14); and twelve Fichier Origine research fiches (transcriptions, not act images) for the French-Canadian and Anjou immigrants.')
        if 'three original Michigan death certificates' not in p:
            c8['paragraphs'][i] = p.rstrip() + add
        break

c8_new = (
    'The re-pass also sharpened the rule that an index, a transcript and an image are different things. The 1950 Hancock household was read from the manuscript sheet; the 1930 and 1940 censuses, the 1871 Canada and 1900 Montana census rows, the New York marriage index, the Michigan birth index for Harold Nunnold, the Ohio death index and the Ancestry record listings were index rows only, their images paywalled; the sortedbyname SS-5/NUMIDENT extracts are derivative transcriptions whose original forms have not been seen; the Fichier Origine fiches are scholarly transcriptions of Quebec and French acts; and the Geneanet Marsal/Schantz trees are member trees (medium confidence), not records. Access was still the limit: FamilySearch’s pre-1950 search and image pages asked for sign-in; Ancestry record pages redirected to its subscription offers; the GRO index redirected to a login; Riksarkivet’s image host returned HTTP 503; the Library of Congress site was overloaded; Automated Genealogy presented a WAF check; and NYS Historic Newspapers sat behind a Cloudflare human check. None of those blocks is evidence of absence, and none was bypassed. '
    'Handwriting and informants produced new conflicts that are kept rather than resolved: Israel Goldstein’s 1943 certificate gives his birth as 1879 against the 1873 gravestone and birth index; his mother’s maiden name is uncertain (“Sarah Malamud” on the certificate, “unknown” in the archive’s index); his wife at death, Rebecca Krasner or Krasnow, is probably a second marriage after Hannah’s 1940 death; his burial is Workmen’s Circle in the certificate and obituary but Clover Hill on Find a Grave; Abraham’s certificate leaves his mother as “Rose ?” while Hannah’s gives “Rose Prumnicki”; Hannah’s mother’s maiden name comes from one certificate only. The 1950 census marks Jacqueline Hancock Ziegler’s sex “M” and indexes her as a son while the relationship is daughter; the 1940 index says “Robert F.” Hancock while the 1956 marriage record says Robert S.; and “Archibald” as Sidney’s middle name still rests on one MyHeritage snippet. The MyHeritage claim of a third child, John, is not supported by the 1940 or 1950 households. The 1930 census index gives Jack Lipscombe’s birth year as about 1925 against his 1914 birth; the census image is unread. Charles Boyer’s headstone carries no dates, so his 1887 death rests on a 1975 cemetery-book transcription; and two 1880 and 1900 Charles Boyers at Vincennes are namesakes, not him. Catherine Mackin’s headstone says 1847 while an older memorial biography says about 1838. The Wingen Marsal ancestry rests on two agreeing Geneanet trees, one of whose archive links points to Kriegsheim, and the Wingen acts were not viewed.'
)
# insert at the start of the method paragraphs, after paragraph 0
if c8_new not in c8['paragraphs']:
    c8['paragraphs'].insert(1, c8_new)

# Open questions: rewrite specific bullets and append new ones
new_bullets = []
for p in c8['paragraphs']:
    if p.startswith('- Can a Nova Scotia baptism or other record name John A. Hancock'):
        new_bullets.append(
            '- Can a Nova Scotia baptism or other record name John A. Hancock as a son of Thomas Tyley Hancock and Maria Catherine Salsman, and explain why his Montana records said Boston? His death, burial and probable parents are documented; the parent link is medium-high. The 1871 census index gives John Hancock of Wolfville, born 1859 in Nova Scotia, but the image is paywalled and the Paulsen Salzmann genealogy omits John. The 1900 census index row for John A. Hancock and Clara C. in Helena Ward 7, Lewis and Clark, Montana, likewise awaits its image. “Archibald” as Sidney’s middle name is still unproved.')
    elif p.startswith('- How did Clara Ahnfeldt acquire the surname Ahnfeldt'):
        new_bullets.append(
            '- How did Clara Ahnfeldt acquire the surname Ahnfeldt, and was the Riseberga Clara Elise born in 1876 really her? The identification is probable, not proved; Carl Ahnfeldt has not been found in Swedish records, and Riksarkivet’s image host returned HTTP 503 in the December re-pass.')
    elif p.startswith('- Was Sarah Ann Burgess'):
        new_bullets.append(
            '- Was Sarah Ann Burgess’s father William Henry Burgess, William Dawe Burgess, or a third form? And what was the family’s 1901 Mile End street address? The 1890 and 1871 London parish register images remain behind Ancestry’s subscription wall, and no GRO certificate was ordered. Winifred Geraldine Lipscombe Fix’s death in 1955 is now documented from her shared marker with Leo Fix, but her death certificate and obituary were not read.')
    elif p.startswith('- Will a record name Hannah Jakubowicz and Abraham Jakubowitz as siblings'):
        new_bullets.append(
            '- Will a record name Hannah Jakubowicz and Abraham Jakubowitz as siblings, making David and Goldie first cousins? Three original Michigan death certificates and two Hebrew stones make the link probable (strong) — Hannah’s 1940 certificate gives David Jacobs and Rose Prumnicki, Abraham’s 1948 gives Morris Jakubowitz and “Rose ?” — but no single record states it. JRI-Poland’s index row places their marriage at Częstochowa in 1901 (act 51); the act image, which should name Hannah’s parents, remains unviewed. Abraham’s 1948 obituary names a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York — leads not yet traced. Israel’s likely second wife Rebecca Krasner/Krasnow is likewise an open lead.')
    elif p.startswith('- Which Goldstein or Birenholc relatives remained in Poland'):
        new_bullets.append(
            '- Which Goldstein or Birenholc relatives remained in Poland and were murdered in the Holocaust? No victim is yet matched. Yad Vashem was searched again with the new names — Prumnicki and its variants, Goldstein with Moshe Aaron and Sarah, Jakubowicz born Częstochowa with Mordechai David or Rose — and no relative was found; the Częstochowa Birenholc family and the Moshe Aaron Goldstein household are unlinked leads only.')
    elif p.startswith('- Is Mary Catherine Marshall a daughter of Christian Marshall'):
        new_bullets.append(
            '- Mary Catherine Marshall’s parentage is now proved at the level of derivative/transcribed direct records and two images viewed: the shared headstone of Christian Marshall and Catherine Mackin at Waterloo (“1841–1899 / 1847–1914”), Catherine’s 1914 obituary naming “Mrs. Henry Nunnold, of Detroit,” and the SS-5/NUMIDENT extracts for Mary Catherine Nunnold and Frederick G. Marshall. Still unviewed are the original SS-5 images, the 1880 census household page and the St Mary’s Waterloo baptism and marriage registers.')
    elif p.startswith('- Who was the father of Henry Nunnold (1841–1896)'):
        new_bullets.append(
            '- Who was the father of Henry Nunnold (1841–1896), and how does he connect to the Nunnolds of Hornbach? The Rochester family lot at Holy Sepulchre (Anna Maria Nunnold, 1813 – 18 August 1896, listed as his mother), the St. Joseph baptism naming Peter Nunnold “from Neuhornbach, Pfalz, Bavaria,” and the matching Rochester sibling set make the Hornbach/Neuhornbach family and Anna Maria as his mother probable (medium-high). No record names Henry’s father; the Merkel tree’s “John Nunnold & Anna Maria Dietrich” is unsourced and conflicts with the Find a Grave and Hornbach material. Whether the 1900 Rochester marriage of Henry B. Nunnold and Mary Catherine Marshall (26 June 1900 per derivative/index evidence) can be documented from the certificate is also open, as is the original Michigan birth record for Harold W. Nunnold.')
    elif p.startswith('- What was Goldie’s exact birthplace'):
        new_bullets.append(
            '- What was Goldie’s exact birthplace? Toronto, 9 March 1910 is on her stone, but the 1940 and 1950 censuses say Michigan and no Ontario birth record was found.')
    else:
        new_bullets.append(p)
# add new bullets after the Nunnold bullet
extra_bullets = [
    '- Did Sidney and Violet Hancock have a son John? The 1940 and 1950 census households name only Jacqueline and Robert; the MyHeritage “3 children: John Hancock and 2 other children” snippet is unsupported, and no record of a John child was found.',
    '- Where are the original SS-5 forms for Mary Catherine Nunnold and Frederick G. Marshall, the 1880 census household of Christian and Catherine Marshall at Waterloo, and the Częstochowa marriage act 51 of 1901 and birth acts of 1902–1912? All are identified but their images remain unviewed (Ancestry/FamilySearch paywalls or JRI-Poland account).',
    '- Which family were the parents of François Charles Marsal and Françoise Schantz? Two Geneanet trees name Louis Marsal and Marie Madeleine Kochert, and Jean-Georges Frédéric Schantz and Marguerite Dentzel, and place François Charles’s death at Waterloo, New York, on 2 September 1887; the Wingen acts (1811 acte 4, 1834 acte 9) were not viewed and remain to be checked at the Archives du Bas-Rhin.',
]
# insert extras after the Nunnold bullet
for i, b in enumerate(new_bullets):
    if b.startswith('- Who was the father of Henry Nunnold'):
        new_bullets = new_bullets[:i + 1] + [x for x in extra_bullets if x not in new_bullets] + new_bullets[i + 1:]
        break
# replace bullet paragraphs in chapter
first_bullet = next(i for i, p in enumerate(c8['paragraphs']) if p.startswith('- Who was Marta Justus’s biological father?'))
last_bullet = max(i for i, p in enumerate(c8['paragraphs']) if p.startswith('- '))
c8['paragraphs'] = c8['paragraphs'][:first_bullet] + new_bullets + c8['paragraphs'][last_bullet + 1:]

# Look-alike paragraph: append notes
for i, p in enumerate(c8['paragraphs']):
    if p.startswith('Warnings about look-alikes.'):
        extra = (' On the Hancock and Boyer lines the re-pass adds further look-alikes and conflicts to keep apart: the 1871 census John Hancock of Wolfville is index-only and omitted by the Paulsen genealogy; the 1900 census John A. Hancock of Helena is index-only; Sidney’s 1930/1940/1950 record gives only “A.” not Archibald; the 1930 index makes Jack Lipscombe born about 1925 though he was born in 1914; the 1940 index calls Robert “F.” though the 1956 marriage record says S.; two Vincennes census Charles Boyers (1880 and 1900) are not the Civil War veteran who died in 1887; the 1934–1940 Israel Goldstein certificate date of 1879 is an error for 1873; the 1943 certificate’s “Sarah Malamud” is an uncertain reading; “Rebecca Krasner/Krasnow” is probably a second wife, not Hannah; the 1914 Marshall obituary’s “Mrs. Henry Nunnold” is Mary Catherine Marshall, not a different Nunnold; and the Merkel tree’s “John Nunnold and Anna Maria Dietrich” is not adopted.')
        if 'further look-alikes and conflicts' not in p:
            c8['paragraphs'][i] = p.rstrip() + extra
        break

append_source_line(c8,
    ' Browser re-pass of 25 December 2026 ("Pass B"): `research/hancock2/browse_dec25.md`, `browse_dec25_findings.json`; `research/boyer/browse_dec25.md`, `browse_dec25_findings.json`; `research/deep-ancestry/browse_dec25.md`, `browse_dec25_findings.json`; `research/morton/browse_dec25.md`, `browse_dec25_findings.json`; sources X184–X208 (1950 Hancock census; 1930/1940 indexes; Lipscombe 1920/1930 indexes; Jack Lipscombe obituary and Find a Grave; Evergreen-Washelli headstones; index-only Hancock leads and access blocks; Marshall/Mackin headstone and obituary; SS-5 extracts; Holy Sepulchre Nunnold lot; Merkel/WikiTree; Ancestry index rows; sortedbyname extracts; Charles Boyer headstone and Civil War index; Fichier Origine fiches; Geneanet Marsal/Schantz trees; Michigan death certificates; Detroit Jewish News obituaries; JRI-Poland Częstochowa rows; negative searches).')
add_ids(c8, people=['H_Charles', 'H_Sarah', 'H_Winifred', 'H_Jack', 'H_Sidney', 'H_Violet', 'H_Robert', 'M_HannahG', 'M_Israel', 'M_Abraham', 'I011', 'I016', 'I018', 'I019', 'I012', 'I_HaroldNunnold'],
        sources=['X184', 'X185', 'X186', 'X187', 'X188', 'X189', 'X190', 'X191', 'X192', 'X193', 'X194', 'X195', 'X196', 'X197', 'X198', 'X199', 'X200', 'X201', 'X202', 'X203', 'X204', 'X205', 'X206', 'X207', 'X208'])

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('Patched story_chapters.json; chapters:', len(data['chapters']))
for c in data['chapters']:
    print(c['id'], len(c.get('paragraphs', [])), sum(len(p) for p in c.get('paragraphs', [])))
