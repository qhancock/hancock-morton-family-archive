# Fredi (Alfredo) Schönberger in Brazil — strategy pass (26 December 2026)

**Scope:** public sources only; no purchases, logins, CAPTCHA solving or contact with living people. New files only: this report, `strat_dec26_fredi_brazil_findings.json`, and `strat_dec26_fredi_brazil_evidence/` (see its `README.md`). Existing archive files were not touched.
**Line:** Fredi (Alfredo) Schönberger in Brazil — the project's main open objective.
**Skills used:** `surname-reverse-engineering` (`surname_variants.py` variants + route for Schönberger, Jewish/German/auto), `open-archives-and-books` (`open_archives_cli.py ia-fulltext`/`ia-address` pattern, IA FTS backend) and the thread's strategies 1 (FAN/same-block), 3 (reverse address/employer), 7 (burial/fraternal), 9 (open government gazettes/court APIs).

---

## 1. Bottom line

**Alfred Schonberger died on 12 July 2013** — not "unknown after the 2000s" as the archive currently has it. This is stated in an official São Paulo court sentence (TJSP, Itu, process 1004177-15.2017.8.26.0286, 11 September 2017), which recites his death certificate and names his three adult children: **Krister Eugenio Schonberger, Curt Olov Schonberger and Suzanne Margareta Schonberger**. That is the same spouse-and-three-children family recorded by the Segerstedt genealogy for **Alfredo Schönberger (b. 31 March 1920, Oradea)** and **Eivor Theresia Margareta Nilsson**; the same three children are named as Eivor's heirs in her Belém inventory (TJPA, process 0017693-56.2001.8.14.0301, 2011–2014). The MyHeritage/Geni World Family Tree entry "Alfredo Schönberger, 1920–2013" (spouse Eivor, 3 children, 4 siblings, died 2013 at 93) independently agrees with the court date.

| Question | Status before this pass | Status now | Confidence |
|---|---|---|---|
| Did Alfredo/Alfred die? When? | Open; alive in the 2000s; company inapta 2018 is not a death record | **Died 12 July 2013** (TJSP Itu sentence, 11 Sep 2017, reciting the death certificate) | **High** (official court sentence; certificate itself not viewed) |
| Death place / burial place | Unknown | **Still not stated** in the public sentence; not in SP Chevra Kadisha cemeteries (2006–2026 lists checked), not in Sweden's grave index, no Find a Grave memorial | Open |
| Wife Eivor's death & estate | Segerstedt only ("d. 20 Mar 2001 Belém") | Belém inventory 0017693-56.2001.8.14.0301 (8ª Vara Cível): heirs Alfred, Curt Olov, Krister Eugênio, Suzanne Margareta; children renounced; estate to Alfred except apt 91, Ed. Dina Claire, Rua Haddock Lobo 1310, São Paulo. Exact death date 20 Mar 2001 still Segerstedt-only | High for inventory; medium for date |
| Fredi = Alfredo = Alfred Schonberger | Probable ("lead") | **Probable-high**: court record ties Alfred (d. 12 Jul 2013) to Eivor's three children; APESP/Rio indices tie Alfred Schonberger to parents Eugen/Hanna Berger and birth 31 Mar 1920 Oradea; still no record uses "Fredi" or directly names Jenő/Janka as his parents | Probable-high (B+) |
| Couple's life in Brazil | Belém/SP 1953–2000s, Camexim 1991 | Adds 1969–72 São Paulo address **Largo do Paissandu 72, 24º andar**; partnership in **Artesanato Merk S/A** with Nikolaus & Magda Schiller; Alfred described as **"brasileiro"** in 1972 (naturalisation?); apartment 91 at Ed. Dina Claire (Rua Haddock Lobo 1310); house at **Rua Arco Íris 14, Jardim Imperial, Atibaia**; toy factory **Nalle Nil** (Itapecerica da Serra); Juquitiba lots; Belém IPTU property seq. 191911 | High for court/gazette facts |
| Namesake risk | SP "Alfredo Schonberger"/"Junior" known as living namesakes | **The São Paulo Alfredo Schonberger died c. 2012** (inventory TJSP 0077274-20.2012.8.26.0002), widow Rosina (d. c. 2016), children Adriana and Alfredo Schonberger Junior — a different family, **do not merge** | High |

---

## 2. The decisive record — Alfred's death, 12 July 2013

**Citation:** TJSP, Foro de Itu/SP, *Alvará Judicial — Lei 6858/80 — Levantamento de Valor*, process **1004177-15.2017.8.26.0286**, sentence by Judge Andrea Leme Luchini, Itu, **11 September 2017**; published DJSP 15/09/2017, Judicial – 1ª Instância – Interior – Parte II, p. 601. Transcript (Inteiro Teor): `https://www.jusbrasil.com.br/jurisprudencia/tj-sp/5468079435` ; gazette page: `https://www.jusbrasil.com.br/diarios/160777700/djsp-judicial-1a-instancia-interior-parte-ii-15-09-2017-pg-601`. Evidence: `KEY_tjsp_itu_alvara_2017_sentence.txt` (class: **official court sentence, transcript**).

> "SUZANNE MARGARETA SCHONBERGER requer a expedição de ALVARÁ JUDICIAL para levantamento de valores residuais de benefícios previdenciários existentes em nome de seu genitor **Alfred Schonberger, falecido em 12 de julho de 2013**. … o Sr. Alfred Schonberger, era titular dos benefícios previdenciários de aposentadoria por idade (NB 41-079599608-0) e pensão por morte (NB 21-120224861-3) … Em razão de seu falecimento (**certidão de óbito pgs. 17**), o de cujus deixou três filhos maiores de idade, a saber, **Krister Eugenio Schonberger, Curt Olov Schonberger e Suzanne Margareta Schonberger**."

What this settles and what it does not:

- **Date of death:** 12 July 2013. The court had the death certificate before it (case p. 17). The certificate itself is case material, not on the public web; the sentence does not give the place of death or burial.
- **Children:** the three names match Segerstedt's children of Alfredo Schönberger and Eivor Nilsson (b. 1956, 1957, 1959: Krister Eugenio, Suzanne Margareta, Curt Olof). The spelling in court records is consistently "Alfred Schonberger" (the legal Portuguese form; Segerstedt and the numismatic articles use "Alfredo").
- **Pensions:** old-age retirement (aposentadoria por idade) plus a survivor pension (pensão por morte) — he was an INSS pensioner; his daughter Suzanne asked for the unpaid residues and the other two children renounced (pp. 07/08, 14/15).
- **Itu, SP:** the alvará was filed in Itu, where the family had industrial interests since 1969–72 and where Suzanne apparently lived; the regional base in the 2010s was Itu/Atibaia/Itapecerica da Serra.

**Corroboration (secondary):** MyHeritage's "Geni World Family Tree" name page `https://www.myheritage.no/names/alfredo_sch%C3%B6nberger` appears in search snippets as "**Alfredo Schönberger, 1920 – 2013** … giftet seg med Eivor Schönberger. De hadde 3 barn … Død. Alfredo gikk bort den [dag] [måned] 2013, i en alder av **93** … 4 søsken … Geni Verdenstre". The page itself is behind Incapsula (849-byte iframe shell; Chrome empty body) and only snippets were read (class: **compiled/user tree snippet**; evidence `KEY_myheritage_geni_2013_snippets.txt`). Age 93 fits birth 31 March 1920.

**Other records using "Espólio de Alfred Schonberger":**
- DJSP 21/10/2022, p. 840 (Atibaia municipal tax execution): "PROCESSO: 150XXXX-88.2022.8.26.0048 — EXECTDO: **Alfred Schonberger - Espolio**"; full number from the linked document list: **1504224-88.2022.8.26.0048**. `https://www.jusbrasil.com.br/diarios/1209421207/djsp-judicial-1a-instancia-interior-parte-i-21-10-2022-pg-840` (class: official gazette transcript; evidence `KEY_djsp_atibaia_espolio_2022_and_related.txt`).
- Inheritance/tax context: in 2022 the estate is a party; in the 2015/2019 Juquitiba usucapião caption he was still listed by name among the lot owners (caption copied from the property registry), and the 1992–2025 São Paulo ICMS execution against the family toy factory still lists "Alfred Schonberger" without the "Espólio" qualifier. Those are caption artefacts, not evidence of life after 2013; the 2017 sentence is explicit.

---

## 3. Eivor's Belém inventory (2001–2014) — the family in an official court record

**Citation:** TJPA, 8ª Vara Cível da Capital, Belém, process **0017693-56.2001.8.14.0301**, "Ação de Inventário / Petição", inventariado **Eivor Teresia Margareta Shonberger/Schonberger**, inventariante/interessada Suzanne Margareta Schonberger, lawyer Paulo Augusto Azevedo Meira. Published in the **Diário de Justiça do Estado do Pará** (transcripts on JusBrasil Diários):
- 10/06/2011, p. 132 — `https://www.jusbrasil.com.br/diarios/27590759/pg-132-diario-de-justica-do-estado-do-para-djpa-de-10-06-2011`
- 25/11/2011, p. 131 — `https://www.jusbrasil.com.br/diarios/32581721/djpa-25-11-2011-pg-131`
- 14/05/2012, p. 155 — `https://www.jusbrasil.com.br/diarios/36919269/djpa-14-05-2012-pg-155`
- 25/09/2012, p. 278 — `https://www.jusbrasil.com.br/diarios/40819685/djpa-25-09-2012-pg-278`
- 04/12/2012, p. 202 — `https://www.jusbrasil.com.br/diarios/43826041/djpa-04-12-2012-pg-202`
- 28/04/2014, p. 235 — `https://www.jusbrasil.com.br/diarios/69488040/djpa-28-04-2014-pg-235`

Key passages (class: **official gazette transcript**; evidence `KEY_djpa_eivor_inventory_2011-2014.txt`):

- 10/06/2011: "Exclua-se do rol dos bens partilháveis o imóvel localizado na **rua Haddock Lobo n.º 1.310, apartamento 91 do Ed. 'Dina Claire' (São Paulo)**. A renúncia à herança só é admitida por escritura pública ou termo nos autos (Código Civil, art. 1.806)…"
- 25/11/2011: "designo o dia 06/12/2011 às 09:30 horas, para que a **Inventariante** compareça na 8ª Vara Cível da Capital, para assinar o **Termo de Renuncia à Herança**."
- Sentence (as republished 25/09/2012, correcting the date from 22/10/2011 to **08/05/2012**): "Trata-se de Ação de Inventário movida pelos herdeiros **Alfred Schonberger, Curt Olov Schonberger, Krister Eugênio Schonberger e Suzanne Margareta Schonberger** dos bens deixados por Eivor Teresia Margareta Schonberger. Os filhos da falecida renunciaram seus quinhões … dou por concluído o inventário dos bens deixado por falecimento de Eivor Teresia Margareta Schonberger **atribuindo ao herdeiro Alfred Schonberger, a totalidade dos bens do espólio** enumerados às fls. 112/113, excluindo-se o apartamento nº 91, localizado no Edifício 'Dina Claire', na Rua Haddock Lobo, na cidade de São Paulo…"
- 04/12/2012: "Expeça-se o formal de partilha…"; 28/04/2014: "homologo o formal de partilha retificado."

Reading: the inventory was opened in Belém in 2001 (the year in the process number; consistent with Eivor's death in 2001 per Segerstedt). The children renounced their shares; Alfred received the whole estate **except apartment 91 at Ed. Dina Claire**, which was excluded (his own property/meação or otherwise outside the estate). The excerpts read do not print Eivor's date of death; **20 March 2001** still rests on Segerstedt alone. This record confirms, in an official court source, the couple's three children and their Belém/São Paulo property.

---

## 4. New picture of the family's life in Brazil (strategies 1, 3, 7, 9)

### 4.1 São Paulo, 1969–72: Largo do Paissandu 72, 24º andar; Artesanato Merk S/A
**Citation:** DOSP 06/04/1972, Ineditoriais, p. 15 (`https://www.jusbrasil.com.br/diarios/5694693/pg-15-ineditoriais-diario-oficial-do-estado-de-sao-paulo-dosp-de-06-04-1972`); DOSP 23/08/1969, Ineditoriais, p. 30 (`https://www.jusbrasil.com.br/diarios/4864891/pg-30-ineditoriais-diario-oficial-do-estado-de-sao-paulo-dosp-de-23-08-1969`). Class: **official gazette OCR** (1970s typesetting, garbled; evidence `KEY_dosp_1969_1972_company_and_address.txt`).

- Assembly of **ARTESANATO MERK S/A INDÚSTRIA E COMÉRCIO** (formerly "Artesanato Merk Ltda"), Rua Conselheiro João Alfredo 500, São Paulo (CNPJ 63.060.669/0001-99, opened 03/03/1971, Rua Conselheiro João Alfredo 500, Mooca, São Paulo; baixada 31/12/2008 — Receita open data via Minha Receita).
- Attendees/partners named: José Ruiz Requena, Dirce Fernandes Requena, **Nikolaus Schiller** (Rua Frei Caneca 1332, apto 42), **Magda Schiller** (same address), **Alfred Schonberger** and **Eivor Terezia Margaretta Schonberger**, Francisco José de Albuquerque Cabral.
- **Residence in 1972:** both Alfred and Eivor at **Largo do Paissandu, 72, 24º andar, São Paulo** (the 1969 page shows the same address for "Schonberger, brasileiro, casado, industrial").
- **Nationality wording:** Eivor is "SUECA, com permanência legal no país pela **Carteira Modelo 19 nº RG 1.816.159**" — exactly the R.E. certificate number 1816159 in the APESP Delegacia index — while Alfred is described as "**BRASILEIRO**". That implies Alfred had become a Brazilian citizen (naturalised) between 1953 and 1972. His naturalisation record (Arquivo Nacional holds letters/processes of naturalisation 1822–1959; later decrees in the DOU) is a new, potentially decisive lead: Brazilian naturalisation processes normally record birthplace and parents.

### 4.2 The family's São Paulo properties and businesses (court/gazette + CNPJ)
- **Apartment 91, Edifício Dina Claire, Rua Haddock Lobo 1310, Cerqueira César/Jardim América, São Paulo** — excluded from Eivor's estate in the Belém inventory (DJPA 10/06/2011); the 1992/93 civil case "Alfred Schonberger, Condomínio Edifício Dina Claire, Suzanne Margareta Schonberger, Krister Eugenio Schonberger, Curt Olov Schonberger e mais 4 pessoas" (Escavador) fits this apartment/condominium. The 1992 ICMS execution mentions a property "matrícula 12.559" registered at the 13º CRI São Paulo, whose seizure was cancelled in 2019 (could be this or another SP property; not verified).
- **Rua Arco Íris, 14, Jardim Imperial, Atibaia (SP), CEP 12950-560** — Alfred Schonberger in the Atibaia municipal IPTU debtor list 2011/2012/2013 (`ptocz`/`silo.tips` mirrors of the municipal publication; snippet, not the official PDF). Municipal tax executions: 1591/96 FM Atibaia x Alfred Schonberger (extinguished 12/02/2014, TJSP Itu; `https://www.jusbrasil.com.br/jurisprudencia/tj-sp/7001699093`) and 001xxxx-47.1999.8.26.0048 (DJSP 07/11/2016; "intimação pessoal do curador nomeado"); in **2022** the execution 1504224-88.2022.8.26.0048 is against "**Alfred Schonberger - Espolio**" (DJSP 21/10/2022). The 2025 usucapião cases in Atibaia (1005705-41.2025.8.26.0048 and 100xxxx-09.2025.8.26.0048) list Alfred Schonberger among the defendant/confrontantes (neighbours/registered owners) — in the 2026 movements the court discovered that co-defendant Glauco Falbo was deceased (CRCJUD) and called his successors; nothing yet about Alfred.
- **Juquitiba (SP), Loteamento Lagoinha** — usucapião 001xxxx-13.2013.8.26.0268 (captions 2015 and 2019) lists "Alfred Schonberger" among the owners/confrontantes of lots alongside "Espólio Haroldo Montagna", "Espólio de Milton Maretti" etc. (DJSP 10/11/2015 p. 239; DJSP 07/01/2019 p. 405).
- **Nalle Nil Manufatura de Brinquedos Ltda** — CNPJ 45.233.483/0001-02, opened 28/12/1980, Rua Itanhaém 108, Jardim Montezano, **Itapecerica da Serra (SP)**, toy manufacturer, baixada 31/12/2008. São Paulo state ICMS execution 0000063-81.1992.8.26.0268 (1992–2025) against Nalle Nil with **Alfred Schonberger, Suzanne Margareta Schonberger, Krister Eugenio Schonberger**, Banco do Brasil and others; in 2019 the penhora on "imóvel matrícula 12.559" (13º CRI SP) was cancelled and the files sent to archive, but the case reappears in 2025 (DJSP 06/08/2019 p. 292; 06/12/2017 p. 351; 14/04/2025 p. 515).
- **Belém (PA)**: besides Camexim (Estrada do Tapanã 339, Icoaraci), an IPTU execution against Alfred Schonberger over "imóvel com sequencial nº 191911" (tax years 2004–2008), TJPA 2ª Vara de Execução Fiscal, process 000xxxx-41.2009.8.14.0301 — 2024 sentence on CDA nullity (`https://www.jusbrasil.com.br/jurisprudencia/tj-pa/2694889512`); also 0004145-30.2008.8.14.0301 (started 26/02/2008, still active in 2026 according to Escavador). The 3rd Registro de Imóveis de Belém is a third party in the labour execution, consistent with Belém property in Alfred's name.
- **Camexim full open-data record (new details):** CNPJ 63.883.748/0001-08, matriz, opened 20/11/1991, EPP, capital R$ 0,00, CNAE 0311602 (saltwater crustacean/mollusc fishing) + 0312402 (freshwater), address LOC ESTRADA DO TAPANA, 339, ICOARACI, BELÉM/PA, CEP 66825-010, no phone/e-mail; situação INAPTA 06/11/2018 (omissão de declarações); QSA: ALFRED SCHONBERGER (sócio-administrador, entered 20/11/1991, age band 80+), EIVOR TERESIA MARGARETA SCHONBERGER (entered 26/01/1996, age band 80+), PEDRO FERREIRA DA CUNHA (entered 25/02/1999, age band 71–80). Same data across Minha Receita, CNPJ.ws and OpenCNPJ (evidence JSONs; masked CPF fields redacted). No other company with Alfred or Eivor as partner was found: Casa dos Dados "schonberger" name/partner search returns 92 companies, and the only one belonging to this couple is Camexim (the others are other Schonberger families, including the São Paulo namesake's son's company). A third partner, **Pedro Ferreira da Cunha**, sued Camexim and the Schonbergers in the Belém labour court in 2015 (ATOrd 0001713-84.2015.5.08.0018, 18ª Vara do Trabalho de Belém: "Reconhecimento de Relação de Emprego"; R$ asset searches in 2024–25 negative; case suspended/overstayed; Eivor and Alfred are "reclamados" by name). Alfred had been in the Belém fishing sector since at least 1991 as a boat owner/employer: TRT-8 ATOrd 0000026-26.1991.5.08.0007, union "SIND COND MOT PESCA" v. CIAPESC and boat owners including ALFRED SCHONBERGER (`https://www.jusbrasil.com.br/jurisprudencia/trt-8/4449764822`).

### 4.3 A FAN-club lead: the Schillers
Nikolaus and Magda Schiller were Alfred and Eivor's co-partners in Artesanato Merk S/A (1969–72) and lived at Rua Frei Caneca 1332, apto 42, São Paulo. "Magda Schiller" is not Madeleine (Madeleine was then in Seattle under the name Justus); she is presumably Nikolaus Schiller's wife. The Schillers may be the link that brought the couple into São Paulo industry (and possibly into the Itu/Atibaia circle later). Not researched further; a possible avenue if the Schiller family papers exist.

---

## 5. Namesake exclusion — the other São Paulo "Alfredo Schonberger" (d. c. 2012)

A São Paulo man named **Alfredo Schonberger** (the "elder" of the São Paulo Schonberger family) died c. 2012 and his estate appears in the courts. He is **not** Fredi/Alfred:
- Escavador "Alfredo Schonberger" name page (`https://www.escavador.com/nomes/alfredo-schonberger-0f6fc3ce43`): "Pelo menos 2 pessoas têm este nome … 9 processos", including **Adriana Schonberger x Alfredo Schonberger**, process **0077274-20.2012.8.26.0002**, TJSP Santo Amaro, 2012, "Inventariado Alfredo Schonberger", inventariante Adriana Schonberger (last movement 2020).
- **Adriana Schonberger e outros x Rosina Schonberger**, process 1022564-91.2016.8.26.0002 (TJSP Santo Amaro, 2016): "Alfredo Schonberger Junior e Adriana Schonberger … ajuizaram … ação de arrolamento dos bens deixados em virtude do [falecimento de Rosina Schonberger]".
- Other names in that cluster: Rosina Schonberger, Halina Schonberger Salomon, Alfredo Schonberger Junior (CNPJ 18.715.917/0001-38, "ALFREDO SCHONBERGER JUNIOR SERVICOS DE APOIO ADMINISTRATIVO", inapta), Adriana Schonberger. The 2003 Amil suit and 2004 INSS suits under "Alfredo Schonberger" in São Paulo likely belong to this elder Alfredo; the 2011 STF case AI 546.875 mentioned in the archive ("Alfredo Schonberger" v. INSS) is likewise probably his — identity not checked.
- A third Brazilian homonym: FamilySearch Tree "Alfredo Schoenberger 1918–1993, born Gonçalves Júnior, Irati, Paraná, spouse Maria Angela Heer" — unrelated.
- Previously excluded namesakes remain excluded: Albert Schönberger (Plata, 1920, Catholic), the Israeli Alfred Schonberger (R.E. 1955; parents Sigmund/Irene), Alfred Schonberger of Manhattan/Stockbridge (d. 2 Aug 2015), the living São Paulo professionals "Alfredo Schonberger" and "Alfredo Schonberger Junior" (the latter is this same São Paulo family's son).

Evidence: `KEY_namesake_exclusion_sao_paulo_alfredo.txt`. **Archive action:** when adding Alfred's death, do not attach the 2012 São Paulo inventory (0077274-20.2012.8.26.0002) to J_Fredi — it is the other man.

---

## 6. Identification of Fredi — where the chain now stands

| Link | Evidence | Grade |
|---|---|---|
| Fredi (family) = Alfredo (Geni/MyHeritage sibling list; SNB numismatist; family statement) | family statement; Geni snippets (prior pass); MyHeritage "Alfredo Schönberger 1920–2013" | B (compiled/family) |
| Alfredo = Alfred Schonberger of Belém/São Paulo (legal name), b. 31 Mar 1920 Oradea | APESP Delegacia index id 3273460 (parents Eugen Schonberger/Hanna Berger; R.E. 1953 cert. 1809431); Rio immigration card index (Ancestry 9800 rec. 4949749: b. 31 Mar 1920 "Orada Romania", arrival 1953); Camexim CNPJ; court records; Segerstedt | A− / high |
| Alfred Schonberger = husband of Eivor and father of Krister Eugenio, Curt Olov, Suzanne Margareta | TJSP Itu alvará sentence 11/09/2017 (names the three children; death 12/07/2013); TJPA Eivor inventory 0017693-56.2001.8.14.0301 (heirs Alfred + the three children); CNPJ QSA Alfred + Eivor; DOSP 1969/72 | A− (court transcripts) |
| Alfred = son of Jenő (Eugen) Schonberger and Janka/Hani (Hanna) Berger | APESP index says "Eugen Schonberger"/"Hanna Berger"; Oradea civil registers (1914 marriage, 1916/1918 births) show Jenő & Hani; no record yet names Alfred's parents from an original document (1920 Oradea birth entry book BH-F-00032-01509-00062 not digitised; death certificate not viewed) | B+ (probable) |

So the identification of Fredi with Alfredo/Alfred is now stronger than "lead" (the archive's label) but is still a convergence, not a single record saying "Fredi, son of Jenő and Janka". The single document most likely to close it is **Alfred's death certificate (12 July 2013)** — it is the certificate recited in the Itu sentence (case p. 17) and will normally name his parents and birthplace. The family (or an authorised researcher) can request a second copy from the registry office; the report recommends the archive owner do this, as it is a purchase/authorised request outside this agent's remit.

---

## 7. Negative searches and blocked sources (this pass)

| Source | What was done | Result |
|---|---|---|
| **Chevra Kadisha de São Paulo** (Butantã, Embu, Vila Mariana, Cubatão) | Crawled the monthly "Histórico de óbitos" pages Jan 2006–Nov 2026 (251 pages) for SCHONBERGER/SCHÖNBERGER/SCHOENBERGER/SCHONBERG/EIVOR/NILSSON; plus prior pass "localize" search | **0 hits** — no Chevra Kadisha burial in São Paulo 2006–2026 |
| **SvenskaGravar.se** (Swedish graves) | Searched Schönberger (4 hits: Astrid E.E., Ilse, Lars Pritam, Sten Viktor — unrelated), Schonberger (0), Eivor Schönberger (0) | No Swedish grave for Eivor or Alfred |
| **Find a Grave** | firstname/lastname searches Alfredo/Alfred/Eivor × Schonberger | 2 German "A. Schönberger" hits; 15 "Alfred" (none Brazil; NY namesake incl. Stockbridge 1931–2015); Eivor: no matches |
| **DOU — Diário Oficial da União** (in.gov.br, all dates) | Schonberger (8), Schönberger (6), Camexim (6), Eivor Schonberger (15 fuzzy) | Only unrelated contemporary names; Camexim = ANATEL telecom notices 2019–2023; no naturalisation/probate/death notice (index does not cover 1950s–70s DOU) |
| **FamilySearch Family Tree** public ancestor search (`ancestors.familysearch.org/en/search`, no login needed) | Fredi/Alfred/Alfredo/Eivor Schonberger; Schönberger + Oradea/Belém; Schonberger + Brazil | No profile for our family; fuzzy hits were US/German/other-Brazil namesakes |
| **FamilySearch records** ("Brasil, Pará, Registro Civil, 1815-1995", collection 4473609) | Collection exists (public ancestor pages cite it, e.g., Elias Azulay 1955 buried Cemitério Israelita do Guamá); record search needs sign-in | **Blocked** (no login attempted). Collection stops at 1995 — cannot hold 2001/2013 deaths, but may hold the 1953 Belém marriage |
| **MyHeritage** | Direct page HTTP/Chrome/r.jina.ai | **Blocked** by Incapsula iframe/JS (849-byte shell, empty body); only search snippets used |
| **Google web search** | ~30 queries via Chrome, then | **Blocked** by "tráfego incomum" verification page; not bypassed. Lycos (Bing/Yahoo index) and DuckDuckGo HTML used for the rest |
| **CNF Brasil / falecidosnobrasil.org.br** | Inspected form | CAPTCHA (reCAPTCHA/Turnstile) — not attempted |
| **Arquivo Nacional SIAN** | sian.an.gov.br login page | **Blocked** (login; no account created); novosian beta not searched |
| **Hemeroteca Digital Brasileira** | Loaded splash/JS page | Not searched (JS POST interface); open for naturalisation/DOU work |
| **Internet Archive full text** (skill CLI `ia-fulltext`) | "Schonberger Belem" etc. | 1,775 noise hits; several queries HTTP 400 from beta FTS; no new Brazilian directory/almanac hits |
| **IOEPA / Diário Oficial do Pará** | Indexed hits "Camexim"/"Eivor OR Camexim"; site search "Schonberger" | Camexim tax notices 2010/2015/2016 and fishing-vessel lists 2008/2016; no Schonberger probate/death notice |
| **Itu newspapers** (Periscópio, Tribuna de Itu) | site: queries (DDG) | No obituary/death notice indexed |
| **JusBrasil Diários / Escavador / JusBrasil Jurisprudência** | Many full-text queries | **Positive** (this report's findings); no inventory of Alfred found in the indexed gazettes; no obituary |

Notes: Google's "IA overview" text on the first query was generic and not relied on. No CAPTCHA, login, paywall or bot gate was bypassed; where a site demanded one it was logged and left.

---

## 8. What changes in the archive (suggested edits for the integration agent)

1. **J_Fredi** — fill death: **12 July 2013**; place blank/"not stated in public record (Itu/SP regional; death certificate in TJSP case 1004177-15.2017.8.26.0286)". Change confidence: death documented (court sentence reciting death certificate); identity Fredi = Alfred = Alfredo stays **probable (high)**, not "proved". Add facts: spouse Eivor's Belém inventory; children grown and resident in Brazil (already withheld from the site — keep withheld); São Paulo residence Largo do Paissandu 72 (1969–72); partner of Artesanato Merk S/A (1972); INSS pensioner (aposentadoria por idade + pensão por morte); described "brasileiro" in 1972 (naturalisation lead); estate ("Espólio de Alfred Schonberger") defendant in Atibaia tax execution 1504224-88.2022.8.26.0048; house at Rua Arco Íris 14, Jardim Imperial, Atibaia.
2. **J_Eivor** — add the Belém inventory (process 0017693-56.2001.8.14.0301; DJPA 2011–2014; heirs Alfred, Curt Olov, Krister Eugênio, Suzanne Margareta; children renounced; estate to Alfred except apt 91 Ed. Dina Claire, Rua Haddock Lobo 1310, São Paulo; formal de partilha homologated 2014). Keep 20 March 2001 as Segerstedt-only date. Remove/soften "how Eivor's death is known" if desired: the death itself is now also implicit in an official 2001 Belém inventory.
3. **Sources to add** (for the archive's source register): TJSP Itu alvará sentence (JusBrasil jurisprudência 5468079435; DJSP 15/09/2017 p. 601); TJPA inventory DJPA pages (10/06/2011 p.132; 25/11/2011 p.131; 14/05/2012 p.155; 25/09/2012 p.278; 04/12/2012 p.202; 28/04/2014 p.235); DJSP 21/10/2022 p.840 ("Espólio"); DOSP 06/04/1972 p.15 and 23/08/1969 p.30; MyHeritage/Geni World Family Tree "Alfredo Schönberger, 1920–2013" snippet page; Receita open data Camexim (Minha Receita/CNPJ.ws/OpenCNPJ).
4. **Namesake warning**: add to J_Fredi's notes that the São Paulo **Alfredo Schonberger** who died c. 2012 (inventory 0077274-20.2012.8.26.0002, widow Rosina, children Adriana and Alfredo Schonberger Junior) is a different man; the archive already lists SP namesakes but without this 2012 death detail.
5. **Existing "STF AI 546.875" / living São Paulo namesakes note** — stand; no change needed except that the elder SP Alfredo is now known to have died c. 2012.

---

## 9. What remains open, and recommended next steps (in priority order)

1. **Alfred Schonberger's death certificate, 12 July 2013** (certificate in TJSP process 1004177-15.2017.8.26.0286, p. 17; registry office probably Itu or São Paulo). Expected to give **place of death, cemetery/burial, parents' names (Eugen/Jenő Schonberger and Hanna/Janka Berger), birthplace (Oradea) and age**. This is the one record that would turn "Fredi = Alfred" and "son of Jenő & Janka" from probable into documented. Requires the family to order a second copy (purchase) or an authorised lawyer to request case copies.
2. **1920 Oradea birth register, book BH-F-00032-01509-00062** (entry for Alfred, 31 Mar 1920) — catalogued at Descoperă/Arhivele Naționale, not digitised; a request to the Bihor archive would also directly name Jenő & Janka as parents.
3. **Belém civil marriage, 1953** (Alfred Schonberger × Eivor Nilsson) — FamilySearch collection 4473609 "Brasil, Pará, Registro Civil, 1815–1995" (index; blocked here by sign-in) or the Belém cartório; would name parents and birthplace.
4. **Naturalisation of Alfred Schonberger (c. 1953–1972):** Arquivo Nacional (naturalisation letters/processes 1822–1959; SIAN/new SIAN) and DOU/Hemeroteca Digital (decrees of the 1950s–60s); the 1972 DOSP "brasileiro" is the trigger. Naturalisation processes typically give exact birthplace and parents — a second route to the same proof.
5. **APESP Delegacia card image** for Alfred (id 3273460; cert. 1809431; reg. 406252; p. 163) and Eivor's rows — needs APESP/FamilySearch login (prior pass).
6. **Burial place:** the death certificate (step 1) is the key; alternatively Itu/São Paulo municipal cemetery records (not online), or the funeral home records. Already excluded: four São Paulo Chevra Kadisha cemeteries (incl. all Chevra burials 2006–2026), Swedish graves, Find a Grave.
7. **Confirm Eivor's exact death date (20 March 2001)** from the TJPA inventory autos (process 0017693-56.2001.8.14.0301) or her death certificate.
8. **USHMM oral history irn509863** (1989) — still unlinked; listening to the first minutes or obtaining the transcript would say birthplace/parents.
9. Local Itu/São Paulo print obituaries around 12–15 July 2013 (not found online; possible in-library source).

---

## 10. Files written (all new)

- `research/schonberger/strat_dec26_fredi_brazil.md` (this report)
- `research/schonberger/strat_dec26_fredi_brazil_findings.json`
- `research/schonberger/strat_dec26_fredi_brazil_evidence/` — see `README.md` there; key files:
  - `KEY_tjsp_itu_alvara_2017_sentence.txt`
  - `KEY_djpa_eivor_inventory_2011-2014.txt`
  - `KEY_djsp_atibaia_espolio_2022_and_related.txt`
  - `KEY_dosp_1969_1972_company_and_address.txt`
  - `KEY_myheritage_geni_2013_snippets.txt`
  - `KEY_namesake_exclusion_sao_paulo_alfredo.txt`
  - `KEY_court_profile_escavador_jusbrasil.txt`
  - `KEY_negatives_and_access_notes.txt`
  - `camexim_minhareceita.json`, `camexim_cnpjws.json`, `camexim_opencnpj.json`, `cnpj/…` (redacted), `chevra_historico/chevra_historico_scan_summary.json`, `lycos/…` (search captures), `ia/ia_summary.json`, `fag_*.txt`, `surname_variants_*.json`, `surname_route_jewish.json`, and the query scripts.

No existing files were modified; nothing was committed.

---

## 11. Confidence and source register

| ID | Source | Statement | Grade | URL / file |
|---|---|---|---|---|
| S1 | TJSP Itu, Alvará Judicial 1004177-15.2017.8.26.0286, sentence 11/09/2017 (JusBrasil Inteiro Teor; DJSP 15/09/2017 p. 601) | Alfred Schonberger died 12 July 2013; children Krister Eugenio, Curt Olov, Suzanne Margareta; INSS pensions; Itu, SP | **A−** (official sentence; death certificate recited, not viewed) | https://www.jusbrasil.com.br/jurisprudencia/tj-sp/5468079435 ; https://www.jusbrasil.com.br/diarios/160777700/djsp-judicial-1a-instancia-interior-parte-ii-15-09-2017-pg-601 |
| S2 | TJPA 8ª Vara Cível, inventory 0017693-56.2001.8.14.0301 (DJPA 2011–2014) | Eivor's heirs = Alfred + three children; renunciation; estate to Alfred except apt 91 Ed. Dina Claire | **A−** (official gazette transcript) | DJPA URLs in §3; `KEY_djpa_eivor_inventory_2011-2014.txt` |
| S3 | DJSP 21/10/2022 p. 840; TJSP 1504224-88.2022.8.26.0048 | "Alfred Schonberger - Espolio" defendant in Atibaia tax execution | **A−** | https://www.jusbrasil.com.br/diarios/1209421207/djsp-judicial-1a-instancia-interior-parte-i-21-10-2022-pg-840 |
| S4 | DOSP 06/04/1972 p. 15; DOSP 23/08/1969 p. 30 | Artesanato Merk S/A; Largo do Paissandu 72, 24º andar; Eivor R.E. 1.816.159; Alfred "brasileiro" | **B+ / A−** (official gazette OCR) | URLs in §4.1 |
| S5 | Receita Federal CNPJ open data (Minha Receita, CNPJ.ws, OpenCNPJ); Casa dos Dados search; CNPJ of Artesanato Merk and Nalle Nil | Camexim QSA and details; no other company of the couple; Merk (1971–2008), Nalle Nil (1980–2008) | **A** | evidence JSONs; `cnpj/casadosdados_schonberger_all.txt` |
| S6 | MyHeritage Geni World Family Tree name page (snippet only) | "Alfredo Schönberger, 1920–2013", spouse Eivor, 3 children, 4 siblings | **C** compiled snippet, corroborated by S1 | https://www.myheritage.no/names/alfredo_sch%C3%B6nberger |
| S7 | Escavador / JusBrasil court-index pages; TRT-8 decisions; TJPA 2024 sentence | 32 processes (SP+PA) for Alfred; family litigation and addresses | **B** index/compiled + transcripts | URLs in `KEY_court_profile_escavador_jusbrasil.txt` |
| S8 | Escavador/JusBrasil names for Santa Amaro SP cluster | São Paulo Alfredo Schonberger d. c. 2012, widow Rosina, children Adriana & Alfredo Jr — distinct | **B** index | `KEY_namesake_exclusion_sao_paulo_alfredo.txt` |
| N1 | Chevra Kadisha SP monthly history 2006–2026 (251 pages); SvenskaGravar; Find a Grave; DOU; FamilySearch Tree; IA FTS | No burial/death record for Alfred or Eivor in these sources | **Negative** | `KEY_negatives_and_access_notes.txt` |
