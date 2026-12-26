# -*- coding: utf-8 -*-
"""Update research/story_chapters.json with the 25 December 2026 browser re-pass corrections ("Pass A").

Run from the repository root: python -X utf8 tools/patch_story_browse_dec25.py
Then run tools/sync_story_md.py.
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
            if extra.strip()[:40] not in p:
                c['paragraphs'][i] = p.rstrip() + extra
            return
    raise SystemExit('sources line not found in ' + c['id'])


def fix_source_tail(c, old, new):
    for i, p in enumerate(c['paragraphs']):
        if p.startswith('*Sources & notes:*'):
            if old in p:
                c['paragraphs'][i] = p.replace(old, new)
            elif new not in p:
                # the old tail may already have been replaced by its new form
                if old[:40] in p:
                    raise SystemExit('partial sources tail in ' + c['id'])
            return
    raise SystemExit('sources line not found in ' + c['id'])


def add_ids(c, people=None, sources=None):
    if people:
        c['personIds'] = sorted(set(c.get('personIds', [])) | set(people))
    if sources:
        c['sourceIds'] = sorted(set(c.get('sourceIds', [])) | set(sources))
    if people is not None or 'J_Magdolna' in c.get('personIds', []):
        c['personIds'] = [x for x in c.get('personIds', []) if x != 'J_Magdolna']


# ===========================================================================
# Chapter 2 — Oradea
# ===========================================================================
c2 = ch['ch2']
c2_p1 = (
    "Magda (Madeleine) Schönberger was born on 2 September 1916 in Nagyvárad (Oradea), according to her own civil birth entry, no. 931 of the Oradea birth register (book BH-F-00032-01509-00059, printed page 236). "
    "The entry records Magdolna, a girl, Israelite, born on 2 September 1916 at Templomtér 13 and registered on 3 October 1916; her father is Schönberger Jenő, a shop assistant (kereskedősegéd) aged 25, her mother Berger Jani/Hani, aged 26, and her father signed as declarant. "
    "Family memory, the 2018 documentary by her great-grandson Quinn Hancock, her obituary and her 1961 Rio de Janeiro immigration-card index give 2 October 1916 and remember an upper-middle-class household of five children; the family date is probably an error, perhaps a confusion with the 3 October registration, and it is kept beside the register’s date. "
    "Three Romanian marginal notes on the same entry record her marriages: to Ladislau (László) Krausz at Oradea on 7 May 1935 (act 254-1935, entered 9 May 1935); dissolved by divorce judgment no. 1445 of the Oradea Mare Tribunal, Section II, on 9 January 1946; and to George Justus at Satu Mare on 28 February 1946 (act 68-1946, entered 4 March 1946). "
    "Magdolna of entry 931 is therefore Madeleine, not a separate infant, and the unnamed first husband of the earlier research is Ladislau Krausz. "
    "The “Magdolna Schönberger” whose death was indexed on 26 November 1916 is a different woman: the register image shows entry 2025, Mrs Mihály Schönberger, née Klein Magdolna, aged 73, and it does not touch this child. "
    "Her parents had married at Oradea on 29 March 1914 (entry 141): Schönberger Jenő, a shop assistant born on 18 May 1891 to Sámuel Schönberger and Johanna Bleier, and Berger Hani, a seamstress born on 4 April 1890 to Salamon Berger and Regina Leitmann. "
    "Their daughter Gabriella was born on 18 April 1918 at Szacsvay u. 10 and registered on 29 April 1918 (entry 385), when her father was 28 and her mother 27; a later annotation records her civil death on 29 April 1945, death act no. 1132 of 2 September 1946, entered on 19 December 1946. "
    "The civil entries name the mother Hani or Jani; Yad Vashem’s Page of Testimony for Gabriella and the Yizkor list call her Janka, and Madeleine’s 1961 Rio card says Johanna. With Madeleine’s own entry naming the same father and Hani/Jani Berger as her mother, the parents are documented as Jenő Schönberger (b. 1891) and Hani/Janka Berger, one couple whose 1914 marriage, 1916 birth and 1918 birth match Yad Vashem item 17492892. "
    "The brother remembered as Fredi is, with high probability, Alfredo (Alfred) Schönberger, born on 31 March 1920 at Oradea; the register that would contain his birth, book BH-F-00032-01509-00062 (1919–1920), is catalogued but not digitised, and no index entry for Alfred/Alfréd exists. "
    "A Geni/MyHeritage tree names two further siblings, Klara Koller and Emeric Schönberger; an Oradea birth index row for a Klara Schönberger on 6 January 1915 is a possible link (parents unread, not merged), and the index rows for Karolina (1912), Pal (1917) and Fridolin (1917) are unassigned; Pal cannot be Hani’s child. "
    "The Yizkor “Ella” is Gabriella — a Nagyvárad notice of 11 January 1941 announces “Schönberger Ella és Stern Tibor”, and the 1981 list names her both ways — and a “Schönberger Imre” who married Éva Ádler at Oradea in April 1944 is probably the Yizkor Imre and probably a brother, but no record names his parents, so he stays an unlinked probable brother. "
    "The identifications rest on original register images, testimony and indices."
)
replace_para_starting(c2, 'Magda Schönberger was born on 2 October 1916', c2_p1)

c2_p3 = (
    "Marta was born on 5 July 1937 in Oradea, during Madeleine’s marriage to Ladislau Krausz (7 May 1935 – 9 January 1946). "
    "No record names Marta’s biological father. Ladislau Krausz is the strongest lead: he was Madeleine’s husband when Marta was born, and the 1951 federal record lists her as “Justus, Madeleine or Magda, formerly Madeleine Krausz (nee Magdalena Schonberger).” "
    "The Krausz marriage act (254/1935), the divorce judgment (1445/1946) and Marta’s Oradea birth registration of July 1937 have not been viewed; any of them might name her father. Until then it is a named lead, not a proved paternity."
)
replace_para_starting(c2, 'Marta was born on 5 July 1937', c2_p3)

c2_p4 = (
    "One family date needed correction. George Justus’s 1995 newspaper obituary says he married Madeleine on 28 February 1936, and a Find a Grave memorial repeats the year. "
    "The third Romanian marginal note on Madeleine’s own birth entry no. 931 records her marriage to George Justus at Satu Mare on 28 February 1946 (act 68-1946, entered 4 March 1946). The day and month agree; the obituary’s year is ten years early. "
    "Why the marriage took place at Satu Mare rather than Oradea is not explained by any record read, and the Satu Mare act itself has not been viewed."
)
replace_para_starting(c2, 'One date in the family record needs care.', c2_p4)

c2_p5 = (
    "After the Second Vienna Award, Oradea's Jews lived under Hungary's anti-Jewish laws. In the documentary Madeleine, a single mother in her twenties, reads Hitler's *Mein Kampf* and tries to persuade her parents to leave Europe. They think Hitler is far away; surely they are safe. Her sister Gabriella, known as Ella, had married Tibor Stern in January 1941 and lived at 13 Sztaroveszky Street. Jenő and Janka stayed. "
    "The registers call his wife Hani, and Madeleine’s own birth entry names Berger Jani/Hani as her mother; Yad Vashem’s Page of Testimony for Gabriella and the Yizkor list call her Janka, and Madeleine’s 1961 Rio card says Johanna — one woman under forms of the same name. "
    "Yad Vashem item 17492892, researcher-submitted testimony, records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport. "
    "Janka’s Yad Vashem page (7701924), a typed researcher’s form submitted by Xavier Messalati in 2008, and the Yizkor list for Jenő say only that they were murdered in the Shoah; Yad Vashem’s “Tel Aviv 1984” label for the four Yizkor entries is not supported by the 1984 Grossman memorial book, whose necrology pages list other Schönbergers, and the names belong to the 1981 A Tegnap városa list. No date, place or camp is given for Janka, and no civil death record has been read for either. "
    "Gabriella’s own Page of Testimony is a handwritten form signed by her husband at Ramat Hasharon on 13 September 1999."
)
replace_para_starting(c2, 'After the Second Vienna Award', c2_p5)

c2_src = (
    "*Sources & notes:* Madeleine Justus obituary, *Seattle Times*/Legacy, `legacy.com/us/obituaries/seattletimes/name/madeleine-justus-obituary?id=21065023`; MuchLoved memorial, `mrs-justus.muchloved.com`; Quinn Hancock, *Madeleine Justus: Conflict and Compromise During the Holocaust* (2018), `youtube.com/watch?v=knDKyQYpoz8`; Statutes at Large 65, B32; Yad Vashem items 3916937, 7701924, 9476940, 9476941, 17492892; George R. Justus obituary, *The News Tribune* (Tacoma), 1 September 1995, p. 30 (Find a Grave 304447471); Find a Grave memorials 304447471 and 173752386; `research/schonberger/dossier.md`; `research/justus/america_followup.md`. "
    "APESP Delegacia index (X132), Ancestry Rio immigration-card index (X147), Segerstedt genealogy (X137), Descoperă/Hungarian Records (X150, X151), Geni snippets (X138, X139, X145); `research/schonberger/fredi_brazil_followup.md`, `fredi_europe_followup.md`. "
    "Europe pass-2 register readings: Oradea civil marriage 1914 entry 141 (X160), Gabriella birth 1918 entry 385 (X161), Magdolna/Madeleine birth 1916 entry 931 (X162), death index rows and the unrelated 1916 entry 2025 (X163, X169), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`. "
    "Browser re-pass of 25 December 2026: Oradea birth entry 931 and its three marginal annotations (X162, X168), death entry 2025 (X169), Yad Vashem original Pages of Testimony (X11, X12), 1984 Grossman memorial book check (X181), 1981 Yizkor list and 1941/1944 newspaper notices (X179), NARA KC index negative and USC Shoah Foundation index leads (X178); `research/schonberger/browse_madeleine_dec25.md`, `browse_madeleine_dec25_findings.json`; `research/justus/browse_dec25.md`, `browse_dec25_findings.json`."
)
replace_para_starting(c2, '*Sources & notes:*', c2_src)
add_ids(c2, people=['J_Madeleine', 'J_Jeno', 'J_Janka', 'J_Jeno', 'J_Janka', 'J_Tibor', 'J_LadislauKrausz', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann'],
        sources=['X162', 'X168', 'X169', 'X178', 'X179', 'X181', 'X160', 'X161', 'X166'])

# ===========================================================================
# Chapter 3 — Holocaust
# ===========================================================================
c3 = ch['ch3']
c3_p0 = (
    "In April 1944 the Germans came to Madeleine and asked where her daughter was. The family documentary tells the scene through Marta, who was six. Madeleine said her former husband had taken Marta at the divorce, because she had been unfaithful. The documentary calls that answer a lie, told to turn attention from the child to herself. In fact Madeleine was still married to Ladislau Krausz in April 1944; their divorce came only on 9 January 1946."
)
replace_para_starting(c3, 'In April 1944 the Germans came to Madeleine', c3_p0)

c3_p3 = (
    "On 27 May 1944, the documentary says, the transports began to leave Oradea. Madeleine was deported to Auschwitz-Birkenau, her sister Gabriella with her. The family account follows them onto the marches that began as the Soviet army approached. In autumn 1944 they were sent to Upper Silesia to dig trenches against the tanks; in January 1945 they were marched toward the Czechoslovak border. Family memory places Gabriella's death in March 1945, two days before liberation by American soldiers. The Yad Vashem page submitted by her husband Tibor Stern in 1999 gives her age as twenty-six, place of death Auschwitz, date 1945, cause \"death march.\" The Oradea civil register’s later annotation on her birth entry records her civil death on 29 April 1945, death act no. 1132 of 2 September 1946, entered on 19 December 1946. The page gives the year and the cause; the month, the two days, the Americans and the register’s 29 April sit a little apart and the difference is kept."
)
replace_para_starting(c3, 'On 27 May 1944, the documentary says', c3_p3)

c3_p5 = (
    "The war ended; the speaking did not begin at once. Janka's Yad Vashem Page of Testimony is a typed researcher’s form submitted by Xavier Messalati of Jerusalem in 2008; Jenő's name appears in the Yizkor list, and Yad Vashem item 17492892 records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport. "
    "The Oradea registers name his wife Hani Berger; Madeleine’s own birth entry 931 names her Berger Jani/Hani, while Gabriella's Page of Testimony (a handwritten form signed by Tibor Stern in Ramat Hasharon on 13 September 1999) and the Yizkor list call her Janka and Madeleine's 1961 Rio card gives Johanna. Hani, Hanni, Jani, Janka and Johanna are forms of one name, and Madeleine’s own entry documents the mother of the family. Yad Vashem’s “Tel Aviv 1984” source label for the four Yizkor entries is not supported by the 1984 Grossman book, whose necrology lists other Schönbergers; the four names are in the 1981 A Tegnap városa list. "
    "Madeleine's Seattle Times obituary names neither her parents nor her siblings. Her grandchildren knew her as Nano. What the records did not say, the family carried in private and eventually said into a camera."
)
replace_para_starting(c3, 'The war ended; the speaking did not begin at once.', c3_p5)

c3_p6 = (
    "The Justus side of the family carries its own names. George Justus's parents, Lajos Justus and Friderica née Friedenthal, lived at Harc in Tolna County and were deported in June 1944 and murdered at Auschwitz. Their son János, by then in São Paulo, Brazil, filled out Pages of Testimony for them at Yad Vashem on 4 October 1989. Those pages preserved the parents' names as he remembered them — \"Mor and Regina\" for his father's parents — and gave Lajos's birth date as 12 September 1889 and Friderica's as 1 May 1889; his São Paulo address on the forms is Av. G. Saville Dodd 642. The civil registers say 20 September and 3 May; the conflict is kept in this book. "
    "The Hőgyész family book names Lajos’s grandparents as Jakob Justitz and Rosi Bien and Friderica’s parents as Rafael Friedenthal and Verona Goitein; it gives Móricz and Nina’s parents as Jakob Justitz and Rosi Bien and Abraham Guthmann and Pepi Weiß, compiled from the Hőgyész registers and not yet read in the originals."
)
replace_para_starting(c3, 'The Justus side of the family carries its own names.', c3_p6)

c3_p8 = (
    "In memory of Jenő Schönberger (b. 18 May 1891), deported in 1944 and recorded at Yad Vashem as dying at Wille on 9 February 1945, and Hani/Janka née Berger, recorded as murdered in the Shoah; their daughter Gabriella (Ela) Stern née Schönberger, born in Nagyvárad on 18 April 1918, deported from the Nagyvárad ghetto, her civil death recorded on 29 April 1945 and her death on a death march in 1945; and of Lajos and Friderica Justus of Harc; Blanka Fürst, Sarolta Deutsch and Paula Fürst; Erzsébet Beila, Zsuzsanna, Terezia and György Jusztusz; and all the unnamed of Hőgyész and Oradea. "
    "Other Schonberger households of Oradea appear on Yad Vashem's pages: Armin and Juliska and their son Bandi, a clerk born in 1910; Marton and Miriam and their sons Lajos, Ernő, and Martin. No record links them to Jenő and Hani/Janka, and this book does not claim them as kin. They had the same name in the same city and were killed in the same years; they are remembered here as neighbors."
)
replace_para_starting(c3, 'In memory of Jenő Schönberger', c3_p8)

c3_src = (
    "*Sources & notes:* 2018 documentary transcript, `tools/doc-transcript.txt`; Yad Vashem items 3916937 (Gabriela Stern), 7701924 (Janka Schonberger), 9476940 and 9476941 (Jeno and Janka Schoenberger, Yizkor list), 9477422, 13744178 (Bandi Schonberger), 1235279 (Lajos Justus), 1724006 (Friderica Justus), 9330971 and 9330972 (monument lists), 16855450 (Janos Iustus survivor page), 13449901 and 5823295 (Paula Fuerst), 13750699 and 5828836 (Blanka Fuerst), 1902212 (Sarolta Deutsch), 13427094 (Erzsébet Beila Jusztusz), 16756113 and 16756116 (Zsuzsanna and Terezia Jusztusz), 13427061 (György Jusztusz), 13427063 (Edit Jusztusz); JewishGen Oradea Yizkor necrology, `jewishgen.org/yizkor/oradea/oradea390.html`; Madeleine Justus obituary; Randolph L. Braham, *A IV. zóna*; Online-OFB Hőgyész (X170); `research/schonberger/dossier.md`; `research/justus/hungary_followup.md`, `america_followup.md`, `dossier.md`. "
    "Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Madeleine birth entry 931 (X162), death index rows and entry 2025 (X163, X169), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`. "
    "Browser re-pass of 25 December 2026: Oradea birth entries 931 and 385 with their annotations (X162, X168, X161), death entry 2025 (X169), original Pages of Testimony (X11, X12), 1984 Grossman memorial book check (X181), 1981 Yizkor list and newspaper notices (X179), Hőgyész family book (X170), Harc village chronicle (X183); `research/schonberger/browse_madeleine_dec25.md`, `browse_madeleine_dec25_findings.json`; `research/justus/browse_dec25.md`, `browse_dec25_findings.json`."
)
replace_para_starting(c3, '*Sources & notes:*', c3_src)
add_ids(c3, people=['J_Madeleine', 'J_LadislauKrausz', 'J_Marta', 'J_Gabriella', 'J_Tibor', 'J_Jeno', 'J_Janka'],
        sources=['X168', 'X169', 'X170', 'X179', 'X181', 'X183', 'X162', 'X161'])

# ===========================================================================
# Chapter 4 — New world / Justus family
# ===========================================================================
c4 = ch['ch4']
c4_p1 = (
    "The families behind those names are now partly mapped. Rafael Friedenthal, a grocer of Mucsi and later a retired merchant at Kecskemét, died there on 15 November 1913, aged 77; his death entry names his parents as the late Saul Friedenthal and Róza Mandel and his wife as Verona Goitein. "
    "The entry was first misread as “Lajos”; a zoom of the cell reads Saul, and the Hőgyész family book independently names Rafael’s father Saul Friedenthal but gives his mother as Helena Meisel, dead before 1880 — a conflict with Róza Mandel that is kept unresolved. "
    "Verona came from the Hőgyész rabbinical family: the town’s family book and her brother Benedek Goitein’s 1921 Budapest death entry name Rabbi Hermann (Zvi Hirsch / Ármin) Goitein and Sarolta Teller as her parents; the Hőgyész book gives her birth on 5 February 1846 and death in 1920 at Kecskemét, and the Kecskemét Jewish cemetery index records “Friedenthal Rafaelné Goitein Verona, 1845–1920” in plot 11/978. "
    "Verona had been married first to Adolf Rubin (31 March 1868 at Hőgyész per the family book), and their daughter Adolfine — Friderika’s half-sister — died in Budapest in 1927 as the wife of Zoltán Taubmann. Rafael had been married first to Natália Braun; their son Ignác, born at Bátaszék in 1875, was a grocer in Kecskemét and probably Friderika’s paternal half-brother. "
    "The Milan CDEC archive describes Rafael as a wine producer with thirteen children and names two of Friderika’s brothers: Ermanno (Hermann) Friedenthal, born at Bátaszék on 10 March 1881, Chief Rabbi of Kecskemét from 1916 and later of Milan, died 26 September 1970; and Gabor Bano Friedenthal, born 22 August 1888, died at Zürich on 10 February 1964. "
    "On Lajos’s side the Hőgyész family book names Móricz (Moritz) Justus (b. 13 January 1858, d. 24 March 1929), small trader and coach proprietor at Kalaser Gasse 114, and Nina Guthmann (b. 29 March 1856, d. 16 July 1935) as his parents, and names their parents: Jakob Justitz (b. about 1833, d. 8 August 1914), fish hawker, son of Hermann Justitz and Hani Engel, and Rosi Bien (b. about 1836, d. before 1914), daughter of Salamon Bien and Esther Kohn; and Abraham Guthmann (b. about 1799 at Stupava, d. 28 December 1890) and Pepi Weiß (b. about 1818 at Szakály, d. 8 February 1892). Móricz’s brother Hermann Justus (b. 20 May 1860, d. 27 May 1921), a master tailor at Hőgyész, is listed in the same family book. The book, compiled from the Hőgyész registers and tax lists, also lists eleven children of Móricz and Nina: Etel, Berta/Blanka, Charlotte/Sarolta, Armin, Lajos, Adolf, Miksa, Josef, Salamon, Paula and Imre."
)
replace_para_starting(c4, 'The families behind those names are now partly mapped.', c4_p1)

c4_p2 = (
    "George's parents and three of his aunts were killed in the Holocaust. Lajos and Friderica lived at Harc, Tolna County; both were deported in June 1944 and murdered at Auschwitz, and their son János in São Paulo submitted Pages of Testimony for them on 4 October 1989. Blanka (Berta) Fürst, Sarolta Deutsch and Paula Fürst are recorded at Yad Vashem as murdered at Auschwitz in 1944; the wife and three children of his brother Miksa were killed at Auschwitz, Stutthof and Mauthausen, while Miksa himself survived, remarried Margit Linksz in 1946 and died in Budapest in 1976. "
    "The Hőgyész family book gives Lajos's birth as 20 September 1889 — his marriage entry agrees — and Friderica's as 3 May 1889, dates that differ by a few days from the 12 September and 1 May in János's testimony and the FamilySearch tree. The earlier dates are preferred here, with the conflict kept. "
    "János wrote \"Mor and Regina\" for his grandparents; the marriage entry and the Yad Vashem records for Paula and Blanka say Mor/Móricz and Nina, so Nina stands. The Hőgyész family book traces both families one generation further back (Jakob Justitz and Rosi Bien; Abraham Guthmann and Pepi Weiß), but those earlier generations are compiled only; the 1889 birth registers in which Lajos and Friderica would appear remain blocked behind logins."
)
replace_para_starting(c4, "George's parents and three of his aunts were killed", c4_p2)

c4_p3 = (
    "The four sons of Lajos and Friderica scattered. Ferenc, born at Hőgyész on 19 March 1915, was a construction draftsman in Budapest when he married Etelka Billitzer on 17 December 1940; a later note on the marriage entry records a Budapest I district court case, no. 96/1950, begun 7 March 1950 and decided 8 May 1957 — most probably a divorce annotation, not a correction of names — and the first witness signature reads “Jusztus János”, so his brother János, then twenty, probably signed in their father’s place. His labour-battalion record lists him missing in 1944, a DEGOB card lists him as a survivor in 1945–46, and the family book places his death in Budapest in 2003. "
    "József, born at Pécs on 10 February 1918, married Erzsébet in Budapest in 1938, died at Haifa on 28 July 1976 and lies in the Sde Yehoshua cemetery (Kfar Samir), block ו, row 30, spot 62, per the Haifa Hevra Kadisha burial index; the death notice in Új Kelet names mourners in Budapest, America and Brazil. "
    "János, born at Pécs on 1 March 1920, survived and went via Paris to Brazil, where he became a civil engineer and builder in São Paulo. The 1946 Budapest survivor register lists a János Jusztusz, born 1920 at Pécs, mother Friedenthal Frida, with his wife Lívia (Lídia) Weisz at VII. Szövetség u. 45; FamilySearch São Paulo marriage-index entries for their daughters Julianne (1966) and Catarina (1972) name Janos and Lidia, and Folha de S.Paulo burial notices place both in block q. 114 of the Cemitério Israelita do Butantã (Lídia 2005, Janos 2013). With his Pages of Testimony for Lajos and Friderica and his son’s memoir, the case that the São Paulo Janos is the son of Lajos and Friderica and the father of Roberto Justus, born in São Paulo in 1955, is now probable-strong; still no record read names Janos’s parents directly, so the link remains probable. "
    "George, the eldest, reached the United States."
)
replace_para_starting(c4, 'The four sons of Lajos and Friderica scattered.', c4_p3)

c4_p4 = (
    "George's own American record begins with an index row. New York arrival indexes for 1948 list “Magdalena Justus” and “Marta Justus”, and a “Georges Justus”; the first two fit his wife and daughter, the third is only a probable reading of his name, because an Arolsen record describes a different Justus Georges, born at Pécs in 1895. No ship, date or manifest has been read. "
    "Their son Peter was born in New York — family date 6 March 1948 — and the 1950 census records him as two years old and born in New York. A Social Security number was issued in Washington in October 1949, a derivative transcript of the application gives his parents as “Louis Justus and Friderika Friedenthal,” and his 1995 obituary says he “resided in King Co. since 1949”; his death certificate gives 47 years in the county, from about 1948. "
    "A FamilySearch naturalization index entry records George Robert Justus, born 14 August 1913, naturalized at Seattle on 15 February 1954, certificate no. 7165452; the petition image is login-restricted. Madeleine's obituary adds the family story that an opportunity to work with Boeing brought them to Seattle; it is family narrative, not verified."
)
replace_para_starting(c4, "George's own American record begins with an index row.", c4_p4)

c4_p8 = (
    "George died on 30 August 1995 at Federal Way, aged 82. His Washington death certificate (DE_1995025934) names his parents as Louiz Jusztusz and Frederika Friedenthal, gives his occupation as C.E.O. of Cedar Home Mfg., and records that he was cremated on 1 September 1995 at the Bonney-Watson Crematory, Seattle; the informant was his wife Madeleine J. Justus. His obituary in *The News Tribune* of Tacoma names his children Marta Justus Foldi, Dr. Peter G. Justus of Bellevue and Dr. Robert E. Justus of Okanogan County and eight grandchildren, and says he married Madeleine on 28 February 1936; the marginal note on Madeleine’s own birth entry records the marriage at Satu Mare on 28 February 1946, the same day and month ten years later. "
    "Madeleine died on 3 May 2016 in her hundredth year at Federal Way. A 1985 photograph shows her at a long table in Hungary, George and family around her; a 1990s photograph shows her in Brazil with Fredi. At her school the sign read: “MRS JUSTUS WILL ALWAYS BE IN OUR HEARTS AND MEMORY.”"
)
replace_para_starting(c4, 'George died on 30 August 1995 at Federal Way', c4_p8)

_old_fredi_end = (
    "Those registers make it probable that his parents were Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and Hani Berger (probably the Janka/Johanna of the family testimony and the 1961 Rio card), married at Oradea on 29 March 1914. "
    "Hani = Janka is not directly proved, no record yet names Fredi as their son, and the 1920 entry remains to be read."
)
_new_fredi_end = (
    "Those registers — together with Madeleine’s own birth entry 931, which names the same father and Berger Jani/Hani — make it probable that his parents were Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and Hani/Jani/Janka Berger (b. 4 April 1890, daughter of Salamon Berger and Regina Leitmann), married at Oradea on 29 March 1914; Hani, Jani, Janka and Johanna are naming variants of one woman. "
    "No record yet names Fredi as their son, and the 1920 entry remains to be read."
)
for i, p in enumerate(c4['paragraphs']):
    if _old_fredi_end in p:
        c4['paragraphs'][i] = p.replace(_old_fredi_end, _new_fredi_end)
        break
else:
    if _new_fredi_end not in '\n'.join(c4['paragraphs']):
        raise SystemExit('chapter 4 Fredi ending not found')

fix_source_tail(c4,
    "Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Magdolna birth entry 431 (X162), death index rows (X163), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.",
    "Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Madeleine birth entry 931 (X162), death index rows and entry 2025 (X163, X169), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`. Justus round: Hőgyész family book (X170), Kecskemét 1913 parents’ cell re-read (X171), Budapest 1940 entry 1644 note and witness (X172), Washington death certificate DE_1995025934 (X173), naturalization index 1954 (X174), Gravez/Haifa burial index (X175), 1946 Budapest survivor register (X176), São Paulo marriage indices and Folha notices (X177), NARA/VHA negative checks (X178), newspaper notices and 1981 Yizkor list (X179), Kecskemét cemetery index (X180), 1984 Grossman memorial book check (X181), CDEC Milan records (X182), Harc village chronicle (X183); `research/schonberger/browse_madeleine_dec25.md`, `browse_madeleine_dec25_findings.json`; `research/justus/browse_dec25.md`, `browse_dec25_findings.json`.")
add_ids(c4, people=['J_LadislauKrausz', 'J_JakobJustitz', 'J_RosiBien', 'J_HermannJustus', 'J_AbrahamGuthmann', 'J_PepiWeiss', 'J_HermannErmanno', 'J_GaborBano', 'J_HelenaMeisel', 'J_LajosFriedenthal', 'J_HermannJustitz', 'J_HaniEngel', 'J_SalamonBien', 'J_EstherKohn'],
        sources=['X168', 'X169', 'X170', 'X171', 'X172', 'X173', 'X174', 'X175', 'X176', 'X177', 'X178', 'X179', 'X180', 'X181', 'X182', 'X183'])

# ===========================================================================
# Chapter 7 — Geography
# ===========================================================================
c7 = ch['ch7']
c7_p1 = (
    "**Oradea.** The city was Hungarian when Magda Schönberger was born there in 1916, Romanian between the wars, Hungarian again from 1940, occupied by Germany in 1944, and Romanian since 1945. "
    "Her own birth entry, no. 931 of the Oradea birth register (book BH-F-00032-01509-00059, printed page 236), records Magdolna, born on 2 September 1916 at Templomtér 13 to Schönberger Jenő, a shop assistant aged 25, and Berger Jani/Hani, aged 26, and registered on 3 October 1916. "
    "Its three Romanian marginal notes add the rest: married to Ladislau Krausz at Oradea on 7 May 1935 (act 254-1935), divorced by judgment no. 1445 of the Oradea Mare Tribunal on 9 January 1946, and married to George Justus at Satu Mare on 28 February 1946 (act 68-1946). "
    "Her parents had married at Oradea on 29 March 1914 (entry 141): Schönberger Jenő, born 18 May 1891 to Sámuel Schönberger and Johanna Bleier, and Berger Hani, born 4 April 1890 to Salamon Berger and Regina Leitmann. Their daughter Gabriella was born on 18 April 1918 at Szacsvay u. 10 (entry 385), her civil death recorded on 29 April 1945 with death act no. 1132 of 2 September 1946. "
    "The index’s “Magdolna Schönberger” death of 26 November 1916 is a 73-year-old wife of Mihály Schönberger (entry 2025), unrelated. Jenő is recorded at Yad Vashem as deported in 1944 and dying at Wille on 9 February 1945; the registers call his wife Hani or Jani, Madeleine’s own entry writes Berger Jani/Hani, the family testimony calls her Janka, and Madeleine’s 1961 Rio card says Johanna — one woman under naming variants. "
    "The 1920 register that would name Fredi’s parents is catalogued but not digitised. She left after the war, kept her Hungarian self-description in Seattle, and went back for a visit in 1985. The city is still called Oradea, and it is still called Nagyvárad."
)
replace_para_starting(c7, '**Oradea.**', c7_p1)

c7_p3 = (
    "**Hőgyész, Pécs, Kecskemét and Harc.** Hőgyész was the seat of an orthodox Jewish mother community of 284 souls in 1929, whose registrar rabbi was Goitein; its district included Mucsi, where Friderika Friedenthal was born in 1889, and it was in Hőgyész that she married Lajos Jusztus on 3 November 1912 and their son György was born on 14 August 1913. "
    "Rabbi Hermann (Zvi Hirsch) Goitein, his wife Sarolta Teller, and their daughter Verona — Friderika’s mother per the Hőgyész family book — belong to that community; the family book gives Móricz Justus’s parents as Jakob Justitz and Rosi Bien and Nina Guthmann’s as Abraham Guthmann and Pepi Weiß, and lists Móricz’s brother Hermann Justus, a master tailor. "
    "Verona’s second husband Rafael Friedenthal, a merchant of Mucsi and Kecskemét, died there on 15 November 1913; his death entry names his parents as Saul Friedenthal and Róza Mandel, the family book gives his mother as Helena Meisel (a conflict kept), and Verona’s grave is recorded in the Kecskemét Jewish cemetery, plot 11/978. "
    "The family moved to Pécs, where József was born in 1918 and János in 1920, then to Harc in Tolna County. Lajos and Friderica were deported in June 1944 and murdered at Auschwitz, as were Lajos’s sisters Blanka, Sarolta and Paula and Miksa’s wife and children; Hőgyész’s ghetto, no. 6 of Tolna’s eight, fed the Kaposvár transports of July 1944. "
    "Their sons went to Budapest, Haifa (József, who died on 28 July 1976 and lies in the Sde Yehoshua cemetery), São Paulo (János, probably the father of Roberto Justus) and, in George’s case, New York and Seattle — where his cedar houses went around the world, including to Honolulu, where Madeleine’s granddaughter later raised her sons."
)
replace_para_starting(c7, '**Hőgyész, Pécs, Kecskemét and Harc.**', c7_p3)

fix_source_tail(c7,
    "Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Magdolna birth entry 431 (X162), death index rows (X163), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.",
    "Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Madeleine birth entry 931 (X162), death index rows and entry 2025 (X163, X169), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`. Browser re-pass of 25 December 2026: Hőgyész family book (X170), Kecskemét 1913 parents’ cell re-read (X171), Budapest 1940 entry 1644 note (X172), Washington death certificate DE_1995025934 (X173), naturalization index 1954 (X174), Gravez/Haifa burial index (X175), 1946 Budapest survivor register (X176), São Paulo indices and Folha notices (X177), NARA/VHA negative checks (X178), newspaper notices and 1981 Yizkor list (X179), Kecskemét cemetery index (X180), 1984 Grossman memorial book check (X181), CDEC Milan records (X182), Harc village chronicle (X183); `research/schonberger/browse_madeleine_dec25.md`, `browse_madeleine_dec25_findings.json`; `research/justus/browse_dec25.md`, `browse_dec25_findings.json`.")
add_ids(c7, people=['J_LadislauKrausz', 'J_JakobJustitz', 'J_RosiBien', 'J_HermannJustus', 'J_AbrahamGuthmann', 'J_PepiWeiss', 'J_HermannErmanno', 'J_GaborBano', 'J_HelenaMeisel', 'J_LajosFriedenthal'],
        sources=['X168', 'X169', 'X170', 'X171', 'X172', 'X173', 'X174', 'X175', 'X176', 'X177', 'X178', 'X179', 'X180', 'X181', 'X182', 'X183'])

# ===========================================================================
# Chapter 8 — How we know
# ===========================================================================
c8 = ch['ch8']
c8_p0 = (
    "This book rests on paper and on people, and it tries to keep them distinct. The papers now include the Hőgyész civil registers: George Justus's birth entry of 14 August 1913 (entry no. 94), his parents' marriage entry of 3 November 1912 (entry no. 34), the Pécs birth entry of József (1918, no. 124), the Kecskemét death entry of Rafael Friedenthal (1913, no. 1028), the Kecskemét marriage entry of Ignác Friedenthal (1902, no. 344), the Budapest death entries of Adolfine Rubin Taubmann (1927, no. 90) and Benedek Goitein (1921, no. 1202), and the Budapest marriage entry of Ferenc Jusztus (1940, no. 1644, with its later court annotation); the Oradea civil registers: marriage entry 141 (1914), birth entry 931 (1916, Madeleine’s own, with three Romanian marginal annotations), birth entry 385 (1918, Gabriella) and death entry 2025 (1916, the unrelated 73-year-old); and George R. Justus’s Washington death certificate of 1995. "
    "They sit beside the 1950 census sheet for the Justus household at 2827 30th Ave W, Seattle, read on the original NARA image, and George's 1995 obituary in *The News Tribune* of Tacoma. The earlier chapters add certificates from the Washington State Digital Archives, the original 1950 census sheet for the David Morton household at 18317 Sorrento, Montana state and county death and marriage records, English birth and marriage indexes and London parish registers, passenger lists from 1907, 1921 and 1948, Ontario's 1932 Windsor marriage index, David Morton's 1926 naturalization declaration, JRI-Poland indexes, Riksarkivet's DDSS Swedish register, the Statutes at Large, a state senate resolution, University of Michigan records, a 1949 Detroit church booklet, a Waterloo directory, architectural and funeral-home obituaries, Find a Grave memorials, and the family's MuchLoved memorial. "
    "The people include the sons and daughters who filled out Yad Vashem Pages of Testimony — among them János Justus, who recorded his parents Lajos and Friderica in São Paulo on 4 October 1989 — the family members who sat for Quinn Hancock's 2018 documentary, and Quinn's own account of the Goldstein surname. No DNA test was used, no living relative was interviewed for this edition beyond the family's own memories, and nothing here was purchased."
)
replace_para_starting(c8, 'This book rests on paper and on people', c8_p0)

# paragraph 1: preserve the head, replace the tail beginning with the 2026 Fredi follow-up
p1 = c8['paragraphs'][1]
marker = 'The 2026 Fredi follow-up began with official state-archive indices'
if marker in p1:
    head = p1.split(marker)[0].rstrip()
else:
    # already patched: take everything before the new tail marker
    m2 = 'The 2026 Fredi follow-up began with official state-archive indices'
    if m2 not in p1:
        raise SystemExit('chapter 8 method marker not found')
    head = p1.split(m2)[0].rstrip()
new_tail = (
    "The 2026 Fredi follow-up began with official state-archive indices, a Swedish family-tree page, periodical OCR and search snippets; the Europe pass-2 follow-up then downloaded and read three Oradea register images (1914 entry 141, 1916 entry 931, 1918 entry 385) that name one couple: Schönberger Jenő, born 18 May 1891 to Sámuel Schönberger and Johanna Bleier, a shop assistant, and Berger Hani/Jani, born 4 April 1890 to Salamon Berger and Regina Leitmann. "
    "The browser re-pass of 25 December 2026 went back to the register images and the marginal notes and corrected the index-only inferences that had stood in between. The “Magdolna” born on 2 September 1916 in entry 931 (book BH-F-00032-01509-00059, printed p. 236) is Madeleine herself: the entry is her own birth record, its three Romanian annotations name Ladislau Krausz (married at Oradea 7 May 1935, act 254-1935; divorced 9 January 1946, judgment 1445) and George Justus (married at Satu Mare 28 February 1946, act 68-1946), and the family date of 2 October 1916 is probably a confusion with the 3 October registration. The “Magdolna Schönberger” death indexed on 26 November 1916 proved on the image to be entry 2025, a 73-year-old wife of Mihály Schönberger, not an infant. "
    "Madeleine’s own entry names her mother Berger Jani/Hani and her father Jenő, so her parents are documented: Jenő Schönberger (b. 18 May 1891) and Hani/Janka Berger (b. 4 April 1890), one woman under the variants Hani, Hanni, Jani, Janka and Johanna, and the 1914, 1916 and 1918 records match Yad Vashem 17492892. Gabriella’s entry 385 gives her parents’ ages as 28 and 27 and its annotation records her civil death on 29 April 1945, death act no. 1132 of 2 September 1946, entered on 19 December 1946; the earlier reading of “2 September 1945” was wrong. "
    "The Yizkor “Ella” is Gabriella, who married Tibor Stern in January 1941; a “Schönberger Imre” who married Éva Ádler at Oradea in April 1944 is probably the Yizkor Imre and probably a brother, but no record names his parents and he is not added as a person. The 1984 Grossman memorial book’s Hebrew necrology lists only Chaim/Lea and Rudolf/Esther/Anna/Kato Schönberger, so Yad Vashem’s “Tel Aviv 1984” source label for the four items is unsupported; they are in the 1981 A Tegnap városa list. "
    "The original Pages of Testimony were viewed as images: Gabriella’s handwritten form signed by Tibor Stern at Ramat Hasharon on 13 September 1999 and Janka’s typed researcher’s form submitted by Xavier Messalati in 2008. NARA’s Kansas City alien-case-file index (2.57 million records) has no A-6989540 and no family match; USC Shoah Foundation’s index lists a Tibor Stern (code 35601), an Emil Shonberger (10022) and an Eva Speter (17879) as leads only; and the 1948 manifest remains unseen. "
    "On the Justus side the same re-pass corrected Rafael Friedenthal’s father from “Lajos” to Saul Friedenthal, reading the 1913 Kecskemét death entry at 4× zoom; the Hőgyész family book independently names Saul but gives Rafael’s mother as Helena Meisel (d. before 1880), conflicting with Róza Mandel in the death entry — both are kept. The family book supplies Móricz and Nina’s parents and grandparents (Jakob Justitz and Rosi Bien; Abraham Guthmann and Pepi Weiß; Hermann Justitz and Hani Engel; Salamon Bien and Esther Kohn), compiled only. George’s Washington death certificate (DE_1995025934) records his parents, the informant Madeleine, and cremation on 1 September 1995 at Bonney-Watson; his naturalization index entry gives 15 February 1954 at Seattle, certificate 7165452. Ferenc’s 1940 marriage entry carries a later Budapest court note (case 96/1950, begun 7 March 1950, decided 8 May 1957), most probably a divorce annotation, and the witness signature “Jusztus János” in place of the named Jusztus Lajos. József’s death at Haifa on 28 July 1976 and burial in Sde Yehoshua (Kfar Samir), block ו, row 30, spot 62, are documented by the Haifa Hevra Kadisha index; Verona Goitein’s grave is recorded at Kecskemét, plot 11/978; Sándor Jusztusz of Budapest is not a brother, since the 1946 survivor register gives his mother as Guttmann Linka; and the São Paulo records make Janos → Roberto probable-strong without yet naming Janos’s parents. "
    "Other things remain index-only or unread: the APESP Delegacia index (X132) and the Rio de Janeiro immigration-card index (X147) for Alfred Schonberger; the 1920 Oradea birth register BH-F-00032-01509-00062, catalogued but not digitised and absent from the online index; the death-index image for Samuel Schönberger (30 October 1916); and the 1935 Krausz marriage act, the 1946 divorce judgment and the 1946 Satu Mare marriage act cited only in the marginal notes. The Geni/MyHeritage tree naming Klara Koller and Emeric was read only in snippets, and Yad Vashem 17492892 is researcher-submitted testimony that Jenő died at Wille on 9 February 1945."
)
c8['paragraphs'][1] = head + ' ' + new_tail

c8_p3 = "\n".join([
    "- Who was Marta Justus’s biological father? No record names him. Ladislau (László) Krausz, Madeleine’s husband from 7 May 1935 to 9 January 1946, is the strongest lead; his marriage act 254/1935, the divorce judgment 1445/1946 and Marta’s Oradea birth registration of July 1937 have not been viewed.",
    "- Which ship brought George, Madeleine and Marta to New York in 1948? Magdalena and Marta are high-confidence index matches, but the “Georges Justus” row is ambiguous — an Arolsen record describes a different Justus Georges, born at Pécs in 1895 — and the manifest, the original Social Security application and Madeleine’s naturalization petition remain to be read. George’s naturalization index entry (15 February 1954, Seattle, certificate 7165452) is found, but the petition image is login-restricted.",
    "- Will a São Paulo civil death record or an immigration card name Janos Justus as the son of Lajos and Friderika, proving the link to Roberto Justus? The 1946 Budapest survivor register, the São Paulo marriage indices and the Folha burial notices make it probable-strong, but no record yet names his parents.",
    "- Do the 1889 Hőgyész and Mucsi birth registers give 20 September or 12 September for Lajos, and 3 May or 1 May for Friderika? The registers are identified (MNL X 5416, box A3535, vol. 370/4, film 4651) but blocked by Cloudflare and login walls. And will a record name Verona Goitein explicitly as a daughter of Hermann Goitein and Sarolta Teller?",
    "- Will the Hőgyész registers confirm the family book’s earlier generations — Jakob Justitz and Rosi Bien, Abraham Guthmann and Pepi Weiß, Hermann Justitz and Hani Engel, Salamon Bien and Esther Kohn — and resolve the family book’s Helena Meisel against Róza Mandel as Rafael Friedenthal’s mother?",
    "- What became of Lajos's brothers Armin, Adolf and Salamon, and of his sister Etel's family? The Hőgyész family book says only “deceased.”",
    "- Will the 1920 Oradea birth register BH-F-00032-01509-00062 (catalogued, not digitised) or the 1916–1921 index 00098 name Alfred/Alfréd as son of Jenő and Hani/Janka? Does the 1920 entry, the APESP card image (id 3273460) or the 1953 Belém marriage record prove Fredi = Alfredo? And when and where did Fredi die, and where is he buried? His three living children (born 1956–1959) are not named in this archive.",
    "- Is the “Schönberger Imre” who married Éva Ádler at Oradea in April 1944 a son of Jenő and Hani/Janka, and therefore a brother of Madeleine? He is probably the Yizkor Imre, but no record names his parents. Klara Koller née Schönberger and Emeric Schönberger are named only in the Geni/MyHeritage tree; a “Schonberger Klara” birth index row of 6 January 1915 exists (parents unread) and may be the tree’s Klara; the 1912 Karolina, 1917 Pal and 1917 Fridolin rows are unassigned, and Pal cannot be Hani’s child.",
    "- Can a Nova Scotia baptism or other record name John A. Hancock as a son of Thomas Tyley Hancock and Maria Catherine Salsman, and explain why his Montana records said Boston? His death, burial and his parents' probable identity are documented; the parent link is medium-high.",
    "- How did Clara Ahnfeldt acquire the surname Ahnfeldt, and was the Riseberga Clara Elise born in 1876 really her? The identification is probable, not proved; Carl Ahnfeldt has not been found in Swedish records.",
    "- Was Sarah Ann Burgess's father William Henry Burgess, William Dawe Burgess, or a third form? And what was the family's 1901 Mile End street address?",
    "- Will a record name Hannah Jakubowicz and Abraham Jakubowitz as siblings, making David and Goldie first cousins? The shared father's and mother's names and the Hebrew stones make it probable only.",
    "- Which Goldstein or Birenholc relatives remained in Poland and were murdered in the Holocaust? No victim is yet matched; the Częstochowa candidate clusters are unlinked leads only.",
    "- What was Goldie's exact birthplace? Toronto, 9 March 1910 is on her stone, but the 1940 and 1950 censuses say Michigan and no Ontario birth record was found.",
    "- Is Mary Catherine Marshall a daughter of Christian Marshall and Catherine Mackin? The case is strong but not closed.",
    "- Who was the father of Henry Nunnold (1841–1896), and how does he connect to the Nunnolds of Hornbach?",
])
c8['paragraphs'][3] = c8_p3

c8_p4 = (
    "Warnings about look-alikes. There was another György Justus born at Hőgyész in the same year — on 9 February 1913, son of Jakob Jonathan Justus and Theresia Kohn — and he must not be fused with George Robert Justus (born 14 August 1913, son of Lajos); the Hőgyész family book lists them separately. "
    "The Hőgyész Jusztusz and Friedenthal families who appear in Yad Vashem's database are unlinked leads except where a record names a parent — the Rachel, Imre Yaakov, Mária, Judit, Sándor, Jenő, Béla, Bella and Győző Viktor Jusztusz records, and the Margit and Károly Friedenthal records, are recorded in the research notes and are not presented as proved relatives. Károly Friedenthal of Hőgyész/Szekszárd was probably a son of an Ignác Friedenthal and Gizella Blau of Kereki, not of Rafael’s son Ignác; Sándor Jusztusz of Budapest (b. 1897) is not Lajos’s brother, because the 1946 Budapest survivor register gives his mother as Guttmann Linka. "
    "The earlier separation of a second Jenő Schönberger from Madeleine’s father is withdrawn: Madeleine’s own birth entry 931 names her father Schönberger Jenő and her mother Berger Jani/Hani and carries the annotations naming Ladislau Krausz and George Justus, so the parents are documented as Jenő b. 18 May 1891 and Hani/Janka Berger. The 1912 Karolina, 1915 Klara, 1917 Pal and 1917 Fridolin birth-index rows are unassigned; Pal cannot be Hani’s child, and none is merged. Other Oradea Schönberger households remain unlinked. The Yizkor “Ella” is Gabriella, not a separate sibling; “Schönberger Imre”, the stocking weaver who married Éva Ádler in April 1944, remains an unlinked probable brother. The 1948 “Georges Justus” New York index row is ambiguous, since an Arolsen record describes a separate Justus Georges born at Pécs in 1895. "
    "The Fredi trail has its own same-name people: the São Paulo foreigner index's single Israeli Alfred Schonberger (id 3272994, R.E. 1955, parents Sigmund and Irene) and the Rio card Alfred Schonberger born 20 February 1930 at Novi Sad, arriving 1954, with parents Sigmund and Irene, are not our Alfred; the only Schonberger in the APESP Hospedaria index is Albert Schönberger, a Catholic born about 1881 who arrived in 1920; and a 1989 USHMM oral history with an Alfred Schonberger gives no birth data. Living São Paulo professionals “Alfredo Schonberger” and “Alfredo Schonberger Junior”, and an STF pension case naming an Alfredo Schonberger (2010), are unlinked same-name traces, not proved family. The Częstochowa Birenholc and Moshe Aaron Goldstein families are unlinked candidates, not proved relatives. "
    "From here the work is straightforward: the Satu Mare marriage act 68/1946 and Oradea marriage act 254/1935, the divorce judgment 1445/1946, the non-digitised 1920 Oradea birth register, the 1889 Hőgyész birth registers, the 1948 manifest and Madeleine’s naturalization petition, the São Paulo civil death record, and the memories of the surviving family. This is a living archive. If you know a missing name, a photograph with the people named on the back, a date, or a story someone told you, add it. The next edition will be better for it."
)
replace_para_starting(c8, 'Warnings about look-alikes.', c8_p4)

fix_source_tail(c8,
    "Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Magdolna birth entry 431 (X162), death index rows (X163), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166), 1940–1952 transit check (X167); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`.",
    "Europe pass-2 register readings: Oradea marriage entry 141 (X160), Gabriella birth entry 385 (X161), Madeleine birth entry 931 (X162), death index rows and entry 2025 (X163, X169), sibling index rows (X164), 1920 register status (X165), Yad Vashem 17492892 (X166), 1940–1952 transit check (X167); `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`. Browser re-pass of 25 December 2026: `research/schonberger/browse_madeleine_dec25.md`, `browse_madeleine_dec25_findings.json`; `research/justus/browse_dec25.md`, `browse_dec25_findings.json`; Oradea birth entry 931 and annotations (X162, X168), death entry 2025 (X169), Online-OFB Hőgyész family reports (X170), Kecskemét 1913 parents’ cell re-read (X171), Budapest 1940 entry 1644 note (X172), Washington death certificate DE_1995025934 (X173), naturalization index 1954 (X174), Gravez/Haifa burial index (X175), 1946 Budapest survivor register (X176), São Paulo marriage indices and Folha notices (X177), NARA KC index and VHA leads (X178), newspaper notices and 1981 Yizkor list (X179), Kecskemét cemetery index (X180), 1984 Grossman memorial book check (X181), CDEC Milan records (X182), Harc village chronicle (X183).")
add_ids(c8, people=['J_LadislauKrausz', 'J_JakobJustitz', 'J_RosiBien', 'J_HermannJustus', 'J_AbrahamGuthmann', 'J_PepiWeiss', 'J_HermannErmanno', 'J_GaborBano', 'J_HelenaMeisel', 'J_LajosFriedenthal'],
        sources=['X168', 'X169', 'X170', 'X171', 'X172', 'X173', 'X174', 'X175', 'X176', 'X177', 'X178', 'X179', 'X180', 'X181', 'X182', 'X183'])

# ===========================================================================
# Global stale-phrase checks across all chapters
# ===========================================================================
stale_terms = [
    "entry 431", "entry (Folyó szám) 431", "p. 240", "page 240",
    "Lajos Friedenthal", "Mr. Krausz", "Mr Krausz",
    "Madeleine birth entry missing", "Madeleine’s own birth record has not been found",
    "Madeleine's own 2 October 1916 birth entry has not been found",
    "their records are not this family's", "another Jenő Schönberger in Oradea",
    "must not be confused with a different Jenő", "two Jenős, two Berger wives",
    "Hani = Janka is not directly proved", "the equation is unproved",
    "their infant daughter Magdolna",
]
soft_ok = {
    "Hani = Janka is not directly proved": "Hani/Janka are naming variants of one woman",
}
for c in data['chapters']:
    blob = '\n'.join(c.get('paragraphs', []))
    for term in stale_terms:
        if term in blob:
            raise SystemExit(f'stale phrase remains in {c["id"]}: {term}')

# unqualified "2 October 1916" must always be qualified as family date / card / error
for c in data['chapters']:
    for p in c.get('paragraphs', []):
        idx = 0
        while True:
            idx = p.find('2 October 1916', idx)
            if idx < 0:
                break
            w = p[max(0, idx - 180): idx + 180].lower()
            if not any(k in w for k in ('family', 'obituary', 'rio', 'error', 'registration')):
                raise SystemExit(f'unqualified 2 October 1916 claim in {c["id"]}: ...{p[max(0,idx-90):idx+90]}')
            idx += 5

json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('patched', PATH, 'chapters', len(data['chapters']))
