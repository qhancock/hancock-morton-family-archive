# Fredi / Alfredo Schönberger — Pass 2 (Europe / registers, time-boxed)

**Date:** 25 December 2026  
**Scope:** Public sources only; no purchases, logins, captcha bypass, or living-person contact. Only new files written: `research/schonberger/fredi_europe_pass2.md`, `fredi_europe_pass2_findings.json`, and `research/schonberger/evidence_fredi_europe_pass2/`. Existing research files were not modified.  
**Focus:** (1) Alfred/Alfréd/Fredi b. 31 Mar 1920 Oradea birth record; (2) read the two located Oradea register pages (1914 marriage, 1918 Gabriella birth); (3) index other sibling births and the 1916 Madeleine/Magda entry; (4) brief 1940–1952 pre-Brazil check.

---

## 1. Bottom line

1. **Alfred’s own birth record was NOT found in any online index and is NOT readable online.** The register that would contain a birth of 31 March 1920 — **Oradea births `BH-F-00032-01509-00062` (1919.10.10–1920.08.14, Descoperă cid 9919014, 300 pages)** — has **no online PDF/media**. The next 1920 book (00063), the 1921–1924 birth books (00087–00090) and the **1916–1921 alphabetical birth index** (`BH-F-00032-01509-00098`, cid 15534171) also have **0 online files**. Hungarian Records / Descoperă name-index queries for Schönberger/Schonberger/Schoenberger with Alfréd, Alfred, Alfredo, Fredi, Frigyes (and 1920 ±2 years) returned **no entry for Alfred**. The entry must be requested from SJAN Bihor or viewed via FamilySearch with a login (redirects logged out).
2. **All three located register pages WERE read** (after downloading three ~95–104 MB PDF parts completely):
   - **Marriage 29 Mar 1914, p.169, entry 141:** groom **Schönberger Jenő, born 18 May 1891 in Nagyvárad, parents Schönberger Sámuel and Bleier Johanna**; bride **Berger Hani, born 1890, parents Berger Salamon and Leitmann Regina**. **Not** a Jenő–Janka marriage.
   - **Birth 18 Apr 1918, p.270, entry 385:** child **Gabriella**; father **Schönberger Jenő** (kereskedősegéd, age 26); mother **Berger Hani** (age 27?); address Nagyvárad, Szacsvay u. 10. **The mother reads Hani, not Janka.**
   - **Birth 2 Sep 1916, p.240, entry 431:** child **Magdolna** (born 2 September 1916, registered 3 October 1916); father **Schönberger Jenő** (age 25); mother **Berger Hani** (age 26); address Nagyvárad, Templomtér 13. **Same couple again.**
3. **These three records form one coherent family: Jenő Schönberger (b. 18 May 1891, parents Sámuel Schönberger & Johanna Bleier) + Hani (Hanni) Berger (b. 1890, parents Salamon Berger & Regina Leitmann), married 29 March 1914, children Magdolna (1916) and Gabriella (1918).** This is the man the prior dossier called the “other Jenő” (Yad Vashem 17492892, wife Hanni née Berger). **The civil record does not support a separate “our Jenő + Janka” couple for Gabriella.** Either Hani and Janka are the same woman (both variants of Johanna; Madeleine’s 1961 Rio card says “Johanna”), or the civil Gabriella is another child and our Gabriella’s birth is elsewhere. This is now the central open question.
4. **No entry for Emeric/Imre, Ella, Fredi/Alfred/Alfréd** in the online 1915–1919 birth indexes. Index rows found for other Oradea Schönberger births: **Karolina 1912**, **Klara 1915**, **Magdolna 1916**, **Pal 1917**, **Fridolin 1917** (locality “–”), **Gabriella 1918**. No second Magdolna/Madeleine entry was found. The 1916 Magdolna (daughter of Jenő & Hani) has an indexed death on **26 November 1916** (image not read); if that is her, she is not Madeleine.
5. **The 1940–1952 pre-Brazil trail remains empty** in this quick pass.

---

## 2. Goal 1 — Alfred / Alfréd / Fredi Schönberger, born 31 March 1920: index and register status

### 2.1 The surviving register is catalogued but not digitised

I reconstructed the Descoperă hierarchy via its public AJAX endpoint (`get_node_children`) for the Oradea civil-registration subfond **BH-F-00032-01509** (100 books, 1895–1920); saved in `node_children_test_100.json`, `oradea_children_parsed.tsv`.

| Register | Dates | Descoperă cid | Online PDF/media |
|---|---|---|---|
| Births 00058 | 1914.07.09–1915.06.30 | 9919010 | 6 PDFs + IDX |
| Births 00059 | 1915.06.30–1916.12.22 | 9919011 | 6 PDFs + IDX |
| Births 00060 | 1916.12.22–1918.06.25 | 9919012 | 7 PDFs + IDX |
| Births 00061 | 1918.06.25–1919.10.10 | 9919013 | 6 PDFs + IDX |
| **Births 00062** | **1919.10.10–1920.08.14** | **9919014** | **0 files (catalogue entry only)** |
| **Births 00063** | **1920.08.14–1920.12.31** | **9919015** | **0 files** |
| Births 00087 / 00088 | 1921 | 15534160 / 15534161 | 0 files each |
| Births 00089 / 00090 | 1922–1923 / 1923–1924 | 15534162 / 15534163 | 0 files each |
| **Births alphabetical index 00098** | **1916–1921** | **15534171** | **0 files** |

- A birth on **31 March 1920** falls squarely in **book 00062** (`BH-F-00032-01509-00062`, cid 9919014), which Descoperă lists (300 pages) but with **no “Media / Fișiere” section**: the cota HTML contains **zero** `api/media/file` links (same for 00063 and 00098). Saved cota pages: `cota_9919014.html`, `cota_9919015.html`; status table: `oradea_birth_books_online_status.tsv/.json`.
- A secondary route — the **alphabetical birth index 1916–1921** (`BH-F-00032-01509-00098`, cid 15534171) — is also not digitised.
- Consistency check: Descoperă’s digitised Oradea births run only to 1919 (book 00061); 1920–1924 books have no attached files. A 2025 Romanian genealogy page likewise lists digitised Bihor civil registers as covering **Oradea 1895–1919** (the broader eANR project description says 1895–1922 for the county, but Oradea town online stops at 1919).

### 2.2 Index queries (all negatives for Alfred)

All queries below were run on Hungarian Records (name-index front end to the Descoperă typed index; results saved in `hungarianrecords_results_pass2.json` / `hungarianrecords_pass2_summary.txt`):

| Query | Result |
|---|---|
| `Schönberger` + Nagyvárad (all) | 45 entries: 44 Romania civil-register entries + 1 Arolsen. The only Arolsen entry for Nagyvárad is **Schönberger born Auspitz, Sara, b. 1910** (Arolsen `1.1.41.2/ 4631714`). |
| `Schonberger` + Nagyvárad (no diacritic) | same 45 entries. |
| `Schoenberger` + Nagyvárad (similar spellings) | 1 Arolsen entry only (Sara born Auspitz 1910). |
| `Schönberger` + Nagyvárad, given **Alfréd** | **No entry.** |
| given **Alfred** | **No entry.** |
| given **Alfredo** | **No entry.** |
| given **Fredi** | **No entry.** |
| given **Frigyes** | **No entry.** |
| all towns, given **Alfréd / Alfred / Alfredo / Fredi** (similar) | **No entry for each.** |
| all towns, given **Frigyes** | 1 unrelated Arolsen entry: **SCHÖNBERGER Frigyesné, b. 1902**, 1945–46 survivor list `3.1.1.3/ 78775514` (a woman, wife of a Frigyes; not Alfred). |
| `Schönberger` + Nagyvárad, **born about 1920 (±2 years)** | 3 entries only: Gabriella birth 1918-04-18; Mayer death 1918-05-04; Irma death 1919-03-05. **No 1920 birth entries at all** (because the 1920 books are not indexed). |
| given **Klara** | 1 birth entry: 1915-01-06, book 00058 p.166. |
| given **Emeric / Imre / Ella / Fridolin** | **No entry each** (Fridolin exists in the IDX of book 00060 with locality “–”, outside the Nagyvárad-filtered list). |
| given **Magdolna** | 2 entries: birth 1916-09-02 (book 00059) and death 1916-11-26 (book 00072 p.234). |

**Why no index row exists:** Descoperă’s typed index and IDX PDFs exist only for the digitised books. Since book 00062 (1919–1920) and the 1916–1921 alphabetical index (00098) are not digitised, there is no index row for Alfred. Also note a 2024 Romanian genealogy forum warning that the Bihor transcriptions in Descoperă are poor (AI-like misreadings), so absence from the index is weak evidence even where books are indexed.

### 2.3 Other free sources checked

- **FamilySearch:** `https://www.familysearch.org/search/catalog/1452460` (and record searches) redirected logged-out headed Chrome to `https://ident.familysearch.org/en/identity/login/`. No login was made. The “Hungary, Civil Registration, 1895–1980” collection (1452460) is described as containing browsable births to c. 1920 for Bihar county; with a free login it is the best remote chance to view the Hungarian duplicate of a 1920 Oradea birth. Film/DGS was not identified logged out.
- **Web search:** no free index, transcription, mirror or hosted copy of the 1920 Oradea births was found.
- **Archive holdings:** SJAN Bihor holds the Oradea civil registers; the Jewish community’s own birth registers (e.g., **Births 1881–1950**, shelfmark `BH-F-00032-00087-00765`, not online) are another possible record of Alfred’s birth. Requesting a copy is a paid archive service (90 lei per record, per Zeydele’s 2026 summary); not used here.

**Not found; not proved by absence.** The 1920 birth entry has not been seen.

---

## 3. Goal 2 — The three located pages, read

Full transcriptions and caveats are in `evidence_fredi_europe_pass2/page_readings_pass2.md`. Key points:

### 3.1 Marriage 29 March 1914, register p.169, entry 141 (book 00033)

- Source: `reg_00033_part04.pdf`, PDF page 5 = register p.169; image `BH-FD-00032-01509-00033_0171.TIFF`.
- **Groom:** `Schönberger Jenő`, `kereskedősegéd` (shop assistant), `izr.`, **born 1891. május 18.**, parents **`Schönberger Sámuel`** and **`Bleier Johanna`**; residence Mvárad.
- **Bride:** `Berger Hani`, `varrónő` (seamstress), `izr.`, **born 1890**, residence Mvárad, Rómer u. 5, parents **`Berger Salamon`** and **`Leitmann Regina`**.
- A witness name appears to be “Tóth Lajos” (partly legible).
- **Crops:** `marriage_p005_p005.png`, `marriage_entry141_crop_p005.png`, `marriage_entry141_bride_p005.png`.

**Proves:** the 1914 Oradea marriage of a Jenő Schönberger is the **b. 1891 Jenő, son of Sámuel Schönberger and Johanna Bleier**, marrying **Hani Berger, daughter of Salamon Berger and Regina Leitmann** — i.e. the prior dossier’s “other Jenő” and wife Hanni. **It is not a marriage to Janka Berger.**

### 3.2 Birth 18 April 1918, register p.270, entry 385 (book 00060)

- Source: `reg_00060_part07.pdf`, PDF page 17 = register p.270; image `BH-FD-00032-01509-00060_0342.TIFF`.
- Child: **`Gabriella`**, `leány` (girl), `izr.`; born **1918. ápr. 18.**; registered 1918 April (day looks 29).
- Father: **`Schönberger Jenő`**, `kereskedősegéd`, `izr.`, **age 26**.
- Mother: **`Berger Hani`**, `izr.`, **age 27** (second digit has a descender; could be misread; father’s 26 is clear; 27 fits the 1916 Hani age 26).
- Address: **Nagyvárad, Szacsvay u. 10.**
- Right page later Romanian annotation: “Înscrisă din oficiu la 29 Aprilie 1945. **Actul de moarte No. 1132 din 2 Septembrie 1945** … 13 Decembrie 1945” — an ex officio 1945 registration citing a death act no. 1132 of 2 September 1945 (not itself the date of death).
- **Crops:** `gabriella_birth_p017.png`, `gabriella_entry385_full_p017.png`, `gabriella_entry385_note_p017.png`, `gabriella_mother_name_p017.png`, `gabriella_address_zoom_p017.png`, `gabriella_parents_zoom_p017.png`.

**Answer to the direct question:** the father reads **Jenő**; the mother reads **Hani (Berger)**, **not Janka**. The record therefore does **not** say “parents Jenő and Janka”; it names the same couple as the 1914 marriage.

### 3.3 Birth 2 September 1916, register p.240, entry 431 (book 00059)

- Source: `reg_00059_part05.pdf`, PDF page 34 = register p.240; image `BH-FD-00032-01509-00059_0309.TIFF`.
- Child: **`Magdolna`**, `leány`, `izr.`; **born 1916. szept. 2.**; registered **1916. okt. 3.**
- Father: **`Schönberger Jenő`**, `kereskedősegéd`, `izr.`, **age 25**.
- Mother: **`Berger Hani`**, `izr.`, **age 26**.
- Address: **Nagyvárad, Templomtér 13.**
- **Crops:** `magdolna_p034_035_p034.png`, `magdolna_entry431_full_p034.png`, `magdolna_address2_p034.png`, `magdolna_mother_600_p034.png`.

**Proves:** the 2 Sep 1916 Magdolna is a daughter of **Jenő Schönberger and Hani Berger** (same couple as 1914 marriage and 1918 Gabriella). The index also records a **Magdolna Schönberger death on 26 Nov 1916** (book 00072 p.234, image `00072_0236.TIFF`) — image not read; likely this infant, but unconfirmed. This Magdolna is **not** the prior dossier’s Madeleine unless the family date (2 Oct 1916) is wrong.

---

## 4. Goal 3 — Other Oradea Schönberger births in the same registers (index rows)

From the IDX PDFs of books 00058, 00059, 00060, 00061 and the Hungarian Records list (full table: `oradea_schonberger_birth_index_rows.tsv`):

| Name | Event | Date | Book | Page | TIFF image | cid | Read? |
|---|---|---|---|---|---|---|---|
| Schonberger Karolina | Birth | 1912-03-24 | `BH-F-00032-01509-00015` | 137 | `00015_0176.TIFF` | 9746998 | index only |
| Schonberger **Klara** | Birth | 1915-01-06 | `BH-F-00032-01509-00058` | 166 | `00058_0206.TIFF` | 9919010 | index only |
| Schonberger **Magdolna** | Birth | 1916-09-02 | `BH-F-00032-01509-00059` | – | `00059_0309.TIFF` | 9919011 | **read: parents Jenő & Hani** |
| Schonberger **Pal** | Birth | 1917-01-21 | `BH-F-00032-01509-00060` | 27 | `00060_0036.TIFF` | 9919012 | index only |
| Schonberger **Fridolin** | Birth | 1917-03-20 | `BH-F-00032-01509-00060` | 56 | `00060_0073.TIFF` | 9919012 | index only (locality “–”) |
| Schonberger **Gabriella** | Birth | 1918-04-18 | `BH-F-00032-01509-00060` | 270 | `00060_0342.TIFF` | 9919012 | **read: parents Jenő & Hani** |
| Schonberger Magdolna | Death | 1916-11-26 | `BH-F-00032-01509-00072` | 234 | `00072_0236.TIFF` | 9919030 | index only |
| Schonberger Samuel | Death | 1916-10-30 | `BH-F-00032-01509-00072` | 207 | `00072_0209.TIFF` | 9919030 | index only |

- **No entries** for Emeric/Imre, Ella, Fredi, Alfred, Alfredo or Alfréd in any online IDX (books 00058–00061) or in Hungarian Records (Nagyvárad).
- **No second Magdolna/Madeleine** birth in books 00058–00061.
- **Book 00061** (births 1918-06-25 to 1919-10-10) IDX has **no** Schonberger/Magda rows at all.
- **Klara (b. 6 Jan 1915)** comes 9 months after the 29 Mar 1914 marriage and could be a first child of Jenő & Hani; **Pal (b. 21 Jan 1917)** comes only 4.5 months after Magdolna (2 Sep 1916), so he cannot be Hani’s child — likely another Schönberger family. Parents of Klara, Pal and Fridolin were not read (their register parts were not downloaded). Index rows only; do not assign them as siblings yet.

### 4.1 Madeleine / Magda 1916

- No birth entry for a second Magdolna/Madeleine was found in book 00059 (1915–1916), 00060 (1916–1918) or 00061 (1918–1919). The only 1916 Magdolna is the daughter of Jenő & Hani, born **2 Sep 1916**.
- This conflicts with Madeleine’s family/Rio-card date **2 Oct 1916**: one mother could not bear both on 2 Sep and 2 Oct 1916, and the indexed 26 Nov 1916 death of Magdolna (if it is this infant) would rule her out as Madeleine. Possible explanations (unresolved): (a) the family date is off by a month and/or the death index is another Magdolna; (b) Madeleine was born elsewhere/under another record not in these books; (c) there are two Jenős/mothers and our Jenő+Janka’s records are elsewhere. This does not change Fredi’s own 31 Mar 1920 data, but it matters for identifying Fredi’s parents.

---

## 5. What this does to the family reconstruction (important for integration)

1. **The prior “two Jenős” separation is now doubtful.** The civil register shows **one** Jenő with full details: born **18 May 1891**, parents **Sámuel Schönberger and Johanna Bleier**, shop assistant, married **29 Mar 1914** to **Hani Berger** (b. 1890, parents Salamon Berger and Regina Leitmann). He is the man Yad Vashem 17492892 calls “Jeno Schonberger b. 18 May 1891, parents Szamuel and Johanna Bleier, wife Hanni née Berger,” deported 1944 and died at Wille 9 Feb 1945. His civil-record children include **Magdolna (b. 2 Sep 1916)** and **Gabriella (b. 18 Apr 1918)**.
2. **Gabriella’s Page of Testimony says mother “Janka”, not Hani.** The Page of Testimony was submitted by her husband Tibor Stern; the Yizkor list also says Janka. “Janka”, “Hani” and the “Johanna” on Madeleine’s 1961 Rio immigration card are all diminutives/forms of Johanna; they may be the same woman, but that is not proved. The reverse possibility — that the civil-record Gabriella is a different child and our Gabriella’s birth is elsewhere — remains open, though the name + April 1918 Oradea match is otherwise exact.
3. **If Hani = Janka**, then the b. 1891 Jenő is also the father of Madeleine (assuming the PoT/Yizkor couple is the same), and the prior dismissal of the b. 1891 Jenő as “the other Jenő” was wrong. Fredi/Alfred b. 31 Mar 1920 would then be a child of this same Jenő & Hani/Janka; his birth register (00062, not online) should name them. **If Hani ≠ Janka**, our Jenő+Janka remain undocumented in the civil registers located so far, and Madeleine’s own birth record is still missing.
4. **What remains proved vs not:**
   - **Proved from images:** the 1914 marriage is Jenő b. 1891 (Sámuel & Johanna Bleier) + Hani Berger (Salamon & Regina Leitmann); the 1916 Magdolna and 1918 Gabriella births are children of Jenő + Hani.
   - **Still index/PoT-only:** Yad Vashem PoT 3916937 calling Gabriella’s mother Janka; Yizkor entry Jenő/Janka; the link of Fredi/Alfred b. 1920 to any parent.
   - **Not found:** Alfred/Alfréd’s 1920 birth entry; Madeleine’s 2 Oct 1916 birth entry; the death record of Magdolna (image); any record naming Fredi’s parents.

---

## 6. Goal 4 — 1940–1952 transit/emigration check

Quick only: no pre-1953 emigration/transit record for Alfred Schönberger b. 1920 Oradea was found. Checks: web searches (Alfred/Alfréd/Alfredo Schonberger + DP camp/refugee/1946–1952/Brazil) returned no relevant hit; Hungarian Records’ Arolsen index for all towns has no Alfred/Alfréd/Alfredo/Fredi Schönberger (only the unrelated Frigyesné b. 1902 and Sara born Auspitz b. 1910 for Nagyvárad area); Arolsen’s CM/1 Care & Maintenance files and emigration nominal rolls to Brazil (3.1.3.2) were not name-searchable here. No conclusion beyond “not found”.

---

## 7. Access failures and technical notes (exact)

- **Descoperă 1920 birth books not online:** cota pages `cota_9919014.html`, `cota_9919015.html` and cid 15534171 contain no `api/media/file` links. This is the direct reason no index row or image exists for Alfred’s 1920 birth.
- **Descoperă PDF access:** only whole-part PDFs (95–104 MB), no per-page endpoint; `Accept-Ranges` absent; a `Range: bytes=0-999` request returned **HTTP 200 with full Content-Length** (Range ignored); single connection ~40–57 KB/s, parallel connections each ~55–57 KB/s. Because no resume is possible, earlier partials (32 MB, 15 MB) were lost when processes ended. Final 3-way parallel run completed:
  - `reg_00033_part04.pdf` — 103,653,816 bytes, 51 pages; target register p.169 at PDF p.5.
  - `reg_00060_part07.pdf` — 95,500,425 bytes, 51 pages; target register p.270 at PDF p.17.
  - `reg_00059_part05.pdf` — 103,660,173 bytes, 68 pages; target register p.240 at PDF p.34.
  All three are saved in `evidence_fredi_europe_pass2/` with rendered pages and crops.
- **FamilySearch:** search and catalog redirect logged-out Chrome to identity login; no login attempted.
- **Arolsen Archives:** direct site search had been unusable in pass 1; not retried at scale here (index via Hungarian Records used).

---

## 8. Files written (pass 2 only)

- `research/schonberger/fredi_europe_pass2.md` (this file)
- `research/schonberger/fredi_europe_pass2_findings.json` (structured)
- `research/schonberger/evidence_fredi_europe_pass2/`:
  - `page_readings_pass2.md`, `access_notes_pass2.md`
  - `oradea_birth_books_online_status.tsv/.json`, `oradea_children_parsed.tsv`, `oradea_schonberger_birth_index_rows.tsv`
  - `hungarianrecords_results_pass2.json`, `hungarianrecords_queries_pass2.json`, `hungarianrecords_pass2_summary.txt`
  - `descopera_births_00015_IDX.pdf`, `descopera_births_00058_IDX.pdf`, `descopera_births_00059_IDX.pdf`, `descopera_births_00060_IDX.pdf`, `descopera_births_00061_IDX.pdf`, `descopera_deaths_00072_IDX.pdf`, `descopera_marriages_00033_IDX.pdf`
  - Cota pages/HTML/JSON: `cota_9919011.html`, `cota_9919012.html`, `cota_9919013.html`, `cota_9919014.html`, `cota_9919015.html`, `cota_meta_*.json`, `node_children_test_100.json`, `auto_tree_9746791.json`
  - Register PDFs: `reg_00033_part04.pdf`, `reg_00059_part05.pdf`, `reg_00060_part07.pdf`
  - Rendered pages/crops: `marriage_p005_p005.png`, `marriage_entry141_crop_p005.png`, `marriage_entry141_bride_p005.png`, `gabriella_birth_p017.png`, `gabriella_entry385_full_p017.png`, `gabriella_entry385_note_p017.png`, `gabriella_mother_name_p017.png`, `gabriella_address_zoom_p017.png`, `gabriella_parents_zoom_p017.png`, `gabriella_ages2_p017.png`, `magdolna_p034_035_p034.png`, `magdolna_entry431_full_p034.png`, `magdolna_address2_p034.png`, `magdolna_mother_600_p034.png`, plus intermediate page renders
  - Helper scripts in the same folder (`descopera_*.py`, `parse_idx.py`, `inspect_pdf.py`, `contact_sheet.py`, `render_pages.py`, etc.)

---

## 9. Recommended next steps (short)

1. **Order Alfred’s 1920 birth entry from SJAN Bihor** (or view at archive): cite register **`BH-F-00032-01509-00062` (1919.10.10–1920.08.14)** and alphabetical index **`BH-F-00032-01509-00098` (1916–1921)**; ask for Alfred/Alfréd Schönberger born 31 Mar 1920. This is the single proof point for Fredi’s parents.
2. **FamilySearch with a free login:** browse “Hungary, Civil Registration, 1895–1980” (collection 1452460) for Bihar/Nagyvárad births 1920.
3. **Read Magdolna’s 1916 death entry** (book 00072 p.234, image `00072_0236.TIFF`; likely in part with mediaId 593864) to see whether the 2 Sep 1916 infant died 26 Nov 1916 and confirm parents Jenő & Hani. Also read Klara 1915 (book 00058, image `00058_0206.TIFF`) to see if she is a first child of Jenő & Hani.
4. **Resolve Hani vs Janka:** look for another Jenő–Janka marriage record (other year/book/town), and inspect the original PoT 3916937 / Yizkor entry context. If no separate couple exists, revise the family tree to one Jenő (b. 1891, Sámuel & Johanna Bleier) + Hani/Janka/Johanna Berger.
5. **Find Madeleine’s own birth record** (2 Oct 1916): not in the online Schönberger 1915–1918 IDX; check Jewish community registers (BH-F-00032-00087-00765, not online), other localities, or name variants; check Yad Vashem 12611449 (Magda b. 1918, mother Hani) against the family.
6. **Pre-1953 trail:** manual Arolsen search for Alfred Schönberger b. 31 Mar 1920 (CM/1 files, DP lists, Brazil emigration rolls 3.1.3.2) and Hungarian labor battalion records.
