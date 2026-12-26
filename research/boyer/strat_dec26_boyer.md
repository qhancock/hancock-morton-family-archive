# Boyer / Nunnold / Marshall / Mackin and the Alsace deep line — strategy pass (26 Dec 2026)

**Session:** research sub-agent, 26 Dec 2026 (parent: Boyer/Nunnold line).
**Archive baseline:** `C:\Users\Quinn\HancockFamilyHistory` at commit 33f29a7 (`site/data/family.json`: 264 people, 269 sources, 85 artifacts, 124 events, 31 places, 9 chapters).
**Scope:** apply the Cuth (Jacob Cuthbertson, @ItsCuthulhu) `genealogy-agent-skills` strategies (FAN-club neighbours, IA full-text / reverse-address, online-book OCR, $O(\log N)$ index paging, gazette/archive APIs, SS-5/NUMIDENT back doors, Old Man's Draft / passport idea, cemetery indexes, probate/land indexes, open national APIs) and the `surname_variants.py` variant sets to the open leads of the Boyer / Nunnold / Marshall / Mackin line and the Alsace (Wingen) deep-ancestry line.
**What was written:** only `research/boyer/strat_dec26_boyer.md`, `research/boyer/strat_dec26_boyer_findings.json`, and `research/boyer/strat_dec26_boyer_evidence/` (selected original-image crops, OCR extracts, source extracts, variant JSONs; 6.4 MB total). No existing file was edited or deleted; `site/`, `tools/` and other agents' folders were not touched. Nothing was committed.

**Evidence labels used below**
- **image viewed** — I opened the actual image (original register page / cropped original, headstone, printed directory OCR page, etc.) and saved a copy or crop.
- **compiled source (OCR)** — OCR text of a compiled genealogy (e.g., Blum, *Einwohner von Hornbach 1798–1875*), read through the public FamilySearch Books search-inside endpoint; the book's page image itself requires sign-in and was NOT viewed.
- **OCR of printed source** — OCR text of a digitised printed directory / telephone book (Internet Archive `djvu.txt`); the scan image was not opened.
- **index extract** — a derived index (e.g., Monroe County NY GenWeb interment index, Find a Grave, Ancestry preview listing); original record not viewed.
- **derivative tree** — Merkel TNG, WikiTree, Geneanet member trees; dates/places only, not proof.
- **negative / blocked** — logged below.

---

## 0. Access log — what worked, what was refused

| Source | Result |
|---|---|
| **FamilySearch Books — "search inside" public endpoint** (`familysearch.org/library/books/api/altopages?item_id=...`) | **Worked without login.** Full OCR text of matching pages is returned, page by page. This is how the Hornbach Ortssippenbuch was read (44 pages for "Nunold"). The "VIEW INSIDE" link itself goes to `ident.familysearch.org` sign-in (not used). |
| **Archives d'Alsace / Archives du Bas-Rhin** (`archives67.alsace.eu`, formerly `archives.bas-rhin.fr`) | In the real Chrome the Anubis check cleared by itself (no CAPTCHA solved). The site returned **503 "Site fermé : maintenance en cours"** on the first tries at ~04:23 UTC, then came back at ~05:00 UTC; the état-civil search worked. **Original register images and IIIF endpoints are open** (`/iiif/.../full/max/0/default.jpg`), and were used to download the registers. Site notice: Archives closed 28 Dec–4 Jan; Strasbourg site closed from 24 Dec for works. |
| **Internet Archive full-text search (FTS)** (`/services/search/beta/page_production/?service_backend=fts`) | Worked via the skill's CLI (`ia-fulltext`); 400 errors on some boolean queries; **`ia-address` not needed** because I used the same FTS endpoint with plain queries. Metadata search (`advancedsearch.php`) and `djvu.txt` downloads used for directories, Adjutant-General reports, and the 1975 Mount Calvary cemetery book. |
| **Find a Grave** | Public pages render without login (text read in the browser). Used for Anna Maria Nunnold (172767952), Henry Nunnold (172767959), pointed hints. |
| **Ancestry (not signed in)** | Global search result previews are public but mask most values; collection-scoped searches redirect to `/account/create`, record pages to sign-up. Used only as index-only finding aid (extracts in `ancestry_findagrave_preview_extracts.txt`). |
| **Hoosier State Chronicles** (`newspapers.library.in.gov`) | Cloudflare challenge cleared in real Chrome; dated search works. `urllib` gets HTTP 403. "Robineau" 1873–1876 → no results. |
| **Holy Sepulchre Cemetery Rochester** | `mcnygenealogy.com/cem/` (Monroe County GenWeb) has an **index of the Holy Sepulchre interment record book 1871–1883** (Nunnold entries extracted). The cemetery's own "Locate a Loved One" tool (an Oracle APEX app at `behar.info/ords/f?p=145:2`) returned **503 Service Unavailable** (connection pool exhausted) — lot card not obtained. |
| **Toledo Lucas County Public Library obituary lookup** (`obits.toledolibrary.org/obits/`) | HTTP redirect blocked in Chrome; HTTPS connection timed out. The Blade 1971 obituary text remains unviewed. |
| **NYS Historic Newspapers** (`nyshistoricnewspapers.org`) | Cloudflare "Just a moment… Performing security verification" (Ray ID a6fd5ab22c307c90) in Chrome after 8 s wait. Not bypassed, no retry loop. Still blocked. |
| **FamilySearch record/image pages** | Sign-in required; not accessed. |
| **Archion / Matricula for Hornbach** | Not reached as a free original-image route; the *Einwohner von Hornbach* book (compiled) was used instead. |

**Scripts run** (from `C:\Users\Quinn\tools\genealogy-agent-skills`, unmodified):
`surname_variants.py variants` for Nunnold (german) → `["Nunnold","Nunold"]`; Boyer (french) → `["Boyer"]`; Marshall (german) → `["Marshall","Marshal"]`; Mackin (scots-ulster) → `["Mackin","kin","M'kin","Mckin"]`; Marsal, Kochert (german) → single; Schantz (german) → `["Schantz","Schans","Schanz","Schants"]`. Outputs: `..._evidence/variants_*.json`. `open_archives_cli.py ia-fulltext` smoke test succeeded. `us_vital_census_cli.py` not needed (1950 census index was already noisy in the prior session; the new 1950 phone-directory address is supplied below for a future ED lookup).

---

## 1. Headline findings

### H1 — Henry Nunnold (1841–1896) of Rochester: parents identified in the Hornbach Ortssippenbuch (probable / strong; compiled source + convergence)

**New.** The Hornbach compilation by John Georg Blum, *Einwohner von Hornbach 1798–1875* (445 pp.; FamilySearch Digital Library item 678767, identifier 2820110; read via the public search-inside OCR endpoint), contains a **Johannes NUNOLD**, Schreiner zu Hornbach, `*1812 in Hornbach`, son of **Heinrich NUNOLD** and **Barbara KOCH**, who married on **10 March 1840 in Hornbach** **Anna Maria DIETRICH**, `*30 March 1813 in Hanviller`, daughter of **Johann DIETRICH** and **Magdalena MEYER** of Hanviller — with one son listed: **Johann Heinrich, `*8 August 1840 in Hombach [Hornbach]`** (OCR page 265).

This matches every convergent point around Henry Nunnold (1841–1896) of Rochester:

- Find a Grave 172767952/172767959: Henry Nunnold (1841 – 27 May 1896), Sec. F Lot 98 Space 4N, Holy Sepulchre Cemetery, and **Anna Maria Nunnold (1813 – 18 Aug 1896)**, same lot Space 7N, linked as his mother. Anna Maria Dietrich was born **30 March 1813** — an exact year fit for the grave "1813–1896" (aged 82–83).
- The Merkel TNG tree F5813/F5844 (previously treated as an unsourced conflict) records Henry Nunnold (1841 – 27 May 1896, Rochester) as son of **"John Nunnold" and "Anna Maria Dietrich"**. That couple is real and is in the Hornbach book (Johannes Nunold × Anna Maria Dietrich, m. 1840). The attribution is therefore no longer unsourced; it is derivative corroboration.
- The Hornbach book's *other* Nunnold family — **Johann Heinrich Nunold (b. 23 Oct 1799) × Anna Maria Bickel (b. 30 May 1802)**, married 16 Aug 1824 — lists children Anna Maria Catharina (5 Dec 1824), Maria Dorothea (6 Mar 1827), Heinrich (18 Oct 1829), Charlotta (1832), Jacob (14 Sep 1834), Nicolaus (1837), Dorothea (1839), Elisabetha (19 Sep 1841), Peter (16 Dec 1843), Louisa (1846), Daniel (1848). These are the Rochester Nunnolds of the older dossier: Catharina Kolb (1824–1882), Maria Fuchs (b. 6 Mar 1828 per FG), Heinrich (1829–1901), Jacob (1834–1888), Peter (1843/44–1875). There is **no Henry b. 1841** among them; their 1841 child is a daughter Elisabetha. Johann Heinrich (1799) was a **half-brother of Johannes (1812)** — both sons of Heinrich Nunold (1771–1846), by his two wives Anna Maria Strempel (m. before 1797) and Barbara Koch (m. 1 Aug 1802).
- Peter's son Louis's St. Joseph baptism (1870) "father from Neuhornbach, Pfalz" fits the same Hornbach family. The earlier "probable sibling" reading is now corrected: **the other Rochester Nunnolds are Henry's first cousins, not his siblings**, and **Anna Maria Nunnold (1813–1896) is not the mother of the 1799-family's children** (their mother was Anna Maria Bickel, b. 1802, Hornbach).

**Reconstructed Nunnold / Dietrich ancestry (from the book; compiled source):**

| Generation | Person | Book data |
|---|---|---|
| Henry | **Johann Heinrich ("Henry") NUNOLD** | b. 8 Aug 1840 Hornbach (US records/tombstone: 1841), d. 27 May 1896 Rochester; m. Mary Anna Schneider 1868 (Rochester) |
| Father | **Johannes NUNOLD** | Schreiner zu Hornbach, b. 1812 Hornbach, son of Heinrich Nunold & Barbara Koch; m. 10 Mar 1840 Hornbach (no death recorded in the book) |
| Mother | **Anna Maria DIETRICH** | b. 30 Mar 1813 Hanviller, daughter of Johann Dietrich & Magdalena Meyer |
| Paternal gf | **Heinrich NUNOLD** | Zimmermann und Kalkbrenner zu Hornbach, b. 10 Jun 1771 Hornbach, d. 23 Mar 1846 Hornbach; son of Johannes Balthasar Nunold & Elisabetha Katharina Kühn |
| Paternal gm | **Barbara KOCH** | b. 5 Feb 1773 Eschviller, d. 2 Jan 1853 Hornbach; daughter of Mathias Koch & Katharina Schmidt of Eschviller; m. (2) 1 Aug 1802 Hornbach |
| Paternal ggp | **Johannes Balthasar NUNOLD** & **Elisabetha Katharina KÜHN** | "Schulmeister zu Hombach [Hornbach]" — no dates in the book; children Jacob (b. 1762), Heinrich (b. 1771), Magdalena (b. 1776), Balthasar (b. 1778) |
| Maternal gf | **Johann DIETRICH** | Ackersmann zu Hanviller, b. 1775; m. Magdalena Meyer |
| Maternal gm | **Magdalena MEYER** | b. 1775 in Hanviller, d. 2 Dec 1839 Hanviller; daughter of Georg Meyer (Taglöhner) & Magdalena Henrich |
| Possible earlier gen. (C) | **Johann Nikolaus NUNOLD** & **Anna Maria PORTSCHELLER** | d. 9 Mar 1775 and 8 Jan 1768 Hornbach; children Magdalena (b. 1758), Georg (b. 1763), Catharina Barbara. **No stated link to Johannes Balthasar** — possible father only |

**Grade:** **B+ / probable-to-documented in a compiled source.** The parentage rests on (a) a compiled Ortssippenbuch (not an original register image), (b) the Find a Grave mother link and the exact 1813 birth year in the grave, (c) the Merkel derivative naming the same couple. It is NOT yet an A-grade direct account from an original record naming Henry as son of Johannes and Anna Maria. The single record that would upgrade it: the Hornbach parish/civil baptism of Johann Heinrich (8 Aug 1840), the 1840 Hornbach marriage act of Johannes Nunold & Anna Maria Dietrich (both in Landesarchiv Speyer church books / Bavarian civil registers — not online free), and a Rochester death/burial record for Anna Maria Nunnold (1896) naming her husband/ birthplace.

**Source citation:** John Georg Blum, *Einwohner von Hornbach 1798–1875* (445 pp.), FamilySearch Digital Library item 678767: https://www.familysearch.org/library/books/records/item/678767-einwohner-von-hornbach-1798-1875 (and DDB https://www.deutsche-digitale-bibliothek.de/item/IWL6YJSF4E47EEHQIPTG5KDBQAWD3X7S ; Pfalzbibliothek catalogue https://opac.pfalzgeschichte.de/bib/21005). OCR text of pages 263, 264, 265, 79 and 20 saved in `strat_dec26_boyer_evidence/hornbach_blum_1798-1875_nunold_extract.txt`; raw API results in `fsbook_hornbach_nunold.json`.
**Find a Grave:** https://www.findagrave.com/memorial/172767952/anna-maria-nunnold and https://www.findagrave.com/memorial/172767959/henry-nunnold.
**Merkel:** https://www.merkelsearch.com/gendata/familygroup.php?familyID=F5813&tree=tree1 (F5813, F5844).

**Related Bickel family (the "other" Nunnold mother), from the same book p. 20/264:** Anna Maria Bickel (b. 30 May 1802 **in Hornbach**, not Kleinsteinhausen) was daughter of **Johann Georg Bickel** (Ackersmann zu Hornbach, b. Feb 1761 in Bebelsheim, d. 8 Aug 1835 Hornbach), son of Johann Georg Bickel & Anna Maria Kremp of Bebelsheim, and **Anna Barbara Homberg** (b. 1763 Hornbach, d. 18 Nov 1837 Hornbach), daughter of Konrad Homberg (Schneider) & Anna Maria. This corrects/extends the WikiTree data (which had Bickel born in Kleinsteinhausen and only "aft 1824" dates for the grandparents). Label: compiled source OCR.

---

### H2 — Wingen (Bas-Rhin) civil registers: original images viewed for both marriages/births at the Marsal–Schantz junction (original images; A-grade for the facts on the acts)

**New — moves the MARSAL / KOCHERT / SCHANTZ / DENTZEL generations from Geneanet-tree derivative to original-record verified.** The état-civil registers of **Wingen** (now Wingen-sur-Moder, canton Wissembourg, Bas-Rhin) are online at Archives d'Alsace; I downloaded the relevant registers through the site's open IIIF image endpoints and read the acts.

**(a) Birth of François Charles MARSAL — Wingen, Naissances 1811, acte no. 4 (image viewed).**
Register: "1811 – (1811)", 10 vues, commune WINGEN, cote 4 E (registre d'état civil, naissances 1793–1821); notice ark **https://archives67.alsace.eu/ark:/78665/2126594**, viewer https://archives67.alsace.eu/ark:/78665/2126594/dao/0 ; act on **view 3 of 10** (`FRAD067_0098NUM53701020_03.jpg`). Saved crops: `ad67_wingen_1811_naissance_marsal_acte4.jpg`, `..._register_v03_fullpage.jpg`.

Read from the image (2nd feuillet, right-hand bottom act; marginal note "4. François Charles Marsal … né le 16 février"):
> "Déclaration de naissance faite à la maison commune de Wingen, département du Bas-Rhin, par devant l'Officier de l'État civil, à neuf heures du matin, le dix-sept février mil huit cent onze, d'un enfant du sexe masculin né le seize février à neuf heures du soir, et nommé **François Charles**. — A. Prénoms et nom du déclarant: **Louis Marsal**, âgé de quarante-deux ans, domicilié à Wingen, qualité ou profession: **Cultivateur**. — C. Mère de l'enfant: **Madelaine née Kochert** à Wingen. — Maison où l'accouchement a eu lieu: Maison du dit déclarant. — Premier témoin: **Léonard Walther**, cultivateur, âgé de trente-six ans. — Deuxième témoin: **Sébastien Kochert**, cultivateur, âgé de trente-sept ans. — Les deux témoins domiciliés en cette mairie. … Signatures: Louis Marsal, Sébastien Kochert …"

This is exactly the act number and date given by both Geneanet trees (kiefer, dott); it verifies parents **Louis Marsal** and **Madeleine Kochert**, and the witnesses. The act gives Louis Marsal's age as 42 in Feb 1811 → born c.1768/69 (Geneanet: 1769). (Ages in this hand are cursive; "quarante-deux" is my reading; the names and dates are unambiguous.)

**(b) Marriage of François Charles MARSAL × Françoise SCHANTZ — Wingen, Mariages 1834, acte no. 9 (image viewed).**
Register: "1834 – (1834)", 8 vues, commune WINGEN, mariages 1822–1850; notice ark **https://archives67.alsace.eu/ark:/78665/2126816**, viewer https://archives67.alsace.eu/ark:/78665/2126816/dao/0 ; act on **view 7 of 8**, left-hand page (`FRAD067_0098NUM53702100_7.jpg`). The register's own table (view 2, `..._2.jpg`) lists as no. 9: "**Marsal François Charles × Schantz Françoise — 22 Septembre — 9**". Saved: `ad67_wingen_1834_mariage_marsal_schantz_acte9.jpg`, `..._acte9_parents_detail.jpg`, `ad67_wingen_1834_mariages_table.jpg`.

Read from the image:
> "N° 9. … Mairie de Wingen, arrondissement de Wissembourg, le vingt-deuxième jour du mois de septembre, an mil huit cent trente-quatre … Acte de mariage de **François Charles Marsal**, garçon, majeur, âgé de vingt-trois ans, né à Wingen, département du Bas-Rhin, **le seize février mil huit cent onze**, laboureur à Wingen, fils légitime de **Louis Marsal, aubergiste** cy-présent et consentant, demeurant à Wingen, âgé de soixante-trois ans, et de **Madelaine Kochert**, sans profession, … cy-présente et consentante, demeurant à Wingen; et de **Françoise Schantz**, fille, majeure, âgée de vingt-quatre ans, sans profession, **née à Wingen … le vingt-huit janvier mil huit cent dix**, fille légitime de **Jean George Schantz, laboureur**, … et de **Marguerithe Dentzel**, … demeurant à Wingen, présente et consentante. … Témoins: **Jean Marsal**, âgé de vingt-cinq ans, tonnelier, **frère du futur**; **André Heichelbech**, âgé de trente-un ans, laboureur … de la future; **George Frey**, âgé de cinquante-deux ans, laboureur, **cousin de la future**; **Léonard Walter**, âgé de trente-trois ans, maréchal-ferrant …"

This verifies, from the original act: the 1811 birth date again; the parents Louis Marsal (now an innkeeper/aubergiste, aged 63) and Madeleine Kochert; the bride's parents Jean George Schantz and Marguerithe Dentzel; Françoise's birth date 28 Jan 1810; the four witnesses (matching the Geneanet tree's transcriptions: Jean Marsal 25 tonnelier brother; André Heichelbech 31 "beau-frère de la future" in the tree; George Frey 52 cousin; Léonard Walter 33 Maréchal-ferrant); and the signature of Louis Marsal and Marguerithe Dentzel. (Marguerithe Dentzel's stated age on the act is partly obscured; do not quote a number.)

**(c) Birth of Chrétien (Christian) MARSAL — Wingen, Naissances 1841: register table entry image viewed; act page not found in scans.**
Register: Wingen Naissances 1841, 17 vues, notice ark **https://archives67.alsace.eu/ark:/78665/2126625**, viewer https://archives67.alsace.eu/ark:/78665/2126625/dao/0 ; the alphabetical table is on **views 16–17** (A–M table on view 16: `FRAD067_0098NUM53702360_16.jpg`). On that table (image viewed, `ad67_wingen_1841_naissances_table_marsal_row.jpg`) the row reads:
> "**Marsal** | **Chrétien** | 9 | **Juin** | 9 | **10**"

i.e. Chrétien Marsal, born 9 June 1841, entered as act no. 10 (the "9" is day). **Caveat:** in the scanned register itself, act no. 10 (view 5) is Madeleine Sontag, born 8 April 1841, and act no. 17 (view 7, 9 June 1841) is Noël Walther. I checked all 17 views' act margins and did not find the Marsal act page; the parallel "Wingen-sur-Moder" 1841 naissances register (ark 2127144, 9 vues, 538 series) is a different incomplete 1841 register whose table has no Marsal. So the original register's **index/table** is image-verified for Chrétien's 9 June 1841 birth, but the **act image itself was not located** in the online scans (apparently missing/misfiled, or recorded in another copy). This is still new: the date on the Waterloo headstone (9 June 1841) is confirmed by the Alsace register table.

**Grades:** (a) and (b) **A — original record image viewed**. (c) **B — original register table image viewed; act page not seen**. The next-generation Alsace data (Louis Marsal's parents Jean Marsal & Marie Françoise Eyband; Kochert parents François Charles Kochert & Madeleine Koehler; Schantz parents Léonard Schantz & Marguerite Breuner (paternal), Christian Dentzel & Françoise Éléonore Helbling (maternal); Dentzel parents etc.) remains **Geneanet derivative (C)** — only Louis Marsal, Madeleine Kochert, Jean George Schantz and Marguerithe Dentzel are now original-act verified. Note the act calls the father "Jean **George** Schantz" (not Jean-Georges Frédéric) — record the act form.

---

### H3 — 1894 Seneca County business directory: full transcription of the Waterloo Marshalls and the Seneca Falls Nunnold–Mackin connection (OCR of printed source)

**New (full text; the dossier had only a TCPL snippet).** *Reference business directory of Seneca County, N.Y., 1894-'95* (Internet Archive `cu31924096448950`, also `referencebusines00chil`; OCR text downloaded, extracts in `seneca_county_directory_1894_extracts.txt`). It contains a village-by-village alphabetical directory:

Waterloo Village:
> "**Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln**"
> "Marshall Anna F. Miss, woolen weaver, dau of Christian, Washington"
> "Marshall George L., b 1871, cooper, son of Christian, Washington"
> "Marshall John, b 1877, laborer, son of Christian, Washington"
> "Marshall Kate L. Miss, mill operative, home with her father Christian, Washington cor Lincoln"
> "Marshall Frederick G., b 1865, w Margaret J., meat market, Washington, r h Fayette cor Lincoln"
> "Marshall Lewis, b 1854, w Mary, cooper, owns h Washington"
> "Mackin John, b 1844, w Margaret, flagman N. Y. C. R. R., owns h Elizabeth n R. R."

(Also index entries: "Marshall Christian, factory Washington cor Lincoln, Waterloo"; "Frederick G., Fayette"; and Fayette town officers: "excise commissioners, Christian Marshall…".) **Mary Catherine Marshall (b. 1873) is not listed** in the household — she was 20-21 and likely absent/at work; the other children match the 1914 obituary and headstone. "Marshall Lewis b 1854, cooper" on the same street is probably the Louis Marshall (1855–1934) of Find a Grave 245253137 (previously flagged as possible brother), but no relationship is stated — keep as **lead (C)**.

**FAN-club discovery in the same directory (C — context, not proof):** Seneca Falls Village lists the **NUNNOLD BROTHERS** store and the **Mackin** family:
> "**NUNNOLD BROTHERS** (Louis E., and Jacob J. of Rochester), ready made clothing, gents' furnishing goods, hats and caps, **113 and 115 Fall**"
> "NUNNOLD LOUIS E., b 1861 in Rochester, N.Y. (Nunnold Bros.), bds Stanton house"
> "**Mackin Edwin P., b 1870, clerk in Nunnold Bros' store**, bds Spring cor Green"
> "Mackin Dennis, b 1844, w Mary, machinist, owns res 16 Green"
> "Mackin Owen, b 1840, laborer, owns res 71 Bridge"
> "Mackin Owen J., b 1842, w Bridget, machinist, owns res Spring cor Green"
> "Mackin William, b 1868, clerk 81 Fall, bds Spring cor Green"

Louis E. and Jacob J. Nunnold are the sons of **Jacob Nunnold (1834–1888) and Helena Nied** — i.e., Henry Nunnold's (1841–1896) first cousins (per H1). They ran a clothing store in Seneca Falls, the same small county where the Waterloo Marshalls and Mackins lived, and a Mackin (Edwin P., b. 1870) worked as a clerk in their store. That gives a concrete, plausible social bridge between the Nunnold and Mackin families before Henry B. Nunnold (b. 1870 Rochester) married Mary C. Marshall (b. 1873 Waterloo) in 1900 — but it does **not** prove how they met, and no relation between Edwin P. Mackin of Seneca Falls and Catherine Mackin of Waterloo is stated. Keep as **C / clue**, useful for a future "same-county FAN club" narrative.

---

### H4 — Other evidence recovered

**(a) Holy Sepulchre interment index 1871–1883 (index extract).** Monroe County NY GenWeb's "Master Index to Interments 1871 thru 1883 at Holy Sepulchre Cemetery" (copied from microfilm; film #1,430,999 at Nazareth College; `https://mcnygenealogy.com/cem/holy3.htm`, intro `holy-int.htm`) lists:
> "NUNNOLD, ANNA S. 379 1872; NUNNOLD, GEO 2774 1876; NUNNOLD, LOUIS 2743 1876; NUNNOLD, MARY 2730 1876; NUNNOLD, PETER 1886 1875; NUNOLD, JOSEPH 5915 1881".
Corroborates Peter (Jan 1875), Louis (1876), Geo[rge] (1876), Mary (1876), Anna S. (1872, daughter of Jacob) and **Joseph Nunold 1881** (= Joseph Jacob, infant son of Henry & Mary Schneider, FG 24 Apr–5 Jul 1881) in the Holy Sepulchre burial book. It is an index only (no nativity/place of death fields extracted). Saved: `mcny_holy_sepulchre_interment_index_nunnold_extract.txt`.

**(b) Mount Calvary Cemetery, Vincennes — "Book Five" (1975) OCR, and Old Cathedral burial transcriptions (OCR of printed transcription).** *Indiana, Knox County: Catholic cemeteries in the city of Vincennes, Indiana, Book 5* (Internet Archive `indianaknoxcount00unse`) — the very volume cited by Find a Grave for Charles Boyer — its Mount Calvary BOYER block includes:
> "**Charles Co. C 143rd Ind Inf**" (no dates), alongside "John Feb 18 1833–Apr 5 1867", "John 1857–Jan 5 1911", "Louis 1852 son of Pierre Boyer Died May 27 1907", "Pierre Died 12-26-1926 age 72y2m1d", "Julia 1831–Aug 13 1910", "Elizabeth 1832–June 26 1911", "Frank P. Co H 42 USV Inf", etc.
This confirms the 1975 cemetery book matches the headstone (Co. C 143rd Ind. Inf.); it still gives **no death date** for Charles. The same book's Old Cathedral (St. Francis Xavier) burial entries (from the church's early register) include:
> "BOYER, Louis of Catherinettes … Louis, Sr. 8 Aug 1786 by us – was celebrated a solemn service for the repose of the soul of the late **Sr. Louis Boyer killed by the savages at Tere Haute on Wabash**. He was a **native of Montreal in Canada aged about 59y**."
> "**Marie Elizabeth Laderounte, wife of Francois [Boyer] 17 Dec 1808 – age about 30y**"
> "Marie dau of Francois Boyer & Barbe Sagnien 9 Feb 1793 age about 2m"; "Charles, son of Francois Boyer & Barbe Seguin 1 Apr 1803 about 2[4?]y".
These are transcribed church-burial entries (not images) that corroborate **Louis-Hector Boyer's burial 8 Aug 1786** and his Montreal origin, the 17 Dec 1808 death of Françoise/Barbe's wife under the name "Marie Elizabeth Laderounte" (Seguin dit Laderoute), and the deaths of infants Marie (1793) and Charles (1803). The OCR reading "about 24y" for the 1803 Charles is probably "2y" given the 25 Nov 1800 baptism — flag as OCR/transcription ambiguity. Saved: `mount_calvary_book5_boyer_extracts.txt`.

**(c) Toledo telephone directory, August 1950 (OCR of printed source).** *Toledo and vicinity telephone directory, August 1950* (IA `toledovicinityte00ohio`):
> "**Boyer Paul J  3927 Drexel dr  Kingwood-9727**"
> "Nunnold H  446 Crittenden  Emerson-5-6761"; "**Nunnold Harold W  2424 Lawton  Fairfax-9208**"
> "Boyer Lyle Chas  22 Jervis  Emerson-3-6084"; "Boyer Ralph D  1343 Sylvania …"; "Boyer Mary E Mrs  1360 W Woodruff …"
New: **Paul J. and Mary C. Boyer's 1950 address was 3927 Drexel Drive, Toledo** (not yet 2266 Scottwood Ave, the 1971 address at death). Also Harold W. Nunnold at 2424 Lawton in 1950 (later 1244 Cribb St per 1971 obituary quoted on WikiTree). No occupation is given in a phone book. Saved: `toledo_phone_directory_1950_extracts.txt`.

**(d) Ancestry preview listings (index-only; saved in `ancestry_findagrave_preview_extracts.txt`).** Notable, all masked previews only:
- 1880 US Census index: "Henry Nunold" (Rochester, Monroe, NY) and "**Anna Marie Nunold**" (Rochester, Monroe, NY) — both exist; household pages not readable (FamilySearch/Ancestry login). NY State Census 1892: "Henry Nunnold" and "Anna Nunnold", Monroe. These are consistent with mother and son in Rochester in 1880/1892 but do not add names.
- "Germany, Select Births and Baptisms, 1558–1898": three preview entries for "Henry Nunold" (no fields) — an Ancestry hint on Anna Maria's FG page too; not interpreted.
- A "Newspapers.com Marriage Index" row: "Henry Nunnold [John Nunnold?] — Spouse: Beckel — Publication … New York, USA" — **unidentified; do not attach** (could be a different Henry Nunnold).
- 1920/1930 census previews for Henry B. Nunnold, Toledo (already known).

---

## 2. Corrections / additions needed in the current archive (`site/data/family.json`, for the integration agent)

| Person / item | Current archive | Recommended change (based on this pass) |
|---|---|---|
| **I016 Henry Nunnold (1841–1896)** | "Born in 1841, probably in the Hornbach/Neuhornbach (Pfalz) Nunnold family… No record names his father"; mother Anna Maria linked only as possible; status open/lead | Set **parents: Johannes Nunold (b. 1812 Hornbach) & Anna Maria Dietrich (b. 30 Mar 1813 Hanviller)**; b. **8 Aug 1840 Hornbach** (compilation; US records say 1841); add paternal grandparents **Heinrich Nunold (1771–1846) & Barbara Koch (1773–1853)** and ggp **Johannes Balthasar Nunold & Elisabetha Katharina Kühn**; maternal grandparents **Johann Dietrich (b. 1775) & Magdalena Meyer (1775–1839)**; ggp **Georg Meyer & Magdalena Henrich**. Confidence **probable (B+)**, not lead. Sources: Blum, *Einwohner von Hornbach* pp. 263–265; FG 172767952/172767959; Merkel F5813/F5844. Note: still compiled-source level; original Hornbach registers not viewed. |
| **I026 Anna Maria Nunnold (1813–1896)** | "…probably the mother of the Hornbach/Neuhornbach Nunnold sibling group"; no parents/spouse; lead | Identify as **Anna Maria Dietrich**, b. **30 Mar 1813 Hanviller** (Moselle), d. 18 Aug 1896 Rochester; **wife of Johannes Nunold** (m. 10 Mar 1840 Hornbach); daughter of Johann Dietrich & Magdalena Meyer; **mother of Henry Nunnold (1841–1896)**. Remove the claim that she is mother of the 1799-family's children. Confidence **probable (B+)**. |
| **I_CatherineNunnoldKolb** | "Probable sister of Henry Nunnold" | Change to **first cousin** (daughter of Johann Heinrich Nunold b. 1799 & Anna Maria Bickel). Book gives b. **5 Dec 1824**, Hornbach (FG stone says 2 Dec 1824 — minor conflict; keep both). |
| **I_JacobNunnold** | "Probable brother of Henry Nunnold" | Change to **first cousin**; parents **Johann Heinrich Nunold (b. 23 Oct 1799 Hornbach) & Anna Maria Bickel (b. 30 May 1802 Hornbach)**, m. 16 Aug 1824 Hornbach; b. 14 Sep 1834 matches. |
| **I_MariaNunnoldFuchs** | "Probable sister of Henry" | Change to **first cousin**; parents as above. Book gives b. **6 Mar 1827** (FG 6 Mar 1828 — minor conflict). |
| **I_PeterNunnold** | "Probably a brother of Henry Nunnold" | Change to **first cousin**; parents as above; book gives b. **16 Dec 1843** Hornbach (matches FG 1843/44). |
| **Add: Johann Heinrich Nunold (1799–?) & Anna Maria Bickel (1802–?)** | not in archive as parents | Add the Hornbach uncle/aunt family (m. 16 Aug 1824 Hornbach; children per book p. 264) with their parents: **Heinrich Nunold (1771–1846) & Anna Maria Strempel (d. 2 Nov 1801)** for Johann Heinrich (1799); Bickel parents **Johann Georg Bickel (1761–1835) & Anna Barbara Homberg (1763–1837)**. |
| **I027 François Charles Marsal (1811–1887)** | notes: "Geneanet trees … Derivative only; no Alsace act image verified." Lead | Upgrade to **documented**: birth **16 Feb 1811 Wingen, acte no. 4 image viewed** (AD67 ark 2126594); marriage **22 Sep 1834 Wingen, acte no. 9 image viewed** (AD67 ark 2126816); parents **Louis Marsal (cultivateur, 42 in 1811; aubergiste, 63 in 1834) & Madeleine Kochert** record-verified. Keep death 2 Sep 1887 Waterloo as **derivative only**. |
| **I028 Françoise Schantz (1810–?)** | derivative only | Upgrade to **documented**: b. **28 Jan 1810 Wingen** (stated in the 1834 marriage act); parents **Jean George Schantz (laboureur) & Marguerithe Dentzel** named in act; witnesses include George Frey "cousin de la future" and André Heichelbech. Surname in act "Schantz". |
| **I018 Christian Marshall (Marsal)** | notes: parents from two Geneanet trees (derivative) | Parents now **original-record verified** through the 1834 marriage act (François Charles Marsal × Françoise Schantz). Add: 1841 Wingen naissances alphabetical table (image viewed) lists "Marsal Chrétien, 9 juin, no. 10"; the act page itself not located in scans (date corroborated; headstone 9 Jun 1841). Add 1894 directory entry: "Christian Marshall, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln"; children Anna F., George L., John, Kate L., Frederick G. listed; also excise commissioner for Fayette (1894 directory). |
| **I006 Paul J. Boyer** | notes: occupation & obituary still open | Add: **1950 telephone directory: Paul J. Boyer, 3927 Drexel Dr, Toledo (Kingwood-9727)** — residence before 2266 Scottwood Ave (1971). Occupation still open. |
| **I012 Charles Boyer (1831–1887)** | death/burial from FG + 1975 book | Add corroboration: Mount Calvary "Book Five" OCR lists "Charles Co. C 143rd Ind Inf" (no dates) — confirms unit/cemetery but not death date. (No change to confidence.) |
| Deep-ancestry: **Louis-Hector Boyer (I034)** | died/buried 8 Aug 1786 | Add corroboration: Old Cathedral (St. Francis Xavier) burial transcription ("late Sr. Louis Boyer killed by the savages at Tere Haute on Wabash; native of Montreal in Canada aged about 59y", buried/service 8 Aug 1786) — transcription via Book Five OCR. Also "Marie Elizabeth Laderounte, wife of Francois Boyer, 17 Dec 1808 age about 30y" (transcription) matching Barbe Catherine Seguin's death date; keep the name variant. |
| **New lead (C):** Nunnold Bros / Edwin P. Mackin (Seneca Falls, 1894) | — | Add a note to I010/I011 or the Nunnold story: Louis E. & Jacob J. Nunnold (sons of Jacob 1834–1888) kept a clothing store at 113–115 Fall St, Seneca Falls; Edwin P. Mackin (b. 1870, Seneca Falls Mackin family) was a clerk there; John Mackin (b. 1844), Catherine's brother, was in Waterloo. Context for the Nunnold–Marshall/Mackin connection; not proof. |
| **New lead (C):** Nunnold parents' possible earlier generation | — | Johann Nikolaus Nunold (d. 9 Mar 1775 Hornbach) & Anna Maria Portscheler (d. 8 Jan 1768) appear on p. 265 — possible parents of Johannes Balthasar Nunold; **not stated** in the book. Keep as possible only. |

---

## 3. Evidence grade summary

| Finding | Evidence class | Grade |
|---|---|---|
| Hornbach book: Johannes Nunold (1812) × Anna Maria Dietrich (1813), son Johann Heinrich b. 8 Aug 1840; parents Heinrich Nunold & Barbara Koch; Dietrich/Meyer parents | compiled source (OCR, FamilySearch Books API) | **B+** for the facts; **B+** that this is Henry Nunnold (1841–1896) & mother Anna Maria (1813–1896) — strong multi-point convergence, not an original act |
| Hornbach book: Johann Heinrich Nunold (1799) × Anna Maria Bickel (1802) family = the other Rochester Nunnolds (first cousins) | compiled source (OCR) + FG/Merkel | **B+** |
| Wingen 1811 Naissances acte 4 (François Charles Marsal b. 16 Feb 1811; Louis Marsal & Madeleine Kochert) | **original register image viewed** | **A** |
| Wingen 1834 Mariages acte 9 (Marsal × Schantz, 22 Sep 1834; parents; witnesses; b. dates) | **original register image viewed** | **A** |
| Wingen 1841 Naissances table: "Marsal Chrétien, 9 juin, no 10" | **original register table image viewed**; act page not located | **B** |
| 1894 Seneca County directory entries (Marshall, Lewis Marshall, Mackin, Nunnold Bros, Edwin P. Mackin) | printed directory OCR (image not opened) | **B+** (transcription is OCR; names/dates fit) |
| Holy Sepulchre 1871–1883 interment index (Nunnold/Nunold entries) | index extract from microfilm transcription | **B** |
| Mount Calvary Book Five Boyer entries + Old Cathedral burial transcriptions | printed transcription OCR | **B** (transcribed register, OCR errors possible) |
| 1950 Toledo telephone directory: Paul J. Boyer 3927 Drexel Dr | printed directory OCR | **B** |
| Nunnold Bros store / Edwin P. Mackin as clerk | printed directory OCR | fact **B+**; link to Henry B./Mary's meeting **C (clue only)** |
| Ancestry previews (1880/1892 census indexes; Germany Select Births; "Beckel" marriage index) | index preview (masked) | **C** (finding aids only; Beckel row unidentified) |
| Geneanet Wingen generations above Louis Marsal / Madeleine Kochert / Schantz / Dentzel | derivative tree | **C** (unchanged) |

---

## 4. Negative searches, blocks and dead ends (logged so they are not repeated)

1. **Archives d'Alsace (archives67.alsace.eu / archives.bas-rhin.fr):** initial 503 "Site fermé : maintenance en cours" at 04:23 UTC (transient); later available. The site will be closed 28 Dec–4 Jan. No persistent block.
2. **Holy Sepulchre Cemetery "Locate a Loved One" (Oracle APEX, behar.info/ords/f?p=145:2):** HTTP 503 "Service Unavailable — All connections in the Universal Connection Pool are in use". Lot card / full interment record for Sec. F Lot 98 not obtained. `mcnygenealogy.com` has only the 1871–1883 master index (name/number/year), not the full interment-book fields (place of death, nativity, cause).
3. **Toledo Lucas County Public Library obituary lookup `obits.toledolibrary.org/obits/`:** HTTP→ERR_BLOCKED_BY_CLIENT; HTTPS connection timed out. Paul J. Boyer's 1971 Blade obituary and occupation remain unobtained. (The Omeka page is `https://tlcpllochhis.omeka.net/obits`, which points to that lookup.)
4. **NYS Historic Newspapers:** Cloudflare "Performing security verification" in Chrome; no results. The paper/page of the 1914 Marshall clipping and the 1899 Christian Marshall obituary / 1900 wedding notice are still not found.
5. **Hoosier State Chronicles:** "Robineau" 1873–1876 → no results. "Boyer" 1887–1888 → 243 hits statewide, top hits mostly unrelated; Vincennes papers for those dates are not in the HSC corpus. "Charles Boyer" is dominated by the actor.
6. **Indiana Adjutant-General reports 1865–69 (IA vols IV–VIII, `reportindiana04dougrich` … `08dougrich`):** OCR contains no "Boyer" in a 143rd Regiment context and no 143rd regiment roster section in these scans; the 143rd roster was not located here (the searchable roster remains the Indiana Civil War Soldier Database index used earlier). Not proof of absence — OCR of these volumes is poor ("BOYER" absent throughout).
7. **Hornbach book searches:** "Nunnold" (double n) → 0 hits; "Nunold" → 44; "Nunnoldt", "Nunhold" → 0; "Rochester" → 0; "ausgewandert" → 0; "Amerika" index has only p. 28 (a different family, Ludwig … "vor 1875 in Amerika"). So the book gives **no emigration date** for the Nunnold family.
8. **Wingen 1841 Naissances:** the Marsal act page is not among the 17 Wingen views (act no. 10 is Madeleine Sontag; act 17 is Noël Walther, also 9 June 1841); the Wingen-sur-Moder 1841 register (9 vues) table has no Marsal. The 1841 Marsal act/image remains to be found (or requested from AD67).
9. **1894 Seneca County directory:** no "Marsal" spelling (anglicised to Marshall); no Nunnold in Waterloo (only Nunnold Bros/Louis E. in Seneca Falls).
10. **Ancestry:** not signed in; collection-scoped searches redirect to account creation; record pages to `/offers/join`; only global preview rows usable (index-only).
11. **FamilySearch record/image pages & the book "VIEW INSIDE" viewer:** login-gated; not bypassed.
12. **Wikipedia/GOV pages for Hornbach** (`wiki.genealogy.net/Hornbach…`): protected by Anubis "Making sure you're not a bot" in webfetch; not needed for the findings (search snippet only).
13. **Merkel "John Nunnold & Anna Maria Dietrich"**: no longer treated as false; but note Merkel's F5844 has no dates, and the Hornbach book's child of that couple is "Johann Heinrich *8 Aug 1840" — Merkel's "Henry b. 1841" is the US-rounded year. The Hornbach book's "Johann Heinrich b. 23 Oct 1799" had "oo Anna Maria BICKEL" without marriage date in the book, while the 1824 date came from Merkel/WikiTree; the book p. 264 gives "oo 16 Aug 1824 in Hornbach".

---

## 5. What remains open / recommended next steps

**Nunnold / Pfalz**
1. View the **original Hornbach church/civil records** to upgrade H1 to A: baptism of Johann Heinrich Nunold 8 Aug 1840; marriage of Johannes Nunold & Anna Maria Dietrich 10 Mar 1840; death of Heinrich Nunold 23 Mar 1846; death of Barbara Koch 2 Jan 1853; and (if extant) the death/emigration note for Johannes Nunold after 1840. The Hornbach church books' location is described in the Landesarchiv Speyer Kirchenbuchverzeichnis (per wiki.genealogy.net snippet); Archion is paywalled; no free image route was found.
2. Find the **emigration/arrival** of Anna Maria (Dietrich) Nunold and her son (1840-b. Hornbach → Rochester by 1850s?). Try New York passenger lists (Castle Garden/Ellis Island indexes), 1850/1860 US census Rochester households for "Nunold/Nunold" (Ancestry index preview is too masked; FamilySearch login or HeritageQuest via library).
3. Look at the **NY probate file for Henry Nunnold (1896)** (Ancestry preview: "New York, Wills and Probate Records, 1659–1999", records 8800/1056165 & 8800/5089402 — not viewed). It may name his mother/administrator and siblings/cousins, reinforcing H1.
4. Rochester **St. Joseph / Holy Redeemer** sacramental records (baptisms of Henry's children; Henry's own marriage 1868 to Mary Anna Schneider; Anna Maria's burial 1896) — on FamilySearch microfilm (login) or via the parishes; not online free.
5. 1880 US census image for "Anna Marie Nunold" and "Henry Nunold" (Rochester) — could show birthplace of parents (Bavaria) and household composition incl. mother.

**Alsace**
6. Request/seek the **Wingen 1841 Naissances acte no. 10 (Chrétien Marsal)** — table says 9 June 1841; scanned register lacks the page. Check the "Tables décennales 1833–1842" (AD67 ark 2126565) for the cross-reference, and/or ask AD67.
7. Wingen registers for **Louis Marsal × Madeleine Kochert** marriage (c. 1790s) and their deaths (Louis d. 1848, Madeleine d. 1846 per Geneanet); **Jean George Schantz × Marguerithe Dentzel** marriage (c. 1800–1809) and deaths (Schantz 1834, Dentzel 1853); and the earlier **Marsal/Eyband, Kochert/Koehler, Schantz/Breuner, Dentzel/Helbling** generations. These are now realistic image tasks with the AD67 IIIF workflow (date-filter the Wingen search, copy the ark and IIIF path; act numbers from Geneanet trees are reliable — 1811 no. 4, 1834 no. 9 both matched).
8. Death/burial of **François Charles Marsal** at Waterloo, NY (2 Sep 1887 per Geneanet) — no FG memorial found; check St. Mary's Waterloo cemetery records/burial register; and the family's 1860/1870/1880 Seneca County census household (index-only at present).

**Marshall / Mackin**
9. The **1880 census household of Christian Marshall**, Waterloo (index-only hit; FamilySearch/Ancestry image login), would directly list Mary Catherine (b. 1873) as daughter — still the missing direct line for I011. Same for St. Mary's Waterloo baptism (1873) and the Marshall × Mackin marriage register (c. 1863–64).
10. **Catherine Mackin's Irish origin/parents:** no new record this pass. Idea from the 1914 obituary: daughter "**Mrs. Edgar Camp, of New Haven, Conn.**" — probably Anna F. Marshall (the 1894 directory's woolen weaver daughter of Christian). Her Connecticut marriage/death records might name her mother's parents or Irish county. Also John Mackin (b. 1844 Waterloo) and the Seneca Falls Mackins (Dennis, Owen, Owen J., Edwin P., William — 1894 directory) are candidate relatives to test; no link to Catherine is yet documented.
11. **NYS Historic Newspapers** (blocked here) — try later from a normal browser session; likely contains the 1899 Christian Marshall obituary and 1900 Marshall–Nunnold wedding notice.

**Boyer**
12. **Paul J. Boyer occupation & 1971 Blade obituary:** still open. New clue: 1950 address **3927 Drexel Dr, Toledo** → locate the 1950 census ED via NARA ED maps/ED-finder and view the household schedule for occupation (note living children in the household — apply the archive's living-privacy rules); Blade 1971 obit via library request only.
13. **Charles Boyer (b. 1831):** the 1975 Mount Calvary book confirms the grave/unit but not parentage/death date. The 143rd Indiana roster entry (age/birthplace) and Knox County death record (15 Sep 1887) remain unfound; St. Vincent's Orphanage admission 12 Oct 1875 not viewed.
14. **Deep-ancestry Quebec lines:** no new Quebec work beyond confirming that the gaps (parents of Jean Poisson the elder, Barbe Broust, Charles Viel, Marguerite Lechevalier, Claude Le Bouvier, Jean Gabriel Lamoureux, Marie Madeleine de Vienne, Guillaume Richard, Anne Meusnier, Pierre Favreau, Marie Benoît) remain unchanged and outside Fichier Origine; PRDH/Drouin/BAnQ not reached this pass. The Old Cathedral burial transcription adds a name variant for Barbe Catherine Seguin ("Marie Elizabeth Laderounte") and the 8 Aug 1786 burial/ Montreal-origin statement for Louis-Hector Boyer.

---

## 6. Files written (all new; none existing was modified)

```
research/boyer/strat_dec26_boyer.md
research/boyer/strat_dec26_boyer_findings.json
research/boyer/strat_dec26_boyer_evidence/
  ad67_wingen_1811_naissance_marsal_acte4.jpg                  (original register act no. 4, crop of view 3, 672 KB)
  ad67_wingen_1811_naissance_register_v03_fullpage.jpg        (full spread image 3 of 10, 1.5 MB)
  ad67_wingen_1834_mariage_marsal_schantz_acte9.jpg           (original register act no. 9, left page crop, 1.4 MB)
  ad67_wingen_1834_mariage_acte9_parents_detail.jpg           (enlarged top half of act no. 9, 952 KB)
  ad67_wingen_1834_mariages_table.jpg                         (register table view 2, 956 KB)
  ad67_wingen_1841_naissances_table_marsal_row.jpg            (Marsal row of the 1841 naissances table, 688 KB)
  hornbach_blum_1798-1875_nunold_extract.txt                  (OCR pages 263-265, 79, 20)
  fsbook_hornbach_nunold.json                                 (raw FamilySearch Books API result, 113 KB)
  seneca_county_directory_1894_extracts.txt
  mount_calvary_book5_boyer_extracts.txt
  mcny_holy_sepulchre_interment_index_nunnold_extract.txt
  toledo_phone_directory_1950_extracts.txt
  ancestry_findagrave_preview_extracts.txt
  variants_Nunnold.json, variants_Boyer.json, variants_Marshall.json, variants_Mackin.json,
  variants_Marsal.json, variants_Kochert.json, variants_Schantz.json
```

(Total evidence size ~6.4 MB.)

---

## 7. One-paragraph summary

The Nunnold wall is broken, at compiled-source grade, by **John Georg Blum's *Einwohner von Hornbach 1798–1875*** (FamilySearch Digital Library item 678767, read via the public books search API): **Henry Nunnold (1841–1896) is the son of Johannes Nunold (b. 1812 Hornbach) and Anna Maria Dietrich (b. 30 Mar 1813 Hanviller), married 10 March 1840 in Hornbach, whose son Johann Heinrich was born 8 August 1840**; the previously dismissed Merkel "John Nunnold & Anna Maria Dietrich" attribution is therefore real, the grave "Anna Maria Nunnold 1813–1896" is Anna Maria Dietrich, and the other Rochester Nunnolds (Catharina Kolb, Maria Fuchs, Heinrich 1829, Jacob 1834, Peter 1843) are **first cousins** (children of Johann Heinrich Nunold b. 1799 and Anna Maria Bickel), not siblings. On the Alsace side, original Archives d'Alsace register images now verify **François Charles Marsal's birth (Wingen, 16 Feb 1811, acte no. 4, son of Louis Marsal and Madeleine Kochert)** and **his 22 Sep 1834 marriage to Françoise Schantz (acte no. 9, daughter of Jean George Schantz and Marguerithe Dentzel; b. 28 Jan 1810)**, while the original 1841 Wingen births table lists "Marsal Chrétien, 9 juin, no 10" (its act page was not found in the scans). Two further discoveries support the story: the 1894 Seneca County directory shows the Nunnold Bros clothing store in Seneca Falls run by Henry's cousins, with a Mackin clerk (Edwin P. Mackin), while Christian Marshall and his children are itemised in Waterloo; and the 1950 Toledo telephone directory gives Paul J. Boyer at 3927 Drexel Dr, before the 2266 Scottwood Ave address at his 1971 death. Still open: original Hornbach registers (upgrade H1 to A), Henry Nunnold's 1896 probate file and 1850–1880 Rochester records, the 1841 Marsal act image, Paul Boyer's occupation/obituary (Blade archive and Holy Sepulchre lot-card service both unavailable here), and the 1880 Marshall household/St. Mary's Waterloo records.
