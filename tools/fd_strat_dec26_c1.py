# -*- coding: utf-8 -*-
"""26 December 2026 strategy pass — integration "C1": Fredi / Schönberger + Justus.

Imported by fd_build.py after fd_browse_dec25_passb.py. Applies the verified
findings from:
  research/schonberger/strat_dec26_fredi_brazil.md (+ findings json)
  research/schonberger/strat_dec26_fredi_europe.md (+ findings json)
  research/justus/strat_dec26_justus.md (+ findings json)

Sources X209–X236 (28 new sources); updates to existing Fredi/Eivor/Jenő,
Justus/Friedenthal/Goitein people, places, events and 11 new artifacts.
Living children of Fredi/Alfred and Eivor are NEVER named here.
"""
from fd_core import people, sources, source_ids
from fd_places_events import places, events
from fd_artifacts import artifacts


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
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


def _set_fact(p, label, value, confidence='medium-high', replace=False):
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


# ===========================================================================
# 1. New sources X209–X236 (28 sources)
# ===========================================================================
c1_sources = [
    {'id': 'X209',
     'shortTitle': 'Arolsen Archives ICEM nominal roll — MS Charles Tellier, Hamburg → Santos, 25 July 1953: Alfred & Eivor Schoenberger (image read)',
     'title': 'Arolsen Archives (ITS) Online Archive, 3.1.3.2 DE II a “Emigrations in 1952/1953” — ICEM PEP movement to Brazil on MS “Charles Tellier” ex Hamburg 25 July 1953: nominal roll entries 3–4, Schoenberger Alfred and Eivor (RefCode 8310760; document 81733007; DescId 22752)',
     'publisher': 'Arolsen Archives — International Center on Nazi Persecution',
     'date': '25 July 1953; image viewed 26 December 2026',
     'url': 'https://collections.arolsen-archives.org/en/archive/3-1-3-2_8310760',
     'type': 'nominal roll (original image read)',
     'reliability': 'original primary record, grade A: ICEM nominal roll image read directly. The typed street name “Ivarholl-stroemsvege 32” is transliterated as written. No record in this source uses the name Fredi or names his parents.',
     'accessed': '2026-12-26',
     'quote': 'Heading: “THE INTERGOVERNMENTAL COMMITTEE FOR EUROPEAN MIGRATION — PEP MOVEMENT TO BRAZIL ON MS ‘CHARLES TELLIER’ — EX HAMBURG/GERMANY ON 25TH JULY 1953 — SOUTH AMERICA NO. 2 — BRAZIL NO. 3 — PEP CASES.” Entry 3: SCHOENBERGER, Alfred — Roum/Swed.-Stockholm, Ivarholl-stroemsvege 32; Hebr; M/HF; M; 31.3.20; 33; Roum/Oradea; Furrier; passport a) 15711 b) —; issued 12.5.52 Stockholm; visa 173 issued 19.5.53 Stockholm; zone SWEDEN. Entry 4: [Schoenberger] Eivor — Swed/Stockholm, Ivarholl-stroemsvege 32; Luth; M/FU; F; 29.10.29; 23; Swed./Stockholm; Housew.; passport a) HK 1284 b) —; issued 8.5.53 Stockholm; visa 174 issued 19.5.53 Stockholm; zone SWEDEN. Under both entries: Port of Destination: Santos; Sponsor: Nikolaus SCHILLER; Destin.: c/o N. Schiller, Rua Barao de Itapetininga 221, Sao Paulo. Evidence: research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_22752/.'},
    {'id': 'X210',
     'shortTitle': 'Arolsen Buchenwald prisoner card — “624 / Bn 52484 SCHÖNBERGER, Jenő” (image read)',
     'title': 'Arolsen Archives, 1.1.5.7 “Cards with numbers from 1” — Buchenwald prisoner card for Schönberger Jenő, prisoner number 52484 (DescId 1108474, ObjId 9681464)',
     'publisher': 'Arolsen Archives — International Center on Nazi Persecution',
     'date': 'Buchenwald 1944–1945; image viewed 26 December 2026',
     'url': 'https://collections.arolsen-archives.org/en/document/9681464',
     'type': 'prisoner card (original image read)',
     'reliability': 'original primary record, grade A: prisoner card image read directly; reads “624 / Bn 52484 SCHÖNBERGER, Jenő”. No birthplace or parents are stated on the card.',
     'accessed': '2026-12-26',
     'quote': '624 / Bn 52484 SCHÖNBERGER, Jenő. Local image: research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_obj_9681464/01_9681464_1.jpg.'},
    {'id': 'X211',
     'shortTitle': 'Arolsen Buchenwald deceased list (“HUNGARIAN”, red 222) — Schönberger Jeno, prisoner 52484, arrived 17.6.44, died 9.2.45 (image read)',
     'title': 'Arolsen Archives, 1.1.5.1 “List Material Buchenwald” — deceased list “HUNGARIAN” (red 222), p. 219: Schönberger Jenő entry (DescId 2606, ObjId 5351028)',
     'publisher': 'Arolsen Archives — International Center on Nazi Persecution',
     'date': 'compiled 1945; image viewed 26 December 2026',
     'url': 'https://collections.arolsen-archives.org/en/document/5351028',
     'type': 'Buchenwald deceased list (original image read)',
     'reliability': 'original primary record, grade A: page image read directly. Entry: “Schönberger Jeno — 52484 — 17.6.44 — Jew.p. — 18.5.91 Nagyvarad” with “(9.2.45 – ?)”; handwritten page number 219.',
     'accessed': '2026-12-26',
     'quote': 'Page headed “HUNGARIAN”, red stamp 222: “Schönberger Jeno | 52484 | 17.6.44 | Jew.p. | 18.5.91 Nagyvarad | (9.2.45 – ?)”. The columns give prisoner number 52484, arrival 17 June 1944, and death 9 February 1945; place of birth Nagyvárad and birth date 18 May 1891. Local image: research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_obj_5351028/01_5351028_1.jpg.'},
    {'id': 'X212',
     'shortTitle': 'ITS certified extract — “Der Schönberger Jenö … laut Totenbuch am 9.2.45 im KL. Buchenwald-Wille verstorben”, prisoner 52484, Tod durch Luftangriff (image read)',
     'title': 'Arolsen Archives, 1.1.5.1 “Register of deceased prisoners in CC Buchenwald, A–Z” — ITS certified extract card for Schönberger Jenő (DescId 228056, ObjId 5354171)',
     'publisher': 'Arolsen Archives — International Center on Nazi Persecution',
     'date': 'post-war certified extract (VVN Berlin); image viewed 26 December 2026',
     'url': 'https://collections.arolsen-archives.org/en/document/5354171',
     'type': 'ITS certified extract (original image read)',
     'reliability': 'original primary record, grade A: certified extract card image read directly; red stamp 250; French certification that the extract is exact from the Buchenwald death register held by VVN Berlin.',
     'accessed': '2026-12-26',
     'quote': '“Der Schönberger Jenö geboren am ? in ? Wohnort U. Jude ist laut Totenbuch am 9.2.45 im KL. Buchenwald-Wille verstorben. Gef. Nr. 52484 (Tod dch. Luftangriff).” Red stamp 250. “Extrait certifié exact du registre des décès du C.C. de Buchenwald dont l’original se trouve VVN de Berlin — Administrateur KLEIN, Chef du Service des Personnes Déplacées, Secrétariat de BERLIN.” Local image: research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_obj_5354171/02_5354171_2.jpg.'},
    {'id': 'X213',
     'shortTitle': 'TJSP Foro de Itu/SP Alvará Judicial 1004177-15.2017.8.26.0286 — sentence 11 September 2017: Alfred Schonberger died 12 July 2013; DJSP 15/09/2017 p. 601 (transcript read)',
     'title': 'TJSP, Foro de Itu/SP — Alvará Judicial (Lei 6858/80 — Levantamento de Valor), process 1004177-15.2017.8.26.0286, sentence by Judge Andrea Leme Luchini, Itu, 11 September 2017; published DJSP 15/09/2017, Judicial – 1ª Instância – Interior – Parte II, p. 601',
     'publisher': 'Tribunal de Justiça do Estado de São Paulo (transcript on JusBrasil; DJSP via JusBrasil Diários)',
     'date': 'sentence 11 September 2017; DJSP 15 September 2017; viewed 26 December 2026',
     'url': 'https://www.jusbrasil.com.br/jurisprudencia/tj-sp/5468079435',
     'type': 'official court sentence (transcript)',
     'reliability': 'official court sentence transcript, grade A−: states “Alfred Schonberger, falecido em 12 de julho de 2013” and names three adult children (names withheld from this archive). The death certificate is recited (case p. 17) but was not viewed; the sentence does not state the place of death or burial.',
     'accessed': '2026-12-26',
     'quote': '“[name withheld] requer a expedição de ALVARÁ JUDICIAL para levantamento de valores residuais de benefícios previdenciários existentes em nome de seu genitor Alfred Schonberger, falecido em 12 de julho de 2013. … o Sr. Alfred Schonberger, era titular dos benefícios previdenciários de aposentadoria por idade (NB 41-079599608-0) e pensão por morte (NB 21-120224861-3) … Em razão de seu falecimento (certidão de óbito pgs. 17), o de cujus deixou três filhos maiores de idade [names withheld].” Itu, 11 September 2017; DJSP 15/09/2017 p. 601. The sentence says nothing about burial and does not give a place of death.'},
    {'id': 'X214',
     'shortTitle': 'TJPA 8ª Vara Cível, Belém — inventory 0017693-56.2001.8.14.0301 (Eivor Schonberger), DJPA 2011–2014: heirs, renunciation, estate to Alfred except apartment 91 Ed. Dina Claire',
     'title': 'Tribunal de Justiça do Estado do Pará, 8ª Vara Cível da Capital, Belém — Ação de Inventário process 0017693-56.2001.8.14.0301, inventariada Eivor Teresia Margareta Schonberger; DJPA 10/06/2011 p. 132, 25/11/2011 p. 131, 14/05/2012 p. 155, 25/09/2012 p. 278, 04/12/2012 p. 202, 28/04/2014 p. 235',
     'publisher': 'Diário de Justiça do Estado do Pará (DJPA) via JusBrasil Diários',
     'date': '2011–2014; viewed 26 December 2026',
     'url': 'https://www.jusbrasil.com.br/diarios/40819685/djpa-25-09-2012-pg-278',
     'type': 'official gazette transcript (court inventory)',
     'reliability': 'official gazette transcripts, grade A−: heirs Alfred Schonberger and the three children (names withheld); children renounced; sentence 8 May 2012 (republished 25 September 2012 correcting the date from 22/10/2011); formal de partilha homologated 28 April 2014. The excerpts read do not print Eivor’s exact date of death; 20 March 2001 remains Segerstedt-only.',
     'accessed': '2026-12-26',
     'quote': '10/06/2011: “Exclua-se do rol dos bens partilháveis o imóvel localizado na rua Haddock Lobo n.º 1.310, apartamento 91 do Ed. ‘Dina Claire’ (São Paulo). A renúncia à herança só é admitida por escritura pública ou termo nos autos (Código Civil, art. 1.806)…” 25/11/2011: hearing set for 06/12/2011 for the inventariante to sign the Termo de Renuncia à Herança. Sentence (republished 25/09/2012): “Trata-se de Ação de Inventário movida pelos herdeiros Alfred Schonberger [and the three children, names withheld] dos bens deixados por Eivor Teresia Margareta Schonberger. Os filhos da falecida renunciaram seus quinhões … dou por concluído o inventário … atribuindo ao herdeiro Alfred Schonberger, a totalidade dos bens do espólio enumerados às fls. 112/113, excluindo-se o apartamento nº 91, localizado no Edifício ‘Dina Claire’, na Rua Haddock Lobo, na cidade de São Paulo…” 04/12/2012: “Expeça-se o formal de partilha…”; 28/04/2014: “homologo o formal de partilha retificado.” The process number was opened in 2001; excerpts in research/schonberger/strat_dec26_fredi_brazil_evidence/KEY_djpa_eivor_inventory_2011-2014.txt.'},
    {'id': 'X215',
     'shortTitle': 'DOSP 23 August 1969, Ineditoriais p. 30 — Artesanato Merk S/A and Largo do Paissandu 72, 24º andar (Alfred Schonberger, “brasileiro”; Eivor, “sueca”, R.E. 1.816.159)',
     'title': 'Diário Oficial do Estado de São Paulo, 23 August 1969, Ineditoriais p. 30 — Artesanato Merk S/A Indústria e Comércio and the Schonbergers at Largo do Paissandu 72, 24º andar, São Paulo',
     'publisher': 'Diário Oficial do Estado de São Paulo (DOSP) via JusBrasil Diários',
     'date': '23 August 1969; viewed 26 December 2026',
     'url': 'https://www.jusbrasil.com.br/diarios/4864891/pg-30-ineditoriais-diario-oficial-do-estado-de-sao-paulo-dosp-de-23-08-1969',
     'type': 'official gazette (OCR)',
     'reliability': 'official gazette OCR, grade B+/A−: 1969 typesetting is partly garbled; the names, address and R.E. number match the clearer 1972 notice (X216).',
     'accessed': '2026-12-26',
     'quote': 'DOSP 23 August 1969, Ineditoriais p. 30: Artesanato Merk S/A Indústria e Comércio, Rua Conselheiro João Alfredo 500, São Paulo; partners named include Nikolaus Schiller, Magda Schiller, Alfred Schonberger and Eivor Terezia Margaretta Schonberger; Alfred Schonberger, “brasileiro, casado, industrial”, and Eivor at Largo do Paissandu 72, 24º andar, São Paulo; Eivor “sueca” with Carteira Modelo 19 / R.E. 1.816.159. Excerpt in research/schonberger/strat_dec26_fredi_brazil_evidence/KEY_dosp_1969_1972_company_and_address.txt.'},
    {'id': 'X216',
     'shortTitle': 'DOSP 6 April 1972, Ineditoriais p. 15 — Artesanato Merk S/A: Alfred Schonberger and Eivor Terezia Margaretta Schonberger at Largo do Paissandu 72, 24º andar; Alfred “brasileiro” (naturalisation lead)',
     'title': 'Diário Oficial do Estado de São Paulo, 6 April 1972, Ineditoriais p. 15 — assembly of Artesanato Merk S/A Indústria e Comércio (formerly Artesanato Merk Ltda), Rua Conselheiro João Alfredo 500, São Paulo; partners and residence of Alfred and Eivor Schonberger',
     'publisher': 'Diário Oficial do Estado de São Paulo (DOSP) via JusBrasil Diários',
     'date': '6 April 1972; viewed 26 December 2026',
     'url': 'https://www.jusbrasil.com.br/diarios/5694693/pg-15-ineditoriais-diario-oficial-do-estado-de-sao-paulo-dosp-de-06-04-1972',
     'type': 'official gazette (OCR)',
     'reliability': 'official gazette OCR, grade B+/A−: names and addresses clear; “brasileiro” for Alfred implies naturalisation between 1953 and 1972, a lead only (no naturalisation record read); Eivor described as “SUECA, com permanência legal no país pela Carteira Modelo 19 nº RG 1.816.159”.',
     'accessed': '2026-12-26',
     'quote': 'DOSP 6 April 1972, Ineditoriais p. 15: assembly of ARTESANATO MERK S/A INDÚSTRIA E COMÉRCIO (formerly Artesanato Merk Ltda), Rua Conselheiro João Alfredo 500, São Paulo; attendees/partners named: José Ruiz Requena, Dirce Fernandes Requena, Nikolaus Schiller (Rua Frei Caneca 1332, apto 42), Magda Schiller (same address), Alfred Schonberger and Eivor Terezia Margaretta Schonberger, Francisco José de Albuquerque Cabral. Residence in 1972: both Alfred and Eivor at Largo do Paissandu, 72, 24º andar, São Paulo. Eivor “SUECA, com permanência legal no país pela Carteira Modelo 19 nº RG 1.816.159”; Alfred described as “BRASILEIRO”. Excerpt in KEY_dosp_1969_1972_company_and_address.txt.'},
    {'id': 'X217',
     'shortTitle': 'DJSP 21 October 2022 p. 840 — Atibaia municipal tax execution 1504224-88.2022.8.26.0048: “Alfred Schonberger - Espolio”',
     'title': 'Diário de Justiça do Estado de São Paulo, 21 October 2022, Judicial – 1ª Instância – Interior – Parte I, p. 840 — Atibaia municipal tax execution 1504224-88.2022.8.26.0048, defendant “Alfred Schonberger - Espolio”',
     'publisher': 'Diário de Justiça do Estado de São Paulo (DJSP) via JusBrasil Diários',
     'date': '21 October 2022; viewed 26 December 2026',
     'url': 'https://www.jusbrasil.com.br/diarios/1209421207/djsp-judicial-1a-instancia-interior-parte-i-21-10-2022-pg-840',
     'type': 'official gazette transcript',
     'reliability': 'official gazette transcript, grade A−. Caption references in later tax/usucapião cases are not evidence of life after 2013: the 2017 TJSP sentence (X213) is explicit. The estate is a party in 2022.',
     'accessed': '2026-12-26',
     'quote': 'DJSP 21/10/2022 p. 840: “PROCESSO: 1504224-88.2022.8.26.0048 — EXECTDO: Alfred Schonberger - Espolio” (Atibaia municipal tax execution). Related items in the report: Atibaia IPTU debtor lists 2011/2012/2013 (Rua Arco Íris 14, Jardim Imperial); 2025 Atibaia usucapião cases 1005705-41.2025.8.26.0048 and 100xxxx-09.2025.8.26.0048 list Alfred Schonberger among registered owners/confrontantes; Juquitiba usucapião 001xxxx-13.2013.8.26.0268 (DJSP 10/11/2015 p. 239; 07/01/2019 p. 405) names him among lot owners; the 1992–2025 ICMS execution against Nalle Nil still lists “Alfred Schonberger” without the Espólio qualifier in copied captions. Excerpts in KEY_djsp_atibaia_espolio_2022_and_related.txt.'},
    {'id': 'X218',
     'shortTitle': 'Receita Federal CNPJ open data — Artesanato Merk S/A Indústria e Comércio, CNPJ 63.060.669/0001-99: opened 03/03/1971, Rua Conselheiro João Alfredo 500, Mooca, São Paulo; baixada 31/12/2008',
     'title': 'Receita Federal CNPJ open data (via Minha Receita / CNPJ.ws) — ARTESANATO MERK S/A INDUSTRIA E COMERCIO, CNPJ 63.060.669/0001-99',
     'publisher': 'Receita Federal do Brasil CNPJ open data (mirrors)',
     'date': 'opened 3 March 1971; closed 31 December 2008; read 26 December 2026',
     'url': 'https://minhareceita.org/63060669000199',
     'type': 'public company-registry record (CNPJ open data)',
     'reliability': 'official open-data record, grade A; partner CPF fields redacted. Partners/directors are taken from the 1969/1972 DOSP notices (X215, X216).',
     'accessed': '2026-12-26',
     'quote': 'ARTESANATO MERK S/A INDUSTRIA E COMERCIO, CNPJ 63.060.669/0001-99, matriz, opened 03/03/1971, Rua Conselheiro João Alfredo 500, Mooca, São Paulo; baixada 31/12/2008. DOSP 1969/1972 notices name Alfred Schonberger and Eivor Schonberger among the partners/directors beside Nikolaus and Magda Schiller. Local evidence: research/schonberger/strat_dec26_fredi_brazil_evidence/cnpj/minhareceita_63060669000199_redacted.json.'},
    {'id': 'X219',
     'shortTitle': 'Receita Federal CNPJ open data — Nalle Nil Manufatura de Brinquedos Ltda, CNPJ 45.233.483/0001-02: opened 28/12/1980, Rua Itanhaém 108, Jardim Montezano, Itapecerica da Serra (SP); baixada 31/12/2008; ICMS execution 0000063-81.1992.8.26.0268',
     'title': 'Receita Federal CNPJ open data (via Minha Receita) — NALLE NIL MANUFATURA DE BRINQUEDOS LTDA, CNPJ 45.233.483/0001-02; São Paulo state ICMS execution 0000063-81.1992.8.26.0268',
     'publisher': 'Receita Federal do Brasil CNPJ open data (mirrors); TJSP execution indexes via JusBrasil',
     'date': 'opened 28 December 1980; closed 31 December 2008; read 26 December 2026',
     'url': 'https://minhareceita.org/45233483000102',
     'type': 'public company-registry record (CNPJ open data) and court index',
     'reliability': 'official open-data record, grade A; the execution’s named family members include Alfred Schonberger and two of his adult children (names withheld from this archive).',
     'accessed': '2026-12-26',
     'quote': 'NALLE NIL MANUFATURA DE BRINQUEDOS LTDA, CNPJ 45.233.483/0001-02, opened 28/12/1980, Rua Itanhaém 108, Jardim Montezano, Itapecerica da Serra (SP), toy manufacturer, baixada 31/12/2008. São Paulo state ICMS execution 0000063-81.1992.8.26.0268 (1992–2025) against Nalle Nil with Alfred Schonberger, two of his adult children [names withheld], Banco do Brasil and others; in 2019 the penhora on imóvel matrícula 12.559 (13º CRI SP) was cancelled and files archived, but the case reappears in 2025 (DJSP 06/08/2019 p. 292; 06/12/2017 p. 351; 14/04/2025 p. 515). Local evidence: cnpj/minhareceita_45233483000102_redacted.json.'},
    {'id': 'X220',
     'shortTitle': 'Camexim Captura Exportação e Importação Ltda, Belém — full CNPJ record (Estrada do Tapanã 339, Icoaraci; partners Alfred Schonberger 1991, Eivor Schonberger 1996, Pedro Ferreira da Cunha 1999; inapta 06/11/2018) and Belém labour execution',
     'title': 'Receita Federal CNPJ open data (Minha Receita, CNPJ.ws, OpenCNPJ) — CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA, CNPJ 63.883.748/0001-08; TRT-8 labour execution 0001713-84.2015.5.08.0018 and TRT-8 0000026-26.1991.5.08.0007',
     'publisher': 'Receita Federal CNPJ open data (mirrors); Tribunal Regional do Trabalho da 8ª Região (Belém) via JusBrasil',
     'date': 'opened 20 November 1991; inapta 6 November 2018; read 26 December 2026',
     'url': 'https://minhareceita.org/63883748000108',
     'type': 'public company-registry record (CNPJ open data) and court records',
     'reliability': 'official open-data record and court indexes/transcripts, grade A. Company status inapta 6 November 2018 is an administrative status, not a death record. Partner CPF fields redacted.',
     'accessed': '2026-12-26',
     'quote': 'CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA, CNPJ 63.883.748/0001-08, matriz, opened 20/11/1991, EPP, capital R$ 0,00, CNAE 0311602 (saltwater crustacean/mollusc fishing) and 0312402 (freshwater), address ESTRADA DO TAPANA, 339, ICOARACI, BELÉM/PA, CEP 66825-010; situação INAPTA 06/11/2018 (omissão de declarações). QSA: ALFRED SCHONBERGER (sócio-administrador, entered 20/11/1991, age band 80+); EIVOR TERESIA MARGARETA SCHONBERGER (entered 26/01/1996, age band 80+); PEDRO FERREIRA DA CUNHA (entered 25/02/1999, age band 71–80). Labour execution TRT-8 ATOrd 0001713-84.2015.5.08.0018 (18ª Vara do Trabalho de Belém, Pedro Ferreira da Cunha v. Camexim and the Schonbergers, “Reconhecimento de Relação de Emprego”; asset searches negative 2024–25; suspended/overstayed). Earlier TRT-8 ATOrd 0000026-26.1991.5.08.0007 (union SIND COND MOT PESCA v. CIAPESC and boat owners including Alfred Schonberger). Evidence: camexim_minhareceita.json, camexim_cnpjws.json, camexim_opencnpj.json.'},
    {'id': 'X221',
     'shortTitle': 'Atibaia, Juquitiba and Belém property records — Rua Arco Íris 14, Jardim Imperial (IPTU 2011–2013; 2022 tax execution); Juquitiba lots (usucapião 2015/2019); Belém IPTU seq. 191911 (TJPA 2009/2024)',
     'title': 'Property records — Atibaia Rua Arco Íris 14, Jardim Imperial (IPTU lists 2011–2013; municipal tax executions); Juquitiba Loteamento Lagoinha usucapião; Belém IPTU property seq. 191911 (TJPA 2ª Vara de Execução Fiscal 000xxxx-41.2009.8.14.0301)',
     'publisher': 'Atibaia municipal IPTU lists (mirrors ptocz/silo.tips); TJSP/DJSP and TJPA/JusBrasil court indexes',
     'date': '2011–2025; viewed 26 December 2026',
     'url': 'https://www.jusbrasil.com.br/jurisprudencia/tj-pa/2694889512',
     'type': 'tax lists (mirror snippets) and court records',
     'reliability': 'grade B for the IPTU mirror snippets (official PDF not read); A− for the court gazette transcripts. Use as residence and property evidence, not as proof of life after 2013.',
     'accessed': '2026-12-26',
     'quote': 'Atibaia (SP), Rua Arco Íris 14, Jardim Imperial, CEP 12950-560: Alfred Schonberger in municipal IPTU debtor lists 2011/2012/2013; municipal tax execution 1591/96 FM Atibaia x Alfred Schonberger extinguished 12/02/2014 (TJSP Itu); 001xxxx-47.1999.8.26.0048 (DJSP 07/11/2016); 1504224-88.2022.8.26.0048 against “Alfred Schonberger - Espolio” (X217); 2025 usucapião 1005705-41.2025.8.26.0048 and 100xxxx-09.2025.8.26.0048 list Alfred Schonberger among registered owners/confrontantes. Juquitiba (SP), Loteamento Lagoinha: usucapião 001xxxx-13.2013.8.26.0268 (DJSP 10/11/2015 p. 239; 07/01/2019 p. 405) lists Alfred Schonberger among lot owners. Belém (PA): IPTU execution against Alfred Schonberger over imóvel sequencial nº 191911 (tax years 2004–2008), TJPA 2ª Vara de Execução Fiscal process 000xxxx-41.2009.8.14.0301, 2024 sentence on CDA nullity; also 0004145-30.2008.8.14.0301 active in 2026; 3rd Registro de Imóveis de Belém a third party in the labour execution.'},
    {'id': 'X222',
     'shortTitle': 'Yad Vashem 12611449 — “Schönberger, Magda”, b. 1918 Oradea, mother Hani née Berger: 1945 Romanian deportation-list entry (evidence note on Madeleine, not proof)',
     'title': 'Yad Vashem, Hall of Names — record 12611449: Schönberger, Magda, born 1918 Oradea, mother Hani née Berger; source “List of Jews who were deported from Romania; list prepared, 1945”',
     'publisher': 'Yad Vashem, Central Database of Shoah Victims’ Names',
     'date': 'list prepared 1945; record viewed 26 December 2026',
     'url': 'https://collections.yadvashem.org/en/names/12611449',
     'type': 'Holocaust deportation list (index entry)',
     'reliability': 'index entry, grade B for the identification as Madeleine; the “1918” birth-year reason stays open. This is a deportation list, not a death list, and it is not proof of identity; no third child is created.',
     'accessed': '2026-12-26',
     'quote': 'Schönberger, Magda, female, DOB 1918, place of birth Oradea, mother’s first name Hani, mother’s maiden name Berger, origin of deportation Oradea, status deported; source “List of Jews who were deported from Romania; list prepared, 1945”; type “List of persecuted persons”. Most economical reading: Madeleine (Magda) Schönberger (b. 2 September 1916), deported from Oradea in 1944 and a survivor, with birth year mis-stated as 1918 (or mixed with sister Gabriella b. 18 April 1918). Arolsen’s “Magda Schönberger b. 30 Aug 1924 Miskolc” and “Magdolna b. 11 Apr 1908” are excluded as other women.'},
    {'id': 'X223',
     'shortTitle': 'MyHeritage / Geni World Family Tree name page snippet — “Alfredo Schönberger, 1920–2013”, spouse Eivor, 3 children, 4 siblings (snippet only)',
     'title': 'MyHeritage “Geni World Family Tree” name page — Alfredo Schönberger, 1920–2013 (search snippets only; page behind Incapsula)',
     'publisher': 'MyHeritage / Geni (search-engine snippets)',
     'date': 'accessed 26 December 2026',
     'url': 'https://www.myheritage.no/names/alfredo_sch%C3%B6nberger',
     'type': 'compiled user tree (search snippet)',
     'reliability': 'grade C compiled/user-tree snippet; corroborated by the TJSP Itu court sentence (X213). No birth or death place stated in the snippet.',
     'accessed': '2026-12-26',
     'quote': 'Search snippets: “Alfredo Schönberger, 1920 – 2013 … giftet seg med Eivor Schönberger. De hadde 3 barn … Død. Alfredo gikk bort den [dag] [måned] 2013, i en alder av 93 … 4 søsken … Geni Verdenstre”. The page itself returned an 849-byte shell and was not loaded. Evidence: KEY_myheritage_geni_2013_snippets.txt.'},
    {'id': 'X224',
     'shortTitle': 'Namesake exclusions — São Paulo Alfredo Schonberger (d. c. 2012; inventory 0077274-20.2012.8.26.0002; widow Rosina) and Alfredo Schoenberger (1918–1993) of Irati, Paraná are not Fredi',
     'title': 'Namesake exclusions — São Paulo “Alfredo Schonberger” (inventory TJSP Santo Amaro 0077274-20.2012.8.26.0002; widow Rosina) and FamilySearch “Alfredo Schoenberger 1918–1993” of Irati, Paraná',
     'publisher': 'Escavador / JusBrasil court-index pages; FamilySearch public tree (snippet)',
     'date': 'viewed 26 December 2026',
     'url': 'https://www.escavador.com/nomes/alfredo-schonberger-0f6fc3ce43',
     'type': 'court index and public tree (exclusion)',
     'reliability': 'grade B index: the São Paulo elder Alfredo Schonberger died c. 2012 and his estate appears in court; a different family, not merged. The Irati man is a third unrelated homonym.',
     'accessed': '2026-12-26',
     'quote': 'São Paulo cluster: “Adriana Schonberger x Alfredo Schonberger”, process 0077274-20.2012.8.26.0002, TJSP Santo Amaro, 2012, inventariado Alfredo Schonberger, last movement 2020; 1022564-91.2016.8.26.0002 (TJSP Santo Amaro, 2016) arrolamento after the death of widow Rosina Schonberger, naming her children (not named here); a São Paulo professional “Alfredo Schonberger Junior” belongs to this same family. FamilySearch Tree: “Alfredo Schoenberger 1918–1993, born Gonçalves Júnior, Irati, Paraná, spouse Maria Angela Heer” — unrelated. Do not attach the 2012 São Paulo inventory to J_Fredi. The 2022 Atibaia “Alfred Schonberger - Espolio” execution (X217) is our Alfred. Evidence: KEY_namesake_exclusion_sao_paulo_alfredo.txt.'},
    {'id': 'X225',
     'shortTitle': 'Ancestry index — 1948 New York arrivals: Magdalena & Marta Justus 31 January 1948 from Rome (NYT715_7540-0729); George Justus 18 June 1948 from Geneva (NYT715_7616-0433); likely air arrivals (index only)',
     'title': 'Ancestry, New York, U.S., Arriving Passenger and Crew Lists (including Castle Garden and Ellis Island), 1820–1957 (collection 7488) — index rows for 1948 Justus arrivals',
     'publisher': 'Ancestry public search index (record pages and images paywalled/login-gated; images not viewed)',
     'date': '31 January 1948; 18 June 1948; index viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/7488/?name=_Justus&arrival=1948&arrival_x=1-0-0',
     'type': 'passenger-arrival index (images not viewed)',
     'reliability': 'index-level: grade A for what the index says, B (probable) for the air-arrival interpretation. Neither manifest image (NYT715_7540-0729, NYT715_7616-0433) was viewed. Both images contain only 5–10 passengers from inland cities (Rome, Geneva, Paris, Madrid, Cairo, Athens, “London Airport”), with no ship name, the format of aircraft manifests. No 1895-born Georges Justus row appears in New York in 1948; the Arolsen Justus Georges b. 1895 Pécs remains an excluded record.',
     'accessed': '2026-12-26',
     'quote': 'Marta Justus (record 3023183772; index birth abt 1938), arrival 31 Jan 1948, departure Rome, Italy, Hungarian, ship blank, image NYT715_7540-0729. Magdalena Justus (record 3023183773; index birth abt 1917), arrival 31 Jan 1948, departure Rome, Italy, Hungarian, ship blank, image NYT715_7540-0729. George Justus (record 3023611098; index birth abt 1914), arrival 18 Jun 1948, departure Geneva, Switzerland, Hungarian, ship blank, image NYT715_7616-0433. Line neighbours on the two images are unrelated fellow travellers. Peter Gabor Justus was born in Manhattan on 6 March 1948 (X226), five weeks after Magdalena and Marta’s indexed arrival and about three months before George’s indexed arrival; both facts are presented, not resolved. Extracts in research/justus/strat_dec26_justus_evidence/ancestry_search/.'},
    {'id': 'X226',
     'shortTitle': 'Ancestry NYC Birth Index — Peter Justus, born 6 March 1948, Manhattan, certificate no. 8621 (record 5493929; index only)',
     'title': 'Ancestry, New York, New York, U.S., Birth Index, 1910–1965 (collection 61457) — Peter Justus, born 6 March 1948, Manhattan, certificate no. 8621',
     'publisher': 'Ancestry public search index (record 5493929; image 47769_b353830-00488 subscription-gated, not viewed)',
     'date': 'born 6 March 1948; index viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/61457/?name=Peter_Justus&birth=1948',
     'type': 'birth index (image not viewed)',
     'reliability': 'index-level, grade B+ / A−: exact name, date, Manhattan place and certificate number; the certificate itself was not viewed. Identity with the family’s Peter is corroborated by the 1950 census (Peter G., age 2, born New York) and the parents’ 1953 petitions naming Peter Gabor Justus (X227).',
     'accessed': '2026-12-26',
     'quote': 'Peter Justus; Birth Date 6 Mar 1948; Birth Place Manhattan; Certificate Number 8621; record 5493929; image 47769_b353830-00488. Only one hit for Peter Justus born 1948 in the index. Extract: ancestry_search/anc_61457_peter_justus_1948.json.'},
    {'id': 'X227',
     'shortTitle': 'Ancestry Washington naturalization petitions — Madeleine Joan Justus and George Robert Justus petitioned 5 November 1953, Seattle; oath 15 February 1954; petitions list Peter Gabor Justus and Martha Eva Justus Krauss/Justus (index only)',
     'title': 'Ancestry, Washington, U.S., Petitions for Naturalization, 1860–1991 (collection 2531) — Madeleine Joan Justus and George Robert Justus, petitions 5 November 1953 and oaths 15 February 1954, Seattle',
     'publisher': 'Ancestry public search index (images 31886_1421012669_0083-01203 to -01206 not viewed)',
     'date': 'petition 5 November 1953; oath 15 February 1954; index viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/2531/?name=_Justus&birth=1916',
     'type': 'naturalization petition and oath index (images not viewed)',
     'reliability': 'index-level, grade A− for dates and names; images 01203–01206 not viewed. Children’s entries confirm names used in 1953. A separate “Marta Justus Hancock” petition 11 March 1960 / oath 18 April 1960, Seattle (records 296140/549872, images 31886_520306998_0060-00775/00776) is grade B+ and probably a namesake; it is NOT merged into J_Marta and remains an unresolved open question.',
     'accessed': '2026-12-26',
     'quote': 'Madeleine Joan Justus — petition 5 Nov 1953, Seattle, record 301667, image 31886_1421012669_0083-01203; oath 15 Feb 1954, record 468449, image …-01204; children indexed on her petition: Martha Eva Justus Krauss (record 468447), Peter Gabor Justus (record 468448). George Robert Justus — petition 5 Nov 1953, Seattle, record 301670, image …-01205; oath 15 Feb 1954, record 468452, image …-01206; children indexed on his petition: Martha Eva Justus (record 468450), Peter Gabor Justus (record 468451). George Robert Justus naturalization certificate number 7165452 (FamilySearch index X174) is corroborated. Marta Justus Hancock — petition 11 Mar 1960, Seattle, record 296140, image 31886_520306998_0060-00775; oath 18 Apr 1960, record 549872, image …-00776 — unlinked, probably a namesake, not merged.'},
    {'id': 'X228',
     'shortTitle': 'Bonney-Watson obituary — Marta Justus Foldi (5 July 1937 – 1 December 2009): full text retrieved; cemetery Washington Memorial Park, SeaTac',
     'title': 'Bonney Watson Funeral Home obituary — Marta Justus Foldi, July 5, 1937 – December 1, 2009 (full text); Ancestry U.S. Cemetery and Funeral Home Collection (collection 2190) record 17138054 agrees',
     'publisher': 'Bonney Watson Funeral Home (bonneywatson.com/obituary/marta-justus-foldi/); Ancestry index',
     'date': 'retrieved 26 December 2026',
     'url': 'https://bonneywatson.com/obituary/marta-justus-foldi/',
     'type': 'obituary (full text)',
     'reliability': 'grade A for the obituary text; near-contemporary family obituary. Ancestry collection 2190 record 17138054: Marta Justus, b. 5 July 1937, d. 1 December 2009, publication SeaTac, Washington, relatives Madeleine, Gregory. The obituary names her parents as Madeleine and George Justus; it does not name her biological father.',
     'accessed': '2026-12-26',
     'quote': 'Marta Justus Foldi, July 5, 1937 – December 1, 2009; born Oradea, Romania; emigrated to the United States in 1948 with her parents Madeleine and George Justus; moved from New York City to Seattle in 1949; lived and worked in Seattle, New York, Chicago, Cleveland and Atlanta; Director of Community Relations, Spring Valley Montessori School, Federal Way; died 1 December 2009 of complications of stroke and ovarian cancer; survived by her mother Madeleine, brothers Peter and Robert, sons Gregory and Christopher, and five grandchildren; memorial Saturday 5 December 2009 at Wayside United Church of Christ, Federal Way; cemetery Washington Memorial Park, SeaTac (Bonney-Watson SeaTac). Extract: ancestry_search/anc_2190_marta_justus_1937.json.'},
    {'id': 'X229',
     'shortTitle': 'Ancestry New York State passenger lists (collection 1277) — Janos, Lidia, Julianne and Roberto Luiz Justus (b. 30 April 1955) arrive together at New York 23 December 1958, 3 January 1961 and 2 September 1961 (index only)',
     'title': 'Ancestry, New York State, Passenger and Crew Lists, 1917–1967 (collection 1277; includes aircraft passenger manifests) — Janos, Lidia, Julianne and Roberto Luiz Justus, New York arrivals 1958–1961',
     'publisher': 'Ancestry public search index (images not viewed)',
     'date': '23 December 1958; 3 January 1961; 2 September 1961; index viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/1277/?name=Janos_Justus',
     'type': 'passenger-arrival index (images not viewed)',
     'reliability': 'index only; images not viewed. Indexed birth dates match the 1946 Budapest register and FamilySearch tree for Janos (1 March 1920), Lidia (17 May 1920) and Julianne (6 November 1943), and give Roberto Luiz Justus, b. 30 April 1955. Date variants on some rows (Janos “3 Jan 1920”; Lidia “5 Jul 1920”; Julianne “11 Jun 1943”) are index errors. Strengthens Janos → Roberto to probable-strong (B); still no record read names Janos’s parents.',
     'accessed': '2026-12-26',
     'quote': '23 Dec 1958: Julianna Justus (6 Nov 1943), Lidia Justus (17 May 1920), Janos Justus (1 Mar 1920) — images 42804_336118-03901, -03902, -03918. 3 Jan 1961: Roberto L Justus (30 Apr 1955), Lidia Jostus (17 May 1920), Janos Justus (1 Mar 1920), Julianne Justus (6 Nov 1943) — images 42804_335952-00816, -00818, -00819, -00820. 2 Sep 1961: Julianne Justus (11 Jun 1943 on index), Janus Justus (3 Jan 1920 on index), Lidia Justus (5 Jul 1920 on index), Roberto Luiz Justus (30 Apr 1955) — images 42804_336544-07593, -07594, -07595, -07597. Janos also appears alone on other dates 1960–62. Summary file: ancestry_search/ny_brazil_family_arrivals_1277_summary.json.'},
    {'id': 'X230',
     'shortTitle': 'Arolsen IRO/Paris nominal list — S/S “Florida”, Marseille, 3 April 1949, to Brazil: Janos, Lidia and Julianna Justus (image read)',
     'title': 'Arolsen Archives, 3.1.3.2 “Period 1946–1952 (chiefly IRO support)”, DescId 24576, ObjId 81724559 — nominal list of refugees embarking on S/S “Florida” at Marseille, 3 April 1949, for Brazil: Justus Janos, Lidia and Julianna',
     'publisher': 'Arolsen Archives — International Center on Nazi Persecution',
     'date': 'list dated Paris 1 April 1949; embarkation 3 April 1949; image viewed 26 December 2026',
     'url': 'https://collections.arolsen-archives.org/en/document/81724559',
     'type': 'nominal roll with embarkation certification (original image read)',
     'reliability': 'original primary record, grade A: nominal list image read directly, with embarkation stamp certifying the passengers embarked on “FLORIDA” on 3 April 1949.',
     'accessed': '2026-12-26',
     'quote': 'Header: “LISTE NOMINATIVE DES REFUGIES DEVANT EMBARQUER SUR LE S/S ‘FLORIDA’ — DEPART DE MARSEILLE — PREVU POUR LE 3.4.1949 — A DESTINATION DU BRESIL — DELEGATION DE PARIS (JOINT)”, Paris 1 April 1949. Rows 11–13: JUSTUS Janos — hongroise — M — 1.3.20 — visa 742; JUSTUS Lidia — hongroise — F — 17.5.20 — visa 743; JUSTUS Julianna — hongroise — enfant — F — 6.11.43. Stamp: “Nous certifions que les passagers ci-dessus se sont embarqués sur ‘FLORIDA’ 3 AVRIL 1949.” Local images: research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_obj_81724559/01_81724559_1.jpg and 02_81724559_2.jpg.'},
    {'id': 'X231',
     'shortTitle': 'FamilySearch — Gábor Bánó 1942 WWII Fourth Registration (“Old Man’s Draft”) card, 540 Park Ave, NYC; b. 22 Aug 1887 Bátaszék; wife Alice Bano (original image viewed)',
     'title': 'FamilySearch public ancestor profile L1LG-B9M (“Gabor Friedenthal Bano”), attached source image i/0 — “United States World War II Draft Registration Cards, 1942”, ark XRP6-X6F: Gabor Bano registration card',
     'publisher': 'FamilySearch public ancestor profile service (ancestors.familysearch.org)',
     'date': '1942; image viewed 26 December 2026',
     'url': 'https://ancestors.familysearch.org/en/L1LG-B9M/gabor-friedenthal-bano-1888-1964',
     'type': 'draft registration card (original image viewed)',
     'reliability': 'original image viewed, grade A for the card. Identity with Gabor Bano Friedenthal (CDEC b. 22 August 1888) is probable: same name, Bátaszék birth, wife Alice, New York address; the card gives 1887, CDEC/tree give 1888 — conflict kept.',
     'accessed': '2026-12-26',
     'quote': 'Registration Card (Men born on or after April 28, 1877 and on or before February 16, 1897); Serial Number U 2023; Name: Gabor Bano; Residence: 540 Park Ave, N.Y., N.Y.; Mailing address same; Telephone Regent 7-1976; Age 54; Date of birth August 22–1887; Place of birth Bátaszék, Hungary; Person who will always know your address: Alice Bano, 540 Park Ave, N.Y.; Employer: “Retired (Lumber industry)”; signed Gabor Bano. Local image: research/justus/strat_dec26_justus_evidence/fs_sources/L1LG-B9M_i0_gabor_bano_wwii_draft_1942.jpg.'},
    {'id': 'X232',
     'shortTitle': 'FamilySearch — 1905 New York State Census, Manhattan, AD 30, ED 1: Samuel Freidenthal (39, Germany, 22 years in US, bookbinder), wife Sofia, children Sydney, Catharine, Ruth (original image viewed)',
     'title': 'FamilySearch public ancestor profile G7LC-LYN (Samuel/Samu Friedenthal), attached source image i/0 — “New York State Census, 1905”, ark SPN9-XVV: Manhattan, Assembly District 30, E.D. 1, Block A, pp. 10–11',
     'publisher': 'FamilySearch public ancestor profile service (ancestors.familysearch.org)',
     'date': '1 June 1905; image viewed 26 December 2026',
     'url': 'https://ancestors.familysearch.org/en/G7LC-LYN/samuel-friedenthal-1866',
     'type': 'state census schedule (original image viewed)',
     'reliability': 'original image viewed, grade A for the page (handwriting partly faint; surname indexed “Freidenthal”). Samuel is described in the FamilySearch tree as son of Rafael Friedenthal and Katalin Braun — tree link only; no record read names him as Rafael’s son, and he is not added as a person in this archive.',
     'accessed': '2026-12-26',
     'quote': '1905 New York State Census, Manhattan, Assembly District 30, E.D. 1, Block A, pp. 10–11: Freidenthal, Samuel — head, W, M, 39, Germany, 22 years in US, alien, bookbinder; Sofia — wife, 29, Hungary, 8 years US; Sydney — son, 8, US; Catharine — daughter, 5, US; Ruth — daughter, 9/12, US. Local image: research/justus/strat_dec26_justus_evidence/fs_sources/G7LC-LYN_i0_Samuel_Freidenthal_New_York_State_Census_1905_.jpg.'},
    {'id': 'X233',
     'shortTitle': 'FamilySearch — Lucas County, Ohio marriage record 1922: Sidney Friedenthal (b. New York, father Samuel Friedenthal, mother Sophia Katz) and Hylda Michael (original image viewed)',
     'title': 'FamilySearch public ancestor profile G7LC-LYN attached source image i/2 — “Ohio, County Marriages, 1789–2016”, ark 2Q4M-8TD: Lucas County, Ohio, register pp. 64–65, application no. 14980, Sidney Friedenthal and Hylda Michael, 1922',
     'publisher': 'FamilySearch public ancestor profile service (ancestors.familysearch.org)',
     'date': 'application 18 February 1922; married 23 July 1922, Lucas County, Ohio; image viewed 26 December 2026',
     'url': 'https://ancestors.familysearch.org/en/G7LC-LYN/samuel-friedenthal-1866',
     'type': 'marriage license and certificate (original image viewed)',
     'reliability': 'original image viewed, grade A for the register entry (some small given-name letters uncertain); names Sidney’s parents as Samuel Friedenthal and Sophia Katz.',
     'accessed': '2026-12-26',
     'quote': 'Marriage Record, Lucas County, Ohio, register pp. 64–65, application no. 14980: Sidney Friedenthal, age 24 on 18 Feb 1922, residence New York, birthplace New York, occupation salesman, father Samuel Friedenthal, mother Sophia Katz; Hylda Michael, age 21, birthplace Toledo, Ohio, father [J?] Michael, mother Anna Schwartz; married 23 July 1922. Local image: research/justus/strat_dec26_justus_evidence/fs_sources/G7LC-LYN_i2_Samuel_Freidenthal_in_entry_for_Sidney_Friedenthal_and_Hylda.jpg.'},
    {'id': 'X234',
     'shortTitle': 'Kecskemét 1902 marriage entry no. 344 re-read on a higher-resolution image — Ignác Friedenthal’s late mother is Braun Katalin',
     'title': 'FamilySearch public ancestor profiles 9WYH-M14 (Braun Katalin) and L1LG-VHY (Rafael Friedenthal), attached register images (Hungary Civil Registration, 1895–1980) — Kecskemét marriage register 1902, entry no. 344, re-read on a higher-resolution copy',
     'publisher': 'FamilySearch public ancestor profile service (ancestors.familysearch.org)',
     'date': 'entry 4 November 1902; re-read 26 December 2026',
     'url': 'https://ancestors.familysearch.org/en/9WYH-M14/braun-katalin-1834',
     'type': 'civil marriage register (original image re-read)',
     'reliability': 'primary register image re-read on a higher-resolution copy; medium-high on the cursive alone, high given the FamilySearch index/profile (Braun Katalin) and family naming. Corrects an earlier tentative reading of the 1902 entry.',
     'accessed': '2026-12-26',
     'quote': 'Heading: “Kelt Kecskeméten 1902 … november hó 4. napján”, entry “344. szám”. Groom Friedenthal Ignácz; father Friedenthal Rafael (Mucsi); mother “néhai Friedenthal Rafaelné született Braun Katalin” — the late wife of Rafael Friedenthal, née Katalin Braun. Crops: research/justus/strat_dec26_justus_evidence/crop_9WYH_i1_entry_number_zoom.jpg, crop_9WYH_i1_parents_zoom2.jpg, crop_9WYH_i1_braun_name_2x.jpg.'},
    {'id': 'X235',
     'shortTitle': 'Eperjes (Prešov) Jewish marriage register, 19 April 1852 — Goitein Jónás (son of Goitein Salamon) marries Austerlitz Teréz (unlinked Goitein-family lead)',
     'title': 'FamilySearch public ancestor profile GSS5-GL8, attached image i/0 — “Libros de la Iglesia y sinagoga de Eslovaquia, 1592–1935”: Eperjes marriage register “Házasulási anyakönyv”, p. 125, entry 2, 19 April 1852',
     'publisher': 'FamilySearch public ancestor profile service (ancestors.familysearch.org)',
     'date': '19 April 1852; image viewed 26 December 2026',
     'url': 'https://ancestors.familysearch.org/en/GSS5-GL8/salamon-goitein-1826',
     'type': 'Jewish marriage register (original image viewed)',
     'reliability': 'original image viewed, grade A for what the register says; grade C/unlinked as to Verona Goitein’s family. The groom b. c. 1822 is a generation older than the tree’s Salamon b. 1826, and the father’s name is Salamon; no link to Verona is established, and no person is added.',
     'accessed': '2026-12-26',
     'quote': 'Register “Házasulási anyakönyv”, p. 125, volume starting 1852, entry 2, 19 April 1852, Eperjes: groom Goitein Jónás, merchant (kereskedő), age 30, single; groom’s father Goitein Salamon; bride Austerlitz Teréz, of Eperjes; bride’s parents Dr. Austerlitz Mayer and Fischmann Cecilia. Crops: crop_goitein1852_row2_left.jpg, crop_goitein1852_row2_right.jpg.'},
    {'id': 'X236',
     'shortTitle': 'Ancestry index — Ladislau Krausz, b. abt 1906, arrived New York 11 February 1948 on SS Vulcania (departure “Haifa Naples”); unresolved homonym, not merged',
     'title': 'Ancestry, New York, U.S., Arriving Passenger and Crew Lists (collection 7488), record 3023215639 — Ladislau Krausz, b. abt 1906, arrival 11 February 1948, ship “Vulcania”, image NYT715_7545-0828',
     'publisher': 'Ancestry public search index (image not viewed)',
     'date': 'arrival 11 February 1948; index viewed 26 December 2026',
     'url': 'https://www.ancestry.com/search/collections/7488/?name=Ladislau_Krausz&arrival=1948',
     'type': 'passenger-arrival index (image not viewed)',
     'reliability': 'index only; unresolved homonym (grade C). Name and approximate age fit Madeleine’s first husband, but an April 1948 Új Kelet trade list places “Krausz László nőiszabó” (women’s tailor) in Nagyvárad/Oradea, so the 1948 Vulcania passenger may be another man. Not merged into J_LadislauKrausz; manifest image unviewed.',
     'accessed': '2026-12-26',
     'quote': 'Ladislau Krausz, record 3023215639, birth year abt 1906, arrival 11 Feb 1948, departure port “Haifa Naples”, ethnicity White, ship “Vulcania”, image NYT715_7545-0828. Also noted in the same search (unlinked): Romeo David Krausz b. abt 1910, wife Elena Krausz Ginsberg b. 1912 and children, arrived 29 May 1948 on Saturnia from Naples; Leopold Friedenthal b. abt 1869 arrived 3 May 1948 on Uruguay from Rio de Janeiro. Extract: ancestry_search/anc_7488_krausz_1948.json.'},
]
for s in c1_sources:
    sources.append(s)
    source_ids.add(s['id'])

# --- update existing sources whose text is superseded or extended ---
_upd_source('X113',
    title='Kecskemét civil marriage register 1902, entry no. 344: Friedenthal Ignác and Berger Matilda, 4 November 1902 — entry re-read on a higher-resolution copy',
    reliability='primary; original register image re-read 26 December 2026 on a higher-resolution copy; mother’s given name Katalin Braun (medium-high on the cursive alone, high with the FamilySearch index/profile and family naming); identification of the father with Friderika’s father probable',
    quote='Kecskemét, 4 November 1902, no. 344. Groom: Friedenthal Ignác, szatócs (grocer), izr., b. Bátaszék, Tolna megye, 25 July 1875; father Friedenthal Rafael, szatócs, Mucsi, Tolna megye; mother “néhai Friedenthal Rafaelné született Braun Katalin” (the late wife of Rafael Friedenthal, née Katalin Braun; re-read on a higher-resolution copy, correcting an earlier tentative reading). Bride: Berger Matilda, izr., b. 9 October 1880, Bánfalva (?), Békés megye; father Berger Sámuel, day-labourer; mother’s name not fully read. Re-read evidence: X234.')
_upd_source('X132',
    shortTitle='APESP Delegacia index — Alfred Schonberger (id 3273460), parents Eugen Schonberger & Hanna Berger, R.E. 1953 — corroborated by the 1953 ICEM roll',
    quote='Alfred Schonberger (id 3273460), married, Romanian, father Eugen Schonberger, mother Hanna Berger, certificate 1809431, registration 406252, page 163, R.E. issued 1953 (the card-issue year, not an arrival year; card image not viewed). APESP’s result page labels the 1953 value “Emissão R.E.” (card-issue year, not an arrival year). The 25 July 1953 ICEM nominal roll (X209) independently gives Alfred Schoenberger, b. 31 March 1920 Oradea, furrier, Romanian citizen, last resident Stockholm, Brazilian visa 173 issued Stockholm 19 May 1953, sailing for Santos.')
_upd_source('X137',
    shortTitle='Segerstedt genealogy — Alfredo Schönberger / Eivor Nilsson cluster (created Aug 2005) — corroborated by the 1953 ICEM roll, the Belém inventory and the TJSP sentence',
    reliability='user-contributed genealogy page (secondary); now corroborated for Alfred’s birth date/place by the ICEM roll (X209), for the three children by the Belém inventory (X214) and the TJSP Itu sentence (X213), and for Alfred’s death year (2013) by X213; Eivor’s exact death date 20 March 2001 remains Segerstedt-only')
_upd_source('X147',
    quote='Ancestry’s index to “Rio de Janeiro, Brazil, Immigration Cards, 1900–1965” lists “Alfred Schõnberger”, born 31 Mar 1920 at “Orada Romania”, arrival 1953; card image not viewed. The arrival is now documented by the ICEM nominal roll (X209): Alfred Schoenberger and his wife Eivor sailed from Hamburg on MS “Charles Tellier” on 25 July 1953 for Santos.')
_upd_source('X156',
    shortTitle='CNPJ Receita Federal data (mirrors) — Camexim Captura Exportação e Importação Ltda, Belém (PA), partners Alfred Schonberger (1991) & Eivor Teresia Margareta Schonberger (1996); inapta 2018 — full record at X220')
_upd_source('X159',
    shortTitle='Brazil pass-2 negatives (25 December 2026) — partly superseded on 26 December 2026: Alfred’s death 12 July 2013 found (X213), Eivor’s Belém inventory found (X214); burial still open',
    reliability='negative-search record from the 25 December 2026 pass, kept as history; superseded in part by X213 (death 12 July 2013), X214 (Belém inventory), X217/X220/X221 (estate and property records). Burial place, the death certificate itself and a civil death record for Eivor have still not been found or read.')
_upd_source('X166',
    shortTitle='Yad Vashem 17492892 — Jenő (Jeno) Schönberger, b. 18 May 1891, parents Szamuel & Johanna Bleier, wife Hanni née Berger, deported 1944, died at Wille 9 February 1945 — corroborated by Buchenwald originals X210–X212',
    quote='Yad Vashem item 17492892 (Page of Testimony, submitter Jürgen Kutscheidt; Jenő Schönberger born 18 May 1891 at Nagyvárad, parents Szamuel and Johanna Bleier; wife Hanni née Berger; displayed death place “Wille” and date 09/02/1945, deported 1944; later also lists the ITS card file as a source; testimony describes wounds from an air attack on the transport). Madeleine’s birth entry 931 names him as her father. Corroborated by the original Buchenwald records (X210–X212): prisoner 52484, arrived 17 June 1944, died 9 February 1945 at KL Buchenwald-Wille in an air raid (Tod durch Luftangriff).')
_upd_source('X167',
    shortTitle='Europe pass-2 pre-Brazil transit check (25 December 2026) — now partly resolved by the ICEM roll: Stockholm residence by May 1952; how he reached Sweden remains open',
    reliability='negative search from 25 December 2026, kept as history. The 26 December 2026 Europe pass found the ICEM nominal roll (X209): Alfred was resident in Stockholm when his Romanian passport was issued there on 12 May 1952; when and how he reached Sweden (1945–1952) is still open.')
_upd_source('X174',
    shortTitle='FamilySearch naturalization index — George Robert Justus, naturalized 15 February 1954, Seattle, King County, Washington; certificate number 7165452 — petition 5 November 1953 confirmed by X227',
    quote='George Robert Justus; Naturalization: 15 Feb 1954, Seattle, King, Washington; Birth: 14 Aug 1913; Certificate Number: 7165452. The page shows “Image Unavailable” (sign-in required). The Ancestry Washington petitions index (X227) adds the petition date 5 November 1953 (record 301670, image 31886_1421012669_0083-01205), the oath 15 February 1954 (record 468452, image …-01206) and the children named on the petition: Martha Eva Justus and Peter Gabor Justus.')
_upd_source('X110',
    quote='Tree relationships: Rafael Friedenthal (1836–1913) and Verona Goitein (b. 5 Feb 1846–1920; or b. c. 1840) parents of Frederika Friedenthal and (per tree) Herman Ermanno, Helen, Helena and Gabor Friedenthal Bano (b. 22 Aug 1888; arrived New York 25 Sep 1956 as “Bano Gabor”). Profile G7LC-LYN adds Samuel Friedenthal (b. 1866) as a son of Rafael and Katalin Braun, married to Sophia and father of Sidney (1905 census and 1922 Ohio marriage viewed, X232–X233) — tree link only, not added as a person. Verona listed as a child of Herman Goitein and Sarolta Teller; Benedek Goitein (22 Aug 1843–6 Aug 1921), watchmaker, listed as their son and Verona’s brother. Adolf Rubin (1834–1880) married Verona Goitein 31 Mar 1868 Hőgyész; daughter Adolfine Rubin (1871–1927). Rafael and Verona married 23 May 1880 Hőgyész (tree only; register not seen).')
_upd_source('X182',
    reliability='compiled archival person records; names and family relationships corroborated by OFB and passenger list; CDEC’s dates for Raphael (1835–1924) are wrong against the proved 1913 death; Gabor Bano’s birth year 1888 conflicts with his 1942 draft card (b. 22 Aug 1887, X231) — conflict kept')
_upd_source('X116',
    quote='Line 11: “BANO Gabor”, 540 Park Avenue, New York 21, N.Y., U.S. passport 523991, place of birth Hungary. Line 12: “BANO Gruner A.”, address as above, passport 523339, born Hungary. Queen Elizabeth from Southampton, 20 September 1956, arriving New York 25 September 1956. The 1942 Old Man’s Draft card (X231) names Gabor Bano at the same address with wife Alice Bano.')

# ===========================================================================
# 2. People — Fredi / Eivor / Jenő
# ===========================================================================
f = _P('J_Fredi')
f['confidence'] = 'medium-high'   # -> documented / medium-high after fd_build conf_key; identity text stays probable-high
f['death'] = {'date': '2013-07-12', 'display': '12 July 2013', 'place': ''}
f['deathPlace'] = ''
f['summary'] = ('Madeleine’s brother, remembered in the family as Fredi in Brazil; documented with high probability as Alfredo (Alfred) '
                'Schönberger / Alfred Schoenberger, born 31 March 1920 at Oradea, furrier, Romanian citizen living in Stockholm when he '
                'sailed with his wife Eivor on the MS Charles Tellier from Hamburg for Santos on 25 July 1953; lived in Belém and São Paulo, '
                'partner in Artesanato Merk S/A and Camexim; died 12 July 2013 (TJSP Itu alvará sentence reciting the death certificate); '
                'place of death and burial not stated; father of three children (details withheld). Identity is probable-high, not proved by '
                'one record naming Fredi or naming Jenő as his father.')
f['story'] = [
    'Family memory calls Madeleine’s brother “Fredi” and places him in Brazil; the family also remembered that he was known as Alfredo. '
    'The strongest records converge on one man: the Arolsen Archives ICEM nominal roll (original document, RefCode 8310760, doc 81733007) '
    'lists “SCHOENBERGER, Alfred”, born 31 March 1920 at Oradea, a furrier, Romanian citizen, last resident in Stockholm, and his wife '
    '“Eivor”, born 29 October 1929 at Stockholm, Lutheran, both at the Stockholm address typed “Ivarholl-stroemsvege 32”. The heading reads '
    '“PEP MOVEMENT TO BRAZIL ON MS ‘CHARLES TELLIER’ — EX HAMBURG/GERMANY ON 25TH JULY 1953”; Alfred’s Romanian passport 15711 was issued at '
    'Stockholm on 12 May 1952 and his Brazilian visa 173 on 19 May 1953; Eivor’s Swedish passport HK 1284 was issued on 8 May 1953 with visa '
    '174. Destination Santos; sponsor Nikolaus Schiller, c/o N. Schiller, Rua Barão de Itapetininga 221, São Paulo. This primary record '
    'unifies the Rio de Janeiro immigration-card index entry (Alfred Schönberger, born 31 March 1920 at “Orada Romania”, arrival 1953), the '
    'São Paulo Delegacia de Estrangeiros index (Alfred Schonberger, parents Eugen Schonberger and Hanna Berger, R.E. issued 1953) and the '
    'family’s Fredi in Brazil. No single record yet uses the name “Fredi” or names Jenő and Janka as his parents directly: his 1920 Oradea '
    'civil birth entry (book BH-F-00032-01509-00062) and the Oradea Jewish community birth registers are still not digitised, so the son link '
    'rests on the convergence of date, place, parents’ names in the APESP index, the family memory and the Oradea registers of 1914, 1916 and '
    '1918 that name his probable parents Jenő Schönberger (b. 18 May 1891, son of Sámuel Schönberger and Johanna Bleier) and Hani/Jani/Janka '
    'Berger (b. 4 April 1890, daughter of Salamon Berger and Regina Leitmann), married at Oradea on 29 March 1914. The identification is '
    'strong but remains probable-high, not proved; the record most likely to close it is his 12 July 2013 death certificate, cited in the Itu '
    'court case and not yet viewed.',
    'In Brazil the couple settled into São Paulo business and property. An Oradea news item of 1949 and the Segerstedt genealogy place their '
    'marriage at Belém in 1953, though the July 1953 ICEM roll already calls Eivor his wife and no marriage record has been seen. The official '
    'gazettes of 23 August 1969 and 6 April 1972 place both Alfred and Eivor at Largo do Paissandu 72, 24º andar, São Paulo, as partners and '
    'directors of Artesanato Merk S/A Indústria e Comércio (Rua Conselheiro João Alfredo 500, São Paulo; CNPJ 63.060.669/0001-99, 1971–2008) '
    'beside Nikolaus and Magda Schiller — the same Nikolaus Schiller who had sponsored their voyage in 1953. In 1972 Eivor is described as '
    '“sueca” with her foreigner card R.E. 1.816.159, while Alfred is described as “brasileiro”; that implies he became a Brazilian citizen '
    'between 1953 and 1972, a naturalisation lead not yet proved by a record. Public CNPJ data list Alfred as partner-administrator of Camexim '
    'Captura Exportação e Importação Ltda (Estrada do Tapanã 339, Icoaraci, Belém; CNPJ 63.883.748/0001-08) from 20 November 1991 and Eivor '
    'from 26 January 1996, beside Pedro Ferreira da Cunha from 1999; the company became inapta on 6 November 2018 for omitted declarations, an '
    'administrative status and not a death record. He was also connected with the Nalle Nil toy factory at Itapecerica da Serra (CNPJ '
    '45.233.483/0001-02, 1980–2008), the family’s house at Rua Arco Íris 14, Jardim Imperial, Atibaia (municipal IPTU lists 2011–2013), '
    'Juquitiba lots and a Belém property (IPTU seq. 191911). In 1961 Madeleine visited Brazil (São Paulo R.E. id 2062279; Rio card 5349839, '
    '“Relative(s): Eugene, Johanna”), probably to see her brother. An “Alfredo Schönberger” published four numismatic articles in the São Paulo '
    'Sociedade Numismática Brasileira’s Boletim in 2002–2004 and is counted in its 2021 author tally; he is probably Fredi, though the articles '
    'give no birth data.',
    'Eivor’s estate is documented in an official court record. The Belém inventory (TJPA, 8ª Vara Cível, process 0017693-56.2001.8.14.0301, '
    'published in the DJPA 2011–2014) names the heirs as Alfred Schonberger and their three children (the children’s names are withheld here). '
    'The children renounced their shares; by sentence of 8 May 2012 (republished 25 September 2012) the whole estate passed to Alfred except '
    'apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo, and the formal de partilha was homologated in 2014. The excerpts '
    'read do not print Eivor’s exact date of death; 20 March 2001 remains Segerstedt-only, with no civil death record read.',
    'Alfred Schonberger died on 12 July 2013 — a dated death stated in the São Paulo court sentence (TJSP, Foro de '
    'Itu/SP, Alvará Judicial process 1004177-15.2017.8.26.0286, sentence by Judge Andrea Leme Luchini, Itu, 11 September 2017; DJSP 15/09/2017 '
    'p. 601). The sentence recites his death certificate (case p. 17, not itself viewed) and describes him as an INSS pensioner (aposentadoria '
    'por idade, NB 41-079599608-0, plus pensão por morte, NB 21-120224861-3) who left three adult children (names withheld; the sentence is the '
    'same family as the Belém inventory and the Segerstedt genealogy). It does not state the place of death or anything about burial. The '
    'place of death and burial place therefore remain unknown: he is not in the four São Paulo Chevra Kadisha cemeteries (2006–2026 lists '
    'checked), nor in Sweden’s grave index, and no Find a Grave memorial was found. In 2022 the Atibaia municipal tax execution '
    '1504224-88.2022.8.26.0048 names “Alfred Schonberger - Espolio” as defendant (DJSP 21/10/2022 p. 840). Two same-name men must not be '
    'confused with him: the São Paulo Alfredo Schonberger who died c. 2012 (inventory TJSP 0077274-20.2012.8.26.0002, widow Rosina — a different '
    'family) and Alfredo Schoenberger (1918–1993) of Irati, Paraná. The earlier São Paulo namesake exclusions remain: APESP id 3272994 / Rio '
    'records 848195 and 878287 (Alfred Schonberger b. 20 Feb 1930 Novi Sad, parents Sigmund and Irene), Albert Schönberger (1920 Hospedaria, '
    'Catholic), the 2015 New York insurance man, and the living São Paulo professionals and STF AI 546.875.',
    'Still open: the 1920 Oradea birth entry (book BH-F-00032-01509-00062, not digitised), the 1953 Belém marriage record, Alfred’s exact '
    'naturalisation record, Eivor’s civil death record and the exact date 20 March 2001, his place of death and burial, and the death '
    'certificate itself (certificate not viewed; it should name his parents and birthplace and would turn a probable-high identification into '
    'a documented one). The Oradea Jewish community registers 00765/00786/00805 are also not digitised. His three children (born 1956–1959, '
    'living) are not named in this archive.'
]
# reset facts cleanly (keep core, update stale ones)
_drop_facts(f, 'Death / burial', 'Brazil records', 'Belém company (CNPJ)')
f['facts'] = [
    {'label': 'Also known as', 'value': 'Fredi; Alfredo; Alfred Schonberger (legal Portuguese form); Alfred Schoenberger (ICEM nominal roll); family statement: “Fredi was also known as Alfredo”', 'confidence': 'high'},
    {'label': 'Born', 'value': '31 March 1920 · Oradea (Nagyvárad), Romania — ICEM nominal roll original (Arolsen 8310760) gives 31.3.1920 “Roum/Oradea”; Segerstedt and the Rio index agree; the 1920 Oradea civil birth register book BH-F-00032-01509-00062 is still not digitised and no index entry exists', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Probably Jenő Schönberger b. 18 May 1891 (Sámuel Schönberger & Johanna Bleier) and Hani/Jani/Janka Berger b. 4 April 1890 (Salamon Berger & Regina Leitmann) — one woman under naming variants; the APESP index gives “Eugen Schonberger” and “Hanna Berger”; no record yet names Jenő and Janka directly as Fredi’s parents (1920 birth entry not digitised), so the son link remains probable, not proved', 'confidence': 'medium-high'},
    {'label': 'Occupation', 'value': 'Furrier (Kürschner) in Stockholm, per the 1953 ICEM nominal roll; later industrialist and company partner in São Paulo and Belém (Artesanato Merk S/A, Camexim; Nalle Nil link)', 'confidence': 'high'},
    {'label': 'ICEM voyage (1953)', 'value': 'MS “Charles Tellier”, ex Hamburg 25 July 1953, PEP movement to Brazil, destination Santos; sponsor Nikolaus Schiller, Rua Barão de Itapetininga 221, São Paulo. Alfred: Romanian passport 15711 issued Stockholm 12 May 1952, Brazilian visa 173 issued Stockholm 19 May 1953. Eivor: Swedish passport HK 1284 issued Stockholm 8 May 1953, visa 174 issued 19 May 1953. Stockholm address typed “Ivarholl-stroemsvege 32” (original Arolsen nominal roll image read)', 'confidence': 'high'},
    {'label': 'Married', 'value': 'Eivor Theresia Margareta Nilsson · 1953 · Belém, Pará, Brazil (Segerstedt only; no civil marriage record read; the 25 July 1953 ICEM roll already calls Eivor his wife)', 'confidence': 'medium'},
    {'label': 'Children', 'value': 'Three children, born 1956–1959, living; details withheld', 'confidence': 'medium'},
    {'label': 'Brazil residence', 'value': 'Largo do Paissandu 72, 24º andar, São Paulo (DOSP 1969 and 1972); Rua Arco Íris 14, Jardim Imperial, Atibaia (IPTU lists 2011–2013); Juquitiba lots; Belém property (IPTU seq. 191911); Stockholm before May 1952', 'confidence': 'high'},
    {'label': 'Artesanato Merk S/A', 'value': 'Indústria e Comércio, Rua Conselheiro João Alfredo 500, São Paulo, CNPJ 63.060.669/0001-99 (opened 03/03/1971, baixada 31/12/2008); Alfred and Eivor Schonberger partners/directors named in DOSP 23/08/1969 and 06/04/1972, beside Nikolaus and Magda Schiller', 'confidence': 'high'},
    {'label': 'Naturalisation lead', 'value': 'Described as “brasileiro” in DOSP 06/04/1972 while Eivor is “sueca” (R.E. 1.816.159) — implies Brazilian naturalisation between 1953 and 1972; no naturalisation record read (lead, not proved)', 'confidence': 'low'},
    {'label': 'Brazil records', 'value': 'Rio immigration-card index: “Alfred Schõnberger”, b. 31 Mar 1920 “Orada Romania”, arrival 1953; São Paulo R.E. index (id 3273460): “Alfred Schonberger”, married, Romanian, parents Eugen Schonberger & Hanna Berger, R.E. issued 1953, cert. 1809431, reg. 406252, p. 163 — indices only, card images not viewed; both now anchored to the 25 July 1953 ICEM roll', 'confidence': 'high'},
    {'label': 'Numismatic author', 'value': 'Four articles in SNB Boletim 50 (2002), 53 and 54 (2004); listed in Boletim 80 (2021) — probable same man, not proved', 'confidence': 'medium'},
    {'label': 'Belém company (CNPJ)', 'value': 'Camexim Captura Exportação e Importação Ltda, Estrada do Tapanã 339, Icoaraci, Belém (PA), CNPJ 63.883.748/0001-08, opened 20/11/1991: Alfred Schonberger, sócio-administrador from 20/11/1991 (age band 80+); Eivor Teresia Margareta Schonberger from 26/01/1996 (80+); Pedro Ferreira da Cunha from 25/02/1999; company inapta 06/11/2018 for omitted declarations — an administrative status, not a death record; labour execution TRT-8 0001713-84.2015.5.08.0018', 'confidence': 'high'},
    {'label': 'Nalle Nil', 'value': 'Nalle Nil Manufatura de Brinquedos Ltda, Rua Itanhaém 108, Jardim Montezano, Itapecerica da Serra (SP), CNPJ 45.233.483/0001-02 (opened 28/12/1980, baixada 31/12/2008); São Paulo ICMS execution 0000063-81.1992.8.26.0268 names Alfred Schonberger and two of his adult children (names withheld)', 'confidence': 'high'},
    {'label': 'Eivor’s Belém inventory', 'value': 'TJPA 8ª Vara Cível, Belém, process 0017693-56.2001.8.14.0301 (DJPA 2011–2014): heirs Alfred Schonberger and their three children (names withheld); children renounced; sentence 8 May 2012 (republished 25 Sep 2012) gave the estate to Alfred except apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo; formal de partilha homologated 28 April 2014 — exact death date not printed (20 March 2001 remains Segerstedt-only)', 'confidence': 'high'},
    {'label': 'Died', 'value': '12 July 2013 · place of death not stated in the public record — TJSP Foro de Itu/SP, Alvará Judicial 1004177-15.2017.8.26.0286, sentence 11 September 2017 (Judge Andrea Leme Luchini; DJSP 15/09/2017 p. 601), reciting the death certificate (case p. 17, not viewed); INSS pensioner; three adult children (details withheld)', 'confidence': 'high'},
    {'label': 'Burial', 'value': 'Place of death and burial place not known; not in the four São Paulo Chevra Kadisha cemeteries (2006–2026), the Swedish grave index or Find a Grave; the sentence says nothing about burial', 'confidence': 'open'},
    {'label': 'Estate', 'value': '“Alfred Schonberger - Espolio” defendant in Atibaia municipal tax execution 1504224-88.2022.8.26.0048 (DJSP 21/10/2022 p. 840); house at Rua Arco Íris 14, Jardim Imperial, Atibaia in IPTU lists 2011–2013', 'confidence': 'high'},
    {'label': 'Identity', 'value': 'Probable-high (B+): ICEM roll (b. 31 Mar 1920 Oradea, wife Eivor), APESP index (parents Eugen/Hanna), Rio index, Segerstedt, family memory, court records naming Alfred + three children matching the Segerstedt family; no single record uses “Fredi” or names Jenő/Janka as his parents', 'confidence': 'medium-high'},
    {'label': 'Birth register status', 'value': 'Book BH-F-00032-01509-00062 (1919.10.10–1920.08.14, cid 9919014) catalogued with 0 online files; index 00098 (1916–1921) also 0 files; Oradea Jewish community birth/marriage/death registers 00765/00786/00805 not digitised; no Alfred/Alfréd/Alfredo/Fredi index entry', 'confidence': 'open'},
]
f['notes'] = ('Identity with Alfredo/Alfred Schoenberger is probable-high (B+), not proved by one record naming Fredi or naming Jenő/Janka as his parents: '
              'Arolsen ICEM nominal roll (X209: Alfred Schoenberger b. 31.3.1920 Oradea, furrier, Romanian, Stockholm, sailing MS Charles Tellier 25 July 1953 '
              'with wife Eivor) + APESP R.E. index (parents Eugen Schonberger/Hanna Berger, R.E. issued 1953, X132) + Rio card index (X147) + Segerstedt (X137) '
              '+ TJPA Belém inventory (X214: heirs Alfred and the three children) + TJSP Itu alvará sentence (X213: Alfred Schonberger died 12 July 2013, three '
              'adult children, same family) + DOSP 1969/1972 (X215/X216) + company records (X156, X157, X218, X219, X220). No record uses “Fredi” or directly '
              'names his parents; the 1920 Oradea birth entry is not digitised. Death certificate recited in TJSP case p. 17 was not viewed; sentence gives no '
              'place of death or burial — both remain unknown (Chevra Kadisha SP 2006–2026, Swedish graves and Find a Grave negative). Namesakes excluded and '
              'not merged: São Paulo Alfredo Schonberger who died c. 2012 (inventory TJSP 0077274-20.2012.8.26.0002, widow Rosina — different family; X224); '
              'Alfredo Schoenberger 1918–1993 of Irati, Paraná (X224); APESP id 3272994 and Rio records 848195/878287 (Alfred Schonberger b. 20 Feb 1930 Novi '
              'Sad, arrival 1954, parents Sigmund/Irene); APESP Hospedaria Albert Schönberger (1920, Catholic, b. c. 1881); USHMM oral history irn509863 (1989; '
              'unlinked); the 2015 New York Times obituary for Alfred Schonberger (NY insurance man, d. 2 Aug 2015); living São Paulo “Alfredo Schonberger” / '
              '“Alfredo Schonberger Junior” and STF AI 546.875. Yizkor Imre/Ella and Yad Vashem 9476942/9476943 are unlinked candidates, not merged with '
              'Emeric/Klara. His three children (born 1956–1959, living) are not added to the archive and are never named in site data, story, README, GEDCOM or '
              'public JSON; names stay only in the research reports. The 1990s photo sign “SCHÖNBERGER” and date imprint “31 3 ’90” are corroboration only. '
              'Naturalisation between 1953 and 1972 is a lead from “brasileiro” in the 1972 DOSP (X216), not proved. Open: 1920 Oradea birth entry, Belém '
              'marriage record, Eivor civil death record (exact date 20 March 2001 Segerstedt-only), Alfred’s death certificate, place of death and burial, '
              'when/how he reached Stockholm before May 1952 (X167 partly resolved by X209), Oradea Jewish community registers 00765/00786/00805 not digitised.')
f['altNames'] = list(dict.fromkeys(list(f.get('altNames', [])) + ['Alfred Schoenberger', 'Alfredo Schoenberger']))
_add_sources(f, 'X209', 'X210', 'X211', 'X212', 'X213', 'X214', 'X215', 'X216', 'X217', 'X218', 'X219', 'X220', 'X221', 'X223', 'X224')
# update spouse note
for sp in f.get('spouses', []):
    if sp.get('id') == 'J_Eivor':
        sp['note'] = 'Married per Segerstedt at Belém in 1953; the 25 July 1953 ICEM roll already calls Eivor his wife; no civil marriage record read; three children born 1956–1959, living, details withheld'
        sp['confidence'] = 'medium'

e = _P('J_Eivor')
e['confidence'] = 'medium-high'
e['summary'] = ('Swedish-born wife of Alfredo (Fredi) Schönberger; born 29 October 1929 at Stockholm (ICEM nominal roll original; Segerstedt gives her '
                'parents Rudolf Nilsson and Sigrid Margareta Renström); sailed with Alfred on the MS Charles Tellier from Hamburg on 25 July 1953 for Santos, '
                'the roll already calling her his wife; mother of three living children (details withheld); named in the Belém inventory (TJPA '
                '0017693-56.2001.8.14.0301) that passed her estate to Alfred except apartment 91, Ed. Dina Claire; partner in Artesanato Merk S/A and Camexim; '
                'said to have died at Belém on 20 March 2001 (Segerstedt only; no civil death record read).')
e['story'] = [
    'Eivor Theresia Margareta Nilsson was born on 29 October 1929 in Stockholm, daughter of Rudolf Wilhelm Nilsson (1899–1982) and Sigrid Margareta '
    '“Greta” Renström (1898–1977), according to the Segerstedt genealogy pages. The Arolsen Archives ICEM nominal roll (original image, RefCode '
    '8310760) independently records her as “Eivor” Schoenberger, born 29.10.1929 at Stockholm, Lutheran, Swedish passport HK 1284 issued at '
    'Stockholm on 8 May 1953, Brazilian visa 174 issued 19 May 1953, living at the Stockholm address typed “Ivarholl-stroemsvege 32” with her '
    'husband Alfred. There is a small tension about the marriage: the July 1953 ICEM roll already calls her Alfred’s wife, while the Segerstedt '
    'genealogy says the marriage took place at Belém in 1953; the Belém marriage record has not been seen, so both are kept as they stand.',
    'In Brazil, the São Paulo state archive index rows for Eivor Teresia Magareta Schonberger (R.E. issued 1953, with renewals in 1967, 1972 and '
    '1977) record her as married, Swedish, with father Rudolf Nilsson and mother Sigrid Margareta Renström. The DOSP gazettes of 23 August 1969 '
    'and 6 April 1972 place both her and Alfred at Largo do Paissandu 72, 24º andar, São Paulo, as partners/directors of Artesanato Merk S/A '
    'Indústria e Comércio (CNPJ 63.060.669/0001-99, 1971–2008) with Nikolaus and Magda Schiller; the 1972 notice describes Eivor as “sueca” '
    'with her foreigner card R.E. 1.816.159 and Alfred as “brasileiro”. Public Receita Federal CNPJ data for the Belém company Camexim Captura '
    'Exportação e Importação Ltda (Estrada do Tapanã 339, Icoaraci, Belém; CNPJ 63.883.748/0001-08) list Eivor Teresia Margareta Schonberger as '
    'partner-administrator from 26 January 1996 (age band 80+), beside Alfred Schonberger (from 1991) and Pedro Ferreira da Cunha (from 1999); '
    'the company became inapta on 6 November 2018 for omitted declarations, an administrative status and not a death record.',
    'Eivor’s estate is recorded in the Belém inventory (TJPA, 8ª Vara Cível da Capital, process 0017693-56.2001.8.14.0301, published in the DJPA '
    '2011–2014). The heirs named are Alfred Schonberger and their three children (names withheld here); the children renounced their shares, and '
    'the sentence of 8 May 2012 (republished 25 September 2012) gave the entire estate to Alfred except apartment 91, Edifício Dina Claire, Rua '
    'Haddock Lobo 1310, São Paulo; the formal de partilha was homologated on 28 April 2014. The process number was opened in 2001 and the estate '
    'proceedings are consistent with her death in 2001, but the excerpts read do not print her exact date of death. The Segerstedt pages say she '
    'died at Belém on 20 March 2001: that date remains Segerstedt-only, and no civil death record has been read.',
    'After her death Alfred lived on until 12 July 2013 (TJSP Itu alvará sentence, X213); the same court record names the three adult children who '
    'are also the heirs of Eivor’s inventory. The family’s three children (born 1956–1959, living) are not added to the archive and their names '
    'and details are withheld.'
]
_drop_facts(e, 'Born', 'Died', 'Married', 'Belém company (CNPJ)', 'Children')
e['facts'] = [
    {'label': 'Born', 'value': '29 October 1929 · Stockholm, Sweden — ICEM nominal roll original gives 29.10.1929 Stockholm, Lutheran; Segerstedt gives 29 October 1929 and parents Rudolf Wilhelm Nilsson and Sigrid Margareta Renström', 'confidence': 'high'},
    {'label': 'Died', 'value': '20 March 2001 · Belém, Pará, Brazil (Segerstedt only; no civil death record read; the Belém inventory 0017693-56.2001.8.14.0301 was opened in 2001 and does not print the exact date)', 'confidence': 'medium'},
    {'label': 'Parents', 'value': 'Rudolf Wilhelm Nilsson and Sigrid Margareta Renström — Segerstedt; parents’ names match APESP R.E. index rows', 'confidence': 'medium-high'},
    {'label': 'ICEM voyage (1953)', 'value': 'Listed as “[Schoenberger] Eivor”, b. 29.10.1929 Stockholm, Lutheran, Swedish passport HK 1284 issued Stockholm 8 May 1953, Brazilian visa 174 issued Stockholm 19 May 1953, at “Ivarholl-stroemsvege 32”, Stockholm; sailed with Alfred on MS “Charles Tellier” ex Hamburg 25 July 1953 for Santos, sponsor Nikolaus Schiller', 'confidence': 'high'},
    {'label': 'Married', 'value': 'Alfredo (Fredi) Schönberger · 1953 · Belém, Pará, Brazil (Segerstedt only; no marriage record read; the 25 July 1953 ICEM roll already calls her Alfred’s wife)', 'confidence': 'medium'},
    {'label': 'Children', 'value': 'Three children, born 1956–1959, living; details withheld', 'confidence': 'medium'},
    {'label': 'Belém inventory', 'value': 'TJPA 8ª Vara Cível, Belém, process 0017693-56.2001.8.14.0301 (DJPA 2011–2014): heirs Alfred Schonberger and their three children (names withheld); children renounced; sentence 8 May 2012 (republished 25 Sep 2012) gave the estate to Alfred except apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo; formal de partilha homologated 28 April 2014', 'confidence': 'high'},
    {'label': 'Residence / business', 'value': 'Largo do Paissandu 72, 24º andar, São Paulo (DOSP 1969/1972); partner/director of Artesanato Merk S/A (CNPJ 63.060.669/0001-99, 1971–2008); Eivor described “sueca” with R.E. 1.816.159 in 1972', 'confidence': 'high'},
    {'label': 'Belém company (CNPJ)', 'value': 'Camexim Captura Exportação e Importação Ltda, Estrada do Tapanã 339, Icoaraci, Belém (PA), CNPJ 63.883.748/0001-08 — Eivor Teresia Margareta Schonberger, sócio-administradora from 26/01/1996 (age band 80+); company inapta 06/11/2018 (not a death record)', 'confidence': 'high'},
]
e['notes'] = ('ICEM nominal roll original (X209), Belém inventory (X214), DOSP notices (X215/X216), Segerstedt (X137), APESP index (X134) and Receita CNPJ '
              'open-data mirrors (X156/X157/X220); no civil birth, marriage or death record read. Exact death date 20 March 2001 remains Segerstedt-only; '
              'the Belém inventory opened in 2001 does not state it. Her three living children are not added to the archive; names and birthdates withheld '
              '(never published in site data, story, README, GEDCOM or public JSON).')
_add_sources(e, 'X209', 'X214', 'X215', 'X216', 'X218', 'X220')
for sp in e.get('spouses', []):
    if sp.get('id') == 'J_Fredi':
        sp['note'] = 'Married per Segerstedt at Belém in 1953; the 25 July 1953 ICEM roll already calls Eivor his wife; no civil marriage record read; three children born 1956–1959, living, details withheld'
        sp['confidence'] = 'medium'

j = _P('J_Jeno')
j['death'] = {'date': '1945-02-09', 'display': '9 February 1945', 'place': 'Buchenwald-Wille'}
j['deathPlace'] = 'Buchenwald-Wille'
j['summary'] = ('Oradea shop assistant (kereskedősegéd), born 18 May 1891 to Sámuel Schönberger and Johanna Bleier; married Hani (Hanni) Berger on '
                '29 March 1914; father of Magdolna (1916), Gabriella (1918) and probably Madeleine and Fredi if Hani is the Janka/Johanna of the '
                'testimony and 1961 Rio card; deported in 1944, arrived at Buchenwald on 17 June 1944 as prisoner 52484 and died on 9 February 1945 '
                'at KL Buchenwald-Wille in an air raid (Tod durch Luftangriff), per the Buchenwald deceased list, prisoner card and ITS certified '
                'extract, corroborated by Yad Vashem 17492892.')
j['story'] = list(j.get('story', []))
# keep existing story and add the Buchenwald paragraph (avoid duplicating if rerun)
buchenwald_par = ('Jenő’s fate in Buchenwald is documented by original records. The Buchenwald deceased list (Arolsen 1.1.5.1, “HUNGARIAN”, red 222, '
                  'p. 219) records “Schönberger Jeno — 52484 — 17.6.44 — Jew.p. — 18.5.91 Nagyvarad” with “(9.2.45 – ?)”; the prisoner card reads '
                  '“624 / Bn 52484 SCHÖNBERGER, Jenő”; and the ITS certified extract states: “Der Schönberger Jenö … ist laut Totenbuch am 9.2.45 im '
                  'KL. Buchenwald-Wille verstorben. Gef. Nr. 52484 (Tod dch. Luftangriff)” (death by air raid). Yad Vashem item 17492892, '
                  'researcher-submitted testimony, records the same death date and place, “Wille”, 9 February 1945, and now also lists the ITS card '
                  'file as a source. The Buchenwald arrival date, 17 June 1944, anchors the 1944 deportation from Oradea; the civil death entry '
                  'itself has not been read. The earlier “other Jenő” confusion is withdrawn — this is Madeleine’s father, documented through her '
                  'birth entry 931 and the 1914 marriage entry 141.')
if not any('Buchenwald deceased list (Arolsen 1.1.5.1' in s for s in j['story']):
    j['story'].append(buchenwald_par)
_drop_facts(j, 'Wartime fate / Buchenwald')
add_jeno_facts = [
    {'label': 'Wartime fate / Buchenwald', 'value': 'Deported 1944; prisoner 52484 at KL Buchenwald, arrived 17 June 1944; died 9 February 1945 at KL Buchenwald-Wille in an air raid (Tod durch Luftangriff) — Buchenwald deceased list (“HUNGARIAN”, red 222), prisoner card (“624 / Bn 52484 SCHÖNBERGER, Jenő”) and ITS certified extract (Arolsen, original images read); corroborated by Yad Vashem 17492892', 'confidence': 'high'},
]
for fact in add_jeno_facts:
    if not any(x.get('label') == fact['label'] for x in j.get('facts', [])):
        j.setdefault('facts', []).append(fact)
# update any existing Death fact value
for fact in j.get('facts', []):
    if fact.get('label') in ('Died', 'Death'):
        fact['value'] = '9 February 1945 · KL Buchenwald-Wille (Buchenwald deceased list, prisoner card and ITS certified extract: prisoner 52484, arrived 17 June 1944, death by air raid)'
        fact['confidence'] = 'high'
j['notes'] = ('Corrected 25 December 2026 from the Oradea register images (X160–X162, X168–X169): entry 141 is the marriage of Jenő b. 18 May 1891 '
              '(parents Sámuel Schönberger & Johanna Bleier) and Hani Berger b. 4 April 1890 (parents Salamon Berger & Regina Leitmann); entry 931 is '
              'their daughter Magdolna = Madeleine; entry 385 is their daughter Gabriella. Madeleine’s own birth entry 931 documents the father and '
              'mother, so Hani/Jani/Janka/Johanna are one woman. Buchenwald originals read 26 December 2026 (X210–X212): prisoner 52484, arrived 17 June '
              '1944, died 9 February 1945 at KL Buchenwald-Wille in an air raid (Tod durch Luftangriff); Yad Vashem 17492892 agrees. The civil death '
              'entry has not been read. The Oradea death entry 2025 (26 Nov 1916, aged 73) is unrelated. The 1920 birth register book 00062 that would '
              'name Fredi’s father is catalogued but not digitised (X165).')
_add_sources(j, 'X210', 'X211', 'X212')

# ===========================================================================
# 3. Madeleine, Peter, Marta, George — Justus US updates
# ===========================================================================
m = _P('J_Madeleine')
# story additions / edits: arrival, naturalisation, YV 12611449
m_story = list(m.get('story', []))
# Update the 1948-arrival sentences in paragraph 3 (index 2)
old_arr = ('New York arrival index rows for 1948 include “Magdalena Justus”, “Marta Justus” and a probable “Georges Justus”; their sons Peter and '
           'Robert were born in New York.')
new_arr = ('New York arrival index rows for 1948 are now dated: “Magdalena Justus” and “Marta Justus” arrived on 31 January 1948 from Rome '
           '(T715 image NYT715_7540-0729), and “George Justus” on 18 June 1948 from Geneva (NYT715_7616-0433); both rows have the format of '
           'aircraft manifests (few passengers, inland departure cities, no ship name), and neither image was viewed. Their son Peter was born in '
           'Manhattan on 6 March 1948 (New York City birth index certificate 8621), five weeks after Madeleine and Marta’s indexed arrival and about '
           'three months before George’s indexed arrival; both facts are presented, not resolved. Robert was born later in New York. On 5 November '
           '1953 Madeleine Joan Justus petitioned for naturalisation at Seattle, and she took the oath on 15 February 1954 — the same dates as '
           'George; the petition index lists the children Peter Gabor Justus and Martha Eva Justus Krauss (images not viewed).')
for i, s in enumerate(m_story):
    if old_arr in s:
        m_story[i] = s.replace(old_arr, new_arr)
        break
else:
    # fallback: append a paragraph if text changed earlier
    m_story.append('New York arrival indexes for 1948 now dated: Magdalena (Madeleine) and Marta Justus arrived on 31 January 1948 from Rome '
                   '(T715 image NYT715_7540-0729); George arrived on 18 June 1948 from Geneva (NYT715_7616-0433); both look like aircraft manifests '
                   '(index only). Peter was born in Manhattan on 6 March 1948 (certificate 8621), before George’s indexed arrival — a tension kept. '
                   'Madeleine petitioned for naturalisation at Seattle on 5 November 1953 and took the oath on 15 February 1954 (index only).')
if not any('12611449' in s for s in m_story):
    m_story.append('Yad Vashem record 12611449 names “Magda Schönberger”, born 1918 at Oradea, mother Hani née Berger, origin of deportation '
                   'Oradea, status deported, from the 1945 “List of Jews who were deported from Romania”. It is a deportation list, not a death '
                   'list; the most economical reading is Madeleine herself, deported from Oradea in 1944 and a survivor, with the birth year '
                   'mis-stated as 1918 (or mixed with her sister Gabriella, born 18 April 1918). It is recorded as an evidence note only, not proof, '
                   'and no third child is created.')
if not any('naturalisation' in s.lower() and '5 November 1953' in s for s in m_story):
    m_story.append('On 5 November 1953 Madeleine Joan Justus petitioned for naturalisation at Seattle and took the oath on 15 February 1954, the '
                   'same dates as George; the index lists her children as Peter Gabor Justus and Martha Eva Justus Krauss (images not viewed).')
m['story'] = m_story
# update arrival fact and add facts
for fact in m.get('facts', []):
    if fact.get('label') == 'Arrival':
        fact['value'] = ('“Magdalena Justus” and “Marta Justus”, New York, 31 January 1948, from Rome (T715 image NYT715_7540-0729; index only, '
                         'image not viewed; air-arrival format); George elsewhere 18 June 1948 from Geneva; Peter born Manhattan 6 March 1948')
        fact['confidence'] = 'medium-high'
_set_fact(m, 'Naturalisation', 'Petition 5 November 1953, Seattle; oath 15 February 1954 — “Madeleine Joan Justus” (Ancestry Washington petitions index, records 301667/468449; images not viewed); petition lists children Peter Gabor Justus and Martha Eva Justus Krauss', 'medium-high')
_set_fact(m, 'Yad Vashem 12611449', '“Magda Schönberger”, b. 1918 Oradea, mother Hani née Berger — 1945 Romanian deportation list, status deported; likely Madeleine with birth-year error (1918 for 1916) or confusion with Gabriella; evidence note only, not proof', 'low')
_add_sources(m, 'X222', 'X225', 'X227')
m['notes'] = m.get('notes', '') + (' 26 December 2026: New York arrival rows now dated — Magdalena and Marta 31 January 1948 from Rome, George 18 June '
                                   '1948 from Geneva (likely air arrivals, images not viewed); Peter born Manhattan 6 March 1948 (certificate 8621), before '
                                   'George’s indexed arrival — tension kept. Naturalisation petition 5 November 1953, oath 15 February 1954, Seattle (index '
                                   'only). Yad Vashem 12611449 is a 1945 Romanian deportation-list entry, not a death list and not proof; best read as '
                                   'Madeleine with a birth-year error. A separate “Marta Justus Hancock” 1960 petition (X227) is probably a namesake and is not '
                                   'merged.')

peter = _P('J_Peter')
peter['birth'] = {'date': '1948-03-06', 'display': '6 March 1948', 'place': 'Manhattan, New York City'}
peter['birthPlace'] = 'Manhattan, New York City'
peter['summary'] = ('Son of Madeleine and George Justus, born in Manhattan, New York City, on 6 March 1948 (New York City birth index certificate '
                    '8621); physician and gastroenterologist; author of The Pursuit of the Personal Renaissance Experience.')
peter['story'] = [
    'Peter G. Justus — Peter Gabor Justus on his parents’ 1953 naturalisation petitions — was born on 6 March 1948 in Manhattan, New York City, the '
    'son of Hungarian immigrant parents Madeleine and George Justus, and grew up in Seattle. The New York City birth index lists “Peter Justus”, '
    'born 6 March 1948, Manhattan, certificate no. 8621 (record 5493929; index only, certificate image not viewed). The 1950 census records him as '
    'Peter G. Justus, son, aged 2, born in New York; his father’s 1995 obituary names him as Dr. Peter G. Justus of Bellevue. He became a '
    'gastroenterologist and wrote a book on happiness and the “personal renaissance experience.”',
    'The chronology carries a tension the records do not resolve: Peter was born five weeks after his mother and sister’s indexed New York arrival '
    'of 31 January 1948 from Rome and about three months before his father’s indexed New York arrival of 18 June 1948 from Geneva. Both facts are '
    'kept as they stand; the manifest images have not been viewed.'
]
_drop_facts(peter, 'Born', 'Birth certificate index')
peter['facts'] = [
    {'label': 'Born', 'value': '6 March 1948 · Manhattan, New York City (New York City birth index; 1950 census: age 2, born New York)', 'confidence': 'high'},
    {'label': 'Birth certificate index', 'value': 'New York City birth index record 5493929: Peter Justus, born 6 March 1948, Manhattan, certificate no. 8621 (image 47769_b353830-00488 not viewed; grade B+)', 'confidence': 'medium-high'},
    {'label': 'Parents', 'value': 'George Robert Justus and Madeleine Joan Justus', 'confidence': 'high'},
    {'label': 'Names in 1953', 'value': 'Peter Gabor Justus — child listed on both parents’ naturalisation petitions (5 November 1953, Seattle; index only)', 'confidence': 'medium-high'},
    {'label': 'Chronology tension', 'value': 'Born 6 March 1948 — five weeks after Madeleine and Marta’s indexed arrival of 31 January 1948 and about three months before George’s indexed arrival of 18 June 1948; not resolved by any record read', 'confidence': 'open'},
]
peter['notes'] = ('Birth record is index-level (X226); the certificate image was not viewed. The arrival chronology (mother and sister 31 January 1948, '
                  'Peter 6 March 1948, father 18 June 1948) is presented as found, not resolved.')
_add_sources(peter, 'X225', 'X226', 'X227')

marta = _P('J_Marta')
marta['summary'] = ('Daughter of Madeleine Justus; hidden as a child during the Holocaust; arrived at New York with her mother on 31 January 1948 from '
                    'Rome; mother of Gregory and Christopher Hancock; later an opera singer’s wife and Director of Community Relations at Spring Valley '
                    'Montessori School; died on 1 December 2009 and is buried at Washington Memorial Park, SeaTac.')
marta_story = list(marta.get('story', []))
old_m_arr = ('Marta emigrated to the United States in 1948 with her parents Madeleine and George Justus; a “Marta Justus” New York arrival index '
             'row for 1948 fits her, though no manifest has been read.')
new_m_arr = ('Marta emigrated to the United States in 1948 with her parents Madeleine and George Justus. The Ancestry New York arrival index now '
             'dates “Marta Justus” (index age about 10) to 31 January 1948, departing from Rome with “Magdalena Justus” on the manifest image '
             'NYT715_7540-0729; the format looks like an aircraft manifest (no ship name) and the image itself has not been viewed.')
for i, s in enumerate(marta_story):
    if old_m_arr in s:
        marta_story[i] = s.replace(old_m_arr, new_m_arr)
        break
else:
    marta_story[1] = marta_story[1] + ' The New York arrival index now dates her arrival to 31 January 1948 from Rome with her mother (index only, image NYT715_7540-0729 not viewed).'
old_m_end = 'She died on 1 December 2009.'
new_m_end = ('She died on 1 December 2009 of complications of stroke and ovarian cancer; her full Bonney-Watson obituary remembers her as Marta '
             'Justus Foldi (5 July 1937 – 1 December 2009), born at Oradea, emigrated in 1948 with her parents, moving from New York City to Seattle '
             'in 1949, and living and working in Seattle, New York, Chicago, Cleveland and Atlanta. A memorial was held on 5 December 2009 at '
             'Wayside United Church of Christ, Federal Way, and she is buried at Washington Memorial Park, SeaTac. She was survived by her mother '
             'Madeleine, brothers Peter and Robert, sons Gregory and Christopher and five grandchildren.')
for i, s in enumerate(marta_story):
    if old_m_end in s:
        marta_story[i] = s.replace(old_m_end, new_m_end)
        break
marta['story'] = marta_story
for fact in marta.get('facts', []):
    if fact.get('label') == 'Died':
        fact['value'] = '1 December 2009 · Washington (complications of stroke and ovarian cancer; Bonney-Watson obituary)'
_set_fact(marta, 'Arrival', '31 January 1948 · New York, from Rome — “Marta Justus”, index age about 10 (Ancestry collection 7488 record 3023183772; image NYT715_7540-0729 not viewed; air-arrival format likely)', 'medium-high')
_set_fact(marta, 'Names in 1953', 'Martha Eva Justus Krauss / Martha Eva Justus — child listed on her parents’ naturalisation petitions (5 November 1953, Seattle; index only); the Krauss surname remained attached to her in 1953', 'medium-high')
_set_fact(marta, 'Burial', 'Washington Memorial Park, SeaTac, Washington; memorial 5 December 2009, Wayside United Church of Christ, Federal Way (Bonney-Watson obituary, full text retrieved 26 December 2026)', 'high')
_set_fact(marta, 'Obituary', 'Bonney-Watson obituary: born Oradea 5 July 1937; emigrated 1948 with parents Madeleine and George; New York City → Seattle 1949; Director of Community Relations, Spring Valley Montessori School, Federal Way; survived by mother, brothers Peter and Robert, sons Gregory and Christopher, five grandchildren', 'high')
_add_sources(marta, 'X225', 'X227', 'X228')
marta['notes'] = marta.get('notes', '') + (' Full Bonney-Watson obituary retrieved 26 December 2026 (X228); New York arrival index 31 January 1948 from Rome '
                                           '(X225, image not viewed); parents’ 1953 petitions list her as Martha Eva Justus Krauss (X227).')

george = _P('J_George')
george_story = list(george.get('story', []))
old_g = ('George reached the United States in 1948. New York arrival index entries exist for 1948 for “Magdalena”, “Marta” and “Georges” Justus; '
         'the “Georges” row is a probable, not proved, match, and no manifest has been read — an Arolsen record describes a different Justus Georges, '
         'born at Pécs in 1895.')
new_g = ('George reached the United States in 1948. The Ancestry New York arrival index dates “George Justus” (index age about 34, birth year about '
         '1914) to 18 June 1948, departing from Geneva, on manifest image NYT715_7616-0433; the page lists only five passengers from inland cities '
         'with no ship name, so it looks like an aircraft manifest. His wife Magdalena and daughter Marta are indexed arriving on 31 January 1948 '
         'from Rome (NYT715_7540-0729). No manifest image has been viewed, so the arrival evidence is the strongest yet but remains index-level. The '
         'same search finds no 1948 New York row for a Georges Justus born in 1895; the Arolsen Justus Georges b. 1895 at Pécs is a separate record, '
         'not this George. The chronology has a tension that is kept: son Peter was born in Manhattan on 6 March 1948, three months before George’s '
         'indexed arrival of 18 June 1948.')
for i, s in enumerate(george_story):
    if old_g in s:
        george_story[i] = s.replace(old_g, new_g)
        break
else:
    george_story[2] = george_story[2] + ' Index rows now date the arrivals: Magdalena and Marta 31 January 1948 from Rome (NYT715_7540-0729) and George 18 June 1948 from Geneva (NYT715_7616-0433), both likely aircraft manifests (images not viewed). Son Peter was born in Manhattan on 6 March 1948, before George’s indexed arrival — a tension kept.'
old_g_nat = ('A FamilySearch naturalization index entry records George Robert Justus, born 14 August 1913, naturalized at Seattle on 15 February 1954, '
             'certificate no. 7165452 (the petition image itself is login-restricted).')
new_g_nat = ('A FamilySearch naturalization index entry records George Robert Justus, born 14 August 1913, naturalized at Seattle on 15 February '
             '1954, certificate no. 7165452; the Ancestry Washington petitions index adds that he petitioned on 5 November 1953 at Seattle (record '
             '301670), took the oath on 15 February 1954 (record 468452), and that his petition listed the children Martha Eva Justus and Peter '
             'Gabor Justus (all index only; images login-restricted and not viewed).')
for i, s in enumerate(george_story):
    if old_g_nat in s:
        george_story[i] = s.replace(old_g_nat, new_g_nat)
        break
george['story'] = george_story
for fact in george.get('facts', []):
    if fact.get('label') == 'Arrival':
        fact['value'] = ('New York, 18 June 1948 from Geneva — “George Justus”, index age about 34, image NYT715_7616-0433 (Ancestry collection 7488 '
                         'record 3023611098; image not viewed; likely aircraft manifest). Wife Magdalena and daughter Marta arrive 31 January 1948 from '
                         'Rome (NYT715_7540-0729). Tension: Peter born Manhattan 6 March 1948, before George’s indexed arrival; not resolved')
        fact['confidence'] = 'medium'
    if fact.get('label') == 'Naturalized':
        fact['value'] = ('Petition 5 November 1953, Seattle (record 301670); oath 15 February 1954, Seattle; certificate no. 7165452 — FamilySearch index '
                         '(X174) and Ancestry Washington petitions index (X227); petition lists children Martha Eva Justus and Peter Gabor Justus; images '
                         'not viewed')
        fact['confidence'] = 'high'
_add_sources(george, 'X225', 'X227')
george['notes'] = ('Parentage proved by his 1913 Hőgyész civil birth entry no. 94 (X93). Do not confuse with cousin György Justus (b. 9 Feb 1913, son of Jakob '
                   'Jonathan Justus). Naturalized 15 February 1954 at Seattle, certificate 7165452; petitioned 5 November 1953 — FamilySearch index (X174) '
                   'and Ancestry petitions index (X227, images not viewed); the 1950 census shows him not yet naturalized. Washington death certificate '
                   'DE_1995025934 (X173): parents Louiz Jusztusz and Frederika Friedenthal, informant Madeleine J. Justus, cremated 1 September 1995 at '
                   'Bonney-Watson Crematory, Seattle (no burial). Married Madeleine at Satu Mare on 28 February 1946 (entry 931 annotation, X168); the '
                   'obituary date 1936 is ten years early. The SS-5 parent names come from a derivative transcript. 1948 arrival: Ancestry index now dates '
                   'George’s arrival 18 June 1948 from Geneva (image NYT715_7616-0433, not viewed; likely air arrival); Magdalena and Marta 31 January 1948 '
                   'from Rome. The Arolsen Justus Georges b. 1895 Pécs is a separate record; no 1895 Georges appears in the 1948 New York index. Tension kept: '
                   'Peter born 6 March 1948, before George’s indexed arrival.')

# ===========================================================================
# 4. Janos / Lidia / Roberto — 1949 Florida and 1958–1961 New York visits
# ===========================================================================
janos = _P('J_Janos')
janos_story = list(janos.get('story', []))
if not any('FLORIDA' in s for s in janos_story):
    janos_story.insert(1, 'The European departure is documented: an Arolsen Archives IRO/Paris nominal list dated Paris 1 April 1949 records the '
                          'refugees embarking at Marseille on the S/S “Florida” for Brazil on 3 April 1949 — rows 11–13: JUSTUS Janos (Hungarian, '
                          'male, b. 1 March 1920, visa 742), JUSTUS Lidia (b. 17 May 1920, visa 743) and JUSTUS Julianna (child, b. 6 November 1943), '
                          'with a stamp certifying they embarked on “FLORIDA” on 3 April 1949 (original image read). The 1949 sailing is four years '
                          'before the São Paulo records and sits beside the family memoir’s “via Paris in 1948” account.')
    janos_story[2] = janos_story[2] + (' New York State passenger lists (collection 1277; index only) show Janos, Lidia, Julianne and Roberto Luiz '
                                        'Justus (b. 30 April 1955) arriving together at New York on 23 December 1958, 3 January 1961 and 2 September '
                                        '1961, with Janos alone on other dates 1960–62; the indexed birth dates match the Budapest register and the '
                                        'FamilySearch tree. These strengthen the Janos → Roberto link to probable-strong (B), but still no record read '
                                        'names Janos’s parents.')
janos['story'] = janos_story
_set_fact(janos, 'European departure (1949)', 'Arolsen IRO/Paris nominal list: Janos, Lidia and Julianna Justus embarked at Marseille on the S/S “Florida” on 3 April 1949 for Brazil (original nominal list with embarkation stamp; ObjId 81724559)', 'high')
_set_fact(janos, 'New York visits (1958–1961)', 'Janos, Lidia, Julianne and Roberto Luiz Justus (b. 30 April 1955) arrive together at New York on 23 December 1958, 3 January 1961 and 2 September 1961 (Ancestry collection 1277 index only; images not viewed); strengthens Janos → Roberto to probable-strong (B)', 'medium-high')
_add_sources(janos, 'X229', 'X230')
janos['notes'] = janos.get('notes', '') + (' The Arolsen IRO/Paris list (X230) documents Janos, Lidia and Julianna embarking at Marseille on the S/S '
                                            'Florida on 3 April 1949 for Brazil; New York State passenger lists (X229) show the family, including '
                                            'Roberto Luiz (b. 30 April 1955), arriving together 23 December 1958, 3 January 1961 and 2 September 1961 '
                                            '(index only). Still no record read names Janos’s parents; Roberto link probable-strong (B).')

roberto = _P('J_Roberto')
roberto_story = list(roberto.get('story', []))
if not any('23 December 1958' in s for s in roberto_story):
    roberto_story[0] = roberto_story[0] + (' New York State passenger lists (collection 1277; index only) show Roberto Luiz Justus (born 30 April '
                                            '1955) travelling with Janos, Lidia and Julianne Justus and arriving together at New York on 23 December '
                                            '1958, 3 January 1961 and 2 September 1961 — new corroboration of the family, still not a record naming '
                                            'Janos’s parents.')
roberto['story'] = roberto_story
_set_fact(roberto, 'New York arrivals (1958–1961)', 'Roberto Luiz Justus (b. 30 April 1955) arrives at New York with Janos, Lidia and Julianne Justus on 23 December 1958, 3 January 1961 and 2 September 1961 (Ancestry collection 1277 index only; images not viewed)', 'medium-high')
_add_sources(roberto, 'X229')
roberto['notes'] = roberto.get('notes', '') + (' New York State passenger lists 1958–1961 (X229) name Roberto Luiz Justus (b. 30 April 1955) with Janos, '
                                               'Lidia and Julianne; still no record naming Janos’s parents. Confidence stays lead.')

lidia = _P('J_Lidia')
_set_fact(lidia, 'Arolsen Florida departure (1949)', 'Listed with Janos and Julianna Justus on the Arolsen IRO/Paris nominal list: embarked at Marseille on the S/S “Florida” on 3 April 1949 for Brazil (b. 17 May 1920, visa 743)', 'high')
_set_fact(lidia, 'New York visits (1958–1961)', 'Listed with Janos, Julianne and Roberto Luiz Justus arriving at New York 23 December 1958, 3 January 1961 and 2 September 1961 (Ancestry collection 1277 index only)', 'medium-high')
_add_sources(lidia, 'X229', 'X230')

# ===========================================================================
# 5. Friedenthal correction: Katalin Braun (replacing an earlier tentative reading); Bánó; Samuel; Krausz
# ===========================================================================
nat = _P('J_Natalia')
nat['name'] = 'Katalin Friedenthal née Braun'
nat['displayName'] = 'Katalin Braun'
nat['given'] = 'Katalin'
nat['surname'] = 'Braun'
nat['altNames'] = ['Katalin Braun', 'Braun Katalin', 'Katalin Friedenthal']
nat['summary'] = ('First wife of Rafael Friedenthal and mother of Ignác Friedenthal; named in Ignác’s 1902 Kecskemét marriage entry '
                  '(no. 344) as the late wife of Rafael Friedenthal, née Braun Katalin; deceased before 1902.')
nat['story'] = [
    'Katalin Braun was the first wife of Rafael Friedenthal and the mother of his son Ignác Friedenthal, born at Bátaszék on 25 July 1875. '
    'Ignác’s marriage entry at Kecskemét on 4 November 1902 (entry no. 344) names his mother as “néhai Friedenthal Rafaelné született Braun '
    'Katalin” — the late wife of Rafael Friedenthal, née Katalin Braun. A higher-resolution copy of the register page, re-read on 26 December '
    '2026, shows a cursive K and reads Katalin; an earlier tentative reading is withdrawn. The FamilySearch '
    'profile for Braun Katalin (9WYH-M14, b. 1834) agrees, and so does the family naming. No marriage or death date for Katalin has been found.',
    'The FamilySearch tree also lists a son Samuel Friedenthal (b. 1866) for Rafael and Katalin Braun; a 1905 New York State Census household '
    'for Samuel Freidenthal (bookbinder, 39, 22 years in the US, wife Sofia, children Sydney, Catharine and Ruth) and the 1922 Lucas County, '
    'Ohio marriage of Samuel’s son Sidney Friedenthal name Samuel Friedenthal and Sophia Katz. The link of Samuel to Rafael and Katalin rests '
    'on the tree only, and Samuel is not added as a person in this archive.'
]
nat['facts'] = [
    {'label': 'Known from', 'value': 'Son Ignác’s 1902 Kecskemét marriage entry no. 344 (named as the late wife of Rafael Friedenthal, née Braun Katalin); higher-resolution re-read plus FamilySearch profile 9WYH-M14', 'confidence': 'high'},
    {'label': 'Given name', 'value': 'Katalin Braun (Hungarian name order: Braun Katalin); an earlier tentative reading is corrected', 'confidence': 'medium-high'},
    {'label': 'Husband', 'value': 'Rafael Friedenthal', 'confidence': 'medium-high'},
    {'label': 'Son', 'value': 'Ignác Friedenthal (1875–)', 'confidence': 'medium-high'},
    {'label': 'Possible son (tree only)', 'value': 'Samuel Friedenthal (b. 1866), in the 1905 New York State Census and father of Sidney Friedenthal (1922 Lucas County, Ohio marriage naming Samuel Friedenthal and Sophia Katz) — FamilySearch tree link only, not added as a person', 'confidence': 'low'},
]
nat['notes'] = ('First wife of Rafael; mother of Ignác. Identification of her husband Rafael with Friderika’s father is probable (same rare name, '
                'Mucsi–Kecskemét setting, FamilySearch tree). The 1902 entry 344 was re-read on a higher-resolution copy on 26 December 2026 (X234): '
                'the mother is Braun Katalin; the earlier tentative reading is withdrawn everywhere.')
nat['sources'] = sorted(set(list(nat.get('sources', [])) + ['X234', 'X232', 'X233']))

for pid in ('J_Ignac', 'J_Rafael', 'J_Friderica'):
    p = _P(pid)
    for old, new in [
        ('Natália Braun', 'Katalin Braun'),
        ('née Braun Natália', 'née Braun Katalin'),
        ('Braun Natália', 'Braun Katalin'),
        ('Natália', 'Katalin'),
    ]:
        _replace_text_in_person(p, old, new)
    p['story'] = [(s.replace('the late wife of Rafael Friedenthal, née Katalin. ', 'the late wife of Rafael Friedenthal, née Braun Katalin. ')) for s in p['story']]
# fix specific Ignác / Rafael / Friderica wording
ig = _P('J_Ignac')
ig['summary'] = 'Grocer (szatócs) at Kecskemét; born at Bátaszék in 1875 to Rafael Friedenthal and Katalin Braun; probably Friderika Friedenthal’s paternal half-brother.'
ig['story'] = [
    'Ignác Friedenthal was born at Bátaszék, Tolna County, on 25 July 1875. At Kecskemét on 4 November 1902 (entry no. 344) he married Matilda '
    'Berger, born at Bánfalva (?) in Békés County on 9 October 1880, daughter of the day-labourer Sámuel Berger. The entry describes him as a '
    'szatócs (grocer), Israelite, living at Kecskemét, Szolnoki hegy (?) 111, and names his father as Friedenthal Rafael, grocer of Mucsi, and '
    'his mother as the late wife of Rafael Friedenthal, née Braun Katalin (re-read on a higher-resolution copy on 26 December 2026; an earlier '
    'tentative reading is corrected).',
    'He is therefore probably Friderika Friedenthal’s paternal half-brother: the father’s name Rafael Friedenthal, the Mucsi–Kecskemét setting '
    'and the FamilySearch tree all point that way, but no record names Friderika and Ignác together as siblings. The identification is rated '
    'medium-high.'
]
ig['facts'] = [
    {'label': 'Born', 'value': '25 July 1875 · Bátaszék, Tolna (marriage entry no. 344)', 'confidence': 'high'},
    {'label': 'Occupation', 'value': 'Grocer (szatócs), Kecskemét, 1902', 'confidence': 'high'},
    {'label': 'Parents', 'value': 'Rafael Friedenthal of Mucsi and the late Katalin Braun (entry 344 re-read: “Braun Katalin”) — probable identification with Friderika’s father', 'confidence': 'medium-high'},
    {'label': 'Married', 'value': 'Matilda Berger · 4 November 1902 · Kecskemét', 'confidence': 'high'},
    {'label': 'Relationship', 'value': 'Probable paternal half-brother of Friderika Friedenthal', 'confidence': 'medium-high'},
]
ig['notes'] = 'Half-brother link is probable (medium-high), resting on his father’s name and the family setting; no record names the two as siblings. Mother’s name corrected to Katalin Braun (X234).'
_add_sources(ig, 'X234')

raf = _P('J_Rafael')
# rebuild Rafael story sentences mentioning Katalin
raf['summary'] = ('Grocer at Mucsi and retired merchant at Kecskemét; father of Friderika Friedenthal and (probably) of Ignác Friedenthal; husband '
                  'of Katalin Braun and then of Verona Goitein; died at Kecskemét on 15 November 1913.')
raf['story'] = [
    'Rafael Friedenthal was born about 1836 at Bonyhád, according to the Hőgyész family book, and worked as a szatócs (grocer) at Mucsi, Tolna '
    'County, and in 1880 as a Kaufmann (merchant) at Bátaszék, later as a kereskedő (merchant) at Kecskemét. He was named as Friderika’s father '
    'in her marriage entry of 3 November 1912 (Hőgyész entry no. 34).',
    'His death entry, Kecskemét civil death register 1913 no. 1028, records that he died on 15 November 1913, aged 77, a retired merchant living '
    'at Kecskemét, V. Kurucz körút (?) 9; it names his wife as Goitein Verona and his parents as the late Friedenthal Saul and the late Mandel '
    'Róza. The parents’ cell was first misread as “Lajos”; a 4× zoom reads Saul, and the Hőgyész family book independently gives his father as '
    'Saul Friedenthal but his mother as Helena Meisel (d. before 1880) — a conflict with Róza Mandel that is kept.',
    'He had been married first to Katalin Braun, who was dead by 1902; their son Ignác Friedenthal, born at Bátaszék on 25 July 1875, was a '
    'grocer in Kecskemét when he married Matilda Berger there on 4 November 1902, naming his father as Rafael Friedenthal of Mucsi and his '
    'mother as Braun Katalin (entry 344 re-read on a higher-resolution copy, correcting an earlier tentative reading). The '
    'identification of Ignác’s father with Friderika’s father is probable rather than absolute. The FamilySearch tree also gives Rafael and '
    'Katalin a son Samuel Friedenthal (b. 1866), whose 1905 New York State Census household and son Sidney’s 1922 Lucas County, Ohio marriage '
    '(naming Samuel Friedenthal and Sophia Katz) were viewed on original images — a tree link only, not added as a person. By 1880 Rafael had '
    'married Verona Goitein (23 May 1880 at Hőgyész per the Hőgyész family book and FamilySearch tree; the register has not been seen). The '
    'Milan CDEC archive describes Rafael as a wine producer with thirteen children and names two further children: Ermanno (Hermann) '
    'Friedenthal, born at Bátaszék on 10 March 1881, Chief Rabbi of Kecskemét and later of Milan (d. 26 September 1970), and Gabor Bano '
    'Friedenthal (b. 22 August 1888, d. 10 February 1964 at Zürich), probably the “Bano Gabor” arriving at New York in 1956. The Kecskemét '
    'Jewish cemetery index records Rafael Friedenthal, 1836–1913, plot 11/721 (Find a Grave 165661388).'
]
_drop_facts(raf, 'Wives', 'Children', 'Son Samuel (tree only)')
keep = [x for x in raf.get('facts', []) if x.get('label') not in ('Wives', 'Children')]
raf['facts'] = keep + [
    {'label': 'Wives', 'value': 'Katalin Braun (first, d. before 1902; 1902 entry 344 reads “Braun Katalin”); Verona Goitein (second)', 'confidence': 'high'},
    {'label': 'Children', 'value': 'Friderika (with Verona); Ignác (with Katalin Braun, probable); Ermanno (Hermann) and Gabor Bano Friedenthal (with Verona, per CDEC and FamilySearch tree); thirteen children in all per CDEC', 'confidence': 'medium-high'},
    {'label': 'Son Samuel (tree only)', 'value': 'FamilySearch profile G7LC-LYN lists Samuel Friedenthal (b. 1866) as son of Rafael and Katalin Braun; his 1905 New York State Census household (bookbinder, wife Sofia, children Sydney, Catharine, Ruth) and son Sidney’s 1922 Lucas County, Ohio marriage naming Samuel Friedenthal and Sophia Katz were viewed (X232, X233) — tree link only, not added as a person', 'confidence': 'low'},
]
raf['notes'] = ('Death entry (X112, re-read at 4× zoom X171) names wife Verona Goitein and parents Saul Friedenthal and Róza Mandel; the OFB (X170) gives '
                'father Saul but mother Helena Meisel (d. before 1880) — conflict kept. First wife Katalin Braun (1902 entry 344 re-read X234); Ignác '
                'is probably his son (half-brother of Friderika). Verona’s death in 1920 and the 1880 marriage are OFB/tree; the Kecskemét cemetery '
                'index (X180) records Rafael plot 11/721 and Verona plot 11/978. CDEC (X182) adds thirteen children, naming Ermanno and Gabor Bano. '
                'FamilySearch tree (X110) adds Samuel Friedenthal (b. 1866) with Katalin Braun — tree link only (X232/X233).')
_add_sources(raf, 'X232', 'X233', 'X234')

fri = _P('J_Friderica')
_set_fact(fri, 'Half-siblings', 'Ignác Friedenthal (paternal, son of Rafael and Katalin Braun, probable); Adolfine Rubin Taubmann (maternal, proved)', 'medium-high')
_add_sources(fri, 'X234')

# spouse name references across people
for p in people.values():
    for sp in p.get('spouses', []):
        if sp.get('id') == 'J_Natalia':
            sp['name'] = 'Katalin Braun'

# Gabor Bano
gab = _P('J_GaborBano')
gab['summary'] = ('Son of Rafael Friedenthal and Verona Goitein per the Milan CDEC archive and the FamilySearch tree; alternative name Gabor Bano; '
                  'married Alice Gruner; the same man is probably the Gabor Bano of the 1942 Old Man’s Draft card at 540 Park Avenue, New York '
                  '(born 22 August 1887 at Bátaszék, wife Alice Bano) and the 25 September 1956 Queen Elizabeth passenger with wife Alice; died at '
                  'Zürich on 10 February 1964.')
gab_story = list(gab.get('story', []))
if not any('Old Man' in s for s in gab_story):
    gab_story.insert(1, 'Two original images from his public FamilySearch profile add his New York years. A 1942 World War II Fourth Registration '
                        '(“Old Man’s Draft”) card records Gabor Bano, serial U 2023, at 540 Park Ave, N.Y., age 54, born 22 August 1887 at '
                        'Bátaszék, Hungary, retired (lumber industry), the person who will always know his address Alice Bano; the card’s 1887 '
                        'conflicts with CDEC’s 22 August 1888 (kept). On 25 September 1956 “Bano Gabor” (U.S. passport 523991) and “Bano Gruner A.” '
                        '(passport 523339) arrived at New York on the Queen Elizabeth from Southampton, listed as U.S. citizens — corroborating '
                        'naturalisation, certificate not read.')
gab['story'] = gab_story
_set_fact(gab, '1942 draft card', 'Gabor Bano, serial U 2023, 540 Park Ave, N.Y.; age 54; born 22 August 1887 Bátaszék, Hungary; retired (lumber industry); wife Alice Bano (original image viewed; year conflict 1887 vs CDEC 1888 kept)', 'high')
_set_fact(gab, '1956 arrival', 'Probably the “Bano Gabor” arriving at New York on 25 September 1956 on the Queen Elizabeth with “Bano Gruner A.”, U.S. passports 523991 / 523339 (original passenger list viewed)', 'medium')
_set_fact(gab, 'Birth-year conflict', '22 August 1887 on the 1942 draft card vs 22 August 1888 in CDEC and the FamilySearch tree — kept', 'medium')
_add_sources(gab, 'X231', 'X116')

# Ladislau Krausz — unresolved 1948 homonym
kra = _P('J_LadislauKrausz')
kra_story = list(kra.get('story', []))
if not any('Vulcania' in s for s in kra_story):
    kra_story.append('An Ancestry New York arrival index row lists a Ladislau Krausz, born about 1906, arriving on 11 February 1948 on the SS '
                     'Vulcania from “Haifa Naples” (image NYT715_7545-0828, not viewed). The name and approximate age fit Madeleine’s first husband, '
                     'but an April 1948 Új Kelet trade list places “Krausz László nőiszabó” (women’s tailor) in Nagyvárad/Oradea, so the passenger '
                     'may be another man. The record is an unresolved homonym and is not merged into this profile.')
kra['story'] = kra_story
kra['notes'] = kra.get('notes', '') + (' Unresolved homonym: Ladislau Krausz b. abt 1906 arrived New York 11 February 1948 on SS Vulcania from '
                                        'Haifa/Naples (Ancestry collection 7488 record 3023215639, image NYT715_7545-0828; index only, not viewed); '
                                        'conflicts with an April 1948 Oradea trade list placing “Krausz László” there — not merged. The 1960 “Marta '
                                        'Justus Hancock” naturalisation petition is probably a namesake and is not merged into J_Marta.')
_add_sources(kra, 'X236')

# ===========================================================================
# 6. Places — add Stockholm, Hamburg, Buchenwald, Marseille; update existing
# ===========================================================================
_new_places = [
    {'id': 'stockholm', 'name': 'Stockholm', 'modernName': 'Stockholm, Sweden',
     'lat': 59.3293, 'lng': 18.0686, 'dates': '1929–1953',
     'summary': 'Eivor’s birthplace (29 October 1929) and the couple’s home before emigration: the 1953 ICEM nominal roll names Alfred Schoenberger, furrier, Romanian citizen, and his Swedish wife Eivor at a Stockholm address before their 25 July 1953 sailing from Hamburg.',
     'history': 'The Arolsen Archives ICEM nominal roll (RefCode 8310760, original image) lists Alfred Schoenberger, born 31 March 1920 Oradea, a furrier and Romanian citizen, last resident in Stockholm at the address typed “Ivarholl-stroemsvege 32”; his Romanian passport 15711 was issued at Stockholm on 12 May 1952. Eivor, born 29 October 1929 at Stockholm, Lutheran, held Swedish passport HK 1284 issued there on 8 May 1953; their Brazilian visas 173 and 174 were issued at Stockholm on 19 May 1953. The Segerstedt genealogy gives Eivor’s parents as Rudolf Wilhelm Nilsson (1899–1982) and Sigrid Margareta “Greta” Renström (1898–1977). How and when Alfred reached Sweden from Oradea (probably in the post-war years) is still open; the negative pre-Brazil transit check of 25 December 2026 is partly resolved by this roll (X209). No Swedish grave was found for either of them.',
     'personIds': ['J_Eivor', 'J_Fredi'], 'eventIds': ['e_alfred_stockholm_passport_1952'], 'image': ''},
    {'id': 'hamburg', 'name': 'Hamburg', 'modernName': 'Hamburg, Germany',
     'lat': 53.5511, 'lng': 9.9937, 'dates': '1953',
     'summary': 'The German port from which Alfred Schoenberger and Eivor sailed on the MS “Charles Tellier” on 25 July 1953, in an ICEM PEP movement to Brazil with Santos as destination.',
     'history': 'The Arolsen Archives ICEM nominal roll (X209) headed “PEP MOVEMENT TO BRAZIL ON MS ‘CHARLES TELLIER’ — EX HAMBURG/GERMANY ON 25TH JULY 1953” names Alfred Schoenberger, furrier, Romanian citizen, last resident Stockholm, and his wife Eivor, with Brazilian visas issued at Stockholm in May 1953. Destination Santos; sponsor Nikolaus Schiller, c/o N. Schiller, Rua Barão de Itapetininga 221, São Paulo. The arrival at Santos is stated on the roll as destination and is not separately documented by an arrival record read.',
     'personIds': ['J_Fredi', 'J_Eivor'], 'eventIds': ['e_fredi_voyage_1953'], 'image': ''},
    {'id': 'buchenwald', 'name': 'Buchenwald', 'modernName': 'Buchenwald memorial, near Weimar, Thuringia, Germany',
     'lat': 51.0212, 'lng': 11.2481, 'dates': '1944–1945',
     'summary': 'KL Buchenwald near Weimar, where Jenő Schönberger arrived as prisoner 52484 on 17 June 1944 and died at Buchenwald-Wille on 9 February 1945 in an air raid, according to the Buchenwald deceased list, prisoner card and ITS certified extract.',
     'history': 'The Buchenwald deceased list (“HUNGARIAN”, red 222, p. 219) records “Schönberger Jeno — 52484 — 17.6.44 — Jew.p. — 18.5.91 Nagyvarad” with “(9.2.45 – ?)”; the prisoner card reads “624 / Bn 52484 SCHÖNBERGER, Jenő”; and the ITS certified extract states that “Der Schönberger Jenö … ist laut Totenbuch am 9.2.45 im KL. Buchenwald-Wille verstorben. Gef. Nr. 52484 (Tod dch. Luftangriff)”. Yad Vashem item 17492892 (Page of Testimony) gives the same date and place, “Wille”, 9 February 1945. The archive adds Buchenwald as a place on 26 December 2026 now that the camp and subcamp name are documented; “Wille” is not separately localised beyond the Buchenwald record.',
     'personIds': ['J_Jeno'], 'eventIds': ['e_jeno_buchenwald_1944', 'e_jeno_death_1945'], 'image': ''},
    {'id': 'marseille', 'name': 'Marseille', 'modernName': 'Marseille, Bouches-du-Rhône, France',
     'lat': 43.2965, 'lng': 5.3698, 'dates': '1949',
     'summary': 'The French port from which Janos, Lidia and Julianna Justus embarked on the S/S “Florida” on 3 April 1949 for Brazil, per an Arolsen Archives IRO/Paris nominal list.',
     'history': 'An Arolsen Archives nominal list (3.1.3.2, ObjId 81724559, original image) dated Paris 1 April 1949 is headed “LISTE NOMINATIVE DES REFUGIES DEVANT EMBARQUER SUR LE S/S ‘FLORIDA’ — DEPART DE MARSEILLE — PREVU POUR LE 3.4.1949 — A DESTINATION DU BRESIL — DELEGATION DE PARIS (JOINT)”. Rows 11–13 are JUSTUS Janos (Hungarian, male, b. 1 March 1920, visa 742), JUSTUS Lidia (b. 17 May 1920, visa 743) and JUSTUS Julianna (child, b. 6 November 1943). A stamp certifies that the passengers embarked on “FLORIDA” on 3 April 1949. This is the European departure record of the Brazilian Janos Justus family, alongside the later New York visits (1958–1961).',
     'personIds': ['J_Janos', 'J_Lidia'], 'eventIds': ['e_janos_florida_1949'], 'image': ''},
]
_existing_place_ids = {p['id'] for p in places}
for pl in _new_places:
    if pl['id'] not in _existing_place_ids:
        places.append(pl)

# --- Oradea ---
pl = _place('oradea')
pl['summary'] = ('The city where Madeleine (Magdolna) Schönberger was born on 2 September 1916 (entry 931, Templomtér 13), where her sister Gabriella '
                 'was born on 18 April 1918 (entry 385, Szacsvay u. 10), where their parents married in 1914 (entry 141), where Madeleine married '
                 'Ladislau Krausz in 1935 and survived the Holocaust with her daughter Marta; and the birthplace recorded for Fredi/Alfred '
                 'Schönberger (31 March 1920), who left Europe via Stockholm and Hamburg for Brazil in 1953.')
pl['history'] = pl.get('history', '') + (' The 26 December 2026 strategy pass adds the Arolsen ICEM nominal roll of 25 July 1953 (X209), which '
    'records Alfred Schoenberger, born 31 March 1920 at Oradea, furrier, Romanian citizen, last resident in Stockholm, and his wife Eivor b. '
    '29 October 1929 Stockholm, sailing from Hamburg on the MS Charles Tellier for Santos, with Nikolaus Schiller as sponsor. His 1920 Oradea '
    'birth entry (book BH-F-00032-01509-00062) and the Oradea Jewish community registers 00765/00786/00805 remain not digitised (X165); no '
    'record read uses the name Fredi or names Jenő and Janka as his parents directly, so the identification is probable-high (B+), not proved. '
    'Jenő Schönberger’s death is now documented from Buchenwald originals (X210–X212): prisoner 52484, arrived 17 June 1944, died 9 February '
    '1945 at KL Buchenwald-Wille in an air raid, corroborating Yad Vashem 17492892. Yad Vashem 12611449 (“Magda Schönberger”, b. 1918, mother '
    'Hani née Berger) is a 1945 Romanian deportation-list entry, best read as Madeleine with a birth-year error, not proof and not a death list.')
pl['personIds'] = list(dict.fromkeys(list(pl.get('personIds', [])) + ['J_Fredi', 'J_Eivor', 'J_Jeno']))
pl['eventIds'] = list(dict.fromkeys(list(pl.get('eventIds', [])) + ['e_fredi_birth', 'e_jeno_death_1945']))

# --- Belém ---
pl = _place('belem')
pl['summary'] = ('Pará state capital where Alfredo Schönberger and Eivor Nilsson were married in 1953 (Segerstedt only; the July 1953 ICEM roll '
                 'already calls her his wife), where Eivor’s estate was inventoried (TJPA 0017693-56.2001.8.14.0301, 2011–2014), where the couple '
                 'were partners in the Camexim fishing and import-export company (CNPJ open data, 1991–1996), and where Eivor is said to have died '
                 'on 20 March 2001 (Segerstedt only; no civil death record read).')
pl['history'] = pl.get('history', '') + (' The 26 December 2026 Brazil strategy pass found Eivor’s Belém inventory (TJPA, 8ª Vara Cível da '
    'Capital, process 0017693-56.2001.8.14.0301, DJPA 2011–2014): the heirs named are Alfred Schonberger and their three children (names withheld '
    'in this archive); the children renounced their shares, and by sentence of 8 May 2012 (republished 25 September 2012, correcting the date '
    'from 22 October 2011) the estate passed to Alfred except apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo; the formal '
    'de partilha was homologated on 28 April 2014. The process number was opened in 2001; the excerpts read do not print Eivor’s exact date of '
    'death, so 20 March 2001 remains Segerstedt-only. The Camexim CNPJ record (X220) gives the address Estrada do Tapanã 339, Icoaraci, Belém, '
    'CEP 66825-010, partners Alfred Schonberger (sócio-administrador from 20/11/1991, age band 80+), Eivor Teresia Margareta Schonberger (from '
    '26/01/1996, 80+) and Pedro Ferreira da Cunha (from 25/02/1999, 71–80); inapta 6 November 2018 for omitted declarations — an administrative '
    'status, not a death record. A labour execution (TRT-8 0001713-84.2015.5.08.0018) names Camexim and the Schonbergers, and a Belém IPTU '
    'property (seq. 191911) is recorded in Alfred’s name (X221). The marriage record, Eivor’s civil death record and a burial record have still '
    'not been found: the Pará civil-registration collection is login-gated, and Belém municipal and Jewish cemeteries have no public online name '
    'index.')
pl['personIds'] = list(dict.fromkeys(list(pl.get('personIds', [])) + ['J_Eivor', 'J_Fredi']))
pl['eventIds'] = list(dict.fromkeys(list(pl.get('eventIds', [])) + ['e_fredi_marriage_1953', 'e_eivor_death_2001', 'e_eivor_inventory_2012']))

# --- São Paulo ---
pl = _place('sao_paulo')
pl['summary'] = ('Brazilian home of János “Jano” Justus and Lídia Weiß; birthplace of Roberto Justus (1955); burial place of Lídia (2005) and János '
                 '(2013) at the Cemitério Israelita do Butantã. Also the city where Alfred and Eivor Schonberger lived at Largo do Paissandu 72, '
                 '24º andar (1969–1972) and were partners in Artesanato Merk S/A; where the state archive indexes their foreigner-registration '
                 'cards; where an Alfredo Schönberger published numismatic articles in 2002–2004; and where the Itu-region court alvará records '
                 'Alfred’s death on 12 July 2013 (place of death not stated).')
pl['history'] = pl.get('history', '') + (' The 26 December 2026 strategy pass adds: the DOSP gazettes of 23 August 1969 and 6 April 1972 place '
    'Alfred and Eivor Schonberger at Largo do Paissandu 72, 24º andar, São Paulo, as partners/directors of Artesanato Merk S/A Indústria e '
    'Comércio, Rua Conselheiro João Alfredo 500, São Paulo (CNPJ 63.060.669/0001-99, opened 3 March 1971, baixada 31 December 2008), beside '
    'Nikolaus and Magda Schiller; Eivor is “sueca” with R.E. 1.816.159 and Alfred “brasileiro” in 1972, implying naturalisation between 1953 and '
    '1972 (a lead, not proved). The family’s São Paulo property includes apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310 (excluded '
    'from Eivor’s estate in the Belém inventory), and the Atibaia house at Rua Arco Íris 14, Jardim Imperial (IPTU lists 2011–2013; municipal '
    'tax execution 1504224-88.2022.8.26.0048 against “Alfred Schonberger - Espolio”, DJSP 21/10/2022 p. 840); Juquitiba lots and the Nalle Nil '
    'toy factory at Itapecerica da Serra (CNPJ 45.233.483/0001-02, 1980–2008) are recorded in X219/X221. Alfred died on 12 July 2013 per the '
    'TJSP Itu alvará sentence (X213); the sentence gives no place of death or burial. The four São Paulo Chevra Kadisha cemeteries have no '
    'Schonberger burial and the SNB Boletim articles remain probably his, not proved.')
pl['personIds'] = list(dict.fromkeys(list(pl.get('personIds', [])) + ['J_Fredi', 'J_Eivor']))
pl['eventIds'] = list(dict.fromkeys(list(pl.get('eventIds', [])) + ['e_alfred_resp_1953', 'e_fredi_sao_paulo_1969_1972', 'e_snb_article_2002', 'e_snb_articles_2004']))

# --- Rio de Janeiro ---
pl = _place('rio_de_janeiro')
pl['history'] = pl.get('history', '') + (' The 26 December 2026 Europe pass found the ICEM nominal roll (X209) for the same sailing: Alfred '
    'Schoenberger and Eivor left Hamburg on the MS Charles Tellier on 25 July 1953 for Santos, which anchors the Rio index’s 1953 arrival year '
    'to a documented departure. Madeleine’s 1961 Rio card (arrival 1961, relatives Eugene and Johanna) is still best read as a visit to her '
    'brother, not emigration.')
pl['personIds'] = list(dict.fromkeys(list(pl.get('personIds', [])) + ['J_Fredi', 'J_Madeleine']))

# --- New York ---
pl = _place('new_york')
pl['summary'] = ('Where the Justus family arrived in 1948 (Magdalena and Marta on 31 January 1948 from Rome; George on 18 June 1948 from Geneva — '
                 'index rows that look like air arrivals), where son Peter was born in Manhattan on 6 March 1948 (birth certificate index 8621), '
                 'where Gábor Bánó registered for the 1942 Old Man’s Draft and Samuel Friedenthal lived in 1905, and the 1956 arrival of “Bano '
                 'Gabor” (probably Gabor Friedenthal Bano).')
pl['history'] = pl.get('history', '') + (' The 26 December 2026 Justus strategy pass dates the 1948 arrivals: Magdalena and Marta Justus arrived '
    'at New York on 31 January 1948 from Rome (image NYT715_7540-0729) and George Justus on 18 June 1948 from Geneva (image NYT715_7616-0433); '
    'both images contain 5–10 passengers from inland cities with no ship name, the format of aircraft manifests (grade B interpretation; images '
    'not viewed). Peter Gabor Justus was born in Manhattan on 6 March 1948 (New York City birth index certificate 8621, index only) — five weeks '
    'after his mother and sister’s indexed arrival and three months before his father’s; both facts are kept, not resolved. The Arolsen Justus '
    'Georges b. 1895 Pécs is a separate record; no 1895-born Georges appears in the 1948 New York index. The 1953 naturalisation petitions were '
    'filed at Seattle, not New York. Original New York images viewed: Gábor Bánó’s 1942 Old Man’s Draft card at 540 Park Ave (X231), the 1905 '
    'New York State Census household of Samuel Freidenthal in Manhattan (X232) and the 1956 Queen Elizabeth passenger list of “Bano Gabor” and '
    '“Bano Gruner A.” (X116).')
pl['personIds'] = list(dict.fromkeys(list(pl.get('personIds', [])) + ['J_Madeleine', 'J_Marta', 'J_George', 'J_Peter', 'J_GaborBano']))
pl['eventIds'] = list(dict.fromkeys(list(pl.get('eventIds', [])) + ['e_justus_arrival_1948', 'e_george_arrival_1948', 'e_peter_birth_1948', 'e_gabor_bano_draft_1942', 'e_samuel_friedenthal_census_1905']))

# --- Seattle ---
pl = _place('seattle')
pl['history'] = pl.get('history', '') + (' The 26 December 2026 Justus strategy pass adds the 1953–1954 naturalisation: Madeleine Joan Justus '
    'and George Robert Justus petitioned on 5 November 1953 at Seattle and took the oath on 15 February 1954 (Ancestry Washington petitions '
    'index, X227; George’s certificate 7165452); their petitions list the children Peter Gabor Justus and Martha Eva Justus Krauss / Martha Eva '
    'Justus. Marta Justus Foldi died on 1 December 2009 and is buried at Washington Memorial Park, SeaTac (full Bonney-Watson obituary, X228). '
    'A separate “Marta Justus Hancock” naturalisation petition of 11 March 1960 (oath 18 April 1960, Seattle) is probably a namesake and is not '
    'merged — an open question.')
pl['personIds'] = list(dict.fromkeys(list(pl.get('personIds', [])) + ['J_Madeleine', 'J_George', 'J_Peter', 'J_Marta', 'J_Robert']))
pl['eventIds'] = list(dict.fromkeys(list(pl.get('eventIds', [])) + ['e_justus_naturalization_1954', 'e_marta_death']))

# ===========================================================================
# 7. Artifacts — 11 new (images created by tools/make_strat_dec26_c1_assets.py)
# ===========================================================================
_existing_artifact_ids = {a['id'] for a in artifacts}
_new_artifacts = [
    {'id': 'a_icem_charles_tellier_1953', 'title': 'Arolsen Archives ICEM nominal roll — MS “Charles Tellier”, ex Hamburg 25 July 1953: entries 3–4, Alfred and Eivor Schoenberger, destination Santos, sponsor Nikolaus Schiller',
     'date': '25 July 1953; original image read 26 December 2026', 'place': 'Hamburg / Santos', 'kind': 'record',
     'image': 'assets/docs/icem_charles_tellier_1953_alfred_eivor.jpg', 'thumb': 'assets/thumbs/icem_charles_tellier_1953_alfred_eivor.jpg',
     'personIds': ['J_Fredi', 'J_Eivor'], 'sourceId': 'X209',
     'transcription': 'Heading: THE INTERGOVERNMENTAL COMMITTEE FOR EUROPEAN MIGRATION — PEP MOVEMENT TO BRAZIL ON MS “CHARLES TELLIER” — EX HAMBURG/GERMANY ON 25TH JULY 1953 — SOUTH AMERICA NO. 2 — BRAZIL NO. 3 — PEP CASES. Entry 3: SCHOENBERGER, Alfred — Roum/Swed.-Stockholm, Ivarholl-stroemsvege 32; Hebr; M/HF; M; 31.3.20; 33; Roum/Oradea; Furrier; passport a) 15711 b) —; issued 12.5.52 Stockholm; visa 173 issued 19.5.53 Stockholm; zone SWEDEN. Entry 4: [Schoenberger] Eivor — Swed/Stockholm, Ivarholl-stroemsvege 32; Luth; M/FU; F; 29.10.29; 23; Swed./Stockholm; Housew.; passport a) HK 1284 b) —; issued 8.5.53 Stockholm; visa 174 issued 19.5.53 Stockholm; zone SWEDEN. Port of Destination: Santos. Sponsor: Nikolaus SCHILLER. Destin.: c/o N. Schiller, Rua Barao de Itapetininga 221, Sao Paulo.',
     'translation': '', 'language': 'English (typed form)',
     'context': 'Arolsen Archives 3.1.3.2 DE II a, RefCode 8310760, document 81733007 (image 001.jpg). The crop stacks the typed header and the two entries with destination and sponsor. It is the first primary record naming Fredi as Alfred with exact birth date and place Oradea, his occupation, Romanian citizenship and Stockholm residence, and documenting the 1953 voyage.',
     'credit': 'Arolsen Archives — International Center on Nazi Persecution; research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_22752/.', 'featured': True},
    {'id': 'a_buchenwald_jeno_prisoner_card', 'title': 'Buchenwald prisoner card of Jenő Schönberger — “624 / Bn 52484 SCHÖNBERGER, Jenő”',
     'date': 'Buchenwald 1944–1945; image read 26 December 2026', 'place': 'Buchenwald', 'kind': 'record',
     'image': 'assets/docs/buchenwald_jeno_prisoner_card.jpg', 'thumb': 'assets/thumbs/buchenwald_jeno_prisoner_card.jpg',
     'personIds': ['J_Jeno'], 'sourceId': 'X210',
     'transcription': '624 / Bn 52484 SCHÖNBERGER, Jenő',
     'translation': '', 'language': 'German (handwritten card)',
     'context': 'Arolsen Archives 1.1.5.7 “Cards with numbers from 1”, DescId 1108474, ObjId 9681464. No birthplace or parents are stated on the card; the prisoner number 52484 links it to the deceased list and the ITS extract.',
     'credit': 'Arolsen Archives; research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_obj_9681464/.', 'featured': False},
    {'id': 'a_buchenwald_jeno_deceased_list_its', 'title': 'Buchenwald deceased list (“HUNGARIAN”, red 222) and ITS certified extract for Jenő Schönberger, prisoner 52484 — arrived 17 June 1944, died 9 February 1945 at KL Buchenwald-Wille in an air raid',
     'date': 'list compiled 1945; ITS extract post-war; images read 26 December 2026', 'place': 'Buchenwald', 'kind': 'record',
     'image': 'assets/docs/buchenwald_jeno_deceased_list_its.jpg', 'thumb': 'assets/thumbs/buchenwald_jeno_deceased_list_its.jpg',
     'personIds': ['J_Jeno'], 'sourceId': 'X211',
     'transcription': 'Deceased list (“HUNGARIAN”, red 222): “Schönberger Jeno — 52484 — 17.6.44 — Jew.p. — 18.5.91 Nagyvarad” with “(9.2.45 – ?)”. ITS certified extract: “Der Schönberger Jenö geboren am ? in ? Wohnort U. Jude ist laut Totenbuch am 9.2.45 im KL. Buchenwald-Wille verstorben. Gef. Nr. 52484 (Tod dch. Luftangriff).” Red stamp 250. “Extrait certifié exact du registre des décès du C.C. de Buchenwald dont l’original se trouve VVN de Berlin — Administrateur KLEIN, Chef du Service des Personnes Déplacées, Secrétariat de BERLIN.”',
     'translation': 'Deceased list: Schönberger Jenő, prisoner 52484, arrived 17 June 1944, Jewish, born 18 May 1891 Nagyvárad, died 9 February 1945. ITS extract: “The Schönberger Jenő … according to the death book died on 9 February 1945 in KL Buchenwald-Wille. Prisoner no. 52484 (death by air raid).”',
     'language': 'German (typed and printed form)',
     'context': 'Arolsen Archives: deceased list 1.1.5.1 “List Material Buchenwald”, DescId 2606, ObjId 5351028 (crop of the Schönberger row); ITS certified extract from “Register of deceased prisoners in CC Buchenwald, A–Z”, DescId 228056, ObjId 5354171. Yad Vashem 17492892 gives the same death date and place.',
     'credit': 'Arolsen Archives; research/schonberger/strat_dec26_fredi_europe_evidence/arolsen_obj_5351028/ and arolsen_obj_5354171/.', 'featured': True},
    {'id': 'a_tjsp_itu_alvara_2017', 'title': 'TJSP Foro de Itu/SP, Alvará Judicial 1004177-15.2017.8.26.0286 — sentence of 11 September 2017: Alfred Schonberger died 12 July 2013 (typeset transcript plate; names of the three living children withheld)',
     'date': 'sentence 11 September 2017; DJSP 15/09/2017 p. 601', 'place': 'Itu, São Paulo, Brazil', 'kind': 'document plate',
     'image': 'assets/docs/tjsp_itu_alvara_2017_transcript_plate.jpg', 'thumb': 'assets/thumbs/tjsp_itu_alvara_2017_transcript_plate.jpg',
     'personIds': ['J_Fredi', 'J_Eivor'], 'sourceId': 'X213',
     'transcription': 'Tribunal de Justiça do Estado de São Paulo — Foro de Itu/SP — Alvará Judicial (Lei 6858/80 — Levantamento de Valor), process 1004177-15.2017.8.26.0286. Sentence by Judge Andrea Leme Luchini, Itu, 11 September 2017; DJSP 15/09/2017, Judicial – 1ª Instância – Interior – Parte II, p. 601. “[name withheld] requer a expedição de ALVARÁ JUDICIAL para levantamento de valores residuais de benefícios previdenciários existentes em nome de seu genitor Alfred Schonberger, falecido em 12 de julho de 2013. … o Sr. Alfred Schonberger, era titular dos benefícios previdenciários de aposentadoria por idade (NB 41-079599608-0) e pensão por morte (NB 21-120224861-3) … Em razão de seu falecimento (certidão de óbito pgs. 17), o de cujus deixou três filhos maiores de idade [names withheld].”',
     'translation': '[Name withheld] requests a judicial authorisation to withdraw residual social-security benefits in the name of her father Alfred Schonberger, deceased on 12 July 2013. … Mr Alfred Schonberger held old-age retirement benefit NB 41-079599608-0 and survivor pension NB 21-120224861-3. … Owing to his death (death certificate, case pp. 17), the deceased left three adult children [names withheld].',
     'language': 'Portuguese (official court sentence; English translation)',
     'context': 'Typeset transcript plate created for this archive from the public sentence transcript (JusBrasil inteiro teor; DJSP page). It is NOT a screenshot or scan of the court page; the original court document was not downloaded. The sentence recites the death certificate (case p. 17, not viewed) and says nothing about the place of death or burial. The names of the three living children are redacted here and never published in this archive.',
     'credit': 'Tribunal de Justiça do Estado de São Paulo / JusBrasil Diários, DJSP 15/09/2017 p. 601; typeset transcript plate from research/schonberger/strat_dec26_fredi_brazil_evidence/KEY_tjsp_itu_alvara_2017_sentence.txt.', 'featured': True},
    {'id': 'a_tjpa_eivor_inventory_2011_2014', 'title': 'TJPA 8ª Vara Cível, Belém — inventory 0017693-56.2001.8.14.0301 of Eivor Schonberger, DJPA 2011–2014: children renounced, estate to Alfred except apartment 91 Ed. Dina Claire (typeset transcript plate; children’s names withheld)',
     'date': 'inventory 2011–2014; sentence 8 May 2012 (republished 25 September 2012); formal de partilha homologated 28 April 2014', 'place': 'Belém, Pará, Brazil', 'kind': 'document plate',
     'image': 'assets/docs/tjpa_eivor_inventory_2011_2014_transcript_plate.jpg', 'thumb': 'assets/thumbs/tjpa_eivor_inventory_2011_2014_transcript_plate.jpg',
     'personIds': ['J_Eivor', 'J_Fredi'], 'sourceId': 'X214',
     'transcription': 'Tribunal de Justiça do Estado do Pará, 8ª Vara Cível da Capital, Belém — Ação de Inventário, process 0017693-56.2001.8.14.0301, inventariada Eivor Teresia Margareta Schonberger. DJPA 10/06/2011 p. 132; 25/11/2011 p. 131; 14/05/2012 p. 155; 25/09/2012 p. 278; 04/12/2012 p. 202; 28/04/2014 p. 235. 10/06/2011: “Exclua-se do rol dos bens partilháveis o imóvel localizado na rua Haddock Lobo n.º 1.310, apartamento 91 do Ed. ‘Dina Claire’ (São Paulo)…” 25/11/2011: hearing set for 06/12/2011 to sign the Termo de Renuncia à Herança. Sentence (republished 25/09/2012): “Trata-se de Ação de Inventário movida pelos herdeiros Alfred Schonberger [e os três filhos, nomes omitidos] dos bens deixados por Eivor Teresia Margareta Schonberger. Os filhos da falecida renunciaram seus quinhões … atribuindo ao herdeiro Alfred Schonberger, a totalidade dos bens do espólio enumerados às fls. 112/113, excluindo-se o apartamento nº 91, localizado no Edifício ‘Dina Claire’, na Rua Haddock Lobo, na cidade de São Paulo…” 04/12/2012: “Expeça-se o formal de partilha…”; 28/04/2014: “homologo o formal de partilha retificado.”',
     'translation': 'Inventory opened in Belém: the estate of Eivor Teresia Margareta Schonberger. The heirs named are Alfred Schonberger and the three children (names withheld); the children renounced their shares; the sentence of 8 May 2012 (republished 25 September 2012) assigned the whole estate to Alfred Schonberger except apartment 91, Ed. “Dina Claire”, Rua Haddock Lobo, São Paulo; the formal partition was homologated on 28 April 2014.',
     'language': 'Portuguese (official gazette transcript; English translation)',
     'context': 'Typeset transcript plate created for this archive from the DJPA excerpts in research/schonberger/strat_dec26_fredi_brazil_evidence/KEY_djpa_eivor_inventory_2011-2014.txt; not a screenshot. The excerpts do not print Eivor’s exact death date (20 March 2001 remains Segerstedt-only) or the place of death. Children’s names are redacted and never published in this archive.',
     'credit': 'Diário de Justiça do Estado do Pará (DJPA) via JusBrasil Diários, 2011–2014; typeset transcript plate.', 'featured': False},
    {'id': 'a_dosp_1969_1972_paissandu_merck', 'title': 'DOSP 23 August 1969 p. 30 and 6 April 1972 p. 15 — Alfred and Eivor Schonberger at Largo do Paissandu 72, 24º andar and partners in Artesanato Merk S/A (typeset transcript plate)',
     'date': '23 August 1969; 6 April 1972', 'place': 'São Paulo, Brazil', 'kind': 'document plate',
     'image': 'assets/docs/dosp_1969_1972_paissandu_merck_transcript_plate.jpg', 'thumb': 'assets/thumbs/dosp_1969_1972_paissandu_merck_transcript_plate.jpg',
     'personIds': ['J_Fredi', 'J_Eivor'], 'sourceId': 'X216',
     'transcription': 'DOSP 23 August 1969, Ineditoriais p. 30: Artesanato Merk S/A Indústria e Comércio, Rua Conselheiro João Alfredo 500, São Paulo; Alfred and Eivor Schonberger at Largo do Paissandu 72, 24º andar, São Paulo; Alfred “brasileiro, casado, industrial”; Eivor “sueca”, Carteira Modelo 19 / R.E. 1.816.159. DOSP 6 April 1972, Ineditoriais p. 15: assembly of ARTESANATO MERK S/A INDÚSTRIA E COMÉRCIO (formerly Artesanato Merk Ltda), Rua Conselheiro João Alfredo 500, São Paulo; partners named: José Ruiz Requena, Dirce Fernandes Requena, Nikolaus Schiller (Rua Frei Caneca 1332, apto 42), Magda Schiller (same address), Alfred Schonberger, Eivor Terezia Margaretta Schonberger, Francisco José de Albuquerque Cabral; residence of both Alfred and Eivor: Largo do Paissandu, 72, 24º andar, São Paulo; Eivor “SUECA, com permanência legal no país pela Carteira Modelo 19 nº RG 1.816.159”; Alfred “BRASILEIRO”.',
     'translation': 'Official state gazette notices naming Alfred and Eivor Schonberger as partners in Artesanato Merk S/A and residents at Largo do Paissandu 72, 24th floor, São Paulo; Eivor is recorded as Swedish with foreigner card R.E. 1.816.159, Alfred as Brazilian in 1972 (a naturalisation lead).',
     'language': 'Portuguese (official gazette OCR; English translation)',
     'context': 'Typeset transcript plate from the DOSP OCR excerpts in research/schonberger/strat_dec26_fredi_brazil_evidence/KEY_dosp_1969_1972_company_and_address.txt; the 1969 OCR is partly garbled, and the 1972 notice is clearer. Not a screenshot. Naturalisation between 1953 and 1972 is a lead only; the 1920s/1950s naturalisation record was not read.',
     'credit': 'Diário Oficial do Estado de São Paulo (DOSP) via JusBrasil Diários; typeset transcript plate.', 'featured': False},
    {'id': 'a_gabor_bano_draft_1942', 'title': 'World War II Fourth Registration (“Old Man’s Draft”) card, 1942 — Gabor Bano, 540 Park Ave, New York; born 22 August 1887 Bátaszék; wife Alice Bano',
     'date': '1942; image viewed 26 December 2026', 'place': 'New York City', 'kind': 'record',
     'image': 'assets/docs/gabor_bano_draft_1942.jpg', 'thumb': 'assets/thumbs/gabor_bano_draft_1942.jpg',
     'personIds': ['J_GaborBano'], 'sourceId': 'X231',
     'transcription': 'Registration Card — (Men born on or after April 28, 1877 and on or before February 16, 1897); Serial Number U 2023; Name: Gabor Bano; Residence: 540 Park Ave, N.Y., N.Y.; Mailing address same; Telephone Regent 7-1976; Age 54; Date of birth August 22–1887; Place of birth Bátaszék, Hungary; Person who will always know your address: Alice Bano, 540 Park Ave, N.Y.; Employer: “Retired (Lumber industry)”; signed Gabor Bano.',
     'translation': '', 'language': 'English (printed form, handwritten entries)',
     'context': 'FamilySearch public ancestor profile L1LG-B9M (“Gabor Friedenthal Bano”), attached source image (United States World War II Draft Registration Cards, 1942, ark XRP6-X6F). Identity with Gabor Bano Friedenthal (CDEC b. 22 August 1888) is probable; the card’s 1887 birth year conflicts with CDEC’s 1888 and the conflict is kept.',
     'credit': 'FamilySearch / U.S. World War II Draft Registration Cards; research/justus/strat_dec26_justus_evidence/fs_sources/L1LG-B9M_i0_gabor_bano_wwii_draft_1942.jpg.', 'featured': True},
    {'id': 'a_gabor_bano_queen_elizabeth_1956', 'title': 'Passenger list, s.s. Queen Elizabeth, Southampton 20 September 1956, arriving New York 25 September 1956 — lines 11–12: “Bano Gabor” (U.S. passport 523991) and “Bano Gruner A.” (523339)',
     'date': 'arrival 25 September 1956; image viewed 26 December 2026', 'place': 'New York City', 'kind': 'record',
     'image': 'assets/docs/gabor_bano_queen_elizabeth_1956.jpg', 'thumb': 'assets/thumbs/gabor_bano_queen_elizabeth_1956.jpg',
     'personIds': ['J_GaborBano'], 'sourceId': 'X116',
     'transcription': 'LIST OF IN-BOUND PASSENGERS (United States Citizens and Nationals), List No. 341; s.s. “QUEEN ELIZABETH”, from SOUTHAMPTON, 20th SEPT. 1956, arriving NEW YORK, 25th SEPT. 1956. Line 11: BANO GABOR, 540 PARK AVENUE, NEW YORK 21, N.Y., U.S. Passport 523991, HUNGARY, baggage 8. Line 12: BANO GRUNER A., address as above, U.S. Passport 523339, HUNGARY.',
     'translation': '', 'language': 'English (printed passenger list)',
     'context': 'FamilySearch public ancestor profile L1LG-B9M image i/2 (New York passenger and crew lists). The 1942 draft card (X231) gives the same address and names Alice Bano as his wife. Both travelled as U.S. citizens in 1956; the naturalisation certificate was not read.',
     'credit': 'FamilySearch; research/justus/strat_dec26_justus_evidence/fs_sources/L1LG-B9M_i2_gabor_bano_ny_passenger_list.jpg.', 'featured': False},
    {'id': 'a_samuel_friedenthal_census_1905', 'title': '1905 New York State Census, Manhattan, Assembly District 30, ED 1 — Samuel Freidenthal (bookbinder, 39, 22 years in US), wife Sofia, children Sydney, Catharine and Ruth',
     'date': '1 June 1905; image viewed 26 December 2026', 'place': 'New York City', 'kind': 'record',
     'image': 'assets/docs/samuel_friedenthal_census_1905.jpg', 'thumb': 'assets/thumbs/samuel_friedenthal_census_1905.jpg',
     'personIds': ['J_Rafael', 'J_Natalia'], 'sourceId': 'X232',
     'transcription': 'Enumeration of the Inhabitants living in the Assembly District 30, County of New York, State of New York, on June 1, 1905. Household: Freidenthal, Samuel — head, W, M, 39, Germany, 22 years in US, alien, bookbinder; Sofia — wife, 29, Hungary, 8 years US; Sydney — son, 8, US; Catharine — daughter, 5, US; Ruth — daughter, 9/12, US.',
     'translation': '', 'language': 'English (manuscript census)',
     'context': 'FamilySearch public ancestor profile G7LC-LYN, attached image (New York State Census, 1905, ark SPN9-XVV), pp. 10–11. The FamilySearch tree describes Samuel (b. 1866) as a son of Rafael Friedenthal and Katalin Braun; that link is tree-only, so Samuel is not added as a person, and the artifact is linked to Rafael and Katalin as a research context.',
     'credit': 'FamilySearch; research/justus/strat_dec26_justus_evidence/fs_sources/G7LC-LYN_i0_Samuel_Freidenthal_New_York_State_Census_1905_.jpg.', 'featured': False},
    {'id': 'a_sidney_friedenthal_marriage_1922', 'title': 'Lucas County, Ohio marriage record, 1922 — Sidney Friedenthal (born New York; father Samuel Friedenthal, mother Sophia Katz) and Hylda Michael',
     'date': 'application 18 February 1922; married 23 July 1922; image viewed 26 December 2026', 'place': 'Lucas County, Ohio', 'kind': 'record',
     'image': 'assets/docs/sidney_friedenthal_marriage_1922.jpg', 'thumb': 'assets/thumbs/sidney_friedenthal_marriage_1922.jpg',
     'personIds': ['J_Rafael', 'J_Natalia'], 'sourceId': 'X233',
     'transcription': 'Marriage Record, Lucas County, Ohio, register pp. 64–65, application no. 14980: Sidney Friedenthal, age 24 on 18 February 1922, residence New York, birthplace New York, occupation salesman, father Samuel Friedenthal, mother Sophia Katz; Hylda Michael, age 21 on 5 October 1921, birthplace Toledo, Ohio, father [J?] Michael, mother Anna Schwartz; married 23 July 1922.',
     'translation': '', 'language': 'English (printed register, handwritten entries)',
     'context': 'FamilySearch public ancestor profile G7LC-LYN image i/2 (Ohio, County Marriages, 1789–2016, ark 2Q4M-8TD). Names Sidney’s parents as Samuel Friedenthal and Sophia Katz — independent of the FamilySearch tree’s naming of Samuel as a son of Rafael and Katalin Braun. Some small given-name letters are uncertain.',
     'credit': 'FamilySearch; research/justus/strat_dec26_justus_evidence/fs_sources/G7LC-LYN_i2_Samuel_Freidenthal_in_entry_for_Sidney_Friedenthal_and_Hylda.jpg.', 'featured': False},
    {'id': 'a_braun_katalin_1902_marriage_entry344', 'title': 'Kecskemét marriage register 1902, entry no. 344 — “néhai Friedenthal Rafaelné született Braun Katalin”: Ignác Friedenthal’s mother is Katalin Braun',
     'date': 'entry 4 November 1902; re-read 26 December 2026', 'place': 'Kecskemét, Hungary', 'kind': 'record',
     'image': 'assets/docs/braun_katalin_1902_entry344.jpg', 'thumb': 'assets/thumbs/braun_katalin_1902_entry344.jpg',
     'personIds': ['J_Ignac', 'J_Natalia', 'J_Rafael'], 'sourceId': 'X234',
     'transcription': 'Entry number: “344. szám”. Parents’ cell: “családi és utóneve: Friedenthal Rafael … családi és utóneve: néhai Friedenthal Rafaelné született Braun Katalin” — the late wife of Rafael Friedenthal, née Katalin Braun.',
     'translation': 'Entry no. 344: groom’s father Friedenthal Rafael; groom’s mother the late wife of Rafael Friedenthal, née Katalin Braun.',
     'language': 'Hungarian (civil register manuscript)',
     'context': 'FamilySearch public ancestor profiles 9WYH-M14 (Braun Katalin) and L1LG-VHY (Rafael Friedenthal), higher-resolution register image re-read 26 December 2026. The crop stacks the entry number and the cursive name; Katalin agrees with the FamilySearch index/profile and family naming; the earlier tentative reading is corrected throughout the archive.',
     'credit': 'FamilySearch; research/justus/strat_dec26_justus_evidence/crop_9WYH_i1_entry_number_zoom.jpg and crop_9WYH_i1_braun_name_2x.jpg.', 'featured': True},
]
for a in _new_artifacts:
    if a['id'] not in _existing_artifact_ids:
        artifacts.append(a)

# ===========================================================================
# 8. Events — update existing and add 15 dated events
# ===========================================================================
_set_event('e_fredi_birth',
    body='Alfredo (Alfred) Schönberger — remembered as Fredi and identified as probable-high with the family’s Fredi — is born at Oradea (Nagyvárad) on 31 March 1920, according to the Arolsen ICEM nominal roll (X209: “SCHOENBERGER, Alfred ... 31.3.20 ... Roum/Oradea”), the Segerstedt genealogy and the Rio de Janeiro immigration-card index (“Alfred Schõnberger”, born 31 March 1920 at “Orada Romania”). The Oradea birth register book BH-F-00032-01509-00062 (1919–1920) is still catalogued but not digitised, and no index entry for Alfred/Alfréd/Fredi exists; the Oradea Jewish community birth register is also not digitised. The read registers make his parents probably Jenő Schönberger (b. 18 May 1891, Sámuel Schönberger & Johanna Bleier) and Hani/Jani/Janka Berger (b. 4 April 1890, Salamon Berger & Regina Leitmann) — Hani Berger in the APESP index. No single record uses the name Fredi or names him as their son; identification remains probable, not proved.',
    sourceIds=['X209', 'X137', 'X147', 'X132', 'X165', 'X160', 'X161', 'X162', 'X166'],
    personIds=['J_Fredi', 'J_Jeno', 'J_Janka'], image='assets/docs/icem_charles_tellier_1953_alfred_eivor.jpg',
    confidence='medium-high', confidenceLevel='medium-high')
_set_event('e_fredi_marriage_1953',
    title='Alfredo Schönberger marries Eivor Nilsson at Belém (Segerstedt; ICEM roll already calls her his wife)',
    body='The Segerstedt genealogy page states “Giftermål: Vigda 1953, Belem, Brasilien” for Alfredo Schönberger and Eivor Theresia Margareta Nilsson. No Belém civil or religious marriage record has been read. There is a small tension: the Arolsen ICEM nominal roll of 25 July 1953 (X209) already calls Eivor Alfred’s wife before the couple sailed from Hamburg for Santos, so the marriage may have taken place earlier or at Belém on arrival; both are kept as they stand. Three children were born to the couple in 1956–1959 (living; details withheld).',
    sourceIds=['X137', 'X132', 'X134', 'X147', 'X209', 'X214'],
    confidence='medium', confidenceLevel='medium')
_set_event('e_alfred_rio_arrival_1953',
    body='Ancestry’s index to Rio de Janeiro immigration cards (1900–1965) lists “Alfred Schõnberger” (Alfred Schönberger), born 31 March 1920 at “Orada Romania”, arrival 1953; the card image was not viewed. The 26 December 2026 Europe pass found the ICEM nominal roll (X209) documenting the same arrival: Alfred Schoenberger and his wife Eivor sailed from Hamburg on the MS “Charles Tellier” on 25 July 1953 for Santos, sponsor Nikolaus Schiller. The index and the roll anchor one another; neither by itself names Fredi or Jenő and Janka as his parents. A different Alfred Schonberger (b. 1930 Novi Sad, arrival 1954, parents Sigmund and Irene) is excluded.',
    sourceIds=['X147', 'X137', 'X149', 'X209', 'X165'],
    confidence='high', confidenceLevel='high')
_set_event('e_alfred_resp_1953',
    body='The APESP Delegacia de Estrangeiros index (id 3273460) lists Alfred Schonberger, married, Romanian, father Eugen Schonberger, mother Hanna Berger, certificate 1809431, registration 406252, page 163, with “ano_entrada_alterado” 1953, which APESP’s result page labels “Emissão R.E.” — the year the foreigner-registration card was issued, not an arrival year. The parents’ names match Jenő (=Eugen) and Janka (=Hanna) née Berger. The card image was not viewed. The DOSP notices of 23 August 1969 and 6 April 1972 place Alfred and Eivor at Largo do Paissandu 72, 24º andar, São Paulo, as partners in Artesanato Merk S/A; in 1972 Alfred is described as “brasileiro” (naturalisation lead, not proved) while Eivor is “sueca” with R.E. 1.816.159.',
    sourceIds=['X132', 'X134', 'X135', 'X209', 'X215', 'X216', 'X218'],
    image='assets/docs/apesp_delegacia_alfred_3273460_madeleine_2062279.png')
_set_event('e_eivor_death_2001',
    title='Eivor Theresia Margareta Schönberger is said to have died at Belém (20 March 2001, Segerstedt only)',
    body='The Segerstedt genealogy page gives “Död 2001-03-20, Belem, Brasilien” for Eivor Theresia Margareta f. Nilsson, wife of Alfredo Schönberger. No Belém civil death or burial record has been read; the exact date remains Segerstedt-only. Her Belém inventory (TJPA 8ª Vara Cível, process 0017693-56.2001.8.14.0301, DJPA 2011–2014) was opened in 2001, names heirs Alfred Schonberger and their three children (names withheld), records the children’s renunciation, and by sentence of 8 May 2012 (republished 25 September 2012) passed the estate to Alfred except apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo; the formal de partilha was homologated on 28 April 2014. The inventory excerpts do not print her exact death date. Her own APESP R.E. rows run from 1953 to 1977.',
    sourceIds=['X137', 'X134', 'X214', 'X209'],
    confidence='medium-high', confidenceLevel='medium-high')
_set_event('e_jeno_death_1945',
    title='Jenő Schönberger dies at KL Buchenwald-Wille in an air raid',
    body='Jenő Schönberger, prisoner 52484, arrived at Buchenwald on 17 June 1944 and died on 9 February 1945 at KL Buchenwald-Wille in an air raid (“Tod dch. Luftangriff”), according to the Buchenwald deceased list (“HUNGARIAN”, red 222, p. 219: “Schönberger Jeno — 52484 — 17.6.44 — Jew.p. — 18.5.91 Nagyvarad” with “(9.2.45 – ?)”), the prisoner card (“624 / Bn 52484 SCHÖNBERGER, Jenő”) and the ITS certified extract (“Der Schönberger Jenö … ist laut Totenbuch am 9.2.45 im KL. Buchenwald-Wille verstorben. Gef. Nr. 52484 (Tod dch. Luftangriff)”). Yad Vashem item 17492892, researcher-submitted testimony (born 18 May 1891 to Szamuel and Johanna née Bleier, husband of Hanni née Berger, deported in 1944, dying at “Wille” on 9 February 1945 of wounds from an air attack on the transport), is corroborated by the Buchenwald originals; it is testimony, not a civil death record, and the civil death entry has not been read. Madeleine’s birth entry 931 names him as her father. The originals replace the earlier “said to have died at Wille” wording.',
    placeId='buchenwald', personIds=['J_Jeno'], sourceIds=['X166', 'X162', 'X168', 'X210', 'X211', 'X212'],
    image='assets/docs/buchenwald_jeno_deceased_list_its.jpg', confidence='high', confidenceLevel='high')
_set_event('e_ignac_marriage_1902',
    body='Friedenthal Ignác, a grocer (szatócs) born at Bátaszék on 25 July 1875, marries Berger Matilda at Kecskemét on 4 November 1902, entry no. 344. The entry names his father as Friedenthal Rafael, grocer of Mucsi, and his mother as the late wife of Rafael Friedenthal, née Braun Katalin (re-read on a higher-resolution copy on 26 December 2026; the earlier tentative reading is corrected). Ignác is therefore probably Friderika’s paternal half-brother; the identification rests on the uncommon name and the family’s Mucsi–Kecskemét setting.',
    sourceIds=['X113', 'X112', 'X234'], image='assets/docs/braun_katalin_1902_entry344.jpg',
    confidence='high', confidenceLevel='high')
_set_event('e_george_madeleine',
    title='The Justus family reaches New York (two 1948 arrivals)',
    body='The family’s 1948 arrival at New York is now dated by index rows: “Magdalena Justus” (index age about 31) and “Marta Justus” (index age about 10) arrived on 31 January 1948 from Rome, Italy (T715 image NYT715_7540-0729); “George Justus” (index age about 34) arrived on 18 June 1948 from Geneva, Switzerland (NYT715_7616-0433). Both images contain only 5–10 passengers from inland cities, with no ship name — the format of aircraft manifests, a grade B interpretation; the manifest images themselves were not viewed. Docomomo’s biography, family obituaries and the Washington Senate resolution say the family reached New York in 1948. Their son Peter was born in Manhattan on 6 March 1948 (New York City birth index certificate 8621), five weeks after Madeleine and Marta’s indexed arrival and three months before George’s indexed arrival: both facts are presented, not resolved. The Arolsen Justus Georges b. 1895 Pécs is a separate record; no 1895-born Georges appears in the 1948 New York index. The 1950 census later records the household in Seattle.',
    placeId='new_york', personIds=['J_Madeleine', 'J_George', 'J_Marta', 'J_Peter'],
    sourceIds=['X225', 'X226', 'X05', 'X06', 'X10', 'X105', 'X89', 'X90', 'X178'],
    confidence='medium-high', confidenceLevel='medium-high')
_set_event('e_marta_death',
    body='Marta Justus Foldi dies on 1 December 2009 in Washington at the age of 72, of complications of stroke and ovarian cancer (full Bonney-Watson obituary). Born at Oradea on 5 July 1937, she emigrated in 1948 with her parents, moved from New York City to Seattle in 1949, lived and worked in Seattle, New York, Chicago, Cleveland and Atlanta, and was Director of Community Relations at Spring Valley Montessori School, Federal Way. She was survived by her mother Madeleine, brothers Peter and Robert, sons Gregory and Christopher, and five grandchildren; a memorial was held on 5 December 2009 at Wayside United Church of Christ, Federal Way, and she is buried at Washington Memorial Park, SeaTac.',
    sourceIds=['X05', 'X228'])
_set_event('e_janos_brazil_1952',
    body='Janos Justus survived the war in Hungary. The 1946 Budapest survivor register lists a János Jusztusz, born 1920 at Pécs, mother Friedenthal Frida, with his wife Lívia (Lídia, née Weisz, b. 1920 Eger) at Budapest VII, Szövetség u. 45; his Yad Vashem survivor page gives his parents as Lajos and Friderica of Harc and his post-war location as Brazil. An Arolsen Archives IRO/Paris nominal list dated 1 April 1949 records Janos, Lidia and Julianna Justus embarking at Marseille on the S/S “Florida” on 3 April 1949 for Brazil (visas 742/743). In his son Roberto’s memoir, Janos left Hungary via Paris in 1948 with his wife Lídia, his mother-in-law Helena and his elder daughter Julianne, and reached São Paulo, where in 1952 he set up a new construction company with Lucas Nogueira Garcez; the memoir and the 1949 embarkation record are both kept. The identification of the Brazilian Janos with Lajos’s son is probable-strong (1946 survivor register, São Paulo marriage indices for his daughters, Folha burial notices, Arolsen Florida list, New York visits of 1958–1961), but still no record read names his parents directly.',
    sourceIds=['X118', 'X100', 'X101', 'X96', 'X176', 'X177', 'X230', 'X229'])
_set_event('e_roberto_birth_1955',
    body='Roberto Luiz Justus, businessman and television presenter, is born at São Paulo on 30 April 1955. Public press and his own book identify him as the son of Janos (“Jano”) and Lídia Justus, Hungarian Jewish immigrants; if the Janos of São Paulo is Lajos and Friderika’s son, Roberto is George’s nephew. The 1946 Budapest survivor register, São Paulo marriage-index entries for his sisters, Folha burial notices for his parents, the Arolsen 1949 S/S Florida list and New York State passenger lists showing Roberto Luiz Justus (b. 30 April 1955) arriving with Janos, Lidia and Julianne on 23 December 1958, 3 January 1961 and 2 September 1961 make the link probable-strong (B), but no record read names Janos’s parents, so the relationship remains probable (lead), not proved.',
    sourceIds=['X100', 'X101', 'X99', 'X176', 'X177', 'X229'])

# new events
_new_events = [
    {'id': 'e_fredi_voyage_1953', 'year': 1953, 'date': '25 July 1953',
     'title': 'Alfred and Eivor Schoenberger sail from Hamburg for Santos on the MS “Charles Tellier”',
     'body': 'The Arolsen Archives ICEM nominal roll (RefCode 8310760, document 81733007, original image read) is headed “PEP MOVEMENT TO BRAZIL ON MS ‘CHARLES TELLIER’ — EX HAMBURG/GERMANY ON 25TH JULY 1953 — SOUTH AMERICA NO. 2 — BRAZIL NO. 3”. Entries 3–4 are SCHOENBERGER, Alfred — b. 31 March 1920 at Oradea, furrier, Romanian citizen, last resident Stockholm at “Ivarholl-stroemsvege 32”, Hebrew, married, passport 15711 issued Stockholm 12 May 1952, Brazilian visa 173 issued Stockholm 19 May 1953 — and Eivor — b. 29 October 1929 at Stockholm, Lutheran, Swedish passport HK 1284 issued Stockholm 8 May 1953, visa 174 issued 19 May 1953. Port of destination: Santos. Sponsor: Nikolaus Schiller, c/o N. Schiller, Rua Barão de Itapetininga 221, São Paulo. This is the first primary record naming Fredi as Alfred with exact birth date and place Oradea, and it documents the 1953 voyage; it does not name his parents or use the name Fredi.',
     'placeId': 'hamburg', 'personIds': ['J_Fredi', 'J_Eivor'], 'sourceIds': ['X209', 'X132', 'X147', 'X137'],
     'line': 'justus', 'image': 'assets/docs/icem_charles_tellier_1953_alfred_eivor.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_fredi_death_2013', 'year': 2013, 'date': '12 July 2013',
     'title': 'Alfred Schonberger (Fredi) dies on 12 July 2013',
     'body': 'The TJSP Foro de Itu/SP Alvará Judicial sentence in process 1004177-15.2017.8.26.0286 (Judge Andrea Leme Luchini, Itu, 11 September 2017; DJSP 15/09/2017 p. 601) recites the death certificate of “Alfred Schonberger, falecido em 12 de julho de 2013” (death certificate at case p. 17, not itself viewed) and names his three adult children (names withheld in this archive). He held INSS retirement benefit NB 41-079599608-0 and survivor pension NB 21-120224861-3. The sentence does not state the place of death or anything about burial, so both remain unknown; he is not in the four São Paulo Chevra Kadisha cemeteries, the Swedish grave index or Find a Grave. The same family (spouse Eivor and three children) is recorded in the Belém inventory and the Segerstedt genealogy; his death is documented, while the identification Fredi = Alfred remains probable-high (no single record uses the name Fredi or names his parents directly).',
     'placeId': '', 'personIds': ['J_Fredi', 'J_Eivor'], 'sourceIds': ['X213', 'X214', 'X223', 'X224', 'X137'],
     'line': 'justus', 'image': 'assets/docs/tjsp_itu_alvara_2017_transcript_plate.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_eivor_inventory_2012', 'year': 2012, 'date': '8 May 2012',
     'title': 'Eivor Schonberger’s Belém inventory is concluded: estate to Alfred except apartment 91 Ed. Dina Claire',
     'body': 'In the Belém inventory (TJPA, 8ª Vara Cível da Capital, process 0017693-56.2001.8.14.0301, DJPA 2011–2014) the heirs are Alfred Schonberger and Eivor’s three children (names withheld in this archive). The children renounced their shares; by sentence of 8 May 2012 (as republished on 25 September 2012, correcting an earlier date of 22 October 2011) the whole estate was assigned to Alfred Schonberger, excluding apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, São Paulo; the formal de partilha was homologated on 28 April 2014. The process number was opened in 2001, and the excerpts read do not print Eivor’s exact date of death (20 March 2001 remains Segerstedt-only).',
     'placeId': 'belem', 'personIds': ['J_Eivor', 'J_Fredi'], 'sourceIds': ['X214', 'X137'],
     'line': 'justus', 'image': 'assets/docs/tjpa_eivor_inventory_2011_2014_transcript_plate.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_fredi_sao_paulo_1969_1972', 'year': 1969, 'date': '1969–1972',
     'title': 'Alfred and Eivor Schonberger at Largo do Paissandu 72 and in Artesanato Merk S/A',
     'body': 'The Diário Oficial do Estado de São Paulo notices of 23 August 1969 (Ineditoriais p. 30) and 6 April 1972 (Ineditoriais p. 15) place Alfred and Eivor Schonberger at Largo do Paissandu 72, 24º andar, São Paulo, as partners/directors of Artesanato Merk S/A Indústria e Comércio, Rua Conselheiro João Alfredo 500, São Paulo (CNPJ 63.060.669/0001-99, opened 3 March 1971, baixada 31 December 2008), beside Nikolaus and Magda Schiller. In 1972 Eivor is described as “sueca” with Carteira Modelo 19 / R.E. 1.816.159, while Alfred is “brasileiro” — implying naturalisation between 1953 and 1972, a lead not proved by a naturalisation record.',
     'placeId': 'sao_paulo', 'personIds': ['J_Fredi', 'J_Eivor'], 'sourceIds': ['X215', 'X216', 'X218', 'X132'],
     'line': 'justus', 'image': 'assets/docs/dosp_1969_1972_paissandu_merck_transcript_plate.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_jeno_buchenwald_1944', 'year': 1944, 'date': '17 June 1944',
     'title': 'Jenő Schönberger arrives at Buchenwald as prisoner 52484',
     'body': 'The Buchenwald deceased list (“HUNGARIAN”, red 222, p. 219) records “Schönberger Jeno — 52484 — 17.6.44 — Jew.p. — 18.5.91 Nagyvarad”, and the prisoner card reads “624 / Bn 52484 SCHÖNBERGER, Jenő”. The arrival date of 17 June 1944 anchors the deportation of Oradea’s Jews in 1944 to his Buchenwald record; he died there on 9 February 1945 (Buchenwald-Wille, air raid) as recorded on the same list and the ITS certified extract.',
     'placeId': 'buchenwald', 'personIds': ['J_Jeno'], 'sourceIds': ['X210', 'X211', 'X212', 'X166'],
     'line': 'justus', 'image': 'assets/docs/buchenwald_jeno_prisoner_card.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_janos_florida_1949', 'year': 1949, 'date': '3 April 1949',
     'title': 'Janos, Lidia and Julianna Justus embark at Marseille on the S/S “Florida” for Brazil',
     'body': 'An Arolsen Archives IRO/Paris nominal list dated Paris 1 April 1949 is headed “LISTE NOMINATIVE DES REFUGIES DEVANT EMBARQUER SUR LE S/S ‘FLORIDA’ — DEPART DE MARSEILLE — PREVU POUR LE 3.4.1949 — A DESTINATION DU BRESIL”. Rows 11–13: JUSTUS Janos (Hungarian, male, b. 1 March 1920, visa 742), JUSTUS Lidia (b. 17 May 1920, visa 743) and JUSTUS Julianna (child, b. 6 November 1943). A stamp certifies that the passengers embarked on “FLORIDA” on 3 April 1949. This is the European departure record of the Brazilian Janos Justus family, four years before the São Paulo records; the family memoir’s “via Paris in 1948” is kept beside it.',
     'placeId': 'marseille', 'personIds': ['J_Janos', 'J_Lidia'], 'sourceIds': ['X230', 'X176', 'X118'],
     'line': 'justus', 'image': '', 'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_justus_arrival_1948', 'year': 1948, 'date': '31 January 1948',
     'title': 'Magdalena (Madeleine) and Marta Justus arrive at New York from Rome',
     'body': 'Ancestry’s New York arriving passenger and crew list index (collection 7488) lists “Magdalena Justus” (index age about 31, birth year about 1917) and “Marta Justus” (index age about 10, birth year about 1938), both arriving at New York on 31 January 1948, departure port Rome, Italy, ethnicity Hungarian, on manifest image NYT715_7540-0729; the ship-name field is blank. The surrounding images are small batches from inland cities (Rome, Paris, Geneva, Madrid, Cairo, “London Airport”), the format of aircraft manifests rather than ships (grade B interpretation). The manifest image itself was not viewed.',
     'placeId': 'new_york', 'personIds': ['J_Madeleine', 'J_Marta'], 'sourceIds': ['X225', 'X05', 'X06', 'X10', 'X92'],
     'line': 'justus', 'image': '', 'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_george_arrival_1948', 'year': 1948, 'date': '18 June 1948',
     'title': 'George Justus arrives at New York from Geneva (index; Peter was born 6 March 1948)',
     'body': 'Ancestry’s New York arriving passenger and crew list index (collection 7488) lists “George Justus” (index age about 34, birth year about 1914) arriving at New York on 18 June 1948, departure port Geneva, Switzerland, ethnicity Hungarian, on manifest image NYT715_7616-0433; the ship-name field is blank and the page holds five passengers from inland cities (Rome, Geneva, Paris, Athens), the format of an aircraft manifest (grade B interpretation; image not viewed). No 1948 New York row appears for a Georges Justus born in 1895, so the Arolsen Justus Georges b. 1895 Pécs is a separate record. The chronology carries a tension kept unresolved: son Peter Gabor Justus was born in Manhattan on 6 March 1948, about three months before George’s indexed arrival.',
     'placeId': 'new_york', 'personIds': ['J_George', 'J_Madeleine', 'J_Peter'], 'sourceIds': ['X225', 'X226', 'X92', 'X178', 'X16'],
     'line': 'justus', 'image': '', 'confidence': 'medium', 'confidenceLevel': 'medium'},
    {'id': 'e_peter_birth_1948', 'year': 1948, 'date': '6 March 1948',
     'title': 'Peter Gabor Justus is born in Manhattan, New York City',
     'body': 'The New York City birth index (Ancestry collection 61457, record 5493929) lists “Peter Justus”, born 6 March 1948, Manhattan, certificate no. 8621 (image 47769_b353830-00488, subscription-gated and not viewed). The 1950 census records Peter G. Justus, age 2, born New York, and his parents’ 1953 naturalisation petitions name him Peter Gabor Justus. He was born five weeks after his mother and sister’s indexed arrival of 31 January 1948 and about three months before his father’s indexed arrival of 18 June 1948; both facts are presented, not resolved.',
     'placeId': 'new_york', 'personIds': ['J_Peter', 'J_George', 'J_Madeleine'], 'sourceIds': ['X226', 'X225', 'X89', 'X227'],
     'line': 'justus', 'image': 'assets/photos/nano_peter_1948.jpg', 'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_justus_naturalization_1954', 'year': 1954, 'date': '15 February 1954',
     'title': 'Madeleine and George Justus become U.S. citizens at Seattle (petition 5 November 1953; oath 15 February 1954)',
     'body': 'Ancestry’s Washington naturalization petitions index (collection 2531) records Madeleine Joan Justus petitioning on 5 November 1953 at Seattle (record 301667, image …01203) and taking the oath on 15 February 1954 (record 468449, image …01204), and George Robert Justus petitioning on 5 November 1953 at Seattle (record 301670, image …01205) and taking the oath on 15 February 1954 (record 468452, image …01206). The petitions index the children Peter Gabor Justus and Martha Eva Justus Krauss (on Madeleine’s) and Martha Eva Justus and Peter Gabor Justus (on George’s). George’s certificate number is 7165452 (FamilySearch index, X174). All index-level; the petition images were not viewed. A separate “Marta Justus Hancock” petition of 11 March 1960 / oath 18 April 1960, Seattle, is probably a namesake and is not merged.',
     'placeId': 'seattle', 'personIds': ['J_Madeleine', 'J_George', 'J_Peter', 'J_Marta'], 'sourceIds': ['X227', 'X174', 'X89'],
     'line': 'justus', 'image': 'assets/docs/george_justus_naturalization_index_1954.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_justus_ny_arrivals_1958_1961', 'year': 1958, 'date': '23 December 1958; 3 January 1961; 2 September 1961',
     'title': 'Janos, Lidia, Julianne and Roberto Luiz Justus visit New York together (1958, 1961)',
     'body': 'Ancestry’s New York State passenger and crew lists (collection 1277; index only, images not viewed) show Janos, Lidia, Julianne and Roberto Luiz Justus arriving together at New York on 23 December 1958, 3 January 1961 and 2 September 1961, with Janos also alone on other dates 1960–62. The indexed birth dates match the 1946 Budapest register and FamilySearch tree: Janos b. 1 March 1920, Lidia b. 17 May 1920, Julianne b. 6 November 1943, and Roberto Luiz Justus b. 30 April 1955 (some rows have shifted dates, index errors). The repeated family visits are consistent with the São Paulo family; they strengthen Janos → Roberto to probable-strong (B) but still no record read names Janos’s parents.',
     'placeId': 'new_york', 'personIds': ['J_Janos', 'J_Lidia', 'J_Roberto'], 'sourceIds': ['X229', 'X176', 'X177'],
     'line': 'justus', 'image': '', 'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_gabor_bano_draft_1942', 'year': 1942, 'date': '1942',
     'title': 'Gabor Bano registers for the World War II “Old Man’s Draft” in New York',
     'body': 'A World War II Fourth Registration card (1942) records Gabor Bano, serial U 2023, at 540 Park Ave, N.Y., N.Y., age 54, born 22 August 1887 at Bátaszék, Hungary, retired (lumber industry), with Alice Bano, 540 Park Ave, as the person who will always know his address. The card was viewed on the FamilySearch public profile L1LG-B9M image (original image). Identity with Gabor Bano Friedenthal, son of Rafael and Verona, is probable but not proved by the card; its 1887 birth year conflicts with CDEC’s 22 August 1888 (kept).',
     'placeId': 'new_york', 'personIds': ['J_GaborBano'], 'sourceIds': ['X231', 'X182', 'X116'],
     'line': 'justus', 'image': 'assets/docs/gabor_bano_draft_1942.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_samuel_friedenthal_census_1905', 'year': 1905, 'date': '1 June 1905',
     'title': 'Samuel Freidenthal and family in the 1905 New York State Census, Manhattan',
     'body': 'The 1905 New York State Census for Manhattan, Assembly District 30, E.D. 1, Block A, pp. 10–11 (original image viewed) records Samuel Freidenthal, head, 39, Germany, 22 years in the US, alien, bookbinder; Sofia, wife, 29, Hungary, 8 years in the US; Sydney, son, 8, US; Catharine, daughter, 5, US; Ruth, daughter, 9 months, US. The FamilySearch tree describes Samuel Friedenthal (b. 1866) as a son of Rafael Friedenthal and Katalin Braun; that link is tree-only, so Samuel is not added as a person here. His son Sidney’s 1922 Lucas County, Ohio marriage names his parents as Samuel Friedenthal and Sophia Katz (X233).',
     'placeId': 'new_york', 'personIds': ['J_Rafael', 'J_Natalia'], 'sourceIds': ['X232', 'X233', 'X110'],
     'line': 'justus', 'image': 'assets/docs/samuel_friedenthal_census_1905.jpg',
     'confidence': 'medium-high', 'confidenceLevel': 'medium-high'},
    {'id': 'e_sidney_friedenthal_marriage_1922', 'year': 1922, 'date': '1922',
     'title': 'Sidney Friedenthal marries Hylda Michael at Lucas County, Ohio — naming Samuel Friedenthal and Sophia Katz',
     'body': 'The Lucas County, Ohio marriage register (pp. 64–65, application no. 14980; original image viewed) records Sidney Friedenthal, age 24 on 18 February 1922, residence New York, birthplace New York, salesman, father Samuel Friedenthal, mother Sophia Katz, marrying Hylda Michael, age 21, of Toledo, on 23 July 1922. The entry names Samuel Friedenthal and Sophia Katz as Sidney’s parents, matching the 1905 New York census household of Samuel Freidenthal and Sofia. The FamilySearch tree makes Samuel a son of Rafael Friedenthal and Katalin Braun, but no record read names Samuel as Rafael’s son; the link remains tree-only (medium/low) and Samuel is not added as a person.',
     'placeId': 'toledo', 'personIds': ['J_Rafael', 'J_Natalia'], 'sourceIds': ['X233', 'X232', 'X110'],
     'line': 'justus', 'image': 'assets/docs/sidney_friedenthal_marriage_1922.jpg',
     'confidence': 'high', 'confidenceLevel': 'high'},
    {'id': 'e_alfred_stockholm_passport_1952', 'year': 1952, 'date': '12 May 1952',
     'title': 'Alfred Schoenberger’s Romanian passport is issued at Stockholm (he and Eivor live in Stockholm before 1953)',
     'body': 'The Arolsen ICEM nominal roll (X209) records Alfred Schoenberger, b. 31 March 1920 Oradea, furrier, Romanian citizen, last resident in Stockholm at the address typed “Ivarholl-stroemsvege 32”, with Romanian passport 15711 issued at Stockholm on 12 May 1952. Eivor, b. 29 October 1929 at Stockholm, held Swedish passport HK 1284 issued at Stockholm on 8 May 1953; both received Brazilian visas 173 and 174 at Stockholm on 19 May 1953. The roll establishes their Stockholm residence before the 25 July 1953 voyage; how and when Alfred reached Sweden from Oradea remains open.',
     'placeId': 'stockholm', 'personIds': ['J_Fredi', 'J_Eivor'], 'sourceIds': ['X209', 'X137', 'X167'],
     'line': 'justus', 'image': '', 'confidence': 'high', 'confidenceLevel': 'high'},
]
_existing_event_ids = {e['id'] for e in events}
for ev in _new_events:
    if ev['id'] not in _existing_event_ids:
        ev.setdefault('line', 'justus')
        events.append(ev)

# ===========================================================================
# 9. sanity: no living child names of Fredi/Eivor in any public research data
# ===========================================================================
