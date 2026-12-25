# -*- coding: utf-8 -*-
"""25 December 2026 Fredi / Alfredo Schönberger integration.

Imported by fd_build.py after fd_justus.py. Adds sources X132–X155 (24 sources),
updates J_Fredi, J_Jeno, J_Janka, J_Gabriella and J_Madeleine, adds Eivor,
Klara and Emeric, and adds places, events and artifacts from:

  research/schonberger/fredi_brazil_followup.md / fredi_brazil_followup_findings.json
  research/schonberger/fredi_europe_followup.md / fredi_europe_followup_findings.json

Privacy: Alfredo and Eivor's three children (born 1956–1959, living) are NOT
added as people and their names/birthdates are not published anywhere here.
Only "three children, born 1956–1959, living; details withheld" is recorded.
Klara Koller is treated as living/private (no dates, no death); Emeric is
marked deceased per the Geni profile only (no dates).
"""
from fd_core import people, sources, source_ids, add_person
from fd_places_events import places, events
from fd_artifacts import artifacts

# ---------------------------------------------------------------------------
# 1. New sources X132–X155 (24 sources)
# ---------------------------------------------------------------------------
fredi_sources = [
    {'id': 'X132',
     'shortTitle': 'APESP Delegacia index — Alfred Schonberger (id 3273460), parents Eugen Schonberger & Hanna Berger, R.E. 1953',
     'title': 'APESP — Delegacia Especializada de Estrangeiros index: Alfred Schonberger (id_estrangeiro_pk 3273460), parents Eugen Schonberger and Hanna Berger, R.E. issued 1953',
     'publisher': 'Arquivo Público do Estado de São Paulo (APESP), Memória do Imigrante',
     'date': 'index accessed 25 December 2026; R.E. issue year 1953',
     'url': 'https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia',
     'type': 'official state-archive index (transcribed database)',
     'reliability': 'official state archive index; card image not viewed; “ano_entrada_alterado” is the R.E. issue year, not an arrival year',
     'accessed': '2026-12-25',
     'quote': '“Alfred Schonberger”, id_estrangeiro_pk 3273460; primeiro_nome_original “Alfred”; sobrenome_original “Schonberger”; nome_completo_original “Alfred Schonberger”; estado_civil “C” (casado/married); numero_certificado “1809431”; numero_registro “406252”; nacionalidade_original “Rumena”; nome_completo_pai_original “Eugen Schonberger”; nome_completo_mae_original “Hanna Berger”; ano_entrada_alterado “1953” (displayed by APESP as “Emissão R.E.” — year the foreigner-registration card was issued, not an arrival year); idioma “Portuguese”; localizacao_ficha_fisica {"source_surn_range": "Schomburg-Schoonhoven"}; numero_pagina “163”. Raw JSON: research/schonberger/evidence_fredi_brazil/apesp_delegacia_Alfred_Schonberger_Eugen_Hanna_3273460.json. The same index also contains a distinct Alfred Schonberger (id 3272994; X135).'},
    {'id': 'X133',
     'shortTitle': 'APESP Delegacia index — Madeleine Joan Schonberger Justus (id 2062279), R.E. 1961',
     'title': 'APESP — Delegacia Especializada de Estrangeiros index: Madeleine Joan Schonberger Justus (id_estrangeiro_pk 2062279), R.E. issued 1961, page 33',
     'publisher': 'Arquivo Público do Estado de São Paulo (APESP), Memória do Imigrante',
     'date': 'index accessed 25 December 2026; R.E. issue year 1961',
     'url': 'https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia',
     'type': 'official state-archive index (transcribed database)',
     'reliability': 'official state-archive index; all detail fields blank; card image not viewed',
     'accessed': '2026-12-25',
     'quote': '“Madeleine Joan Schonberger Justus”, id_estrangeiro_pk 2062279; primeiro_nome_original “Madeleine Joan”; sobrenome_original “Schonberger Justus”; nome_completo_original “Madeleine Joan Schonberger Justus”; estado_civil "", numero_certificado null, numero_registro null, nacionalidade_original "", nome_completo_pai_original "", nome_completo_mae_original ""; ano_entrada_alterado “1961” (Emissão R.E. — card issue year); idioma “Portuguese”; localizacao_ficha_fisica {"source_surn_range": "Justschenko-Justra"}; numero_pagina “33”. Raw JSON: research/schonberger/evidence_fredi_brazil/apesp_delegacia_Madeleine_Joan_Schonberger_Justus_2062279.json. Index only: all other fields blank; the card image/certidão was not viewed. No matching George, Marta or Krausz rows were found in the same index.'},
    {'id': 'X134',
     'shortTitle': 'APESP Delegacia index — Eivor Schonberger rows (10 rows, R.E. 1953–1977)',
     'title': 'APESP — Delegacia Especializada de Estrangeiros index: Eivor Teresia Magareta Schonberger rows, R.E. issued 1953 with renewals 1967, 1972 and 1977',
     'publisher': 'Arquivo Público do Estado de São Paulo (APESP), Memória do Imigrante',
     'date': 'index accessed 25 December 2026; R.E. issue years 1953–1977',
     'url': 'https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia',
     'type': 'official state-archive index (transcribed database)',
     'reliability': 'official state-archive index; cards not viewed; spelling variants kept',
     'accessed': '2026-12-25',
     'quote': 'Ten index rows for “Eivor Teresia Magareta Schonberger” / “EIVOR TERESIA MAGARETA SCHONBERGER” / “Eivor Teresia Margareta Schonberger”, all married (C), Swedish (“Sueca”/“SUECA”), father “Rudolf Nilsson”/“RUDOLF NILSSON”, mother “Sigrid Magareta Renstrom”/“SIGRID MAGARETA RENSTROM”; earliest R.E. issue year 1953 (ids 2683746 p. 767; 2683728 p. 765; 3278489 p. 191, cert. 1816159, reg. 410626), renewals/duplicates issued 1967, 1972 and 1977 (ids 3277729, 3277683, 3278207, 3276737, 3277264, 3276268, cert. 1816159/reg. 410626). Raw rows: research/schonberger/evidence_fredi_brazil/apesp_delegacia_Eivor_Schonberger_rows.json. The parents’ names match Segerstedt’s parents for Eivor (Rudolf Wilhelm Nilsson and Sigrid Margareta Renström); her birth date is not in the index.'},
    {'id': 'X135',
     'shortTitle': 'APESP Delegacia index — other Alfred Schonberger (id 3272994), single, Israeli, parents Sigmund & Irene, R.E. 1955 — EXCLUDED namesake',
     'title': 'APESP — Delegacia Especializada de Estrangeiros index: other Alfred Schonberger (id 3272994), single, Israeli, parents Sigmund and Irene Schonberger, R.E. 1955 — distinct namesake',
     'publisher': 'Arquivo Público do Estado de São Paulo (APESP), Memória do Imigrante',
     'date': 'index accessed 25 December 2026; R.E. issue year 1955',
     'url': 'https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia',
     'type': 'official state-archive index (exclusion)',
     'reliability': 'official state-archive index; same name, different person; do not merge',
     'accessed': '2026-12-25',
     'quote': '“Alfred Schonberger”, id_estrangeiro_pk 3272994; estado_civil “S” (single); numero_certificado “2091232”; numero_registro “473916”; nacionalidade_original “Israeliana”; nome_completo_pai_original “Sigmund Schonberger”; nome_completo_mae_original “Irene Schonberger”; ano_entrada_alterado “1955”; numero_pagina “161”. Raw JSON: research/schonberger/evidence_fredi_brazil/apesp_delegacia_Alfred_Schonberger_Sigmund_Irene_3272994_DISTINCT.json. Same name in the same index, different parents, marital status, nationality and year; excluded from Fredi.'},
    {'id': 'X136',
     'shortTitle': 'APESP Hospedaria index — Albert Schönberger (1920, Catholic, b. c. 1881) — only Schonberger row, non-match',
     'title': 'APESP — Hospedaria dos Imigrantes index: Albert Schönberger (arrived Santos 9 September 1920 on the Plata), only Schonberger row; non-match',
     'publisher': 'Arquivo Público do Estado de São Paulo (APESP), Memória do Imigrante',
     'date': 'index accessed 25 December 2026; arrival 9 September 1920',
     'url': 'https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/hospedaria',
     'type': 'official state-archive index (non-match)',
     'reliability': 'official state-archive index; non-match (Catholic family, born c. 1881)',
     'accessed': '2026-12-25',
     'quote': '“ALBERT SCHÖNBERGER”, 39, Hungarian (“HUNGARA”), married, Catholic (“ACATHOLICA”), journalist (“JORNALEIRO”), steamer “PLATA”, arrived Santos 9 September 1920 (“1920-09-09”), from Buda-Hungary via Genoa-Rio, livro 093 p. 086, família 44080 (index id 1233016). The only Schonberger/Schönberger row in the Hospedaria index; born c. 1881, Catholic, not Fredi. Raw JSON: research/schonberger/evidence_fredi_brazil/apesp_hospedaria_Albert_Schonberger_1920_NOT_OURS.json. No Alfred/Alfredo/Fredi appears in the Hospedaria books.'},
    {'id': 'X137',
     'shortTitle': 'Segerstedt genealogy — Alfredo Schönberger / Eivor Nilsson cluster (created Aug 2005)',
     'title': 'Segerstedt genealogy pages (segerstedt.nu) — “Ansedel” for Alfredo Schönberger (ps01_275.htm), Eivor Theresia Margareta f. Nilsson (ps01_274.htm) and family pages; created 14 August 2005, last changed 6 August 2005',
     'publisher': 'segerstedt.nu (user-contributed Swedish genealogy site)',
     'date': 'created 2005-08-14; page last changed 2005-08-06; captured 2026-12-25',
     'url': 'http://segerstedt.nu/ps01_275.htm',
     'type': 'user-contributed genealogy page (secondary)',
     'reliability': 'secondary user-contributed genealogy; exact dates/places likely family-sourced; no civil record; no parents given for Alfredo; nickname Fredi not used',
     'accessed': '2026-12-25',
     'quote': 'ps01_275: “_Alfredo_ Schönberger — Född 1920-03-31, Oradea, Rumänien. Partners 1: _Eivor_ Theresia Margareta f. Nilsson — Född 1929-10-29, Stockholm; Död 2001-03-20, Belem, Brasilien; Far: _Rudolf_ Wilhelm Nilsson (1899-1982); Mor: Sigrid _Margareta_ (Greta) Renström (1898-1977). Giftermål: Vigda 1953, Belem, Brasilien. Barn: three children, born 1956–1959 (living; names and birthdates withheld). Senast ändrad 6 aug 2005 · Skapad 14 aug 2005.” ps01_274 repeats Eivor’s dates; ps01_277 is a daughter’s page (name and birthdate withheld here; living) giving father Alfredo Schönberger (1920–) and mother Eivor Theresia Margareta f. Nilsson (1929–2001); wc01_197 is the family-card view. The archive capture redacts the three children’s names/years. Researched in research/schonberger/fredi_brazil_followup.md §2.2. Saved pages: research/schonberger/evidence_fredi_brazil/segerstedt_ps01_275.html, …_274.html, …_277.html, …_477.html, wc01_197.html; redacted live capture …/segerstedt_live_ps01_275_redacted_2026-12-25.png.'},
    {'id': 'X138',
     'shortTitle': 'Geni — Magda Johana Justus (Schönberger) profile, siblings incl. Alfredo, Klara, Emeric (snippets only)',
     'title': 'Geni — “Magda Johana Justus (Schönberger) (1916–2016)”, profile 6000000007466071310 (read via search-engine snippets; direct page behind hCaptcha)',
     'publisher': 'Geni.com (user-generated family tree)',
     'date': 'accessed 25 December 2026',
     'url': 'https://www.geni.com/people/Magda-Justus/6000000007466071310',
     'type': 'user-generated family tree (search-engine snippet)',
     'reliability': 'user-generated; snippet only; direct page not viewed; derivative family data, no source citations shown',
     'accessed': '2026-12-25',
     'quote': 'Lycos/Brave snippets: “Eugene Joseph Schönberger, Johanna Hannah Schönberger. Siblings: Alfredo Schönberger, Klara Koller (born Schönberger), Gabriella Stern (born Schönberger), Emeric Schönberger. Husband: George Justus. Husband: Unknown. Children: Marta Justus Foldi, Robert Justus, Peter Justus.” Another snippet: “Birth: Oct 2 1916 - Oradea, Bihor, Romania; Death: May 4 2016 - Seattle, King County, Washington, United States; Parents: Eugene Joseph Schönberger, Johanna Hana Schönberger; Siblings: Klara Koller (לבית Schönberger), Gabriella Stern (לבית Schönberger), Alfredo Schönberger, Emeric Schönberger; Husband: George Justus; Partner: <Private …>.” A third snippet attributes the copy to MyHeritage “Fischer Web Site” (manager Catarina Justus Fischer): “Siblings: Alfredo Schönberger, Klara Koller …”. Snippets only; the tree gives death as 4 May 2016 where the archive uses 3 May 2016 from the obituary. Captures: research/schonberger/evidence_fredi_brazil/lycos_Alfredo_Sch_nberger_site_geni_com.txt, lycos_Magda_Johana_Justus_geni.txt, lycos_Alfredo_Sch_nberger_Oradea_1920.txt.'},
    {'id': 'X139',
     'shortTitle': 'Geni — Emeric Schönberger (deceased), mother Johanna Hannah, siblings Magda/Alfredo/Klara/Gabriella (snippet only)',
     'title': 'Geni — “Emeric Schönberger (deceased)”, profile 6000000010995221774 (read via Brave search snippet; direct page behind hCaptcha)',
     'publisher': 'Geni.com (user-generated family tree)',
     'date': 'accessed 25 December 2026',
     'url': 'https://www.geni.com/people/Emeric-Sch%C3%B6nberger/6000000010995221774',
     'type': 'user-generated family tree (search-engine snippet)',
     'reliability': 'user-generated; snippet only; profile marked deceased; no dates or places shown',
     'accessed': '2026-12-25',
     'quote': 'Brave snippet: “Johanna Hannah Schönberger mother · Magda Johana Justus sister · Alfredo Schönberger brother · Klara Koller sister · Gabriella Stern sister.” Profile title: “Emeric Schönberger (deceased) - Genealogy”. The URL was confirmed by Lycos (“Emeric Schönberger (deceased)”, geni.com › people › Emeric-Schönberger › 6000000010995221774). No birth/death dates or places appear in the snippet; direct page not viewed.'},
    {'id': 'X140',
     'shortTitle': 'SNB Boletim 50 (2002) — “Alfabeto Glagolítico nas Cédulas e Moedas da Croácia”, Alfredo Schonberger',
     'title': 'Sociedade Numismática Brasileira, Boletim 50 (2002) — “Alfabeto Glagolítico nas Cédulas e Moedas da Croácia”, by Alfredo Schonberger (OCR/PDF excerpt)',
     'publisher': 'Sociedade Numismática Brasileira (SNB), São Paulo; archive.org item SNBbulletin50',
     'date': '2002',
     'url': 'https://archive.org/details/SNBbulletin50',
     'type': 'published periodical article (OCR/PDF excerpt)',
     'reliability': 'published article byline; OCR spells the name “Alfredo Schonberger”; identity with Fredi probable, not proved',
     'accessed': '2026-12-25',
     'quote': 'OCR excerpt: “SOCIEDADE NUMISMATICA BRASILEIRA — Edição Nº 50 … Alfabeto Glagoliticso nas Cedulas e Moedas da Croacia … Alfredo Schonberger.” Numista’s author page (en.numista.com/people/alfredo-schonberger) lists “Alfabeto Glagolítico nas Cédulas e Moedas da Croácia”, Boletim 50, by Alfredo Schönberger. No biography, age or birthplace; the four articles are listed in the 2021 author tally (X143). Excerpt: research/schonberger/evidence_fredi_brazil/snb_bulletin50_Schonberger_excerpt.txt.'},
    {'id': 'X141',
     'shortTitle': 'SNB Boletim 53 (2004) — “Duas Moedas Turcas de Belgrado”, Alfredo Schonberger',
     'title': 'Sociedade Numismática Brasileira, Boletim 53 (2004) — “Duas Moedas Turcas de Belgrado”, by Alfredo Schonberger; collaborator list (OCR/PDF excerpt)',
     'publisher': 'Sociedade Numismática Brasileira (SNB), São Paulo; archive.org item SNBbulletin53',
     'date': '2004',
     'url': 'https://archive.org/details/SNBbulletin53',
     'type': 'published periodical article (OCR/PDF excerpt)',
     'reliability': 'published article byline; no biographical data; identity with Fredi probable, not proved',
     'accessed': '2026-12-25',
     'quote': 'Front matter: “Colaboradores: Alfredo Schonberger, Claudio Schroeder, Fabio de Souza, David Levy, Jairo Luiz Corso.” Contents: “Duas Moedas Turcas de Belgrado 68 Alfredo Schonberger.” Article byline “Alfredo Schonberger”. The author’s published e-mail address is not reproduced here. No biography, age or birthplace. Excerpt: research/schonberger/evidence_fredi_brazil/snb_bulletin53_Schonberger_excerpt.txt.'},
    {'id': 'X142',
     'shortTitle': 'SNB Boletim 54 (2004) — “O Alfabeto Glagolítico (Quarta Parte)” and “Dois Jetons da Guerra de Independência Holandesa”, Alfredo Schonberger',
     'title': 'Sociedade Numismática Brasileira, Boletim 54 (2004) — “O Alfabeto Glagolítico (Quarta Parte)” and “Dois Jetons da Guerra de Independência Holandesa”, by Alfredo Schonberger (OCR/PDF excerpt)',
     'publisher': 'Sociedade Numismática Brasileira (SNB), São Paulo; archive.org item SNBbulletin54',
     'date': '2004',
     'url': 'https://archive.org/details/SNBbulletin54',
     'type': 'published periodical article (OCR/PDF excerpt)',
     'reliability': 'published article bylines; no biographical data; identity with Fredi probable, not proved',
     'accessed': '2026-12-25',
     'quote': 'Contributor list: “Colaboradores: Alfredo Schonberger, Claudio Schroeder, Fabio de Souza, David Levy, …”. Contents: “O Alfabeto Glagolltico (Quarta Parte) 69 Alfredo Schonberger”; “Dois Jetons da Guerra de Independencia Holandesa 94 Alfredo Schonberger.” No biography, age or birthplace; author’s published e-mail omitted. Excerpt: research/schonberger/evidence_fredi_brazil/snb_bulletin54_Schonberger_excerpt.txt.'},
    {'id': 'X143',
     'shortTitle': 'SNB Boletim 80 (2021) — author tally lists “Alfredo Schönberger … 4” contributions, 2002–2021',
     'title': 'Sociedade Numismática Brasileira, Boletim 80 (2021) — Oswaldo M. Rodrigues Jr., author contributions table 2002–2021, listing “Alfredo Schönberger … 4”',
     'publisher': 'Sociedade Numismática Brasileira (SNB); snb.org.br PDF',
     'date': '2021',
     'url': 'https://snb.org.br/wp-content/uploads/2022/12/boletim_80_online.pdf',
     'type': 'published periodical author tally (PDF excerpt)',
     'reliability': 'published author tally; no biography or death notice; identity with Fredi probable, not proved',
     'accessed': '2026-12-25',
     'quote': '“Alfredo Schönberger … 4” in the author contributions table for 2002–2021 (“Alberto Leoncio Martins Neto … 4; Alfredo O. G. Gallas … 1; Alfredo Schönberger … 4; …”). The count matches the four 2002–2004 articles (Boletim 50, 53, 54; X140–X142). No obituary, biography or death notice in Boletim 80; bulletins 57–89 searched for Schönberger/Schonberger without a death notice. Excerpt: research/schonberger/evidence_fredi_brazil/snb_bulletin80_Schonberger_excerpt.txt.'},
    {'id': 'X144',
     'shortTitle': 'USHMM Collections — “Oral history interview with Alfred Schonberger”, irn509863, 7 November 1989 (unlinked)',
     'title': 'USHMM Collections Search — “Oral history interview with Alfred Schonberger”, irn509863 (Raoul Wallenberg Project Archive, RG-50.244.0098, accession 1995.A.0023.98)',
     'publisher': 'United States Holocaust Memorial Museum, Collections Search',
     'date': 'interview 7 November 1989; accessed 25 December 2026',
     'url': 'https://collections.ushmm.org/search/catalog/irn509863',
     'type': 'archival catalogue record (oral history)',
     'reliability': 'archival catalog record only; no birth date or birthplace; audio not transcribed; unlinked same-name candidate',
     'accessed': '2026-12-25',
     'quote': '“Oral history interview with Alfred Schonberger”; interviewee Alfred Schonberger; interview 7 November 1989; 1 sound cassette (74 min), English; RG-50.244.0098; accession 1995.A.0023.98; Raoul Wallenberg Project Archive; personal name also indexed “Schomberger, Alfred—Interviews”. No birth date or birthplace in the catalog record. Online audio https://oralhistory-assets.ushmm.org/RG-50.244.0098.01.01.mp3 was not transcribed. 49 of the 52 Wallenberg Project transcripts listed online at www2.abm.uu.se/rwa/ were downloaded and searched; none mentions Schonberger or Oradea. The record cannot be assigned to Fredi.'},
    {'id': 'X145',
     'shortTitle': 'GenealogieOnline “Genealogy Petroucic” and MyHeritage “Fischer Web Site” copy of the same sibling list (snippets only)',
     'title': 'GenealogieOnline — “Genealogy Petroucic” (Roberto Moraes Rosa Petroucic), Magda Johana Schönberger (1916–2016); and MyHeritage “Fischer Web Site” sibling list (search snippets only)',
     'publisher': 'GenealogieOnline.nl; MyHeritage.com (user-contributed trees)',
     'date': 'accessed 25 December 2026',
     'url': 'https://www.genealogieonline.nl/genealogy-petroucic/',
     'type': 'user-contributed genealogy publication (search snippet)',
     'reliability': 'user-contributed derivative of the same family data; snippets only; site returned 429/human check; not independent',
     'accessed': '2026-12-25',
     'quote': 'GenealogieOnline snippet: “Magda Johana Schönberger is geboren op 2 oktober 1916 in Oradea, Bihor, România. Zij is getrouwd met George Justus. Zij is overleden op 4 mei 2016 in Seattle, King, Washington, Verenigde Staten.” MyHeritage Fischer Web Site snippet (manager Catarina Justus Fischer): “Siblings: Alfredo Schönberger, Klara Koller …”. Direct pages not viewed; the death date 4 May 2016 differs from the obituary’s 3 May 2016. Captures: research/schonberger/evidence_fredi_brazil/lycos_Magda_Johana_Sch_nberger_genealogieonline.txt.'},
    {'id': 'X146',
     'shortTitle': 'Family photograph “Nano and Fredi in Brazil, 1990s” — “SCHÖNBERGER” sign and low-medium date imprint “31 3 ’90”',
     'title': 'Family photograph “Nano and Fredi in Brazil, 1990s” — sign reading “SCHÖNBERGER” and red camera date imprint plausibly 31 March 1990 (analysis only; original untouched)',
     'publisher': 'Family photograph in the archive (MuchLoved memorial collection); analysis in research/schonberger/fredi_brazil_followup.md §2.5',
     'date': '1990s (photograph); timestamp reading low-medium',
     'url': 'https://quinnhancock.com/tree/assets/photos/nano_fredi_brazil_1990s.jpg',
     'type': 'family photograph (analysis of sign and imprint)',
     'reliability': 'family photograph; timestamp reading low-medium; corroboration only, not proof',
     'accessed': '2026-12-25',
     'quote': 'The framed sign held up in the photograph reads “SCHÖNBERGER” (crop research/schonberger/evidence_fredi_brazil/photo_nano_fredi_brazil_1990s_fredi_sign_crop.png). The red camera date imprint at bottom right, partly obscured by a leg, reads most plausibly “31 3 ’90” = 31 March 1990, which would be Alfredo’s 70th birthday under the Segerstedt date (crops photo_nano_fredi_brazil_1990s_fredi_timestamp_crop.png, …_fredi_ts_full.png, …_fredi_ts_strip.png). No EXIF metadata; confidence in the reading is low-medium; corroboration only.'},
    {'id': 'X147',
     'shortTitle': 'Ancestry Rio immigration-card index — Alfred Schonberger, b. 31 Mar 1920 “Orada Romania”, arrival 1953 (record 4949749)',
     'title': 'Ancestry, “Rio de Janeiro, Brazil, Immigration Cards, 1900–1965”, record 4949749 — Alfred Schonberger, born 31 March 1920 “Orada Romania”, arrival 1953 (index only)',
     'publisher': 'Ancestry.com (index derived from FamilySearch collection 1932363; original cards Arquivo Nacional, Rio de Janeiro)',
     'date': 'arrival year indexed 1953; accessed 25 December 2026',
     'url': 'https://www.ancestry.com/search/collections/9800/records/4949749',
     'type': 'database index (original card not viewed)',
     'reliability': 'index only; record page/card image paywalled and not viewed; parents not in index; identity with Fredi probable, not proved',
     'accessed': '2026-12-25',
     'quote': 'Public search-results index values: Name “Alfred Schõnberger” (Ancestry rendering of Alfred Schönberger); Birth Date “31 de mar de 1920 (31 Mar 1920)”; Birth Place “Orada Romania”; Arrival Date “1953”; Relative(s) blank. Search URL https://www.ancestry.com/search/collections/9800/?name=Alfredo_Schonberger; captured search-result page site/assets/docs/ancestry_rio_alfredo_schonberger_search_2026-12-25.jpg. The index gives no parents or family names; the original card image was not viewed. Records 848195/878287 in the same collection are a different Alfred Schonberger (X149).'},
    {'id': 'X148',
     'shortTitle': 'Ancestry Rio immigration-card index — Madeleine Joan Justus, b. 2 Oct 1916, arrival 1961, “Relative(s): Eugene, Johanna” (record 5349839)',
     'title': 'Ancestry, “Rio de Janeiro, Brazil, Immigration Cards, 1900–1965”, record 5349839 — Madeleine Joan Justus, born 2 October 1916 Romania, arrival 1961, Relative(s) Eugene, Johanna (index only)',
     'publisher': 'Ancestry.com (index derived from FamilySearch collection 1932363; original cards Arquivo Nacional, Rio de Janeiro)',
     'date': 'arrival year indexed 1961; accessed 25 December 2026',
     'url': 'https://www.ancestry.com/search/collections/9800/records/5349839',
     'type': 'database index (original card not viewed)',
     'reliability': 'index only; card image not viewed; “Relative(s)” appears to name parents (given names only)',
     'accessed': '2026-12-25',
     'quote': 'Public search-results index values: Name “Madeleine Joan Justus”; Birth Date “2 de out de 1916 (2 Oct 1916)”; Birth Place “Rumania (Romania)”; Arrival Date “1961”; Relative(s) “Eugene, Johanna”. Search URL https://www.ancestry.com/search/collections/9800/?name=Madeleine_Joan_Justus. The same search returned her under “Magda Schonberger” and “Magdalena Schonberger”; no Rio cards were found for George, Peter, Marta, Jenő, Janka, Gabriella or Tibor Stern. Index only; the card image was not viewed. “Relative(s)” in this collection normally lists parents (given names only, no surname). Because Madeleine had lived in Seattle since 1948–49, the 1961 card is best read as a visit/travel card, not emigration.'},
    {'id': 'X149',
     'shortTitle': 'Ancestry Rio immigration-card index — Alfred Schonberger b. 20 Feb 1930 Novi Sad, arrival 1954, parents Sigmund & Irene (records 848195/878287) — EXCLUDED namesake',
     'title': 'Ancestry, “Rio de Janeiro, Brazil, Immigration Cards, 1900–1965”, records 848195 and 878287 — Alfred Schonberger, born 20 February 1930 Novi Sad, arrival 1954, parents Sigmund and Irene (excluded same-name)',
     'publisher': 'Ancestry.com (index derived from FamilySearch collection 1932363)',
     'date': 'arrival year indexed 1954; accessed 25 December 2026',
     'url': 'https://www.ancestry.com/search/collections/9800/records/848195',
     'type': 'database index (exclusion)',
     'reliability': 'database index; same-name person with different birth date/place/parents; do not merge',
     'accessed': '2026-12-25',
     'quote': 'Index values for both records: Name “Alfred Schonberger”; Birth Date “20 de fev de 1930 (20 Feb 1930)”; Birth Place “Novi Sad”; Arrival Date “1954”; Relative(s) “Sigmund, Irene”. Distinct from Fredi/Alfredo (b. 1920 Oradea; APESP parents Eugen/Jenő and Hanna/Janka). Do not merge. Two phonetic matches for “Elvira Schenberger” (b. 1928 Argentina, arrival 1954) are irrelevant. Captures: research/schonberger/evidence_fredi_europe/ancestry_rio_key_records.txt, ancestry_rio_key_records.json.'},
    {'id': 'X150',
     'shortTitle': 'Hungarian Records name index (from Descoperă) — 45 Schönberger entries in Nagyvárad/Oradea; Jeno marriage 1914 p.169, Gabriella birth 1918 p.270',
     'title': 'Hungarian Records name index — “Schönberger” in Nagyvárad (Oradea): 45 entries (44 Romanian civil-register entries + 1 Arolsen), built on the National Archives of Romania Descoperă portal (index only)',
     'publisher': 'Hungarian Records (hungarianrecords.com), drawing on Descoperă / Arhivele Naționale ale României',
     'date': 'accessed 25 December 2026',
     'url': 'https://hungarianrecords.com/name-index/?q=Sch%C3%B6nberger&t=Nagyv%C3%A1rad&sp=exact',
     'type': 'compiled name index (secondary to Descoperă)',
     'reliability': 'compiled name index; no parents or spouses shown; incomplete for 1920 births',
     'accessed': '2026-12-25',
     'quote': '“We found 45 entries for ‘Schönberger’ in Nagyvárad: 44 in the civil registers of Romania and 1 in wartime and post-war lists.” Key rows: “Schonberger Jeno · Nagyvárad · 1914-03-29 · Marriage · Oradea - căsătoriți, BH-F-00032-01509-00033, page 169”; “Schonberger Gabriella · Nagyvárad · 1918-04-18 · Birth · Oradea - născuți, BH-F-00032-01509-00060, page 270”; “Schonberger Magdolna · 1916-09-02 · Birth · BH-F-00032-01509-00059”; “Schonberger Magdolna · 1916-11-26 · Death · BH-F-00032-01509-00072, page 234”; “Schonberger Andar (Andor) · 1910-10-30 · Birth · BH-F-00032-01509-00013, page 277”; “Schonberger Kalman · 1909-01-13 · Birth · BH-F-00032-01509-00012, page 13”; no entry for “Schönberger Alfred” or “Schönberger Alfréd”; the single wartime/post-war entry is “SCHÖNBERGER born AUSPITZ Sara 1910 Nagyvarad”, Arolsen Archives 1.1.41.2/4631714 (not Alfred). Index only. Captures: research/schonberger/evidence_fredi_europe/hungarianrecords_results.json, hungarianrecords_nagyvarad_rows.json.'},
    {'id': 'X151',
     'shortTitle': 'Descoperă Arhivele Naționale — cota pages & IDX PDFs for Oradea marriage register BH-F-00032-01509-00033 and birth register BH-F-00032-01509-00060',
     'title': 'Descoperă Arhivele Naționale (Romania) — cota pages and IDX PDFs for Oradea registers BH-F-00032-01509-00033 (marriages 1913–1914) and BH-F-00032-01509-00060 (births 1916–1918)',
     'publisher': 'Arhivele Naționale ale României, portal Descoperă (descopera.arhivelenationale.ro)',
     'date': 'accessed 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919012',
     'type': 'archive register inventory + page index (PDF)',
     'reliability': 'archive inventory and IDX page index only; register images not read; index rows give no parents or bride',
     'accessed': '2026-12-25',
     'quote': 'cota cid 9919012: “Oradea - născuți; Date extreme: 1916.12.22–1918.06.25; Cota UD: BH-F-00032-01509-00060; Nivel: niv.Dosar”; IDX PDF row: “Schonberger Gabriella | Nagyvárad | 270 | BH-FD-00032-01509-00060_0342.TIFF | 1918-04-18” (the raw IDX text line also carries adjacent-column text “1918-04-24 … Maczko Karoly Laszlo … 270”; the register spread was not read). cota cid 9747032 (https://descopera.arhivelenationale.ro/cota/?cid=9747032): “Oradea - căsătoriți; Date extreme: 1913.06.15–1914.10.27; Cota UD: BH-F-00032-01509-00033”; IDX row: “Schonberger Jeno | Nagyvárad | 169 | BH-FD-00032-01509-00033_0171.TIFF | 1914-03-29”. Register page images not read: content PDF parts are ~95–100 MB each, server throughput ~50 KB/s, and a partial download stalled at 32 MB and was deleted. Captures: research/schonberger/evidence_fredi_europe/descopera_gabriella_IDX.pdf, descopera_jeno_marriage_IDX.pdf, descopera_idx_key_rows.txt; artifacts a_descopera_jeno_marriage_index and a_descopera_gabriella_birth_index reproduce the cota pages.'},
    {'id': 'X152',
     'shortTitle': 'Oradea Yizkor necrology (JewishGen pp. 388–429) — Jenő, Janka, Imre, Ella cluster; Imre/Ella unlinked candidates',
     'title': 'JewishGen — Oradea Yizkor book translation, “The Names of the Deceased in Deportation” (pp. 388–429), and full Hungarian OCR of A Tegnap városa (Tel Aviv 1981)',
     'publisher': 'JewishGen Yizkor Book Project; archive.org item nybc314216 (A Tegnap városa)',
     'date': '1981 (book); translation accessed 25 December 2026',
     'url': 'https://www.jewishgen.org/yizkor/oradea/oradea390.html',
     'type': 'Yizkor book necrology (name list)',
     'reliability': 'communal memorial list; names only, no parents or dates; household clustering is not proof; Imre/Ella unlinked',
     'accessed': '2026-12-25',
     'quote': 'Necrology order: “SCHONBERGER JENO / SCHONBERGER JENONE, NEE BERGER JANKA / SCHONBERGER IMRE / SCHONBERGER ELLA / SCHONBERGER ARMIN / SCHONBERGER ARMINNE, NEE MUNK JULISKA / SCHONBERGER KALMAN / SCHONBERGER ANDOR …”. Sports chapter (Hungarian OCR): “A tenisz-sport Európa-hírű zsidó teniszezőket adott Nagyváradnak… Élvonalbeli teniszezői voltak még a NAC-nak: Steiner Bandi, Schönberger Ella, Gerő Magda.” No parents or dates are given for Imre or Ella. Full OCR (archive.org/download/nybc314216/nybc314216_djvu.txt) contains no Fredi/Alfréd/Alfred Schonberger and no Brazil mention connected with the family (only one unrelated Brazil mention, Andor Blau). Imre and Ella remain unlinked candidates, not counted as siblings. Capture: research/schonberger/evidence_fredi_europe/tegnap_varosa_nybc314216_djvu.txt.'},
    {'id': 'X153',
     'shortTitle': 'Yad Vashem — Yizkor entries Imre 9476942, Ella 9476943, Kalman 9476946 (no parents); searches for Alfred/Fredi returned no Oradea 1920 man',
     'title': 'Yad Vashem Central Database of Shoah Victims’ Names — Yizkor entries for Imre (9476942), Ella (9476943) and Kalman (9476946) Schoenberger of Nagyvárad; searches for Alfred/Fredi Schonberger',
     'publisher': 'Yad Vashem, Hall of Names',
     'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/9476942',
     'type': 'Holocaust victims database (Yizkor list entries and searches)',
     'reliability': 'Yizkor-book list entries only (no parents, ages or dates); database searches (negatives and unlinked candidates)',
     'accessed': '2026-12-25',
     'quote': 'Entries: “Imre Schoenberger, Nagyvarad, Romania, murdered — List of murdered Jews from Yizkor books” (https://collections.yadvashem.org/en/names/9476942); “Ella Schoenberger, Nagyvarad, Romania, murdered — List of murdered Jews from Yizkor books” (https://collections.yadvashem.org/en/names/9476943); “Kalman Schoenberger, Nagyvarad, Romania, murdered — Yizkor” (https://collections.yadvashem.org/en/names/9476946). No parents or dates in the Yizkor entries. Searches for Alfred/Fredi/Frigyes/Ferenc + Schonberger returned no Oradea-born 1920 Alfred/Fredi: hits were elsewhere or unrelated (Alfréd Schönberger b. 1933 survived, 11720185; Alfréd Schönberger 9524702; Alfred Schoenberger b. 1925 Prešov; Friedrich Schonberger b. 1894 Subotica; etc.). Last name Schonberger/Schoenberger with place Brazil: 0 results. Queries and rows: research/schonberger/evidence_fredi_europe/yadvm_fredi_results_summary.txt. Imre and Ella are unlinked candidates until a record names their parents.'},
    {'id': 'X154',
     'shortTitle': 'Gidó & Sólyom, 1946 WJC survivor survey (ISPMN 2010) — no Alfred/Fredi; only Schönberger respondent Andor b. 1912 (unrelated)',
     'title': 'Gidó Attila & Sólyom Zsuzsa, “Kolozsvár, Nagykároly és Nagyvárad zsidó túlélői. A Zsidó Világkongresszus 1946-os észak-erdélyi felmérése” (ISPMN Working Paper 35, Cluj-Napoca 2010)',
     'publisher': 'Institutul pentru Studierea Problemelor Minorităților Naționale (ISPMN), Cluj-Napoca',
     'date': '2010 (book); accessed 25 December 2026',
     'url': 'https://www.ispmn.gov.ro/uploads/35%20pt%20web%20final.pdf',
     'type': 'scholarly edition with 1946 survey respondent list',
     'reliability': 'scholarly edition of a partial 1946 survey (112 Oradea respondents of an estimated several thousand survivors); weak negative evidence only',
     'accessed': '2026-12-25',
     'quote': 'The edition publishes 418 questionnaires from the 1946 World Jewish Congress survey of northern Transylvania (228 Cluj/Kolozsvár, 78 Carei/Nagykároly, 112 Oradea/Nagyvárad). No Alfred/Fredi Schonberger appears, and no Oradea-resident Schönberger respondent. The only Schönberger found is respondent no. 866: “Kolozsvár/Cluj 650 Schönberger Andor 1912 Nagyvárad/Oradea” — a Cluj respondent born in Oradea in 1912, unrelated and not Fredi. Because only 112 of Oradea’s survivors are in the published survey, the absence is weak negative evidence. Capture: research/schonberger/evidence_fredi_europe/Gido_Solyom_1946_WJC_survey_Oradea.pdf, Gido_Solyom_1946.txt.'},
    {'id': 'X155',
     'shortTitle': 'Same-name public traces in Brazil — STF AI 546.875 (2010) and living São Paulo “Alfredo Schonberger” / “Alfredo Schonberger Junior” (unlinked; not asserted as family)',
     'title': 'Same-name public traces in Brazil — STF Ag.reg. no Agravo de Instrumento 546.875 São Paulo (2010), and public professional/company listings for living São Paulo adults “Alfredo Schonberger” and “Alfredo Schonberger Junior” (unlinked; no private data recorded)',
     'publisher': 'Supremo Tribunal Federal (jurisprudencia.stf.jus.br); public professional and company listings',
     'date': '2010 (STF decision, 7 April 2010); listings accessed 25 December 2026',
     'url': 'https://jurisprudencia.stf.jus.br/pages/search/despacho140887/false',
     'type': 'public court decision / public professional and company traces',
     'reliability': 'public court docket/professional traces; living same-name people; no age or parents; unlinked; no relationship asserted',
     'accessed': '2026-12-25',
     'quote': 'STF, Ag.reg. no Agravo de Instrumento 546.875 São Paulo (2010): “Agte.(s): Alfredo Schonberger; Agdo.(a/s): Instituto Nacional do Seguro Social — INSS” (pension/benefit review decision, 7 April 2010); the published decision gives no age, birthplace or parents. Public professional/business listings show living São Paulo adults “Alfredo Schonberger” and “Alfredo Schonberger Junior” and a company “ALFREDO SCHONBERGER JUNIOR SERVICOS DE APOIO ADMINISTRATIVO” (CNPJ 18.715.917/0001-38, registered 21 August 2013). Names only; no contact details or private information collected. Nothing links them to the 1920 Oradea-born Alfred; they may be sons or grandsons but are not presented as family.'},
    {'id': 'X156',
     'shortTitle': 'CNPJ Receita Federal data (mirrors) — Camexim Captura Exportação e Importação Ltda, Belém (PA), partners Alfred Schonberger (1991) & Eivor Teresia Margareta Schonberger (1996); inapta 2018',
     'title': 'Receita Federal CNPJ open data via Brasil CNPJs, cnpj.biz and ConsultaSocio — CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA, Belém (PA), CNPJ 63.883.748/0001-08; partners ALFRED SCHONBERGER and EIVOR TERESIA MARGARETA SCHONBERGER',
     'publisher': 'Receita Federal do Brasil CNPJ open data, via Brasil CNPJs, cnpj.biz and ConsultaSocio (search-index renderings); official Receita Federal consultation page not fetched (interactive captcha)',
     'date': 'company opened 20/11/1991; partners entered 20/11/1991 and 26/01/1996; inapta 06/11/2018; captured 25 December 2026',
     'url': 'https://brasilcnpjs.com.br/empresas/pa-para/belem/427/63883748000108/camexim-captura-exportacao-e-importacao-ltda',
     'type': 'public company-registry data (CNPJ open data via mirrors)',
     'reliability': 'public Receita Federal CNPJ open data read through mirror/search renderings; official Receita page captcha-gated; partner names and entry dates corroborated across two renderings; INAPTA is an administrative status, not a death record',
     'accessed': '2026-12-25',
     'quote': '“CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA — CNPJ 63.883.748/0001-08 — Matriz / Inapta / Data da Situação Cadastral 06/11/2018 / Belém (PA). Data de Abertura: 20/11/1991. Atividade Principal: 0311602 - Pesca de crustáceos e moluscos em água salgada; Secundária: 0312402 - Pesca de crustáceos e moluscos em água doce. Endereço: LOC ESTRADA DO TAPANA, 339 - ICOARACI - Belém - PA - CEP 66825-010. Quadro de Sócios e Administradores: ALFRED SCHONBERGER — Sócio-Administrador — Entrada na sociedade: 20/11/1991 — Faixa Etária: 80 anos ou mais — Pessoa Física; EIVOR TERESIA MARGARETA SCHONBERGER — Sócio-Administrador — Entrada na sociedade: 26/01/1996 — Faixa Etária: 80 anos ou mais — Pessoa Física; PEDRO FERREIRA DA CUNHA — Sócio-Administrador — Entrada na sociedade: 25/02/1999 — Faixa Etária: 71 a 80 anos.” cnpj.biz adds “Situação: Inapta; Data Situação Cadastral: 06/11/2018; Motivo: Omissão de Declarações.” ConsultaSocio: “Data de entrada de Alfred Schonberger na sociedade: 20/11/1991. CNPJ: 63.883.748/0001-08 Razão social: Camexim Captura Exportacao e Importacao Ltda.” Official Receita link (https://solucoes.receita.fazenda.gov.br/Servicos/cnpjreva/Cnpjreva_Solicitacao.asp?cnpj=63883748000108) not fetched (captcha). Evidence: research/schonberger/evidence_fredi_brazil_pass2/camexim_cnpj_search_excerpts.txt.'},
    {'id': 'X157',
     'shortTitle': 'Casa dos Dados (direct mirror) — CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA, CNPJ 63.883.748/0001-08, opened 20/11/1991, INAPTA 06/11/2018, Belém (PA)',
     'title': 'Casa dos Dados — CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA (CNPJ 63.883.748/0001-08), direct-fetch mirror of Receita Federal CNPJ data (refreshed 12/12/2026)',
     'publisher': 'Casa dos Dados (casadosdados.com.br), mirroring Receita Federal CNPJ open data',
     'date': 'data refreshed 2026-12-12; fetched 2026-12-25',
     'url': 'https://casadosdados.com.br/solucao/cnpj/camexim-captura-exportacao-e-importacao-ltda-63883748000108',
     'type': 'public company-registry data mirror (HTML capture)',
     'reliability': 'public Receita Federal CNPJ data mirror fetched directly; partner names are not in this mirror’s server-rendered text (see X156)',
     'accessed': '2026-12-25',
     'quote': 'Direct-fetch mirror: “CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA — 63.883.748/0001-08 — INAPTA; Data da Situação: 06/11/2018; Motivo da Situação: OMISSAO DE DECLARACOES; Data de Abertura: 20/11/1991; Matriz; Natureza Jurídica: 2062 - SOCIEDADE EMPRESARIA LIMITADA; Capital Social: R$ 0; Logradouro: LOC ESTRADA DO TAPANA …; Data e hora da última consulta dos dados na Receita Federal: 12/12/2026 21:00.” The mirror’s server-rendered text does not include the partner names; those are in X156. Capture: research/schonberger/evidence_fredi_brazil_pass2/casadosdados_camexim_63883748000108.html.'},
    {'id': 'X158',
     'shortTitle': 'APESP pass 2 — no public card-image endpoint; certificate needs login; FamilySearch catalog 2140223 sign-in; public queries negative',
     'title': 'APESP Delegacia interface and FamilySearch pass-2 access checks — no public image/PDF endpoint; certificate request requires APESP login; FamilySearch catalog 2140223 redirects to sign-in; public queries returned no relevant records',
     'publisher': 'APESP (Delegacia page and delegacia_estrangeiros.js); FamilySearch (public queries and catalog 2140223)',
     'date': 'checked 25 December 2026',
     'url': 'https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia',
     'type': 'access check / negative search',
     'reliability': 'access and negative-search record; no images or records obtained; no login or certificate requested',
     'accessed': '2026-12-25',
     'quote': 'APESP Delegacia public interface exposes only pesquisaLivroDelegaciaEstrangeiro, buscarDadosDelegaciaEstrangeiros, insertCertidaoDelegacia, gerarProtocolo, validateLoginApesp, getSession and logout; there is no public image/PDF/“visualizar ficha” endpoint for the cards. “Solicitar certidão” requires a logged-in APESP user session (“Entrar”); no login was attempted and no certificate requested or purchased. FamilySearch catalog 2140223 redirects to ident.familysearch.org sign-in (“Sign-in to your account”); not bypassed. FamilySearch public queries “Alfredo Schonberger Brazil” and “Schonberger Pará” returned 0 results; “Eivor Schonberger” returned only unrelated US 1950-census people. Captures: research/schonberger/evidence_fredi_brazil_pass2/apesp_pass2_notes.txt, apesp_delegacia_page_pass2.html, familysearch_pass2_queries.txt, familysearch_catalog_2140223_signin.txt.'},
    {'id': 'X159',
     'shortTitle': 'Brazil pass 2 negatives — no Belém marriage/Eivor death/Alfredo burial found; cemetery indexes offline or negative; SNB 81–89 no hits; 2015 NYT Alfred Schonberger excluded; USHMM still unlinked',
     'title': 'Brazil pass-2 negative searches — Belém marriage, death and burial records, Belém and São Paulo cemetery indexes, SNB Boletins 81–89 (up to 2026), obituaries, USHMM irn509863, and the excluded 2015 New York Times Alfred Schonberger obituary',
     'publisher': 'SNB site and Boletins 81–89; Belém municipal and Jewish cemetery finding aids; São Paulo Araçá/Cortel and AHM finding aids; Find a Grave/BillionGraves via search; USHMM Collections; The New York Times obituary (namesake)',
     'date': 'checked 25 December 2026',
     'url': 'https://snb.org.br/arquivos/boletins/',
     'type': 'negative-search record',
     'reliability': 'negative searches and access limits only; absences are not proof of death; several archives are offline or have no name index',
     'accessed': '2026-12-25',
     'quote': 'No Belém marriage record for 1953, no Eivor death record for 2001, and no Alfredo death or burial record after 2001 were found. Pará civil registration (FamilySearch 4473609) is login-gated; Belém municipal cemeteries (Santa Izabel-Guamá, São Jorge-Marambaia, São José, Parque Tapanã, Santa Izabel-Icoaraci, Santa Maria-Mosqueiro) have no public online name search; Belém Jewish cemeteries (Cemitério Judeu Antigo do Guamá, c. 1883–1969; Cemitério Israelita Novo do Guamá, from 1940, 492 burials as of 1997) have no post-1997 online index and CAHJP Belém registers stop at 1962; JewishGen JOWBR requires login. São Paulo Chevra Kadisha remains zero for Schonberger/Schönberger/Schoenberger in Butantã, Embu, Vila Mariana and Cubatão; São Paulo municipal cemetery indexes are not online (AHM books only to 1960/1927; Araçá/Cortel site search returned “No results found for ‘Schonberger’”). Find a Grave/BillionGraves searches surfaced no Brazilian Schonberger grave. SNB has no bulletin after no. 89 (2026); full-text search of Boletins 81–89 gave 0 hits for Schönberger/Schonberger and no in memoriam or death notice. USHMM oral history irn509863 (Alfred Schonberger, 7 Nov 1989) still has no birth date or place in public metadata; HSV DB entry 10385 “Schomberger, Alfred” shows no birth date; chapter VTT returns 403. The 2015 New York Times obituary for Alfred Schonberger (Manhattan/Stockbridge, formerly Teaneck NJ, insurance industry, wife Carole, died 2 August 2015) is a different man; other excluded US namesakes include Alfred Schonberger b. 1919 NY (1950 census) and Alfred A. Schonberger Sr. (1918–2000). Captures: research/schonberger/evidence_fredi_brazil_pass2/cemetery_indexes_pass2.txt, obituary_namesakes_pass2.txt, snb_pass2_notes.txt, ushmm_irn509863_pass2_notes.txt.'},
]

for _s in fredi_sources:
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


# ---------------------------------------------------------------------------
# 2. Update existing people: Fredi (Alfredo), Jenő, Janka, Gabriella, Madeleine
# ---------------------------------------------------------------------------

# --- Fredi = Alfredo (Alfred) Schönberger: probable identity, confidence lead ---
people['J_Fredi'].update({
    'name': 'Fredi (Alfredo) Schönberger', 'displayName': 'Fredi (Alfredo) Schönberger',
    'given': 'Fredi (Alfredo)', 'surname': 'Schönberger',
    'altNames': ['Fredi', 'Alfredo', 'Alfred', 'Fredi Schonberger', 'Fredi Schönberger',
                 'Alfredo Schönberger', 'Alfred Schonberger', 'Alfredo Schonberger'],
    'sex': 'M', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'lead',
    'birth': {'date': '1920-03-31', 'display': '31 March 1920', 'place': 'Oradea (Nagyvárad), Romania'},
    'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': 'Oradea (Nagyvárad), Bihor, Romania', 'deathPlace': '',
    'summary': 'Madeleine’s brother, remembered in the family as Fredi in Brazil and probably the same man as Alfredo (Alfred) Schönberger, born 31 March 1920 at Oradea to Jenő/Eugen Schonberger and Janka/Hanna née Berger; married Eivor Nilsson at Belém in 1953; father of three living children (details withheld); a São Paulo numismatist in 2002–2004; death and burial not found. Identity is probable, not proved by one record naming Fredi.',
    'story': [
        'Family memory and two photographs call Madeleine’s brother “Fredi” and place him in Brazil; the family also remembers that Fredi was known as Alfredo. The convergence of name, place and date points with high probability to Alfredo (Alfred) Schönberger, born on 31 March 1920 at Oradea (Nagyvárad), son of Jenő Schonberger and Janka née Berger, and brother of Madeleine and Gabriella. A Geni/MyHeritage family tree lists “Alfredo Schönberger” among Madeleine’s siblings, alongside Klara Koller and Emeric; another Swedish genealogy page gives Alfredo’s birth at Oradea on 31 March 1920. No single record uses the name “Fredi” or names him as Jenő and Janka’s son, so the identification is probable rather than proved.',
        'The official indices fit the same man. The São Paulo state archive’s Delegacia de Estrangeiros index lists “Alfred Schonberger” (id 3273460), married, Romanian, son of “Eugen Schonberger” and “Hanna Berger”, with a foreigner-registration card (R.E.) issued in 1953, certificate 1809431, registration 406252, page 163; the 1953 year is the card-issue year, not an arrival year. The Rio de Janeiro immigration-card index records “Alfred Schõnberger”, born 31 March 1920 at “Orada Romania”, arriving in 1953. The Segerstedt genealogy page puts Alfredo in Brazil at his marriage to Eivor Theresia Margareta Nilsson (born 29 October 1929 at Stockholm) at Belém in 1953, and gives them three children, born 1956–1959, living (details withheld). Eivor’s own São Paulo R.E. rows run from 1953 to 1977 and name her parents Rudolf Nilsson and Sigrid Margareta Renström; the same page says she died at Belém on 20 March 2001.',
        'In 1961 Madeleine herself received a São Paulo R.E. (index id 2062279, page 33; all other fields blank) and appears in the Rio immigration-card index as Madeleine Joan Justus, born 2 October 1916 in Romania, arriving in 1961 with “Relative(s): Eugene, Johanna” — probably a visit to her brother. An “Alfredo Schönberger” published four numismatic articles in the São Paulo-based Sociedade Numismática Brasileira’s Boletim in 2002–2004 and is counted in its 2021 author tally; he is probably Fredi, though the articles give no birth data. Public Receita Federal CNPJ data for the Belém company Camexim Captura Exportação e Importação Ltda (CNPJ 63.883.748/0001-08, opened 20 November 1991) list Alfred Schonberger as a partner-administrator from 20 November 1991 and Eivor Teresia Margareta Schonberger from 26 January 1996; the company became inapta on 6 November 2018 for omitted declarations, which is an administrative status, not a death record. No Belém marriage record, Eivor death record, or Alfredo death or burial record has been found: he was alive in the 2000s, and he does not lie in the four São Paulo Chevra Kadisha cemeteries. The identification rests on converging indices, a secondary genealogy and family memory; the card images, the Belém marriage record and a 1920 Oradea birth entry have not been read.'
    ],
    'facts': [
        {'label': 'Also known as', 'value': 'Fredi; Alfredo; Alfred (family statement: “Fredi was also known as Alfredo”; APESP and Rio indices use “Alfred”)', 'confidence': 'high'},
        {'label': 'Born', 'value': '31 March 1920 · Oradea (Nagyvárad), Romania — Segerstedt and Rio card index (as Alfred); identity probable; no birth register read', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Jenő (Eugen / Eugene Joseph) Schonberger and Janka (Hanna / Johanna) née Berger — named “Eugen Schonberger” and “Hanna Berger” on the APESP index row; probable identity', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Eivor Theresia Margareta Nilsson · 1953 · Belém, Pará, Brazil (Segerstedt only; no civil marriage record read)', 'confidence': 'medium'},
        {'label': 'Children', 'value': 'Three children, born 1956–1959, living; details withheld', 'confidence': 'medium'},
        {'label': 'Brazil records', 'value': 'Rio immigration-card index: “Alfred Schõnberger”, b. 31 Mar 1920 “Orada Romania”, arrival 1953; São Paulo R.E. index: “Alfred Schonberger”, married, Romanian, parents Eugen Schonberger & Hanna Berger, R.E. issued 1953, cert. 1809431, reg. 406252, p. 163 — indices only, card images not viewed', 'confidence': 'high'},
        {'label': 'Numismatic author', 'value': 'Four articles in SNB Boletim 50 (2002), 53 and 54 (2004); listed in Boletim 80 (2021) — probable same man, not proved', 'confidence': 'medium'},
        {'label': 'Belém company (CNPJ)', 'value': 'Camexim Captura Exportação e Importação Ltda, Estrada do Tapanã 339, Icoaraci, Belém (PA), CNPJ 63.883.748/0001-08, opened 20/11/1991: Alfred Schonberger, sócio-administrador from 20/11/1991 (age band 80+); Eivor Teresia Margareta Schonberger from 26/01/1996 (80+); company inapta 06/11/2018 for omitted declarations — an administrative status, not a death record', 'confidence': 'high'},
        {'label': 'Death / burial', 'value': 'Not found — alive in the 2000s; not in the four São Paulo Chevra Kadisha cemeteries; no Belém marriage 1953, Eivor death 2001, or Alfredo death/burial record found (Belém/Pará and São Paulo public indexes offline or negative)', 'confidence': 'open'},
    ],
    'sources': ['X07', 'X22', 'X132', 'X133', 'X134', 'X135', 'X136', 'X137', 'X138', 'X139', 'X140', 'X141', 'X142', 'X143', 'X144', 'X145', 'X146', 'X147', 'X148', 'X149', 'X150', 'X151', 'X152', 'X153', 'X154', 'X155', 'X156', 'X157', 'X158', 'X159'],
    'tags': ['schonberger', 'schönberger', 'brazil', 'fredi'],
    'notes': 'Identity with Alfredo/Alfred Schonberger is probable (confidence label lead), not proved: family statement + Geni/MyHeritage sibling list + Segerstedt (b. 31 Mar 1920 Oradea) + APESP R.E. index (parents Eugen Schonberger/Hanna Berger, issued 1953) + Rio card index (b. 31 Mar 1920 Orada Romania, arrival 1953) + Belém CNPJ partnership with Eivor from 1991/1996 (Receita open-data mirrors X156/X157). No single record names Fredi or names him as Jenő/Janka’s son. Excluded or unlinked lookalikes: APESP id 3272994 and Rio records 848195/878287 (Alfred Schonberger b. 20 Feb 1930 Novi Sad, arrival 1954, parents Sigmund/Irene); APESP Hospedaria Albert Schönberger (1920, Catholic, b. c. 1881); USHMM oral history irn509863 (Alfred Schonberger, 1989; no birth data; still unlinked); living São Paulo “Alfredo Schonberger” / “Alfredo Schonberger Junior” and STF AI 546.875; the 2015 New York Times obituary for Alfred Schonberger (NY insurance man, d. 2 Aug 2015) is another man. Yizkor Imre/Ella and Yad Vashem 9476942/9476943 are unlinked candidates, not merged with Emeric/Klara. His three children (born 1956–1959, living) are not added to the archive; names and birthdates withheld. The 1990s photo sign “SCHÖNBERGER” and date imprint “31 3 ’90” are corroboration only (timestamp low-medium). Pass-2 negatives: no Belém marriage 1953, no Eivor death 2001 record, no Alfredo death/burial record; Belém and São Paulo cemetery indexes unavailable/negative; SNB Boletins 81–89 (to 2026) 0 hits; APESP card image needs logged-in certificate request; FamilySearch catalog 2140223 sign-in; company INAPTA 6 Nov 2018 is not proof of death.'
})

# --- Jenő (Eugen / Eugene Joseph) Schonberger ---
people['J_Jeno'].update({
    'name': 'Jenő (Eugen / Eugene Joseph) Schonberger', 'displayName': 'Jenő (Eugen) Schonberger',
    'given': 'Jenő (Eugen)', 'surname': 'Schonberger',
    'altNames': ['Jeno Schonberger', 'Jenő Schönberger', 'Jeno Schoenberger', 'Eugen Schonberger',
                 'Eugen Schönberger', 'Eugene Joseph Schönberger', 'Eugene Joseph Schonberger'],
    'sex': 'M', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'medium-high',
    'summary': 'Oradea merchant; husband of Janka (Johanna/Hanna) née Berger; father of Madeleine, Gabriella, Fredi (probably Alfredo) and, per a family tree only, Klara and Emeric; named “Eugen Schonberger” on Alfred’s APESP R.E. index row; murdered in the Shoah.',
    'story': [
        'Jenő Schonberger lived in Nagyvárad with his wife Janka née Berger. Both are named as parents on their daughter Gabriella’s Page of Testimony and both appear in the Oradea Yizkor necrology as victims of the Shoah.',
        'Later records give the couple in German and Portuguese forms. The APESP Delegacia index row for Alfred Schonberger (id 3273460, R.E. issued 1953) names his father as “Eugen Schonberger” and his mother as “Hanna Berger”; Eugen is the German equivalent of Hungarian Jenő, and Hanna is a form of Johanna/Janka. Madeleine’s 1961 Rio de Janeiro immigration-card index row lists “Relative(s): Eugene, Johanna”, matching the same equation. A Geni/MyHeritage family tree names the parents “Eugene Joseph” and “Johanna Hannah/Hana” and adds Klara Koller and Emeric as siblings; those two names rest on the user-generated tree only. The National Archives of Romania’s Descoperă index (via Hungarian Records) lists a “Schonberger Jeno” marriage at Oradea on 29 March 1914, register BH-F-00032-01509-00033, page 169; no bride is shown and the register image has not been read, so that entry is a candidate only.',
        'His own birth date, parents, occupation and exact death remain unknown. He must not be confused with a different Jenő Schönberger (b. 18 May 1891, wife Hanni née Berger), who died at Wille in 1945.'
    ],
    'facts': [
        {'label': 'Wife', 'value': 'Janka (Johanna / Hanna) née Berger', 'confidence': 'high'},
        {'label': 'Children', 'value': 'Madeleine (Magda), Gabriella, and Fredi (probably Alfredo); Klara and Emeric named only in a family tree; Yizkor Imre/Ella unlinked', 'confidence': 'medium-high'},
        {'label': 'Name forms', 'value': 'Jenő (Hungarian), Eugen (German, APESP index), Eugene Joseph (Geni/MyHeritage tree)', 'confidence': 'medium-high'},
        {'label': 'Named as father', 'value': '“Eugen Schonberger” on Alfred Schonberger’s APESP Delegacia index row (R.E. issued 1953); mother “Hanna Berger”', 'confidence': 'medium-high'},
        {'label': '1914 marriage index', 'value': '“Schonberger Jeno”, Oradea marriage 29 March 1914, p. 169 — candidate only; bride not shown, image not read; another Jenő lived in Oradea', 'confidence': 'lead'},
        {'label': 'Fate', 'value': 'Murdered in the Shoah', 'confidence': 'high'},
    ],
    'sources': ['X11', 'X12', 'X13', 'X26', 'X22', 'X132', 'X148', 'X138', 'X139', 'X145', 'X150', 'X151', 'X152', 'X153'],
    'notes': 'Separate from Jenő b. 1891 (wife Hanni). 1914 Oradea marriage index “Schonberger Jeno” is a candidate only — bride not shown, image not read; two Jenő Schönbergers lived in Oradea. APESP/Rio forms Eugen/Eugene and Hanna/Johanna refer to this Jenő/Janka by convergence of parents, place and 1953; no single record joins both name forms. Yizkor Imre/Ella remain unlinked.'
})

# --- Janka (Johanna / Hanna) Schonberger née Berger ---
people['J_Janka'].update({
    'name': 'Janka (Johanna / Hanna) Schonberger née Berger', 'displayName': 'Janka (Johanna) Schonberger',
    'given': 'Janka (Johanna)', 'surname': 'Schonberger',
    'altNames': ['Janka Berger', 'Johanna Berger', 'Hanna Berger', 'Hannah Berger', 'Janka née Berger',
                 'Johanna Hannah Schönberger', 'Janka Schonberger née Berger', 'Hanna Schonberger'],
    'sex': 'F', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'medium-high',
    'summary': 'Wife of Jenő Schonberger of Oradea; mother of Madeleine, Gabriella, Fredi (probably Alfredo) and, per a family tree only, Klara and Emeric; named “Hanna Berger” on Alfred’s APESP index row and “Johanna” on Madeleine’s 1961 Rio card index; murdered in the Shoah.',
    'story': [
        'Janka Schonberger née Berger lived in Nagyvárad with her husband Jenő. A researcher-submitted Page of Testimony at Yad Vashem and the Oradea Yizkor list both record her murder in the Shoah. Her birth date and parents remain unknown.',
        'Other records give her in related forms: “Hanna Berger” as the mother of Alfred Schonberger on the APESP Delegacia index row of 1953 (father “Eugen Schonberger”), and “Johanna” among the “Relative(s): Eugene, Johanna” on Madeleine’s 1961 Rio de Janeiro immigration-card index row. Janka is a Hungarian diminutive of Anna/Johanna; Berger is the maiden name recorded at Yad Vashem and in the Yizkor list; the Geni/MyHeritage tree calls her Johanna Hannah/Hana. No single document names her both as “Janka née Berger” and as “Hanna Berger”.'
    ],
    'facts': [
        {'label': 'Maiden name', 'value': 'Berger', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'Jenő (Eugen / Eugene) Schonberger', 'confidence': 'high'},
        {'label': 'Name forms', 'value': 'Janka (Hungarian; diminutive of Johanna), Johanna/Hanna/Hannah (APESP index, Rio card, Geni tree)', 'confidence': 'medium-high'},
        {'label': 'APESP index (son Alfred)', 'value': 'Named as mother “Hanna Berger” (father “Eugen Schonberger”), R.E. issued 1953', 'confidence': 'medium-high'},
        {'label': 'Rio card index (Madeleine, 1961)', 'value': 'Listed among “Relative(s): Eugene, Johanna”', 'confidence': 'high'},
        {'label': 'Fate', 'value': 'Murdered in the Shoah', 'confidence': 'high'},
    ],
    'sources': ['X12', 'X13', 'X26', 'X11', 'X132', 'X148', 'X138', 'X139', 'X145', 'X150', 'X151', 'X152'],
    'notes': 'Name forms Janka/Johanna/Hanna are treated as equivalent; no single record combines them. Mother of Madeleine, Gabriella and Fredi (probably Alfredo); Klara and Emeric rest on the Geni tree only. Yizkor Imre/Ella are unlinked.'
})

# --- Gabriella Ela Schonberger Stern: birth date refined from the Descoperă index ---
people['J_Gabriella'].update({
    'birth': {'date': '1918-04-18', 'display': '18 April 1918', 'place': 'Nagyvárad (Oradea), Romania'},
    'birthPlace': 'Nagyvárad (Oradea), Bihor, Romania',
    'story': [
        'Gabriella Ela Schonberger was born in April 1918 in Nagyvárad to Jenő and Janka Schonberger. She lived at 13 Sztaroveszky Street with her husband Tibor Stern.',
        'In 1944 she was forced into the Nagyvárad ghetto and deported. Her husband’s Page of Testimony records that she died in 1945 on a death march. The family documentary says she died in March 1945, two days before liberation.',
        'The National Archives of Romania’s Descoperă index (via Hungarian Records) lists “Schonberger Gabriella”, born at Oradea on 18 April 1918, birth register BH-F-00032-01509-00060, page 270; the register page itself has not been read, and Yad Vashem gives only the year 1918.'
    ],
    'facts': [
        {'label': 'Born', 'value': '18 April 1918 · Nagyvárad (Oradea) — Descoperă civil index date; register image not read (Yad Vashem: 1918)', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '1945 · death march', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'Tibor Stern', 'confidence': 'high'},
    ],
    'sources': ['X11', 'X22', 'X26', 'X150', 'X151'],
    'notes': 'Sister of Madeleine; identity supported by the 2018 documentary and the shared parental names. Birth date 18 April 1918 comes from the Descoperă/Hungarian Records index only (register image not read); Yad Vashem says 1918.'
})

# --- Madeleine Joan Justus: add 1961 Brazil records ---
_mad = people['J_Madeleine']
_mad_story = list(_mad.get('story', []))
_mad_story[-1] = _mad_story[-1] + ' Two Brazilian records from 1961 place Madeleine herself in Brazil: the São Paulo state archive’s Delegacia de Estrangeiros index lists “Madeleine Joan Schonberger Justus” (id 2062279), R.E. issued 1961, page 33 (all other fields blank), and Ancestry’s Rio de Janeiro immigration-card index lists Madeleine Joan Justus (record 5349839), born 2 October 1916 in Romania, arriving in 1961 with “Relative(s): Eugene, Johanna.” The likely reading is a visit to her brother Alfredo, but neither card image has been viewed and the interpretation remains open.'
_mad_facts = list(_mad.get('facts', []))
_mad_facts += [
    {'label': 'Brazil records (1961)', 'value': 'São Paulo R.E. index id 2062279: “Madeleine Joan Schonberger Justus”, R.E. issued 1961, p. 33 (other fields blank); Rio immigration-card index record 5349839: “Madeleine Joan Justus”, b. 2 Oct 1916, Romania, arrival 1961, Relative(s) “Eugene, Johanna”', 'confidence': 'high'},
    {'label': '1961 Brazil visit', 'value': 'Likely a visit to her brother Alfredo; card images not viewed — interpretation open', 'confidence': 'medium'},
]
_mad_sources = list(_mad.get('sources', []))
for _sid in ('X133', 'X148'):
    if _sid not in _mad_sources:
        _mad_sources.append(_sid)
people['J_Madeleine'].update({
    'story': _mad_story,
    'facts': _mad_facts,
    'sources': _mad_sources,
    'notes': _mad.get('notes', '') + ' Also in Brazil in 1961 per São Paulo R.E. index id 2062279 and Rio card index 5349839 (indices only; likely a visit to her brother Alfredo).'
})


# ---------------------------------------------------------------------------
# 3. New people: Eivor, Klara, Emeric
# ---------------------------------------------------------------------------
add_person('J_Eivor',
    name='Eivor Theresia Margareta Nilsson Schönberger',
    displayName='Eivor Theresia Margareta Schönberger',
    given='Eivor Theresia Margareta', surname='Schönberger', sex='F', living=False, generation=5, line='justus', confidence='lead',
    altNames=['Eivor Teresia Margareta Nilsson', 'Eivor Theresia Margareta Nilsson', 'Eivor Nilsson', 'Eivor Schönberger', 'Eivor Schonberger', 'Eivor Teresia Magareta Schonberger'],
    birth={'date': '1929-10-29', 'display': '29 October 1929', 'place': 'Stockholm, Sweden'},
    death={'date': '2001-03-20', 'display': '20 March 2001', 'place': 'Belém, Pará, Brazil'},
    birthPlace='Stockholm, Sweden', deathPlace='Belém, Pará, Brazil',
    summary='Swedish-born wife of Alfredo (Fredi) Schönberger; married at Belém, Brazil, in 1953; mother of three living children (details withheld); her São Paulo foreigner-registration rows 1953–1977 match her parents; said to have died at Belém on 20 March 2001.',
    story=[
        'Eivor Theresia Margareta Nilsson was born on 29 October 1929 in Stockholm, daughter of Rudolf Wilhelm Nilsson (1899–1982) and Sigrid Margareta “Greta” Renström (1898–1977), according to the Segerstedt genealogy pages. She married Alfredo Schönberger at Belém, Brazil, in 1953.',
        'São Paulo state archive index rows for Eivor Teresia Margareta Schonberger (R.E. issued 1953, with renewals in 1967, 1972 and 1977) record her as married, Swedish, with father Rudolf Nilsson and mother Sigrid Margareta Renström. The Segerstedt pages say she died at Belém on 20 March 2001. These are secondary genealogy and index sources only; no civil birth, marriage or death record has been read.'
    ],
    facts=[
        {'label': 'Born', 'value': '29 October 1929 · Stockholm, Sweden (Segerstedt only)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '20 March 2001 · Belém, Pará, Brazil (Segerstedt only; no civil death record read)', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Rudolf Wilhelm Nilsson and Sigrid Margareta Renström — Segerstedt; parents’ names match APESP R.E. index rows', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Alfredo (Fredi) Schönberger · 1953 · Belém, Pará, Brazil (Segerstedt only; no marriage record read)', 'confidence': 'medium'},
        {'label': 'Children', 'value': 'Three children, born 1956–1959, living; details withheld', 'confidence': 'medium'},
    ],
    sources=['X134', 'X137'],
    tags=['nilsson', 'schonberger', 'brazil', 'eivor'],
    notes='Secondary genealogy (Segerstedt) and APESP index only; no civil birth, marriage or death record read. Her three living children are not added to the archive; names and birthdates withheld.'
)

add_person('J_Klara',
    name='Klara Koller née Schönberger', displayName='Klara Koller', given='Klara', surname='Koller',
    sex='F', living=True, generation=5, line='justus', confidence='lead',
    altNames=['Klara Koller', 'Klara Schönberger', 'Klara Schonberger', 'Klara Koller (born Schönberger)'],
    summary='Named in a Geni/MyHeritage family tree as a sister of Madeleine (Magda) Schönberger and wife of a Koller; no record verified; living status unknown, so treated as private with no dates.',
    story=[
        'A Geni profile for Madeleine (read only in search snippets) and the Emeric Schönberger profile list “Klara Koller (born Schönberger)” / “Klara Koller” as a sibling; a MyHeritage copy of the same tree repeats the name. No birth, marriage, death or burial record for her has been found, and no record places her in Brazil.',
        'Whether she was living or dead, and whether she is the “Schönberger Ella” of the Oradea Yizkor list (Yad Vashem 9476943), is unproved. She is treated as living/private here, with no dates published.'
    ],
    facts=[
        {'label': 'Known only from', 'value': 'Geni/MyHeritage family tree (user-contributed; snippets only)', 'confidence': 'lead'},
        {'label': 'Possible Yizkor identification', 'value': '“Schönberger Ella” (Yad Vashem 9476943) — unproved; not linked', 'confidence': 'low'},
        {'label': 'Living status', 'value': 'Unknown; treated as private, no dates published', 'confidence': 'unknown'},
    ],
    father='J_Jeno', mother='J_Janka',
    sources=['X138', 'X139', 'X145', 'X152', 'X153'],
    tags=['schonberger', 'koller', 'lead'],
    notes='User tree only; no record verified. Living status unknown, so treated as living/private with no dates. Do not merge with Yizkor Ella.'
)

add_person('J_Emeric',
    name='Emeric Schönberger', displayName='Emeric Schönberger', given='Emeric', surname='Schönberger',
    sex='M', living=False, generation=5, line='justus', confidence='lead',
    altNames=['Emeric Schonberger', 'Emeric Schoenberger', 'Imre Schönberger'],
    summary='Named in a Geni family tree as a brother of Madeleine (Magda) Schönberger and marked deceased; no record verified; possibly the Yizkor “Schönberger Imre” (unproved).',
    story=[
        'A Geni profile titled “Emeric Schönberger (deceased)” (read only in a Brave snippet) names his mother as Johanna Hannah Schönberger and his siblings as Magda Johana Justus, Alfredo Schönberger, Klara Koller and Gabriella Stern. No dates or places appear in the snippet.',
        'The Oradea Yizkor necrology lists a “Schönberger Imre” next to Jenő and Janka, and Yad Vashem carries it as Yizkor entry 9476942, but no record names Imre’s parents; the equation Emeric = Imre is unproved and he is not merged with the Yizkor candidate.'
    ],
    facts=[
        {'label': 'Known only from', 'value': 'Geni profile (user-contributed; snippet only), marked deceased; no dates', 'confidence': 'lead'},
        {'label': 'Possible Yizkor identification', 'value': '“Schönberger Imre” (Yad Vashem 9476942) — unproved; not linked', 'confidence': 'low'},
    ],
    father='J_Jeno', mother='J_Janka',
    sources=['X138', 'X139', 'X145', 'X152', 'X153'],
    tags=['schonberger', 'lead'],
    notes='User tree only; no record verified. Do not merge with Yizkor Imre (Yad Vashem 9476942).'
)

# add_person keeps a fixed base schema; attach altNames explicitly for the three new people.
people['J_Eivor']['altNames'] = ['Eivor Teresia Margareta Nilsson', 'Eivor Theresia Margareta Nilsson', 'Eivor Nilsson', 'Eivor Schönberger', 'Eivor Schonberger', 'Eivor Teresia Magareta Schonberger']
people['J_Eivor'].update({
    'story': [
        'Eivor Theresia Margareta Nilsson was born on 29 October 1929 in Stockholm, daughter of Rudolf Wilhelm Nilsson (1899–1982) and Sigrid Margareta “Greta” Renström (1898–1977), according to the Segerstedt genealogy pages. She married Alfredo Schönberger at Belém, Brazil, in 1953.',
        'São Paulo state archive index rows for Eivor Teresia Magareta Schonberger (R.E. issued 1953, with renewals in 1967, 1972 and 1977) record her as married, Swedish, with father Rudolf Nilsson and mother Sigrid Margareta Renström. Public Receita Federal CNPJ data for the Belém company Camexim Captura Exportação e Importação Ltda (CNPJ 63.883.748/0001-08) list Eivor Teresia Margareta Schonberger as a partner-administrator from 26 January 1996 (age band 80+), beside Alfred Schonberger (from 1991); the company became inapta on 6 November 2018 for omitted declarations, which is an administrative status, not a death record.',
        'The Segerstedt pages say she died at Belém on 20 March 2001. These are secondary genealogy, index and company-registry sources only; no civil birth, marriage or death record has been read.'
    ],
    'facts': [
        {'label': 'Born', 'value': '29 October 1929 · Stockholm, Sweden (Segerstedt only)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '20 March 2001 · Belém, Pará, Brazil (Segerstedt only; no civil death record read)', 'confidence': 'medium'},
        {'label': 'Parents', 'value': 'Rudolf Wilhelm Nilsson and Sigrid Margareta Renström — Segerstedt; parents’ names match APESP R.E. index rows', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Alfredo (Fredi) Schönberger · 1953 · Belém, Pará, Brazil (Segerstedt only; no marriage record read)', 'confidence': 'medium'},
        {'label': 'Children', 'value': 'Three children, born 1956–1959, living; details withheld', 'confidence': 'medium'},
        {'label': 'Belém company (CNPJ)', 'value': 'Camexim Captura Exportação e Importação Ltda, Belém (PA), CNPJ 63.883.748/0001-08 — Eivor Teresia Margareta Schonberger, sócio-administradora from 26/01/1996 (age band 80+); company inapta 06/11/2018 (not a death record)', 'confidence': 'high'},
    ],
    'sources': ['X134', 'X137', 'X156', 'X157', 'X159'],
    'notes': 'Secondary genealogy (Segerstedt), APESP index and Receita CNPJ open-data mirrors only; no civil birth, marriage or death record read. Her three living children are not added to the archive; names and birthdates withheld.'
})
people['J_Klara']['altNames'] = ['Klara Koller', 'Klara Schönberger', 'Klara Schonberger', 'Klara Koller (born Schönberger)']
people['J_Emeric']['altNames'] = ['Emeric Schonberger', 'Emeric Schoenberger', 'Imre Schönberger']

# Spouse link: Alfredo/Fredi and Eivor, married 1953 at Belém (Segerstedt only).
_set_spouse('J_Fredi', 'J_Eivor', '1953', 'Belém, Pará, Brazil',
            'Married per Segerstedt genealogy only; no civil record read; three children born 1956–1959, living, details withheld',
            'lead')


# ---------------------------------------------------------------------------
# 4. Places: add Belém and Rio de Janeiro; update Oradea and São Paulo
# ---------------------------------------------------------------------------
places.extend([
    {'id': 'belem', 'name': 'Belém', 'modernName': 'Belém, Pará, Brazil',
     'lat': -1.4558, 'lng': -48.4902, 'dates': '1953–2001',
     'summary': 'Pará state capital where Alfredo Schönberger and Eivor Nilsson were married in 1953 (Segerstedt only), where the couple were partners in the Camexim fishing and import-export company (CNPJ open data, 1991–1996), and where Eivor is said to have died on 20 March 2001; no Belém marriage, death or burial record was found.',
     'history': 'The Segerstedt genealogy page (created 2005) gives “Vigda 1953, Belem, Brasilien” for the marriage of Alfredo Schönberger and Eivor Theresia Margareta Nilsson, and “Död 2001-03-20, Belem, Brasilien” for Eivor. No Belém civil marriage, death or burial record has been found: the Pará civil-registration collection is login-gated, and Belém municipal and Jewish cemeteries have no public online name index. Public Receita Federal CNPJ data for CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA (CNPJ 63.883.748/0001-08), a fishing and import-export company at Estrada do Tapanã 339, Icoaraci, Belém, opened 20 November 1991, list ALFRED SCHONBERGER as partner-administrator from 20 November 1991 (age band 80+) and EIVOR TERESIA MARGARETA SCHONBERGER from 26 January 1996 (80+); the company became inapta on 6 November 2018 for omitted declarations, an administrative status that is not a death record. The historical Belém Jewish cemeteries are the Cemitério Judeu Antigo do Guamá (c. 1883–1969) and the Cemitério Israelita Novo do Guamá (from 1940; 492 burials as of 1997); the JewishGen JOWBR burial index requires login and CAHJP Belém registers stop at 1962. Whether Alfredo moved back to Belém with Eivor, or she died there while living elsewhere, is unknown.',
     'personIds': ['J_Eivor', 'J_Fredi'], 'eventIds': ['e_fredi_marriage_1953', 'e_eivor_death_2001'], 'image': ''},
    {'id': 'rio_de_janeiro', 'name': 'Rio de Janeiro', 'modernName': 'Rio de Janeiro, Brazil',
     'lat': -22.9068, 'lng': -43.1729, 'dates': '1953–1961',
     'summary': 'Where the Rio de Janeiro immigration-card index places Alfred Schonberger (born 31 March 1920, “Orada Romania”) arriving in 1953 and Madeleine Joan Justus (born 2 October 1916, Romania) arriving in 1961 with relatives Eugene and Johanna.',
     'history': 'Ancestry’s index to “Rio de Janeiro, Brazil, Immigration Cards, 1900–1965” (originals Arquivo Nacional, Rio de Janeiro; FamilySearch collection 1932363) lists Alfred Schõnberger/Schonberger, born 31 March 1920 at “Orada Romania”, arrival 1953, no relative indexed; and Madeleine Joan Justus, born 2 October 1916, “Rumania”, arrival 1961, Relative(s) “Eugene, Johanna”. Index only; the card images are paywalled and were not viewed. A different Alfred Schonberger, born 20 February 1930 at Novi Sad and arriving in 1954 with parents Sigmund and Irene, is excluded. Madeleine’s 1961 card is best read as a visit to her brother, not emigration; she had lived in Seattle since 1948–49.',
     'personIds': ['J_Fredi', 'J_Madeleine'], 'eventIds': ['e_alfred_rio_arrival_1953', 'e_madeleine_brazil_1961'], 'image': ''},
])
_place_by_id = {p['id']: p for p in places}

_place_by_id['oradea'].update({
    'dates': '1916–1948 (family); city today',
    'summary': 'The city where Madeleine (Magda) Schönberger was born, where her siblings Gabriella and probably Fredi/Alfredo were born, and where she survived the Holocaust with her daughter Marta. The Descoperă/Hungarian Records index adds a 1914 marriage entry for “Schonberger Jeno” (candidate only) and an 18 April 1918 birth entry for “Schonberger Gabriella”.',
    'history': 'Known in Hungarian as Nagyvárad and in German as Großwardein, the city lay in Austria-Hungary until 1918, in Romania afterward, returned to Hungary in 1940, and became Romanian again in 1944–45. Its Jewish community numbered about 30,000 before the war; most were deported to Auschwitz in May–June 1944. The Descoperă/Hungarian Records index adds two civil-register index entries: “Schonberger Jeno”, marriage 29 March 1914, register BH-F-00032-01509-00033, page 169 (bride not shown; candidate only), and “Schonberger Gabriella”, birth 18 April 1918, register BH-F-00032-01509-00060, page 270; neither register image has been read. A Swedish genealogy page gives 31 March 1920 at Oradea as the birth date of Alfredo Schönberger, probably Fredi, but no 1920 Oradea birth entry has been found in the typed index. The family’s other possible children named only in a Geni tree, Klara and Emeric, have no Oradea records attached; the Yizkor names Imre and Ella are unlinked candidates.',
    'personIds': ['J_Madeleine', 'J_Marta', 'J_Jeno', 'J_Janka', 'J_Gabriella', 'J_Tibor', 'J_Fredi', 'J_Klara', 'J_Emeric'],
    'eventIds': ['e_oradea_birth', 'e_gabriella_birth', 'e_marta_birth', 'e_hiding', 'e_deportation', 'e_gabriella_death', 'e_reunion', 'e_fredi_birth', 'e_jeno_marriage_1914']})

_place_by_id['sao_paulo'].update({
    'dates': '1952–2013 (Justus family); 1953–2004 (Schönberger records)',
    'summary': 'Brazilian home of János “Jano” Justus and Lídia Weiß; birthplace of Roberto Justus (1955); burial place of Lídia (2005) and János (2013) at the Cemitério Israelita do Butantã. Also the city whose state archive indexes the foreigner-registration cards (R.E.) of Alfred Schonberger (1953), Eivor Schonberger (1953–1977) and Madeleine Joan Justus (1961), and where an Alfredo Schönberger published numismatic articles in 2002–2004.',
    'history': 'János Justus survived the war in Hungary; his Yad Vashem survivor page gives his post-war location as Brazil. In his son Roberto’s memoir, Janos left Hungary via Paris in 1948 with his wife Lídia, his mother-in-law Helena and his daughter Julianne, and in 1952 founded a construction company in São Paulo with Lucas Nogueira Garcez. Lídia died at São Paulo on 27 May 2005, and Janos on 10 June 2013 aged 92; both were buried at the Cemitério Israelita do Butantã. Roberto Luiz Justus, businessman and television presenter, was born at São Paulo on 30 April 1955. The link between this Brazilian family and Lajos and Friderika’s son is probable, resting on converging compiled and press sources and Janos’s own Yad Vashem page, not on a civil record naming his parents. Separately, the APESP Delegacia de Estrangeiros index (São Paulo state archive) lists Alfred Schonberger, married, Romanian, parents Eugen Schonberger and Hanna Berger, R.E. issued 1953, cert. 1809431, reg. 406252, p. 163; Eivor Schonberger, married, Swedish, parents Rudolf Nilsson and Sigrid Margareta Renström, R.E. issued 1953 with renewals in 1967, 1972 and 1977; and Madeleine Joan Schonberger Justus, R.E. issued 1961, p. 33, all other fields blank. These are index entries only; the cards were not viewed and the R.E. year is a card-issue year, not an arrival date. A São Paulo numismatist “Alfredo Schönberger” published four articles in the Sociedade Numismática Brasileira’s Boletim (nos. 50 of 2002, 53 and 54 of 2004) and appears in the 2021 author tally; he is probably Fredi, though no birth data appears in the bulletins. No Schonberger/Schönberger burial was found in the four São Paulo Chevra Kadisha cemeteries (Butantã, Embu, Vila Mariana, Cubatão), so Fredi’s death and burial remain unresolved.',
    'personIds': ['J_Janos', 'J_Lidia', 'J_Roberto', 'J_Fredi', 'J_Eivor', 'J_Madeleine'],
    'eventIds': ['e_janos_brazil_1952', 'e_roberto_birth_1955', 'e_lidia_death_2005', 'e_janos_death_2013', 'e_alfred_resp_1953', 'e_madeleine_brazil_1961', 'e_snb_article_2002', 'e_snb_articles_2004']})


# ---------------------------------------------------------------------------
# 5. Events: update Gabriella's birth; add 9 events
# ---------------------------------------------------------------------------
for _e in events:
    if _e['id'] == 'e_gabriella_birth':
        _e.update({
            'year': 1918, 'date': '18 April 1918',
            'title': 'Gabriella Schonberger is born in Nagyvárad (Oradea)',
            'body': 'Gabriella (Ela) Schonberger, Madeleine’s sister, is born at Nagyvárad/Oradea to Jenő and Janka Schonberger. The National Archives of Romania’s Descoperă index (via Hungarian Records) lists “Schonberger Gabriella”, birth 18 April 1918, register BH-F-00032-01509-00060, page 270; the register image itself has not been read, and Yad Vashem’s Page of Testimony gives only the year 1918.',
            'placeId': 'oradea', 'personIds': ['J_Gabriella', 'J_Jeno', 'J_Janka'],
            'sourceIds': ['X11', 'X150', 'X151'], 'line': 'justus',
            'image': 'assets/docs/descopera_oradea_births_1916-1918_gabriella_index.jpg', 'confidence': 'medium-high'})

_new_events = [
    {'id': 'e_fredi_birth', 'year': 1920, 'date': '31 March 1920',
     'title': 'Fredi (Alfredo) Schönberger is born at Oradea',
     'body': 'Alfredo (Alfred) Schönberger — probably the brother remembered as Fredi — is born at Oradea (Nagyvárad) on 31 March 1920, according to the Segerstedt genealogy page and the Ancestry Rio de Janeiro immigration-card index (“Alfred Schõnberger”, born 31 March 1920 at “Orada Romania”). His parents are given as Jenő/Eugen Schonberger and Janka/Hanna née Berger by the APESP index row for Alfred (parents “Eugen Schonberger” and “Hanna Berger”). No Oradea birth register entry for 1920 has been read, and no single record names “Fredi”; the identification is probable, not proved.',
     'placeId': 'oradea', 'personIds': ['J_Fredi', 'J_Jeno', 'J_Janka'],
     'sourceIds': ['X137', 'X147', 'X132', 'X150'], 'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_jeno_marriage_1914', 'year': 1914, 'date': '29 March 1914',
     'title': '“Schonberger Jeno” marriage index entry, Oradea — candidate only',
     'body': 'The Descoperă/Hungarian Records index lists “Schonberger Jeno”, marriage at Oradea on 29 March 1914, register BH-F-00032-01509-00033, page 169 (Descoperă cid 9747032; TIFF BH-FD-00032-01509-00033_0171.TIFF). The index names only the groom: the bride is not shown and the register image has not been read. Another Jenő Schönberger lived at Oradea (born 1891, wife Hanni née Berger), so this entry is a candidate for our Jenő’s marriage to Janka née Berger, not proof.',
     'placeId': 'oradea', 'personIds': ['J_Jeno'], 'sourceIds': ['X150', 'X151'], 'line': 'justus',
     'image': 'assets/docs/descopera_oradea_marriages_1913-1914_jeno_index.jpg', 'confidence': 'lead'},
    {'id': 'e_fredi_marriage_1953', 'year': 1953, 'date': '1953',
     'title': 'Alfredo Schönberger marries Eivor Nilsson at Belém',
     'body': 'The Segerstedt genealogy page states “Giftermål: Vigda 1953, Belem, Brasilien” for Alfredo Schönberger and Eivor Theresia Margareta Nilsson. No Belém civil or religious marriage record has been read, and no record names Fredi; the identification of Alfredo with Fredi rests on converging parents, birth date, place and family memory. Three children were born to the couple in 1956–1959 (living; details withheld).',
     'placeId': 'belem', 'personIds': ['J_Fredi', 'J_Eivor'],
     'sourceIds': ['X137', 'X132', 'X134', 'X147'], 'line': 'justus',
     'image': 'assets/docs/segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg', 'confidence': 'medium'},
    {'id': 'e_alfred_rio_arrival_1953', 'year': 1953, 'date': '1953',
     'title': 'Rio immigration-card index: Alfred Schonberger, born 1920 Oradea, arrival 1953',
     'body': 'Ancestry’s index to Rio de Janeiro immigration cards (1900–1965) lists “Alfred Schõnberger” (Alfred Schönberger), born 31 March 1920 at “Orada Romania”, arrival 1953; the Relative(s) field is blank. The card image was not viewed and the index gives no parents. The Segerstedt page independently places Alfredo in Brazil by his 1953 marriage at Belém. This is the strongest single record of an Oradea-born Alfred of the right age entering Brazil, but it does not by itself prove that he is Jenő and Janka’s son or that he was called Fredi. A different Alfred Schonberger (b. 1930 Novi Sad, arrival 1954, parents Sigmund and Irene) is excluded.',
     'placeId': 'rio_de_janeiro', 'personIds': ['J_Fredi'], 'sourceIds': ['X147', 'X137', 'X149'],
     'line': 'justus', 'image': 'assets/docs/ancestry_rio_alfredo_schonberger_search_2026-12-25.jpg', 'confidence': 'medium'},
    {'id': 'e_alfred_resp_1953', 'year': 1953, 'date': '1953',
     'title': 'São Paulo foreigner registration card (R.E.) issued to Alfred Schonberger',
     'body': 'The APESP Delegacia de Estrangeiros index (id 3273460) lists Alfred Schonberger, married, Romanian, father Eugen Schonberger, mother Hanna Berger, certificate 1809431, registration 406252, page 163, with “ano_entrada_alterado” 1953, which APESP’s result page labels “Emissão R.E.” — the year the foreigner-registration card was issued, not an arrival year. The parents’ names match Jenő (=Eugen) and Janka (=Hanna) née Berger. The card image was not viewed. Eivor’s own São Paulo R.E. rows begin in the same year 1953.',
     'placeId': 'sao_paulo', 'personIds': ['J_Fredi', 'J_Jeno', 'J_Janka'],
     'sourceIds': ['X132', 'X134', 'X135'], 'line': 'justus',
     'image': 'assets/docs/apesp_delegacia_alfred_3273460_madeleine_2062279.png', 'confidence': 'medium-high'},
    {'id': 'e_madeleine_brazil_1961', 'year': 1961, 'date': '1961',
     'title': 'Madeleine Joan Justus in Brazil: São Paulo R.E. and Rio card, 1961',
     'body': 'Two official indexes place Madeleine herself in Brazil in 1961. The APESP Delegacia index (id 2062279) lists “Madeleine Joan Schonberger Justus”, R.E. issued 1961, page 33 (volume range Justschenko–Justra), with every other field blank. Ancestry’s Rio de Janeiro immigration-card index (record 5349839) lists Madeleine Joan Justus, born 2 October 1916 in Romania, arrival 1961, Relative(s) “Eugene, Johanna” — matching Jenő (=Eugene) and Janka (=Johanna). Since Madeleine had lived in Seattle since 1948–49, the 1961 card is best read as a visit to her brother Alfredo, but the card images have not been viewed and the interpretation remains open.',
     'placeId': 'rio_de_janeiro', 'personIds': ['J_Madeleine', 'J_Fredi', 'J_Jeno', 'J_Janka'],
     'sourceIds': ['X133', 'X148', 'X132'], 'line': 'justus',
     'image': 'assets/docs/apesp_delegacia_alfred_3273460_madeleine_2062279.png', 'confidence': 'high'},
    {'id': 'e_eivor_death_2001', 'year': 2001, 'date': '20 March 2001',
     'title': 'Eivor Theresia Margareta Schönberger is said to have died at Belém',
     'body': 'The Segerstedt genealogy page gives “Död 2001-03-20, Belem, Brasilien” for Eivor Theresia Margareta f. Nilsson, wife of Alfredo Schönberger. No Belém civil death or burial record has been read; the Belém Jewish cemetery records were not successfully searched. Her own APESP R.E. rows run from 1953 to 1977.',
     'placeId': 'belem', 'personIds': ['J_Eivor', 'J_Fredi'], 'sourceIds': ['X137', 'X134'],
     'line': 'justus', 'image': 'assets/docs/segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg', 'confidence': 'medium'},
    {'id': 'e_snb_article_2002', 'year': 2002, 'date': '2002',
     'title': '“Alfredo Schonberger” publishes a numismatic article in São Paulo',
     'body': 'The Sociedade Numismática Brasileira’s Boletim 50 (2002) carries “Alfabeto Glagolítico nas Cédulas e Moedas da Croácia” by Alfredo Schonberger/Schönberger. The society is based in São Paulo. The article gives no birth date or parents and could be a younger namesake; identification with Fredi/Alfredo is probable, not proved.',
     'placeId': 'sao_paulo', 'personIds': ['J_Fredi'], 'sourceIds': ['X140', 'X143'],
     'line': 'justus', 'image': '', 'confidence': 'medium'},
    {'id': 'e_snb_articles_2004', 'year': 2004, 'date': '2004',
     'title': 'Three more “Alfredo Schonberger” articles appear in the SNB Boletim',
     'body': 'Boletim 53 (2004) lists Alfredo Schonberger as a collaborator and publishes “Duas Moedas Turcas de Belgrado”; Boletim 54 (2004) publishes “O Alfabeto Glagolítico (Quarta Parte)” and “Dois Jetons da Guerra de Independência Holandesa” by him. The 2021 Boletim 80 author tally credits “Alfredo Schönberger” with four contributions (2002–2021). The name is rare in Brazil and the dates fit a retired man in his eighties, but the bulletins give no biographical data: probable same man, not proved.',
     'placeId': 'sao_paulo', 'personIds': ['J_Fredi'], 'sourceIds': ['X141', 'X142', 'X143', 'X140'],
     'line': 'justus', 'image': '', 'confidence': 'medium'},
]
_existing_event_ids = {e['id'] for e in events}
for _e in _new_events:
    if _e['id'] not in _existing_event_ids:
        events.append(_e)


# ---------------------------------------------------------------------------
# 6. Artifacts: 5 new images with transcriptions and context
# ---------------------------------------------------------------------------
_new_artifacts = [
    {'id': 'a_ancestry_rio_alfredo_search',
     'title': 'Ancestry search results — “All Rio de Janeiro, Brazil, Immigration Cards, 1900–1965 results for Alfredo Schonberger”',
     'date': 'captured 25 December 2026 (index arrival year 1953)', 'place': 'Ancestry.com search (index to Arquivo Nacional, Rio de Janeiro cards)',
     'kind': 'record', 'image': 'assets/docs/ancestry_rio_alfredo_schonberger_search_2026-12-25.jpg',
     'thumb': 'assets/thumbs/ancestry_rio_alfredo_schonberger_search_2026-12-25.jpg',
     'personIds': ['J_Fredi'], 'sourceId': 'X147',
     'transcription': 'Header: “Ancestry — All Rio de Janeiro, Brazil, Immigration Cards, 1900–1965 results for Alfredo Schonberger.” Search: Alfredo Schonberger. Filters: Immigration & travel > Citizenship & naturalization > Rio de Janeiro, Brazil, Immigration Cards, 1900–1965 (in Portuguese). “1–5 of 5”. Results table names legible in the capture: “Alfred Schönberger” (three rows); “Elvira Schenberger” (two rows). Birth date, birth place, arrival date and Relative(s) columns are blurred in this capture. Foot of table: “Results 1–5 of 5”.',
     'translation': '', 'language': 'English / Portuguese',
     'context': 'Search result page for “Alfredo Schonberger” in Ancestry’s index to Rio de Janeiro immigration cards, captured 25 December 2026. The page returns five rows: three “Alfred Schönberger” entries and two “Elvira Schenberger” phonetic matches. The detail columns are blurred in this capture, so the image itself proves only the result list; the record values come from the index data saved as X147 (record 4949749: Alfred Schonberger, b. 31 March 1920 “Orada Romania”, arrival 1953) and X149 (records 848195/878287: a different Alfred Schonberger, b. 20 February 1930 Novi Sad, arrival 1954, parents Sigmund and Irene). The card images are paywalled and were not viewed. The identification of Fredi with the 1920 Oradea-born Alfred is probable, not proved.',
     'credit': 'Ancestry.com search results page, captured 25 December 2026 (research/schonberger/evidence_fredi_europe/ancestry_alfredo.png).', 'featured': True},
    {'id': 'a_descopera_jeno_marriage_index',
     'title': 'Descoperă (National Archives of Romania) — Oradea marriage register 1913–1914, cota BH-F-00032-01509-00033; IDX row “Schonberger Jeno”, 29 March 1914, p. 169',
     'date': '29 March 1914 (index row; register image not read)', 'place': 'Oradea (Nagyvárad), Bihor, Romania',
     'kind': 'record', 'image': 'assets/docs/descopera_oradea_marriages_1913-1914_jeno_index.jpg',
     'thumb': 'assets/thumbs/descopera_oradea_marriages_1913-1914_jeno_index.jpg',
     'personIds': ['J_Jeno'], 'sourceId': 'X151',
     'transcription': 'Arhivele Naționale — Portal de Căutare Arhivistică. “Oradea - căsătoriți. Date extreme: 1913.06.15-1914.10.27 / Cota UD: BH-F-00032-01509-00033 / Nivel: niv.Dosar.” Context: BIHOR > COLECȚIA REGISTRELOR DE STARE CIVILĂ > REGISTRE DE STARE CIVILĂ (Oradea, Episcopia Bihor, Seuleuș). Informații de identificare: Cotă BH-F-00032-01509-00033; Titlu Oradea - căsătoriți; Date extreme de creare 1913.06.15-1914.10.27; Nivelul descrierii niv.Dosar. IDX PDF row (extracted): “00033_0171.TIFF | 1914-03-29 | Schonberger Jeno | Nagyvárad | 169 | BH-FD-00032-01509- | 00033_0171.TIFF | 1914-03-29 | Dombai Andras | Bojt | 170.”',
     'translation': 'Oradea – marriages; extreme dates 15 June 1913 – 27 October 1914; archival reference BH-F-00032-01509-00033; item level. Index row: Schonberger Jeno, Nagyvárad, marriage, 29 March 1914, page 169.',
     'language': 'Romanian (inventory); Hungarian register names',
     'context': 'The Descoperă inventory page for the Oradea marriage register that contains the IDX index row “Schonberger Jeno”, 29 March 1914, p. 169 (Descoperă cota cid 9747032; TIFF BH-FD-00032-01509-00033_0171.TIFF). Only the inventory page and IDX PDF were read; the register image itself has not been viewed. The index names only the groom: the bride is not shown. Another Jenő Schönberger lived in Oradea (b. 1891, wife Hanni née Berger), so this is a candidate for our Jenő’s marriage to Janka née Berger, not proof.',
     'credit': 'Descoperă Arhivele Naționale (Romania), cota page cid 9747032, captured 25 December 2026 (research/schonberger/evidence_fredi_europe/descopera_jeno_marriage.png); IDX PDF rows in descopera_idx_key_rows.txt.', 'featured': True},
    {'id': 'a_descopera_gabriella_birth_index',
     'title': 'Descoperă (National Archives of Romania) — Oradea birth register 1916–1918, cota BH-F-00032-01509-00060; IDX row “Schonberger Gabriella”, 18 April 1918, p. 270',
     'date': '18 April 1918 (index row; register image not read)', 'place': 'Oradea (Nagyvárad), Bihor, Romania',
     'kind': 'record', 'image': 'assets/docs/descopera_oradea_births_1916-1918_gabriella_index.jpg',
     'thumb': 'assets/thumbs/descopera_oradea_births_1916-1918_gabriella_index.jpg',
     'personIds': ['J_Gabriella'], 'sourceId': 'X151',
     'transcription': 'Arhivele Naționale — Portal de Căutare Arhivistică. “Oradea - născuți. Date extreme: 1916.12.22-1918.06.25 / Cota UD: BH-F-00032-01509-00060 / Nivel: niv.Dosar.” Context: BIHOR > COLECȚIA REGISTRELOR DE STARE CIVILĂ > REGISTRE DE STARE CIVILĂ (Oradea, Episcopia Bihor, Seuleuș). Informații de identificare: Cotă BH-F-00032-01509-00060; Titlu Oradea - născuți; Date extreme de creare 1916.12.22-1918.06.25; Nivelul descrierii niv.Dosar. IDX PDF row: “Schonberger Gabriella | Nagyvárad | 270 | BH-FD-00032-01509-00060_0342.TIFF | 1918-04-18” (the raw text extract also carries adjacent-column text “1918-04-24 … Maczko Karoly Laszlo … 270”; the register spread was not read).',
     'translation': 'Oradea – births; extreme dates 22 December 1916 – 25 June 1918; archival reference BH-F-00032-01509-00060; item level. Index row: Schonberger Gabriella, Nagyvárad, page 270, 18 April 1918.',
     'language': 'Romanian (inventory); Hungarian register names',
     'context': 'The Descoperă inventory page for the Oradea birth register that contains the IDX index row “Schonberger Gabriella”, 18 April 1918, p. 270 (Descoperă cota cid 9919012; TIFF BH-FD-00032-01509-00060_0342.TIFF). Only the inventory page and IDX PDF were read; the register image has not been viewed, so her parents are not yet read from the entry. Yad Vashem’s Page of Testimony (3916937) places Gabriella’s birth in 1918; the index supplies the exact date 18 April 1918, held here as medium-high until the register page is read. Note also the separate index entries for a Magdolna Schönberger born 2 September 1916 and died 26 November 1916, which are not merged with Madeleine (b. 2 October 1916).',
     'credit': 'Descoperă Arhivele Naționale (Romania), cota page cid 9919012, captured 25 December 2026 (research/schonberger/evidence_fredi_europe/descopera_gabriella.png); IDX PDF rows in descopera_idx_key_rows.txt.', 'featured': True},
    {'id': 'a_apesp_delegacia_alfred_madeleine',
     'title': 'APESP Delegacia de Estrangeiros index rows — Alfred Schonberger (id 3273460, R.E. 1953) and Madeleine Joan Schonberger Justus (id 2062279, R.E. 1961)',
     'date': 'captured 25 December 2026; R.E. issue years 1953 and 1961', 'place': 'São Paulo, Brazil (APESP state archive index)',
     'kind': 'record', 'image': 'assets/docs/apesp_delegacia_alfred_3273460_madeleine_2062279.png',
     'thumb': 'assets/thumbs/apesp_delegacia_alfred_3273460_madeleine_2062279.jpg',
     'personIds': ['J_Fredi', 'J_Madeleine'], 'sourceId': 'X132',
     'transcription': 'Rendered table of two captured APESP Delegacia index rows. Alfred Schonberger — id_estrangeiro_pk 3273460; primeiro_nome_original Alfred; sobrenome_original Schonberger; nome_completo_original Alfred Schonberger; estado_civil C (casado/married); numero_certificado 1809431; numero_registro 406252; nacionalidade_original Rumena; nome_completo_pai_original Eugen Schonberger; nome_completo_mae_original Hanna Berger; ano_entrada_alterado 1953 (APESP label “Emissão R.E.” — issue year, not arrival); idioma Portuguese; localizacao_ficha_fisica {"source_surn_range": "Schomburg-Schoonhoven"}; numero_pagina 163. Madeleine Joan Schonberger Justus — id_estrangeiro_pk 2062279; primeiro_nome_original Madeleine Joan; sobrenome_original Schonberger Justus; nome_completo_original Madeleine Joan Schonberger Justus; estado_civil "" (blank); numero_certificado null; numero_registro null; nacionalidade_original "" (blank); nome_completo_pai_original "" (blank); nome_completo_mae_original "" (blank); ano_entrada_alterado 1961 (Emissão R.E.); idioma Portuguese; localizacao_ficha_fisica {"source_surn_range": "Justschenko-Justra"}; numero_pagina 33.',
     'translation': 'English gloss of fields: full original name; marital status; certificate number; registration number; original nationality; father’s full original name; mother’s full original name; “ano_entrada_alterado”, displayed by APESP as “Emissão R.E.” (year the foreigner-registration card was issued); language; physical card location range; page number. C = casado (married).',
     'language': 'Portuguese (field values); English labels',
     'context': 'Rendered on 25 December 2026 from the two JSON rows returned by APESP’s public Delegacia search; it is not a screenshot of the APESP website and no fields were added or altered. Blank strings and nulls are shown as returned. Alfred’s row names his parents as “Eugen Schonberger” and “Hanna Berger”, matching Jenő (=Eugen) and Janka (=Hanna) née Berger, and gives an R.E. issued in 1953 (certificate 1809431, registration 406252, page 163). Madeleine’s row is “Madeleine Joan Schonberger Justus”, R.E. issued 1961, page 33, all other fields blank. The 1953 year is the R.E. issue year, not an arrival date. The card images were not viewed; the identity of Fredi with Alfred remains probable until the card image, the 1953 Belém marriage record or a 1920 Oradea birth entry is read. Archive sources X132 (Alfred) and X133 (Madeleine).',
     'credit': 'APESP, Memória do Imigrante — Delegacia Especializada de Estrangeiros index, https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia, JSON captured 25 December 2026; table rendered by tools/make_fredi_assets.py.', 'featured': True},
    {'id': 'a_segerstedt_alfredo_eivor',
     'title': 'Segerstedt genealogy — Alfredo Schönberger and Eivor Theresia Margareta Nilsson (live page, 25 December 2026; living children redacted)',
     'date': 'page created 14 August 2005, last changed 6 August 2005; captured 25 December 2026',
     'place': 'Sweden / Oradea / Belém (user-contributed genealogy page)',
     'kind': 'record', 'image': 'assets/docs/segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg',
     'thumb': 'assets/thumbs/segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg',
     'personIds': ['J_Fredi', 'J_Eivor'], 'sourceId': 'X137',
     'transcription': '“Ansedel. Namn: _Alfredo_ Schönberger. Född: 1920-03-31, Oradea, Rumänien. Partners 1: _Eivor_ Theresia Margareta f. Nilsson. Född: 1929-10-29, Stockholm. Död: 2001-03-20, Belem, Brasilien. Far: _Rudolf_ Wilhelm Nilsson (1899-1982). Mor: Sigrid _Margareta_ (Greta) Renström (1898-1977). Giftermål: Vigda 1953, Belem, Brasilien. Barn: child (living; name and year withheld) — child (living; name and year withheld) — child (living; name and year withheld). Senast ändrad 6 aug 2005. Skapad 14 aug 2005.”',
     'translation': 'Family-card page. Name Alfredo Schönberger; born 31 March 1920, Oradea, Romania. Partner 1: Eivor Theresia Margareta née Nilsson; born 29 October 1929, Stockholm; died 20 March 2001, Belém, Brazil; father Rudolf Wilhelm Nilsson (1899–1982); mother Sigrid Margareta (Greta) Renström (1898–1977). Marriage: married 1953, Belém, Brazil. Children: three living children (names and birth years withheld in this archive capture). Last changed 6 August 2005; created 14 August 2005.',
     'language': 'Swedish',
     'context': 'Live capture of http://segerstedt.nu/ps01_275.htm on 25 December 2026 made with tools/capture_fredi_segerstedt.js. The three children listed on the page are living private people; before the screenshot their names and years were replaced in the browser with “child (living; name and year withheld)”, and they are not added as people in this archive. The site is a secondary user-contributed Swedish genealogy (created/modified August 2005), not a civil record, and gives no parents for Alfredo. It supplies the exact 31 March 1920 Oradea date, the 1953 Belém marriage, Eivor’s 1929 Stockholm birth and 2001 Belém death, and her parents Rudolf Nilsson and Sigrid Margareta Renström, matching the official APESP index rows for Alfred (parents Eugen/Hanna) and Eivor (parents Rudolf/Sigrid). The page does not use the nickname “Fredi”.',
     'credit': 'Segerstedt genealogy, http://segerstedt.nu/ps01_275.htm (captured 25 Dec 2026; redacted capture); saved page research/schonberger/evidence_fredi_brazil/segerstedt_ps01_275.html.', 'featured': True},
    {'id': 'a_camexim_cnpj_alfred_eivor',
     'title': 'Receita Federal CNPJ data (mirrors) — Camexim Captura Exportação e Importação Ltda, Belém (PA), CNPJ 63.883.748/0001-08: Alfred Schonberger (1991) and Eivor Teresia Margareta Schonberger (1996), company inapta 2018',
     'date': 'opened 20 November 1991; partners entered 1991 and 1996; inapta 6 November 2018; rendered 25 December 2026',
     'place': 'Estrada do Tapanã 339, Icoaraci, Belém, Pará, Brazil',
     'kind': 'record', 'image': 'assets/docs/camexim_cnpj_alfred_eivor_belem_2026-12-25.png',
     'thumb': 'assets/thumbs/camexim_cnpj_alfred_eivor_belem_2026-12-25.jpg',
     'personIds': ['J_Fredi', 'J_Eivor'], 'sourceId': 'X156',
     'transcription': 'CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA — CNPJ 63.883.748/0001-08 — Matriz — Inapta — Data da Situação Cadastral 06/11/2018 — Motivo: Omissão de Declarações — Data de Abertura 20/11/1991 — Belém (PA) — CEP 66825-010 — Atividade principal 0311602 (Pesca de crustáceos e moluscos em água salgada), secundária 0312402 (água doce). Endereço: LOC ESTRADA DO TAPANA, 339 - ICOARACI - Belém - PA. Quadro de Sócios e Administradores: ALFRED SCHONBERGER — Sócio-Administrador — Entrada na sociedade 20/11/1991 — Faixa Etária 80 anos ou mais — Pessoa Física; EIVOR TERESIA MARGARETA SCHONBERGER — Sócio-Administrador — Entrada na sociedade 26/01/1996 — Faixa Etária 80 anos ou mais — Pessoa Física; PEDRO FERREIRA DA CUNHA — Sócio-Administrador — Entrada na sociedade 25/02/1999 — Faixa Etária 71 a 80 anos — Pessoa Física.',
     'translation': '', 'language': 'Portuguese (transcribed); English labels in the rendered table',
     'context': 'Rendered on 25 December 2026 from research/schonberger/evidence_fredi_brazil_pass2/camexim_cnpj_search_excerpts.txt, which records public Receita Federal CNPJ open data as shown on Brasil CNPJs, cnpj.biz and ConsultaSocio search-index renderings; the Casa dos Dados mirror was fetched directly and confirms the company status and opening date but not the partner names (X157). This is not a screenshot of the Receita Federal site; the official consultation page is captcha-gated and was not fetched. No CPF numbers are reproduced. The partner names match the APESP card forms Alfred Schonberger and Eivor Teresia Margareta Schonberger, placing the couple in Belém from 1991–1996. The company became inapta on 6 November 2018 for omitted declarations; that is an administrative status, not a death record, and does not prove when Alfred died or that he was alive then. No Belém marriage, death or burial record was found.',
     'credit': 'Receita Federal do Brasil CNPJ open data via Brasil CNPJs, cnpj.biz, ConsultaSocio and Casa dos Dados; excerpt captured in research/schonberger/evidence_fredi_brazil_pass2/; table rendered by tools/make_fredi_assets.py.', 'featured': True},
]
_existing_artifact_ids = {a['id'] for a in artifacts}
for _a in _new_artifacts:
    if _a['id'] not in _existing_artifact_ids:
        artifacts.append(_a)

# ===========================================================================
# 7. Europe pass-2 correction (25 December 2026): Oradea register pages read
#    Sources X160–X167; corrects the earlier "two Jenős" separation.
# ===========================================================================
fredi_pass2_sources = [
    {'id': 'X160',
     'shortTitle': 'Oradea civil marriage register 1914, entry 141 (book BH-F-00032-01509-00033, p. 169) — Schönberger Jenő (b. 18 May 1891, Sámuel & Johanna Bleier) × Berger Hani (b. 1890, Salamon & Regina Leitmann), 29 March 1914',
     'title': 'Oradea civil marriage register, 1913–1914, book BH-F-00032-01509-00033, register page 169, entry (Folyó szám) 141: Schönberger Jenő, kereskedősegéd, and Berger Hani, varrónő, married 29 March 1914 at Nagyvárad (Oradea) — original register image read',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal; Oradea civil registration book BH-F-00032-01509-00033 (PDF reg_00033_part04.pdf p. 5 = register p. 169; image BH-FD-00032-01509-00033_0171.TIFF)',
     'date': '29 March 1914; read 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9747032',
     'type': 'civil marriage register (original image read)',
     'reliability': 'primary civil-register image read directly; minor uncertainty in bride’s birth month/day and witness names; earlier index-only row X150/X151 superseded by this image',
     'accessed': '2026-12-25',
     'quote': 'Oradea civil marriage register, 1913–1914, book BH-F-00032-01509-00033, register p. 169, entry (Folyó szám) 141; PDF reg_00033_part04.pdf p. 5 = register p. 169; image BH-FD-00032-01509-00033_0171.TIFF. Date/place: Nagyvárad, 1914. március 29. Groom: Schönberger Jenő, kereskedősegéd (shop assistant), izr., born 1891. május 18., residence Mvárad, parents Schönberger Sámuel and Bleier Johanna. Bride: Berger Hani, varrónő (seamstress), izr., born 1890 (month/day partly legible), residence Mvárad, Rómer u. 5, parents Berger Salamon and Leitmann Regina. Witness names partly legible (one appears to be Tóth Lajos). Reads in research/schonberger/evidence_fredi_europe_pass2/page_readings_pass2.md; crops marriage_entry141_crop_p005.png and marriage_entry141_bride_p005.png.'},
    {'id': 'X161',
     'shortTitle': 'Oradea civil birth register 1918, entry 385 (book BH-F-00032-01509-00060, p. 270) — Gabriella, daughter of Schönberger Jenő (shop assistant, 26) and Berger Hani (27), 18 April 1918, Szacsvay u. 10; 1945 ex officio annotation',
     'title': 'Oradea civil birth register, 1916–1918, book BH-F-00032-01509-00060, register page 270, entry (Folyó szám) 385: Gabriella, daughter of Schönberger Jenő and Berger Hani, born 18 April 1918 at Nagyvárad, Szacsvay u. 10 — original register image read',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal; Oradea civil registration book BH-F-00032-01509-00060 (PDF reg_00060_part07.pdf p. 17 = register p. 270; image BH-FD-00032-01509-00060_0342.TIFF)',
     'date': '18 April 1918; read 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919012',
     'type': 'civil birth register (original image read)',
     'reliability': 'primary civil-register image read directly; mother’s age second digit uncertain (27 with descender; father’s 26 clear); mother’s name clearly reads Hani, not Janka',
     'accessed': '2026-12-25',
     'quote': 'Oradea civil birth register, 1916–1918, book BH-F-00032-01509-00060, register p. 270, entry (Folyó szám) 385; PDF reg_00060_part07.pdf p. 17 = register p. 270; image BH-FD-00032-01509-00060_0342.TIFF. Registered 1918 April (day looks 29); born 1918. ápr. 18. Child: Gabriella, leány (girl), izr. Father: Schönberger Jenő, kereskedősegéd (shop assistant), izr., age 26. Mother: Berger Hani, izr., age 27 (second digit has a descender; could be misread; fits Hani age 26 in Sep 1916). Residence: Nagyvárad, Szacsvay u. 10. Later Romanian annotation: “Înscrisă din oficiu la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septembrie 1945 … 13 Decembrie 1945” — an ex officio 1945 registration citing death act no. 1132 of 2 September 1945 (not itself the date of death). Reads in research/schonberger/evidence_fredi_europe_pass2/page_readings_pass2.md; crops gabriella_entry385_full_p017.png, gabriella_entry385_note_p017.png, gabriella_parents_zoom_p017.png.'},
    {'id': 'X162',
     'shortTitle': 'Oradea civil birth register 1916, entry 431 (book BH-F-00032-01509-00059, p. 240) — Magdolna, daughter of Schönberger Jenő (shop assistant, 25) and Berger Hani (26), born 2 September 1916, registered 3 October 1916, Templomtér 13',
     'title': 'Oradea civil birth register, 1915–1916, book BH-F-00032-01509-00059, register page 240, entry (Folyó szám) 431: Magdolna, daughter of Schönberger Jenő and Berger Hani, born 2 September 1916 at Nagyvárad, Templomtér 13 — original register image read',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal; Oradea civil registration book BH-F-00032-01509-00059 (PDF reg_00059_part05.pdf p. 34 = register p. 240; image BH-FD-00032-01509-00059_0309.TIFF)',
     'date': '2 September 1916 (registered 3 October 1916); read 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919011',
     'type': 'civil birth register (original image read)',
     'reliability': 'primary civil-register image read directly; parents, ages, dates and address legible',
     'accessed': '2026-12-25',
     'quote': 'Oradea civil birth register, 1915–1916, book BH-F-00032-01509-00059, register p. 240, entry (Folyó szám) 431; PDF reg_00059_part05.pdf p. 34 = register p. 240; image BH-FD-00032-01509-00059_0309.TIFF. Registered 1916. okt. 3.; born 1916. szept. 2. Child: Magdolna, leány (girl), izr. Father: Schönberger Jenő, kereskedősegéd (shop assistant), izr., age 25. Mother: Berger Hani, izr., age 26. Residence: Nagyvárad, Templomtér 13. Reads in research/schonberger/evidence_fredi_europe_pass2/page_readings_pass2.md; crops magdolna_entry431_full_p034.png, magdolna_address2_p034.png, magdolna_mother_600_p034.png.'},
    {'id': 'X163',
     'shortTitle': 'Oradea civil death index rows only — Magdolna Schönberger d. 26 Nov 1916 (book 00072 p. 234) and Samuel Schönberger d. 30 Oct 1916 (p. 207); images not read',
     'title': 'Oradea civil death index rows, 1916, book BH-F-00032-01509-00072 — “Schonberger Magdolna” (26 November 1916, p. 234, image _0236.TIFF) and “Schonberger Samuel” (30 October 1916, p. 207, image _0209.TIFF); index only, images not read',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal, Descoperă IDX PDF book 00072 (cid 9919030) and Hungarian Records index',
     'date': 'index rows 1916; accessed 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919030',
     'type': 'civil death register index (images not read)',
     'reliability': 'index only; no parents, ages or places shown; images not downloaded or read; identifications are leads only',
     'accessed': '2026-12-25',
     'quote': 'Oradea civil death index rows (index only; images not read): “Schonberger Magdolna”, death 26 November 1916, book BH-F-00032-01509-00072, p. 234, image BH-FD-00032-01509-00072_0236.TIFF, Descoperă cid 9919030 (IDX 00072 p. 88 + Hungarian Records); “Schonberger Samuel”, death 30 October 1916, same book, p. 207, image BH-FD-00032-01509-00072_0209.TIFF (IDX 00072 p. 78). No parents, ages or places shown; images were not downloaded or read. The Magdolna row is likely the infant born 2 September 1916, and Samuel a possible relative (even the father of Jenő), but neither is confirmed and neither is merged as fact.'},
    {'id': 'X164',
     'shortTitle': 'Oradea birth index rows only — Karolina (24 Mar 1912), Klara (6 Jan 1915), Pal (21 Jan 1917), Fridolin (20 Mar 1917); parents unread, unassigned',
     'title': 'Oradea civil birth index rows only (Descoperă IDX PDFs + Hungarian Records): Karolina 24 March 1912, Klara 6 January 1915, Pal 21 January 1917, Fridolin 20 March 1917 — parents and images unread; no Emeric/Imre/Ella/Fredi/Alfred entry',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal IDX PDFs for books 00015, 00058, 00060 and Hungarian Records name index',
     'date': 'index rows 1912–1917; accessed 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919010',
     'type': 'civil birth register index (images not read)',
     'reliability': 'index only; parents and images unread; rows unassigned and not added as people; no second Magdolna/Madeleine entry found',
     'accessed': '2026-12-25',
     'quote': 'Oradea birth index rows (index only; parents and images unread): “Schonberger Karolina”, birth 24 March 1912, book BH-F-00032-01509-00015 p. 137, image BH-FD-00032-01509-00015_0176.TIFF, cid 9746998 (IDX 00015 p. 51 + Hungarian Records); “Schonberger Klara”, birth 6 January 1915, book BH-F-00032-01509-00058 p. 166, image BH-FD-00032-01509-00058_0206.TIFF, cid 9919010 (IDX 00058); “Schonberger Pal”, birth 21 January 1917, book BH-F-00032-01509-00060 p. 27, image BH-FD-00032-01509-00060_0036.TIFF, cid 9919012 (IDX 00060 p. 10); “Schonberger Fridolin”, birth 20 March 1917, book 00060 p. 56, image BH-FD-00032-01509-00060_0073.TIFF (IDX 00060 p. 20; locality “–”, outside the Nagyvárad-filtered list). No Emeric/Imre, Ella, Fredi, Alfred, Alfredo or Alfréd entries exist in the online indexes (books 00058–00061) or Hungarian Records; no second Magdolna/Madeleine 1916 birth entry was found; book 00061 (1918–1919) has no Schönberger rows. Klara (Jan 1915) comes 9 months after the March 1914 marriage and could be a first child of Jenő & Hani; Pal (Jan 1917) is only 4.5 months after Magdolna (Sep 1916) and cannot be Hani’s child. All four are unassigned index rows and are not added as people.'},
    {'id': 'X165',
     'shortTitle': '1920 Oradea birth register BH-F-00032-01509-00062 (cid 9919014, 1919–1920) catalogued but not digitised; index 00098 (1916–1921) also 0 online files; no Alfred/Alfréd index entry',
     'title': 'Descoperă 1920 Oradea birth register BH-F-00032-01509-00062 (1919.10.10–1920.08.14, cid 9919014) and alphabetical birth index 00098 (1916–1921, cid 15534171) catalogued with zero online files; no Alfred/Alfréd/Alfredo/Fredi entry in the online indexes; FamilySearch catalog 1452460 requires sign-in',
     'publisher': 'Arhivele Naționale ale României, Descoperă portal; Hungarian Records name index; FamilySearch catalog 1452460',
     'date': 'checked 25 December 2026',
     'url': 'https://descopera.arhivelenationale.ro/cota/?cid=9919014',
     'type': 'archive catalogue / access negative',
     'reliability': 'catalogue/access negative; absence from online index is not proof of no birth record; register images not seen',
     'accessed': '2026-12-25',
     'quote': 'Descoperă cota pages: Oradea births BH-F-00032-01509-00062 (1919.10.10–1920.08.14, cid 9919014, 300 pages) and next book 00063 (cid 9919015), the 1921–1924 birth books 00087–00090 and the 1916–1921 alphabetical birth index BH-F-00032-01509-00098 (cid 15534171) are catalogued but contain 0 online media/PDF files; the cota HTML has zero api/media/file links. The 1920 birth register that would contain an Alfred/Alfréd birth on 31 March 1920 is therefore not readable online. Hungarian Records queries (Descoperă index) for Schönberger + Nagyvárad with given Alfréd, Alfred, Alfredo, Fredi or Frigyes returned no entry; all-towns Alfréd/Alfred/Alfredo/Fredi returned none (Frigyes returned only unrelated Schönberger Frigyesné b. 1902, Arolsen 3.1.1.3/78775514). FamilySearch catalog 1452460 and record search redirect to ident.familysearch.org sign-in; no login attempted. No other free index or hosted copy of the 1920 Oradea births was found. See research/schonberger/evidence_fredi_europe_pass2/oradea_birth_books_online_status.tsv and cota_9919014.html.'},
    {'id': 'X166',
     'shortTitle': 'Yad Vashem 17492892 — Jenő (Jeno) Schönberger, b. 18 May 1891, parents Szamuel & Johanna Bleier, wife Hanni née Berger, deported 1944, died at Wille 9 February 1945 (testimony)',
     'title': 'Yad Vashem, Hall of Names, Item 17492892 — Jenő Schönberger (Jeno Schonberger), born 18 May 1891 at Nagyvárad to Szamuel and Johanna née Bleier, husband of Hanni née Berger, deported in 1944, died at Wille on 9 February 1945 of wounds from an air attack on the transport',
     'publisher': 'Yad Vashem, Hall of Names (researcher-submitted Page of Testimony)',
     'date': 'accessed 25 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/17492892',
     'type': 'Holocaust testimony (Page of Testimony)',
     'reliability': 'researcher-submitted testimony; not a civil death record; birth date/place, parents, wife and death details stated by submitter, not independently civil-verified',
     'accessed': '2026-12-25',
     'quote': 'Yad Vashem item 17492892: “Jeno Schonberger” / Jenő Schönberger, born 18 May 1891 at Nagyvárad, parents Szamuel and Johanna née Bleier, wife Hanni née Berger; deported in 1944; died at Wille on 9 February 1945 of wounds from an air attack on the transport. Researcher-submitted testimony (submitter Jürgen Kutscheidt); no civil death record read.'},
    {'id': 'X167',
     'shortTitle': 'Europe pass-2 pre-Brazil transit check — no 1940–1952 record found for Alfred/Alfréd/Alfredo/Fredi Schönberger b. 1920; Arolsen CM/1 and Brazil rolls not name-searchable',
     'title': 'Europe pass-2 quick 1940–1952 transit/emigration check — no record found for Alfred/Alfréd/Alfredo/Fredi Schönberger (b. 31 March 1920); Arolsen CM/1 and Brazil emigration rolls not searched by name',
     'publisher': 'Web searches and Hungarian Records index (including Arolsen entries); Arolsen CM/1 files and Brazil emigration nominal rolls (3.1.3.2) not name-searchable here',
     'date': 'checked 25 December 2026',
     'url': 'https://hungarianrecords.com/name-index/?q=Sch%C3%B6nberger&t=Nagyv%C3%A1rad&sp=exact',
     'type': 'negative search / access note',
     'reliability': 'negative search only; limited access; not proof of absence',
     'accessed': '2026-12-25',
     'quote': 'Europe pass-2 quick check of 1940–1952 pre-Brazil transit: web searches (Alfred/Alfréd/Alfredo Schönberger + DP camp/refugee/1946–1952/Brazil) and Hungarian Records index (including Arolsen entries) for Alfred/Alfréd/Alfredo/Fredi Schönberger returned no relevant 1940–1952 emigration, DP-camp or Brazil-transit record for Alfred b. 1920. The only Frigyes entry is unrelated (Schönberger Frigyesné, b. 1902, Arolsen 3.1.1.3/78775514). Arolsen CM/1 Care & Maintenance files and Brazil emigration nominal rolls (3.1.3.2) were not name-searchable here. Not found; no conclusion beyond that.'},
]
for _s in fredi_pass2_sources:
    if _s['id'] not in source_ids:
        sources.append(_s)
        source_ids.add(_s['id'])

# --- New generation-6 parents and infant daughter Magdolna ---
add_person('J_Samuel',
    name='Sámuel Schönberger', displayName='Sámuel Schönberger', given='Sámuel', surname='Schönberger',
    sex='M', living=False, generation=6, line='justus', confidence='high',
    altNames=['Samuel Schönberger', 'Schonberger Samuel', 'Schönberger Sámuel', 'Schönberger Samuel'],
    summary='Named in the Oradea civil marriage entry of 29 March 1914 as the father of Jenő Schönberger (b. 18 May 1891); Yad Vashem 17492892 calls him Szamuel. No birth, marriage or death dates are proved.',
    story=[
        'The Oradea civil marriage register entry no. 141 of 29 March 1914 (book BH-F-00032-01509-00033, p. 169) names the groom Schönberger Jenő, born 18 May 1891, as son of Schönberger Sámuel and Bleier Johanna. Yad Vashem item 17492892 gives the same parents as Szamuel and Johanna née Bleier.',
        'An Oradea civil death index row for “Schonberger Samuel” on 30 October 1916 (book BH-F-00032-01509-00072, p. 207) is index-only; the image has not been read and no parents or age are shown in the index. It could be this Samuel, but it is a lead only and is not merged as a fact.'
    ],
    facts=[
        {'label': 'Named as father', 'value': 'Schönberger Sámuel in son Jenő’s 1914 marriage entry no. 141; “Szamuel” in Yad Vashem 17492892', 'confidence': 'high'},
        {'label': 'Possible death index', 'value': '“Schonberger Samuel”, death Oradea 30 October 1916, book 00072 p. 207 — index only, image unread; not merged', 'confidence': 'lead'},
    ],
    sources=['X160', 'X166', 'X163'], tags=['schonberger', 'schönberger'])

add_person('J_JohannaBleier',
    name='Johanna Bleier', displayName='Johanna Bleier', given='Johanna', surname='Bleier',
    sex='F', living=False, generation=6, line='justus', confidence='high',
    altNames=['Bleier Johanna', 'Johanna Bleier', 'Hanna Bleier'],
    summary='Named in the Oradea civil marriage entry of 29 March 1914 as the mother of Jenő Schönberger (b. 18 May 1891); Yad Vashem 17492892 gives the same name.',
    story=[
        'The Oradea civil marriage register entry no. 141 of 29 March 1914 names the groom Schönberger Jenő, born 18 May 1891, as son of Schönberger Sámuel and Bleier Johanna. Yad Vashem item 17492892 gives his parents as Szamuel and Johanna née Bleier.'
    ],
    facts=[{'label': 'Named as mother', 'value': 'Bleier Johanna in son Jenő’s 1914 marriage entry no. 141; Johanna née Bleier in Yad Vashem 17492892', 'confidence': 'high'}],
    sources=['X160', 'X166'], tags=['schonberger', 'bleier'])

add_person('J_SalamonBerger',
    name='Salamon Berger', displayName='Salamon Berger', given='Salamon', surname='Berger',
    sex='M', living=False, generation=6, line='justus', confidence='high',
    altNames=['Salamon Berger', 'Berger Salamon', 'Salomon Berger'],
    summary='Named in the Oradea civil marriage entry of 29 March 1914 as the father of Hani Berger (b. 1890), probably the Janka/Johanna of the family testimony and 1961 Rio card.',
    story=[
        'The Oradea civil marriage register entry no. 141 of 29 March 1914 names the bride Berger Hani, born 1890, as daughter of Berger Salamon and Leitmann Regina. The same Hani appears as mother of Magdolna (1916) and Gabriella (1918). Whether she is the Janka of Yad Vashem and the Yizkor list and the Johanna of Madeleine’s 1961 Rio card is probable, not directly proved.'
    ],
    facts=[{'label': 'Named as father', 'value': 'Berger Salamon in daughter Hani’s 1914 marriage entry no. 141', 'confidence': 'high'}],
    sources=['X160', 'X161', 'X162'], tags=['berger', 'leitmann'])

add_person('J_ReginaLeitmann',
    name='Regina Leitmann', displayName='Regina Leitmann', given='Regina', surname='Leitmann',
    sex='F', living=False, generation=6, line='justus', confidence='high',
    altNames=['Leitmann Regina', 'Regina Leitmann'],
    summary='Named in the Oradea civil marriage entry of 29 March 1914 as the mother of Hani Berger (b. 1890), probably the Janka/Johanna of the family testimony and 1961 Rio card.',
    story=[
        'The Oradea civil marriage register entry no. 141 of 29 March 1914 names the bride Berger Hani, born 1890, as daughter of Berger Salamon and Leitmann Regina. The same Hani appears as mother of Magdolna (1916) and Gabriella (1918). Whether she is the Janka of Yad Vashem and the Yizkor list and the Johanna of Madeleine’s 1961 Rio card is probable, not directly proved.'
    ],
    facts=[{'label': 'Named as mother', 'value': 'Leitmann Regina in daughter Hani’s 1914 marriage entry no. 141', 'confidence': 'high'}],
    sources=['X160', 'X161', 'X162'], tags=['berger', 'leitmann'])

add_person('J_Magdolna',
    name='Magdolna Schönberger', displayName='Magdolna Schönberger', given='Magdolna', surname='Schönberger',
    sex='F', living=False, generation=5, line='justus', confidence='high',
    altNames=['Magdolna Schonberger', 'Schonberger Magdolna', 'Magdolna Schönberger'],
    birth={'date': '1916-09-02', 'display': '2 September 1916', 'place': 'Nagyvárad (Oradea), Romania'},
    death={'date': '1916-11-26', 'display': '26 November 1916', 'place': 'Oradea (index only)'},
    birthPlace='Nagyvárad (Oradea), Bihor, Romania', deathPlace='Oradea (Nagyvárad), Romania (index only)',
    summary='Infant daughter of Jenő Schönberger and Hani Berger, born 2 September 1916 at Templomtér 13, Oradea (entry 431); probably the Magdolna whose death is indexed on 26 November 1916 (death image not read); not Madeleine.',
    story=[
        'The Oradea civil birth register entry no. 431 (book BH-F-00032-01509-00059, p. 240) records Magdolna, a girl, born on 2 September 1916 at Nagyvárad, Templomtér 13, and registered on 3 October 1916. Her father is Schönberger Jenő, a shop assistant (kereskedősegéd), aged 25; her mother is Berger Hani, aged 26. The same couple married at Oradea on 29 March 1914, and the father’s age fits a birth in 1891.',
        'An Oradea civil death index row records “Schonberger Magdolna” dying on 26 November 1916 (book BH-F-00032-01509-00072, p. 234); the death image has not been read, so the identification with this infant is probable only. She is a different child from Madeleine, whose family and 1961 Rio-card date is 2 October 1916, and she is not merged with Madeleine.'
    ],
    facts=[
        {'label': 'Born', 'value': '2 September 1916 · Nagyvárad, Templomtér 13 (entry 431; registered 3 October 1916)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Schönberger Jenő, shop assistant aged 25, and Berger Hani, aged 26 — named in entry 431', 'confidence': 'high'},
        {'label': 'Died', 'value': '26 November 1916 · Oradea — death index only, image unread; likely this infant but unproved', 'confidence': 'lead'},
        {'label': 'Not Madeleine', 'value': 'Different birth date from Madeleine’s family/Rio-card date (2 October 1916) and indexed infant death; kept separate', 'confidence': 'high'},
    ],
    father='J_Jeno', mother='J_Janka',
    sources=['X162', 'X163', 'X164', 'X160', 'X161'], tags=['schonberger', 'schönberger', 'infant'],
    notes='Birth read from entry 431 image; death index only (image unread). Daughter of Jenő b. 1891 and Hani Berger by the civil record; linked here to J_Jeno/J_Janka on the probable Hani=Janka equation. Not Madeleine.'
)

people['J_Samuel']['altNames'] = ['Samuel Schönberger', 'Schonberger Samuel', 'Schönberger Sámuel', 'Schönberger Samuel']
people['J_JohannaBleier']['altNames'] = ['Bleier Johanna', 'Johanna Bleier', 'Hanna Bleier']
people['J_SalamonBerger']['altNames'] = ['Salamon Berger', 'Berger Salamon', 'Salomon Berger']
people['J_ReginaLeitmann']['altNames'] = ['Leitmann Regina', 'Regina Leitmann']
people['J_Magdolna']['altNames'] = ['Magdolna Schonberger', 'Schonberger Magdolna', 'Magdolna Schönberger']

# --- J_Jeno override: corrected birth, parents, death and identification ---
people['J_Jeno'].update({
    'name': 'Jenő (Eugen / Eugene Joseph) Schonberger', 'displayName': 'Jenő (Eugen) Schonberger',
    'given': 'Jenő (Eugen)', 'surname': 'Schonberger',
    'altNames': ['Jeno Schonberger', 'Jenő Schönberger', 'Jeno Schoenberger', 'Schönberger Jenő',
                 'Eugen Schonberger', 'Eugen Schönberger', 'Eugene Joseph Schönberger', 'Eugene Joseph Schonberger'],
    'sex': 'M', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'high',
    'birth': {'date': '1891-05-18', 'display': '18 May 1891', 'place': 'Nagyvárad (Oradea), Romania'},
    'death': {'date': '1945-02-09', 'display': '9 February 1945', 'place': 'Wille'},
    'birthPlace': 'Nagyvárad (Oradea), Bihor, Romania',
    'deathPlace': 'Wille (location not confidently identified)',
    'father': 'J_Samuel', 'mother': 'J_JohannaBleier',
    'summary': 'Oradea shop assistant (kereskedősegéd), born 18 May 1891 to Sámuel Schönberger and Johanna Bleier; married Hani (Hanni) Berger on 29 March 1914; father of Magdolna (1916), Gabriella (1918) and probably Madeleine and Fredi if Hani is the Janka/Johanna of the testimony and 1961 Rio card; deported 1944 and said by Yad Vashem testimony to have died at Wille on 9 February 1945.',
    'story': [
        'Jenő (Eugen / Eugene Joseph) Schönberger was born on 18 May 1891 at Nagyvárad (Oradea), son of Sámuel Schönberger and Johanna Bleier. He worked as a kereskedősegéd, a shop assistant. On 29 March 1914 he married Hani Berger (born 1890), daughter of Salamon Berger and Regina Leitmann, at Oradea; the civil marriage entry no. 141 (book BH-F-00032-01509-00033, p. 169) records both sets of parents and the bride’s residence at Rómer u. 5.',
        'The same couple appears in the Oradea civil birth registers: Magdolna, born 2 September 1916 at Templomtér 13 and registered on 3 October 1916 (entry 431), and Gabriella, born 18 April 1918 at Szacsvay u. 10 (entry 385). In both entries the father is Schönberger Jenő, shop assistant, aged 25 and 26, and the mother is Berger Hani, aged 26 and 27; the father’s ages fit a birth in 1891. The 1914 marriage, the 1916 Magdolna birth and the 1918 Gabriella birth therefore belong to one couple: Jenő b. 18 May 1891 (Sámuel and Johanna Bleier) and Hani Berger (Salamon and Regina Leitmann).',
        'Yad Vashem item 17492892 records Jenő Schönberger (Jeno Schonberger), born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née Berger, deported in 1944, dying at Wille on 9 February 1945 of wounds from an air attack on the transport. That is researcher-submitted testimony, not a civil death record. The earlier research treated this man as a different Jenő, because Gabriella’s Page of Testimony and the Yizkor list call her mother Janka and Madeleine’s 1961 Rio card gives Johanna. The civil registers name Hani. Hani/Hanni, Janka and Johanna are probably forms of the same woman, and this Jenő is probably Madeleine’s and Fredi’s father, but no record directly equates Hani with Janka, and Madeleine’s own birth record has not been found. The Oradea death-index row for Samuel Schönberger on 30 October 1916 is a possible link to his father but is index-only and unconfirmed.'
    ],
    'facts': [
        {'label': 'Born', 'value': '18 May 1891 · Nagyvárad (Oradea) — civil marriage entry 141 and Yad Vashem 17492892', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Sámuel Schönberger and Johanna Bleier — named in marriage entry 141; “Szamuel and Johanna née Bleier” in Yad Vashem 17492892', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Kereskedősegéd (shop assistant) — marriage 1914, Magdolna 1916, Gabriella 1918', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Hani (Hanni) Berger · 29 March 1914 · Oradea, entry 141 — probably the Janka/Johanna of testimony and 1961 Rio card; equation unproved', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Magdolna (b. 2 Sep 1916), Gabriella (b. 18 Apr 1918); probably Madeleine and Fredi (Alfred) if Hani = Janka; Klara/Emeric Geni-tree only; Yizkor Imre/Ella unlinked', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '9 February 1945 · Wille — Yad Vashem 17492892 testimony: deported 1944, died of wounds from an air attack on the transport; civil death record not read', 'confidence': 'medium-high'},
        {'label': '1914 marriage index', 'value': 'Entry 141, book BH-F-00032-01509-00033 p. 169 — image read: Jenő b. 18 May 1891, Sámuel & Johanna Bleier; bride Hani Berger b. 1890, Salamon & Regina Leitmann', 'confidence': 'high'},
        {'label': 'Fate', 'value': 'Deported in 1944; died at Wille 9 February 1945 (Yad Vashem testimony)', 'confidence': 'medium-high'},
    ],
    'sources': ['X160', 'X161', 'X162', 'X163', 'X164', 'X165', 'X166', 'X167', 'X132', 'X148', 'X138', 'X139', 'X145', 'X150', 'X151', 'X152', 'X153', 'X11', 'X12', 'X13', 'X26', 'X22'],
    'tags': ['schonberger', 'schönberger', 'holocaust-victim', 'justus'],
    'notes': 'Corrected 25 December 2026 from the Oradea register images (X160–X162): the 1914 marriage, 1916 Magdolna birth and 1918 Gabriella birth name Jenő b. 18 May 1891 (parents Sámuel Schönberger & Johanna Bleier) and Hani Berger (parents Salamon Berger & Regina Leitmann). This is the man earlier called “the other Jenő” and Yad Vashem 17492892; the earlier separation is no longer supported. He is probably the same as Madeleine’s and Fredi’s father if Hani = Janka/Johanna, but that equation is unproved and Madeleine’s own birth record is missing. Yad Vashem 17492892 says he died at Wille on 9 February 1945 (testimony); the civil death record has not been read. Index-only rows X150/X151 are superseded by the image readings. The 1920 birth register book 00062 that would name Fredi’s father is catalogued but not digitised (X165).'
})

# --- J_Janka override: Hani/Hanni/Johanna/Janka name forms and probable parents ---
people['J_Janka'].update({
    'name': 'Janka (Hani / Johanna) Schonberger née Berger', 'displayName': 'Janka (Hani / Johanna) Schonberger',
    'given': 'Janka (Hani / Johanna)', 'surname': 'Schonberger',
    'altNames': ['Janka Berger', 'Hani Berger', 'Hanni Berger', 'Johanna Berger', 'Hanna Berger', 'Hannah Berger',
                 'Janka née Berger', 'Hani née Berger', 'Hanni née Berger', 'Johanna Hannah Schönberger'],
    'sex': 'F', 'living': False, 'generation': 5, 'line': 'justus', 'confidence': 'medium-high',
    'birth': {'date': '1890', 'display': 'c. 1890', 'place': 'Nagyvárad (Oradea), Romania'},
    'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': 'Nagyvárad (Oradea), Bihor, Romania', 'deathPlace': '',
    'father': 'J_SalamonBerger', 'mother': 'J_ReginaLeitmann',
    'summary': 'Wife of Jenő Schönberger (b. 1891); named Hani Berger (b. c. 1890, daughter of Salamon Berger and Regina Leitmann) in the Oradea civil marriage and birth registers; probably the Janka of Yad Vashem/Yizkor and the Johanna of Madeleine’s 1961 Rio card and Geni tree; murdered in the Shoah (no date or place stated).',
    'story': [
        'Hani (Hanni) Berger was born about 1890 at Nagyvárad (Oradea), daughter of Salamon Berger and Regina Leitmann. On 29 March 1914 she married Jenő Schönberger (b. 18 May 1891) at Oradea; the civil marriage entry no. 141 records her as a varrónő (seamstress), born 1890, living at Rómer u. 5. As Hani she is named as the mother of Magdolna, born 2 September 1916 at Templomtér 13 (entry 431), and of Gabriella, born 18 April 1918 at Szacsvay u. 10 (entry 385), with her age given as 26 and 27.',
        'Other records use different forms of her name. Gabriella’s Yad Vashem Page of Testimony, submitted by her husband Tibor Stern, calls her mother “Janka”; the Oradea Yizkor list has Jenő and Janka née Berger; Madeleine’s 1961 Rio de Janeiro immigration-card index gives “Johanna”; a Geni/MyHeritage family tree calls her Johanna Hannah/Hana. “Janka” is a Hungarian diminutive of Johanna and Hani/Hanni is a short form of the same name, so these probably refer to one woman, but no record directly equates Hani with Janka. A researcher-submitted Page of Testimony (7701924) and the Yizkor list record that Janka was murdered in the Shoah; no date, place or camp is stated.',
        'Whether the civil-record Hani Berger and the Janka of the testimony are the same woman is the central open question. If they are, she is the mother of Madeleine and Fredi as well as Magdolna and Gabriella; if they are not, the civil-record children belong to another marriage of the same Jenő and Madeleine’s own birth record is still missing.'
    ],
    'facts': [
        {'label': 'Maiden name', 'value': 'Berger', 'confidence': 'high'},
        {'label': 'Name forms', 'value': 'Hani/Hanni (Oradea civil registers 1914, 1916, 1918), Janka (Yad Vashem/Yizkor), Johanna/Hannah (1961 Rio card, Geni tree) — probably one woman, not directly proved', 'confidence': 'medium-high'},
        {'label': 'Born', 'value': 'c. 1890 · Nagyvárad (Oradea) — marriage entry 141 reads “szül. 1890”', 'confidence': 'medium-high'},
        {'label': 'Parents', 'value': 'Salamon Berger and Regina Leitmann — named in marriage entry 141 as parents of Berger Hani; through the probable Hani = Janka equation', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Jenő Schönberger · 29 March 1914 · Oradea, entry 141 — civil record names her Hani Berger; equation with Janka/Johanna probable, not proved', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Magdolna (1916), Gabriella (1918) by the civil registers; probably Madeleine and Fredi (Alfred) if Hani = Janka; Klara/Emeric user tree only; Yizkor Imre/Ella unlinked', 'confidence': 'medium-high'},
        {'label': 'Fate', 'value': 'Murdered in the Shoah — Yad Vashem Page of Testimony 7701924 / Yizkor list; no date or place stated', 'confidence': 'high'},
        {'label': 'Central open question', 'value': 'Is Hani/Hanni of the Oradea civil registers the same woman as the Janka of Yad Vashem/Yizkor and Johanna of the 1961 Rio card?', 'confidence': 'open'},
    ],
    'sources': ['X160', 'X161', 'X162', 'X163', 'X164', 'X166', 'X12', 'X13', 'X26', 'X11', 'X132', 'X148', 'X138', 'X139', 'X145', 'X150', 'X151', 'X152', 'X153'],
    'notes': 'Civil marriage entry 141 (X160) names Berger Hani b. 1890, parents Salamon Berger & Regina Leitmann; 1916 Magdolna and 1918 Gabriella entries (X162, X161) name her as mother. Yad Vashem 17492892 calls her Hanni née Berger; Yad Vashem PoT 3916937 and the Yizkor list call her Janka; the 1961 Rio card says Johanna; Geni says Johanna Hannah/Hana. Hani/Hanni, Janka and Johanna are probably forms of the same woman, but no record directly equates them. Her parents are attached through that probable equation. No death date or place stated in the testimony.'
})

# --- J_Gabriella: birth entry 385 image read ---
people['J_Gabriella'].update({
    'birth': {'date': '1918-04-18', 'display': '18 April 1918', 'place': 'Nagyvárad (Oradea), Romania'},
    'birthPlace': 'Nagyvárad (Oradea), Bihor, Romania',
    'story': [
        'Gabriella, a girl, was born on 18 April 1918 at Nagyvárad (Oradea) and registered in the civil birth register (book BH-F-00032-01509-00060, p. 270, entry 385). The record names her father as Schönberger Jenő, a kereskedősegéd (shop assistant), aged 26, and her mother as Berger Hani, aged 27 (the second digit is not fully clear), and gives the family address as Nagyvárad, Szacsvay u. 10. A later Romanian annotation records an ex officio registration on 29 April 1945 citing death act no. 1132 of 2 September 1945 (not itself the date of death).',
        'The mother’s name in the civil record is Hani, not Janka. Gabriella’s Yad Vashem Page of Testimony, submitted by her husband Tibor Stern, calls her mother Janka; Hani/Hanni and Janka are probably forms of the same woman, but the equation is unproved. She lived at 13 Sztaroveszky Street with Tibor Stern.',
        'In 1944 she was forced into the Nagyvárad ghetto and deported. Her husband’s Page of Testimony records that she died in 1945 on a death march. The family documentary says she died in March 1945, two days before liberation.'
    ],
    'facts': [
        {'label': 'Born', 'value': '18 April 1918 · Nagyvárad (Oradea), Szacsvay u. 10 — civil birth entry 385 (book 00060, p. 270)', 'confidence': 'high'},
        {'label': 'Parents in civil record', 'value': 'Schönberger Jenő, kereskedősegéd (shop assistant), age 26, and Berger Hani, age 27 — not “Janka”; Hani = Janka is probable, not proved', 'confidence': 'high'},
        {'label': '1945 annotation', 'value': 'Ex officio registration 29 April 1945 citing death act no. 1132 of 2 September 1945 (not itself the date of death)', 'confidence': 'high'},
        {'label': 'Died', 'value': '1945 · death march (Yad Vashem 3916937; family says March 1945)', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'Tibor Stern', 'confidence': 'high'},
    ],
    'sources': ['X160', 'X161', 'X162', 'X164', 'X166', 'X11', 'X22', 'X26', 'X150', 'X151'],
    'notes': 'Birth entry 385 image read (X161): father Jenő Schönberger b. 1891, mother Hani Berger; address Szacsvay u. 10; 1945 ex officio annotation citing death act no. 1132 of 2 September 1945. The Page of Testimony calls the mother Janka; civil record says Hani — probable same woman, equation unproved. Sister of Madeleine and source of the parental names in the earlier research.'
})

# --- J_Klara and J_Emeric: add pass-2 index context only, no new dates ---
_klara = people['J_Klara']
_klara['story'] = list(_klara.get('story', [])) + [
    'The digitised Oradea birth indexes contain a “Schonberger Klara” born on 6 January 1915 (book BH-F-00032-01509-00058, p. 166), but the entry’s parents have not been read and no link to this Geni-tree Klara is proved. The index rows for Karolina (1912), Pal (1917) and Fridolin (1917) are likewise unassigned; Pal, born 21 January 1917, cannot be Hani Berger’s child four and a half months after Magdolna.'
]
_klara['facts'] = list(_klara.get('facts', [])) + [
    {'label': 'Possible Oradea index row', 'value': '“Schonberger Klara”, birth 6 January 1915, book BH-F-00032-01509-00058 p. 166 — parents unread; possible link to Geni’s Klara, not merged', 'confidence': 'low'}
]
_klara['sources'] = sorted(set(list(_klara.get('sources', [])) + ['X164']))
_klara['notes'] = _klara.get('notes', '') + ' A 1915 Oradea index row for a Klara Schönberger is a possible link only (parents unread).'

_emeric = people['J_Emeric']
_emeric['notes'] = _emeric.get('notes', '') + ' No Emeric/Imre entry appears in the digitised Oradea birth indexes (X164).'
_emeric['sources'] = sorted(set(list(_emeric.get('sources', [])) + ['X164']))

# --- J_Madeleine: add 1916/1920 findings as facts/notes, preserve existing story/facts ---
_mad2_story = list(people['J_Madeleine'].get('story', []))
_mad2_story.append(
    'The Oradea civil registers read in Europe pass 2 complicate her birth date. The only Magdolna born in 1916 in the online registers is the daughter of Jenő Schönberger and Hani Berger, born 2 September 1916 at Templomtér 13 (entry 431) and registered on 3 October 1916, with an indexed death on 26 November 1916 (image unread). No birth entry for a Magdolna or Madeleine on 2 October 1916 has been found, and the 1920 birth register is not digitised. Her own birth record therefore remains missing. If Hani Berger is the Janka of the family testimony and the Johanna of her 1961 Rio card — probable, but not directly proved — her parents were Jenő Schönberger (b. 18 May 1891) and Hani/Janka Berger; if they are different women, the civil-record children belong to another marriage of the same Jenő.'
)
_mad2_facts = list(people['J_Madeleine'].get('facts', []))
_mad2_facts += [
    {'label': 'Birth record (not found)', 'value': 'No birth entry in the online Oradea registers; the only 1916 Magdolna is Jenő & Hani’s daughter b. 2 Sep 1916 with indexed death 26 Nov 1916. Family/Rio-card date is 2 Oct 1916 — conflict kept; own birth entry remains open', 'confidence': 'open'},
    {'label': 'Parents (probable)', 'value': 'Jenő Schönberger b. 18 May 1891 (Sámuel & Johanna Bleier) and Hani/Janka Berger (Salamon & Regina Leitmann) — probable if Hani = Janka; equation unproved', 'confidence': 'medium-high'},
]
people['J_Madeleine'].update({
    'story': _mad2_story,
    'facts': _mad2_facts,
    'sources': sorted(set(list(people['J_Madeleine'].get('sources', [])) + ['X160', 'X161', 'X162', 'X163', 'X164', 'X165', 'X166'])),
    'notes': people['J_Madeleine'].get('notes', '') + ' The online Oradea registers contain only one 1916 Magdolna: b. 2 Sep 1916 (Jenő & Hani), indexed death 26 Nov 1916 (image unread). No 2 Oct 1916 birth entry found; her own birth record remains open. Parents probably Jenő b. 1891 & Hani/Janka (equation unproved).'
})

# --- J_Fredi: 1920 register not digitised; parent probability ---
_fredi_p = people['J_Fredi']
_fredi_story = list(_fredi_p.get('story', []))
_fredi_story[0] = _fredi_story[0].rstrip() + ' The Oradea register that would contain a birth on 31 March 1920 (book BH-F-00032-01509-00062, 1919–1920, Descoperă cid 9919014) is catalogued but has no online scan, and no Alfred/Alfréd/Fredi entry exists in the online index; the page is still unread. The register images of 1914, 1916 and 1918 make it probable that his parents were Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and Hani Berger (probably the Janka/Johanna of the family testimony), but Hani = Janka is not directly proved and no record yet names Fredi as their son.'
_fredi_facts = list(_fredi_p.get('facts', []))
for _f in _fredi_facts:
    if _f.get('label') == 'Born':
        _f['value'] = '31 March 1920 · Oradea (Nagyvárad), Romania — Segerstedt and Rio card index (as Alfred); the 1920 Oradea birth register book BH-F-00032-01509-00062 is catalogued but not digitised and no index entry exists; identity probable'
    if _f.get('label') == 'Parents':
        _f['value'] = 'Probably Jenő Schönberger b. 18 May 1891 (Sámuel Schönberger & Johanna Bleier) and Hani/Janka Berger (Salamon Berger & Regina Leitmann); APESP index says “Eugen Schonberger” and “Hanna Berger”; Hani = Janka probable, not proved'
_fredi_facts.append({'label': 'Birth register status', 'value': 'Book BH-F-00032-01509-00062 (1919.10.10–1920.08.14, cid 9919014) catalogued with 0 online files; index 00098 (1916–1921) also 0 files; no Alfred/Alfréd/Alfredo/Fredi index entry', 'confidence': 'open'})
people['J_Fredi'].update({
    'story': _fredi_story,
    'facts': _fredi_facts,
    'sources': sorted(set(list(_fredi_p.get('sources', [])) + ['X160', 'X161', 'X162', 'X163', 'X164', 'X165', 'X166', 'X167'])),
    'notes': _fredi_p.get('notes', '') + ' Europe pass-2 correction: the Oradea register pages of 1914, 1916 and 1918 name Jenő b. 18 May 1891 (Sámuel & Johanna Bleier) and Hani Berger (Salamon & Regina Leitmann); if Hani = Janka, this Jenő is Fredi’s probable father. Fredi’s 1920 birth entry is in the non-digitised book BH-F-00032-01509-00062; no index entry; 1940–1952 transit check negative. Identity with Alfred remains probable (lead), not proved.'
})

# Update the established spouse link to the 1914 marriage record, flagged probable.
_set_spouse('J_Jeno', 'J_Janka', '29 March 1914', 'Oradea, Bihor, Romania',
            'Oradea civil marriage entry 141 names the bride Hani Berger (probably the Janka/Johanna of testimony and 1961 Rio card); equation unproved',
            'lead')


# ---------------------------------------------------------------------------
# 8. Events for Europe pass-2 correction
# ---------------------------------------------------------------------------
for _e in events:
    if _e['id'] == 'e_jeno_marriage_1914':
        _e.update({
            'year': 1914, 'date': '29 March 1914',
            'title': 'Jenő Schönberger marries Hani Berger at Oradea (entry 141)',
            'body': 'The Oradea civil marriage register, book BH-F-00032-01509-00033, p. 169, entry 141, records the marriage on 29 March 1914 at Nagyvárad of Schönberger Jenő, a kereskedősegéd (shop assistant), born 18 May 1891, son of Schönberger Sámuel and Bleier Johanna, and Berger Hani, a varrónő (seamstress), born 1890, daughter of Berger Salamon and Leitmann Regina. The earlier index-only reading had suggested this might be “our Jenő’s” marriage to Janka Berger; the image shows the groom is the b. 1891 Jenő (Sámuel and Johanna Bleier) and the bride is Hani Berger. Whether Hani is the Janka/Johanna of the Yad Vashem testimony and 1961 Rio card is probable, not proved.',
            'placeId': 'oradea',
            'personIds': ['J_Jeno', 'J_Janka', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann'],
            'sourceIds': ['X160', 'X150', 'X151'], 'line': 'justus',
            'image': 'assets/docs/schonberger_marriage_1914_entry141.jpg', 'confidence': 'high'})
    elif _e['id'] == 'e_gabriella_birth':
        _e.update({
            'year': 1918, 'date': '18 April 1918',
            'title': 'Gabriella Schönberger is born at Oradea (entry 385)',
            'body': 'Oradea civil birth register, book BH-F-00032-01509-00060, p. 270, entry 385 records Gabriella, a girl, born on 18 April 1918 at Nagyvárad. Her father is Schönberger Jenő, a kereskedősegéd (shop assistant), aged 26; her mother is Berger Hani, aged 27 (second digit not fully clear); the address is Nagyvárad, Szacsvay u. 10. A later Romanian annotation records an ex officio registration on 29 April 1945 citing death act no. 1132 of 2 September 1945, not itself the date of death. The mother’s name is Hani, not Janka; the Page of Testimony calls her Janka, probably the same woman, but the equation is unproved.',
            'placeId': 'oradea', 'personIds': ['J_Gabriella', 'J_Jeno', 'J_Janka'],
            'sourceIds': ['X161', 'X160', 'X166', 'X11'], 'line': 'justus',
            'image': 'assets/docs/schonberger_gabriella_1918_entry385.jpg', 'confidence': 'high'})
    elif _e['id'] == 'e_fredi_birth':
        _e.update({
            'body': 'Alfredo (Alfred) Schönberger — probably the brother remembered as Fredi — is born at Oradea (Nagyvárad) on 31 March 1920, according to the Segerstedt genealogy page and the Ancestry Rio de Janeiro immigration-card index (“Alfred Schõnberger”, born 31 March 1920 at “Orada Romania”). The Oradea birth register that would contain a birth on that date (book BH-F-00032-01509-00062, 1919–1920, Descoperă cid 9919014) is catalogued but not digitised, and no index entry for Alfred/Alfréd/Fredi exists. The register pages read in 2026 make it probable that his parents were Jenő Schönberger (b. 18 May 1891, Sámuel Schönberger & Johanna Bleier) and Hani Berger (probably the Janka/Johanna of the family testimony; equation unproved). No single record names Fredi; the identification remains probable, not proved.',
            'sourceIds': ['X137', 'X147', 'X132', 'X165', 'X160', 'X161', 'X166'], 'image': ''})
    elif _e['id'] == 'e_oradea_birth':
        _e.update({
            'title': 'Magda (Madeleine) Schönberger — family date 2 October 1916 at Nagyvárad',
            'body': 'Family memory and the 1961 Rio de Janeiro immigration-card index give Madeleine/Magda’s birth as 2 October 1916 at Nagyvárad, to Jenő Schonberger and Janka (Johanna) née Berger; the 1951 federal record names her “Madeleine or Magda, formerly Madeleine Krausz (nee Magdalena Schonberger).” No birth entry for 2 October 1916 has been found in the online Oradea registers. The only Magdolna born in 1916 in the digitised books is the daughter of Jenő and Hani Berger, born 2 September 1916 (entry 431) with an indexed death on 26 November 1916; the conflict is kept, and Madeleine’s own birth record remains missing.',
            'placeId': 'oradea', 'personIds': ['J_Madeleine', 'J_Jeno', 'J_Janka'],
            'sourceIds': ['X06', 'X09', 'X11', 'X12', 'X160', 'X161', 'X162', 'X163', 'X164', 'X165'],
            'line': 'justus', 'image': 'assets/photos/madeleine_portrait.jpg', 'confidence': 'medium-high'})
    elif _e['id'] == 'e_deportation':
        _e.update({
            'body': 'Madeleine is forced into the Nagyvárad ghetto and deported to Auschwitz with her sister Gabriella; her parents Jenő Schönberger (b. 18 May 1891) and Hani/Janka née Berger are deported in 1944. Yad Vashem item 17492892 records that Jenő, husband of Hanni née Berger, died at Wille on 9 February 1945 of wounds from an air attack on the transport; Janka’s Page of Testimony and the Yizkor list record only that she was murdered in the Shoah.',
            'sourceIds': ['X11', 'X12', 'X13', 'X22', 'X166', 'X160']})

_existing_event_ids = {e['id'] for e in events}
_pass2_events = [
    {'id': 'e_magdolna_birth', 'year': 1916, 'date': '2 September 1916',
     'title': 'Magdolna Schönberger is born at Oradea (entry 431)',
     'body': 'Oradea civil birth register, book BH-F-00032-01509-00059, p. 240, entry 431 records Magdolna, a girl, born on 2 September 1916 at Nagyvárad, Templomtér 13, and registered on 3 October 1916. Her father is Schönberger Jenő, a kereskedősegéd (shop assistant), aged 25; her mother is Berger Hani, aged 26. She is an infant daughter of the same couple as the 1914 marriage and 1918 Gabriella birth, not Madeleine.',
     'placeId': 'oradea', 'personIds': ['J_Magdolna', 'J_Jeno', 'J_Janka'],
     'sourceIds': ['X162', 'X160', 'X161'], 'line': 'justus',
     'image': 'assets/docs/schonberger_magdolna_1916_entry431.jpg', 'confidence': 'high'},
    {'id': 'e_magdolna_death', 'year': 1916, 'date': '26 November 1916',
     'title': 'Magdolna Schönberger death index entry, Oradea — lead only',
     'body': 'An Oradea civil death index row records “Schonberger Magdolna” dying on 26 November 1916 (book BH-F-00032-01509-00072, p. 234, image BH-FD-00032-01509-00072_0236.TIFF). The index gives no parents, age or place and the death image has not been read; the row probably refers to the infant born 2 September 1916, but the identification is unproved.',
     'placeId': 'oradea', 'personIds': ['J_Magdolna'],
     'sourceIds': ['X163', 'X164'], 'line': 'justus', 'image': '', 'confidence': 'lead'},
    {'id': 'e_jeno_death_1945', 'year': 1945, 'date': '9 February 1945',
     'title': 'Jenő Schönberger is said to have died at Wille',
     'body': 'Yad Vashem item 17492892, researcher-submitted testimony, records Jenő Schönberger (Jeno Schonberger), born 18 May 1891 at Nagyvárad to Szamuel and Johanna née Bleier, husband of Hanni née Berger, as deported in 1944 and dying at Wille on 9 February 1945 of wounds from an air attack on the transport. It is testimony, not a civil death record; the location of Wille is not confidently identified and the civil death entry has not been read.',
     'placeId': '', 'personIds': ['J_Jeno'], 'sourceIds': ['X166'],
     'line': 'justus', 'image': '', 'confidence': 'medium-high'},
]
for _e in _pass2_events:
    if _e['id'] not in _existing_event_ids:
        events.append(_e)

# ---------------------------------------------------------------------------
# 9. Oradea place update for the pass-2 readings
# ---------------------------------------------------------------------------
_oradea = {p['id']: p for p in places}['oradea']
_oradea['summary'] = 'The city where Madeleine (Magda) Schönberger was born (family date 2 October 1916), where her siblings Gabriella (18 April 1918) and Magdolna (2 September 1916) were born to Jenő Schönberger and Hani Berger, and where she survived the Holocaust with her daughter Marta. The read civil registers document the 1914 marriage of Jenő (b. 1891) and Hani Berger and name the family at Templomtér 13 and Szacsvay u. 10.'
_oradea['history'] = _oradea.get('history', '') + ' The three Oradea register pages read in the Europe pass-2 follow-up name the same couple: Schönberger Jenő (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) married Berger Hani (b. 1890, daughter of Salamon Berger and Regina Leitmann) on 29 March 1914 (entry 141, book BH-F-00032-01509-00033, p. 169); their daughter Magdolna was born 2 September 1916 at Templomtér 13 (entry 431, book 00059, p. 240) and indexed as dying on 26 November 1916 (image unread); their daughter Gabriella was born 18 April 1918 at Szacsvay u. 10 (entry 385, book 00060, p. 270), with a later 1945 ex officio annotation citing death act no. 1132 of 2 September 1945. Jenő is recorded at Yad Vashem (17492892) as deported in 1944 and dying at Wille on 9 February 1945. The 1914 marriage, 1916 Magdolna birth and 1918 Gabriella birth are not children of a separate Jenő–Janka couple; Hani is probably the Janka/Johanna of the testimony and 1961 Rio card, but the equation is unproved. The 1920 birth register that would contain Alfred/Fredi’s entry (book 00062) is catalogued but not digitised; no 1920 Oradea birth entry appears in the online index.'
_oradea['personIds'] = sorted(set(_oradea.get('personIds', []) + ['J_Magdolna', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann']))
_oradea['eventIds'] = list(dict.fromkeys(_oradea.get('eventIds', []) + ['e_magdolna_birth', 'e_magdolna_death', 'e_jeno_death_1945']))

# ---------------------------------------------------------------------------
# 10. Artifacts: three read register entries from pass-2 crops
# ---------------------------------------------------------------------------
_pass2_artifacts = [
    {'id': 'a_schonberger_marriage_1914_entry141',
     'title': 'Oradea civil marriage register, 1914, entry 141 (book BH-F-00032-01509-00033, p. 169) — Schönberger Jenő and Berger Hani, 29 March 1914',
     'date': '29 March 1914; image read 25 December 2026', 'place': 'Nagyvárad (Oradea), Bihor, Romania',
     'kind': 'record', 'image': 'assets/docs/schonberger_marriage_1914_entry141.jpg',
     'thumb': 'assets/thumbs/schonberger_marriage_1914_entry141.jpg',
     'personIds': ['J_Jeno', 'J_Janka', 'J_Samuel', 'J_JohannaBleier', 'J_SalamonBerger', 'J_ReginaLeitmann'],
     'sourceId': 'X160',
     'transcription': 'Oradea civil marriage register, 1913–1914, book BH-F-00032-01509-00033, register p. 169, entry (Folyó szám) 141. Nagyvárad, 1914. március 29. Groom: Schönberger Jenő, kereskedősegéd (shop assistant), izr., szül. 1891. május 18., lak. Mvárad; szülei: Schönberger Sámuel és Bleier Johanna. Bride: Berger Hani, varrónő (seamstress), izr., szül. 1890 (month/day partly legible), lak. Mvárad, Rómer u. 5; szülei: Berger Salamon és Leitmann Regina. Tanúk részben olvashatók (one appears to be Tóth Lajos).',
     'translation': 'Entry no. 141. Nagyvárad, 29 March 1914. Groom: Jenő Schönberger, shop assistant, Israelite, born 18 May 1891, residing Nagyvárad; parents Sámuel Schönberger and Johanna Bleier. Bride: Hani Berger, seamstress, Israelite, born 1890, residing Nagyvárad, Rómer u. 5; parents Salamon Berger and Regina Leitmann. Witnesses partly legible.',
     'language': 'Hungarian (register); English translation',
     'context': 'Original register image read from Descoperă PDF reg_00033_part04.pdf p. 5 (register p. 169; image BH-FD-00032-01509-00033_0171.TIFF; cota cid 9747032). This is the record that corrects the earlier index-only reading: the 1914 “Schonberger Jeno” marriage is the b. 1891 Jenő (Sámuel Schönberger and Johanna Bleier) marrying Hani Berger (Salamon Berger and Regina Leitmann), not a marriage of a separate Jenő to Janka. Bride’s birth month/day and witness names are partly legible.',
     'credit': 'Descoperă Arhivele Naționale (Romania), Oradea civil marriage register BH-F-00032-01509-00033, p. 169; crop marriage_entry141_crop_p005.png in research/schonberger/evidence_fredi_europe_pass2/.', 'featured': True},
    {'id': 'a_gabriella_birth_1918_entry385',
     'title': 'Oradea civil birth register, 1918, entry 385 (book BH-F-00032-01509-00060, p. 270) — Gabriella, daughter of Schönberger Jenő and Berger Hani, 18 April 1918',
     'date': '18 April 1918 (registered April 1918); image read 25 December 2026', 'place': 'Nagyvárad (Oradea), Szacsvay u. 10',
     'kind': 'record', 'image': 'assets/docs/schonberger_gabriella_1918_entry385.jpg',
     'thumb': 'assets/thumbs/schonberger_gabriella_1918_entry385.jpg',
     'personIds': ['J_Gabriella', 'J_Jeno', 'J_Janka'], 'sourceId': 'X161',
     'transcription': 'Oradea civil birth register, 1916–1918, book BH-F-00032-01509-00060, register p. 270, entry (Folyó szám) 385. Registered 1918 April (day looks 29); born 1918. ápr. 18. Child: Gabriella, leány (girl), izr. Father: Schönberger Jenő, kereskedősegéd (shop assistant), izr., age 26. Mother: Berger Hani, izr., age 27 (second digit has a descender; could be misread; father’s 26 clear). Residence: Nagyvárad, Szacsvay u. 10. Later Romanian annotation: “Înscrisă din oficiu la 29 Aprilie 1945. Actul de moarte No. 1132 din 2 Septembrie 1945 … 13 Decembrie 1945.”',
     'translation': 'Entry 385. Born 18 April 1918, Nagyvárad. Child Gabriella, girl, Israelite. Father Jenő Schönberger, shop assistant, Israelite, age 26. Mother Hani Berger, Israelite, age 27 (digit uncertain). Address Nagyvárad, Szacsvay u. 10. Later annotation: registered ex officio on 29 April 1945, death act no. 1132 of 2 September 1945 (not itself the date of death).',
     'language': 'Hungarian (register) and Romanian (annotation); English translation',
     'context': 'Original register image read from Descoperă PDF reg_00060_part07.pdf p. 17 (register p. 270; image BH-FD-00032-01509-00060_0342.TIFF; cota cid 9919012). The mother’s name reads Hani (Berger), not Janka. The Page of Testimony submitted by Gabriella’s husband Tibor Stern calls her mother Janka; whether Hani and Janka are the same woman is probable, not proved. The 1945 Romanian annotation cites a death act of 2 September 1945, not a date of death.',
     'credit': 'Descoperă Arhivele Naționale (Romania), Oradea civil birth register BH-F-00032-01509-00060, p. 270; crop gabriella_entry385_full_p017.png in research/schonberger/evidence_fredi_europe_pass2/.', 'featured': True},
    {'id': 'a_magdolna_birth_1916_entry431',
     'title': 'Oradea civil birth register, 1916, entry 431 (book BH-F-00032-01509-00059, p. 240) — Magdolna, daughter of Schönberger Jenő and Berger Hani, born 2 September 1916',
     'date': '2 September 1916 (registered 3 October 1916); image read 25 December 2026', 'place': 'Nagyvárad (Oradea), Templomtér 13',
     'kind': 'record', 'image': 'assets/docs/schonberger_magdolna_1916_entry431.jpg',
     'thumb': 'assets/thumbs/schonberger_magdolna_1916_entry431.jpg',
     'personIds': ['J_Magdolna', 'J_Jeno', 'J_Janka'], 'sourceId': 'X162',
     'transcription': 'Oradea civil birth register, 1915–1916, book BH-F-00032-01509-00059, register p. 240, entry (Folyó szám) 431. Registered 1916. okt. 3.; born 1916. szept. 2. Child: Magdolna, leány (girl), izr. Father: Schönberger Jenő, kereskedősegéd (shop assistant), izr., age 25. Mother: Berger Hani, izr., age 26. Residence: Nagyvárad, Templomtér 13.',
     'translation': 'Entry 431. Registered 3 October 1916; born 2 September 1916. Child Magdolna, girl, Israelite. Father Jenő Schönberger, shop assistant, Israelite, age 25. Mother Hani Berger, Israelite, age 26. Address Nagyvárad, Templomtér 13.',
     'language': 'Hungarian (register); English translation',
     'context': 'Original register image read from Descoperă PDF reg_00059_part05.pdf p. 34 (register p. 240; image BH-FD-00032-01509-00059_0309.TIFF; cota cid 9919011). The same couple as the 1914 marriage and 1918 Gabriella birth. The index also has a “Schonberger Magdolna” death on 26 November 1916 (book 00072 p. 234) whose image was not read; if it is this infant she is not Madeleine (family date 2 October 1916).',
     'credit': 'Descoperă Arhivele Naționale (Romania), Oradea civil birth register BH-F-00032-01509-00059, p. 240; crop magdolna_entry431_full_p034.png in research/schonberger/evidence_fredi_europe_pass2/.', 'featured': True},
]
_existing_artifact_ids = {a['id'] for a in artifacts}
for _a in _pass2_artifacts:
    if _a['id'] not in _existing_artifact_ids:
        artifacts.append(_a)

