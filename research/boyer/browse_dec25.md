# Boyer line — browser-assisted re-pass of open leads (25 Dec 2026)

**Session:** browser research agent, real Chrome via `browse` (session `quiet-falcon-255`).
**Scope:** re-pass of the open Boyer / Nunnold / Marshall / Mackin leads in `research/boyer/dossier.md` §17 and `research/deep-ancestry/dossier.md` §7; deep-ancestry items are reported separately in `research/deep-ancestry/browse_dec25.md`.
**What was written:** only `research/boyer/browse_dec25.md`, `research/boyer/browse_dec25_findings.json`, and captures/extracts under `research/boyer/evidence_browse/` (plus the parallel deep-ancestry files). No existing research file, `site/`, `tools/` or README was touched.

**Evidence labels used below**
- **image viewed** — I looked at the actual image (headstone photograph, newspaper clipping) in the browser and saved it.
- **index-only (Ancestry preview)** — Ancestry's public search-result listing works without a login but masks most field values (`xxx`); record and image IDs, collection names, and some place/year text are visible. Record pages redirect to `/offers/join`. These rows are leads, not viewed records.
- **index extract (derivative)** — sortedbyname.com's text rendering of SSA NUMIDENT / SS-5 / state death-index entries; the underlying certificates/images were not viewed.
- **derivative tree** — Merkel/John Merkel TNG site, Geneanet trees, WikiTree, Ancestry member trees; useful for dates/places, not proof.

---

## 0. Access log — what worked, what was refused

| Site | Result |
|---|---|
| **FamilySearch** | Not signed in (home page shows SIGN UP / SIGN IN). `handoff()` asking the user to sign in was issued once at `https://ident.familysearch.org/en/identity/login/` and **timed out after 300 s**; the site also shows an Imperva/Incapsula resource block on that host. Record *index* pages (`familysearch.org/ark:/61903/1:1:...`) render without login, but image pages (`ark:/61903/3:1:...`, tested with the 1671 Boyer–Viel marriage image `3QSQ-G993-F9SP-J` cited in the deep-ancestry dossier) redirect to `ident.familysearch.org/.../identity/login/`. FamilySearch's unauthenticated *search* returns only 2 truncated, irrelevant hits ("Create a free account or sign in to see all available results"), so it was not usable. |
| **Ancestry** | Not signed in. Home page shows LOG IN. Global search listings (`ancestry.com/search/?...`) are public but mask most values; record pages (`/search/collections/<db>/records/<id>`) redirect to `/offers/join`; collection-scoped searches redirect to `/account/create`; the image viewer is not reachable without a subscription. Used as an **index-only** finding aid. |
| **NYS Historic Newspapers** (`nyshistoricnewspapers.org`) | Cloudflare "Performing security verification / Just a moment..." — waited, retried the home page once, still blocked (Ray IDs `a6fb5c4d9f38de0e`, `a6fb5cdf7bcc42ca`). Not bypassed. Recorded as blocked; no handoff repeated. |
| **Find a Grave** | Fully usable without login; memorial pages, cemetery search lists, photos and the obituary clipping on Catherine Marshall's memorial were viewed and downloaded. |
| **sortedbyname.com** | Cloudflare check cleared automatically in Chrome; pages usable; key text saved to `evidence_browse/extracts_sortedbyname.txt`. |
| **fichierorigine.com** | Public search and fiche pages usable; 12 fiches verified (see deep-ancestry report). |
| **Geneanet** | Public search and public tree pages (`gw.geneanet.org/...`) usable without login; used only as derivative evidence. |
| **Merkel family tree** (`merkelsearch.com/gendata/`) | Public TNG site, usable; detailed derivative compilation with unsourced or church-record-derived dates. |
| **NARA 1950 Census** (`1950census.archives.gov`) | Usable; OCR/ML name index too noisy to locate the Paul Boyer household (see §3). |
| **FamilySearch "Ancestors" published-tree search** | Usable only as a quick search of published profiles; no published profile exists for Christian Marshall, Catherine Mackin, Henry Nunnold, Mary Catherine Nunnold or Harold Nunnold. Not useful. |
| **Google Books / archive.org / PRDH / Drouin / Ancestry images** | Not reached this session (time-boxed); PRDH/Drouin remain subscription products (no purchases made). |

**What the user could do in their browser:** sign in to FamilySearch (free account) and Ancestry in the same Chrome profile; then the census images (1860/1870/1880 Seneca Co. NY; 1850/1860/1870/1880 Rochester; 1900–1950 Toledo and Vincennes), the SS-5/NUMIDENT images behind the sortedbyname extracts, and the FamilySearch image arks can all be opened. Opening `nyshistoricnewspapers.org` once and clearing its "verify you are human" check would give access to Waterloo/Seneca County newspaper runs (the 1914 obituary clipping on Find a Grave is evidently from such a paper).

---

## 1. Lead 1 — Mary Catherine Marshall (1873–1961): daughter of Christian Marshall & Catherine Mackin

**Status: PROBABLE → PROVED at the level of derivative/transcribed direct records.** Three independent record-derived items now name the relationship, and two images were viewed directly. What is still missing is the *original* record image (SS-5, baptism, census household page).

### 1.1 Headstone — IMAGE VIEWED (decisive for dates, and for the Mackin–Marshall marriage)

- **Find a Grave memorial 256898357, "Christian Marshall"**, https://www.findagrave.com/memorial/256898357/christian-marshall — index fields: *"BIRTH 9 Jun 1841 / DEATH Nov 1899 (aged 58) / BURIAL Saint Mary's Cemetery, Waterloo, Seneca County, New York"*; plot: none; no family links on this memorial. The memorial's photo (added by "T74 Scout", 2023) was downloaded and viewed:
  - Image URL: `https://images.findagrave.com/photos/2023/202/256898357_50cc1671-7c63-44de-a131-8ffd9e837168.jpeg`
  - Saved: `evidence_browse/fg_christian_marshall_headstone.jpg` (also byte-identical to `fg_catherine_mackin_marshall_photo2023.jpg`, the same photo attached to Catherine's memorial).
  - **Inscription read from the photo:** `CHRISTIAN MARSHALL / JUNE 9, 1841 / NOV 16, 1899 / CATHERINE MACKIN HIS WIFE / 1847 – 1914`; base: `MARSHALL`.
  - This fixes Christian's death date as **16 Nov 1899** (the FG index only says "Nov 1899") and gives Catherine's birth year as **1847** — not c.1838 as the older memorial bio says.
- **Find a Grave memorial 174227420, "Catherine Mackin Marshall"** (https://www.findagrave.com/memorial/174227420/catherine-marshall): *"BIRTH 1838 / Ireland / DEATH 23 May 1914 / Waterloo, Seneca County, New York / BURIAL Saint Mary's Cemetery"*; bio: *"Born circa 1838."* Parents: "Mackin" (no given name); siblings Bridget Mackin Maher (1830–1901), Ellen Mackin Buckner (1840–unknown), John Mackin (1850–unknown); child Mary Catherine Marshall Nunnold (1873–1961). Photo count 2 (one is the headstone above, 2023; one is the obituary clipping below, 2016).
- **Find a Grave memorial 256898853, "Catherine Mackin Marshall"** (https://www.findagrave.com/memorial/256898853/catherine-marshall): *"BIRTH 1847 / DEATH 1914 / BURIAL Saint Mary's Cemetery, Waterloo"*; note: *"Section 4 in cemetery."* This is the cemetery-record-style duplicate that matches the headstone's 1847–1914.
- Surname index of Saint Mary's Cemetery, Waterloo (FG cemetery 66097): Marshall — 15 memorials, incl. Christian Marshall (above), Charles L. Marshall (23 May 1882 – 3 Sep 1891, memorial 256902205), Frederick G. Marshall (1 Apr 1890 – 3 Nov 1893, memo 256902484), Willie Marshall (1 Apr 1890 – 3 Apr 1890, memo 256902529), Fred G. Marshall (d. 8 Dec 1945, memo 270257587), Margaret Jane Donahue Marshall (d. 22 May 1923, memo 270257649); also **Louis Marshall (Jul 1855, New York – 11 Nov 1934, Waterloo)** memo 245253137 (wife Mary Dulso Marshall 1857–1930, memo 245253148) — relationship to Christian not stated on either memorial (a possible brother/relative, **not proven**). Mackin — 7 memorials incl. the two Catherine entries, Ellen Mackin Buckner, John Mackin (1850–unknown), Mrs Margaret M. Mackin (1857–1949), Frank Mackin (1876–1945), Nora A Quail Mackin (1881–1954).
- Captures: `evidence_browse/fg_256898357_christian_marshall.png`, `fg_256898853_catherine_marshall_1847.png`, `fg_174227420_catherine_mackin_marshall.png`, `fg_245253137_louis_marshall.png`, `fg_174228036_john_mackin.png`, `fg_174227831_mackin.png`, `fg_174213728_bridget_maher.png`.

### 1.2 Catherine's obituary — IMAGE VIEWED (names "Mrs. Henry Nunnold" as her daughter)

The second photo on memorial 174227420 (added by "Donkey Hoty", 2016) is a newspaper clipping. Image URL `https://images.findagrave.com/photos/2016/354/174227420_1482269597.jpg`; saved as `evidence_browse/fg_catherine_mackin_marshall_photo2016.jpg`. Text read from the clipping:

> **Mrs. Catherine Marshall.** Waterloo, May 23.—Catherine Marshall, widow of Christian Marshall, late of this village, died Saturday morning at her home in Washington street, following a long illness. She was a native of Ireland, but had lived in Waterloo for about fifty years. She leaves two daughters, **Mrs. Henry Nunnold, of Detroit**, Mrs. Edgar Camp, of New Haven, Conn., and five sons, Fred G., George L., John W., Charles A. and Leo Marshall, all of Waterloo. The funeral will take place from St. Mary's Church, Tuesday morning at 9 o'clock, Rev. Father C. F. O'Loughlin officiating. Interment will be in St. Mary's cemetery.

Points proved by the clipping: Catherine was the **widow of Christian Marshall**; she died in Waterloo on a Saturday (23 May 1914 was a Saturday), at Washington Street; she was Irish-born and had lived in Waterloo about 50 years (i.e. since c.1864); her surviving children were two daughters — **Mrs. Henry Nunnold of Detroit** and Mrs. Edgar Camp of New Haven, Conn. — and five sons, Fred G., George L., John W., Charles A. and Leo Marshall. The newspaper title and page are not on the clipping (the Find a Grave photo page does not label the paper).

### 1.3 Social Security records of her children — derivative index extracts (sortedbyname.com)

- **Her own daughter, Mary Catherine Nunnold (Boyer)** — https://sortedbyname.com/letter_n/nunnold/index_2.html:
  > "NUNNOLD, MARY CATHERINE, also known as MARY C BOYER and MARY CATHERINE BOYER, Social Security number 292-05-6800 (indicating Ohio), was born 18 September 1916, in DETROIT WAYN [The place name is truncated in the source file.]; **daughter of HENRY B NUNNOLD, (father) and CATHERINE M MARSHALL, MARY C MARSHALL**, and died 5 August 2001, Death residence: Zip Code 43623-2108, Zip Code 43623. Sources: — 1. NUMIDENT Death Record dated 15 August 2001 — 2. Form SS-5 65314164885 dated September 1900 — 3. Form SS-5 65337606802 dated November 1936 — 4. Death Master File through 30 May 2013 — 5. Death Master File through 5 March 2010"
  - This is the SS-5/NUMIDENT-derived statement naming **Henry B Nunnold** as father and **Catherine M Marshall / Mary C Marshall** as mother. It also gives her birthplace as **Detroit, Wayne, Michigan** (not New York) — consistent with the Ohio death-record index (below) and with the 1914 obituary placing the Henry Nunnolds in Detroit. Note the source-file date "Form SS-5 65314164885 dated September 1900" is impossible for an SS-5 and is flagged as an apparent data error; no image was viewed.
- **Her brother Frederick G. Marshall** — https://sortedbyname.com/letter_m/mackin/catherine_mackin_1.html:
  > "MACKIN, CATHERINE, (mother); and CHRISTIAN MARSHALL, had a son, FREDERICK G MARSHALL, Social Security number 115-12-5297 (indicating New York), who was born 15 July 1865, in WATERLOO NEW [The place name is truncated in the source file.]; and is marked deceased. Source: — 1. Form SS-5 65224820086 dated May 1937"
  - This is the item the earlier dossier had only as a search snippet; it was read directly on the page this session. It names Christian Marshall & Catherine Mackin as parents of Frederick G. Marshall, born 15 July 1865 Waterloo.
- Extracts saved in `evidence_browse/extracts_sortedbyname.txt`; page screenshots `evidence_browse/sbn_nunnold_index1_mary_catherine.png`, `sbn_mackin_catherine_frederick_ss5.png`.

### 1.4 Marriage of Henry Nunnold (Jr.) and Mary Marshall — derivative + index-only corroboration

- **Merkel family tree** (derivative; John Merkel, TNG): family F5814 https://www.merkelsearch.com/gendata/familygroup.php?familyID=F5814&tree=tree1 — *"Henry Nunnold, Birth Abt 1870 New York, Death 9 Sep 1952 Lucas County, Ohio, Burial Toledo, Lucas, Ohio; Marriage **26 Jun 1900 Rochester, Monroe, New York**"* to *"Mary Marshall, Birth 1873 Waterloo, Seneca, New York, Death 27 Feb 1961, Burial Toledo, Lucas, Ohio; **Father Christian Marshall (F5815); Mother Catherine Mackin (F5815)**."* Family F5815 https://www.merkelsearch.com/gendata/familygroup.php?familyID=F5815&tree=tree1 lists only that daughter for Christian Marshall & Catherine Mackin. Person page: https://www.merkelsearch.com/gendata/getperson.php?personID=I21960&tree=tree1. **Derivative, MEDIUM** until a marriage record is viewed.
- **Ancestry index-only (unauthenticated preview listing):**
  - *New York State, Marriage Index, 1881-1967* — "Mary C. Marshall — Marriage: [masked] Rochester, New York, USA" — record `61632/records/5383992`; and "Henry B. Nunnold — Marriage: [masked] Rochester, New York, USA" — record `61632/records/5387967` (both surfaced in the searches whose screenshots are `anc_mary_c_marshall_marriage_rochester.png` and `anc_henry_nunnold_spouse_mary_marshall.png`). Years are masked in the preview; the Merkel date (26 Jun 1900) and the 1910/1920 census "married" status fit.
- **Census index-only hits for the Marshall household in Waterloo, Seneca Co., NY (Ancestry preview listings, all masked):**
  - 1860 US Census — "Christian Marshall — Birth: [masked, France]; Residence: [masked] Seneca, New York, USA" — record `7667/records/48967982` (image `4237088_00407` from the href).
  - 1870 US Census — "Christian Marshall" — record `7163/records/17371802` (top hit in the search with keyword "Waterloo"); "Catharine Marshall — Birth: [masked] Ireland; Residence: [masked] Waterloo, Seneca, New York, USA" — record `7163/records/32280419`; adjacent record `7163/records/32280418` is presumably the same household (unconfirmed).
  - 1880 US Census — "Christain Marshall — Birth: [masked] France(?); Residence: [masked] Waterloo, Seneca, New York, USA" — record `6742/records/4443667`; "Catherine Marshall — Birth: [masked] Ireland; Residence: [masked] Waterloo, Seneca, New York, USA" — record `6742/records/3963970`.
  - 1870 US Census — "Catharine Marshall" (same record 32280419), 1880 (3963970) seen again in `anc_catherine_marshall_1838_1914.png`.
  - *New York, U.S., Death Index, 1852-1956* — "Christian Marshall, Death [masked] 1899, Waterloo, New York, USA" — `61535/records/2805097`; "Catherine Marshall, Death [masked] 1914 [Seneca County/Waterloo], New York, USA" — `61535/records/3310700`.
  - *U.S., Find a Grave Index* — "Catherine Marshall, Birth [masked] Ireland, Death [masked] 1914, [Waterloo] Seneca County, New York" — `60525/records/139447640`; "Mary Catherine Nunnold, Birth [masked] Seneca County, New York, Death [masked] 1961" — `60525/records/220998807`.
  - *U.S., Newspapers.com Obituary Index* — "Catherine Marshall, Relatives [masked], Death [masked] … Seneca County (?) New York" — `61843/records/571887717` — a second newspaper obituary index entry exists beyond the FG clipping; text not viewable.
  - *1910 US Census* — "Henry B Hassmold [Henry B Hermold] [Henry B Nunnold], Birth [masked] New York, Residence [masked] Wayne, Michigan, USA" — `7884/records/12673702` (the Nunnolds in the Detroit area by 1910, agreeing with the 1914 obituary's "of Detroit" and the 1916 Detroit birth).
  - *Ohio, U.S., Death Records, 1908-1932, 1938-2022* — "Mary C Nunnold, Birth [masked], Death [masked] Lucas, Ohio" — `5763/records/2734129`; "Mary Catherine Boyer [Mary Catherine Nunnold], Birth [masked] **Michigan, USA**, Death [masked] 2001 Lucas, Ohio, USA" — `5763/records/4436525` (the latter from the search for Mary Boyer 1916–2001, screenshot `anc_mary_c_boyer_1916_2001.png`).
  - *Web: Lucas County, Ohio, U.S., Blade Obituary Index, 1842-2020* — "Mary Catherine Nunnold Boyer, Death 5 Aug 2001" — `70479/records/29338`.
  - *1950 US Census* — "Mary C Boyer, Residence 1950 Toledo, Lucas, Ohio" — `62308/records/210868055`; "Mary C Bayer [Mary C Baexer], Residence 1940 Toledo, Lucas, Ohio" — `2442/records/37171754`; "1920 United States Federal Census — [two Lucas Co. hits for Mary C. Boyer? — not individually verified]" (`6061/records/21282357`, `6061/records/21267134` — these were merely listed; identity not checked, do not rely on them).
- **Negative/not found:** no St. Mary's Waterloo baptism or marriage image; no 1900 census household list (only the NY marriage-index entries); the FamilySearch ark page for Catherine's daughter's family is not known.

**Confidence:** parentage (Mary Catherine Marshall = daughter of Christian Marshall & Catherine Mackin) **HIGH-MEDIUM**: the headstone (image), the 1914 obituary naming "Mrs. Henry Nunnold" as Catherine's daughter (image), the SS-5 extract naming Henry B Nunnold and Catherine M Marshall as parents of Mary Catherine Nunnold (derivative), and the SS-5 extract naming Christian Marshall & Catherine Mackin as parents of her brother (derivative) all converge. The direct "Mary Marshall, daughter of Christian & Catherine, in the 1880 census household" line has **not** been read (Ancestry index only; FamilySearch login blocked).

---

## 2. Lead 2 — Henry Nunnold (1841–1896) of Rochester and the Hornbach/Pfalz link

**Status: the Pfalz origin is now directly tied to the Rochester Nunnold sibling group (Neuhornbach), and Henry's place in that group is strongly supported by the family burial lot and his mother's grave — but no single record names Henry's father.** The Merkel tree conflicts with Find a Grave/WikiTree on Henry's parents (see conflicts).

### 2.1 Find a Grave — Holy Sepulchre Cemetery, Rochester (cemetery ID 64887): the Nunnold family lot and sibling set

Cemetery surname search returned 36 Nunnold memorials (`evidence_browse/fg_holy_sepulchre_nunnold_search.png`). Key memorials read:

| Person | Memorial | Dates / plot | Notes (quoted) |
|---|---|---|---|
| Anna Maria Nunnold | 172767952 | 1813 – 18 Aug 1896; Sec. F Alphabet Lot 98, Space 7N | Family Members → **Children: Henry Nunnold 1841–1896**. No parents/spouse listed. |
| Henry Nunnold | 172767959 | 1841 – 27 May 1896; Sec. F Lot 98, Space 4N | **Parents: Anna Maria Nunnold 1813–1896**; spouse Mary A. Schneider Nunnold 1848–1932; 7 children. |
| Mary A. Schneider Nunnold | 172767970 | 1848 – 2 Aug 1932; Sec. F Lot 98, Space 5N | Spouse Henry Nunnold 1841–1896; same 7 children. |
| Jacob Anthony Nunnold | 172767962 | 16 Feb 1871 – 30 Sep 1945; Sec. F Lot 98, Space 1N | Parents Henry Nunnold & Mary A. Schneider. |
| John Anthony Nunnold | 172767963 | 7 Feb 1873 – 28 Sep 1943; Sec. F Lot 98, Space 2N | same parents. |
| Mary Frances Nunnold Brown | 153970847 | 26 Feb 1877 – 10 Mar 1941; Sec. F Lot 98, Grave 3N | same parents. |
| Theresa Maria Nunnold | 172767971 | 28 Feb 1879 – 7 Jul 1933; Sec. F Lot 98, Space 6N | same parents. |
| Carl Andrew / Charles Andrew Nunnold | 172767956 | 22 Oct 1885 – 12 May 1960; Sec. So20 Lot 20 Space 10L | Parents Henry Nunnold & Mary A. Schneider; spouse Isabel M. Irwin. |
| **Louis Nunnold** (son of Peter) | 172767966 | 8 May 1870 – 17 Feb 1876; Sec14 East R2 Lot 2 Space 22 | **Baptism transcribe:** "In St Joseph Roman Catholic Church; baptised 15 May 1870: Nunold, Louis father: **Peter Nunold** mother: Katharina Remmel born: 08 May 1870 **father from: Neuhornbach, Pfalz, Bavaria** mother from: Schifferstadt, Pfalz, Bavaria witnesses: Ludwig Imo & Susanna May". Parents: Peter Nunnold 1844–1875. |
| **Peter Nunnold** | 119184808 | 1844 – 17 Jan 1875 (aged 31); Sec. 9 East, lot 127, grave 1 north | "Enlisted July 26, 1864 Rochester, NY; Unit Co. D, 54th NY Infantry; Civil War; Discharged Nov. 10, 1864 Rochester, NY; Died Jan. 17, 1875 aged 31; Type of tombstone county"; child Louis Nunnold 1870–1876. |
| **Jacob Nunnold** | 144499413 | 14 Sep 1834 – 5 May 1888; Sec 9 East, Lot 126, 4N | "married Helena Nied 22 Jan 1856 at St. Joseph"; children Jacob John (1859), Louis E (1862), Catherine (1864), Anna (1869–1872), George (1873–1876). |
| **Catherine Nunnold Kolb** | 69270075 | 2 Dec 1824 – 21 Dec 1882; Section 9 East, Plot 127 | "Catherine, wife of Jacob; d 21 Dec 1882 aged 58y 19d"; spouse Jakob Kolb 1827–1890. |
| **Maria Nunnold Fuchs** | 144847835 | 6 Mar 1828 – 29 Jul 1882; Sec 9 East, Lot 143, 5N | Spouse Ludwig "Lui" Fuchs 1833–1866 (m. 1856). |
| Mary Nunnold (daughter of Henry & Catherine Danenhauer) | 172767967 | 22 Feb 1872 – 15 Feb 1876; Sec14 East R2 Lot 2 Space 20 | "In **Holy Redeemer** Roman Catholic Church; baptised 03 March 1872: Nunold, Maria father: **Henry Nunold** mother: **Catharina Tanenhauer** born: 22 February 1872 **father from: Irondequoit, Monroe, NY** mother from: **Württemberg** witnesses: Heinrich & Maria Kuhn". |
| Mary Nunnold Bayer | 173878387 | Feb 1872 – 28 Aug 1952; Section 18 | Parents Catharine Danenhauer Nunold 1833–1885; siblings Jacob Nunold 1856–1908, John Nunnold 1858–1934; spouse August Benedict Bayer. |
| Catharine Danenhauer Nunold | (listed under "Nunold") | 1833 – 20 Dec 1885; Sec. D Lot 10 Space 22 | (see `fg_holy_sepulchre_nunnold_search.png` list) |
| Jacob Nunold | 172767951 / "Nunold" list | 13 Feb 1856 – 20 Dec 1908; Sec. K Lot 18 Space 55L | son of Henry Nunnold (b. 18 Oct 1829 Hornbach) & Katherine Donnhauer per Merkel. |

**Interpretation (preserve as inference):** Anna Maria Nunnold (1813–1896) is buried in the same lot as Henry (1841–1896), and FG links Henry to her as son. The other Nunnolds in Holy Sepulchre who match the children credited to Johann Heinrich Nunnold & Anna Maria Bickel on WikiTree/Merkel are Catharina (1824–1882, = Catherine Nunnold Kolb), Jacob (1834–1888), Peter (1843/44–1875) — and Maria (1828–1882, Nunnold Fuchs) extends the list. Peter's son's St. Joseph baptism says Peter was **from Neuhornbach, Pfalz, Bavaria**. That does not itself name Henry's father, but it places Henry's probable siblings in the same Pfalz village as Heinrich (b. Hornbach 1829), and the shared burial lot with "Anna Maria Nunnold" fits a widowed mother.

### 2.2 Merkel tree (derivative) — Henry Nunnold (1841–1896) family and the conflicting parentage

- F5813 (https://www.merkelsearch.com/gendata/familygroup.php?familyID=F5813&tree=tree1): *"Henry Nunnold, Birth 1841 France, Death 27 May 1896, Burial Rochester, Monroe, New York; Father **John Nunnold** (F5844); Mother **Anna Maria Dietrich** (F5844)"*; *"Mary Anna Schneider, Birth 15 Feb 1848 Rochester, Christening 15 Feb 1848 Rochester, Death 2 Aug 1932, Burial Rochester; Father Anton Schneider; Mother Catherine Lambert"*; *"Marriage 17 Nov 1868 Rochester, Monroe, New York"*.
- F5844 (https://www.merkelsearch.com/gendata/familygroup.php?familyID=F5844&tree=tree1): John Nunnold & Anna Maria Dietrich, **no dates or places**, one child: Henry (1841–1896). Person pages I22019/I22020 likewise bare ("Last Modified 27 Aug 2021"). This looks like a separate, unsourced attribution — it conflicts with FG's Anna Maria Nunnold (1813–1896) grave and with the Bickel family.
- F20950 (https://www.merkelsearch.com/gendata/familygroup.php?familyID=F20950&tree=tree1): *"Henry Nunnold / Anna Maria Bickel, m. **16 Aug 1824 Hornbach, Pfalz, Bayern, Germany**"*; children: *"Henry Nunnold, b. 18 Oct 1829 Hornbach, d. 27 Mar 1901 Rochester"*; *"Jacob Nunnold, b. 14 Sep 1834 Hornbach, d. 9 May 1888 Rochester"*; *"Peter Nunnold, b. 16 Dec 1843 Hornbach"*. Peter's own page (I60888, http://www.merkelsearch.com/gendata/getperson.php?personID=I60888&tree=tree1) gives his parents as Henry Nunnold & Anna Maria Bickel, marriage 16 Aug 1824 Hornbach, and his marriage to Catherine Remmel on 19 Sep 1867 Rochester; children Henry (3 Aug 1868), Ludovicus (8 May 1870), Maria (17 Mar 1872). Jacob Nunold page (I17806): father Henry Nunnold b. 18 Oct 1829 Hornbach, d. 27 Mar 1901 Rochester; mother Katherine Donnhauer 1833–1885; m. 9 Sep 1855 Rochester.
- Children of Henry Nunnold & Mary Anna Schneider per F5813 (with baptism dates, apparently from Rochester church records; **church register images not viewed**): Henry (abt 1870 – 9 Sep 1952 Lucas Co., OH; m. Mary Marshall 26 Jun 1900 Rochester), Jacob Anton (16 Feb 1871 – 30 Sep 1945; chr. 19 Feb 1871), John Anton (7 Feb 1873 – 28 Sep 1943; chr. 16 Feb 1873; m. Emma Charlotte Jacobina Altpeter 26 Nov 1907), Anton (18 Apr 1875; chr. 25 Apr 1875), Mary Francisca (26 Feb 1877 – 10 Mar 1941; chr. 4 Mar 1877; m. Louis Brown 15 Oct 1902), Jacob Joseph (24 Apr 1881; chr. 8 May 1881; d. young — FG 24 Apr 1881–5 Jul 1881), Helena Frances (3 Oct 1882), George Aloysius (15 May 1884), Charles Andrew (22 Oct 1885 – 12 May 1960; m. Isabel Irwin 12 Sep 1910), Cacelia Silia (25 Oct 1888).
- Peter's page adds a detail worth flagging: the **St. Joseph's baptism** of Louis (1870) says Peter was from **Neuhornbach**, which the Merkel tree renders as "Hornbach".

### 2.3 WikiTree (public, re-read)

- https://www.wikitree.com/wiki/Nunnold-9 — Heinrich Nunnold (18 Oct 1829 Hornbach – 27 Mar 1901 Rochester), son of Johann Heinrich Nunnold (1799–aft 1845) and Anna Maria Bickel; siblings **Catharina (1824–1882), Charlotta, Jacob (1834–1888), Nicolaus, Dorothea, Elisabetha, Peter (1843–1875), Ludovica**; married Catherine Danenhauer 9 Sep 1855; no record citations ("First-hand information as remembered by Eric Winchell"). Photos: 2 (Monroe County Poor House Inmate 1895; a "Königreich Bayern" image listing the family). Dorothea Nunnold: https://www.wikitree.com/wiki/Nunnold-8 (born before 15 Aug 1839, Hornbach).
- The profile does **not** list a son Henry b. 1841.

### 2.4 Ancestry index-only hits (unauthenticated preview listings)

- Henry Nunnold, 1841–1896 search (`anc_henry_nunnold_1841_1896.png`): *U.S., Find a Grave Index* `60525/records/138208137` (Henry Nunnold, d. [masked] 1896); *New York, U.S., Wills and Probate Records, 1659-1999* `8800/records/1056165` ("Henry Nunnold, Death 1896 New York, USA; Residence xxx xxxx xxxxxxxxxx xxx xxxx" — i.e. Rochester, Monroe Co.; a probate file exists; record `8800/records/5089402` also appears); *New York, U.S., State Census, 1892* `3212/records/1097624` ("Henry Nunnold — Birth [masked]; Residence [masked] Monroe"); *1880 US Census* `6742/records/38762665` ("Henry Nunold — Birth [masked]; Residence [masked] Rochester, Monroe, New York, USA"); *New York, U.S., Death Index, 1852-1956* `61535/records/690227` ("Henry Nannold — Death [masked] 1896 Monroe, New York, USA"); *Rochester, New York Directory, 1888-1890* `4600/records/34659`, `34660`, `88528`, `88529`; *U.S., City Directories* several.
- Henry Nunnold (b. 1870) search (`anc_henry_nunnold_1870.png`): *New York, U.S., State Census, 1892* `3212/records/1097626`; *1910 US Census* `7884/records/12673702` (Wayne Co., Mich.); *1920 US Census* `6061/records/21362523` (Henry B Nunnold, Toledo, Lucas, Ohio); *1930 US Census* `6224/records/70996979` ("Henry B Hannold"); *New York State, Marriage Index* `61632/records/5387967` (Henry B. Nunnold; Rochester); *Ohio, U.S., County Marriage Records* `61378/records/1053072263`; *U.S., Find a Grave Index* `60525/records/220998789`.
- sortedbyname extracts (`extracts_sortedbyname.txt`): "Nunnold, Henry died 27 March 1901 in Rochester, New York, U.S.A. (certificate number 14749)" (= Heinrich, 1829–1901).
- **Not reached:** 1850, 1860, 1870 censuses of Rochester for the Nunnold household; St. Joseph/Holy Redeemer/SS. Peter & Paul register images; naturalization; Pfalz church books (Hornbach/Neuhornbach) — all behind logins/paywalls.

**Confidence:** Henry Nunnold (1841–1896) is a member of the Hornbach/Neuhornbach Nunnold family and almost certainly a son of Anna Maria Nunnold (1813–1896) and brother of Heinrich (1829–1901), Jacob (1834–1888), Peter (1844–1875), Catharina Kolb (1824–1882) and Maria Fuchs (1828–1882): **MEDIUM-HIGH** (circumstantial convergence: shared family lot and FG mother link; Peter's St. Joseph baptism naming Neuhornbach; matching sibling set in WikiTree/Merkel; burial of Peter/Maria/Catherine as Nunnolds in Rochester). Not yet a single record naming Henry's father. The Merkel variant "John Nunnold & Anna Maria Dietrich" is preserved as an unresolved conflict (its pages have no dates and look unsourced).

---

## 3. Lead 3 — Paul J. Boyer (1910–1971): occupation, obituary, 1940/1950 households

**Status: identity data strengthened; occupation and obituary text still NOT obtained.**

- **sortedbyname NUMIDENT extract** (https://sortedbyname.com/letter_b/boyer/index_553.html):
  > "BOYER, PAUL J, also known as PAUL BOYER, Social Security number 292-07-5631 (indicating Ohio), was born 2 May 1910, and died 16 September 1971, in September 1971. Sources: — 1. NUMIDENT Claim Record Death claim 65337347951 dated 18 October 1971 TOLEDO OH DISTRICT OFFICE — 2. NUMIDENT Death Record 87090100000 dated 30 December 1987 — 3. Death Master File through 30 May 2013 — 4. Death Master File through 5 March 2010". (No parents named in this claim-record extract.)
- **Ancestry index-only** (`anc_paul_j_boyer_1910_1971_toledo.png`):
  - *Web: Lucas County, Ohio, U.S., Blade Obituary Index, 1842-2020* — "Paul J Boyer — Birth abt 1910 — Death 16 Sep 1971 — **Residence 2266 Scottwood Ave.**" — `70479/records/29377`. New: his address at death was 2266 Scottwood Avenue, Toledo. The index card may also carry a Blade date/page (not shown in the preview).
  - *U.S., World War II Draft Cards Young Men, 1940-1947* — "**Paul Joseph Boyer** — Relative: [masked] Boyer — Birth: [masked = 2 May 1910] Greencastle, Putnam, Indiana — Residence: Toledo, Lucas, Ohio" — `2238/records/200172598`. Full name includes "Joseph".
  - *Ohio, U.S., Death Records, 1908-1932, 1938-2022* — "Paul J Boyer — Birth [masked] — Death [masked] Lucas, Ohio, USA — Residence Toledo, Lucas, Ohio" — `5763/records/447306`.
  - *1930 US Census* — "Paul J Boyer — Birth [masked] Indiana — Residence [masked] Toledo, Lucas, Ohio" — `6224/records/71102413`.
  - *1940 US Census* — "Paul J Bayer [Paul J Baexer] — Residence 1940 Toledo, Lucas, Ohio" — `2442/records/37171751` (OCR corruption of Boyer; probably him — not verified).
  - *1950 US Census* — "Paul Boyer Jr — Residence 1950 Toledo, Lucas, Ohio" — `62308/records/210868054`, immediately followed in the same listing by "Mary C Boyer" `62308/records/210868055`; adjacent record IDs suggest the same household sheet. ("Jr" is probably an enumerator/index artifact — no son Paul is known.) **Index-only; household members not viewed.**
  - *U.S., Social Security Death Index* — "Paul Boyer, Birth [masked] 1910, Death [masked] 1971, Residence [masked] Ohio" — `3693/records/6239580`; *U.S., Social Security Applications and Claims Index* — "Paul J Boyer [Paul Boyer], Birth [masked] 1910, Death [masked] 1971" — `60901/records/805402451`; *Ohio, County Marriage Records* — `61378/records/1469250` (Paul J Boyer marriage 7 Oct 1939 Lucas per FamilySearch ark 1:1:2QWB-TFP already in dossier); *Find a Grave Index* `60525/records/39667328`; Public Member Photos `…` (several images of "Paul J. Boyer 1910–1971", not viewed); city-directory entries `2469/...`.
  - Ancestry member tree card: "Paul J Boyer — Baker/Bihn/Dibling Family Tree — Spouse Mary C. Boyer; Father [masked]; Mother [masked]; Birth 2 May 1910 Greencastle; Death 16 Sep 1971 Toledo; Residence [masked]" (derivative).
- **Find a Grave re-viewed:** 90459215 (Paul J Boyer; b. 2 May 1910 Greencastle; d. 16 Sep 1971 Toledo; Calvary Cemetery Sec 47, Lot 217, Grave 1; photo by Rita Boyer Haberman; "Records on Ancestry" hints: 1950 census, Ohio Death Records, 1940 census, WWII Draft Cards Young Men, 1930 census) and 5695501 (Mary Catherine Nunnold Boyer; b. 18 Sep 1916; d. 5 Aug 2001; Sec 47 Lot 217 Grave 2; inscription "Mother"; parents Henry B Nunnold & Mary Catherine Marshall Nunnold; spouse Paul J Boyer m. 1939; sibling Austin George Nunnold). Captures `fg_90459215_paul_boyer.png`, `fg_5695501_mary_boyer.png`.
- **NARA 1950 census:** searches for `name=Boyer&state=OH&county=Lucas` (20 OCR hits), `name=Paul+Boyer&state=OH&county=Lucas` (281 fuzzy hits), `name=Sharon+Boyer` (153 hits) did not surface a recognizable Paul Boyer household; the ML-extracted names are too noisy. Not located.
- **Occupations:** still undocumented. No source viewed gives his occupation; the 1971 Blade obituary text is not available through the public FG/index route (Blade e-edition/library service is paywalled/request-based per dossier §16.5).

**Confidence:** name, birth/death date/place, SSN, marriage, address at death (2266 Scottwood Ave) and Toledo residence in 1930/1940/1950 = HIGH-MEDIUM (index/extract corroboration). Occupation = OPEN. Obit text = NOT VIEWED.

---

## 4. Lead 4 — Charles Boyer (b. 31 Oct 1831, Vincennes; d. 15 Sep 1887): death, Civil War service, burial

**Status: the 15 Sep 1887 death date is now corroborated by a cemetery-record-derived memorial and a Civil War headstone; his Civil War service is newly documented (index-only and image).** Parentage still rests on the family/tree material (no record naming Gabriel & Archange as his parents was found).

- **Find a Grave memorial 113191874, "Charles Boyer"**, https://www.findagrave.com/memorial/113191874/charles-boyer — index fields: *"BIRTH unknown / DEATH 15 Sep 1887 / Vincennes, Knox County, Indiana, USA / BURIAL Mount Calvary Cemetery, Vincennes, Knox County, Indiana"*; badge VETERAN. Memorial text:
  > "[DOD and place of d. provided by member #48827606.] Inscription: **Co. C 143rd Ind Inf**. Gravesite Details: Information taken from **"Indiana Knox County Vincennes City--Catholic Cemeteries, Book Five, 1975"**."
  A visitor flower adds "Civil War. Co G. 143 ind Inf" (the inscription itself says Co. C).
  Two photos viewed (`evidence_browse/fg_charles_boyer_1887_headstone.jpg`, `fg_charles_boyer_1887_photo2.jpg`): a standard Civil War government headstone reading **"CHARLES BOYER / CO. C. / 143RD IND. INF."** — note the stone carries **no dates** (dates come from the cemetery book entry via FG). Capture of the page: `fg_113191874_charles_boyer_1887.png`.
- **Ancestry index-only** (`anc_charles_boyer_1887_vincennes.png`):
  - *Web: Indiana, U.S., Civil War Soldier Database Index, 1861-1865* — "Charles Boyer — **Military 28 Jan 1865 Vincennes, Indiana — Discharge Date 17 Oct 1865**" — `9762/records/141245`. The underlying Indiana archive entry (regiment/company/age) was not opened. Fits Co. C, 143rd Indiana Infantry (a 1865 regiment raised at Vincennes).
  - *U.S., Headstones Provided for Deceased Union Civil War Veterans, 1861-1904* — "Charles Boyer" — `1195/records/169324` (no further fields shown in preview).
  - *U.S., Civil War Soldier Records and Profiles, 1861-1865* — "Charles Boyer" — `1555/records/152961`.
  - *U.S., Find a Grave Index* — "Charles Boyer — Death [masked] 1887, Vincennes, Knox County, Indiana" — `60525/records/69468080`.
  - *Canada, Drouin Vitals, 1647–2012* — "Charles Boyer — Birth [masked] Vincennes, Knox County, Indiana; Marriage [masked]" — `63583/records/1525900`; and "Charles-Abner Boyer — Birth 17 Dec 1873 Vincennes; Death 26 Jun 1933 Toledo; Marriage 14 Sep 1898 Vincennes" — `63583/records/1525898` (Drouin's indexed copies of the St. Francis Xavier parish registers; entries preview-masked, record pages paywalled).
  - *1880 US Census* — "Charles Boyer — Birth [masked] Indiana — Residence 1880 Vincennes, Knox, Indiana" — `6742/records/26890573`: **identity uncertain** (Charles Abner Boyer was in the orphanage in June 1880 per dossier; this is likely a different Charles Boyer in Vincennes — do not attach). *1900 US Census* `7602/records/1384548` (Charles Boyer, b. [masked] Indiana, married, Vincennes 1900) is likewise **not** our Charles (he died 1887) and probably another Vincennes Boyer.
- **Mount Calvary Cemetery (FG cemetery 85990) Boyer surname list** (39 memorials; `fg_mount_calvary_boyer_search.png`): includes **John Boyer, 18 Feb 1833 – 5 Apr 1867** (memorial 113191880; = John Baptist Boyer, Charles's brother, per dossier §5) and Charles Boyer (d. 15 Sep 1887); also Julia Ann DeLisle Boyer (1831–1910; widow who m. (2) Marcellus Boyer 18 May 1886 — likely Charles's brother Marcellin Boyer), Pierre Boyer (4 Feb 1822 – 16 Apr 1891), Louis Boyer (1852–1907), Elizabeth Duprey Boyer (1832–1911), etc. No memorial found for Gabriel Boyer (1796–1841) or Archange Metay in this list.
- **Find a Grave searches:** "Charles Boyer, died 1887, Indiana" returned exactly this one memorial. No Find a Grave memorial for Gabriel Boyer / Archange Metay was identified.
- **Not found / still open:** Knox County death record or St. Francis Xavier death-register entry for 15 Sep 1887; the 143rd Indiana roster/Adjutant-General entry (age, birthplace, description) — could confirm 1831 birth and residence; St. Vincent's Boys Orphanage admission record (12 Oct 1875); Frances Louise Robineau's 1874 death record; any record naming Charles's parents. Drouin/St. Francis Xavier registers remain behind Ancestry/FamilySearch logins.

**Confidence:** death 15 Sep 1887 at Vincennes, burial Mount Calvary = **HIGH-MEDIUM** (FG memorial derived from the 1975 Catholic cemeteries book + headstone in a Catholic Vincennes cemetery consistent with the family's parish; but no civil or church death record image seen). Civil War service Co. C 143rd Ind. Inf., enlisted 28 Jan 1865 Vincennes, discharged 17 Oct 1865 = **HIGH-MEDIUM** (headstone image + Indiana Civil War database index). That this is *our* Charles (son of Gabriel & Archange, father of Charles Abner) is **probable** (right name, city, Catholic cemetery, 1831 birth cohort fits a 1865 enlistment; his brother John Baptist is buried in the same cemetery) but no record viewed directly names his parents or children.

---

## 5. Other open items (§17 / deep-ancestry)

- **Harold W. Nunnold (1902–1982) parentage — much stronger, still index-only for the key fact.** See §6 below.
- **Michael Boyer / Olah line:** deliberately not pursued (living-family privacy).
- **French-Canadian / Detroit River / pre-1650 lines:** see `research/deep-ancestry/browse_dec25.md` — Fichier Origine fiches verified for 12 immigrants, giving new parent/grandparent generations (Tessier, Sauvage, You, Paulo, Seguin, plus confirmations).
- **Metay & Lafeuillade, Robineau & Lacoste, Mackin parents/Irish county:** nothing new found this session (Geneanet public searches returned only unrelated hits; no Irish record searched).

---

## 6. Harold W. Nunnold — new evidence on parentage

**Status: PROBABLE (new), was LOW-MEDIUM.** The hypothesis that Harold W. Nunnold (4 Nov 1902 – 28 Jul 1982) is a son of Henry B. Nunnold & Mary Catherine Marshall is now supported by a Michigan birth-record index entry, his 1920 census placement in Toledo Ward 12 beside Henry B. Nunnold's record, and the Army enlistment record matching Austin's.

- **sortedbyname extract** (https://sortedbyname.com/letter_n/nunnold/index_1.html):
  > "NUNNOLD, HAROLD, Social Security number 299-07-8756 (indicating Ohio), was born 4 November 1902, and died in July 1982, Death residence: Ohiop, Zip Code 43612." … "NUNNOLD, HAROLD W (Social Security number 299-07-8756) was born 4 November 1902, **entered the United States Army 22 September 1920, was released 21 September 1921**, and he died 28 July 1982."
  Austin G. Nunnold's extract shows the **same enlistment/release dates** (22 Sep 1920 – 21 Sep 1921), then a second Army stint 31 Oct 1942 – 10 Jun 1943; born "20 October 1901" (VA entry) vs "20 June 1901" (SSDI entry) vs FG "20 Jun 1901".
- **Ancestry index-only** (`anc_harold_nunnold_1910_michigan.png`, `anc_harold_nunnold_1920_1930.png`, `anc_harold_nunnold_1902_1982.png`):
  - *Michigan, U.S., Births and Christenings Index, 1867-1911* — "Harold Nunnold — **Mother: xxxxxxxxx Nunnold; Father: xxxxx Nunnold** — Birth: [masked = 4 Nov 1902] [masked place, Michigan]" — `2560/records/122446`.
  - *Michigan, U.S., Birth Records, 1867-1914* — "Harold Nunnold — Birth: [masked = 4 Nov 1902] [masked], Michigan, USA" — `62374/records/3318309`.
  - *1920 US Census* — "Harold Nunnold — Birth [masked]; Residence 1920 **Toledo Ward 12, Lucas, Ohio**" — `6061/records/21362526` (Henry B Nunnold's 1920 census entry is `6061/records/21362523`, same city/ward, three record numbers apart — suggestive of one household sheet; **not** confirmed without the image).
  - *1930* `6224/records/70996992` ("Harold W Nunnold [Harold W Hannold]", Toledo); *1940* `2442/records/37139904`; *1950* `62308/records/210875948`; *WWII Draft Cards Young Men* `2238/199460936` ("**Harold Willard Nunnold** — Relative: [masked] Nunnold — Birth [masked] New York(?) — Residence Toledo, Lucas, Ohio"); *Ohio County Marriage Records* `61378/3072263` (Harold W Nunnold, Lucas Co. — 19 Oct 1953 per WikiTree); *VA BIRLS* `2441/12120650`; *SSDI* `3693/45877271`; *Ohio Death Records* `5763/1273686` ("Harold W Nunnold — **Birth [masked] New York, USA** — Death [masked] 1982 Lucas, Ohio"); *Blade Obituary Index* `70479/201192` and `70479/460978` ("Harold Mickey W Nunold [Mickey Nunnold]; Birth abt 1903; Death 28 Jul 1982; Residence 79"); *Find a Grave Index* `60525/6141005` (Harold W. Nunnold, 1902–1982).
- The masked parents on the Michigan birth index read as 5 letters (father) and 9 letters (mother), compatible with **Henry** and **Catherine** Nunnold, and the family's 1910 census address is Wayne Co., Michigan (Henry B Nunnold, `7884/12673702`), with the 1914 obituary placing "Mrs. Henry Nunnold" in Detroit. The Ohio death index's "New York" birthplace conflicts with the Michigan birth index — record as a conflict (death-record informant detail vs birth index).
- Harold's 1982 Blade obituary text was not retrieved (Blade paywall/library).

---

## 7. Conflicts and corrections log (this session)

| ID | Item | Values | Status |
|---|---|---|---|
| B1 | Christian Marshall death date | FG index "Nov 1899" vs headstone "NOV 16, 1899" | **Resolved in favour of 16 Nov 1899** (headstone image). |
| B2 | Catherine (Mackin) Marshall birth year | FG bio "Born circa 1838" (and 1914 obituary age not stated) vs headstone "1847 – 1914" and FG duplicate 256898853 "1847, Section 4" | Headstone + cemetery-section duplicate say **1847**; the "1838" bio figure is unsupported by the stone. Recorded c.1847 (conflict kept). If 1847, she was ~17 at Frederick's birth (1865) — plausible; "lived in Waterloo about fifty years" (c.1864 arrival) fits an 1847 birth better than 1838. |
| B3 | Mary Catherine (Nunnold) Boyer birthplace | Dossier: born 18 Sep 1916 (no place; E2) vs SS-5 extract "DETROIT WAYN[e], Michigan" and Ohio death index "Birth … Michigan" | **Detroit, Wayne Co., Michigan** (index/extract), consistent with the 1914 obituary "of Detroit" and 1910 census in Wayne Co., Mich. |
| B4 | Christian Marshall death place | deep-ancestry dossier X2: "Wingen, Alsace, 16 Nov 1899 (WikiTree) vs Waterloo NY" | Headstone buried Waterloo; NY Death Index 1899 Waterloo; Catherine's obituary (1914) calls her "widow of Christian Marshall, late of this village" → **died at Waterloo, NY** (Wingen is an error). Geneanet tree for his father gives father's death at Waterloo, Seneca Co., NY, 2 Sep 1887 — see deep-ancestry report. |
| B5 | Parents of Henry Nunnold (1841–1896) | FG: mother Anna Maria Nunnold (1813–1896) only; Merkel F5813: **John Nunnold & Anna Maria Dietrich** (no dates); WikiTree/Merkel F20950: Johann Heinrich Nunnold (1799–aft 1845) & Anna Maria Bickel (m. 16 Aug 1824 Hornbach) — but their child list has no Henry b. 1841 | **Unresolved.** Recommend: Anna Maria Nunnold (1813–1896) as mother (grave link) and the Hornbach/Neuhornbach family as origin (Peter's St. Joseph baptism); the "Dietrich" attribution is unsourced and should not be adopted. |
| B6 | Harold W. Nunnold birthplace | Ohio death index "New York" / WikiTree "New York" vs Michigan birth index (4 Nov 1902, Michigan) and 1916 sister born Detroit | Probable Michigan birth (index-only); conflict kept. |
| B7 | Paul J. Boyer 1950 census | Ancestry index shows "Paul Boyer Jr" (210868054) next to "Mary C Boyer" (210868055), Toledo 1950 | Probably the same household, with "Jr" an artifact; unverified. |
| B8 | Charles Boyer (1831–1887) vs namesakes | Ancestry also returns an 1880 census "Charles Boyer, Vincennes" (`6742/26890573`) and a 1900 census "Charles Boyer, Vincennes" (`7602/1384548`) | **Not our Charles** (he died 1887; son was in the orphanage in 1880). Flagged to prevent mis-merging. |
| B9 | sortedbyname SS-5 date for Mary Catherine Nunnold | "Form SS-5 65314164885 dated September 1900" | Impossible date (SS-5 began 1936); apparent error in the source file; the Nov 1936 form number is the plausible one. |
| B10 | Paul J. Boyer SS-5 parents | sortedbyname NUMIDENT claim extract names no parents; SSACI index (`60901/805402451`) might (not viewable) | Open. |

---

## 8. Leads now closed / advanced / still open

**Closed or effectively answered**
- Mary Catherine Marshall's parentage (Christian Marshall & Catherine Mackin): now supported by headstone image, her mother's obituary clipping naming "Mrs. Henry Nunnold", and two SS-5-derived extracts. Only the original record images remain unviewed.
- Christian Marshall's death date/place and his wife's forename/birth year (headstone).
- Henry Nunnold (1841–1896) and the Pfalz family: the Rochester sibling group is now tied to **Neuhornbach/Hornbach, Pfalz** by the St. Joseph baptism of Peter Nunnold's son.
- Charles Boyer's death date/place (15 Sep 1887, Vincennes; Mount Calvary) and Civil War service (Co. C, 143rd Ind. Inf.; enlisted 28 Jan 1865 Vincennes, discharged 17 Oct 1865).
- Paul J. Boyer's full name ("Paul Joseph"), SSN, death-claim data, and address at death (2266 Scottwood Ave., Toledo).

**Still open / blocked**
1. **Original images** of the 1860/1870/1880 Seneca Co. censuses (household of Christian Marshall), the 1850/1860/1870 Rochester Nunnold censuses, the 1900–1950 Toledo censuses, the SS-5s, and the St. Joseph/Holy Redeemer/St. Mary's registers — blocked by FamilySearch sign-in and Ancestry paywall. User action: sign in to FamilySearch/Ancestry in Chrome.
2. **Henry Nunnold's father's name / Pfalz civil-church record** (Hornbach, Neuhornbach, Kleinsteinhausen; marriage 16 Aug 1824 Hornbach per Merkel; Anna Maria Nunnold 1813–1896). Not online without FamilySearch/Archion access.
3. **Paul J. Boyer's occupation and 1971 Blade obituary text**; family's 1940/1950 household enumeration. Blade archive paywalled/library-only.
4. **Charles Boyer (1831–1887)**: parents' link (Gabriel Boyer & Archange Metay) still unrecorded in a viewed source; Knox County death record, 143rd Indiana roster entry, orphanage admission record, and Frances Robineau's 1874 death record not viewed.
5. **Harold W. Nunnold's parents on the actual Michigan birth record**; his 1982 Blade obituary.
6. **Catherine Mackin's parents and Irish origin/county**; St. Mary's Waterloo marriage register (Marshall × Mackin, c.1863–65).
7. **NYS Historic Newspapers** (blocked by Cloudflare check in automation) — the 1914 clipping's paper/page and a possible 1899 Christian Marshall obituary or 1900 wedding notice could be found there by the user.

---

## 9. Files written (all new)

```
research/boyer/browse_dec25.md
research/boyer/browse_dec25_findings.json
research/boyer/evidence_browse/extracts_sortedbyname.txt
research/boyer/evidence_browse/  (screenshots and photos: fg_*.png/jpg, anc_*.png, sbn_*.png; see JSON for the evidence file attached to each finding)
research/deep-ancestry/browse_dec25.md
research/deep-ancestry/browse_dec25_findings.json
research/deep-ancestry/evidence_browse/fichier_origine_extracts.txt
research/deep-ancestry/evidence_browse/fichier_origine_16005_etienne_boyer.png
research/deep-ancestry/evidence_browse/geneanet_dott_marsal.png
research/deep-ancestry/evidence_browse/geneanet_kiefer_marsal.png
research/deep-ancestry/evidence_browse/archives67_wingen_1986932.png
```
