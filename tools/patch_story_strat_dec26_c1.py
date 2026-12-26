# -*- coding: utf-8 -*-
"""Patch research/story_chapters.json for the 26 December 2026 strategy pass C1
(Fredi/Schönberger + Justus). Run once, then tools/sync_story_md.py."""
import io
import json
import os

ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
PATH = os.path.join(ROOT, 'research', 'story_chapters.json')
data = json.load(open(PATH, encoding='utf-8'))
CH = {c['id']: c for c in data['chapters']}


def para(chid, idx):
    return CH[chid]['paragraphs'][idx]


def setp(chid, idx, text):
    CH[chid]['paragraphs'][idx] = text


def repl(chid, old, new, count=1):
    n = 0
    for i, p in enumerate(CH[chid]['paragraphs']):
        if old in p:
            CH[chid]['paragraphs'][i] = p.replace(old, new)
            n += p.count(old)
    if n != count:
        raise SystemExit('repl failed in %s: expected %d got %d for %r' % (chid, count, n, old[:80]))


def appendp(chid, idx, extra):
    CH[chid]['paragraphs'][idx] = CH[chid]['paragraphs'][idx].rstrip() + ' ' + extra


def add_ids(chid, persons=(), sources=()):
    ch = CH[chid]
    ch['personIds'] = list(dict.fromkeys(list(ch.get('personIds', [])) + list(persons)))
    ch['sourceIds'] = list(dict.fromkeys(list(ch.get('sourceIds', [])) + list(sources)))


NEW_SOURCES = [f'X{i}' for i in range(209, 237)]

# ===========================================================================
# Chapter 2 — Oradea / the Schönberger family
# ===========================================================================
old_fredi_ch2 = ('The brother remembered as Fredi is, with high probability, Alfredo (Alfred) Schönberger, born on 31 March 1920 at Oradea; '
                 'the register that would contain his birth, book BH-F-00032-01509-00062 (1919–1920), is catalogued but not digitised, and no '
                 'index entry for Alfred/Alfréd exists.')
new_fredi_ch2 = ('The brother remembered as Fredi is, with high probability (probable-high, B+), Alfredo (Alfred) Schönberger / Alfred '
                 'Schoenberger, born on 31 March 1920 at Oradea. The Arolsen Archives ICEM nominal roll (original image, RefCode 8310760) '
                 'records “SCHOENBERGER, Alfred”, born 31 March 1920 at Oradea, a furrier, Romanian citizen, last resident in Stockholm, and '
                 'his wife Eivor, born 29 October 1929 at Stockholm, sailing on the MS “Charles Tellier” from Hamburg for Santos on 25 July '
                 '1953. The register that would contain his birth, book BH-F-00032-01509-00062 (1919–1920), is still catalogued but not '
                 'digitised, no index entry for Alfred/Alfréd exists, and the Oradea Jewish community birth registers are not digitised either; '
                 'no record read uses the name Fredi or names Jenő and Janka as his parents directly. Yad Vashem record 12611449 (“Magda '
                 'Schönberger”, b. 1918 Oradea, mother Hani née Berger) is a 1945 Romanian deportation-list entry, not a death list and not '
                 'proof: the most economical reading is Madeleine herself, deported from Oradea in 1944 and a survivor, with the birth year '
                 'mis-stated as 1918 (or mixed with sister Gabriella b. 1918).')
repl('ch2', old_fredi_ch2, new_fredi_ch2)

old_jeno_ch2 = ('Yad Vashem item 17492892, researcher-submitted testimony, records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna '
                'née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air '
                'attack on the transport.')
new_jeno_ch2 = ('Yad Vashem item 17492892, researcher-submitted testimony, records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna '
                'née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air '
                'attack on the transport; the Buchenwald deceased list, prisoner card and ITS certified extract now document the same fate in '
                'original records: prisoner 52484, arrived at Buchenwald on 17 June 1944, died on 9 February 1945 at KL Buchenwald-Wille in '
                'an air raid (Tod durch Luftangriff).')
repl('ch2', old_jeno_ch2, new_jeno_ch2)
appendp('ch2', 6, 'Strategy pass of 26 December 2026: Arolsen ICEM nominal roll (X209), Buchenwald prisoner card, deceased list and ITS '
                  'certified extract (X210–X212), TJSP Itu alvará sentence (X213), TJPA Belém inventory (X214), DOSP notices (X215–X216), '
                  'DJSP 2022 and CNPJ/property records (X217–X221), Yad Vashem 12611449 (X222), Geni 2013 snippet (X223), namesake exclusions '
                  '(X224); `research/schonberger/strat_dec26_fredi_brazil.md`, `strat_dec26_fredi_europe.md`, `research/justus/strat_dec26_justus.md` '
                  'and their findings JSON.')
add_ids('ch2', persons=['J_Eivor'], sources=['X209', 'X210', 'X211', 'X212', 'X213', 'X214', 'X215', 'X216', 'X217', 'X218', 'X219', 'X220', 'X221', 'X222', 'X223', 'X224'])

# ===========================================================================
# Chapter 3 — Holocaust
# ===========================================================================
old_jeno_ch3 = ('Yad Vashem item 17492892 records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née '
                'Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport.')
new_jeno_ch3 = ('Yad Vashem item 17492892, researcher-submitted testimony, records Jenő Schönberger, born 18 May 1891 to Szamuel and Johanna '
                'née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air '
                'attack on the transport; the Buchenwald deceased list, prisoner card and ITS certified extract now document the same fate in '
                'original records: prisoner 52484, arrived at Buchenwald on 17 June 1944, died on 9 February 1945 at KL Buchenwald-Wille in '
                'an air raid (Tod durch Luftangriff).')
repl('ch3', old_jeno_ch3, new_jeno_ch3)
repl('ch3',
     'In memory of Jenő Schönberger (b. 18 May 1891), deported in 1944 and recorded at Yad Vashem as dying at Wille on 9 February 1945,',
     'In memory of Jenő Schönberger (b. 18 May 1891), deported in 1944, recorded at Yad Vashem as dying at Wille on 9 February 1945 and '
     'documented in the Buchenwald deceased list and ITS extract as prisoner 52484, arrived 17 June 1944, died 9 February 1945 at KL '
     'Buchenwald-Wille in an air raid,')
appendp('ch3', 5, 'Yad Vashem record 12611449 (“Magda Schönberger”, b. 1918 Oradea, mother Hani née Berger, 1945 Romanian deportation list, '
                   'status deported) is noted as an evidence note, not proof; it is best read as Madeleine with a birth-year error rather than '
                   'as a third sister or a death record.')
appendp('ch3', 9, 'Strategy pass of 26 December 2026: Buchenwald prisoner card, deceased list and ITS certified extract for Jenő Schönberger '
                  '(X210–X212, original images); TJPA Belém inventory for Eivor (X214); Yad Vashem 12611449 (X222); `research/schonberger/strat_dec26_fredi_europe.md`.')
add_ids('ch3', sources=['X210', 'X211', 'X212', 'X214', 'X222'])

# ===========================================================================
# Chapter 4 — New York, Seattle and Fredi / Brazil
# ===========================================================================
repl('ch4',
     'Rafael had been married first to Natália Braun; their son Ignác, born at Bátaszék in 1875, was a grocer in Kecskemét and probably '
     'Friderika’s paternal half-brother.',
     'Rafael had been married first to Katalin Braun, named in Ignác’s 1902 Kecskemét marriage entry 344 as “néhai Friedenthal Rafaelné '
     'született Braun Katalin” (a higher-resolution re-read in 2026 corrected an earlier tentative reading of her given name); their son '
     'Ignác, born at Bátaszék in 1875, was a grocer in Kecskemét and probably Friderika’s paternal half-brother. The FamilySearch tree also '
     'gives Rafael and Katalin a son Samuel Friedenthal (b. 1866), whose 1905 New York State Census household and son Sidney’s 1922 Lucas '
     'County, Ohio marriage naming Samuel Friedenthal and Sophia Katz were viewed on original images — a tree link only, not added as a person.')

repl('ch4',
     'János, born at Pécs on 1 March 1920, survived and went via Paris to Brazil, where he became a civil engineer and builder in São Paulo.',
     'János, born at Pécs on 1 March 1920, survived; an Arolsen Archives IRO/Paris nominal list records Janos, Lidia and Julianna Justus '
     'embarking at Marseille on the S/S “Florida” on 3 April 1949 for Brazil, beside the family memoir’s account of leaving via Paris in '
     '1948, and he became a civil engineer and builder in São Paulo.')
repl('ch4',
     'FamilySearch São Paulo marriage-index entries for their daughters Julianne (1966) and Catarina (1972) name Janos and Lidia, and Folha '
     'de S.Paulo burial notices place both in block q. 114 of the Cemitério Israelita do Butantã (Lídia 2005, Janos 2013).',
     'FamilySearch São Paulo marriage-index entries for their daughters Julianne (1966) and Catarina (1972) name Janos and Lidia, and Folha '
     'de S.Paulo burial notices place both in block q. 114 of the Cemitério Israelita do Butantã (Lídia 2005, Janos 2013). New York State '
     'passenger lists (index only) show Janos, Lidia, Julianne and Roberto Luiz Justus (b. 30 April 1955) arriving together at New York on '
     '23 December 1958, 3 January 1961 and 2 September 1961.')

setp('ch4', 4,
     "George's own American record begins with two dated index rows. On 31 January 1948 “Magdalena Justus” and “Marta Justus” arrived at New "
     "York from Rome (T715 image NYT715_7540-0729); on 18 June 1948 “George Justus” — index age about 34, born about 1914 — arrived from "
     "Geneva (NYT715_7616-0433). Both images contain only a handful of passengers from inland cities (Rome, Geneva, Paris, Athens, “London "
     "Airport”), with no ship name, the format of aircraft manifests rather than ocean liners; that is a grade B interpretation, and neither "
     "image has been viewed. The same search finds no 1948 New York row for a Georges Justus born in 1895; the Arolsen record of a Justus "
     "Georges born at Pécs in 1895 is therefore a separate person. Their son Peter was born in Manhattan on 6 March 1948 (New York City birth "
     "index certificate 8621) — five weeks after his mother and sister’s indexed arrival and about three months before his father’s indexed "
     "arrival; both facts are presented here without resolving them. The 1950 census records Peter as two years old and born in New York. A "
     "Social Security number was issued in Washington in October 1949, a derivative transcript of the application gives George’s parents as "
     "“Louis Justus and Friderika Friedenthal,” and his 1995 obituary says he “resided in King Co. since 1949”; his death certificate gives "
     "47 years in the county, from about 1948. On 5 November 1953 Madeleine Joan Justus and George Robert Justus both petitioned for "
     "naturalisation at Seattle, and both took the oath on 15 February 1954 (Ancestry Washington petitions index; George’s certificate no. "
     "7165452, FamilySearch index); the petitions list the children Peter Gabor Justus and Martha Eva Justus Krauss / Martha Eva Justus. The "
     "petition images are login-restricted and were not viewed. Madeleine's obituary adds the family story that an opportunity to work with "
     "Boeing brought them to Seattle; it is family narrative, not verified.")

setp('ch4', 9,
     "Madeleine's brother Fredi lived in Brazil. Family memory says he was also known as Alfredo, and a Geni/MyHeritage tree lists an "
     "Alfredo Schönberger among her siblings. The decisive European record is the Arolsen Archives ICEM nominal roll (original image, RefCode "
     "8310760): “SCHOENBERGER, Alfred”, born 31 March 1920 at Oradea, a furrier, Romanian citizen, last resident in Stockholm, and his wife "
     "“Eivor”, born 29 October 1929 at Stockholm, Lutheran, on the “PEP MOVEMENT TO BRAZIL ON MS ‘CHARLES TELLIER’ — EX HAMBURG/GERMANY ON "
     "25TH JULY 1953”, destination Santos, sponsor Nikolaus Schiller, c/o N. Schiller, Rua Barão de Itapetininga 221, São Paulo. Alfred’s "
     "Romanian passport 15711 was issued at Stockholm on 12 May 1952, his Brazilian visa 173 on 19 May 1953; Eivor held Swedish passport HK "
     "1284 (8 May 1953) and visa 174. This record anchors the Rio de Janeiro immigration-card index (Alfred Schönberger, born 31 March 1920 "
     "at “Orada Romania”, arrival 1953), the São Paulo state archive Delegacia de Estrangeiros index (Alfred Schonberger, son of Eugen "
     "Schonberger and Hanna Berger, R.E. issued 1953 — the card-issue year, not an arrival year) and the Segerstedt genealogy, which gives "
     "Eivor’s birth at Stockholm on 29 October 1929, her parents Rudolf Nilsson and Sigrid Margareta Renström, marriage at Belém in 1953, "
     "three children born 1956–1959 (living; details withheld), and her death at Belém on 20 March 2001. The July 1953 roll already calls "
     "Eivor his wife while Segerstedt says the marriage was at Belém in 1953; the marriage record has not been seen. In 1961 Madeleine "
     "herself appears in both Brazilian indices — a São Paulo R.E. issued in 1961 (page 33; all other fields blank) and a Rio card arriving "
     "in 1961 with “Relative(s): Eugene, Johanna” — probably a visit to her brother. In Brazil the gazettes of 23 August 1969 and 6 April "
     "1972 place Alfred and Eivor at Largo do Paissandu 72, 24º andar, São Paulo, as partners in Artesanato Merk S/A (Rua Conselheiro João "
     "Alfredo 500, CNPJ 63.060.669/0001-99, 1971–2008) with Nikolaus and Magda Schiller; in 1972 Eivor is “sueca” with R.E. 1.816.159 and "
     "Alfred is “brasileiro” (implying naturalisation between 1953 and 1972, a lead not proved). They were partners in the Belém company "
     "Camexim from 1991/1996, linked to the Nalle Nil toy factory at Itapecerica da Serra (1980–2008), and held the Atibaia house at Rua "
     "Arco Íris 14, Jardim Imperial (IPTU 2011–2013), Juquitiba lots and a Belém property. An “Alfredo Schönberger” published four numismatic "
     "articles in the Sociedade Numismática Brasileira’s Boletim in 2002–2004 and is counted in its 2021 author tally; he is probably the "
     "same man. Eivor’s Belém inventory (TJPA, 8ª Vara Cível, process 0017693-56.2001.8.14.0301, DJPA 2011–2014) names the heirs as Alfred "
     "and their three children (names withheld); the children renounced their shares, and by sentence of 8 May 2012 (republished 25 September "
     "2012) the estate passed to Alfred except apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo; the formal de partilha "
     "was homologated in 2014. The exact death date 20 March 2001 remains Segerstedt-only. Alfred Schonberger died on 12 July 2013, as the "
     "TJSP Foro de Itu/SP alvará sentence (process 1004177-15.2017.8.26.0286, Judge Andrea Leme Luchini, 11 September 2017; DJSP 15/09/2017 "
     "p. 601) recites from his death certificate (case p. 17, not viewed). The sentence names his three adult children (names withheld here), "
     "describes him as an INSS pensioner and says nothing about the place of death or burial; both remain unknown. He is not in the four São "
     "Paulo Chevra Kadisha cemeteries, the Swedish grave index or Find a Grave; in 2022 the Atibaia tax execution names “Alfred Schonberger "
     "- Espolio”. Two namesakes are excluded: the São Paulo Alfredo Schonberger who died c. 2012 (inventory 0077274-20.2012.8.26.0002, widow "
     "Rosina) and Alfredo Schoenberger (1918–1993) of Irati, Paraná. The identification Fredi = Alfredo/Alfred rests on converging primary "
     "records, a secondary genealogy, family memory and the Oradea registers; it is probable-high (B+), not proved by one record using the "
     "name Fredi or naming Jenő and Janka as his parents. His birth on 31 March 1920 falls in Oradea civil birth book BH-F-00032-01509-00062 "
     "(1919–1920), catalogued but not digitised; no index entry for Alfred or Alfréd exists, and the Oradea Jewish community registers are "
     "not digitised either. His parents were probably Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and "
     "Hani/Jani/Janka Berger (b. 4 April 1890, daughter of Salamon Berger and Regina Leitmann), married at Oradea on 29 March 1914; the "
     "1914, 1916 and 1918 registers and Madeleine’s own entry 931 name one couple. The death certificate, the 1920 birth entry, the Belém "
     "marriage record and Eivor’s civil death record remain unseen.")

appendp('ch4', 10, 'Strategy pass of 26 December 2026: Arolsen ICEM nominal roll (X209), Buchenwald prisoner card/deceased list/ITS extract '
                   '(X210–X212), TJSP Itu alvará sentence (X213), TJPA Belém inventory (X214), DOSP 1969/1972 (X215–X216), DJSP 2022 (X217), '
                   'CNPJ records for Artesanato Merk, Nalle Nil and Camexim (X218–X220), property records (X221), Yad Vashem 12611449 (X222), '
                   'Geni 2013 snippet (X223), namesake exclusions (X224), 1948 New York arrivals (X225), Peter’s Manhattan birth index (X226), '
                   'Washington naturalisation petitions 1953/1954 (X227), Marta’s Bonney-Watson obituary (X228), New York State passenger lists '
                   '1958–1961 (X229), Arolsen S/S Florida list 1949 (X230), Gábor Bánó draft card (X231), Samuel Friedenthal 1905 census (X232), '
                   'Sidney Friedenthal 1922 marriage (X233), Kecskemét entry 344 re-read (X234), Eperjes Goitein marriage 1852 (X235), Ladislau '
                   'Krausz 1948 index row (X236); `research/schonberger/strat_dec26_fredi_brazil.md`, `strat_dec26_fredi_europe.md`, '
                   '`research/justus/strat_dec26_justus.md` and their findings JSON.')
add_ids('ch4', persons=['J_Eivor', 'J_Natalia', 'J_Ignac', 'J_Roberto'],
        sources=['X209', 'X210', 'X211', 'X212', 'X213', 'X214', 'X215', 'X216', 'X217', 'X218', 'X219', 'X220', 'X221', 'X222', 'X223',
                 'X224', 'X225', 'X226', 'X227', 'X228', 'X229', 'X230', 'X231', 'X232', 'X233', 'X234', 'X235', 'X236'])

# ===========================================================================
# Chapter 7 — Geography
# ===========================================================================
repl('ch7',
     'Jenő is recorded at Yad Vashem as deported in 1944 and dying at Wille on 9 February 1945; the registers call his wife Hani or Jani,',
     'Jenő is recorded at Yad Vashem as deported in 1944 and dying at Wille on 9 February 1945, and the Buchenwald deceased list, prisoner '
     'card and ITS certified extract document prisoner 52484, arrived 17 June 1944, died 9 February 1945 at KL Buchenwald-Wille in an air '
     'raid; the registers call his wife Hani or Jani,')
repl('ch7',
     'The 1920 register that would name Fredi’s parents is catalogued but not digitised.',
     'Fredi’s 1920 birth entry is still in the non-digitised book BH-F-00032-01509-00062; the Arolsen ICEM nominal roll of 25 July 1953 '
     'first names him as Alfred Schoenberger, born 31 March 1920 at Oradea, furrier, Romanian citizen, last resident in Stockholm, sailing '
     'with his wife Eivor on the MS Charles Tellier from Hamburg for Santos.')

setp('ch7', 2,
     "**Belém and São Paulo.** From Oradea, Fredi — probably Alfredo (Alfred) Schönberger / Alfred Schoenberger — reached Brazil on the MS "
     "“Charles Tellier”, sailing from Hamburg on 25 July 1953 with his wife Eivor for Santos under the ICEM PEP movement, sponsored by "
     "Nikolaus Schiller. The Arolsen nominal roll records him as a furrier, born 31 March 1920 at Oradea, Romanian citizen, last resident in "
     "Stockholm, and Eivor as born 29 October 1929 at Stockholm. The Segerstedt page places their marriage at Belém in 1953 (the roll already "
     "calls her his wife), gives three children born 1956–1959 (living; details withheld), and places Eivor’s death at Belém on 20 March "
     "2001 — a date still resting on Segerstedt alone, though her Belém inventory (TJPA 0017693-56.2001.8.14.0301, 2011–2014) was opened "
     "in 2001 and confirms the family. The gazettes of 1969 and 1972 put the couple at Largo do Paissandu 72, 24º andar, São Paulo, as "
     "partners in Artesanato Merk S/A with the Schillers, and in 1972 Alfred is described as “brasileiro”; they were partners in Camexim in "
     "Belém (1991/1996) and held property at Atibaia and Juquitiba. Madeleine’s own 1961 São Paulo R.E. and Rio card, naming relatives "
     "Eugene and Johanna, point to a visit to her brother there. Alfred Schonberger died on 12 July 2013 per the TJSP Itu alvará sentence "
     "(DJSP 15/09/2017 p. 601); place of death and burial remain unknown. The Oradea–Brazil crossing takes its place beside New York, "
     "Seattle, London and Montreal.")

repl('ch7',
     'Verona’s second husband Rafael Friedenthal, a merchant of Mucsi and Kecskemét, died there on 15 November 1913;',
     'Verona’s second husband Rafael Friedenthal, a merchant of Mucsi and Kecskemét, died there on 15 November 1913; Rafael’s first wife, '
     'Katalin Braun (the 1902 Kecskemét marriage entry 344 reads “Braun Katalin”), was mother of Ignác Friedenthal, probably Friderika’s '
     'paternal half-brother; an 1852 Eperjes (Prešov) Jewish marriage register records Goitein Jónás, son of Goitein Salamon, marrying '
     'Austerlitz Teréz — a Goitein-family lead only, not linked to Verona;')
repl('ch7',
     'Their sons went to Budapest, Haifa (József, who died on 28 July 1976 and lies in the Sde Yehoshua cemetery), São Paulo (János, probably '
     'the father of Roberto Justus) and, in George’s case, New York and Seattle',
     'Their sons went to Budapest, Haifa (József, who died on 28 July 1976 and lies in the Sde Yehoshua cemetery), São Paulo (János, probably '
     'the father of Roberto Justus, who with Lídia and Julianna embarked at Marseille on the S/S Florida on 3 April 1949 and whose family, '
     'with Roberto Luiz born in 1955, visited New York in 1958 and 1961) and, in George’s case, New York and Seattle')
appendp('ch7', 11, 'Strategy pass of 26 December 2026: Arolsen ICEM nominal roll (X209), Buchenwald records (X210–X212), TJSP Itu alvará '
                    '(X213), TJPA Belém inventory (X214), DOSP 1969/1972 (X215–X216), property/CNPJ records (X217–X221), Yad Vashem 12611449 '
                    '(X222), 1948 New York arrivals (X225), Peter’s birth index (X226), naturalisation petitions (X227), Marta’s obituary '
                    '(X228), New York State lists 1958–1961 (X229), S/S Florida list 1949 (X230), Gábor Bánó draft (X231), 1905 census (X232), '
                    '1922 Ohio marriage (X233), 1902 entry 344 re-read (X234), Eperjes 1852 Goitein marriage (X235); '
                    '`research/schonberger/strat_dec26_fredi_brazil.md`, `strat_dec26_fredi_europe.md`, `research/justus/strat_dec26_justus.md`.')
add_ids('ch7', sources=['X209', 'X210', 'X211', 'X212', 'X213', 'X214', 'X215', 'X216', 'X217', 'X218', 'X219', 'X220', 'X221', 'X222',
                        'X223', 'X224', 'X225', 'X226', 'X227', 'X228', 'X229', 'X230', 'X231', 'X232', 'X233', 'X234', 'X235', 'X236'])

# ===========================================================================
# Chapter 8 — How We Know
# ===========================================================================
appendp('ch8', 0, 'The strategy pass of 26 December 2026 added the Arolsen Archives ICEM nominal roll of the MS “Charles Tellier” (25 July '
                  '1953, with Alfred and Eivor Schoenberger), the Buchenwald prisoner card, deceased list and ITS certified extract for Jenő '
                  'Schönberger (prisoner 52484, arrived 17 June 1944, died 9 February 1945 at KL Buchenwald-Wille in an air raid), the TJSP '
                  'Itu alvará sentence of 11 September 2017 reciting Alfred Schonberger’s death on 12 July 2013, the TJPA Belém inventory of '
                  'Eivor Schonberger (2011–2014), the DOSP notices of 1969 and 1972, original FamilySearch images of Gábor Bánó’s 1942 draft '
                  'card, Samuel Freidenthal’s 1905 New York State Census page and Sidney Friedenthal’s 1922 Lucas County, Ohio marriage '
                  'record, and a higher-resolution re-read of the 1902 Kecskemét marriage entry 344 naming Braun Katalin.')

strategy_par = (
    'The strategy pass of 26 December 2026 shifted several Fredi and Justus conclusions from index inference to original records. Fredi is '
    'documented from Europe to Brazil by the Arolsen ICEM nominal roll (original image, RefCode 8310760): Alfred Schoenberger, born 31 '
    'March 1920 at Oradea, furrier, Romanian citizen, last resident in Stockholm, with his wife Eivor (b. 29 October 1929 Stockholm, '
    'Lutheran), sailing from Hamburg on the MS “Charles Tellier” on 25 July 1953 for Santos, sponsor Nikolaus Schiller. The roll carries '
    'Alfred’s Romanian passport 15711 (Stockholm, 12 May 1952) and Brazilian visa 173 (19 May 1953), Eivor’s Swedish passport HK 1284 and '
    'visa 174. The identification Fredi = Alfredo/Alfred remains probable-high (B+), not proved: no record read uses the name Fredi or names '
    'Jenő and Janka as his parents, and his 1920 Oradea birth entry (book BH-F-00032-01509-00062) and the Oradea Jewish community registers '
    '00765/00786/00805 are still not digitised. His death is now documented from a court sentence: TJSP Foro de Itu/SP, Alvará Judicial '
    '1004177-15.2017.8.26.0286, sentence of 11 September 2017 (Judge Andrea Leme Luchini; DJSP 15/09/2017 p. 601), recites the death '
    'certificate (case p. 17, not itself viewed): Alfred Schonberger died on 12 July 2013 and left three adult children (names withheld '
    'here). The sentence says nothing about the place of death or burial, so both remain unknown; he is not in the São Paulo Chevra Kadisha '
    'cemeteries, the Swedish grave index or Find a Grave. Eivor’s Belém inventory (TJPA 8ª Vara Cível, 0017693-56.2001.8.14.0301, DJPA '
    '2011–2014) names Alfred and the three children as heirs, records the children’s renunciation and the estate passing to Alfred except '
    'apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo, with sentence of 8 May 2012 (republished 25 September 2012) and '
    'formal de partilha homologated on 28 April 2014; its excerpts do not print Eivor’s exact death date, so 20 March 2001 remains '
    'Segerstedt-only. The DOSP notices of 23 August 1969 and 6 April 1972 put Alfred and Eivor at Largo do Paissandu 72, 24º andar, São '
    'Paulo, as partners in Artesanato Merk S/A with Nikolaus and Magda Schiller and call Alfred “brasileiro” in 1972 (a naturalisation '
    'lead; no naturalisation record read). On the Justus side, Ancestry index rows now date Magdalena (Madeleine) and Marta Justus’s New '
    'York arrival to 31 January 1948 from Rome (image NYT715_7540-0729) and George Justus’s to 18 June 1948 from Geneva (NYT715_7616-0433); '
    'both rows fit aircraft manifests, the images were not viewed, and Peter’s Manhattan birth on 6 March 1948 (New York City birth index '
    'certificate 8621) falls five weeks after his mother and sister’s indexed arrival and three months before his father’s — a tension kept, '
    'not resolved. Madeleine and George petitioned for naturalisation at Seattle on 5 November 1953 and took the oath on 15 February 1954 '
    '(index only; George’s certificate 7165452); the petitions list Peter Gabor Justus and Martha Eva Justus Krauss / Martha Eva Justus. A '
    '“Marta Justus Hancock” petition of 11 March 1960 in Seattle is probably a namesake and is not merged. An Arolsen IRO/Paris list records '
    'Janos, Lidia and Julianna Justus embarking at Marseille on the S/S “Florida” on 3 April 1949 for Brazil, and New York State passenger '
    'lists show Janos, Lidia, Julianne and Roberto Luiz Justus (b. 30 April 1955) arriving together on 23 December 1958, 3 January 1961 and '
    '2 September 1961, strengthening Janos → Roberto to probable-strong (B) without yet naming Janos’s parents. The higher-resolution re-read '
    'of Kecskemét marriage entry 344 (4 November 1902) settles Ignác Friedenthal’s mother as Braun Katalin — Katalin Braun — correcting the '
    'earlier tentative reading; FamilySearch images add Gábor Bánó’s 1942 Old Man’s Draft card (540 Park Ave, wife Alice Bano) and his 1956 '
    'Queen Elizabeth return with her, and Samuel Friedenthal’s 1905 New York State Census household and Sidney Friedenthal’s 1922 Lucas '
    'County, Ohio marriage naming Samuel Friedenthal and Sophia Katz (Samuel is tree-only as Rafael and Katalin’s son and is not added as a '
    'person). Two other items stay research notes: an 1852 Eperjes marriage of Goitein Jónás, son of Goitein Salamon, to Austerlitz Teréz '
    '(a Goitein-family lead, not linked to Verona), and a 1948 New York arrival index row for a Ladislau Krausz b. about 1906 on the SS '
    'Vulcania, an unresolved homonym not merged with Madeleine’s first husband. Yad Vashem 12611449 (“Magda Schönberger”, b. 1918, mother '
    'Hani née Berger) is a 1945 Romanian deportation-list entry, not a death list and not proof; it is best read as Madeleine with a '
    'birth-year error. Buchenwald originals (prisoner card “624 / Bn 52484 SCHÖNBERGER, Jenő”; deceased list “HUNGARIAN”, red 222, p. 219; '
    'ITS certified extract “Der Schönberger Jenö … laut Totenbuch am 9.2.45 im KL. Buchenwald-Wille verstorben. Gef. Nr. 52484 (Tod dch. '
    'Luftangriff)”) document Jenő’s arrival on 17 June 1944 and death on 9 February 1945 at Buchenwald-Wille in an air raid, corroborating '
    'Yad Vashem 17492892. Still unread or open: Alfred’s death certificate, place of death and burial, the 1920 Oradea birth entry, the '
    'Belém marriage record, Eivor’s civil death record, the 1953/54 petition images, the 1948 manifest images, the 1960 Marta Justus '
    'Hancock petition, and the 1935 Krausz marriage act and 1946 divorce judgment.')
CH['ch8']['paragraphs'].insert(3, strategy_par)

# Open questions: replace the 1948 bullet and the Fredi bullet, update Janos bullet, add new bullets
repl('ch8',
     '- Which ship brought George, Madeleine and Marta to New York in 1948? Magdalena and Marta are high-confidence index matches, but the '
     '“Georges Justus” row is ambiguous — an Arolsen record describes a different Justus Georges, born at Pécs in 1895 — and the manifest, '
     'the original Social Security application and Madeleine’s naturalization petition remain to be read. George’s naturalization index '
     'entry (15 February 1954, Seattle, certificate 7165452) is found, but the petition image is login-restricted.',
     '- How did George, Madeleine and Marta reach New York in 1948 — by air or by sea? The Ancestry index now gives two dated arrivals: '
     'Magdalena and Marta on 31 January 1948 from Rome (image NYT715_7540-0729) and George on 18 June 1948 from Geneva (NYT715_7616-0433), '
     'both with the format of aircraft manifests and no ship name. The manifest images, the original Social Security application and the '
     'naturalisation petition images (Madeleine and George petitioned 5 November 1953, oath 15 February 1954 at Seattle; index only) remain '
     'to be viewed. Peter’s Manhattan birth on 6 March 1948 falls before George’s indexed arrival; the sequence is presented, not resolved. '
     'A separate “Marta Justus Hancock” naturalisation petition of 11 March 1960 in Seattle is probably a namesake and is not merged.')
repl('ch8',
     '- Will a São Paulo civil death record or an immigration card name Janos Justus as the son of Lajos and Friderika, proving the link to '
     'Roberto Justus? The 1946 Budapest survivor register, the São Paulo marriage indices and the Folha burial notices make it probable-strong, '
     'but no record yet names his parents.',
     '- Will a São Paulo civil death record or an immigration card name Janos Justus as the son of Lajos and Friderika, proving the link to '
     'Roberto Justus? The 1946 Budapest survivor register, the São Paulo marriage indices, the Folha burial notices, the Arolsen IRO/Paris '
     'list of the S/S “Florida” (Marseille, 3 April 1949) and the New York State passenger lists of 1958–1961 (Janos, Lidia, Julianne and '
     'Roberto Luiz, b. 30 April 1955) make it probable-strong (B), but no record yet names his parents.')
repl('ch8',
     '- Will the 1920 Oradea birth register BH-F-00032-01509-00062 (catalogued, not digitised) or the 1916–1921 index 00098 name '
     'Alfred/Alfréd as son of Jenő and Hani/Janka? Does the 1920 entry, the APESP card image (id 3273460) or the 1953 Belém marriage record '
     'prove Fredi = Alfredo? And when and where did Fredi die, and where is he buried? His three living children (born 1956–1959) are not '
     'named in this archive.',
     '- Will the 1920 Oradea birth register BH-F-00032-01509-00062 (catalogued, not digitised), the 1916–1921 index 00098 or the Oradea '
     'Jewish community registers 00765/00786/00805 name Alfred/Alfréd as son of Jenő and Hani/Janka? Does the 1920 entry, the APESP card '
     'image (id 3273460), the 1953 Belém marriage record or Alfred’s death certificate (recited in the TJSP Itu case at p. 17, not viewed) '
     'prove Fredi = Alfredo and name his parents? His death on 12 July 2013 is documented from the TJSP Itu alvará sentence, but his place '
     'of death and his burial place remain unknown, the death certificate itself was not viewed, Eivor’s civil death record and exact date '
     '20 March 2001 remain unproved, and the 1972 “brasileiro” naturalisation is only a lead. His three living children (born 1956–1959) are '
     'not named in this archive. Also open: when and how Alfred reached Stockholm before May 1952, and whether the 1852 Eperjes marriage of '
     'Goitein Jónás (son of Goitein Salamon) to Austerlitz Teréz connects to Verona Goitein’s family (lead only; not linked).')
repl('ch8',
     '- Who was Marta Justus’s biological father? No record names him. Ladislau (László) Krausz, Madeleine’s husband from 7 May 1935 to 9 '
     'January 1946, is the strongest lead; his marriage act 254/1935, the divorce judgment 1445/1946 and Marta’s Oradea birth registration '
     'of July 1937 have not been viewed.',
     '- Who was Marta Justus’s biological father? No record names him. Ladislau (László) Krausz, Madeleine’s husband from 7 May 1935 to 9 '
     'January 1946, is the strongest lead; his marriage act 254/1935, the divorce judgment 1445/1946 and Marta’s Oradea birth registration '
     'of July 1937 have not been viewed. A Ladislau Krausz b. about 1906 who arrived at New York on 11 February 1948 on the SS Vulcania '
     'from Haifa/Naples is an unresolved homonym — an April 1948 Oradea trade list places “Krausz László” there — and is not merged. The '
     '1960 “Marta Justus Hancock” naturalisation petition in Seattle is probably a namesake and is not merged either.')

# Warnings paragraph updates
repl('ch8',
     'The 1948 “Georges Justus” New York index row is ambiguous, since an Arolsen record describes a separate Justus Georges born at Pécs in '
     '1895.',
     'The Arolsen Justus Georges born at Pécs in 1895 is a separate record; no 1895-born Georges appears in the 1948 New York index, which '
     'lists only George Justus (index birth about 1914) arriving 18 June 1948 from Geneva (image not viewed).')
repl('ch8',
     'Living São Paulo professionals “Alfredo Schonberger” and “Alfredo Schonberger Junior”, and an STF pension case naming an Alfredo '
     'Schonberger (2010), are unlinked same-name traces, not proved family.',
     'The São Paulo elder Alfredo Schonberger who died c. 2012 (inventory TJSP 0077274-20.2012.8.26.0002, widow Rosina) and Alfredo '
     'Schoenberger (1918–1993) of Irati, Paraná are separate namesakes, not Fredi; living São Paulo professionals “Alfredo Schonberger” and '
     '“Alfredo Schonberger Junior” (the latter of the elder Alfredo’s family), and an STF pension case naming an Alfredo Schonberger (2010), '
     'are unlinked same-name traces, not proved family. In the Justus line, the 1960 “Marta Justus Hancock” naturalisation petition and the '
     '1948 SS Vulcania “Ladislau Krausz” arrival row are unresolved homonyms/namesakes; the 1902 Kecskemét entry 344 names Ignác '
     'Friedenthal’s mother as Braun Katalin (Katalin Braun), not the earlier tentative reading, and the 1852 Eperjes Goitein marriage is an '
     'unlinked family lead only.')
appendp('ch8', 6, 'Strategy pass of 26 December 2026: Arolsen ICEM nominal roll (X209), Buchenwald records (X210–X212), TJSP Itu alvará '
                  '(X213), TJPA Belém inventory (X214), DOSP 1969/1972 (X215–X216), DJSP 2022 (X217), CNPJ records for Artesanato Merk, Nalle '
                  'Nil and Camexim (X218–X220), property records (X221), Yad Vashem 12611449 (X222), Geni 2013 snippet (X223), namesake '
                  'exclusions (X224), 1948 New York arrival index (X225), Peter’s Manhattan birth index (X226), Washington naturalisation '
                  'petitions (X227), Marta’s Bonney-Watson obituary (X228), New York State passenger lists (X229), S/S Florida list (X230), '
                  'Gábor Bánó draft card (X231), Samuel Friedenthal 1905 census (X232), Sidney Friedenthal 1922 marriage (X233), Kecskemét '
                  '1902 entry 344 re-read (X234), Eperjes Goitein marriage 1852 (X235), Ladislau Krausz 1948 index row (X236); '
                  '`research/schonberger/strat_dec26_fredi_brazil.md`, `strat_dec26_fredi_brazil_findings.json`, `strat_dec26_fredi_europe.md`, '
                  '`strat_dec26_fredi_europe_findings.json`, `research/justus/strat_dec26_justus.md`, `strat_dec26_justus_findings.json`.')
add_ids('ch8', persons=['J_Eivor', 'J_Peter', 'J_Janos', 'J_Roberto', 'J_GaborBano'],
        sources=['X209', 'X210', 'X211', 'X212', 'X213', 'X214', 'X215', 'X216', 'X217', 'X218', 'X219', 'X220', 'X221', 'X222', 'X223',
                 'X224', 'X225', 'X226', 'X227', 'X228', 'X229', 'X230', 'X231', 'X232', 'X233', 'X234', 'X235', 'X236'])

# Global sanity
full = json.dumps(data, ensure_ascii=False)
for bad in ['Natália', 'Natolin', 'alive in the 2000s', 'death and burial not found', 'no death or burial', 'Krister', 'Curt Olov', 'Suzanne Margareta', 'Curt Olof']:
    if bad in full:
        raise SystemExit('forbidden string still in story: ' + bad)
open(PATH, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
print('story patched; chapters', len(data['chapters']))
