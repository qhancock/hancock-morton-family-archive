# Evidence — Fredi/Alfredo Schönberger, Brazil pass 2 (25 Dec 2026)

Companion report: `research/schonberger/fredi_brazil_pass2.md`
Structured data: `research/schonberger/fredi_brazil_pass2_findings.json`
Pass-1 files (`fredi_brazil_followup.md`, `fredi_brazil_followup_findings.json`, `evidence_fredi_brazil/`) were not modified.

## New positive evidence (public registration data)

**Camexim Captura Exportação e Importação Ltda — CNPJ 63.883.748/0001-08, Belém (PA)**
- Public Receita Federal CNPJ data (as re-published by CNPJ mirrors) lists partners:
  - **ALFRED SCHONBERGER** — Sócio-Administrador — entrada 20/11/1991 — faixa etária 80+ (in recent snapshot)
  - **EIVOR TERESIA MARGARETA SCHONBERGER** — Sócio-Administradora — entrada 26/01/1996 — faixa etária 80+ (computed from birth date even though she died 2001)
  - **PEDRO FERREIRA DA CUNHA** — Sócio-Administrador — entrada 25/02/1999
- Company opened 20/11/1991; address Loc. Estrada do Tapanã, 339, Icoaraci, Belém-PA; main activity fishing/crustaceans; became **INAPTA on 06/11/2018** for omission of declarations.
- Files: `camexim_cnpj_search_excerpts.txt`, `casadosdados_camexim_63883748000108.html`.
- Access note: direct fetches of cnpj.biz, Brasil CNPJs, ConsultaSocio, Econodata and Informe Cadastral returned Cloudflare/JS/limit blocks; their content was read from search-index renderings (quoted in the excerpts file). Casa dos Dados direct mirror succeeded (partners not in its server-rendered text).
- Interpretation: independent public record of Alfred Schonberger and Eivor Teresia Margareta Schonberger as co-administrators of a Belém company from 1991/1996 — confirms their Belém life together. It gives no birth date, parents or death date. The 2018 inactivity date is not proof of death; the company was already inactive before/without a recorded partner exit.

## Negative / access-failure evidence

- `snb_pass2_notes.txt`, `snb_wp_search_*.json`, `snb_alfredo_search_pages.txt` — SNB has no bulletin after 89 (2026); site search finds only the Boletins article list; full text of bulletins 81–89 has zero occurrences of Schonberger/Schönberger; no obituary/tribute.
- `familysearch_pass2_queries.txt` + `familysearch_*.txt` — FamilySearch public queries: 0 for Alfredo Schonberger in Brazil / Schonberger in Pará; Eivor query fuzzy-matched only US 1950 census; catalog 2140223 redirected to sign-in. No login/captcha bypass.
- `apesp_pass2_notes.txt`, `apesp_delegacia_page_pass2.html` — APESP public interface has no image viewer for the Delegacia cards; certificate request needs login; targets/IDs listed for a future authorized request.
- `cemetery_indexes_pass2.txt`, `araca_cortel_site_search_schonberger.html` — no public online name search for Belém municipal/Jewish cemeteries; Belém Jewish records at CAHJP only to 1962 (not online); São Paulo AHM burial books only to 1977 (form, not online); Araçá/Cortel Wix site search "No results found for 'Schonberger'"; Chevra Kadisha four cemeteries still negative (pass 1).
- `obituary_namesakes_pass2.txt` — 2015 NY Alfred Schonberger obituary is a different man; no Brazilian obituary/death notice found for our Alfredo/Eivor; Lycos queries captured in `lycos_pass2_all_queries.txt`.
- `ushmm_irn509863_pass2_notes.txt`, `ushmm_irn509863_catalog.html` — USHMM oral history catalogue has no birthplace/birth year; "Names from the Oral History Collection" entry shows no birth date; audio metadata contains only track/year/encoder; chapter VTT 403; unlinked.

## Not obtained (no files)

- No Belém civil marriage record (1953), no Eivor death record (2001), no Alfredo death/burial record, no Alfredo arrival record, no naturalization record.
- No original APESP/FamilySearch card image.
- No USHMM audio/transcript listened to or transcribed.
