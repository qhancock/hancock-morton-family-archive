# Justus / Friedenthal / Goitein — browser re-pass, 25 December 2026

**Scope.** Re-pass of the open Justus / Friedenthal / Goitein leads in the user's real Chrome session (opencode `browse`), read-only; no purchases, no account changes, no CAPTCHA solving, no contact with living people. New files only: this report, `browse_dec25_findings.json`, and captures in `research/justus/evidence_browse/`. Earlier files (`dossier.md`, `hungary_followup.md`, `america_followup.md`, both findings JSONs, evidence_hungary/evidence_america) were read but not modified.

**Evidence key (used below).**
- **image** = an original register / certificate / testimony scan read directly.
- **index** = a database or printed-index page or transcription read in the browser (not the original).
- **compiled** = a compiled family book or secondary web article.
- **snippet** = search-engine result text only (page paywalled or site moved).
- **negative** = searched, no result.
- **blocked** = login wall / challenge / outage, with exact message.

---

## 0. Corrections and cautions that change earlier conclusions

1. **Rafael Friedenthal's father was Saul Friedenthal, not Lajos Friedenthal.** The 1913 Kecskemét death entry (no. 1028) cell for the parents reads **"néhai Friedenthal Saul"** and **"néhai Mandel Róza"** (the late Saul Friedenthal and the late Róza Mandel). The earlier `hungary_followup.md` §3.5 read the first given name as "Lajos"; a 4× zoom of the original cell shows *Saul*. The Hőgyész OFB (I28584) independently names Rafael's father **Saul FRIEDENTHAL**, but gives his mother as **Helena MEISEL** (d. before 1880), which conflicts with Róza Mandel in the death entry. Both readings and the conflict are preserved. Evidence: `1913_death_Rafael_parents_Saul_Friedenthal_Roza_Mandel_zoom.jpg`.
2. **The 1950 handwriting on Ferenc Jusztusz's 1940 Budapest marriage entry (no. 1644) is a court annotation, most probably a divorce note**, not a mere name correction: it cites a Budapest I district court case begun 7 March 1950, case no. **96/1950**, and a judicial decision dated **8 May 1957** ("Török Sándor bírói h.[atározat] által"), written in the register's "Utólagos bejegyzések. Kiigazítások." column — the column in which Hungarian marriage registers record divorce/dissolution by court judgment. The first word ("L. foly." or similar) and some abbreviations are uncertain; read with caution. The first witness signature is clearly **"Jusztus János p.k."**, while the witness column names **"Jusztusz Lajos"** — so János (almost certainly Ferenc's brother, b. 1920) appears to have signed in the father's place. Evidence: `1940_marriage_e1644_1950note_zoom.jpg`, `1940_e1644_witness1_JusztusJanos_zoom.jpg`, etc.
3. **"Georges Justus" in the 1948 New York index is not certainly our George.** The Arolsen index (via hungarianrecords.com) shows a separate **"Justus Georges", born 1895 in Pécs**, with an emigration record (Arolsen 3.1.3.1/ 80199294). That man could be the "Georges Justus" indexed at New York in 1948. Magdalena and Marta remain high-confidence index matches; "Georges" is only probable.
4. **Sándor Jusztusz of Budapest (b. 1897, Hőgyész) is called Lajos's brother only in a 2002 Genforum message; the 1946 Budapest survivor register gives his mother as "Guttmann Linka"**, so he cannot be a son of Móricz Jusztusz and Nina Guthmann on that record. He is more likely a cousin/relative (his mother a Guthmann). The earlier "Sándor of Budapest" lead should therefore be treated as **unproven relative, probably not a brother**.
5. **Miksa (b. 1894) is explicitly a son of Móricz & Nina in the OFB; Hermann (b. 1860) is explicitly Móricz's brother.** This links the Hőgyész Jusztusz households to Lajos's parents (compiled source). There are conflicts over Béla's and György's parentage between YV testimony and the OFB (see §5).
6. **Janos's original Pages of Testimony (1989) say deportation in June 1944**, not merely "1944" as the YV online fields summarise ("DEPORTALAS 1944 JUN. AVSZWITZ."). They also give his São Paulo address: **Av. G. Saville Dodd 642**.

---

## 1. The 1889 birth registers (Hőgyész Jewish birth register, 1886–1895)

**Status: blocked for the images; conflict still unresolved (index/compiled evidence only).**

- **Register identified (index):** MNL "Mikrofilm anyakönyvek – AdatbázisokOnline", record 29437: *Izraelita egyház – Hőgyész – izraelita – születési – **1886–1895***, dobozszám **A3535**, törzsszám **X 5416**, kötet **370 / 4**, Mormon fsz. **4651**, starting record 227. URL: `https://aol.mnl.gov.hu/adatbazis/mikrofilm-anyakonyvek/adatlap/29437` (search-engine snippet; cited in search result).
- **Why it is the right volume:** Mucsi was a filia of the Hőgyész Jewish registration district (same register); both Lajos's 1889 Hőgyész birth and Friderika's 1889 Mucsi birth should be in this 1886–1895 volume.
- **Access attempts (blocked):**
  - MNL AdatbázisokOnline page: **Cloudflare Turnstile challenge** (`challenges.cloudflare.com/.../turnstile/...`) and HTTP 403; page never loaded. Not bypassed.
  - FamilySearch "Hungary Civil Registration, 1895–1980" / Jewish records search, logged out: `https://www.familysearch.org/search/record/results?q.surname=Jusztusz&q.givenName=Lajos&q.birthLikePlace=Hogyesz` → "Historical Record Search Results (0)"; the site header shows **SIGN IN** (not logged in). Image access requires login.
  - MACSE: the civil/church indexes are for members or contributors (`cms.macse.hu/anyakonyv`), no public result obtained.
  - JewishGen Hungarian Births database: results now require login (`search-results.php` says "Log in to see results", `searchjson.php` 401). Not bypassed.
- **What compiled/index sources say (do not settle the conflict):**
  - **OFB Hőgyész, I28582 (compiled):** Lajos JUSTUS, born **20 Sep 1889** in Hőgyész; "Birth: **Hőgyész 407**"; occupation Lohnkutscher; residence Harc; died 1944 Auschwitz (cites YV 1235279).
  - **YV Page of Testimony, original scan (image), form 2115676 / image 117:** father Janos writes Lajos's birth as **"1889 SZEPTEMBER 12"** in Hőgyész. His 1912 marriage entry (original image, prior pass) says **20 September 1889**.
  - **OFB I28583 (compiled):** Friderika FRIEDENTHAL, born **03 May 1889** in Mucsi. **YV PoT scan 118 (image):** "1889 MAJUS 1", "HUNGARIA MUCSI". Marriage entry: 3 May 1889.
- **What would settle it:** the original 1889 entries (Lajos, entry/page "Hőgyész 407"; Friderika, Mucsi) in MNL X 5416 / box A3535 / vol. 370/4 / film 4651, or FamilySearch's images of film 4651 while logged in. No image viewed this session.
- **Evidence:** `fs_search_jusztusz.png`, `yad_PoT_arch_16031914_325_4452_117.jpg`/`_118.jpg` (full scans), `ofb_I28582.png`, `ofb_I28583.png`.

---

## 2. Móricz Jusztusz and Nina Guthmann; parents, marriage, dates, Hőgyész family book

**Status: compiled OFB data viewed in the real browser (index/compiled, not primary images). Primary registers blocked as in §1.**

All OFB pages were opened in the browser and captured (`ofb_<ID>.png`). Base URL: `https://www.online-ofb.de/famreport.php?ofb=hoegyesz&lang=en&ID=<ID>`.

| ID / page | Person | Fields as displayed (quoted) |
|---|---|---|
| I28149 `ofb_I28149.png` | **Moritz JUSTUS** (also "Moritz /Justitz/") | b. **13 Jan 1858** Hőgyész; d. **24 Mar 1929**; isr.; occupation **Kleinhändler; Mietwageninhaber, Lohnkutscher**; residence 1894–1908 Hőgyész, **Kalaser Gasse HNr. 114**; married **Nina GUTHMANN on 12 Dec 1882 in Hőgyész**. **Father: Jakob JUSTITZ** (b. abt 1833 Hőgyész, d. 08 Aug 1914 Hőgyész); **Mother: Rosi BIEN** (b. abt 1836 Hőgyész, d. bef. 1914). |
| I28150 `ofb_I28150.png` | **Nina GUTHMANN** (also "Lina /Guthmann/", married name "Nina /Justus/") | b. **29 Mar 1856** Hőgyész; d. **16 Jul 1935** Hőgyész; isr.; **death informant: Miksa Justus; cause: Blutarmut**. **Father: Abraham GUTHMANN** (b. abt 1799 Stupava, d. 28 Dec 1890 Hőgyész); **Mother: Pepi WEIß** (b. abt 1818 Szakály, d. 08 Feb 1892 Hőgyész). |
| I26778 `ofb_I26778.png` | **Jakob JUSTITZ** (also "Jakob /Justus/") | b. abt 1833 Hőgyész; d. **08 Aug 1914** Hőgyész; occupation Hausierer, Fischhändler; death informant **Moritz Justus**; married **Rosi BIEN on 24 Feb 1857 in Hőgyész**; father **Hermann JUSTITZ**, mother **Hani ENGEL**. |
| I26780 `ofb_I26780.png` | **Rosi BIEN** (also "Sali /Bien/") | b. abt 1836 Hőgyész; d. bef. 1914; father **Salamon BIEN** (b. abt 1788 Hőgyész), mother **Esther KOHN** (b. abt 1798 Mánfa, d. 24 Apr 1856 Hőgyész). |
| I29711 `ofb_I29711.png` | **Hermann JUSTUS** (Móricz's brother) | b. **20 May 1860** Hőgyész; d. **27 May 1921** Hőgyész; Schneidermeister; see §5. |
| I39471 `ofb_I39471.png` | **Miksa JUSTUS** (Lajos's brother) | b. **24 Apr 1894** Hőgyész ("Birth: Hőgyész 122"); Textilhändler; see §5. |

**Children of Móricz & Nina listed by the OFB (I28149):** Etel (2 Apr 1884 – 2 Dec 1942 Hőgyész), Berta (29 Sep 1885 – 15 Aug 1944 Auschwitz), Charlotte/Sarolta (9 Jan 1887 – Auschwitz), Armin (16 Jun 1888), **Lajos (20 Sep 1889 – 1944 Auschwitz)**, Adolf (26 Jan 1893), Miksa (24 Apr 1894 – d. 1976 per Budapest burial index), Josef (16 Sep 1895 – 16 Jul 1916 Hodonin), Salamon (22 Feb 1897), Paula (14 Jun 1898 – 15 Aug 1944 Auschwitz), Imre (9 Aug 1902 – d. Bolgyirevka, Russia).

**Assessment.** OFB is a compiled local family book (Weiland & Farkas; sources stated on the site: Catholic/Jewish Matrikeln from 1842, civil registers, tax lists). It is consistent with the 1912 marriage entry's naming of Móricz and Nina as Lajos's parents. The new generation (Jakob Justitz & Rosi Bien; Abraham Guthmann & Pepi Weiß; Hermann Justitz & Hani Engel; Salamon Bien & Esther Kohn) is **compiled-only** until the corresponding Hőgyész registers (marriages 1862–1885, vol. 370/6; deaths 1860–1885/1886–1895, vols. 370/9, 370/10; films 4651) are viewed. The 1882 marriage (12 Dec 1882) and the 1929/1935 deaths are not yet read from original civil/Jewish entries.

---

## 3. Verona Goitein (and Rafael Friedenthal's parents and marriages)

**Status: parents and dates — probable-high (OFB + prior records + CDEC); death/burial — confirmed by cemetery indexes; no birth or death register image read.**

### 3.1 What the Hőgyész OFB says (compiled; browser pages captured)
- **I28585 `ofb_I28585.png` — Verona GOITEIN** (name after marriage "Verona /Rubin/"): b. **05 Feb 1846** Hőgyész; d. **1920** Kecskemét; isr. Spouse 1: **Adolf RUBIN** (b. abt 1834 Bonyhád, d. deceased), married **31 Mar 1868 in Hőgyész**; "No children found!" (conflicts with Adolfine Rubin — see below). Spouse 2: **Rafael FRIEDENTHAL**, married **23 May 1880 in Hőgyész**; child listed: Friderika (3 May 1889 Mucsi – Jul 1944 Auschwitz).
  - **Parents as displayed: Father: Zwi Hirsch Hermann GOITEIN** (b. abt 1800 Balassagyarmat; d. 24 Jul 1859 Hőgyész); **Mother: Sarolta TELLER** (b. abt 1810 Komárom; d. 17 Feb 1891 Hőgyész).
  - Siblings listed: Salamon (b. 1826–30 Komárom), Elias Menachem (abt 1838 Komárom – 25 Sep 1902 Hőgyész), Amalia (abt 1841 – 1917 Vác), "Bendek" (15 Jul 1842 Hőgyész), "Benedig" (2 Aug 1843 Hőgyész – abt 1923 Kaposvár), **Fany (05 Feb 1846 Hőgyész – deceased)**, Gedalje (3 Oct 1848 – 25 Apr 1883 Poznań), Netti (1 Jul 1852), Aron (19 Sep 1853 – 24 Feb 1859). The duplicate/twin "Fany" with the same birth date as Verona needs checking against the 1846 register.
- **I28584 `ofb_I28584.png` — Rafael FRIEDENTHAL:** b. **1836** Bonyhád; d. **1913** Kecskemét; occupation **"1880 Kaufmann in Bátaszék"**; married Verona 23 May 1880 Hőgyész. **Father: Saul FRIEDENTHAL; Mother: Helena MEISEL** ("† bef. 1880"). Only child listed: Friderika.
- The OFB's names agree with the prior original records: Verona in the 1912 marriage entry and 1913 death entry; her brother Benedek's 1921 death entry naming parents "Goitein Ármin" and "Teller Sarolta". **No record yet read that calls Verona a daughter directly**; the OFB's statement (compiled from Matrikeln) is the closest so far. Date conflicts: OFB b. 5 Feb 1846, d. 1920; cemetery index b. 1845, d. 1920; German Wikipedia's Zvi Hirsch/Hermann Goitein 1805–1860, Szoli Teller 1815–1895; OFB 1800–1859 and 1810–1891.
- **Rafael's parents conflict:** 1913 death entry (image) = **Saul Friedenthal** + **Róza Mandel**; OFB = **Saul Friedenthal** + **Helena Meisel**. The father now agrees (correction to the prior "Lajos" reading); the mother is unresolved (possibly two wives / stepmother / error). CDEC gives Raphael b. 1835, d. 1924 (wrong against the proved 1913 death), so its dates are not reliable.

### 3.2 Kecskemét Jewish cemetery (index; corroborates identity and burial)
- **Find a Grave 165661389** — `https://www.findagrave.com/memorial/165661389/rafaelne-friedenthal`: **"Rafaelne Friedenthal, BIRTH 1845, DEATH 1920, BURIAL Kecskeméti zsidó temető, Kecskemét… PLOT Section: 11/978; Memorial ID 165661389; Created by: JOHN SVADBIK; Added: 22 Jun 2016; No grave photo."** "Rafaelne" = wife of Rafael. Evidence `findagrave_165661389.png`.
- **ÖRÖKLÉT (oroklet.hu) Kecskemét cemetery list, search-index snippet (site returned 404 at visit):** **"11/978 | Friedenthal Rafaelné Goitein Verona | 1845-1920"** — explicitly equates Rafaelné Friedenthal with **Verona Goitein**. Same snippet lists "11/721 Friedenthal Rafael 1836-1913"; "11/681 Friedenthal Ignácz 1875-1912"; "11/998 Friedenthal Izidorné Berger Matild 1881-1921"; "21/407 Friedenthal Miksa 1871-1940"; "21/261 Friedenthal Miksáné Goldberger Sarolta 1872-1934"; "11/450 Friedenthal Rozália 20 napos 1902-1903"; Goitein entries (Ernő 1884–85, György 1897–98, Jónásné Austerlitz Teréz 1862–1935, Miksa 1870–1943, Oszkár 1891–92).
- **Find a Grave 165661388** — Rafael Friedenthal 1836–1913, same cemetery, plot **Section 11/721**, no photo (`findagrave_165661388.png`). Search of the same cemetery returned **Ignacz Friedenthal 1875–1912, plot 11/681** (memorial 165661383) — i.e. Rafael's son by Natália Braun died in 1912 (prior 1902 marriage record: Ignác b. 25 Jul 1875 Bátaszék). Matilda Berger (his widow) d. 1921, plot 11/998 (ÖRÖKLÉT snippet), consistent with her being "Friedenthal Izidorné Berger Matild".
- **No image** of the 1920 Kecskemét death entry was found; Kecskemét civil deaths 1920 need FamilySearch/MNL access.

### 3.3 CDEC (Milan) — Richetti photographic archive: new corroboration of family and siblings
- **Person record "Friedenthal, Raphael"** — `https://digital-library.cdec.it/cdec-opac/person/detail/person-CDEC201-4457/friedenthal-raphael` (viewed, `cdec_raphael_friedenthal.png`): "Raphael Friedenthal è produttore di vini in Ungheria. Sposa Verona Goitein ed è padre di **13 figli** tra cui Ermanno Friedenthal." Source: "Archivio CDEC, Fondo fotografico Richetti Elia Enrico (n. 597)". Dates shown 1835–1924 (unreliable; conflicts with the 1913 death entry).
- **"Friedenthal, Ermanno"** — `https://digital-library.cdec.it/cdec-opac/person/detail/person-CDEC201-829/friedenthal-ermanno-2` (viewed, `cdec_friedenthal_ermanno.png`): "Ermanno Friedenthal nasce a **Bátaszék il 10 marzo 1881**… Nel 1908 sposa **Amelia Anna Laura Benedetta Campagnano**… Rabbino Capo di Cuneo e poi, dal 1910 al 1914, di Gorizia… Dal 1916 è **Rabbino capo di Kecskemét** e nella città ungherese nasce l'ultimogenita **Adele**. Dal 1945 fino alla sua morte, avvenuta il **26 settembre 1970**, è Rabbino Capo della Comunità ebraica di Milano." This makes Friderika's brother (the "Herman Ermanno" of the tree) a documented person and places the family in Kecskemét while her parents lived and died there (1913/1920).
- **"Bano, Gabor"** — `https://digital-library.cdec.it/cdec-opac/person/detail/person-CDEC201-4504/bano-gabor` (viewed, `cdec_bano_gabor.png`): alternative name "Friedenthal, Gabor"; spouse **Gruner, Alice**; **"figlio/figlia di: Rafael Friedenthal - Verona Goitein"**; b. **22 agosto 1888**; d. **10 febbraio 1964** in **Zurigo**. This is independent (Italian family-tree) corroboration that **Gabor Bano Friedenthal** (the 1956 New York arrival "Bano Gabor") was a son of Rafael & Verona and therefore Friderika's brother.
- **Portrait of Verona:** CDEC photo record `https://digital-library.cdec.it/cdec-opac/photo/detail/IT-CDEC-FT0001-0000057755/`: "Ritratto di Verona Goitein in Friedenthal", inventory **597-002**, dated 1910–1920, anonymous studio portrait, from the Richetti donation. (Record read via search result; image not downloaded here.)
- **Reading:** CDEC gives 13 children of Rafael & Verona, but names only Ermanno and Gabor Bano in the indexed person records; the full Richetti family tree is cited by CDEC as an archive document but is not online in the pages viewed.

---

## 4. Holocaust-era local records

### 4.1 Yad Vashem Pages of Testimony — original scans viewed (images)
The Yad Vashem item pages (`https://collections.yadvashem.org/en/names/1235279`, `/1724006`, `/16855450`, `/10264669`) were opened in Chrome. The item pages expose the scans from `https://assets.yadvashem.org/image/upload/t_f_image/f_auto/q_auto/v1/remote_media/arch1_yadvashem/16031914_325_4452/<n>.jpg`; **117, 118 and 116 were downloaded and read** (full scans and previews in `evidence_browse/`).

| Scan | Form no. | Person | Fields as handwritten (quoted) |
|---|---|---|---|
| **117** `yad_PoT_arch_16031914_325_4452_117.jpg` | 2115676 (bottom 106511) | **Lajos JUSTUS** | Családi neve: **JUSTUS**; Neve: **LAJOS**; Születési hely: **HOGYESZ HUNGARIA**; Születési év/hó/nap: **1889 SZEPTEMBER 12**; Apja neve: **MOR JUSTUS**; Anyja neve: **REGINA JUSTUS**; Házastársa: **FRIDERICA FRIEDENTHAL**; Háború előtti és alatti lakhely: **HUNGARIA HARC TOLNA MEGYE**; Halál körülményei: **"DEPORTALAS 1944 JUN. AVSZWITZ."**; Alulírott: **JANOS JUSTUS**; lakik: **"SAO-PAULO, BRAZIL AV. G. SAVILLE DODD 642"**; rokoni kapcsolat: **"ÉDESAPÁM"** (my father); Kelt: **"SAO-PAULO, BRAZIL 4 OKTOBER 1989"**; signature in Hebrew script. |
| **118** `yad_PoT_arch_16031914_325_4452_118.jpg` | 2115677 (bottom 106514) | **FRIDERICA JUSTUS** | Családi neve: **JUSTUS**; Neve: **FRIDERICA**; leánykori neve: **FRIDERICA FRIDENTHAL**; Születési hely: **HUNGARIA MUCSI**; Születési idő: **1889 MAJUS 1**; Apja neve: **FRIDEDENTHAL** (written so; clearly intended Friedenthal); anyja neve blank; Házastársa: **LAJOS JUSTUS**; lakhely: **HUNGARIA HARC TOLNA MEGYE**; Halál: **"DEPORTALAS 1944 JUN. AVSZWITZ."**; Alulírott: **JANOS JUSTUS SAO-PAULO BRAZIL AV. G. SAVILLE DODD 642**; rokoni kapcsolat: **"ÉDESANYÁM"** (my mother); Kelt: **"SAO-PAULO BRAZIL 4 OKTOBER 1989"**. |
| **116** `yad_PoT_arch_16031914_325_4452_116.jpg` | 2115675 (bottom 106513) | **Viktor JUSTUS** (son of Sándor & Elisabet) | Családi neve JUSTUS; Neve **VIKTOR**; szül. **HUNGARIA BUDAPEST 1928 FEBRUAR 27**; Anyja neve: **ELISABET JUSTUS**; Apja neve: **SANDOR JUSTUS**; lakhely Budapest, Csávádi u. 5; Halál: **"MAUTHAZEN DEPORTALAS 1944 OKT. 15 ÉN"**; Alulírott: **ELISABET JUSTUS**, lakik: **"SAO PAULO BRAZIL AV. GEORGE SAVILLE DODD 642"**; kapcsolat: **"FIAM"** (my son); Kelt: **"SAO PAULO BRAZIL 4 OCT 1989"**. |

- The **same São Paulo street address** is given by Janos and by Elisabet Justus (Viktor's mother) on forms dated the same day (4 Oct 1989): new evidence that Elisabet (widow of Sándor) lived in the same household/address as Janos in São Paulo. (YV item for Viktor per prior report: 1235278, page `/en/names/13574168`; this pass read the scan, not that item page.)
- **Janos Iustus "alive postwar"** item page `https://collections.yadvashem.org/en/names/16855450` (index): two records — **Record 1 Item 15931682**, **Record 2 Item 16362479** — both "Page of Testimony"; fields: First name Janos, Father Lajos/Laiosh, Mother Friderica/Frederika, maiden name Fridenthal/Fridental, permanent residence Harc, Tolna, **Post War Location Brazil**, status **alive post war**. **No submitter name or address is displayed** for either record, and no scan specific to Janos was found (the images shown on the page were the parents' scans 117–118). The scan and submitter remain open.
- **YV 10264669 (Ferentz Jusztusz)** item page (index) — opened, Record 2 clicked: Record 1 Item **5287725** "Nevek – Victims of Hungarian Labour Battalions": b. 19/03/1915 Hőgyész; mother **Frida**, maiden **Friedenthal**; unit 101/52 TMSZ; status missing. Record 2 Item **7491654**: "Jusztusz Ferencz", b. 1915 Hőgyész, mother **Frida**, profession builder, survived; source "Card file of names of survivors who returned to Hungary, prepared by DEGOB, 1945–1946". Record 3 Item 14069703: photograph, Hall of Names, archival signature 15000/14069703.
- Screenshots: `yad_1235279.png`, `yad_10264669.png`, `yad_16855450.png`.

### 4.2 Harc local history (Hungaricana; OCR of the book page viewed)
- **Sudár Géza, "Harc község krónikája", in *Tolna Megyei Levéltári Füzetek 7. Tanulmányok* (Szekszárd, 1999), p. 259** — `https://library.hungaricana.hu/hu/view/TOLM_Lf_07/?pg=259` (viewed; `hungaricana_TOLM_Lf_07_pg259.png`). The section **"A II. Világháború hősi halottai és áldozatai 1939-1945."** lists the village's dead, including **"Jusztusz Lajos, Jusztusz Lajosné"** in the sequence of Harc victims. This is a published local memorial list (derived from village records), naming both as Harc's wartime dead; no dates or house number.
- **Harc 1944 name lists (not online):** Braham's endnotes (MEK online edition, note 31 to the Zone IV chapter) state that the Jewish resident lists of Harc are in **MOL/Tolna County Archives microfilm rolls 132 and 166–168, 171**, and point to *Évszázadokon át* (Tolna Megyei Levéltár, 1990) pp. 585–596 for ghetto maps/documents. No digitised list or Kaposvár–Auschwitz transport list was located online this pass. **Open (archive/microfilm).**

### 4.3 HDKE (Holokauszt Emlékközpont) name database — negative for our Lajos & Friderica
`https://www.nevek.hdke.hu/` searched (results pages + person pages; screenshot not needed, fields copied):
- **"Jusztusz"** → 5 results: Jusztusz Ármin (Kaposvár, deported, died 1944), Jusztusz Árminné (Kaposvár), Jusztusz Imre (Szob, labour service), **Jusztusz Lajos (last residence Szekszárd; "Deportálták: Nem")**, Jusztusz Lajosné (Szekszárd; "Deportálták: Nem"). The Szekszárd couple is not our Harc couple; HDKE appears **not to carry Lajos and Friderika of Harc** (they are in YV, the Harc book and the OFB). No "Jusztusz" from Harc.
- **"Justus"** → 11, incl. Justus György (b. 3 Nov 1929 Hőgyész; the cousin), Justus György (Pécs), Justus Henrik, Henrikné, Jakab, Mór, Mórné, Rezső (Pécs), Rudolf (b. 20 Jan 1900 Pécs), Istvánné and Péter (Újpest). None is George Robert, Ferenc, József or János.
- **"Friedenthal"** → 38; **"Goitein"** → 34+; no Verona/Rafael (deaths predate the 1938–45 scope).
- **Friedenthal Károly cluster (see §5.3):** person 78016 Friedenthal Ágnes, b. 20 May 1934 Hőgyész, parents **Károly Friedenthal** and **Margit Gerőfi**, last residence "Hőgyész vagy Gyönk", died Auschwitz **7 July 1944**; person 73656 Friedenthal Károlyné née Gerőfi Margit, b. 23 Jun 1900 Szekszárd, parents Lipót Gerőfi & Janka Weisz, last residence Hőgyész/Gyönk, died Auschwitz 7 July 1944; person 40843 **Friedenthal József**, b. 12 Mar 1891 **Kereki**, mother **Blau Gizella**, father **Friedenthal Ignác**, last residence Budapest VII, Nefelejts u. 55, died 1 July 1944 Budapest; person 34273 Friedenthal Ágnes, last residence Székesfehérvár, deported.

### 4.4 DEGOB — no protocol found
`https://www.degob.hu/?extsearch` free-text search for **Jusztusz, Justus, Jusztus, Justusz, Hőgyész** returned **"Nincs találat."** (the search engine works: "Auschwitz" → 1895 találat, "Budapest" → 1121). So no DEGOB protocol naming the family was found by free text; Ferenc's DEGOB **card-file** entry exists only via the YV index (Item 7491654, §4.1). This is a limited negative (DEGOB's site covers protocols, not the separate card index).

### 4.5 Arolsen Archives — site blocked; index via Hungarian Records
- **Direct Arolsen search blocked:** `https://collections.arolsen-archives.org/en/search/?s=Justus` returned **"The service is unavailable."**; later the same URL timed out. The home page loaded; using its search box did not return results. Recorded as server-side outage, not bypassed.
- **Arolsen index via `hungarianrecords.com/name-index/justus/`** (index page viewed, screenshot `hr_jusztusz_page.png`; text snapshots `hr_*.txt`): among 28 Arolsen "Justus" entries, the relevant hits are **György/Georg/Gyorgy Justus b. 1929, place "Högyez"/Hőgyész** — multiple Mauthausen entry/death lists (ITS refs 1.1.26.1/ 1279863, 1296908, 1297490, 1299793, 1299806, 1302223, 1319985, 1287067) — the same cousin as YV; no Arolsen entry for Lajos b.1889, Friderika, Verona, Rafael or Ferenc/József/János of Harc.
- **Other Arolsen entries of possible collateral interest (unlinked):** "JUSTUS Georges b. 1895 Pécs" (emigration record 3.1.3.1/ 80199294; post-war registration card 3.1.1.1/ 67534009); "JUSTUS Janos b. 1892 Pécs" (emigration 3.1.3.1/ 80199295); "JUSTUS Lidia b. 1892 Eger" (emigration 3.1.3.1/ 80199296); "JUSTUS Anna b. 1908 Arad" (emigration 3.1.3.1/ 80199293); "JUSTUS Istvan b. 1898" (survivor list 3.1.1.3/ 78775854) and "Justus Stefan b. 1898" (Buchenwald survivor lists 1.1.5.1/ 5356108, 5358990); "JUSTUS JOSEF b. 1923 Budapest" (post-war relief/emigration file 3.2.2.1/ 81408865); "Jusztusz Rudolf b. 1900 Pécs" (Arbeitskopien 1.1.8.1/ 10795860). Some may correspond to the other 1947–49 New York arrivals (Stephan, Joseph) but nothing connects them to Lajos's family. **Not linked.**
- **Friedenthal Arolsen index** (31 entries) and **Goitein** (11) and **Jusztusz** (4) — none names Friderika, Rafael, Verona, Lajos or the siblings as victims/survivors; the four Jusztusz entries are Paris-list/other people (Catherine b.1911 née Paunz; Philippine b.1900 née Leive; Théodore Barthélemy b.1906; Rudolf b.1900 Pécs).

### 4.6 Yad Vashem "Hőgyész Jusztusz cluster" — no new linking record beyond OFB
No YV page was found this pass naming Lajos or Móricz as parent of the cluster; the only new linking evidence for them is the OFB family book (§5). Why Rachel's husband "Hermann" etc. are plausible relatives is set out in §5.

---

## 5. Hőgyész-area Jusztusz households and Károly Friedenthal

### 5.1 Miksa (b. 1894) — Lajos's brother; his children
**OFB I39471 `ofb_I39471.png`** (compiled): **Miksa JUSTUS**, b. **24 Apr 1894** Hőgyész ("Birth: Hőgyész 122"), **Textilhändler**, son of **Moritz JUSTUS** and **Nina GUTHMANN**; Spouse 1 **Elisabeth WEIß** (1893 – 8 Jul 1944 Auschwitz), married; children **Jenő** (27–28 Oct 1921 Hőgyész), **Zsuzsanna** (b. 25 Oct 1922 Hőgyész, † Stutthof/Danzig), **Terézia** (b. 11 Apr 1924 Hőgyész, † Stutthof/Danzig), **"Görgy"** (b. 3 Nov 1929 Hőgyész, † 31 Mar 1945 Mauthausen); Spouse 2 **Margit LINKSZ** (b. 1 Mar 1895 Karád), married **11 Aug 1946 in Hőgyész**, witnesses Oszkár Ladányi, Árpád Déri.
- **Connects** Zsuzsanna, Terézia and György to Móricz & Nina as grandchildren (via Miksa) **in the compiled OFB**. **Conflict:** YV 13427061 says **György (b. 1929 Hőgyész) was the son of Béla and Beila Jusztusz** and died Mauthausen 31 Mar 1945; YV 13427094 says Erzsébet Beila Jusztusz née Weiss (b. 1893) was the wife of **Miksa**. OFB lists György under Miksa & Elisabeth Weiß. One of the records has the father's given name wrong; the dates/places match one boy. Do not resolve without the birth entry.
- **Budapest burial index (Kozma Street Jewish cemetery, `database.budapestjewishcemetery.com`, index, `budapestjewishcemetery_search_justus.png`):** **"Jusztusz Miksa, 82, 1894–1976, B / 8 / 24"** and **"Jusztusz Miksáné Linksz Margit, 70, 1895–1965, 23 / 28 / 16"** — i.e. Miksa survived the Holocaust, remarried Margit Linksz, died 1976, and is buried in Kozma Street cemetery. This independently fits the OFB's second marriage.
- Also in Kozma search: "Jusztusz Ernő 82 1890–1972 F/8/31", "Jusztusz Dezső 73 1871–1944 17/B/14/34", "Jusztusz Manó 61 1869–1930 11/13/35", etc. — other Budapest Jusztusz families, not linked.

### 5.2 Hermann (b. 1860) — Móricz's brother; Béla; Rachel/Rosa
**OFB I29711** (compiled): **Hermann JUSTUS**, b. **20 May 1860** Hőgyész, d. **27 May 1921** Hőgyész, **Schneidermeister**, son of **Jakob JUSTITZ** and **Rosi BIEN** (brother of Móricz). Spouse 1 **Berta ZEILER** (b. abt 1874, d. 2 Aug 1910 Hőgyész): children **Margaretha** (17 Oct 1899 – 1944/45 Auschwitz), **Rosalia** (1 Apr 1901 Koppányszántó), **Elisabeth** (15 Jul 1907 Hőgyész). Spouse 2 **Rosa BREUER** (b. 8 Mar 1877 Hőgyész, d. 8 Jul 1944 Auschwitz), married **19 Mar 1911** Hőgyész, witness Jonas Eugen Engelmann, Nathan Braun; son **Béla** (b. Koppányszántó).
- **Connects:** Hermann is Móricz's brother, so his children/grandchildren are Lajos's first cousins/nieces/nephews (compiled OFB). **Rosa Breuer** matches YV **"Rachel Jusztusz, b. 1877, widow of Hermann, lived/died Hőgyész, murdered Auschwitz 08/07/1944"** (Rachel may be her Hebrew name; d. 8 July 1944).
- **Béla (b. 1899 Hőgyész):** YV DEGOB survivor card (Item 7491639) says **mother Berta**; OFB lists Béla as son of **Rosa Breuer**. YV 13427063/13427061 call Béla (and Beila) the parents of Edit and György. Conflict: Berta Zeiler vs Rosa Breuer as Béla's mother. Either way he is Hermann's son in OFB and thus Móricz's nephew (compiled only).

### 5.3 Károly Friedenthal of Hőgyész/Szekszárd
- **YV (prior):** Károly Friedenthal b. 1901 Kereki, mother Gizella, married, lived Szekszárd, survived (Item 7271023); wife **Margit Friedenthal née Gerőfi** b. 1900 Szekszárd, parents Lipót Gerőfi & Janka Weisz, lived Hőgyész, died Auschwitz 7 Jul 1944 (Item 5790333); daughter **Ágnes** b. 1934 Hőgyész, died Auschwitz (search result).
- **HDKE (index, §4.3):** confirms Ágnes's parents **Károly Friedenthal & Margit Gerőfi**; and shows **Friedenthal József b. 12 Mar 1891 Kereki, parents Friedenthal Ignác & Blau Gizella**. Since Károly's mother is also **Gizella** and born in the same village **Kereki**, József and Károly are probably brothers, sons of an **Ignác Friedenthal & Gizella (Blau)** of Kereki.
- **Conclusion:** Károly's father was an Ignác Friedenthal of Kereki with wife Gizella Blau (probably born c. 1860s), **not** Rafael's son Ignác (b. 25 Jul 1875 Bátaszék, married Matilda Berger 1902, died 1912 per Kecskemét burial index). The families share the Friedenthal surname, and a distant connection remains theoretically possible, but **no link to Rafael is proved, and the known Ignác is a different man by wife and generation**. Treat Károly as not linked.

### 5.4 Sándor of Budapest (b. 1897) and "Teréz née Kohn"
- **1946 Budapest survivor register (transcription via HungarianRecords, index):** **"Jusztusz Sándor, Mother: Guttmann Linka, b. 1897, birthplace Hőgyész, address in 1945: VII., Garay u. 21"**; **"Jusztusz Sándorné, Mother: Bechtl Fanni, b. 1908, born Broin Erzsébet, birthplace Kaposvár, same address"**. YV survivor list (prior): Sándor b. 22 Feb 1897, waiter, Budapest VII Garay u. 21/41. **His mother being Guttmann Linka excludes him as a son of Móricz & Nina.** A 2002 Genforum/JewishGen message ("Victor Jusztusz (Justus) son of Alexander and Erszebet Jusztusz… the son of my grandfather's (Lajos Justus) brother") is family memory only and conflicts; treat Sándor as an unproven relative (possibly a Guthmann-side cousin). His widow Erzsébet/Elisabet is the "Elisabet Justus" submitting Viktor's PoT from Janos's São Paulo address in 1989 (§4.1); São Paulo Folha notices also list **"Elizabeth Justus"** and **"Ludwig Justus"** buried in Butantã q. 180 sep. 16–17 set. B, with matzeiva announced 18 Dec 2005 (snippet/screenshot `folha_2005-12-18_mortes_Elizabeth_Ludwig_Justus.png`). Ludwig's identity is not established.
- **Teréz née Kohn** (wife of Jakob Jonathan Justus, mother of Imre b.1910 and Judit b.1930, per prior report): no record found connecting Jakob Jonathan to Móricz or Nina; OFB I49774 exists for the son György b. 1913 but the link is not shown in the pages read. **Open/unlinked.**

---

## 6. Ferenc's 1940 Budapest marriage entry 1644 — note and witness signature (original image re-read)

The full register scan used is the one already in `evidence_hungary/fs_sources/L1LP-74H_src0.jpg` (4990×3369; FamilySearch image attached to profile L1LP-74H i/0; entries 1643–1645, page 594–595). New crops were made from it under `evidence_browse/`.

- **Witness signature (image):** The first "tanu" signature for entry 1644 reads clearly **"Jusztus János p.k."** ("János" is unambiguous in `1940_e1644_witness1_JusztusJanos_zoom.jpg`). The witness column for the same entry names **"Jusztusz Lajos / Budapest IV. Rákóczi út 40."** The second witness signature reads "Billitzer Dezső p.k." Thus the person named as witness (the father Lajos) did not sign; **János Jusztus** did. Given the family, this is almost certainly Ferenc's brother János (b. 1 Mar 1920), then 20 years old and otherwise well enough to act as witness; it is the first Budapest appearance of János besides his 1945 survivor registration. (Confidence high for what is written; medium for identifying him with János b. 1920.)
- **Marginal note, column 9 "Utólagos bejegyzések. Kiigazítások." (image; `1940_marriage_e1644_1950note_zoom.jpg`, `1940_e1644_note_line*_zoom4x.jpg`):** literal reading, line by line:
  1. `L. foly. [first word uncertain] 1950. márc. 7-én meg-`
  2. `kezdett a bpesti I. ker. bír. előtt` (the abbreviation after "bír." is squeezed; "bíróság előtt" is the sense)
  3. `96/1950 sz. 1957. máj. 8-án Török Sán-`
  4. `dor bírói h. által.` ("bírói h.[atározat] által" — by judicial decision)
  - **Sense:** a Budapest I district court matter, **case no. 96/1950**, begun **7 March 1950**, concluded/decided **8 May 1957**, signed under the name of judge(?) **Sándor Török**. Hungarian marriage registers enter dissolution/divorce in this exact column with court, case number and final date (see 6/2003 BM rendelet 66. § quoted in search results). The note therefore most probably records the **divorce/dissolution of Ferenc Jusztus and Etelka Billitzer**. The first word ("L. foly." / "L. fej."?) is not reliably legible; the 1950/1957 dates and case number are clear. Confidence: medium-high for "court annotation, probably divorce", medium for the exact abbreviations.

---

## 7. America: 1948 arrival, naturalization, death certificate, addresses

### 7.1 George R. Justus — Washington death certificate **found and read (image)**
- **Washington State Archives Digital Archives**, Department of Health, Death Certificates, July 1, 1907–2001; record page `https://digitalarchives.wa.gov/Record/View/34EAC0F314DB39D05320FF36E20A3A07`; **Reference Number DE_1995025934**; certificate image PDF `https://digitalarchives.wa.gov/DigitalObject/Download/aa75be3a-576e-4f92-a577-40f91ddd2113` (saved as `WA_death_certificate_George_R_Justus_1995_DE_1995025934.pdf`; page image `WA_death_certificate_George_R_Justus_1995_p1.png`; record screenshot `wa_death_record_george_r_justus_detail.png`).
- **Fields as typed/written on the certificate:** Local file no. 8057; State file no. 5 25934; Name **George R. Justus**; Sex M; **Death date 8/30/95**; age 82; **Birth date 8/14/13**; **Birthplace HOGYESZ, HUNGARY**; died at home, **36601 Pacific Hwy South, Federal Way**, King County, Washington; married; surviving spouse **Madeleine J. Schonberger**; SSN **532-30-4770**; usual occupation **C.E.O.**, kind of business **Cedar Home Mfg.**; residence 36601 Pacific Hwy So., Federal Way, King, WA 98003; **47 years in county**; **Father's name: LOUIZ JUSZTUSZ**; **Mother's maiden name: FREDERIKA FRIEDENTHAL**; **Informant: Madeleine J. Justus, 36601 Pacific Hwy South, Federal Way, WA 98003**; **Disposition: CREMATION, 9/1/95; CREMATORY: BONNEY-WATSON CREMATORY, SEATTLE, WA**; facility Bonney-Watson Federal Way, 1535 SW Dash Pt Rd; cause: chronic renal failure due to cardiomyopathy due to coronary artery disease, hypertension; physician Dr. Michael Wukelic; date signed 8-30-95; ME/coroner case NJA#2841-95; date received Aug 31 1995.
- **What it proves:** primary record of death, birth date/place, **parents' names (father Jusztusz, mother Friedenthal)**, spouse, informant, residence, occupation and **cremation 1 Sep 1995 at Bonney-Watson** (no burial). It settles the burial/cremation question: cremated. It also corroborates the 1913 birth entry and puts George in King County from c. 1948 (47 years).
- **Madeleine:** Death Index only — record `https://digitalarchives.wa.gov/Record/View/0F81428FBF39467FF6F0E36B5ABD6C86`, **Reference DOH_Death_2015_2017_77492**: **Madeleine J Justus**, death **5/3/2016**, King County, age **99**, sex F, residence King County. No certificate image online (within 25 years). Screenshot `wa_death_index_madeleine_justus_detail.png`.

### 7.2 Naturalization — index result for George found; image still login-blocked
- **FamilySearch index page (accessible logged out!)** `https://www.familysearch.org/ark:/61903/1:1:6ZRF-S1XC?lang=en` (screenshot `fs_wa_nat_george_index_page.png`): *"Washington, Naturalization Records, 1850-1994"*, **George Robert Justus**; **Naturalization: 15 Feb 1954, Seattle, King, Washington, United States**; **Birth: 14 Aug 1913**; **Certificate Number: 7165452**. "Image Unavailable" (login required for the image). This supplies the petition/naturalization date, place and certificate number (answers part of Q2); the petition's stated arrival date/ship and spouse details would be on the image, not obtainable logged out.
- **WSDA Digital Archives** naturalization collection: search first name George / last name Justus → **"No search results found."**; last name Justus with first blank → no results; "Jusztusz" all collections → no results. (WSDA's naturalization series covers county courts only, so this is not a negative for the federal petition.) Screenshot `wa_digitalarchives_death_george_justus.png`.
- **Ancestry:** `https://www.ancestry.com/` shows **LOG IN / SIGN UP** (not logged in); the Ancestry petition hint and record images remain behind subscription. Not attempted further.
- **Madeleine's naturalization petition:** no index page or ark found this pass; remains open (Ancestry hint "Washington, U.S., Petitions for Naturalization, 1860–1991", collection 2531).

### 7.3 1948 New York arrival — still blocked; important ambiguity about "Georges"
- **FamilySearch passenger-list and M1417 arks** (`24PR-FMC` Magdalena, `24PR-FMH` Marta, `QVP8-8XGV` Georges, `7DH6-6KPZ`, `7DH6-62MM`) all redirect to **`https://ident.familysearch.org/en/identity/login/?state=...`** ("Sign-in to your account", Username/Password). Not bypassed. The logged-out index trick that worked for the 1954 naturalization and the Brazilian marriage records does **not** work for the 1948 passenger lists.
- **Statue of Liberty–Ellis Island Foundation new Arrival Records Collection** (`https://www.ellisisland.org/arrival-search`): searching Magdalena Justus (and the earlier session's API queries) returns **"We're having trouble fetching the results right now. Please try again in a moment."** The Foundation's new search did not return the index rows. Prior session's saved index rows remain the only extract (`evidence_america/ellisisland_*.json`). **No ship, exact date, ages or contact obtained.**
- **Where the manifest is:** NARA **T715** (passenger lists, by date) and **M1417 Soundex index 1944–1948**, Soundex **J232** falls in **roll 42** (J-212 Freidel – J-525 Arvild/Aruid; list from germanroots.com, not NARA). A FamilySearch login (or NARA/Ancestry access) is needed to read the Soundex card (which gives ship + arrival date) and then the T715 manifest.
- **Caution (new):** Arolsen index shows **"Justus Georges, born 1895, Pécs"** with an emigration record (§4.5), and "Justus Janos b. 1892 Pécs", "Justus Lidia b. 1892 Eger", "Justus Anna b. 1908 Arad". Therefore the 1948 NY index row **"Georges Justus"** might be this older Pécs man, not George Robert Justus (b. 1913). The family narrative and the matching Magdalena/Marta rows still make our George likely on the same voyage, but "Georges = George Robert" is **probable, not proved**. Keep as open.
- **SS-5:** original not viewed; the derivative transcript (parents Louis Justus & Friderika Friedenthal; form 67270600190, Oct 1949; SSN 532-30-4770) still stands only as a derivative; the death certificate now independently gives the same parents.

### 7.4 Addresses / business timeline (partial)
- 14 Apr 1950: home and frozen-food business, **2827 30th Ave W, Seattle** (1950 census, prior).
- 1951: Spring Valley Montessori preschool opened at **Seattle's Grosvenor House**; moved 1957 to Federal Way Shopping Center, 1959 to present campus (WA Senate Resolution 2001-8700, lawfilesext.leg.wa.gov, snippet; prior A17).
- 1954: "opened a prefabricated home factory on the tide flats of **Tacoma**"; 1955 first product at Puyallup State Fair (Docomomo/WEWA). Northwest ORCA item: **Justus Solid Cedar Homes, Inc., 2116 Taylor Way, Tacoma** (founded 1955). Postcard: **Justus Co., Inc. General Office, Lakewood Tacoma Industrial Park, Tacoma, Washington 98499** (later 1970s). 1969: Justus Log Homes, Inc., 4300 S 104th Pl, Seattle (WA corporation record, later Lindal). 1978 California foreign-corp registration: 12604 N/E 39th St, Bellevue WA. Death certificate (1995): residence/place **36601 Pacific Hwy S, Federal Way**. The exact **Justus Company frozen-food address 1951–1954** was not found (city directories not online); marked partial.

---

## 8. Janos Justus in São Paulo — new documentary bridges

### 8.1 1946 Budapest survivor register (transcription; **index-only**)
**Source:** Hungarian Records, surname index page `https://hungarianrecords.com/name-index/jusztusz/` (viewed; screenshot `hr_jusztusz_page.png`), transcribing the printed **World Jewish Congress / Jewish Agency for Palestine, *Counted Remnant: Register of the Jewish Survivors in Budapest* (Budapest, 1946)** (also called *Budapesti túlélők névjegyzéke, 1946*; the printed book is held at OR-ZSE library / USHMM etc.; the original page was not viewed). Rows quoted exactly:

| Surname | Given name | Parents | Town | Year | Kind / note |
|---|---|---|---|---|---|
| Jusztusz | **János** | **Mother: Friedenthal Frida** | Budapest | **1920** | survivor list of 1946 (year of birth); **birthplace: Pécs; address in 1945: VII., Szövetség u. 45** |
| Jusztusz | **Jánosné** | Mother: Schwartz Helén | Budapest | 1920 | **born Weisz Lívia; birthplace: Eger; address in 1945: VII., Szövetség utca 45** |
| Jusztusz | **József** | **Mother: Friedenthal Frida** | Budapest | 1918 | **birthplace: Pécs; address in 1945: VII., Nagyatádi Szabó utca 32** |
| Jusztusz | Józsefné | Mother: Schwartz Ilona | Budapest | 1922 | born Fisch Erzsébet; birthplace: Nyíregyháza; same address |
| Jusztusz | Sándor | Mother: Guttmann Linka | Budapest | 1897 | birthplace: Hőgyész; address VII., Garay u. 21 |
| Jusztusz | Sándorné | Mother: Bechtl Fanni | Budapest | 1908 | born Broin Erzsébet; birthplace Kaposvár; same address |

**What it proves (index-level):** a **János Jusztusz, b. 1920, birthplace Pécs, mother Friedenthal Frida**, was alive in Budapest in 1945 at VII. Szövetség u. 45, with wife **Lívia (Lídia) née Weisz, b. 1920 in Eger** (mother Schwartz Helén). That is an exact match to Lajos & Friderika's son János (b. 1 Mar 1920 Pécs) and to the Brazilian Janos's wife Lídia (b. 17 May 1920 Eger, d. 2005). It also places József and his wife Erzsébet (née Fisch) in Budapest in 1945. This is the strongest new evidence linking the Brazilian Janos to Lajos and Friderika; because it is a transcription of a printed register, the original printed entry should still be checked at OR-ZSE/USHMM.

### 8.2 FamilySearch Brazil civil-registry index pages accessible logged out (index-only; images unavailable)
- **`https://www.familysearch.org/ark:/61903/1:1:6X8S-MTFX?lang=en`** — title "Jams Justos, 'Brasil, São Paulo, Registro Civil, 1925-2023'"; "Jams Justos [sic] Mentioned in the Record of **Eldy Alberto Cury** (Jams Justos's Son-in-law)", **Marriage, 6 Dec 1966, Consolação, São Paulo**; certificate 13154. Person details: **Jams Justos** (male), daughter **Julianne Justos**, wife **"Licia Justos"** (index spelling of Lidia); groom Eldy Alberto Cury (b. 1940), parents Alberto David Cury and Helena Manrus Cury. Screenshot `fs_brazil_janos_marriage_index_page.png`.
- **`https://www.familysearch.org/ark:/61903/1:1:WHTS-HSPZ?lang=en`** — "Janos Justus, 'Brasil, São Paulo, Registro Civil, 1925-2023'"; "Janos Justus Mentioned in the Record of **Adalberto Fischer** (Janos Justus's Son-in-law)", **Marriage, 23 May 1972, Perdizes, São Paulo**; certificate 23559. Person details: **Janos Justus**, daughter **Catarina Justus**, wife **Lidia Justus**; groom Adalberto Fischer (b. 1941), parents Isaac Fischer and Margarida Mazaltor Fischer. Screenshot `fs_brazil_janos_catarina_marriage_index_page.png`.
- Both say **"Image Unavailable"**; no parent names for Janos appear in these index rows (they are marriages of his daughters). **No Brazilian record naming Janos's parents was viewed.** (Searching FamilySearch logged-out for Janos/Lidia Justus death in São Paulo gave 0 results.)

### 8.3 Brazilian press and burial notices (public newspaper pages / news sites viewed)
- **Folha de S.Paulo, 2 Oct 2005, "Mortes"** — `https://www1.folha.uol.com.br/fsp/cotidian/ff0210200524.htm` (viewed, `folha_2005-10-02_mortes_LIDIA_JUSTUS.png`): **"Lidia Justus - Hoje, às 11h30, no Cemitério Israelita do Butantã, q. 114, sep. 50, set. I."**
- **Folha de S.Paulo, 12 Jun 2013, "Mortes"** — `https://www1.folha.uol.com.br/fsp/cotidiano/113630-mortes.shtml` (viewed, `folha_2013-06-12_mortes_JANOS_JUSTUS.png`): **"JANOS JUSTUS - Aos 93, viúvo de Lidia Justus. Deixa filhos, netos e bisnetos. Cemitério Israelita do Butantã."**
- **Folha de S.Paulo, 5 Oct 2013, "Matzeiva – Cemitério Israelita do Butantã"** — `https://www1.folha.uol.com.br/fsp/cotidiano/132425-mortes.shtml` (viewed, `folha_2013-10-05_mortes_JANO_JUSTUS_matzeiva.png`): **"JANO JUSTUS - Amanhã, às 12h, q. 114, sep. 51, set. I."** — same block as Lídia (q. 114), adjacent grave (sep. 51 next to 50), tombstone unveiling announced. (The 6 Oct 2013 follow-up page did not contain the name in the rendered text; 5 Oct is the operative notice.)
- **UOL, 11 Jun 2013** (found via search; prior): Jano died 10 June 2013 aged 92, buried Cemitério Israelita do Butantã; leaves Roberto, Julianne, Catarina. **Folha 18 Dec 2005** (`folha_2005-12-18_mortes_Elizabeth_Ludwig_Justus.png`): matzeiva for **"Elizabeth Justus"** (q. 180, sep. 16, set. B) and **"Ludwig Justus"** (q. 180, sep. 17, set. B) — likely the widow Erzsébet/Elisabet and another son of Sándor; unproved.
- **Assessment of Janos → Roberto Justus:** The combination (a) YV 16855450 (Janos Iustus of Harc, parents Lajos & Friderica, alive, postwar Brazil), (b) the 1946 Budapest survivor register (János Jusztusz b. 1920 Pécs, mother Friedenthal Frida, with wife Lívia née Weisz b. 1920 Eger), (c) FamilySearch São Paulo marriage index entries showing Janos + Lidia with daughters Julianne and Catarina, (d) Folha burial notices for Janos & Lidia in Butantã, and (e) Roberto Justus's public biography naming parents Janos & Lidia and his father's Hungarian origin is now **probable-to-strong**. The missing piece is a single Brazilian or Hungarian record that names Janos's parents directly (the São Paulo civil death record or an immigration card). Not absolute proof yet.

---

## 9. Ferenc's death (2003, Budapest) and József's death/burial (1976, Haifa)

### 9.1 József Jusztusz — **proved** (Hevra Kadisha burial index + press notice)
- **Gravez (national Israeli burial search, Hevra Kadisha Haifa)** — search `https://gravez.me/en/search?firstName=יוסף&lastName=יוסטוס` → 1 result; detail **`https://gravez.me/en/deceased/779BA885-F666-4E3C-8D8C-7E529524544F`** (viewed; screenshots `gravez_yosef_yustus_detail.png`, `gravez_search_yosef_yustus_result.png`): **"יוסף יוסטוס — Son of לייב (Leib) — Date of death: א׳ אב ה׳ תשל״ו | 28 Jul 1976 — Haifa - Sde Yehoshua (K.Samir) — Block ללא גוש, Plot ו, Row 30, Spot 62 — Hevra Kadisha Haifa."** This is an index of the Haifa Chevra Kadisha burial register: Yosef son of Leib (= Lajos), died 28 July 1976, buried Sde Yehoshua (Kfar Samir). It confirms the FamilySearch death date and identifies the father as Leib/Lajos.
- **Uj Kelet (Tel Aviv), 29 July 1976, p. 192** — `https://adt.arcanum.com/en/view/UjKelet_1976_07/?pg=192` (page requires subscription; **snippet** via search engine, screenshot `arcanum_ujkelet_1977_07_pg96.png` is the 1977 page): death notice opening **"Mély fájdalommal tudatjuk, hogy szeretett drágánk …"** with names **"Jusztusz József Jóska", "ERZSI FIA AVI GYURI FERI JANCSI", "Haifa Kármel Jecov"**, locations **"Budapest Haifa Amerika Budapest Brazília"**. The notice thus names the mourners in **Budapest, America and Brazil** (matching Ferenc, George and János) and his widow Erzsi (Erzsébet) and sons Avi, Gyuri, Feri, Jancsi. The OCR search-index list is garbled ("ERZSI FIA…" probably "Erzsi, fiai…"); only the indexed terms were read, not the page image. Status: snippet/index, consistent.
- **Uj Kelet 13 July 1977, p. 96** — `https://adt.arcanum.com/en/view/UjKelet_1977_07/?pg=96`: search-index "People" includes **JUSTUS JÓZSEF JOSZKE** (with Weisz Gyula etc.) and locations "Kármel parti temetőben", "kfár számiri temetőben Haifán" — probably a first-anniversary memorial notice; not read beyond the index terms.

### 9.2 Ferenc Jusztusz — death 21 Nov 2003 Budapest **not verified**
- **Kozma Street Jewish Cemetery database** (`https://database.budapestjewishcemetery.com/`, free search; screenshot `budapestjewishcemetery_search_justus.png`): searches **"Justus" (26 results), "Jusztusz" (15), "Jusztus" (19)** — **no Ferenc** and no 2003 burial. (It did return Miksa d. 1976, see §5.1.)
- **Find a Grave** search Ferenc Justus died 2003 → no matches. **VKSZ Zrt. grave search** (`https://sirhely.vkszrt.hu/kereso`) did not return results for Justus/Jusztus/Jusztusz (and covers other cemeteries). **WA/BTI** Budapest cemeteries' central lookup is a magyarorszag.hu form/phone service, not used.
- Conclusion: Ferenc's 21 Nov 2003 death in Budapest remains **tree-only**; he may be buried/cremated at a non-Jewish Budapest cemetery (Farkasrét, Újköztemető) or his grave may postdate the Kozma database coverage. **Open.**

---

## 10. Other 1947–49 Justus arrivals and DP/emigration records

- **No manifest images** for Max, Stephan, Paul/Belle, Joseph, Elisabeth/Jakob, or the 1947 George & Annemarie family were accessible (same FamilySearch login wall; Ancestry not logged in; Ellis Island site error). **Not linked** to Lajos's family.
- **Arolsen index candidates** that might correspond to some of these arrivals (index only, **unproved**): "Justus Istvan b. 1898" in a 1945 survivor list (3.1.1.3/ 78775854) and "Justus Stefan b. 1898" in Buchenwald survivor lists (1.1.5.1/ 5356108, 5358990) — could be the "Stephan Justus" arriving 1948; "JUSTUS JOSEF b. 1923 Budapest" post-war relief/emigration file (3.2.2.1/ 81408865) — could be "Joseph Justus" 1949; the Pécs "Georges 1895 / Janos 1892 / Lidia 1892 Eger" emigration records (3.1.3.1/ 80199294–96) and Anna Justus b. 1908 Arad (80199293).
- **No record names Lajos, Friderika, Hőgyész or Harc for any of these people.** Keep as unlinked; in particular do not merge "Georges Justus" 1948 with George Robert without the manifest.
- **1947/48 DP emigration files for George, Madeleine, Marta, Janos, Ferenc, József:** Arolsen search itself was unavailable (§4.5); the HungarianRecords Arolsen index has no entries for them (except possibly not indexed). No Arolsen/DP record was read. **Open/blocked.**

---

## 11. Lead-by-lead status summary

| # | Lead | Status | Key new result |
|---|---|---|---|
| 1 | 1889 birth registers | **blocked** (MNL Cloudflare Turnstile; FamilySearch/JewishGen login) | register identified: MNL X 5416/A3535/370-4, film 4651; conflict 20 vs 12 Sep, 3 vs 1 May unresolved |
| 2 | Móricz & Nina, parents, dates | **compiled/index** (OFB pages viewed) | parents: Jakob Justitz & Rosi Bien; Abraham Guthmann & Pepi Weiß; b/m/d; 11 children; primary images not read |
| 3 | Verona Goitein | **probable-high** (OFB + CDEC + cemetery index); register images not read | Kecskemét Jewish cemetery plot 11/978 "Friedenthal Rafaelné Goitein Verona 1845–1920"; OFB parents Hermann Goitein & Sarolta Teller; CDEC: 13 children, Ermanno & Gabor Bano; Rafael's father corrected to Saul |
| 4 | Holocaust-era local records | **partly proved / partly blocked** | original PoTs viewed (Lajos, Friderica; Viktor/Elisabet); Harc book p.259 lists Jusztusz Lajos & Lajosné; HDKE negative for Harc couple; DEGOB no protocol; Arolsen site down; Harc 1944 lists still microfilm-only |
| 5 | Hőgyész Jusztusz households; Károly Friedenthal | **compiled links** (OFB) / Károly **not linked** | Miksa = Lajos's brother; Hermann = Móricz's brother; Sándor not a brother (mother Guttmann Linka); Károly's parents Ignác Friedenthal & Gizella Blau of Kereki, not Rafael's son Ignác |
| 6 | Ferenc's 1940 entry 1644 note & signature | **new reading** (image) | witness signature "Jusztus János p.k."; marginal note = Budapest I court case 96/1950 (begun 7 Mar 1950; decision 8 May 1957, Török Sándor), probably divorce |
| 7 | America: manifest, naturalization, SS-5, death record, addresses | **death certificate found (image); naturalization index found; manifest still blocked** | WA death cert DE_1995025934: parents Louiz Jusztusz & Frederika Friedenthal, informant Madeleine, cremation 1 Sep 1995 Bonney-Watson; naturalization index 15 Feb 1954 Seattle cert 7165452; manifest login wall; SS-5 not viewed; addresses partly |
| 8 | Janos in São Paulo / Roberto link | **probable-strong, not absolute**; FamilySearch images blocked | 1946 survivor register: János Jusztusz (mother Friedenthal Frida, b.1920 Pécs) + wife Lívia Weisz (b.1920 Eger) at VII. Szövetség u. 45; FS São Paulo marriage indices of daughters Julianne (1966) & Catarina (1972); Folha burial notices Butantã q.114 sep.50/51 |
| 9 | Ferenc 2003 Budapest; József 1976 Haifa | **József proved; Ferenc open** | Gravez/Hevra Kadisha Haifa: Yosef son of Leib, d. 28 Jul 1976, Sde Yehoshua plot ו/30/62; Uj Kelet death notice snippet names mourners in Budapest, America, Brazil; Ferenc absent from Kozma cemetery database & Find a Grave |
| 10 | Other 1947–49 arrivals / DP records | **open/unlinked; Arolsen blocked** | Arolsen index candidates (Stefan/Istvan 1898, Josef 1923, Georges 1895 Pécs etc.) but no connection; "Georges" 1948 identity ambiguous |

---

## 12. Files written

**Reports**
- `research/justus/browse_dec25.md` (this file)
- `research/justus/browse_dec25_findings.json`

**Captures (`research/justus/evidence_browse/`) — main items**
- **1940 marriage 1644:** `1940_marriage_e1644_1950note_zoom.jpg`, `_1950note_region.jpg`, `_entry1644_signatures.jpg`, `1940_e1644_note_line1_zoom4x.jpg`, `_line2_zoom4x.jpg`, `_line2b_zoom4x.jpg`, `_line3_zoom4x.jpg`, `_lines34_zoom4x.jpg`, `_note_firstword_zoom6x.jpg`, `_note_lastline_zoom6x.jpg`, `1940_e1644_witness1_JusztusJanos_zoom.jpg`.
- **1913 Rafael death entry correction:** `1913_death_Rafael_parents_Saul_Friedenthal_Roza_Mandel_zoom.jpg`.
- **Yad Vashem original PoTs:** `yad_PoT_arch_16031914_325_4452_117.jpg` (+preview) Lajos; `_118.jpg` Friderica; `_116.jpg` Viktor; page screenshots `yad_1235279.png`, `yad_16855450.png`, `yad_10264669.png`.
- **WA death certificate:** `WA_death_certificate_George_R_Justus_1995_DE_1995025934.pdf`, `WA_death_certificate_George_R_Justus_1995_p1.png`, `wa_death_record_george_r_justus_detail.png`, `wa_death_index_madeleine_justus_detail.png`, `wa_digitalarchives_death_george_justus.png`, `wa_digitalarchives_death_george_justus_results.png`.
- **FamilySearch index pages:** `fs_wa_nat_george_index_page.png` (naturalization 1954), `fs_brazil_janos_marriage_index_page.png` (Julianne 1966), `fs_brazil_janos_catarina_marriage_index_page.png` (Catarina 1972), `fs_search_jusztusz.png`.
- **OFB Hőgyész:** `ofb_I39988.png`, `ofb_I28582.png`, `ofb_I28583.png`, `ofb_I28584.png`, `ofb_I28585.png`, `ofb_I28149.png`, `ofb_I28150.png`, `ofb_I26778.png`, `ofb_I26780.png`, `ofb_I29711.png`, `ofb_I39471.png`.
- **Gravez:** `gravez_yosef_yustus_detail.png`, `gravez_search_yosef_yustus_result.png`, `gravez_home.png`.
- **CDEC:** `cdec_raphael_friedenthal.png` (`cdec_friedenthal_raphael.png`), `cdec_friedenthal_ermanno.png`, `cdec_bano_gabor.png`.
- **Find a Grave:** `findagrave_165661388.png`, `findagrave_165661389.png`.
- **Harc book (Hungaricana):** `hungaricana_TOLM_Lf_07_pg259.png`.
- **HungarianRecords index:** `hr_jusztusz_page.png`, `hr_jusztusz.txt`, `hr_justus.txt`, `hr_friedenthal.txt`, `hr_goitein.txt`, and clean UTF-8 excerpts `hungarianrecords_excerpts_utf8.txt`.
- **Brazil press:** `folha_2005-10-02_mortes_LIDIA_JUSTUS.png`, `folha_2005-12-18_mortes_Elizabeth_Ludwig_Justus.png`, `folha_2013-06-12_mortes_JANOS_JUSTUS.png`, `folha_2013-10-05_mortes_JANO_JUSTUS_matzeiva.png`.
- **Cemetery/HDKE/etc.:** `budapestjewishcemetery_search_justus.png`, `arolsen_home.png`, `arolsen_search_justus.png`, `ellisisland_arrival_search.png`, `ellisisland_search_magdalena_justus.png`, `ancestry_home.png`, `arcanum_ujkelet_1977_07_pg96.png`, `vksz_sirhely_home.png`.
