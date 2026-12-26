# Morton / Goldstein / Jakubowitz (Detroit) — strategic-records pass, 26 December 2026

**Scope.** Apply the research strategies and tools circulated in @ItsCuthulhu's 25 Dec 2026 thread and the `genealogy-agent-skills` repo (surname variants, US vital/census bridge, open archives & books, GPS grading) to the Morton–Goldstein–Jakubowitz line: Częstochowa origins, the 1901 marriage, naturalization/arrival, the Brame and M. A. Jacobs sibling lines, burial records and the open items left by the 25 Dec browser re-pass.

**Method and tools.** Direct HTTP/JSON queries (`python -X utf8`, `urllib`) plus the real Chrome via opencode browse for JS-heavy sites. Skill outputs used: `surname_variants.py variants` for Goldstein, Jakubowicz, Prumnicki, Morton, Brame, Krasner (files in the evidence folder); NARA AAD (NUMIDENT SS-5 files, via browse); record-search at Library and Archives Canada (basic-HTML mode); Bentley Historical Library Detroit Jewish News / Detroit Jewish Chronicle archive (via browse, including `/download_text` endpoints and original page JPEGs from the quod.lib.umich.edu image API); Find a Grave; Internet Archive metadata/text (1950 Toledo telephone directory); DuckDuckGo HTML search. Nothing was purchased; no accounts were created; no living people were contacted; no CAPTCHA/WAF was bypassed.

**Evidence classes used below:** *image* (original record/newspaper page viewed), *index* (database row/extract), *compiled* (derivative), *snippet* (OCR/search snippet only), *negative*, *blocked*. Confidence follows the archive/skill grades: **A / documented**, **B / probable**, **C / possible lead**, **D / unresolved**.

---

## 1. Headline findings

| # | Finding | Class | Confidence |
|---|---|---|---|
| 1 | **Rose Sarah (Goldstein) Jacobs's NUMIDENT SS-5 record** (SSN 364607642) records her mother's maiden name as **HANNAH JAKUBOWICZ**, father **ISRAEL GOLDSTEIN**, birthplace **CZENETOCHOWA, Poland**, birth 23 Jan 1912, other name Rose Sarah Goldstein. This is the first U.S. federal record that spells Hannah's maiden name in its Polish form, matching the 1901 Częstochowa marriage index (GOLDSZTEJN Izrajel × JAKUBOWICZ Chana). | index (NARA AAD, digital abstract) | **A** for the record and for Hannah's maiden name; does **not** by itself prove Hannah–Abraham siblinghood (kept **B/probable, strong**) |
| 2 | **Goldie Morton's obituary was found** — Detroit Jewish News, **11 June 1971, p.51** (the 25 Dec pass recorded this as not found). It names husband Dr. David; son **Dr. Carl of Fort Ord, Calif.**; daughters **Mrs. Alan (Marian) Shapiro of Cleveland** and **Hannah**; three brothers, two sisters, two grandchildren; residence 16215 Oxley, Southfield; died June 8. | image + OCR | **A** |
| 3 | **Marian Morton was Marian Shapiro of Cleveland.** Find a Grave memorial 274319863, **Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio**, 1939–1978, original headstone photo "Beloved Wife & Mother / Marian Shapiro / 1939 [Star of David] 1978". An SSDI-derived entry gives **b. 18 Nov 1939, d. July 1978**. This explains the earlier Michigan-only negative searches. | image + index/compiled | Identity **B/probable (strong)**; exact dates **C/probable (compiled SSDI derivative)** |
| 4 | **Goldstein's Bakery address and opening**: **10230 Dexter Blvd., TOWNSEND 8-4929**, celebrating its **first anniversary in December 1936** (opened c. Dec 1935). Original article and ad, Detroit Jewish Chronicle, **18 Dec 1936, p.11**. Ads for "Goldstein's Bakery, 10230 Dexter" continue in DJN 1944–1955. | image | **A** |
| 5 | **Abraham Jakubowitz's bakery**: "**A. JAKUBOWITZ OPENS NEW BAKERY**" — the **Co-operative Bakery, 9404 Oakland Ave., near Westminster**, grand opening Saturday **19 Dec 1936**; "a veteran in local baking circles, having spent the last **30 years** in the baking business" (i.e. since c. 1906, matching the 1948 death certificate's "in this community 42 yrs."). Original ad and article, Detroit Jewish Chronicle, **18 Dec 1936, p.5 and p.11**. | image | **A** |
| 6 | Israel Goldstein and Abraham Jakubowicz were **both bakers in Detroit in 1936**, a new occupational link between the two households (context, not proof of siblinghood). | image | **A** (fact), **C** (inference) |
| 7 | **Subsequent family obituaries located**: Carl Goldstein (DJN 24 Apr 1987 p.102), Mollie Gelberg (DJN 3 Jan 2003 p.112), Abraham Jakubowicz unveiling notices (April 1949, Chronicle and News). | OCR | **A** (newspaper text) |
| 8 | A **Mendel Jakubowicz** family in Detroit (15855 Northlawn; d. 29 Sep 1947; wife Gitla; son David Jay; sister Mrs. Harry L. Zale; came via Danzig in 1938) is a separate Jakubowicz family — no parent/sibling overlap with Abraham/Hannah; **not linked**. | OCR | not linked (C/D) |
| 9 | **1901 Częstochowa marriage act 51 and the children's birth acts were NOT viewed.** Szukaj w Archiwach is behind an Imperva interactive challenge; the new JRI-Poland search requires a researcher account to view full results; JewishGen search now returns `NOT_LOGGED_IN`; FamilySearch/Ancestry remain login/paywall-gated. | blocked | — |
| 10 | **Brame / M. A. Jacobs not found.** No Brame burial in Toledo's Jewish cemeteries on Find a Grave, no Brame surname in the August 1950 Toledo telephone directory, no Brame in Toledo city FG results, no relevant Brame in the Bentley archive; no M. A. Jacobs record identified. | negative | — |

---

## 2. Findings in detail

### 2.1 NUMIDENT SS-5 record for Rose S. Jacobs — Hannah's maiden name "JAKUBOWICZ" (new, grade A)

- **Source.** NARA Access to Archival Databases (AAD), Records of the Social Security Administration, Numerical Identification Files (NUMIDENT), Series `s=5057`, file unit **Application (SS-5) Files, 1936–2007 (Last Names H through J)** (`dt=3429`), search `FIRST NAME = ROSE`, `LAST NAME = JACOBS`, `DATE OF BIRTH (YEAR) = 1912`, 4 matches; the match is **SSN 364607642** (full-record URL contains `rid=5854019`; AAD record-detail page saved as `aad_numident_rose_jacobs_364607642.html`).
- **Fields read:**
  - SOCIAL SECURITY NUMBER **364607642**; FORM 1 (SS-5, original SSN).
  - FIRST NAME **ROSE**; MIDDLE NAME **S**; LAST NAME **JACOBS**; OTHER NAME **ROSE SARAH GOLDSTEIN**.
  - DATE OF BIRTH **01/23/1912** (January 23, 1912); SEX Female; RACE White.
  - **MOTHER'S FIRST NAME HANNAH; MOTHER'S LAST NAME JAKUBOWICZ.**
  - **FATHER'S FIRST NAME ISRAEL; FATHER'S LAST NAME GOLDSTEIN.**
  - **PLACE OF BIRTH CITY CZENETOCHOWA; STATE OR FOREIGN COUNTRY OF BIRTH Poland.**
  - CYCLE DATE 1983-12-06; CARD ISSUED CODE N.
- **Why it matters.** It matches the family's Rose (Sura Rojza, b. 23 Feb 1912, Częstochowa; married Harry Jacobs) and is a direct U.S. federal record naming her parents **Israel Goldstein and Hannah Jakubowicz**, with Częstochowa as birthplace. The spelling **JAKUBOWICZ** (not "Jacobs") independently matches the JRI-Poland index of the **1901 Częstochowa marriage act 51 (GOLDSZTEJN Izrajel × JAKUBOWICZ Chana)** and the Hebrew stones (Hannah "Chana bat Mordechai David"; Abraham "Avraham ben R' Mordechai David"). It does not itself state that Hannah and Abraham were siblings, so that link stays **probable (strong), not proved**.
- **Discrepancy noted.** The SS-5 gives the birth date as **23 January 1912**, whereas the family/JRI data give **23 February 1912** (Sura Rojza, 1912 act 96). Day 23 agrees; the month differs (January vs February). No evidence which is right; the SS-5 is informant-supplied.

### 2.2 Goldie Morton obituary found — DJN, 11 June 1971, p.51 (corrects a 25 Dec negative)

- **Source.** *Detroit Jewish News*, Friday **11 June 1971, p.51** (Bentley Historical Library, `https://digital.bentley.umich.edu/djnews/djn.1971.06.11.001/51`; page text via `/download_text`; original page JPEG downloaded and cropped: `djn_1971-06-11_p51_goldie_morton_obit_crop.jpg`).
- **Text:** "GOLDIE MORTON, 16215 Oxley, Southfield, died June 8. She leaves her husband, Dr. David; a son, Dr. Carl of Fort Ord, Calif.; two daughters, Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; three brothers, two sisters and two grandchildren."
- **Notes.**
  - The 25 Dec report recorded "no obituary found" for 11 and 18 June 1971; the notice is on p.51 of the 11 June issue.
  - "Dr. Carl of Fort Ord, Calif." in June 1971 corroborates the family record of Dr. Carl Bernard Morton's U.S. Army service (Major, discharged 1971) and locates him at Fort Ord at his mother's death.
  - "Mrs. Alan (Marian) Shapiro of Cleveland" identifies the previously unresolved sister **Marian** as living in Cleveland in 1971 — the key to finding her death record (next item).
  - Died 8 June 1971 (matches Michigan death index 60872/4457171).

### 2.3 Marian (Morton) Shapiro — death 1978 in Cleveland, Ohio (new, grade B)

- **Find a Grave 274319863**, "Marian Shapiro", Birth 1939, Death 1978 (aged 38–39), Burial **Zion Memorial Park Cemetery, Bedford Heights, Cuyahoga County, Ohio**; photo added by "Beth Martin" (2024). Original photo downloaded (`fg_274319863_marian_shapiro_photo.jpg`); the stone reads "BELOVED / WIFE & MOTHER / MARIAN SHAPIRO / 1939 [Star of David] 1978". Memorial page saved (`fg_274319863_marian_shapiro.html`).
- **SSDI-derived compiled entry** (AncientFaces directory page, "Marian Shapiro (1939–1978): Nov 18, 1939 – Jul 1978; born on November 18, 1939; died at age 38 years old in July 1978"): no location displayed on that entry; **compiled/derived, not a primary image**. It is consistent with the stone (1939–1978) and the 1971 obituary (Mrs. Alan Shapiro of Cleveland).
- **Husband (context only):** "Alan Jay Shapiro", Cleveland attorney, born 20 Oct 1938 in Cleveland, University of Michigan B.A. 1960 (public professional directory entries; not part of our lineage, recorded only to show a plausible Alan Shapiro in Cleveland).
- **Assessment.** Identity of Marian Morton = Marian Shapiro of Cleveland = the Zion Memorial Park burial is **probable (strong)**: name, married surname, city, death year 1978, and birth year 1939 all converge. Exact dates **18 Nov 1939 – July 1978** are **probable but compiled-only**. This closes the earlier "no Marian Morton record in Michigan/Find a Grave" gap: she died in Ohio. An Ohio death certificate (not freely available for 1978) would supply the exact date and parents.

### 2.4 Goldstein's Bakery and the Co-operative Bakery — original 1936 newspaper pages (new, grade A)

**Goldstein's Bakery (Israel Goldstein)**
- *Detroit Jewish Chronicle*, **18 Dec 1936, p.11**, article "**Goldstein's Bakery on Dexter Celebrates First Anniversary**": "This week marks the first anniversary of G[o]ldstein's Bakery located at **10230 Dexter Blvd.** In the short space of one year it has become recognized as one of the finest and most popular bake shops in Detroit… 'When we opened this shop a year ago we resolved to provide our patrons with the finest baked goods it was possible to bake…'"
- Same page, boxed ad: "FOR YOUR Xmas Dinner — See us for delicious cakes and baked goods — **GOLDSTEIN'S BAKERY** — Best Baked Goods in Town — **10230 DEXTER BLVD. — TOWNSEND 8-4929**."
- Continuations: Bentley search shows "Goldstein's Bakery … 10230 Dexter" ads in DJN 7 Sep 1945 p.66, 20 Sep 1946 p.50, 12 Sep 1947 p.50, 1 Oct 1948 p.62, and (snippets) 1944 p.6, 1949 p.51, 1951, 1954, 1955. Attribution to Israel Goldstein rests on the 1943 DJN obituary ("owner of Goldstein's Bakery on Dexter Blvd."); the 1936 article names the bakery, not the proprietor.
- Evidence: `djc_1936-12-18_p11.jpg` (full page), `djc_1936-12-18_p11_goldsteins_bakery_anniversary_crop.jpg`, `djc_1936-12-18_p11_goldsteins_bakery_ad_crop.jpg`.

**Co-operative Bakery (A. = Abraham Jakubowitz)**
- *Detroit Jewish Chronicle*, **18 Dec 1936, p.11**, article "**A. JAKUBOWITZ OPENS NEW BAKERY**": "The community will be interested in the announcement of A. Jakubowitz who is opening a new bakery on Oakland Ave. near Westminster. The grand opening takes place this Saturday, Dec. 19. It will be known as the Co-operative Bakery. Mr. Jakubowitz is a veteran in local baking circles, having spent the last 30 years in the baking business…"
- Same issue, **p.5**, display ad: "ANNOUNCEMENT! **A. JAKUBOWITZ**, for 30 Years in the Baking Business, Announces the Grand Opening of the **CO-OPERATIVE BAKERY**, **9404 Oakland Ave., near Westminster**, Saturday December 19th" (free souvenirs; cakes to order).
- Evidence: `djc_1936-12-18_p5.jpg` and `djc_1936-12-18_p11.jpg` (full pages), `djc_1936-12-18_p5_jakubowitz_cooperative_bakery_ad_crop.jpg`, `djc_1936-12-18_p11_jakubowitz_opens_new_bakery_crop.jpg`.
- **Why it matters.** (1) It gives Abraham Jakubowitz's Detroit business address and confirms his trade as a baker; (2) "30 years in the baking business" in Dec 1936 → from c. 1906, matching the 1948 death certificate "in this community 42 yrs." (c. 1906) and thus his immigration year; (3) it shows both fathers (Israel Goldstein and Abraham Jakubowitz) running bakeries in Detroit in the same month, a concrete community/occupational tie between the two households.

### 2.5 Other newly surfaced notices (Bentley archive, OCR)

- **Abraham Jakubowitz unveiling** (uses "Abraham Jacobs (Jakubowitz)"): DJN 1 Apr 1949 p.24 ("The family of the late Abraham Jacobs (Jakubowitz) announce the unveiling of a monument in his memory at 2 p.m. Sunday, April 10, at Machpelah Cemetery. Rabbi L. Goldman will officiate."); Detroit Jewish Chronicle 1 Apr 1949 p.15 (same, "Rabbi Leo Goldman") and 8 Apr 1949 p.15 (2 p.m. Sunday at Machpelah). No new names.
- **Carl Goldstein obituary**, DJN **24 Apr 1987, p.102**: "CARL GOLDSTEIN, 70, former Detroiter of Ft. Lauderdale, Fla., died April 14 [1987]. He leaves a son, Stephen of Grosse Pointe Park; a daughter, Gretchen Berk of San Francisco, Calif.; three brothers, Seymour Morton, Dr. David Morton of Boca Raton, Fla., and Morris Morton of Cocoanut Creek, Fla.; a sister, Mrs. Harry (Rose) Jacobs of Southfield; and two grandchildren." — confirms the Goldstein→Morton name changes and the siblings' adult names.
- **Mollie Gelberg obituary**, DJN **3 Jan 2003, p.112**: Mollie Gelberg (d. 29 Dec 2002), survived by husband Eddy Gelberg; "sister, Sarah Davis of Southfield … dear sister of the late Al Jacobs, the late Samuel Jacobs, the late Maury Jacobs, the late Rose Mankoff and the late Goldie Morton." — confirms the five predeceased siblings of the Jakubowitz family and that **Maury** (son of Abraham and Dora) used the surname **Jacobs**.
- **Mendel Jakubowicz** (separate Detroit family): DJN **10 Oct 1947, p.18**: "MENDEL JAKUBOWICZ, 15855 Northlawn Ave., died Sept. 29. Services were held at Kaufman Chapel … He leaves his wife, Gitla; a son, David Jay; and a sister, Mrs. Harry L. Zale. Interment was in Machpelah Cemetery." DJN **7 Jun 1946, p.6**: Mendel and Gitel Jakubowicz of 15855 Northlawn bought land in Palestine before emigrating; "They later settled in Danzig and were fortunate in coming to this country in 1938"; son David had just been discharged from the Navy. **Assessment:** no named parent, sibling or town overlap with Abraham/Hannah; his only named sibling is Mrs. Harry L. Zale. **Not linked** — keep only as a possible distant-kin lead (C), not as family.

### 2.6 Burial-place conflict (Clover Hill vs Workmen's Circle) — further facts, still unresolved (D)

- Find a Grave's **Workmens Circle Cemetery** (FG cemetery **2011**) is a **distinct cemetery in Clinton Township, Macomb County, Michigan**, administered by Hebrew Memorial Chapel, with its own sections (Beth Yehuda, Turover Aid, etc.); a cemetery search there returns 7 Goldsteins (Frieda, Harry, Henry, Irving, Lily, Malka, Rose) and **no Israel Goldstein**.
- Find a Grave's **Clover Hill Park Cemetery** (FG cemetery **288**) lists **Israel Goldstein** (mem. 233695715, 10 Sep 1873 – 14 Sep 1943), **Hannah Goldstein** (233695706, 10 Jul 1883 – 19 May 1940), **Herman Goldstein** (233695725, 28 Mar 1910 – 13 Nov 1949), **Jonas Goldstein** (233696037, 27 Feb 1903 – 18 Sep 1970), **Carl Goldstein** (233656834, 1917 – 14 Apr 1987) and **Arthur A. Gould** (239897423, 1904 – 2 Dec 1959), all in Clover Hill.
- The 1943 death certificate and the DJN obituary both say **Workmen's Circle Cemetery**; the stone photo on FG is at Clover Hill. Both cannot be literally true of the same burial unless the family/plot was later moved, the funeral home recorded the society affiliation, or one source errs. No Rebecca Goldstein (Israel's 1943 wife) is buried at Clover Hill under that name (the only Rebecca Goldstein there is Rebecca Hoffman Goldstein, 1909–1981). **Unresolved.**

### 2.7 NUMIDENT/AAD — other searches and a rejected homonym

- **Israel Goldstein, SSN 157241360**, DOB **15 Sep 1873**, country USSR, **father OSCAR Goldstein, mother REBECKA POGADIA** (SS-5 abstract; cycle 1983-03-25). **Rejected as our Israel**: his father was Moses Aaron Goldstein and his mother (per the 1943 certificate) "Sarah" (reading uncertain); the names Oscar/Rebecka Pogadia conflict. Recorded as a homonym, not attached (`aad_numident_israel_goldstein_157241360_homonym.html`).
- No AAD SS-5 partial record was found for: **David G. Morton** (born 1907 or 1908; middle initial G; 155 "David Morton" rows and year filters checked), **Seymour (J.) Morton** (0 for first Seymour / last Morton), **Carl Morton** (0) or **Carl Goldstein** b. 1917 (0), **Morris Morton** b. 1920 (0), **Herman Goldstein** b. 1910 (0), **Jonas Goldstein** b. 1903 (0), **Arthur Gould** b. 1904/1905 (0), **Goldie Morton/Jakubowitz** (0 matching). NARA states these files "do not contain records of all Social Security Number applications", so these are negatives for this database only, not proof of absence.

---

## 3. What is new or changed versus the current archive

| Item | Current archive (25 Dec) | This pass |
|---|---|---|
| Hannah's maiden name | "Jakubowicz/Jacobs"; 1901 index names Chana Jakubowicz; death certificates anglicise to Jacobs | **NUMIDENT SS-5 for daughter Rose S. Jacobs names mother "HANNAH JAKUBOWICZ"** (Polish spelling), father Israel Goldstein, birthplace Czenetochowa — federal corroboration of Hannah's maiden name. |
| Goldie Morton obituary | "Not found" (DJN searched 11/18 Jun 1971) | **Found**: DJN 11 Jun 1971 p.51, with full survivor list (husband Dr. David; son Dr. Carl of Fort Ord; daughters Mrs. Alan (Marian) Shapiro of Cleveland and Hannah; 3 brothers, 2 sisters, 2 grandchildren; 16215 Oxley, Southfield). |
| Marian Morton (d. 1978) | No record found; possibly died outside Michigan; exact dates open | **Marian = Marian Shapiro, Cleveland, Ohio**; FG 274319863 at Zion Memorial Park, Bedford Heights, 1939–1978 + stone photo; SSDI-derived b. 18 Nov 1939, d. Jul 1978. |
| Israel Goldstein's occupation/employer | "Owner of Goldstein's Bakery on Dexter Blvd." (1943 obit) | **10230 Dexter Blvd., TOWNSEND 8-4929**; first anniversary Dec 1936 (opened c. Dec 1935); ads continue into the 1950s. |
| Abraham Jakubowitz | Baker at death; "in this community 42 yrs." | **Co-operative Bakery, 9404 Oakland Ave.**, opened 19 Dec 1936; "30 years in the baking business" (c. 1906+), matching his c. 1906 arrival claim. |
| Abraham's family details | Children's names from 1948/1964 obits | Carl Goldstein obit (1987) and Mollie Gelberg obit (2003) add children/grandchildren and confirm Al/Samuel/Maury **Jacobs**; unveiling notices Apr 1949. |
| Detroit Jakubowicz surname cluster | — | Mendel Jakubowicz family identified and **not linked** (separate, arrived 1938 via Danzig). |
| Israel arrive/Canada | Candidate "Israel Goldestein" 19 Dec 1920 (Ancestry index), unconfirmed | **LAC passenger-list search**: "Goldestein" 0 hits; "Israel Goldstein" 7 hits, all 1898–1907 plus two Canadian naturalization lists (1922–23, 1945) — none matches 1920. Candidate still unconfirmed; LAC index gives no 1920 corroboration. |
| Burial conflict | Clover Hill (FG) vs Workmen's Circle (certificate/obit) | Workmen's Circle Cemetery is a separate Clinton Twp. cemetery (FG 2011) with no Israel Goldstein listed; Clover Hill (FG 288) lists Israel, Hannah, Herman, Jonas, Carl, Arthur A. Gould. Conflict remains **D**. |
| Siblinghood Hannah–Abraham | Probable (strong), not proved | **Unchanged: probable (strong), not proved.** The NUMIDENT record names Hannah Jakubowicz (matching the 1901 marriage index) but names no sibling. |

---

## 4. Negative searches and blocked items

| Search | Where | Result |
|---|---|---|
| 1901 Częstochowa marriage act 51 and children's births (images/transcription) | Szukaj w Archiwach (`https://www.szukajwarchiwach.gov.pl/`) | **Blocked**: Imperva interactive challenge ("Request unsuccessful. Incapsula incident ID …"); not retried/solved. |
| Same | JRI-Poland new search (`https://jri-poland.org/search/`) | Search is free but "A JRI-Poland researcher account is required to view full results"; login wall, no account created. |
| Same | JewishGen Poland collection (`/databases/searchjson.php`) | `401 {"error":"NOT_LOGGED_IN"}` — search now requires login. |
| Same | Geneteka (`geneteka.genealodzy.pl`) | No Częstochowa Jewish (mojż.) parish exists in any province for B/M/D (checked all 17 province lists); Częstochowa's Jewish registers are not indexed there. |
| Częstochowa scans on Skanoteka | `skanoteka.genealodzy.pl` | Site indexes AP Częstochowa units but is JS-driven and points to SzWA (blocked); no direct scan path obtained. |
| SS-5/NUMIDENT for David G., Seymour, Carl, Morris, Herman, Jonas, Arthur, Goldie | NARA AAD `dt=3429/3432/3428/3434/3447` | No matching partial SS-5 records (see §2.7; AAD coverage is partial). |
| Israel Goldstein SS-5 | NARA AAD `dt=3428`, SSN 157241360 | Found a homonym (father Oscar, mother Rebecka Pogadia) — rejected. No matching Israel b. 1873 with parents Moses Aaron/Sarah. |
| LAC passenger lists, 1865–1935 | `recherche-collection-search.bac-lac.gc.ca` (basic HTML) | "Goldestein": 0 results; "Israel Goldstein": 7 results, none 1920 (GALLIA 1898 age 22; CANADA 1907 age 20; LAKE ONTARIO 1902 age 28; LAKE HURON 1900 age 7; CANADA 1907 age 40; naturalization lists 1922–23 and 1945). 1920 Ocean Arrivals (Form 30A) not in this searchable dataset. |
| Brame in Toledo Jewish cemeteries | Find a Grave cemeteries 444322 (Beth Shalom), 40628 (Toledo Hebrew), 2402917 (Anshai Sfard) | No Brame/Bram/Brahm/Braham/Braun Brame burials (only unrelated Braun/Bramson). |
| Brame in Toledo | Find a Grave city search (locationId city_110319) | No Brame (2 fuzzy Bramel + 1 unrelated). |
| Brame in Toledo, Aug 1950 | Internet Archive, *Toledo and vicinity telephone directory* (`toledovicinityte00ohio`) | 88 "Brame" OCR hits, all references to **Brame Place** (a street); no Brame surname subscriber. |
| Brame, 1950 census | NARA 1950 API, Ohio/Lucas Co. | 10 fuzzy pages; no OCR name matching Bram-/Brahm-/Bram- (weak negative; NARA name index is noisy). |
| Brame in Detroit Jewish press | Bentley archive (DJC/DJN) full text | Only Abraham's 1948 obituary (Mrs. D. Brame of Toledo); other Brame hits unrelated (Samuel S. Brame memorial donations 1937, Howard Brame student 1938–39, Irving Brame author 1950, Brame Place ads); no obituary linking them. |
| M. A. Jacobs of New York | Bentley, Find a Grave, general web | Not identified. |
| Rebecca (Krasner/Krasnow) Goldstein (Israel's 1943 wife) | Bentley archive "Rebecca Goldstein", "Krasnow", "Krasner" 1940–55; Find a Grave Clover Hill | No marriage or obituary matching; no Rebecca Krasnow/Krasner Goldstein in Clover Hill; only unrelated hits. Still open. |
| Mendel Jakubowicz as Abraham's brother | Bentley archive, DJN 10 Oct 1947; 7 Jun 1946 | Separate family (wife Gitla, son David Jay, sister Mrs. Harry L. Zale; arrived 1938 from Danzig); not linked. |
| Israel Goldstein obituary/other searches for "Hannah Goldstein" in DJN | Bentley archive | Only unrelated/modern yahrzeit lists; no new obituary (Hannah died 1940, before DJN began in 1942). |

**Access notes.** NARA AAD began returning intermittent `403 Forbidden` after roughly 30 rapid queries; pauses of ~6 s allowed further queries. AAD's full-record URLs are session-scoped (`rlst`/`rid` parameters) — the saved HTML files are the stable evidence.

---

## 5. What remains open / blocked (prioritized)

1. **1901 Częstochowa marriage act 51 (GOLDSZTEJN Izrajel × JAKUBOWICZ Chana) and the children's birth acts (1902/111, 1905/245, 1906/35, 1907/587, 1910/166, 1912/96)** — still the record most likely to name Hannah's parents directly and prove the Hannah–Abraham sibling link. Needs one of: a JRI-Poland researcher account (free), FamilySearch login, or access to SzWA without the bot challenge / on-site at AP Częstochowa. Not obtained this pass (blocked).
2. **Hannah–Abraham siblinghood** — remains **probable (strong)**; the new NUMIDENT record confirms Hannah's maiden name JAKUBOWICZ but does not name a sibling.
3. **Marian (Morton) Shapiro exact dates and Ohio death certificate** — 18 Nov 1939 – July 1978 (SSDI-derived compiled entry); an Ohio death certificate (not freely available for 1978) would confirm exact date and parents. Also check Cleveland Jewish News/Plain Dealer obituaries (subscription archives).
4. **Mrs. D. Brame of Toledo** and **M. A. Jacobs of New York** — not found; leads: Toledo 1940/1948 city directories (not on IA for those years), Ohio death index, Toledo Blade obituaries (subscription), New York death index/obituaries. Note LAC/1950/phone book/FG negatives above.
5. **Israel Goldstein's 1920 arrival** — Ancestry candidate "Israel Goldestein" (19 Dec 1920, Montreal) remains unconfirmed; not in LAC's indexed passenger lists. Ancestry image `CANIMM1913PLIST_2000908420-00336` still paywalled.
6. **Israel's 1943 wife Rebecca Krasner/Krasnow** — no marriage, death or burial record found (not in Clover Hill).
7. **Burial conflict** Workmen's Circle vs Clover Hill — unresolved; Clover Hill Park / Workmen's Circle burial cards would settle it.
8. **Carried-over blocked items** (unchanged): David G. Morton's Declaration of Intention 61201/206234 (image 007792452_01182) and final papers 1192/554163; Goldie's 1951 naturalization; Ontario marriage registration 16 Aug 1932 Windsor; 1930/1940 census images; SS-5 images; 1942 Old Man's Draft (FamilySearch/Ancestry login).
9. **Holocaust victims** — no new named record this pass; no victim is proved to be a relative; nothing added.

---

## 6. Files written (all new)

**Report and data**
- `research/morton/strat_dec26_morton.md` (this report)
- `research/morton/strat_dec26_morton_findings.json`

**Evidence — `research/morton/strat_dec26_morton_evidence/`**
- `aad_numident_rose_jacobs_364607642.html` — NARA AAD NUMIDENT/SS-5 full-record page for Rose S. Jacobs (SSN 364607642) [index abstract, saved page]
- `aad_numident_israel_goldstein_157241360_homonym.html` — AAD NUMIDENT page for rejected homonym Israel Goldstein (SSN 157241360)
- `djn_1971-06-11_p51.jpg` + `djn_1971-06-11_p51_goldie_morton_obit_crop.jpg` — DJN 11 Jun 1971 p.51 and obituary crop
- `djc_1936-12-18_p11.jpg`, `djc_1936-12-18_p11_jakubowitz_opens_new_bakery_crop.jpg`, `djc_1936-12-18_p11_goldsteins_bakery_anniversary_crop.jpg`, `djc_1936-12-18_p11_goldsteins_bakery_ad_crop.jpg`
- `djc_1936-12-18_p5.jpg`, `djc_1936-12-18_p5_jakubowitz_cooperative_bakery_ad_crop.jpg`
- `djn_1948-08-27_p14_abraham_obit_crop.jpg` — crop of the 1948 Abraham Jakubowitz obituary confirming "Mrs. D. Brame of Toledo" and "M. A. Jacobs of New York"
- `fg_274319863_marian_shapiro.html` + `fg_274319863_marian_shapiro_photo.jpg` — Find a Grave memorial and original headstone photo
- `variants_Goldstein.json`, `variants_Jakubowicz.json`, `variants_Prumnicki.json`, `variants_Morton.json`, `variants_Brame.json`, `variants_Krasner.json` — `surname_variants.py` outputs

No existing files were modified; nothing was committed.

---

## 7. Citation URLs (principal)

- NARA AAD NUMIDENT series: `https://aad.archives.gov/aad/series-description.jsp?s=5057&cat=all&bc=sl`; Rose S. Jacobs full record: `https://aad.archives.gov/aad/record-detail.jsp?dt=3429&mtch=4&cat=all&tf=F&sc=31504,31432,31460,31508,31445,31446,31447,31491,31466&bc=sl,fd&txt_31432=ROSE&op_31432=0&nfo_31432=V,15,1900&txt_31508=JACOBS&op_31508=0&nfo_31508=V,20,1900&txt_31447=1912&op_31447=3&nfo_31447=N,4,1900&rpp=10&pg=1&rid=5854019&rlst=5835094,5843042,5851195,5854019`
- DJN 11 Jun 1971 p.51: `https://digital.bentley.umich.edu/djnews/djn.1971.06.11.001/51`
- DJC 18 Dec 1936 p.5: `https://digital.bentley.umich.edu/djnews/djc.1936.12.18.001/5`; p.11: `https://digital.bentley.umich.edu/djnews/djc.1936.12.18.001/11`
- DJN 24 Apr 1987 p.102: `https://digital.bentley.umich.edu/djnews/djn.1987.04.24.001/102`
- DJN 3 Jan 2003 p.112: `https://digital.bentley.umich.edu/djnews/djn.2003.01.03.001/112`
- DJN 10 Oct 1947 p.18: `https://digital.bentley.umich.edu/djnews/djn.1947.10.10.001/18`; DJN 7 Jun 1946 p.6: `https://digital.bentley.umich.edu/djnews/djn.1946.06.07.001/6`
- DJN 1 Apr 1949 p.24: `https://digital.bentley.umich.edu/djnews/djn.1949.04.01.001/24`; DJC 1 Apr 1949 p.15: `https://digital.bentley.umich.edu/djnews/djc.1949.04.01.001/15`; DJC 8 Apr 1949 p.15: `https://digital.bentley.umich.edu/djnews/djc.1949.04.08.001/15`
- Find a Grave Marian Shapiro: `https://www.findagrave.com/memorial/274319863`; AncientFaces: `https://www.ancientfaces.com/directory/name/marian-shapiro`
- Find a Grave cemeteries: Clover Hill Park 288 `https://www.findagrave.com/cemetery/288/clover-hill-park-cemetery`; Workmens Circle 2011 `https://www.findagrave.com/cemetery/2011/workmens-circle-cemetery`; Zion Memorial Park 44280 `https://www.findagrave.com/cemetery/44280/zion-memorial-park-cemetery`
- LAC Collection Search result (passenger lists, Israel Goldstein): `https://recherche-collection-search.bac-lac.gc.ca/eng/Home/Result?ST=STAD&DataSource=Genealogy&dataset=Genealogy%7CImmCit%7CPasLisAndBorEnt&q_1=Goldstein%20Israel&q_type_1=q&Operator_q_1=AND&wbdisable=true`
- Internet Archive Toledo 1950 telephone directory: `https://archive.org/details/toledovicinityte00ohio`
- JRI-Poland new search (login-gated): `https://jri-poland.org/search/`; Legacy: `https://legacy.jri-poland.org/jriplweb-legacy.htm`
- Szukaj w Archiwach (blocked): `https://www.szukajwarchiwach.gov.pl/`
