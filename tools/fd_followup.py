# -*- coding: utf-8 -*-
"""25 December 2026 follow-up integration: Hancock–Ahnfeldt, Lipscombe–Burgess and Morton–Goldstein.

Imported by fd_build.py after fd_extra.py.  Adds sources X39–X88, updates the people
already in the archive, and adds the newly documented parents, siblings, places,
events and artifacts from:

  research/hancock2/followup_dec25.md / followup_findings.json
  research/hancock2/lipscombe_followup.md / lipscombe_followup_findings.json
  research/morton/followup_dec25.md / followup_findings.json
"""
from fd_core import people, sources, source_ids, add_person
from fd_people import add_spouse
from fd_places_events import places, events
from fd_artifacts import artifacts

# ---------------------------------------------------------------------------
# 1. New sources X39–X88 (50 sources)
# ---------------------------------------------------------------------------
followup_sources = [
    # --- Hancock / Ahnfeldt (X39–X55) ---
    {'id': 'X39', 'shortTitle': 'Montana death certificate — John A. Hancock, 1909',
     'title': 'Certificate of Death — John A. Hancock, Helena, Lewis and Clark County, Montana, 16 January 1909',
     'publisher': 'Montana Bureau of Vital Statistics / Ancestry, Montana, U.S., State Deaths, 1907–2024 (collection 5437, record 734577, image 47791_1220706333_0139-00124)',
     'date': '1909-01-16',
     'url': 'https://www.ancestry.com/search/collections/5437/records/734577',
     'type': 'civil record', 'reliability': 'primary; public record preview inspected (full image paywalled)',
     'accessed': '2026-12-25',
     'quote': 'John A. Hancock; male; white; age 47 years; married; birthplace “Boston Mass.”; usual residence “533 So. Rodney”; occupation “Miner”; how long resident of Montana “about 30 years”; father “Do not know”; mother “Do not know”; informant “Clara Hancock, 533 S. Rodney”; date of death Jan. 16, 1909; cause “Traumatic fracture of skull”; place of burial “Forest Vale”; date of burial Jan. 18, 1909; filed Jan. 18, 1909; File No. 120; Registered No. 16.'},
    {'id': 'X40', 'shortTitle': 'Forestvale Cemetery burial index — John A. Hancock',
     'title': 'Forestvale Cemetery Burial Index, H — Lewis & Clark County Genealogical Society transcription, RootsWeb',
     'publisher': 'Lewis & Clark County Genealogical Society / RootsWeb', 'date': 'index (1890–2009); accessed 2026-12-25',
     'url': 'https://sites.rootsweb.com/~mtlcgs/Forestvale/forestvale-h.html',
     'type': 'cemetery index transcription', 'reliability': 'transcription of cemetery index; web page viewed',
     'accessed': '2026-12-25',
     'quote': 'HANCOCH  JOHN  A.  MASSACHUTEES  HELENA  01/16/1909  MURDERED  47  HERRMANN & CO.  MRS. JOHN HANCOCK  64  LAKESIDE.'},
    {'id': 'X41', 'shortTitle': 'Find a Grave — John A. Hancock, Forestvale Cemetery',
     'title': 'Find a Grave Memorial 105657082 — John A. Hancock (1858–1909), Forestvale Cemetery, Helena, Montana',
     'publisher': 'Find a Grave', 'date': 'accessed 2026-12-25',
     'url': 'https://www.findagrave.com/memorial/105657082/john-a-hancock',
     'type': 'cemetery memorial', 'reliability': 'user-contributed memorial with period photographs, headstone photograph and newspaper clippings; derivative family attribution',
     'accessed': '2026-12-25',
     'quote': 'John A. Hancock; BIRTH 1858, Nova Scotia, Canada; DEATH 16 Jan 1909 (aged 50–51), Helena, Lewis and Clark County, Montana, USA; BURIAL Forestvale Cemetery; PLOT LAKESIDE 64; “According to cemetery records, he was murdered.” Family members listed: parents Thomas Tyley Hancock 1799–1869 and Maria Catherine Salsman; siblings Sidney Hancock 1838–1922, Sarah Jane Hancock Hinkley 1847–1920, Martha Emily “Mattie” Hancock Thompson 1848–1948, Charles Albert Hancock 1850–1930. Headstone photograph reads “HANCOCK / JOHN A. / DEC. 14, 1860 / JAN. 16, 1909.”'},
    {'id': 'X42', 'shortTitle': 'Butte Miner, 17 Jan 1909 — Kings County scrapbook clipping',
     'title': '“Kings County Man Murdered in Helena, Montana. John Hancock Lured to His Death by a Note Ostensibly From a Sick Friend” — Butte Miner of 17 January 1909, reprinted in an undated Kings County, Nova Scotia scrapbook clipping',
     'publisher': 'Butte Miner (reprinted in a Nova Scotia scrapbook; hosted on Find a Grave memorial 105657082, photo 3)',
     'date': '1909-01-17',
     'url': '',
     'type': 'period newspaper text / scrapbook clipping', 'reliability': 'period newspaper text; clipping image inspected',
     'accessed': '2026-12-25',
     'quote': '“The following account of the murder of John Hancock is from the ‘Butte Miner’ of Jan 17th. Mr. Hancock is a brother of Thomas Hancock, Greenwich and Charles Hancock of White Rock. He left home about 30 years ago and found his way to Montana and engaged in mining. He was home about 22 years ago and his relatives here have had no word from him for eighteen years. He was 51 years of age.” … “Helena, Jan 16 — Responding to a message purporting to be from George Sutherland, secretary of the Mount Helena Miners’ Union, an old friend, requesting him to come immediately to St. John’s Hospital … John Hancock, a miner, who has lived here for the past 20 years, left his residence at South Rodney street about 10.30 o’clock last night, and was found this morning at 5:00 o’clock lying on the sidewalk 10 feet from the front door of the hospital in a dying condition. His head was smashed with some blunt instrument. He died this evening without regaining consciousness. It was found today the message was a decoy to lure Hancock to his death.”'},
    {'id': 'X43', 'shortTitle': 'Anaconda Standard clipping on the Hancock murder (caption date 28 Jan 1909)',
     'title': 'The Anaconda Standard clipping on the murder of John A. Hancock, including the 16 January 1909 Helena dispatch',
     'publisher': 'The Anaconda Standard (scrapbook clipping; hosted on Find a Grave memorial 105657082, photo 4)',
     'date': 'caption date 1909-01-28',
     'url': '',
     'type': 'period newspaper text / scrapbook clipping', 'reliability': 'period newspaper text; clipping image inspected; contributor-supplied date',
     'accessed': '2026-12-25',
     'quote': '“The back of his head had been crushed in by some blunt instrument.” … “Hancock was president of the Mount Helena Miners’ Union in 1905 … His most intimate friends declare he never had a bitter enemy … Hancock has worked about Helena off and on for the last 25 years. Last summer he was one of the leasers at the Whitlatch mine and struck a very rich pocket of ore. Recently he has been working near York, but since Christmas has been in Helena with his wife and his nine year old boy. He has lived in Montana 32 years, and was married in Butte, June 8th, 1898. His life was insured for $3,000 in favor of his wife in the Modern Brotherhood of America.”'},
    {'id': 'X44', 'shortTitle': 'The Tacoma Times, 16 Jan 1909 — “Phone Calls Man to Death”',
     'title': 'The Tacoma Times (Tacoma, Wash.), 16 January 1909, page 1 — “Phone Calls Man to Death”',
     'publisher': 'The Tacoma Times / Library of Congress, Chronicling America',
     'date': '1909-01-16',
     'url': 'https://www.loc.gov/resource/sn88085187/1909-01-16/ed-1/?sp=1&st=text',
     'type': 'newspaper', 'reliability': 'primary newspaper OCR read',
     'accessed': '2026-12-25',
     'quote': '“HELENA, Mont., Jan. 16. — The Helena police are today working on a mysterious case … Early this morning John Hancock, well known mining man and former president of the miners’ union, was found lying unconscious in the front yard of the St. John’s Catholic hospital. Last night he received a note purporting to be from the secretary of the miners’ union, stating that he was in the hospital and desired very much to see Hancock. He responded and his body was found lying in a snowdrift at 6 o’clock this morning within a few feet of the hospital doors. He was still living and was taken into the hospital, but lived only a few hours.”'},
    {'id': 'X45', 'shortTitle': '1900 U.S. Census index — John A. Hancock household, Lewis and Clark, Montana',
     'title': '1900 United States Federal Census index — John A. Hancock household, Lewis and Clark County, Montana',
     'publisher': 'Ancestry, 1900 U.S. Census (collection 7602, record 44782703, image 4120363_00104; son Sydney A. record 44782705)',
     'date': '1900',
     'url': 'https://www.ancestry.com/search/collections/7602/records/44782703',
     'type': 'census index', 'reliability': 'census index row; sheet preview too small to read at full resolution',
     'accessed': '2026-12-25',
     'quote': '“John A. Hancock,” spouse/family “Clara C,” Lewis and Clark, Montana, birth 1862 (December 1862 per the captured household); birthplace Massachusetts; son “Sydney A.” (record 44782705), born May 1899, Montana.'},
    {'id': 'X46', 'shortTitle': '1871 Census of Canada index — John Hancock, Kings County, Nova Scotia',
     'title': '1871 Census of Canada index — John Hancock, Kings County, Nova Scotia',
     'publisher': 'Ancestry, 1871 Census of Canada (collection 1578, record 489458, image 4396322_00255)',
     'date': '1871',
     'url': 'https://www.ancestry.com/search/collections/1578/records/489458',
     'type': 'census index', 'reliability': 'census index row; sheet preview illegible; household placement derived from FamilySearch tree',
     'accessed': '2026-12-25',
     'quote': '“John Hancock … Kings, Nova Scotia … 1859” — record 489458, image 4396322_00255. (FamilySearch Tree states John lived in Wolfville, Kings, Nova Scotia in 1871 in the household of Charles A. Hancock.)'},
    {'id': 'X47', 'shortTitle': 'Silver Bow County, Montana marriage — John A. Hancock and Clara Ahnfeldt, 8 June 1898',
     'title': 'Montana, U.S., County Marriages, 1865–1987 — Marriage License and Certificate: John A. Hancock and Clara Ahnfeldt, Butte, Silver Bow County, 8 June 1898',
     'publisher': 'Silver Bow County / Ancestry (collection 61578, record 90310964, image 48279_555242-00219; indexed also under Carl Ahnfeldt, record 135310964)',
     'date': '1898-06-08',
     'url': 'https://www.ancestry.com/search/collections/61578/records/90310964',
     'type': 'civil record', 'reliability': 'primary marriage license and certificate; public preview inspected',
     'accessed': '2026-12-25',
     'quote': '“This certifies … John A. Hancock and Clara Ahnfeldt were joined in marriage by me on the Eighth day of June A.D. 1898 at Butte in the said County and State [of Montana] …” License: Clara Ahnfeldt, age 22, birthplace Sweden; father “… Ahnfeldt,” mother “… whose maiden name was Anna Anderson” (partly legible). The same image is indexed under “Carl Ahnfeldt” (record 135310964).'},
    {'id': 'X48', 'shortTitle': 'Lewis and Clark County, Montana marriage — H. C. Steinbock and Clara Belle Hancock, 17 Aug 1909',
     'title': 'Montana, U.S., County Marriages, 1865–1987 — Marriage License and Certificate: H. C. Steinbock and Clara Belle Hancock, Helena, Lewis and Clark County, 17 August 1909',
     'publisher': 'Lewis and Clark County / Ancestry (collection 61578, record 90580530, image 48279_555436-00102; indexed also under Carl Ahnfeldt, record 135580530)',
     'date': '1909-08-17',
     'url': 'https://www.ancestry.com/search/collections/61578/records/90580530',
     'type': 'civil record', 'reliability': 'primary marriage license and certificate; public preview inspected',
     'accessed': '2026-12-25',
     'quote': 'Groom: H. C. Steinbock, residence New York City, N.Y., age 28, not previously married, born Woodbury, New Jersey, son of F. (Ford) Steinbock and Margaret Kutz. Bride: Clara Belle Hancock, residence Helena, Montana, age 33, widow, born Sweden, daughter of Carl Ahnfeldt and Anna Anderson. “I … united H. C. Steinbock and Clara Belle Hancock on the 17th day of August 1909 at Helena”; officiant Charles E. Miller; filed for record 18 September 1909.'},
    {'id': 'X49', 'shortTitle': 'Whatcom County marriage — Harry C. Steinbock and Clara B. Steinbock, 17 June 1918',
     'title': 'Washington State Board of Health, Certificate of Marriage — Harry C. Steinbock and Mrs Clara B. Steinbock, Bellingham, Whatcom County, 17 June 1918',
     'publisher': 'Washington State Board of Health / Ancestry, Washington, U.S., Marriage Records, 1854–2013 (collection 2378, record 6456764, image 45654_B283975-01619; License No. 3894)',
     'date': '1918-06-17',
     'url': 'https://www.ancestry.com/search/collections/2378/records/6456764',
     'type': 'civil record', 'reliability': 'primary marriage certificate; public preview inspected',
     'accessed': '2026-12-25',
     'quote': 'Harry C. Steinbock, residence Seattle, age 39, second marriage, born N.J., father Ford Steinbock (b. N.J.), mother Marguerite Kutz (b. N.J.); Mrs Clara B. Steinbock, residence Seattle, third marriage, born Sweden, father Carl Ahnfeldt (b. Sweden), mother Anna Anderson (b. Sweden). “Maiden Name of the Bride, if she was previously Married”: “Clara Belle Hancock.” Married 17 June 1918 in Bellingham, Whatcom County, Washington; License No. 3894.'},
    {'id': 'X50', 'shortTitle': '1910 U.S. Census index — Harry and Clara Steinbock, Spokane, Washington',
     'title': '1910 United States Federal Census index — Harry (Steinbach) and Clara B. Steinbock household, Spokane, Washington',
     'publisher': 'Ancestry, 1910 U.S. Census (collection 7884, record 30057172, image 4454887_00798)',
     'date': '1910',
     'url': 'https://www.ancestry.com/search/collections/7884/records/30057172',
     'type': 'census index', 'reliability': 'census index row and small preview inspected; occupation not legible',
     'accessed': '2026-12-25',
     'quote': '“Harry Steinbach,” spouse “Clara B,” Spokane, Washington, birth year 1881. Household line shows Harry (c. 29, married about one year) and Clara B. (wife, 34, born Sweden, both parents Sweden); occupation in a piano-related trade (not clearly legible). Sidney was not in this household.'},
    {'id': 'X51', 'shortTitle': '1920 U.S. Census index — Harry C. and Clara B. Steinbock with Sidney Hancock, King County, Washington',
     'title': '1920 United States Federal Census index — Harry C. Steinbock, Clara B. Steinbock and Sidney Hancock, King County, Washington',
     'publisher': 'Ancestry, 1920 U.S. Census (collection 6061, records 13593315 and 13593317, image 4390968_00620)',
     'date': '1920',
     'url': 'https://www.ancestry.com/search/collections/6061/records/13593315',
     'type': 'census index', 'reliability': 'census index rows; relationship column not legible on preview',
     'accessed': '2026-12-25',
     'quote': '“Harry C Steinbock,” spouse “Clara B,” King, Washington, abt 1881 (record 13593315); “Sidney Hancock,” King, Washington, abt 1900 (record 13593317); both on the same image 4390968_00620, consistent with one household.'},
    {'id': 'X52', 'shortTitle': 'Sweden emigration index — Clara Elise Ahnfeldt',
     'title': 'Sweden, Emigrants Registered in Church Books, 1783–1991 — Clara Elise Ahnfeldt',
     'publisher': 'Ancestry (collection 61085, record 600034)',
     'date': 'accessed 2026-12-25',
     'url': 'https://www.ancestry.com/search/collections/61085/records/600034',
     'type': 'emigration index', 'reliability': 'index row; birth date, parish and departure date veiled on public page',
     'accessed': '2026-12-25',
     'quote': '“Clara Elise Ahnfeldt,” source county Kristianstad (Skåne), destination Amerika (USA). The only Ahnfeldt entry in the collection for Amerika from Kristianstad; no Carl or Anna Ahnfeldt appears in the collection.'},
    {'id': 'X53', 'shortTitle': 'Riksarkivet DDSS birth register — Clara Elise, Riseberga, 17 Feb 1876',
     'title': 'Riksarkivet / DDSS Födelse- och dopregister — Clara Elise, Riseberga parish, 17 February 1876 (Postid 1576461; DDSS_FoddID 886751; SE/LLA/13313, C I:9)',
     'publisher': 'Riksarkivet, Swedish National Archives (CC0 open data, https://filer.riksarkivet.se/registerdata/DDS/Fodda/Fodelse_csv.zip)',
     'date': '1876-02-17',
     'url': 'https://filer.riksarkivet.se/registerdata/DDS/Fodda/Fodelse_csv.zip',
     'type': 'church-book register data', 'reliability': 'primary church-book register index, CC0 open data; record inspected',
     'accessed': '2026-12-25',
     'quote': 'Postid 1576461; Församling Riseberga; Län Kristianstads län; Datum 1876-02-17; Förnamn “Clara Elise” (normalised “Klara Elisabet”); female; Äktenskaplig_bord “utom äktenskapet” (born out of wedlock); father fields blank/NULL; Mor_förnamn “Anna”; Mor_efternamn “Andersson”; Mor_födelseår_ålder 40; Mor_yrke “jungfru” (maid); Mor_ort “Barkåkra S-n”; note “Avis till Past. Emb-tet i Barkåkra afgången den 23/2 1876”; page 297; SE/LLA/13313, C I:9; image 00135609_00001; DDSS_FoddID 886751.'},
    {'id': 'X54', 'shortTitle': 'Find a Grave — Thomas Tyley Hancock (1799–1869) and his children',
     'title': 'Find a Grave Memorial 155784032 — Thomas Tyley Hancock (1799–1869), with biography and children links; sibling memorials 155815699 (Charles Albert), 155813379 (Sidney), 116161266 (Sarah Jane), 158093274 (Martha Emily)',
     'publisher': 'Find a Grave', 'date': 'accessed 2026-12-25',
     'url': 'https://www.findagrave.com/memorial/155784032/thomas_tyley-hancock',
     'type': 'cemetery memorial', 'reliability': 'user-contributed memorials with family biography; derivative',
     'accessed': '2026-12-25',
     'quote': 'Thomas Tyley Hancock, born 21 September 1799, Somerset, England, died 21 May 1869, Wolfville, Kings County, Nova Scotia; sea captain, ship owner and Justice of the Peace; married Maria Catherine Salsman (1818–1894) on 28 October 1837 at St. Paul’s Church, Halifax. Children included Sidney, Robert Edwin, Charles Albert (25 Jul 1850 – 26 Feb 1930, buried Black River Cemetery, Kings County), Thomas Tyley Jr. (b. c. 1854, d. 11 Oct 1931), John, Anna Maria, Sarah Jane (5 Feb 1847 – 18 Apr 1920, Oak Park, Illinois), and Martha Emily “Mattie” (4 Jan 1848 – 23 Sep 1948, Evanston, Illinois; m. Robert S. Thompson 1870).'},
    {'id': 'X55', 'shortTitle': 'FamilySearch Tree — John A. Hancock (LWSZ-B7W)',
     'title': 'FamilySearch Tree ancestor page — John A. Hancock, 1858–1909 (LWSZ-B7W); Sidney Tyley Thomas Hancock (G7BD-RF5)',
     'publisher': 'FamilySearch', 'date': 'accessed 2026-12-25',
     'url': 'https://ancestors.familysearch.org/en/LWSZ-B7W/john-a.-hancock-1858-1909',
     'type': 'collaborative family tree', 'reliability': 'user-contributed tree listing source names; derivative',
     'accessed': '2026-12-25',
     'quote': '“John A. Hancock, 4 December 1858–15 January 1909. When John A. Hancock was born on 4 December 1858, in Nova Scotia, Canada, his father, Thomas Tyley Hancock, was 59 and his mother, Maria Catherine Salsman, was 40. He married Clara Ahnfeldt on 8 June 1898, in Butte, Silver Bow, Montana, United States. He lived in Wolfville, Kings, Nova Scotia, Canada in 1871. He died on 15 January 1909, in Helena, Lewis and Clark, Montana … and was buried in Forest Vale Cemetery.”'},

    # --- Lipscombe / Burgess (X56–X74) ---
    {'id': 'X56', 'shortTitle': 'FreeBMD birth index — Violet May Lipscombe, Dec quarter 1898',
     'title': 'England & Wales Civil Registration Birth Index — Births December quarter 1898: LIPSCOMBE, Violet May, Mile End, 1C, 506',
     'publisher': 'FreeBMD / General Register Office index', 'date': '1898',
     'url': 'https://www.freebmd.org.uk/cgi/search.pl',
     'type': 'civil registration index', 'reliability': 'index transcription via FreeBMD search',
     'accessed': '2026-12-25',
     'quote': 'Births Dec 1898 — LIPSCOMBE, Violet May, Mile End, 1C, 506. Search Births, Lipscombe, Violet, September quarter 1898 only: no matches.'},
    {'id': 'X57', 'shortTitle': 'FreeBMD/GRO birth index scan — Charles Lipscomb, Dec quarter 1869',
     'title': 'England & Wales Civil Registration Birth Index — Births December quarter 1869: LIPSCOMB, Charles, Holborn, 1B, 733 (GRO index page 280 scan)',
     'publisher': 'FreeBMD / General Register Office index', 'date': '1869',
     'url': 'https://www.freebmd.org.uk/cgi/information.pl?scan=1&r=45995940:5113',
     'type': 'civil registration index', 'reliability': 'GRO index page scan inspected; no middle name in index',
     'accessed': '2026-12-25',
     'quote': 'Births Dec 1869 — LIPSCOMB, Charles, Holborn, 1B, 733. Scan page 280 (ANC-01/1869B4-L-0280.jpg) shows “LIPSCOMB, Charles … Holborn 1b 733.”'},
    {'id': 'X58', 'shortTitle': 'FreeBMD birth index — Florence Maud (1891) and Winifred Geraldine (1895) Lipscombe',
     'title': 'England & Wales Civil Registration Birth Index — Florence Maud Lipscombe (September quarter 1891, Poplar, 1C, 565) and Winifred Geraldine Lipscombe (December quarter 1895, Mile End, 1C, 457)',
     'publisher': 'FreeBMD / General Register Office index', 'date': '1891; 1895',
     'url': 'https://www.freebmd.org.uk/cgi/search.pl',
     'type': 'civil registration index', 'reliability': 'index transcription via FreeBMD search',
     'accessed': '2026-12-25',
     'quote': 'Births Sep 1891 — LIPSCOMBE, Florence Maud, Poplar, 1C, 565. Births Dec 1895 — LIPSCOMBE, Winifred Geraldine, Mile End, 1C, 457. (Percy Lipscombe, Jun 1898, Mile End, 1C, 503, and Violet Edith M. Lipscombe, Dec 1897, W. Ham, 4A, 363, excluded from this family.)'},
    {'id': 'X59', 'shortTitle': 'FreeBMD birth index — Sarah Ann S Burgess, Sep quarter 1870',
     'title': 'England & Wales Civil Registration Birth Index — Births September quarter 1870: BURGESS, Sarah Ann S, Clifton, 6A, 103',
     'publisher': 'FreeBMD / General Register Office index', 'date': '1870',
     'url': 'https://www.freebmd.org.uk/cgi/search.pl',
     'type': 'civil registration index', 'reliability': 'index transcription via FreeBMD search',
     'accessed': '2026-12-25',
     'quote': 'Births Sep 1870 — BURGESS, Sarah Ann S, Clifton, 6A, 103.'},
    {'id': 'X60', 'shortTitle': 'FreeBMD/GRO marriage index scan — Charles Bromes Lipscoomb and Sarah Ann Burgess, Sep 1890',
     'title': 'England & Wales Civil Registration Marriage Index — Marriages September quarter 1890: LIPSCOOMB, Charles Bromes, Bethnal Green, 1C, 569; BURGESS, Sarah Ann, Bethnal Green, 1C, 569 (GRO index page 170 scan)',
     'publisher': 'FreeBMD / General Register Office index', 'date': '1890',
     'url': 'https://www.freebmd.org.uk/cgi/information.pl?scan=1&r=84810317:6779',
     'type': 'civil registration index', 'reliability': 'GRO index page scan inspected; surname mistranscribed Lipscoomb',
     'accessed': '2026-12-25',
     'quote': 'Marriages Sep 1890 — LIPSCOOMB, Charles Bromes, Bethnal Green, 1C, 569; BURGESS, Sarah Ann, Bethnal Green, 1C, 569; page also lists Cordery Elizabeth Diana, Eastaugh Henry, Kaiser Dionysius Theodor, Pike Jane. A separate LIPSCOMB, Charles, Holborn, 1B, 1175 is not this marriage.'},
    {'id': 'X61', 'shortTitle': 'London parish marriage index — Charles Bromes Lipscomb and Sarah Ann Burgess, 28 Sep 1890',
     'title': 'London, England, Church of England Marriages and Banns, 1754–1941 — Charles Bromes Lipscomb and Sarah Ann Burgess, Saint Thomas, Bethnal Green (Baroness Road), 28 September 1890',
     'publisher': 'Ancestry (collection 1623, records 2655637 and 5304041, image 31280_196234-00251)',
     'date': '1890-09-28',
     'url': 'https://www.ancestry.com/search/collections/1623/records/2655637',
     'type': 'parish register index', 'reliability': 'parish register index; image paywalled',
     'accessed': '2026-12-25',
     'quote': 'Charles Bromes Lipscomb — birth abt 1869; marriage 28 September 1890; Saint Thomas, Bethnal Green: Baroness Road; relatives Frederick George, Sarah Ann; record 2655637. Sarah Ann Burgess — birth abt 1869; marriage 28 September 1890; same church; relatives William Henry, Charles Bromes; record 5304041.'},
    {'id': 'X62', 'shortTitle': '1901 England Census — Charles and Sarah Lipscombe household, Mile End Old Town',
     'title': '1901 England Census — Charles, Sarah, Florence, Winifred and Violet Lipscombe, Mile End Old Town, London',
     'publisher': 'Ancestry (collection 7814, records 2751573–2751577, image LNDRG13_336_337-0472)',
     'date': '1901',
     'url': 'https://www.ancestry.com/search/collections/7814/records/2751573',
     'type': 'census index', 'reliability': 'census index rows; image paywalled; occupation from derivative transcription L8 and Charles’s death certificate',
     'accessed': '2026-12-25',
     'quote': 'Mile End Old Town, London: Charles Lipscombe (b. abt 1870, London, head), Sarah Lipscombe (b. abt 1871, Bristol, wife), Florence Lipscombe (b. abt 1892, London, daughter), Winifred Lipscombe (b. abt 1896, London, daughter), Violet Lipscombe (b. abt 1899, London, daughter); records 2751573–2751577, image LNDRG13_336_337-0472. A derivative Lipscombe transcription gives Charles’s occupation as “Sewing Machine Mechanic” and ages Charles 31, Florence 9, Winifred 5, Violet 2.'},
    {'id': 'X63', 'shortTitle': '1871 England Census — Frederick G and Mary Anne Lipscombe household, St Luke, London',
     'title': '1871 England Census — Frederick G, Mary Anne and Charles Lipscombe, St Luke, London',
     'publisher': 'Ancestry (collection 7619, records 11895697–11895703, image LNDRG10_405_409-0509)',
     'date': '1871',
     'url': 'https://www.ancestry.com/search/collections/7619/records/11895697',
     'type': 'census index', 'reliability': 'census index rows; image paywalled',
     'accessed': '2026-12-25',
     'quote': 'St Luke, London: Frederick G Lipscombe (b. 1837, Shoreditch, head), Mary Anne Lipscombe (b. 1836, Wolverhampton, wife), Jane Ann (1854), Frederick George (1864), Ada May (1866), Emma Olivia (1868), Charles Lipscombe (b. 1870, St Luke, son); records 11895697–11895703, image LNDRG10_405_409-0509.'},
    {'id': 'X64', 'shortTitle': '1851 and 1861 England censuses — Frederick Lipscomb with John and Mary Ann',
     'title': '1851 and 1861 England Census — Frederick Lipscomb, son of John and Mary Ann (1851); Frederick Lipscombe with Mary Ann at Wimbledon (1861)',
     'publisher': 'Ancestry (collection 8860, records 186311–186313, image MDXHO107_1534_1535-0344; collection 8767, record 6920917, image KENRG9_451_454-0785)',
     'date': '1851; 1861',
     'url': 'https://www.ancestry.com/search/collections/8860/records/186313',
     'type': 'census index', 'reliability': 'census index rows; images paywalled',
     'accessed': '2026-12-25',
     'quote': '1851, Shoreditch: John Lipscomb (b. abt 1808, Norton, Middlesex, head), Mary Ann (b. abt 1807, Spitalfields, wife), Frederick Lipscomb (b. abt 1838, Shoreditch, son); records 186311–186313. 1861, Wimbledon, Surrey: Frederick Lipscombe (b. 1837, Shoreditch), lodger with Mary Ann; record 6920917.'},
    {'id': 'X65', 'shortTitle': 'Marriage index and London parish register — Frederick George Lipscomb and Mary Ann Wild Law, 28 Oct 1860',
     'title': 'FreeBMD marriage index (Dec quarter 1860, St Luke, 1B, 828) and London, England, Church of England Marriages — Frederick George Lipscomb and Mary Ann Wild Law, Saint Luke, Finsbury (Old Street), 28 October 1860',
     'publisher': 'FreeBMD / General Register Office index; Ancestry (collection 1623, records 4340754 and 7701431, image 31280_199137-00179)',
     'date': '1860-10-28',
     'url': 'https://www.ancestry.com/search/collections/1623/records/4340754',
     'type': 'marriage index / parish register index', 'reliability': 'GRO index and parish register index; parish image paywalled',
     'accessed': '2026-12-25',
     'quote': 'Marriages Dec 1860 — LIPSCOMB, Frederick George, St Luke, 1B, 828; page includes Able Anthony, Law Mary Ann Wilde, Powell Elizabeth. London parish index: Frederick George Lipscomb, marriage 28 October 1860, Saint Luke, Finsbury: Old Street, relatives John, Mary Ann Wild (record 4340754). Mary Ann Wild Law, same date and church, relatives Charles, Frederick George (record 7701431); image 31280_199137-00179.'},
    {'id': 'X66', 'shortTitle': 'FreeBMD/GRO marriage index scan — William Dawe Burgess and Edith Short, Jun 1871',
     'title': 'England & Wales Civil Registration Marriage Index — Marriages June quarter 1871: BURGESS, William Dawe, Clifton, 6A, 326; SHORT, Edith, Clifton, 6A, 326 (GRO index page 34 scan)',
     'publisher': 'FreeBMD / General Register Office index', 'date': '1871',
     'url': 'https://www.freebmd.org.uk/cgi/information.pl?scan=1&r=48824544:0923',
     'type': 'civil registration index', 'reliability': 'GRO index page scan inspected',
     'accessed': '2026-12-25',
     'quote': 'Marriages Jun 1871 — BURGESS, William Dawe, Clifton, 6A, 326; SHORT, Edith, Clifton, 6A, 326; page also lists Turner Emma, Winstone Daniel. Scan page 34 (ANC-05/1871M2-B-0034.jpg) confirms the lines. The father’s full name conflicts with “William Henry Burgess” in the 1890 marriage index.'},
    {'id': 'X67', 'shortTitle': 'Outward passenger lists — Lipscombe family departures 1907 and 1910',
     'title': 'UK and Ireland, Outward Passenger Lists, 1890–1960 — Lipscombe departures 28 March 1907 and 8 November 1910',
     'publisher': 'Ancestry (collection 2997, records 48394055–48394058, image 40610_B000528-00065; records 33919799–33919802, image 40610_B000644-00522)',
     'date': '1907-03-28; 1910-11-08',
     'url': 'https://www.ancestry.com/search/collections/2997/records/48394055',
     'type': 'passenger list index', 'reliability': 'passenger list index; images paywalled',
     'accessed': '2026-12-25',
     'quote': '28 March 1907, England → Portland, Maine, image 40610_B000528-00065: Charles Lipscombe (abt 1870, record 48394055), Sarah Lipscombe (abt 1870, 48394056), Winifred Lipscombe (abt 1896, 48394058). 8 November 1910, England → Quebec, image 40610_B000644-00522: Charles Lipscombe (abt 1869, 33919799), Sarah Ann Lipscombe (abt 1870, 33919800), Winifred Lipscombe (abt 1895, 33919801), Violet Lipscombe (abt 1899, 33919802).'},
    {'id': 'X68', 'shortTitle': 'Portland, Maine arrival — Lipscombe family on the Kensington, 10 April 1907',
     'title': 'U.S., Atlantic Ports Arriving and Departing Passenger and Crew Lists, 1820–1959 — Charles, Sarah, Florence, Winifred and Violet Lipscombe, Portland, Maine, 10 April 1907, ship Kensington from Liverpool',
     'publisher': 'Ancestry (collection 8758, records 4140291–4140295, image MEA1151_10-0531)',
     'date': '1907-04-10',
     'url': 'https://www.ancestry.com/search/collections/8758/records/4140291',
     'type': 'passenger list index', 'reliability': 'passenger list index; image paywalled',
     'accessed': '2026-12-25',
     'quote': 'Arrival 10 April 1907, Portland, Maine, ship Kensington from Liverpool, image MEA1151_10-0531: Charles Lipscombe (record 4140291, abt 1870), Sarah Lipscombe (4140292, abt 1870), Florence Lipscombe (4140293, abt 1892), Winifred Lipscombe (4140294, abt 1896), Violet Lipscombe (4140295, abt 1899).'},
    {'id': 'X69', 'shortTitle': 'Quebec arrival — Lipscombe family returning via Canada, 17 November 1910',
     'title': 'Canada, Incoming Passenger Lists, 1865–1935 — Charles, Sarah, Winifred and Violet Lipscombe, Quebec, 17 November 1910, final destination Vancouver',
     'publisher': 'Ancestry (collection 1263, records 6182152–6182155, image IMCANQC1865_T4774-00011)',
     'date': '1910-11-17',
     'url': 'https://www.ancestry.com/search/collections/1263/records/6182152',
     'type': 'passenger list index', 'reliability': 'passenger list index; image paywalled',
     'accessed': '2026-12-25',
     'quote': 'Arrival 17 November 1910, Quebec, image IMCANQC1865_T4774-00011: Charles Lipscombe (record 6182152, abt 1869), Sarah Lipscombe (6182153, abt 1870), Winifred Lipscombe (6182154, abt 1895), Violet Lipscombe (6182155, abt 1899); final destination Vancouver. Florence is not listed.'},
    {'id': 'X70', 'shortTitle': '1910 U.S. Census index — Charles and Sarah Lipscombe household, Seattle Ward 2',
     'title': '1910 United States Federal Census index — Charles and Sarah A. Lipscombe household, Seattle Ward 2, King County, Washington',
     'publisher': 'Ancestry (collection 7884, records 29756610, 174305470–174305473, image 4454957_00833)',
     'date': '1910',
     'url': 'https://www.ancestry.com/search/collections/7884/records/29756610',
     'type': 'census index', 'reliability': 'census index rows; image paywalled',
     'accessed': '2026-12-25',
     'quote': 'Seattle Ward 2, King, Washington, image 4454957_00833: Charles Lipscombe (b. 1870, England, head, record 29756610), Sarah A Lipscomb (b. 1871, England, wife, 174305470), Florence Lipscomb (b. 1891, England, daughter, 174305471), Winifred Lipscomb (b. 1895, England, daughter, 174305472), Violet Lipscomb (b. 1899, England, daughter, 174305473).'},
    {'id': 'X71', 'shortTitle': 'Washington death certificate — Charles Bromer [Bromes] Lipscombe, 2 March 1953',
     'title': 'Washington State Department of Health, Certificate of Death — Charles Bromer Lipscombe, Seattle, King County, 2 March 1953 (State File No. 4715)',
     'publisher': 'Washington State Archives, Digital Archives, Department of Health death certificates (record AC8A4EBE004E613271BABF726B62A042)',
     'date': '1953-03-02',
     'url': 'https://digitalarchives.wa.gov/Record/View/AC8A4EBE004E613271BABF726B62A042',
     'type': 'civil record', 'reliability': 'primary death certificate image inspected',
     'accessed': '2026-12-25',
     'quote': 'Charles Bromer Lipscombe; male; white; widowed; died 2 March 1953 at 8523 12th N.W., Seattle, King County, Washington; usual residence Seattle; length of stay 45 years; occupation “Sewing Machine Mechanic”; born 30 August 1869 at London, England; father “Fredrick Lipscombe”; mother’s maiden name “Mary Ann Law”; informant “Family Records”; removal/burial 4 March 1953 to A. A. Wright & Son, Seattle. State File No. 4715.'},
    {'id': 'X72', 'shortTitle': 'Washington death certificate — Sarah Ann Lipscombe, 22 August 1945',
     'title': 'Washington State Department of Health, Certificate of Death — Sarah Ann Lipscombe, Seattle, King County, 22 August 1945 (State File No. 3676; Registration No. 8797)',
     'publisher': 'Washington State Archives, Digital Archives, Department of Health death certificates (record 683B13BE0966FCCF0769BC9500EC8D1A)',
     'date': '1945-08-22',
     'url': 'https://digitalarchives.wa.gov/Record/View/683B13BE0966FCCF0769BC9500EC8D1A',
     'type': 'civil record', 'reliability': 'primary death certificate image inspected',
     'accessed': '2026-12-25',
     'quote': 'Sarah Ann Lipscombe; female; white; married; husband “Charles”; died 22 August 1945 at 8051 19th N.E., Seattle, King County, Washington; length of stay 38 years; born 22 August 1870 at Bristol, England; occupation “Housewife”; father “William Burgess” (born England); mother “Edith Short” (born England); informant “Family Records”; burial/removal 27 August 1945, Washelli, by Arthur A. Wright & Son.'},
    {'id': 'X73', 'shortTitle': 'King County marriage certificate — Leo Fix and Winifred Geraldine Lipscombe, 25 July 1926',
     'title': 'King County Marriage Certificate — Leo Fix and Winifred Geraldine Lipscombe, Highland Park M.E. Church, 25 July 1926 (Certificate No. 97094; kingcoarchmcvol12_622)',
     'publisher': 'King County / Washington State Archives, Digital Archives (record 4AFAA7364AF2D9C5E55796C9FB10CCFB)',
     'date': '1926-07-25',
     'url': 'https://digitalarchives.wa.gov/Record/View/4AFAA7364AF2D9C5E55796C9FB10CCFB',
     'type': 'civil record', 'reliability': 'primary marriage certificate image inspected',
     'accessed': '2026-12-25',
     'quote': 'Leo Fix and Winifred Geraldine Lipscombe, both of King County; license dated 23 July 1926; married 25 July 1926 at Highland Park M.E. Church by William C. Bowman, a minister of the M.E. Church; witnesses Charles Lipscombe and Sarah Anne Lipscombe; Certificate No. 97094; filed 30 July 1926.'},
    {'id': 'X74', 'shortTitle': 'Kitsap County marriage certificate — S. E. Bacon and Florence Lipscombe, 17 February 1917',
     'title': 'Kitsap County Certificate of Marriage — S. E. Bacon and Florence Lipscombe, Orchard, Kitsap County, Washington, 17 February 1917 (Certificate No. 1308; psktsmc1308)',
     'publisher': 'Kitsap County Auditor / Washington State Archives, Digital Archives (record 979ADA0AFDD814907D8072C217DBE36A)',
     'date': '1917-02-17',
     'url': 'https://digitalarchives.wa.gov/Record/View/979ADA0AFDD814907D8072C217DBE36A',
     'type': 'civil record', 'reliability': 'primary marriage certificate image inspected',
     'accessed': '2026-12-25',
     'quote': 'S. E. Bacon and Florence Lipscombe; both of King County; license dated 17 February 1917; married 17 February 1917 at Orchard, Kitsap County, Washington, by a Justice of the Peace; signed S. E. Bacon and Florence Lipscombe; filed 23 March 1917; Certificate No. 1308; document psktsmc1308.'},

    # --- Morton / Goldstein / Jakubowitz (X75–X88) ---
    {'id': 'X75', 'shortTitle': 'S.S. Finland manifest cluster — Hannah Goldstein and eight children, 13 June 1921',
     'title': 'Statue of Liberty–Ellis Island Foundation arrival records — Goldstein family cluster, S.S. Finland, arrived 13 June 1921, lines 15–23 (film T715-2981, frame 745)',
     'publisher': 'Statue of Liberty–Ellis Island Foundation / National Archives',
     'date': '1921-06-13',
     'url': 'https://www.statueofliberty.org/arrival-result/?last_name=Goldstein&arrival_year_from=1921&arrival_year_to=1921&ship_name=Finland',
     'type': 'passenger manifest index and transcription', 'reliability': 'passenger-index and Foundation transcription; manifest image not viewed',
     'accessed': '2026-12-25',
     'quote': 'S.S. Finland, arrived 13 June 1921, departure port “Antwerp via Southampton,” film T715-2981, frame 745. Lines 15–23: Chana Goldstein (F, 42, b. abt 1879), Abram Goldstein (M, 17, b. 1904), Szyja Goldstein (indexed F, 16, b. 1905), Mordka Goldstein (M, 14, b. 1907), Chaim Goldstein (M, 11, b. 1910), Sura Goldstein (F, 9, b. 1912), Kopel Goldstein (M, 4, b. 1917), Moszek Goldstein (M, 1, b. 1920), Jonas Goldstein (M, 18, b. 1903). All nine give last residence “Ozestovlow, Poland” (transcribed). Father Israel is not on this page.'},
    {'id': 'X76', 'shortTitle': 'S.S. Finland manifest — Chana Goldstein, line 15 (13 June 1921)',
     'title': 'Statue of Liberty–Ellis Island Foundation arrival detail — Chana Goldstein, S.S. Finland, 13 June 1921, line 15 (ID J6PS-W66)',
     'publisher': 'Statue of Liberty–Ellis Island Foundation', 'date': '1921-06-13',
     'url': 'https://www.statueofliberty.org/arrival-details/?id=J6PS-W66',
     'type': 'passenger manifest detail', 'reliability': 'passenger-index and Foundation transcription',
     'accessed': '2026-12-25',
     'quote': 'Chana Goldstein; female; age 42; birth year abt 1879; last residence Ozestovlow, Poland; arrived 13 June 1921 on S.S. Finland; line 15; film T715-2981, frame 745.'},
    {'id': 'X77', 'shortTitle': 'S.S. Finland manifest — Mordka Goldstein, line 18 (13 June 1921)',
     'title': 'Statue of Liberty–Ellis Island Foundation arrival detail — Mordka Goldstein, S.S. Finland, 13 June 1921, line 18 (ID J6PS-W6N)',
     'publisher': 'Statue of Liberty–Ellis Island Foundation', 'date': '1921-06-13',
     'url': 'https://www.statueofliberty.org/arrival-details/?id=J6PS-W6N',
     'type': 'passenger manifest detail', 'reliability': 'passenger-index and Foundation transcription',
     'accessed': '2026-12-25',
     'quote': 'Mordka Goldstein; male; age 14; birth year abt 1907; last residence Ozestovlow, Poland; arrived 13 June 1921 on S.S. Finland; line 18; film T715-2981, frame 745.'},
    {'id': 'X78', 'shortTitle': '1930 U.S. Census index — Goldstein household, Detroit (David recorded as Morton)',
     'title': '1930 United States Federal Census index — Isadel (Israel) and Anna (Hannah) Goldstien household, Detroit, Wayne County, Michigan',
     'publisher': 'Ancestry (collection 6224, records 12919403, 12919389, 12919390, 12919405, 12919406, 12919416, 12919394)',
     'date': '1930',
     'url': 'https://www.ancestry.com/search/collections/6224/records/12919403',
     'type': 'census index', 'reliability': 'census index rows; street address and full columns not in public rows',
     'accessed': '2026-12-25',
     'quote': 'Detroit, Wayne, Michigan — indexed under GOLDSTIEN: Isadel Goldstien (b. abt 1872, Poland, head), Anna Goldstien (b. abt 1875, Poland, wife), David Morton (b. abt 1908, Poland, son), Herman Goldstien (abt 1910), Rose Goldstien (abt 1912), Carol Goldstien (abt 1917), Morris Goldstien (abt 1920); records 6224/12919403, 12919389, 12919390, 12919405, 12919406, 12919416, 12919394.'},
    {'id': 'X79', 'shortTitle': '1940 U.S. Census index — David and Goldie Morton household, Detroit',
     'title': '1940 United States Federal Census index — David G. and Goldie Morton household, Detroit, Wayne County, Michigan',
     'publisher': 'Ancestry (collection 2442, records 84795682, 84795685, 84795687, 84795689)',
     'date': '1940',
     'url': 'https://www.ancestry.com/search/collections/2442/records/84795682',
     'type': 'census index', 'reliability': 'census index rows; image paywalled',
     'accessed': '2026-12-25',
     'quote': 'Detroit, Wayne, Michigan: David G Morton (b. abt 1908, Poland, head), Goldie Morton (b. abt 1910, Michigan, wife), Carl Morton (b. abt 1939, Michigan, son), Marion Morton (b. abt 1940, Michigan, daughter); records 2442/84795682, 84795685, 84795687, 84795689.'},
    {'id': 'X80', 'shortTitle': '1940 U.S. Census index — Israel and Hannah Goldstein household, Detroit',
     'title': '1940 United States Federal Census index — Israel and Hannah Goldstein household, Detroit, Wayne County, Michigan',
     'publisher': 'Ancestry (collection 2442, records 80383607, 80383608, 80383609, 80383610)',
     'date': '1940',
     'url': 'https://www.ancestry.com/search/collections/2442/records/80383607',
     'type': 'census index', 'reliability': 'census index rows; image paywalled',
     'accessed': '2026-12-25',
     'quote': 'Detroit, Wayne, Michigan: Israel Goldstein (b. abt 1873, Poland, head), Hannah Goldstein (b. abt 1882, Poland, wife), Carl Goldstein (b. abt 1917, Poland, son), Morris Goldstein (b. abt 1921, Poland, son); records 2442/80383607, 80383608, 80383609, 80383610.'},
    {'id': 'X81', 'shortTitle': 'Ontario marriage index — David Morton and Goldye Jakubowitz, Windsor, 16 August 1932',
     'title': 'Ontario, Canada, Marriages, 1826–1943 — David Morton and Goldye Jakubowitz, Windsor, Essex County, 16 August 1932',
     'publisher': 'Ancestry (collection 7921, records 24389134 and 114389134)',
     'date': '1932-08-16',
     'url': 'https://www.ancestry.com/search/collections/7921/records/24389134',
     'type': 'marriage index', 'reliability': 'Ontario marriage index rows; registration image paywalled',
     'accessed': '2026-12-25',
     'quote': '“David Morton,” birth date abt 1908, marriage date 16 August 1932, marriage place Windsor, Essex, spouse “Goldye Jakubowitz” (record 7921/24389134). “Goldye Jakubowitz,” birth date abt 1910, marriage date 16 August 1932, Windsor, Essex, spouse David Morton (record 7921/114389134).'},
    {'id': 'X82', 'shortTitle': 'Naturalization declaration — Morton David Goldstein, Detroit, 28 June 1926',
     'title': 'Michigan, U.S., Federal Naturalization Records, 1887–1931 — Declaration of Intention: Morton David Goldstein, Detroit, 28 June 1926; U.S., Naturalization Records Indexes, 1794–1995 — Morton David Goldstein, born 15 November 1907',
     'publisher': 'Ancestry (collection 61201, record 206234, image 007792452_01182; collection 1192, record 2832463)',
     'date': '1926-06-28',
     'url': 'https://www.ancestry.com/search/collections/61201/records/206234',
     'type': 'naturalization index', 'reliability': 'federal naturalization index rows; declaration image paywalled; 1937 issue entry unconfirmed',
     'accessed': '2026-12-25',
     'quote': '“Morton David Goldstein,” record type “Naturalization Declaration,” date 28 June 1926, place Detroit, image 007792452_01182 (collection 61201, record 206234). “Morton David Goldstein,” birth date 15 November 1907 (collection 1192, record 2832463). A separate 1192/554163 row for “David Goldstein,” birth abt 1907, issue date 27 April 1937, is possibly his later petition or oath but is unconfirmed.'},
    {'id': 'X83', 'shortTitle': 'Michigan death indexes — Israel Goldstein (1943) and Hannah/Anna Goldstein (1940)',
     'title': 'Michigan, U.S., Death Records, 1867–2025 — Israel Goldstein, 14 September 1943, and Anna Goldstein, 19 May 1940, Detroit, Wayne County',
     'publisher': 'Ancestry (collection 60872, records 3427306 and 990948)',
     'date': '1940; 1943',
     'url': 'https://www.ancestry.com/search/collections/60872/records/3427306',
     'type': 'death index', 'reliability': 'state death index rows; death certificates not viewed',
     'accessed': '2026-12-25',
     'quote': 'Israel Goldstein — birth date 10 September 1879 (index error; gravestone and JRI-Poland give 1873), death 14 September 1943, Detroit, Wayne; parents “Moses Aaron, Sarah” (record 60872/3427306). Anna Goldstein — birth date 10 July 1883, death 19 May 1940, Detroit, Wayne; parents “David, Rose” (record 60872/990948).'},
    {'id': 'X84', 'shortTitle': 'Michigan death indexes — Abraham Jakubowitz (1948) and Dora Jakubowitz (1964)',
     'title': 'Michigan, U.S., Death Records, 1867–2025 — Abraham Jakubowitz, 21 August 1948; Dora Jakubowitz, 12 August 1964; Goldie Morton, 8 June 1971',
     'publisher': 'Ancestry (collection 60872, records 3176395, 3864307, 4457171)',
     'date': '1948; 1964; 1971',
     'url': 'https://www.ancestry.com/search/collections/60872/records/3176395',
     'type': 'death index', 'reliability': 'state death index rows',
     'accessed': '2026-12-25',
     'quote': 'Abraham Jakubowitz — birth date 15 December 1878, death 21 August 1948, Detroit, Wayne; parents “Morris, Rose” (record 60872/3176395). Dora Jakubowitz — death 12 August 1964, Wayne (record 60872/3864307). Goldie Morton — birth date 9 March 1910, death 8 June 1971, Oakland (record 60872/4457171).'},
    {'id': 'X85', 'shortTitle': 'Gravestone Hebrew inscriptions — Israel, Hannah, Abraham and Dora',
     'title': 'Find a Grave memorials 233695715 (Israel Goldstein), 233695706 (Hannah Jacobs Goldstein), 51688133 (Abraham Jakubowitz, shared stone) and 51688138 (Dora Jakubowitz), with gravestone photographs',
     'publisher': 'Find a Grave', 'date': 'photographs 2022–2023; accessed 2026-12-25',
     'url': 'https://www.findagrave.com/memorial/233695715/israel-goldstein',
     'type': 'cemetery memorial / gravestone inscription', 'reliability': 'gravestone photographs with Hebrew inscriptions, read directly; translations by the researcher',
     'accessed': '2026-12-25',
     'quote': 'Israel Goldstein stone: “Beloved Father / Israel Goldstein / Sept. 14, 1943 – Age 70”; Hebrew ישראל בר משה אהרן = Yisrael bar Moshe Aharon (“Israel son of Moses Aaron”). Hannah Goldstein stone: “Beloved Mother / Hannah Goldstein / May 19, 1940 – Age 62”; Hebrew חנה בת מרדכי דוד = Chana bat Mordechai David (“Hannah daughter of Mordechai David”). Abraham Jakubowitz (joint stone with Dora): “Beloved Father / Abraham / 1878–1948”; Hebrew אברהם בן ר׳ מרדכי דוד = Avraham ben R’ Mordechai David. Dora: “Beloved Mother / Dora / 1878–1964”; Hebrew דבורה זיסל בת ר׳ ישראל ברוך = Dvora Zisl bat R’ Yisrael Baruch. (Dora’s stone year 1878 conflicts with her 1876 birth record and memorial date 29 May 1876; 1876 kept.)'},
    {'id': 'X86', 'shortTitle': 'JRI-Poland — Goldsztejn (1873), Birencholc (1876) and Jakubowicz–Birencholc marriage (1900)',
     'title': 'JRI-Poland Legacy Search — Piotrków Trybunalski births 1873 (GOLDSZTEJN Izrael, act 97); Szczekociny births 1876 (BIRENCHOLC Dwojra Zyslja, act 50; BIRENCHOLC Boruch, act 22; BIRENCHOLC Moszek Szmul, act 51); Szczekociny marriages 1900 (JAKUBOWICZ Abram and BIRENCHOLC Dwojra Zysla, act 12)',
     'publisher': 'JRI-Poland (Jewish Records Indexing – Poland)', 'date': 'accessed 2026-12-25',
     'url': 'https://legacy.jri-poland.org/jriplweb-legacy.htm',
     'type': 'vital-record index', 'reliability': 'index rows of Polish Jewish civil registers; record images not viewed',
     'accessed': '2026-12-25',
     'quote': 'Piotrków Trybunalski births 1873: GOLDSZTEJN, Izrael, 1873, birth, act 97. Szczekociny births 1876: BIRENCHOLC, Dwojra Zyslja, 1876, birth, act 50, film 1199734; also BIRENCHOLC, Boruch, act 22; BIRENCHOLC, Moszek Szmul, act 51. Szczekociny marriages 1900: JAKUBOWICZ, Abram, 1900, marriage, act 12; BIRENCHOLC, Dwojra Zysla, 1900, marriage, act 12. No JRI-Poland record found for Hannah Jakubowicz (b. 1883, Kraszewice) or Abraham Jakubowicz (b. 1878, Niedośpielin).'},
    {'id': 'X87', 'shortTitle': 'Canada arrival candidate — Israel Goldestein, Montreal, 19 December 1920',
     'title': 'Canada, Incoming Passenger Lists, 1865–1935 — “Israel Goldestein,” birth abt 1872, arrival 19 December 1920, final destination Montreal (candidate only)',
     'publisher': 'Ancestry (collection 1263, record 1725922, image CANIMM1913PLIST_2000908420-00336)',
     'date': '1920-12-19',
     'url': 'https://www.ancestry.com/search/collections/1263/records/1725922',
     'type': 'passenger list index', 'reliability': 'index row; paywalled image; identity unconfirmed',
     'accessed': '2026-12-25',
     'quote': '“Israel Goldestein,” birth year abt 1872, arrival 19 December 1920, final-destination field “Montreal,” image CANIMM1913PLIST_2000908420-00336. A younger “Israel Goldstein,” born abt 1901 (record 1263/3141751; Form 30A 1588/264343, arrived 19 December 1920 at Saint John from Le Havre on the Victorian), is a different man.'},
    {'id': 'X88', 'shortTitle': 'Yad Vashem searches and unlinked Holocaust candidate clusters',
     'title': 'Yad Vashem Central Database of Shoah Victims’ Names — searches for family links to Israel Goldstein, Hannah Goldstein, Abraham Jakubowitz and Dora Jakubowitz; unlinked Częstochowa candidate clusters recorded for future research',
     'publisher': 'Yad Vashem, Hall of Names', 'date': 'accessed 2026-12-25',
     'url': 'https://collections.yadvashem.org/en/names',
     'type': 'Holocaust victims database search', 'reliability': 'database search; no family link established; candidate clusters are unlinked leads only',
     'accessed': '2026-12-25',
     'quote': 'No Yad Vashem record was found naming any person as a sibling, parent, spouse or child of Israel Goldstein (son of Moses Aaron), Hannah Goldstein (daughter of Mordechai David), Abraham Jakubowitz (son of Mordechai David) or Dora Jakubowitz (daughter of Yisrael Baruch). Unlinked leads only: (1) Częstochowa Birenholc family of Baruch Birenholc and Mindl Nyberg/Neiberg — sons David (b. 1910; YV 9420519), Yaakov Moshe (b. 1909; YV 1357441, 8766873) and Avraham David (b. 1911; YV 1343996, 8766874) murdered in the Shoah; no record shows Baruch was Dora’s brother. (2) Częstochowa household of Moshe Aaron Goldstein and Hela Steinhauer — daughter Sonia (b. 1931; YV 1947396, murdered at Treblinka), Aaron Goldstein (b. 1900; YV 1898007), Haja/Hela Dvora Goldstein (b. 1902; YV 1897156), Maria Goldshtein/Akhiram (alive after the war; YV 16891087); nothing ties this household to Piotrków or to Israel.'},
]
for _s in followup_sources:
    if _s['id'] not in source_ids:
        sources.append(_s)
        source_ids.add(_s['id'])


def set_spouse(a, b, date='', place='', note='', confidence=None):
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
# 2. Hancock / Ahnfeldt / Steinbock updates and new people
# ---------------------------------------------------------------------------
people['H_Clarabell'].update({
    'name': 'Clara B. (Clarabell) Ahnfeldt Steinbock', 'displayName': 'Clara B. (Clarabell) Ahnfeldt', 'given': 'Clara B.', 'surname': 'Ahnfeldt',
    'sex': 'F', 'living': False, 'generation': 5, 'line': 'hancock', 'confidence': 'medium-high',
    'birth': {'date': '1876-02-17', 'display': '17 February 1876', 'place': 'Riseberga, Skåne, Sweden (probable)'},
    'death': {'date': '1930-01-24', 'display': '24 January 1930', 'place': 'Seattle, Washington'},
    'birthPlace': 'Riseberga, Skåne, Sweden (probable)', 'deathPlace': 'Seattle, King County, Washington',
    'summary': 'Swedish-born mother of Sidney A. Hancock; called Clarabell Ahnsefeldt on his death certificate; married John A. Hancock in Butte in 1898, H. C. Steinbock in Helena in 1909, and remarried Steinbock in Bellingham in 1918; died in Seattle in 1930. Probably the Clara Elise born in Riseberga parish, Skåne, in 1876.',
    'story': [
        'Sidney A. Hancock’s 1974 death certificate called his mother “Clarabell Ahnsefeldt,” a phonetic spelling of Ahnfeldt. A Washington death certificate for Clara B. Steinbock, who died in Seattle on 24 January 1930 at 1106 Pike Street, gives her birth in Sweden on 17 February 1876, her father as “Ahnfeldt,” her mother as Anna, and her husband as Harry C. Steinbock. She had been in the United States about forty-seven years and was buried at Washelli on 26 January 1930.',
        'Three original marriage records name her parents as Carl Ahnfeldt and Anna Anderson, both Swedish. On 8 June 1898 she married John A. Hancock at Butte, Silver Bow County, Montana; the county license gives her age as 22 and her birthplace as Sweden. After John was murdered in January 1909, she married H. C. Steinbock at Helena on 17 August 1909; that license gives her as Clara Belle Hancock, age 33, widow, daughter of Carl Ahnfeldt and Anna Anderson. On 17 June 1918 Harry C. Steinbock and Mrs Clara B. Steinbock — her third marriage, his second — married again at Bellingham, Whatcom County, Washington; the certificate gives her maiden name as Clara Belle Hancock and again names her parents as Carl Ahnfeldt and Anna Anderson. No source supports “Anna Lindquist,” an error in a derivative MyHeritage index.',
        'The 1910 census finds Harry and Clara Steinbock in Spokane; in 1920 they are in King County, Washington, on the same census sheet as Sidney Hancock. In 1900 John, Clara and their baby Sidney appear in the Lewis and Clark County, Montana, census index.',
        'Her Swedish origin is probably identified but not proved. Riksarkivet’s DDSS birth register contains one Clara Elise born on 17 February 1876 in Riseberga parish, Kristianstads län: illegitimate, no father named, mother Anna Andersson, a maid aged 40 from Barkåkra parish. A Swedish emigration index records a Clara Elise Ahnfeldt leaving Kristianstad county for Amerika. The exact date, forenames, mother’s name and county agree, and the absence of a named father would explain the later surname; no Swedish record connects the Riseberga child to a Carl Ahnfeldt, however, and no Carl Ahnfeldt appears in the DDSS marriage or death registers.'
    ],
    'facts': [
        {'label': 'Born', 'value': '17 February 1876 · Sweden (death certificate); probably Riseberga parish, Skåne (DDSS birth register)', 'confidence': 'high'},
        {'label': 'Birth name', 'value': 'Clara Elise, daughter of Anna Andersson (probable)', 'confidence': 'medium'},
        {'label': 'Died', 'value': '24 January 1930 · Seattle, Washington', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Carl Ahnfeldt and Anna Anderson/Andersson — not Anna Lindquist', 'confidence': 'high'},
        {'label': 'Married 1', 'value': 'John A. Hancock · 8 June 1898 · Butte, Silver Bow County, Montana', 'confidence': 'high'},
        {'label': 'Married 2', 'value': 'H. C. Steinbock · 17 August 1909 · Helena, Lewis and Clark County, Montana', 'confidence': 'high'},
        {'label': 'Remarried', 'value': 'Harry C. Steinbock · 17 June 1918 · Bellingham, Whatcom County, Washington', 'confidence': 'high'},
        {'label': 'Residence', 'value': 'Spokane, Washington (1910); King County, Washington (1920)', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Washelli, Seattle · 26 January 1930', 'confidence': 'high'},
    ],
    'father': 'H_Ahnfeldt', 'mother': 'H_Anna',
    'sources': ['X01', 'X34', 'X36', 'X47', 'X48', 'X49', 'X50', 'X51', 'X52', 'X53'],
    'tags': ['hancock', 'ahnfeldt', 'steinbock', 'paternal-great-grandmother'],
    'notes': 'Parents Carl Ahnfeldt and Anna Anderson/Andersson are named on the 1898, 1909 and 1918 marriage records; “Anna Lindquist” is derivative and contradicted. Riseberga birth is probable (medium), not certain; no record yet connects the Riseberga child to Carl Ahnfeldt.'
})
# name-only spouse for Harry C. Steinbock (kept by fd_build without a person id)
if not any(sp.get('name', '').startswith('H. C.') for sp in people['H_Clarabell'].get('spouses', [])):
    people['H_Clarabell']['spouses'].append({
        'name': 'H. C. (Harry C.) Steinbock', 'date': '17 August 1909; remarried 17 June 1918',
        'place': 'Helena, Montana; Bellingham, Washington',
        'note': 'Second husband; son of Ford Steinbock and Margaret/Marguerite Kutz, born New Jersey c. 1879–1881. Divorced and remarried; name-only, no separate person record.',
        'confidence': 'high'})

people['H_John'].update({
    'name': 'John A. Hancock', 'displayName': 'John A. Hancock', 'given': 'John A.', 'surname': 'Hancock', 'sex': 'M', 'living': False,
    'generation': 5, 'line': 'hancock', 'confidence': 'medium-high',
    'birth': {'date': '1860-12-14', 'display': '14 December 1860 (headstone; sources differ 1858–1862)', 'place': 'Nova Scotia, Canada (probable); death certificate says “Boston, Mass.”'},
    'death': {'date': '1909-01-16', 'display': '16 January 1909', 'place': 'Helena, Lewis and Clark County, Montana'},
    'birthPlace': 'Nova Scotia, Canada (probable); “Boston, Mass.” on death certificate',
    'deathPlace': 'Helena, Lewis and Clark County, Montana',
    'summary': 'Miner; born in Nova Scotia about 1858–1862 (headstone: 14 December 1860), probably a son of Thomas Tyley Hancock and Maria Catherine Salsman of Wolfville/Greenwich, Kings County; murdered in Helena, Montana on 16 January 1909 after being lured by a decoy note; buried at Forestvale Cemetery.',
    'story': [
        'John A. Hancock married Clara Ahnfeldt at Butte, Silver Bow County, Montana, on 8 June 1898. Their son Sidney A. Hancock was born in Montana on 19 May 1899. John worked as a miner; the Anaconda Standard later recalled that he had been president of the Mount Helena Miners’ Union in 1905, had been a leaser at the Whitlatch mine, and had worked about Helena on and off for twenty-five years.',
        'He died on 16 January 1909 at St. John’s Hospital in Helena of a traumatic fracture of the skull. The state death certificate gives his age as 47, his occupation as miner, his birthplace as “Boston, Mass.,” his residence as 533 South Rodney Street, and his parents as “Do not know”; Clara Hancock was the informant, and he was buried at Forest Vale on 18 January 1909. The Lewis & Clark County burial index records the cause as “MURDERED,” the lot owner as “Mrs John Hancock,” and the plot as Lakeside 64.',
        'Newspapers described a decoy: a note purporting to come from George Sutherland, secretary of the Mount Helena Miners’ Union, asking him to visit a sick friend at St. John’s Hospital. He left home about 10.30 p.m. on 15 January and was found in the snow near the hospital door; the note was a lure. The Tacoma Times, the Oregon Daily Journal, the Butte Miner and the Anaconda Standard covered the killing. A coroner’s inquest ended on 28 January 1909 without a verdict naming the killer; the Billings Gazette headline read “Hancock Murder Mystery Unsolved.”',
        'His headstone at Forestvale reads “John A. / Dec. 14, 1860 / Jan. 16, 1909,” while his Find a Grave memorial gives 1858, the 1900 census gives December 1862, and the death certificate implies about 1861. The month is December in every version; the year remains unresolved. His birthplace is also unresolved: the 1900 census and death certificate both say Massachusetts or Boston, while the family-side records point to Nova Scotia.',
        'A Kings County, Nova Scotia scrapbook clipping reprinting the Butte Miner of 17 January 1909 calls him “a brother of Thomas Hancock, Greenwich and Charles Hancock of White Rock,” says he “left home about 30 years ago and found his way to Montana,” and gives his age as 51. Those places fit the family of Thomas Tyley Hancock (1799–1869) and Maria Catherine Salsman (1818–1894) of Wolfville and Greenwich, Kings County, whose children included Charles Albert, Thomas Tyley Jr., Sidney Tyley Thomas, Sarah Jane, Martha Emily and John. A Kings County John Hancock born in 1859 appears in the 1871 Canada census index, and Find a Grave and a FamilySearch tree place him as their son. No baptism, birth registration or probate record names his parents, however; the identification rests on the newspaper clue and derivative family records and is rated medium-high.'
    ],
    'facts': [
        {'label': 'Born', 'value': '14 December 1860 (headstone) · Nova Scotia, Canada (probable); death certificate: “Boston, Mass.”', 'confidence': 'medium'},
        {'label': 'Birth-year variants', 'value': '1858 (memorial); 14 December 1860 (headstone); c. December 1862 (1900 census); age 47 in January 1909', 'confidence': 'medium'},
        {'label': 'Died', 'value': '16 January 1909 · Helena, Lewis and Clark County, Montana', 'confidence': 'high'},
        {'label': 'Cause', 'value': 'Murdered: traumatic fracture of skull after a decoy note lured him to St. John’s Hospital', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Miner; president, Mount Helena Miners’ Union (1905)', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Forestvale Cemetery, Helena · 18 January 1909, Lakeside plot 64', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Probably Thomas Tyley Hancock (1799–1869) and Maria Catherine Salsman (1818–1894), Wolfville/Greenwich, Kings County, Nova Scotia', 'confidence': 'medium-high'},
        {'label': 'Married', 'value': 'Clara Ahnfeldt · 8 June 1898 · Butte, Silver Bow County, Montana', 'confidence': 'high'},
    ],
    'father': 'H_ThomasTyley', 'mother': 'H_MariaSalsman',
    'sources': ['X01', 'X39', 'X40', 'X41', 'X42', 'X43', 'X44', 'X45', 'X46', 'X47', 'X54', 'X55'],
    'tags': ['hancock', 'miner', 'paternal-great-great-grandfather'],
    'notes': 'Death, burial and murder documented by primary certificate, burial index and period newspapers. Nova Scotia parents/siblings are medium-high (newspaper clue plus derivative family records; no civil record names his parents). Birthplace conflict (Boston/Massachusetts vs Nova Scotia) and birth-year conflict (1858/1860/1862) kept visible.'
})

people['H_Ahnfeldt'].update({
    'name': 'Carl Ahnfeldt', 'displayName': 'Carl Ahnfeldt', 'given': 'Carl', 'surname': 'Ahnfeldt', 'sex': 'M', 'living': False,
    'generation': 6, 'line': 'hancock', 'confidence': 'medium-high',
    'birth': {'date': '', 'display': 'Sweden (per marriage records)', 'place': 'Sweden'},
    'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': 'Sweden', 'deathPlace': '',
    'summary': 'Swedish-born father named by Clara in her 1898, 1909 and 1918 marriage records as Carl Ahnfeldt; no Swedish record of him has been found, and his dates and parents are unknown.',
    'story': [
        'Clara’s three marriage records — Silver Bow County, Montana, 1898; Lewis and Clark County, Montana, 1909; and Whatcom County, Washington, 1918 — name her father as Carl Ahnfeldt, born in Sweden. The 1930 death certificate of Clara B. Steinbock gives only the surname “Ahnfeldt” and Sweden.',
        'No Carl Ahnfeldt appears as a groom or a deceased person in Riksarkivet’s DDSS registers for the southern Swedish counties, and no marriage between an Anna Andersson of Barkåkra or Riseberga and a Carl Ahnfeldt was found. The adult Ahnfeldt/Ahnfelt names in the region belong to other families. The derivative MyHeritage index that calls Clara’s mother Anna Lindquist is contradicted by the original marriage records and should not be relied on.'
    ],
    'facts': [
        {'label': 'Name', 'value': 'Carl Ahnfeldt, as given by Clara on her 1898, 1909 and 1918 marriage records', 'confidence': 'high'},
        {'label': 'Born', 'value': 'Sweden (as given on the marriage records)', 'confidence': 'medium-high'},
        {'label': 'Wife', 'value': 'Anna Anderson/Andersson (as given on the marriage records)', 'confidence': 'high'},
        {'label': 'Dates', 'value': 'Unknown; no matching Swedish record found', 'confidence': 'open'},
    ],
    'sources': ['X36', 'X47', 'X48', 'X49', 'X53'],
    'tags': ['hancock', 'ahnfeldt', 'swedish'],
    'notes': 'Named as Clara’s father on three originals. No primary Swedish record identifies him; whether he was Clara Elise’s father, a stepfather or a reputed name is unresolved.'
})

people['H_Anna'].update({
    'name': 'Anna Andersson (Anderson)', 'displayName': 'Anna Anderson (Andersson)', 'given': 'Anna', 'surname': 'Andersson (Anderson)', 'sex': 'F', 'living': False,
    'generation': 6, 'line': 'hancock', 'confidence': 'medium-high',
    'birth': {'date': '1836', 'display': 'c. 1836 (age 40 in February 1876)', 'place': 'Sweden (probably Skåne)'},
    'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': 'Sweden (probably Skåne)', 'deathPlace': '',
    'summary': 'Swedish mother of Clara B. Ahnfeldt, named as Anna Anderson on Clara’s marriage records; probably Anna Andersson, a maid aged 40 from Barkåkra, mother of the illegitimate Clara Elise born 17 February 1876 in Riseberga. The derivative “Anna Lindquist” is unsupported.',
    'story': [
        'Clara’s marriage records name her mother as Anna Anderson (spelled Andersson in Swedish records), born in Sweden. The 1930 death certificate gives only “Anna.” A derivative MyHeritage index gave the surname Lindquist, but the original 1909 and 1918 licenses read Anna Anderson, and the claim is contradicted.',
        'Riksarkivet’s DDSS birth register records a Clara Elise born on 17 February 1876 in Riseberga parish, Kristianstads län, out of wedlock, with no father named. Her mother was Anna Andersson, a maid (jungfru) aged 40, living in Barkåkra parish. A notice was sent to the Barkåkra parish office on 23 February 1876. If this is Clara, Anna was born about 1836. No death record for her has been identified.'
    ],
    'facts': [
        {'label': 'Name', 'value': 'Anna Anderson (Andersson) — not Anna Lindquist', 'confidence': 'high'},
        {'label': 'Born', 'value': 'c. 1836 (age 40 on 17 February 1876)', 'confidence': 'medium'},
        {'label': 'Residence', 'value': 'Barkåkra parish, Skåne, Sweden (1876)', 'confidence': 'medium'},
        {'label': 'Child', 'value': 'Clara Elise, born 17 February 1876, Riseberga, illegitimate (probable)', 'confidence': 'medium'},
        {'label': 'Death', 'value': 'Unknown', 'confidence': 'open'},
    ],
    'sources': ['X36', 'X47', 'X48', 'X49', 'X53'],
    'tags': ['hancock', 'andersson', 'swedish'],
    'notes': 'Given name Anna and Swedish birth are primary; maiden name Anderson/Andersson is on the original marriage records. The Riseberga mother Anna Andersson is a probable identification, not proved.'
})

add_person('H_ThomasTyley', name='Thomas Tyley Hancock', displayName='Thomas Tyley Hancock', given='Thomas Tyley', surname='Hancock', sex='M', living=False,
           generation=6, line='hancock', confidence='medium-high',
           birth={'date': '1799-09-21', 'display': '21 September 1799', 'place': 'Somerset, England'},
           death={'date': '1869-05-21', 'display': '21 May 1869', 'place': 'Wolfville, Kings County, Nova Scotia'},
           birthPlace='Somerset, England', deathPlace='Wolfville, Kings County, Nova Scotia',
           summary='Sea captain, ship owner and Justice of the Peace of Wolfville, Kings County, Nova Scotia; married Maria Catherine Salsman in Halifax in 1837; probably the father of John A. Hancock, the Montana miner murdered in 1909.',
           story=['Thomas Tyley Hancock was born in Somerset, England, on 21 September 1799 and died at Wolfville, Kings County, Nova Scotia, on 21 May 1869. A sea captain, ship owner and Justice of the Peace, he married Maria Catherine Salsman on 28 October 1837 at St. Paul’s Church, Halifax. Their children included Sidney, Robert Edwin, Charles Albert, Thomas Tyley Jr., John, Anna Maria, Sarah Jane and Martha Emily.',
                  'A 1909 newspaper account of the murder of John A. Hancock in Helena, Montana, calls him a brother of Thomas Hancock of Greenwich and Charles Hancock of White Rock, Kings County. Find a Grave, FamilySearch and other family compilations place the murdered John as this couple’s son. No civil record of his birth or baptism names them, so the link is rated medium-high.'],
           facts=[{'label': 'Born', 'value': '21 September 1799 · Somerset, England', 'confidence': 'medium-high'},
                  {'label': 'Died', 'value': '21 May 1869 · Wolfville, Kings County, Nova Scotia', 'confidence': 'medium-high'},
                  {'label': 'Married', 'value': 'Maria Catherine Salsman · 28 October 1837 · St. Paul’s Church, Halifax', 'confidence': 'medium-high'},
                  {'label': 'Occupation', 'value': 'Sea captain, ship owner, Justice of the Peace', 'confidence': 'medium-high'},
                  {'label': 'Burial', 'value': 'Oak Grove Cemetery, Kentville, Nova Scotia', 'confidence': 'medium'},
                  {'label': 'Parents', 'value': 'Not yet identified', 'confidence': 'open'}],
           sources=['X41', 'X42', 'X54', 'X55'], tags=['hancock', 'nova-scotia', 'mariner'],
           notes='Find a Grave 155784032 and family compilations; derivative family records, not a civil proof for the John link.')

add_person('H_MariaSalsman', name='Maria Catherine Salsman', displayName='Maria Catherine Salsman', given='Maria Catherine', surname='Salsman', sex='F', living=False,
           generation=6, line='hancock', confidence='medium-high',
           birth={'date': '1818', 'display': '1818', 'place': 'Nova Scotia'},
           death={'date': '1894', 'display': '1894', 'place': 'Kings County, Nova Scotia'},
           birthPlace='Nova Scotia', deathPlace='Kings County, Nova Scotia',
           summary='Wife of Thomas Tyley Hancock of Wolfville, Kings County, Nova Scotia; mother of eight children, probably including John A. Hancock.',
           story=['Maria Catherine Salsman married Thomas Tyley Hancock on 28 October 1837 at St. Paul’s Church, Halifax. She died in 1894 in Kings County, Nova Scotia. Family memorials list their children as Sidney, Robert Edwin, Charles Albert, Thomas Tyley Jr., John, Anna Maria, Sarah Jane and Martha Emily. The John link rests on the 1909 newspaper clue and derivative family records.'],
           facts=[{'label': 'Born', 'value': '1818', 'confidence': 'medium'},
                  {'label': 'Died', 'value': '1894 · Kings County, Nova Scotia', 'confidence': 'medium'},
                  {'label': 'Married', 'value': 'Thomas Tyley Hancock · 28 October 1837 · Halifax', 'confidence': 'medium-high'},
                  {'label': 'Children', 'value': 'Eight, including Charles Albert, Thomas Tyley Jr., Sidney Tyley Thomas, Sarah Jane, Martha Emily and probably John', 'confidence': 'medium-high'}],
           sources=['X41', 'X42', 'X54', 'X55'], tags=['hancock', 'salsman', 'nova-scotia'])

hancock_siblings = [
    ('H_CharlesAlbert', 'Charles Albert Hancock', '25 July 1850', '26 February 1930', 'Kings County, Nova Scotia', 'Black River Cemetery, Black River, Kings County, Nova Scotia',
     'Kings County farmer and twice-married father; “Charles Hancock of White Rock” in the 1909 newspaper account of John’s murder; in 1871 the household in which a young John Hancock is placed by a FamilySearch tree.',
     'Charles Albert Hancock was born on 25 July 1850 in Kings County, Nova Scotia, and died on 26 February 1930. He married Mary Ann DeWolfe in 1873 and later Julia Amanda Schofield; his children included Tiley Lawson Hancock and Robert Lawrence Hancock. He is buried at Black River Cemetery, near White Rock. The 1909 Butte Miner clipping calls the murdered John A. Hancock a brother of “Charles Hancock of White Rock,” and the 1871 census index places a John Hancock in Charles’s Kings County household.'),
    ('H_ThomasTyleyJr', 'Thomas Tyley Hancock Jr.', '23 February 1854', '11 October 1931', '', '',
     '“Thomas Hancock, Greenwich” in the 1909 newspaper account of his brother John’s murder; lived in Greenwich, Kings County, Nova Scotia.',
     'Thomas Tyley Hancock Jr. was born on 23 February 1854 (FamilySearch) and died on 11 October 1931. He is listed among the children of Thomas Tyley and Maria Catherine Hancock and is the “Thomas Hancock, Greenwich” named as a brother of the murdered John A. Hancock in the 1909 Butte Miner clipping.'),
    ('H_SidneyTyley', 'Sidney Tyley Thomas Hancock', 'c. 1838', '21 July 1922', 'Beaufort, Victoria, Australia', '',
     'Eldest brother of John A. Hancock; emigrated to Australia and died at Beaufort, Victoria, in 1922. The name Sidney recurred in the family when John named his own son Sidney.',
     'Sidney Tyley Thomas Hancock was born about 1838, the eldest son of Thomas Tyley and Maria Catherine Hancock. He died at Beaufort, Victoria, Australia, on 21 July 1922 (FamilySearch G7BD-RF5; Find a Grave 155813379). He is included among John A. Hancock’s siblings by Find a Grave and family trees, not by a civil record of John’s parentage.'),
    ('H_SarahJane', 'Sarah Jane Hancock Hinkley', '5 February 1847', '18 April 1920', 'Oak Park, Illinois', '',
     'Daughter of Thomas Tyley and Maria Catherine Hancock; married a Hinkley; died at Oak Park, Illinois, in 1920.',
     'Sarah Jane Hancock was born on 5 February 1847 and died on 18 April 1920 at Oak Park, Illinois. She married a Hinkley and is listed among the siblings of John A. Hancock on his Find a Grave memorial (memorial 116161266).'),
    ('H_MarthaEmily', 'Martha Emily “Mattie” Hancock Thompson', '4 January 1848', '23 September 1948', 'Evanston, Illinois', '',
     'Daughter of Thomas Tyley and Maria Catherine Hancock; married Robert S. Thompson in 1870; died at Evanston, Illinois, in 1948, aged 100.',
     'Martha Emily “Mattie” Hancock was born on 4 January 1848 and died on 23 September 1948 at Evanston, Illinois. She married Robert S. Thompson in 1870 (Nova Scotia Archives marriage index; Find a Grave 158093274) and is listed among John A. Hancock’s siblings.'),
]
for pid, nm, bdisp, ddisp, dplace, burial, summ, story in hancock_siblings:
    facts = [{'label': 'Born', 'value': bdisp, 'confidence': 'medium-high'},
             {'label': 'Died', 'value': ddisp + (' · ' + dplace if dplace else ''), 'confidence': 'medium-high'},
             {'label': 'Parents', 'value': 'Thomas Tyley Hancock and Maria Catherine Salsman (probable)', 'confidence': 'medium-high'}]
    if burial:
        facts.append({'label': 'Burial', 'value': burial, 'confidence': 'medium'})
    add_person(pid, name=nm, displayName=nm, given=nm.split(' ')[0], surname='Hancock', sex='M' if pid in ('H_CharlesAlbert', 'H_ThomasTyleyJr', 'H_SidneyTyley') else 'F', living=False,
               generation=5, line='hancock', confidence='medium-high',
               birth={'date': '', 'display': bdisp, 'place': 'Nova Scotia'}, death={'date': '', 'display': ddisp, 'place': dplace},
               birthPlace='Nova Scotia', deathPlace=dplace, summary=summ, story=[story], facts=facts,
               father='H_ThomasTyley', mother='H_MariaSalsman', sources=['X41', 'X42', 'X54', 'X55'],
               tags=['hancock', 'nova-scotia'], notes='Sibling link to John A. Hancock is medium-high: 1909 newspaper clue plus derivative family memorials/trees.')

# ---------------------------------------------------------------------------
# 3. Lipscombe / Burgess updates and new people
# ---------------------------------------------------------------------------
people['H_Charles'].update({
    'name': 'Charles Bromes Lipscombe', 'displayName': 'Charles Bromes Lipscombe', 'given': 'Charles Bromes', 'surname': 'Lipscombe', 'sex': 'M', 'living': False,
    'generation': 5, 'line': 'hancock', 'confidence': 'high',
    'birth': {'date': '1869-08-30', 'display': '30 August 1869', 'place': 'London, England'},
    'death': {'date': '1953-03-02', 'display': '2 March 1953', 'place': 'Seattle, Washington'},
    'birthPlace': 'London, England (Holborn registration district)', 'deathPlace': 'Seattle, King County, Washington',
    'summary': 'Sewing-machine mechanic born in London on 30 August 1869, son of Frederick George Lipscomb and Mary Ann Wild Law; married Sarah Ann Burgess in Bethnal Green in 1890; brought his family to Portland, Maine, in 1907 and settled in Seattle; died there on 2 March 1953.',
    'story': [
        'Charles Bromes Lipscombe was born in London on 30 August 1869, registered in the December quarter at Holborn (1B 733). He was the son of Frederick George Lipscomb, a Shoreditch-born clerk or merchant’s son, and Mary Ann Wild Law of Wolverhampton. The 1871 census finds the one-year-old Charles at St Luke, London, with his parents and siblings.',
        'On 28 September 1890 Charles Bromes Lipscomb married Sarah Ann Burgess at St Thomas, Bethnal Green. The GRO index entered his surname as “Lipscoomb”; the London parish index gives his father as Frederick George and Sarah’s father as William Henry Burgess. Their daughters were Florence Maud (born 1891, Poplar), Winifred Geraldine (born 1895, Mile End) and Violet May (born 1898, Mile End).',
        'In 1901 the family lived at Mile End Old Town, London, where Charles was a sewing-machine mechanic. On 28 March 1907 the family sailed from England and arrived at Portland, Maine, on 10 April 1907 aboard the Kensington from Liverpool. By 1910 they were in Seattle, Washington. Charles and Sarah returned to England for a visit in late 1910 with Winifred and Violet, arriving back via Quebec on 17 November 1910 with Vancouver as the stated destination; by 1920 they were at Mount View, King County, Washington.',
        'Charles died in Seattle on 2 March 1953, aged 83, at 8523 12th N.W. His death certificate gives his occupation as sewing-machine mechanic, his birth as 30 August 1869 in London, his father as “Fredrick Lipscombe,” his mother as Mary Ann Law, and his length of stay in the United States as 45 years. He was widowed; his middle name is handwritten “Bromer” on the certificate, while the marriage records read “Bromes.” The 1869 birth index has only Charles. He was removed by A. A. Wright & Son to Washelli.'
    ],
    'facts': [
        {'label': 'Born', 'value': '30 August 1869 · London, England', 'confidence': 'high'},
        {'label': 'Died', 'value': '2 March 1953 · Seattle, Washington', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Sewing machine mechanic', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Frederick George Lipscomb (b. c. 1837, Shoreditch) and Mary Ann Wild Law (b. c. 1836, Wolverhampton)', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Sarah Ann Burgess · 28 September 1890 · St Thomas, Bethnal Green, London', 'confidence': 'high'},
        {'label': 'Arrived U.S.', 'value': '10 April 1907 · Portland, Maine, on the Kensington from Liverpool, with Sarah, Florence, Winifred and Violet', 'confidence': 'high'},
        {'label': 'Middle name', 'value': 'Bromes (marriage records); “Bromer” on his 1953 death certificate', 'confidence': 'medium'},
        {'label': 'Burial', 'value': 'Removed to Washelli, Seattle · 4 March 1953', 'confidence': 'high'},
    ],
    'father': 'H_FrederickGeorgeLipscomb', 'mother': 'H_MaryAnnLaw',
    'sources': ['X02', 'X57', 'X60', 'X61', 'X62', 'X63', 'X67', 'X68', 'X70', 'X71'],
    'tags': ['lipscombe', 'london', 'mechanic'],
    'notes': 'Paternal grandparents John Lipscomb (b. c. 1808, Norton, Middlesex) and Mary Ann (b. c. 1807, Spitalfields) from the 1851 census. Middle name conflict Bromes/Bromer preserved.'
})

people['H_Sarah'].update({
    'name': 'Sarah Ann Burgess Lipscombe', 'displayName': 'Sarah Ann Burgess', 'given': 'Sarah Ann', 'surname': 'Burgess', 'sex': 'F', 'living': False,
    'generation': 5, 'line': 'hancock', 'confidence': 'high',
    'birth': {'date': '1870-08-22', 'display': '22 August 1870', 'place': 'Bristol, England'},
    'death': {'date': '1945-08-22', 'display': '22 August 1945', 'place': 'Seattle, Washington'},
    'birthPlace': 'Bristol, England (Clifton registration district)', 'deathPlace': 'Seattle, King County, Washington',
    'summary': 'Born in Bristol on 22 August 1870, daughter of William Burgess and Edith Short; married Charles Bromes Lipscombe in Bethnal Green in 1890; emigrated with her family to Portland, Maine, in 1907 and settled in Seattle; died there on her 75th birthday, 22 August 1945.',
    'story': [
        'Sarah Ann Burgess was born at Bristol on 22 August 1870, registered in the September quarter at Clifton (6A 103). Her death certificate names her father as William Burgess, born in England, and her mother as Edith Short, born in England. Her 1890 marriage index records her father as William Henry Burgess, while the June 1871 Clifton marriage index for William Dawe Burgess and Edith Short gives a different middle name; the two are almost certainly the same couple, but the full name is unresolved. The 1891 census places a William and Edith Burgess, both born in Bristol, at Stratford Le Bow, close to Charles and Sarah Lipscombe in Bow.',
        'Sarah Ann Burgess married Charles Bromes Lipscomb on 28 September 1890 at St Thomas, Bethnal Green. In 1901 they lived at Mile End Old Town with their daughters Florence, Winifred and Violet. The family sailed from England on 28 March 1907 and arrived at Portland, Maine, on 10 April 1907 aboard the Kensington, then settled in Seattle. Sarah, Charles, Winifred and Violet made a return trip to England in late 1910, arriving at Quebec on 17 November 1910.',
        'Her daughter Winifred’s 1926 marriage certificate names Charles Lipscombe and Sarah Anne Lipscombe as witnesses; Violet’s 1926 marriage certificate names “Winifred S. Lipscombe” as a witness. Sarah died at 8051 19th N.E., Seattle, on 22 August 1945, her seventy-fifth birthday, after 38 years in Washington. Her informant was “Family Records,” and she was removed by A. A. Wright & Son to Washelli on 27 August 1945.'
    ],
    'facts': [
        {'label': 'Born', 'value': '22 August 1870 · Bristol, England', 'confidence': 'high'},
        {'label': 'Died', 'value': '22 August 1945 · Seattle, Washington (on her 75th birthday)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'William Burgess (William Henry on the 1890 marriage index; possibly William Dawe of the 1871 Clifton marriage) and Edith Short', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Charles Bromes Lipscombe · 28 September 1890 · St Thomas, Bethnal Green, London', 'confidence': 'high'},
        {'label': 'Arrived U.S.', 'value': '10 April 1907 · Portland, Maine, on the Kensington', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Removed to Washelli, Seattle · 27 August 1945', 'confidence': 'high'},
    ],
    'father': 'H_WilliamBurgess', 'mother': 'H_EdithShort',
    'sources': ['X02', 'X59', 'X60', 'X61', 'X62', 'X66', 'X68', 'X70', 'X72'],
    'tags': ['burgess', 'bristol', 'shorts'],
    'notes': 'Father’s forename conflict (William Henry vs William Dawe) is unresolved and recorded; mother Edith Short is high confidence. Sarah’s birth index has middle initial S, unexplained.'
})

people['H_Violet'].update({
    'name': 'Violet May Lipscombe Hancock', 'displayName': 'Violet May Lipscombe', 'given': 'Violet May', 'surname': 'Lipscombe', 'sex': 'F', 'living': False,
    'generation': 4, 'line': 'hancock', 'confidence': 'high',
    'birth': {'date': '1898-09-11', 'display': '11 September 1898', 'place': 'Mile End, London, England'},
    'death': {'date': '1968-08-04', 'display': '4 August 1968', 'place': 'Seattle, Washington'},
    'birthPlace': 'Mile End, London, England', 'deathPlace': 'Seattle, King County, Washington',
    'summary': 'Born at Mile End, East London, on 11 September 1898, daughter of Charles Bromes Lipscombe and Sarah Ann Burgess; emigrated with her family in 1907; married Sidney A. Hancock in Seattle in 1926; mother of Robert S. Hancock.',
    'story': [
        'Violet May Lipscombe was born in Mile End, East London, on 11 September 1898 and registered in the December quarter of 1898 at Mile End (1C 506). She was the youngest of the three daughters of Charles Bromes Lipscombe and Sarah Ann Burgess: Florence Maud (born 1891, Poplar), Winifred Geraldine (born 1895, Mile End) and Violet. The 1901 census finds the family in Mile End Old Town, and in 1907 all five sailed from England to Portland, Maine, on the Kensington, arriving on 10 April 1907.',
        'She grew up in Seattle, where the 1910 census lists her at home with her parents and sisters. In 1910 she travelled with her parents and Winifred to England and back via Quebec. She married Sidney A. Hancock on 6 June 1926 at her home at 9642 18th Avenue SW, Seattle; the witness read as “Winifred S. Lipscombe” was almost certainly her sister Winifred Geraldine, who married Leo Fix seven weeks later with their parents Charles and Sarah Anne Lipscombe as witnesses and the same officiant, William C. Bowman.',
        'Violet died at Northgate Hospital in Seattle on 4 August 1968, aged 69. Her death certificate names her parents as Charles Lipscombe and Sarah Ann Burgess; Sidney was the informant, and she was cremated at Washelli on 8 August.'
    ],
    'facts': [
        {'label': 'Born', 'value': '11 September 1898 · Mile End, London, England', 'confidence': 'high'},
        {'label': 'Died', 'value': '4 August 1968 · Seattle, Washington', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Charles Bromes Lipscombe and Sarah Ann Burgess', 'confidence': 'high'},
        {'label': 'Sisters', 'value': 'Florence Maud Lipscombe Bacon (b. 1891) and Winifred Geraldine Lipscombe Fix (b. 1895)', 'confidence': 'high'},
        {'label': 'Arrived U.S.', 'value': '10 April 1907 · Portland, Maine, on the Kensington from Liverpool, aged 8', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Sidney A. Hancock · 6 June 1926 · Seattle, Washington', 'confidence': 'high'},
    ],
    'father': 'H_Charles', 'mother': 'H_Sarah',
    'sources': ['X02', 'X03', 'X20', 'X21', 'X56', 'X58', 'X62', 'X68', 'X70', 'X73'],
    'tags': ['lipscombe', 'mile-end', 'paternal-great-grandmother'],
    'notes': 'Birth registered December quarter 1898 though born 11 September; late registration. Parents and sisters now documented from GRO indexes, censuses, passenger lists and the parents’ and Winifred’s records.'
})

people['H_Winifred'].update({
    'name': 'Winifred Geraldine Lipscombe Fix', 'displayName': 'Winifred Geraldine Lipscombe', 'given': 'Winifred Geraldine', 'surname': 'Lipscombe', 'sex': 'F', 'living': False,
    'generation': 5, 'line': 'hancock', 'confidence': 'high',
    'birth': {'date': '1895', 'display': 'December quarter 1895', 'place': 'Mile End, London, England'},
    'death': {'date': '', 'display': '', 'place': ''},
    'birthPlace': 'Mile End, London, England', 'deathPlace': '',
    'summary': 'Daughter of Charles Bromes Lipscombe and Sarah Ann Burgess, born at Mile End in the December quarter of 1895; emigrated to America in 1907; married Leo Fix in King County in 1926 with her parents as witnesses; almost certainly the witness at Violet and Sidney Hancock’s wedding seven weeks earlier.',
    'story': [
        'Winifred Geraldine Lipscombe was born in Mile End, London, in the December quarter of 1895 (1C 457), the second daughter of Charles Bromes Lipscombe and Sarah Ann Burgess. She appears with her parents and sisters in the 1901 Mile End household and sailed with the family to Portland, Maine, in 1907. In 1910 she travelled with her parents and Violet to England and back via Quebec.',
        'On 25 July 1926 Winifred Geraldine Lipscombe married Leo Fix at Highland Park M.E. Church in King County, Washington. The certificate names the witnesses as Charles Lipscombe and Sarah Anne Lipscombe — her parents — and the officiant as William C. Bowman, the same minister who had married Violet and Sidney Hancock seven weeks earlier. That earlier certificate reads the witness as “Winifred S. Lipscombe” (possibly “G.”); Winifred Geraldine is the only Winifred in this family and is identified as the witness on convergence.'
    ],
    'facts': [
        {'label': 'Born', 'value': 'December quarter 1895 · Mile End, London, England', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Charles Bromes Lipscombe and Sarah Ann Burgess', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Leo Fix · 25 July 1926 · Highland Park M.E. Church, King County, Washington', 'confidence': 'high'},
        {'label': 'Witnesses at her wedding', 'value': 'Charles Lipscombe and Sarah Anne Lipscombe (her parents)', 'confidence': 'high'},
        {'label': 'Witness at Violet’s wedding', 'value': '“Winifred S. Lipscombe,” 6 June 1926 — probably Winifred Geraldine', 'confidence': 'medium-high'},
    ],
    'father': 'H_Charles', 'mother': 'H_Sarah',
    'sources': ['X03', 'X21', 'X58', 'X62', 'X68', 'X70', 'X73'],
    'tags': ['lipscombe', 'mile-end', 'fix'],
    'notes': 'Winifred’s own 1926 marriage certificate names her parents as witnesses, linking the Mile End child to Charles and Sarah directly.'
})

add_person('H_FrederickGeorgeLipscomb', name='Frederick George Lipscomb', displayName='Frederick George Lipscomb', given='Frederick George', surname='Lipscomb', sex='M', living=False,
           generation=6, line='hancock', confidence='high',
           birth={'date': '1837', 'display': 'c. 1837', 'place': 'Shoreditch, London, England'},
           death={'date': '', 'display': 'after 1891', 'place': ''},
           birthPlace='Shoreditch, London, England', deathPlace='',
           summary='Son of John and Mary Ann Lipscomb of Shoreditch; married Mary Ann Wild Law at St Luke, Finsbury, on 28 October 1860; father of Charles Bromes Lipscomb (b. 1869).',
           story=['Frederick George Lipscomb was born about 1837 in Shoreditch, London, the son of John Lipscomb (born about 1808, Norton, Middlesex) and Mary Ann (born about 1807, Spitalfields). In 1851 he was at home with his parents in Shoreditch; in 1861 he was a lodger with Mary Ann at Wimbledon.',
                  'On 28 October 1860 Frederick George Lipscomb married Mary Ann Wild Law at St Luke, Finsbury (Old Street). The marriage index names his father as John and hers as Charles. The 1871 census finds the couple at St Luke with children including Charles, aged one. Frederick appears with Mary Ann in the 1891 census at Shoreditch. His death date has not been found.'],
           facts=[{'label': 'Born', 'value': 'c. 1837 · Shoreditch, London', 'confidence': 'high'},
                  {'label': 'Parents', 'value': 'John Lipscomb (b. c. 1808, Norton, Middlesex) and Mary Ann (b. c. 1807, Spitalfields)', 'confidence': 'medium-high'},
                  {'label': 'Married', 'value': 'Mary Ann Wild Law · 28 October 1860 · St Luke, Finsbury (Old Street), London', 'confidence': 'high'},
                  {'label': 'Child', 'value': 'Charles Bromes Lipscomb, born 30 August 1869', 'confidence': 'high'}],
           father='H_JohnLipscomb', mother='H_MaryAnnLipscombe', sources=['X57', 'X63', 'X64', 'X65', 'X71'],
           tags=['lipscomb', 'london'], notes='Surname appears as Lipscomb and Lipscombe. 1891 census index gives birth 1838.')

add_person('H_MaryAnnLaw', name='Mary Ann Wild Law', displayName='Mary Ann Wild Law', given='Mary Ann Wild', surname='Law', sex='F', living=False,
           generation=6, line='hancock', confidence='high',
           birth={'date': '1836', 'display': 'c. 1836', 'place': 'Wolverhampton, Staffordshire, England'},
           death={'date': '', 'display': 'after 1891', 'place': ''},
           birthPlace='Wolverhampton, Staffordshire, England', deathPlace='',
           summary='Daughter of Charles Law; married Frederick George Lipscomb at St Luke, Finsbury, in 1860; mother of Charles Bromes Lipscomb (b. 1869).',
           story=['Mary Ann Wild Law was born about 1836 at Wolverhampton, Staffordshire, the daughter of Charles Law. She married Frederick George Lipscomb on 28 October 1860 at St Luke, Finsbury (Old Street). The 1871 census places her with Frederick at St Luke, London, with children including Charles, and she appears with Frederick in 1891 at Shoreditch. Her death date and her mother’s name are not yet known.'],
           facts=[{'label': 'Born', 'value': 'c. 1836 · Wolverhampton, Staffordshire', 'confidence': 'high'},
                  {'label': 'Father', 'value': 'Charles Law', 'confidence': 'medium-high'},
                  {'label': 'Married', 'value': 'Frederick George Lipscomb · 28 October 1860 · St Luke, Finsbury, London', 'confidence': 'high'},
                  {'label': 'Child', 'value': 'Charles Bromes Lipscomb, born 30 August 1869', 'confidence': 'high'}],
           father='H_CharlesLaw', sources=['X57', 'X63', 'X64', 'X65', 'X71'],
           tags=['law', 'wolverhampton'], notes='Mother’s name not yet found; father Charles Law named in the 1860 marriage index.')

add_person('H_JohnLipscomb', name='John Lipscomb', displayName='John Lipscomb', given='John', surname='Lipscomb', sex='M', living=False,
           generation=7, line='hancock', confidence='medium-high',
           birth={'date': '1808', 'display': 'c. 1808', 'place': 'Norton, Middlesex, England'},
           death={'date': '', 'display': '', 'place': ''},
           birthPlace='Norton, Middlesex, England', deathPlace='',
           summary='Shoreditch resident, born about 1808 at Norton, Middlesex; married Mary Ann (born about 1807 at Spitalfields); father of Frederick George Lipscomb.',
           story=['John Lipscomb was born about 1808 at Norton, Middlesex. The 1851 census finds him at Shoreditch with his wife Mary Ann, born about 1807 at Spitalfields, and their son Frederick, then about 13. His marriage record and parents have not yet been found.'],
           facts=[{'label': 'Born', 'value': 'c. 1808 · Norton, Middlesex', 'confidence': 'medium-high'},
                  {'label': 'Wife', 'value': 'Mary Ann (b. c. 1807, Spitalfields)', 'confidence': 'medium-high'},
                  {'label': 'Child', 'value': 'Frederick George Lipscomb, b. c. 1837', 'confidence': 'medium-high'}],
           sources=['X64', 'X65'], tags=['lipscomb', 'shoreditch'], notes='From the 1851 census index and son’s 1860 marriage record.')

add_person('H_MaryAnnLipscombe', name='Mary Ann Lipscombe', displayName='Mary Ann Lipscombe', given='Mary Ann', surname='Lipscombe', sex='F', living=False,
           generation=7, line='hancock', confidence='medium-high',
           birth={'date': '1807', 'display': 'c. 1807', 'place': 'Spitalfields, London, England'},
           death={'date': '', 'display': '', 'place': ''},
           birthPlace='Spitalfields, London, England', deathPlace='',
           summary='Born about 1807 at Spitalfields; wife of John Lipscomb of Shoreditch and mother of Frederick George Lipscomb. Maiden name unknown.',
           story=['Mary Ann was born about 1807 at Spitalfields. The 1851 census records her at Shoreditch with her husband John Lipscomb and son Frederick. Her maiden name and parents are not yet known.'],
           facts=[{'label': 'Born', 'value': 'c. 1807 · Spitalfields, London', 'confidence': 'medium-high'},
                  {'label': 'Maiden name', 'value': 'Unknown', 'confidence': 'open'},
                  {'label': 'Child', 'value': 'Frederick George Lipscomb, b. c. 1837', 'confidence': 'medium-high'}],
           sources=['X64'], tags=['lipscomb', 'spitalfields'], notes='1851 census only; maiden name not found.')

add_person('H_CharlesLaw', name='Charles Law', displayName='Charles Law', given='Charles', surname='Law', sex='M', living=False,
           generation=7, line='hancock', confidence='medium-high',
           birth={'date': '', 'display': '', 'place': ''}, death={'date': '', 'display': '', 'place': ''},
           summary='Father of Mary Ann Wild Law, named in the index of her 1860 marriage to Frederick George Lipscomb at St Luke, Finsbury. Otherwise unidentified.',
           story=['Charles Law is named as Mary Ann Wild Law’s father in the London parish marriage index for her 1860 wedding at St Luke, Finsbury. His dates, occupation, wife and parents have not been found.'],
           facts=[{'label': 'Child', 'value': 'Mary Ann Wild Law (b. c. 1836, Wolverhampton)', 'confidence': 'medium-high'},
                  {'label': 'Dates', 'value': 'Unknown', 'confidence': 'open'}],
           sources=['X65'], tags=['law'], notes='Named only as father in the 1860 marriage index.')

add_person('H_WilliamBurgess', name='William Burgess', displayName='William Burgess', given='William', surname='Burgess', sex='M', living=False,
           generation=6, line='hancock', confidence='high',
           birth={'date': '1845', 'display': 'c. 1845–1848', 'place': 'Bristol, England'},
           death={'date': '', 'display': 'after 1901', 'place': ''},
           birthPlace='Bristol, England', deathPlace='',
           summary='Bristol-born husband of Edith Short and father of Sarah Ann Burgess; recorded as William Henry Burgess on Sarah’s 1890 marriage index and probably the William Dawe Burgess who married Edith Short at Clifton in 1871. The full name is unresolved.',
           story=['William Burgess was born at Bristol about 1845–1848 and married Edith Short. A marriage index entry for William Dawe Burgess and Edith Short at Clifton in the June quarter of 1871 comes about ten months after Sarah Ann’s birth on 22 August 1870, consistent with a pre-marital birth followed by the parents’ marriage. Sarah’s 1890 marriage index, however, names her father as William Henry Burgess.',
                  'The 1891 census records William (born about 1848, Bristol) and Edith (born about 1846, Bristol) at Stratford Le Bow, London, with children Robert, Blanche, Albert and Percy; in 1901 they were still at St Mary Stratford Bow. The two families lived close to Charles and Sarah Lipscombe in Bow in 1891. A FreeCEN candidate — William J. Burgess, born Bristol about 1847, son of James and Ann Burgess of Cherry Lane, Bristol St James — is not merged because neither “Dawe” nor “Henry” is proved.',
                  'William’s own parents, death and the resolution of William Henry versus William Dawe remain open.'],
           facts=[{'label': 'Born', 'value': 'c. 1845–1848 · Bristol, England', 'confidence': 'medium-high'},
                  {'label': 'Name variants', 'value': 'William Burgess (1945 death certificate); William Henry Burgess (1890 marriage index); William Dawe Burgess (1871 Clifton marriage index) — unresolved', 'confidence': 'medium'},
                  {'label': 'Married', 'value': 'Edith Short · probably Clifton, Bristol, June quarter 1871', 'confidence': 'medium-high'},
                  {'label': 'Child', 'value': 'Sarah Ann Burgess, b. 22 August 1870, Bristol', 'confidence': 'high'},
                  {'label': 'Parents', 'value': 'Not proved; William J. Burgess of James and Ann (Bristol) is an unmerged candidate', 'confidence': 'open'}],
           sources=['X66', 'X72'], tags=['burgess', 'bristol'], notes='Full forename conflict kept visible: William Henry vs William Dawe; middle name not resolved.')

add_person('H_EdithShort', name='Edith Short', displayName='Edith Short', given='Edith', surname='Short', sex='F', living=False,
           generation=6, line='hancock', confidence='high',
           birth={'date': '1844', 'display': 'c. 1844–1846', 'place': 'Bristol, England'},
           death={'date': '', 'display': 'after 1901', 'place': ''},
           birthPlace='Bristol, England', deathPlace='',
           summary='Bristol-born wife of William Burgess and mother of Sarah Ann Burgess; named on Sarah’s 1945 death certificate and matched to the 1871 Clifton marriage of William Dawe Burgess and Edith Short.',
           story=['Edith Short was born at Bristol about 1844–1846. Her daughter Sarah Ann Burgess’s 1945 death certificate names her as Edith Short, born in England. She married William Burgess (recorded as William Dawe on the 1871 Clifton marriage index) and lived with him at Stratford Le Bow, London, in 1891 and 1901. Her parents and death date have not been found.'],
           facts=[{'label': 'Born', 'value': 'c. 1844–1846 · Bristol, England', 'confidence': 'medium-high'},
                  {'label': 'Married', 'value': 'William Burgess (William Dawe on the 1871 index) · Clifton, June quarter 1871', 'confidence': 'medium-high'},
                  {'label': 'Child', 'value': 'Sarah Ann Burgess, b. 22 August 1870, Bristol', 'confidence': 'high'},
                  {'label': 'Parents', 'value': 'Not yet identified', 'confidence': 'open'}],
           sources=['X66', 'X72'], tags=['short', 'bristol'], notes='Named on daughter’s death certificate; marriage identified through FreeBMD index.')

add_person('H_FlorenceMaud', name='Florence Maud Lipscombe Bacon', displayName='Florence Maud Lipscombe', given='Florence Maud', surname='Lipscombe', sex='F', living=False,
           generation=5, line='hancock', confidence='high',
           birth={'date': '1891', 'display': 'September quarter 1891', 'place': 'Poplar, London, England'},
           death={'date': '', 'display': '', 'place': ''},
           birthPlace='Poplar, London, England', deathPlace='',
           summary='Eldest daughter of Charles Bromes Lipscombe and Sarah Ann Burgess, born at Poplar in the September quarter of 1891; emigrated with the family in 1907; married S. E. Bacon in Kitsap County, Washington, on 17 February 1917.',
           story=['Florence Maud Lipscombe was born in Poplar, London, in the September quarter of 1891 (1C 565), the eldest daughter of Charles Bromes Lipscombe and Sarah Ann Burgess. She appears at Mile End in 1901, aged nine, and sailed with her parents and sisters from England to Portland, Maine, in April 1907.',
                  'On 17 February 1917 Florence Lipscombe married S. E. Bacon at Orchard, Kitsap County, Washington. Both gave their residence as King County, and the certificate was filed on 23 March 1917. She is not on the 1910 census household in Seattle or on the 1910 trip lists; her later life has not been traced.'],
           facts=[{'label': 'Born', 'value': 'September quarter 1891 · Poplar, London, England', 'confidence': 'high'},
                  {'label': 'Parents', 'value': 'Charles Bromes Lipscombe and Sarah Ann Burgess', 'confidence': 'high'},
                  {'label': 'Married', 'value': 'S. E. Bacon · 17 February 1917 · Orchard, Kitsap County, Washington', 'confidence': 'high'},
                  {'label': 'Arrived U.S.', 'value': '10 April 1907 · Portland, Maine, on the Kensington', 'confidence': 'high'}],
           father='H_Charles', mother='H_Sarah', sources=['X58', 'X62', 'X68', 'X74'],
           tags=['lipscombe', 'poplar', 'bacon'], notes='Marriage certificate gives initials only for the groom; later life not traced.')

# ---------------------------------------------------------------------------
# 4. Morton / Goldstein / Jakubowitz updates and new people
# ---------------------------------------------------------------------------
people['M_Israel'].update({
    'name': 'Israel Goldstein (Goldsztaejn)', 'displayName': 'Israel Goldstein', 'given': 'Israel', 'surname': 'Goldstein', 'sex': 'M', 'living': False,
    'generation': 5, 'line': 'morton', 'confidence': 'high',
    'birth': {'date': '1873-09-10', 'display': '10 September 1873', 'place': 'Piotrków Trybunalski, Poland'},
    'death': {'date': '1943-09-14', 'display': '14 September 1943', 'place': 'Detroit, Michigan'},
    'birthPlace': 'Piotrków Trybunalski, Poland', 'deathPlace': 'Detroit, Wayne County, Michigan',
    'summary': 'Born Israel Goldsztaejn in Piotrków Trybunalski on 10 September 1873, son of Moshe Aaron and Sarah Goldstein; married Hannah Jakubowicz in 1901; raised eight children in the Częstochowa area, three of whom became Morton and one Gould; died in Detroit on 14 September 1943.',
    'story': [
        'Israel Goldstein — born Israel Goldsztaejn — was born on 10 September 1873 in Piotrków Trybunalski, Poland, the son of Moshe Aaron and Sarah Goldstein. His gravestone reads “Beloved Father / Israel Goldstein / Sept. 14, 1943 – Age 70,” with the Hebrew Yisrael bar Moshe Aharon, and the Michigan death index names his parents as Moses Aaron and Sarah. JRI-Poland indexes his birth as GOLDSZTEJN, Izrael, 1873, act 97. The death index’s birth year of 1879 is an error.',
        'He married Hannah Jakubowicz in 1901. Their eight children were born in the Częstochowa area: Jonas, Arthur, Seymour, David, Herman, Rose, Carl and Morris. The 1930 census finds Israel and Hannah in Detroit (indexed as Isadel and Anna Goldstien) with their sons David, Herman, Carl and Morris and daughter Rose; David is recorded as “Morton” while the rest of the household is Goldstien. Ten years later Israel and Hannah are still in Detroit with Carl and Morris.',
        'In America three sons took the name Morton, one took Gould, and three kept Goldstein. The family’s use of Morton began before the Nazi era: David filed a naturalization declaration as “Morton David Goldstein” in 1926 and was recorded as David Morton in 1930. Israel himself may have reached North America ahead of the family: a Canadian passenger index entry for “Israel Goldestein,” born about 1872, arriving at Montreal on 19 December 1920, is a possible record, but the image is paywalled and the identity is not proved.',
        'He died on 14 September 1943 in Detroit and is buried at Clover Hill Park Cemetery, Birmingham, Michigan. No Holocaust victim has been proved to be his relative; the unlinked candidate clusters found in Yad Vashem’s database are recorded in the research notes only.'
    ],
    'facts': [
        {'label': 'Born', 'value': '10 September 1873 · Piotrków Trybunalski, Poland (JRI-Poland birth act 97; gravestone age 70; death index 1879 is an error)', 'confidence': 'high'},
        {'label': 'Born name', 'value': 'Israel Goldsztaejn', 'confidence': 'high'},
        {'label': 'Died', 'value': '14 September 1943 · Detroit, Michigan', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Moshe Aaron Goldstein and Sarah (maiden name unknown)', 'confidence': 'high'},
        {'label': 'Wife', 'value': 'Hannah Jakubowicz (Jacobs) · married 1901', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Eight: Jonas, Arthur, Seymour, David, Herman, Rose, Carl and Morris', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan; Hebrew: Yisrael bar Moshe Aharon', 'confidence': 'high'},
        {'label': 'Emigration', 'value': 'Possible Canadian arrival as “Israel Goldestein,” Montreal, 19 December 1920 — unconfirmed', 'confidence': 'low'},
    ],
    'father': 'M_MosheAharon', 'mother': 'M_SarahG',
    'sources': ['X32', 'X33', 'X37', 'X38', 'X78', 'X80', 'X83', 'X85', 'X86', 'X87'],
    'tags': ['morton', 'goldstein', 'polish-jewish', 'maternal-great-great-grandfather'],
    'notes': 'Find a Grave 233695715; Hebrew name Yisrael bar Moshe Aharon. Birth 1873 confirmed by gravestone age, death index parents and JRI-Poland act 97. Canadian arrival is a candidate only.'
})

people['M_HannahG'].update({
    'name': 'Hannah Jakubowicz (Jacobs) Goldstein', 'displayName': 'Hannah Jacobs Goldstein', 'given': 'Hannah', 'surname': 'Jacobs Goldstein', 'sex': 'F', 'living': False,
    'generation': 5, 'line': 'morton', 'confidence': 'high',
    'birth': {'date': '1883-07-10', 'display': '10 July 1883', 'place': 'Kraszewice, Poland'},
    'death': {'date': '1940-05-19', 'display': '19 May 1940', 'place': 'Detroit, Michigan'},
    'birthPlace': 'Kraszewice, Poland', 'deathPlace': 'Detroit, Wayne County, Michigan',
    'summary': 'Born Chana Jakubowicz on 10 July 1883 in Kraszewice, Poland, daughter of Mordechai David and Rose Jakubowicz; emigrated with her children on the S.S. Finland in 1921; wife of Israel Goldstein; mother of eight; probably the sister of Abraham Jakubowitz; died in Detroit on 19 May 1940.',
    'story': [
        'Hannah — Chana in Hebrew — was born on 10 July 1883 in Kraszewice, Poland, the daughter of Mordechai David and Rose Jakubowicz. Her gravestone at Clover Hill Park Cemetery reads “Beloved Mother / Hannah Goldstein / May 19, 1940 – Age 62,” with the Hebrew Chana bat Mordechai David (“Hannah daughter of Mordechai David”). The Michigan death index (as Anna Goldstein) gives her birth as 10 July 1883, her death as 19 May 1940 in Detroit, and her parents as David and Rose.',
        'She married Israel Goldstein in 1901 and bore eight children. On 13 June 1921 she arrived at Ellis Island aboard the S.S. Finland with all eight children, from Antwerp via Southampton, as Chana, Abram, Szyja, Mordka, Chaim, Sura, Kopel, Moszek and Jonas Goldstein — the manifest names behind Arthur, Seymour, David, Herman, Rose, Carl, Morris and Jonas. The manifest gives her age as 42 (born about 1879), which conflicts with her known 1883 birth date; 1883 is kept.',
        'Her father’s Hebrew name, Mordechai David, is the same as that on the gravestone of Abraham Jakubowitz, Goldie’s father. The Michigan death indexes give both mothers as Rose (Hannah’s as David and Rose; Abraham’s as Morris and Rose). The shared names, region and Detroit destination make Hannah and Abraham probably brother and sister — which would make their children David Morton and Goldie Jakubowitz first cousins. No single record states the sibling relationship; it is rated probable (medium-high).',
        'The 1930 census finds Hannah (indexed Anna Goldstien) in Detroit with Israel and five of the children, and in 1940 with Israel, Carl and Morris. She died on 19 May 1940 and is buried at Clover Hill Park Cemetery, Birmingham, Michigan.'
    ],
    'facts': [
        {'label': 'Born', 'value': '10 July 1883 · Kraszewice, Poland', 'confidence': 'high'},
        {'label': 'Died', 'value': '19 May 1940 · Detroit, Michigan', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Mordechai David and Rose Jakubowicz (probable; Hebrew stone and Michigan death index)', 'confidence': 'medium-high'},
        {'label': 'Husband', 'value': 'Israel Goldstein · married 1901', 'confidence': 'medium-high'},
        {'label': 'Children', 'value': 'Eight: Jonas, Arthur, Seymour, David, Herman, Rose, Carl and Morris', 'confidence': 'high'},
        {'label': 'Emigration', 'value': 'S.S. Finland, arrived 13 June 1921, with all eight children (manifest “Chana Goldstein,” age 42)', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan; Hebrew: Chana bat Mordechai David', 'confidence': 'high'},
        {'label': 'Sibling', 'value': 'Probably sister of Abraham Jakubowitz (both children of Mordechai David and Rose)', 'confidence': 'medium-high'},
    ],
    'father': 'M_MordechaiDavid', 'mother': 'M_RoseJak',
    'sources': ['X32', 'X33', 'X37', 'X38', 'X75', 'X76', 'X78', 'X80', 'X83', 'X85', 'X88'],
    'tags': ['morton', 'goldstein', 'jakubowicz', 'polish-jewish', 'maternal-great-great-grandmother'],
    'notes': 'Find a Grave 233695706. Hebrew name Chana bat Mordechai David; mother Rose from Michigan death index. Probable sister of Abraham Jakubowitz; the sibling link is an inference from three records, not a direct statement.'
})

people['M_Abraham'].update({
    'name': 'Abraham Jakubowitz', 'displayName': 'Abraham Jakubowitz', 'given': 'Abraham', 'surname': 'Jakubowitz', 'sex': 'M', 'living': False,
    'generation': 5, 'line': 'morton', 'confidence': 'high',
    'birth': {'date': '1878-11-15', 'display': '15 November 1878 (death index: 15 December 1878)', 'place': 'Niedośpielin, Poland'},
    'death': {'date': '1948-08-22', 'display': '22 August 1948 (death index: 21 August 1948)', 'place': 'Detroit, Michigan'},
    'birthPlace': 'Niedośpielin, Poland', 'deathPlace': 'Detroit, Wayne County, Michigan',
    'summary': 'Born in Niedośpielin, Poland, in 1878, son of Mordechai David and Rose Jakubowitz; married Dora Zyslja Birencholc at Szczekociny in 1900 (act 12); father of Goldie Jakubowitz Morton and five other children; probably the brother of Hannah Goldstein; died in Detroit on 22 August 1948.',
    'story': [
        'Abraham Jakubowitz was born on 15 November 1878 in Niedośpielin, Poland (the Michigan death index gives 15 December 1878), the son of Mordechai David and Rose Jakubowicz. His Hebrew gravestone reads Avraham ben R’ Mordechai David, “Abraham son of Rabbi Mordechai David”; the death index (which anglicizes Mordechai as Morris) gives his parents as Morris and Rose.',
        'In 1900 he married Dora Zyslja Birencholc at Szczekociny; JRI-Poland indexes the marriage as act 12, naming Abram Jakubowicz and Dwojra Zysla Birencholc. Their six children were Samuel and Alfred Jacobs, Rose Mankoff, Goldie Morton, Sarah Davis and Mollie Gelberg. The family lived for a time in Toronto, where Goldie was born in 1910, and settled in Detroit.',
        'Abraham’s father, Mordechai David, is the same father named on the gravestone of Hannah Goldstein, and the Michigan death indexes give both mothers as Rose. Hannah and Abraham were therefore probably brother and sister, making their children David Morton and Goldie Jakubowitz first cousins before they married each other in 1932. No record explicitly calls Hannah Abraham’s sister; the link is rated probable (medium-high).',
        'Abraham died on 22 August 1948 in Detroit and is buried with Dora at Machpelah Cemetery, Ferndale, Michigan. The Hebrew date on the stone, 15 Av 5708, corresponds to about 20 August 1948; the sources vary by a day or two.'
    ],
    'facts': [
        {'label': 'Born', 'value': '15 November 1878 · Niedośpielin, Poland (death index: 15 December 1878)', 'confidence': 'high'},
        {'label': 'Died', 'value': '22 August 1948 · Detroit, Michigan (death index: 21 August 1948)', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Mordechai David and Rose Jakubowicz (probable)', 'confidence': 'medium-high'},
        {'label': 'Hebrew name', 'value': 'Avraham ben R’ Mordechai David', 'confidence': 'high'},
        {'label': 'Wife', 'value': 'Dora Zyslja Birencholc · married 1900 at Szczekociny (JRI-Poland act 12)', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Machpelah Cemetery, Ferndale, Michigan (joint stone with Dora)', 'confidence': 'high'},
        {'label': 'Sibling', 'value': 'Probably brother of Hannah Goldstein (both children of Mordechai David and Rose)', 'confidence': 'medium-high'},
    ],
    'father': 'M_MordechaiDavid', 'mother': 'M_RoseJak',
    'sources': ['X33', 'X38', 'X75', 'X83', 'X84', 'X85', 'X86', 'X88'],
    'tags': ['morton', 'jakubowitz', 'polish-jewish', 'maternal-great-great-grandfather'],
    'notes': 'Find a Grave 51688133; Hebrew inscription Avraham ben R’ Mordechai David. Death index parents “Morris, Rose” = Mordechai and Rose. Probable brother of Hannah Goldstein.'
})

people['M_Dora'].update({
    'name': 'Dora Zyslja Birencholc Jakubowitz', 'displayName': 'Dora Zyslja Birencholc Jakubowitz', 'given': 'Dora Zyslja', 'surname': 'Birencholc Jakubowitz', 'sex': 'F', 'living': False,
    'generation': 5, 'line': 'morton', 'confidence': 'high',
    'birth': {'date': '1876-05-29', 'display': '29 May 1876 (gravestone says 1878)', 'place': 'Szczekociny, Poland'},
    'death': {'date': '1964-08-12', 'display': '12 August 1964', 'place': 'Detroit, Michigan'},
    'birthPlace': 'Szczekociny, Poland', 'deathPlace': 'Detroit, Wayne County, Michigan',
    'summary': 'Born Dwojra Zyslja Birencholc in Szczekociny on 29 May 1876 (JRI-Poland birth act 50), daughter of Yisrael Baruch Birencholc; married Abraham Jakubowitz at Szczekociny in 1900; mother of six, including Goldie Jakubowitz Morton; died in Detroit on 12 August 1964.',
    'story': [
        'Dora Zyslja Birencholc was born on 29 May 1876 in Szczekociny, Poland, the daughter of Yisrael Baruch Birencholc. JRI-Poland indexes her birth as BIRENCHOLC, Dwojra Zyslja, 1876, act 50 (film 1199734). Her joint gravestone with Abraham reads “Beloved Mother / Dora / 1878–1964,” with the Hebrew Dvora Zisl bat R’ Yisrael Baruch; the stone’s year 1878 is treated as an engraving error because the birth index and the memorial date both give 1876. Her mother is not named in the index or on the stone.',
        'In 1900 she married Abraham Jakubowitz at Szczekociny; JRI-Poland indexes the marriage as act 12. They had six children: Samuel and Alfred Jacobs, Rose Mankoff, Goldie Morton, Sarah Davis and Mollie Gelberg. The family lived for a time in Toronto, where Goldie was born in 1910, and settled in Detroit.',
        'Her father’s name, Yisrael Baruch, is echoed by a Częstochowa Birenholc family of Baruch and Mindl whose three sons were murdered in the Holocaust, and by a Boruch Birencholc born at Szczekociny in 1876 (JRI-Poland act 22). Those are unlinked research leads only: no record shows that Baruch of Częstochowa was Dora’s brother.',
        'Dora died on 12 August 1964 in Detroit and is buried with Abraham at Machpelah Cemetery, Ferndale, Michigan.'
    ],
    'facts': [
        {'label': 'Born', 'value': '29 May 1876 · Szczekociny, Poland (JRI-Poland birth act 50; gravestone 1878 is treated as an error)', 'confidence': 'high'},
        {'label': 'Died', 'value': '12 August 1964 · Detroit, Michigan', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Yisrael Baruch Birencholc and an unknown mother', 'confidence': 'medium-high'},
        {'label': 'Hebrew name', 'value': 'Dvora Zisl bat R’ Yisrael Baruch', 'confidence': 'high'},
        {'label': 'Husband', 'value': 'Abraham Jakubowitz · married 1900 at Szczekociny (JRI-Poland act 12)', 'confidence': 'high'},
        {'label': 'Burial', 'value': 'Machpelah Cemetery, Ferndale, Michigan (joint stone with Abraham)', 'confidence': 'high'},
    ],
    'father': 'M_YisraelBaruch', 'mother': None,
    'sources': ['X33', 'X38', 'X84', 'X85', 'X86', 'X88'],
    'tags': ['morton', 'birencholc', 'polish-jewish', 'maternal-great-great-grandmother'],
    'notes': 'Find a Grave 51688138 (same joint stone as 51688133). Father Yisrael Baruch; mother unknown. Stone year 1878 conflicts with birth index 1876; 1876 kept.',
    'parentNotes': [{'name': 'Not yet identified', 'role': 'Mother', 'note': 'Dora’s mother is not named in the JRI-Poland birth index or on her gravestone. A Częstochowa Birenholc cluster with a son Baruch is an unlinked lead only, not family.', 'confidence': 'open'}]
})

people['M_David'].update({
    'name': 'Dr. David G. Morton', 'displayName': 'Dr. David G. Morton', 'given': 'David G.', 'surname': 'Morton', 'sex': 'M', 'living': False,
    'generation': 4, 'line': 'morton', 'confidence': 'medium-high',
    'birth': {'date': '1907-11-15', 'display': '15 November 1907', 'place': 'Częstochowa, Poland'},
    'death': {'date': '1987-12-08', 'display': '8 December 1987', 'place': 'Boca Raton, Florida'},
    'birthPlace': 'Częstochowa, Poland', 'deathPlace': 'Boca Raton, Palm Beach County, Florida',
    'summary': 'Physician; born David G. Goldstein (Mordka) in Częstochowa on 15 November 1907, son of Israel and Hannah Goldstein; arrived at Ellis Island on 13 June 1921; filed as Morton David Goldstein in 1926; married Goldie Jakubowitz in Windsor, Ontario, on 16 August 1932; father of Carl, Marian and Hannah; died in Boca Raton in 1987.',
    'story': [
        'David G. Morton was born on 15 November 1907 in Częstochowa, Poland, the son of Israel Goldsztaejn (Goldstein) and Hannah Jakubowicz (Jacobs). On 13 June 1921 he arrived at Ellis Island aboard the S.S. Finland from Antwerp via Southampton as Mordka Goldstein, aged 14, with his mother and seven siblings; the manifest’s names and ages map to the eight children, and Mordka is the Yiddish form of his Hebrew name Mordechai David. His father Israel was not on the page; a Canadian index entry for an “Israel Goldestein” arriving at Montreal on 19 December 1920 is a possible record of the father’s earlier journey, but unconfirmed.',
        'In Detroit David studied medicine and became a physician. On 28 June 1926 he filed a Declaration of Intention as “Morton David Goldstein” in Detroit; a separate 1937 index row for David Goldstein is probably his later petition or oath but has not been confirmed. The 1930 census lists him, single, in his parents’ Detroit household: the rest of the family is indexed as Goldstien, but David is entered as “Morton.” The adoption of the name Morton therefore began before 1926 and was in use by 1930, years before the Nazi era; the archives do not support dating the name change to the Holocaust.',
        'On 16 August 1932 “David Morton” married “Goldye Jakubowitz” in Windsor, Essex County, Ontario, across the river from Detroit. Goldie was born in Toronto on 9 March 1910 to Abraham Jakubowitz and Dora Zyslja Birencholc, Polish Jews who had married at Szczekociny in 1900. The 1940 census finds David and Goldie in Detroit with Carl and Marion; in 1950 the family is at 18317 Sorrento, David aged 42, a physician born in Poland, with Goldie, Carl, Marian and Hannah. A 1949 Detroit church dedication booklet lists “Dr. David G. Morton, M.D.” at 16901 West McNichols.',
        'David’s mother Hannah and Goldie’s father Abraham were probably siblings: their gravestones name the same father, Mordechai David, and the Michigan death indexes give both mothers as Rose. That would make David and Goldie first cousins. The sibling link is an inference from those records rather than an explicit statement, and is rated probable (medium-high).',
        'David and his brothers Seymour and Morris became Morton, his brother Arthur became Gould, and Jonas, Herman and Carl kept Goldstein. He died on 8 December 1987 in Boca Raton, Florida, and is buried at Clover Hill Park Cemetery, Birmingham, Michigan, under a stone reading “David G. Morton M.D., Nov. 15 1907 – Dec. 8 1987.”'
    ],
    'facts': [
        {'label': 'Born', 'value': '15 November 1907 · Częstochowa, Poland', 'confidence': 'high'},
        {'label': 'Birth name', 'value': 'Mordka (Mordechai David) Goldstein', 'confidence': 'high'},
        {'label': 'Died', 'value': '8 December 1987 · Boca Raton, Florida', 'confidence': 'high'},
        {'label': 'Occupation', 'value': 'Physician (Detroit)', 'confidence': 'high'},
        {'label': 'Arrived U.S.', 'value': '13 June 1921 · Ellis Island, S.S. Finland, as Mordka Goldstein, age 14', 'confidence': 'high'},
        {'label': 'Naturalization', 'value': 'Declaration of Intention 28 June 1926, Detroit, as Morton David Goldstein; later petition unconfirmed', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Goldie Jakubowitz · 16 August 1932 · Windsor, Essex County, Ontario', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz (Jacobs)', 'confidence': 'high'},
        {'label': 'Cousins', 'value': 'Probably first cousins: his mother Hannah and Goldie’s father Abraham were probably siblings', 'confidence': 'medium-high'},
        {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'high'},
    ],
    'father': 'M_Israel', 'mother': 'M_HannahG',
    'sources': ['X31', 'X32', 'X33', 'X35', 'X37', 'X38', 'X75', 'X77', 'X78', 'X79', 'X81', 'X82', 'X85', 'X87'],
    'tags': ['morton', 'goldstein', 'physician', 'maternal-great-grandfather'],
    'notes': 'Arrival 13 June 1921 confirmed by S.S. Finland manifest cluster and detail; naturalization declaration 28 June 1926; Ontario marriage 16 Aug 1932; 1930/1940 census index; gravestone. Name change began before the Nazi era; probability of first-cousin marriage kept labeled medium-high.'
})

people['M_Goldie'].update({
    'name': 'Goldie Jakubowitz Morton', 'displayName': 'Goldie Jakubowitz Morton', 'given': 'Goldie', 'surname': 'Jakubowitz Morton', 'sex': 'F', 'living': False,
    'generation': 4, 'line': 'morton', 'confidence': 'medium-high',
    'birth': {'date': '1910-03-09', 'display': '9 March 1910', 'place': 'Toronto, Ontario, Canada'},
    'death': {'date': '1971-06-08', 'display': '8 June 1971', 'place': 'Southfield, Michigan'},
    'birthPlace': 'Toronto, Ontario, Canada (memorial and gravestone; censuses say Michigan)', 'deathPlace': 'Southfield, Oakland County, Michigan',
    'summary': 'Toronto-born daughter of Polish-Jewish immigrants Abraham Jakubowitz and Dora Zyslja Birencholc; married Dr. David G. Morton in Windsor, Ontario, on 16 August 1932; mother of Carl, Marian and Hannah; died in Southfield, Michigan, on 8 June 1971.',
    'story': [
        'Goldie Jakubowitz was born on 9 March 1910 in Toronto, Ontario, the daughter of Abraham Jakubowitz and Dora Zyslja Birencholc, Polish Jews who married at Szczekociny in 1900. Her siblings were Samuel and Alfred Jacobs, Rose Mankoff, Sarah Davis and Mollie Gelberg. Her gravestone gives Toronto, and her memorial gives the date 9 March 1910; the 1940 and 1950 censuses both say she was born in Michigan. Toronto stands as the better-supported birthplace, with the census conflict kept visible. Her birth was not found in the Ontario birth index searched.',
        'She married Dr. David G. Morton on 16 August 1932 in Windsor, Essex County, Ontario, across the Detroit River; the Ontario marriage index records the couple as “David Morton” and “Goldye Jakubowitz.” No 1930 census entry for Goldie has been found. The 1940 census records David and Goldie in Detroit with Carl and Marion, and the 1950 census the household at 18317 Sorrento with Carl, Marian and Hannah.',
        'Goldie’s father Abraham and David’s mother Hannah were probably siblings, both children of Mordechai David and Rose Jakubowicz, which would make Goldie and David first cousins. The link rests on the Hebrew names on their gravestones and the matching mothers’ names in the Michigan death indexes; no record states it directly, and it is rated medium-high.',
        'She died on 8 June 1971 in Southfield, Michigan, aged 61, and is buried at Clover Hill Park Cemetery, Birmingham, under a stone reading “Beloved wife and mother — Goldie Morton, March 9, 1910 – June 8, 1971.”'
    ],
    'facts': [
        {'label': 'Born', 'value': '9 March 1910 · Toronto, Ontario (memorial and gravestone; 1940 and 1950 censuses say Michigan — conflict kept)', 'confidence': 'medium-high'},
        {'label': 'Died', 'value': '8 June 1971 · Southfield, Michigan', 'confidence': 'high'},
        {'label': 'Parents', 'value': 'Abraham Jakubowitz and Dora Zyslja Birencholc', 'confidence': 'high'},
        {'label': 'Married', 'value': 'Dr. David G. Morton · 16 August 1932 · Windsor, Essex County, Ontario', 'confidence': 'high'},
        {'label': 'Cousins', 'value': 'Probably first cousins: her father Abraham and David’s mother Hannah were probably siblings', 'confidence': 'medium-high'},
        {'label': 'Burial', 'value': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'confidence': 'high'},
    ],
    'father': 'M_Abraham', 'mother': 'M_Dora',
    'sources': ['X31', 'X32', 'X33', 'X38', 'X79', 'X81', 'X84', 'X85'],
    'tags': ['morton', 'jakubowitz', 'maternal-grandmother'],
    'notes': 'Toronto (memorial/gravestone) vs Michigan (1940/1950 censuses) conflict kept visible; Toronto accepted. Marriage 16 Aug 1932 Windsor, Ontario documented by index; first-cousin link probable (medium-high).'
})

add_person('M_MosheAharon', name='Moshe Aaron Goldstein', displayName='Moshe Aaron Goldstein', given='Moshe Aaron', surname='Goldstein', sex='M', living=False,
           generation=6, line='morton', confidence='medium-high',
           birth={'date': '', 'display': '', 'place': ''}, death={'date': '', 'display': '', 'place': ''},
           summary='Father of Israel Goldstein (Goldsztaejn), named on Israel’s gravestone as Moshe Aaron (Yisrael bar Moshe Aharon) and in the Michigan death index as Moses Aaron; husband of Sarah. Dates and parents unknown.',
           story=['Moshe Aaron Goldstein is named as Israel Goldstein’s father in the Hebrew inscription on Israel’s gravestone — Yisrael bar Moshe Aharon, “Israel son of Moses Aaron” — and in the Michigan death index, which gives Israel’s parents as “Moses Aaron, Sarah.” His own dates, parents and occupation have not been found.'],
           facts=[{'label': 'Name', 'value': 'Moshe Aaron (Moses Aaron) Goldstein', 'confidence': 'medium-high'},
                  {'label': 'Wife', 'value': 'Sarah (maiden name unknown)', 'confidence': 'medium-high'},
                  {'label': 'Child', 'value': 'Israel Goldstein (Goldsztaejn), b. 1873 Piotrków Trybunalski', 'confidence': 'medium-high'},
                  {'label': 'Dates', 'value': 'Unknown', 'confidence': 'open'}],
           sources=['X83', 'X85', 'X86'], tags=['goldstein', 'polish-jewish'], notes='Named on son’s gravestone and in his death index entry.')

add_person('M_SarahG', name='Sarah Goldstein', displayName='Sarah Goldstein', given='Sarah', surname='Goldstein', sex='F', living=False,
           generation=6, line='morton', confidence='medium-high',
           birth={'date': '', 'display': '', 'place': ''}, death={'date': '', 'display': '', 'place': ''},
           summary='Mother of Israel Goldstein (Goldsztaejn), named as Sarah in the Michigan death index; wife of Moshe Aaron Goldstein. Maiden name and dates unknown.',
           story=['Sarah is named as Israel Goldstein’s mother in the Michigan death index (“Moses Aaron, Sarah”). Her maiden name, parents and dates are unknown; she is linked to Moshe Aaron as Israel’s parents on that index and the Hebrew inscription on Israel’s stone.'],
           facts=[{'label': 'Name', 'value': 'Sarah Goldstein', 'confidence': 'medium-high'},
                  {'label': 'Husband', 'value': 'Moshe Aaron Goldstein', 'confidence': 'medium-high'},
                  {'label': 'Child', 'value': 'Israel Goldstein (Goldsztaejn), b. 1873 Piotrków Trybunalski', 'confidence': 'medium-high'},
                  {'label': 'Maiden name', 'value': 'Unknown', 'confidence': 'open'}],
           sources=['X83', 'X85'], tags=['goldstein', 'polish-jewish'], notes='Surname Goldstein assumed from husband and son; maiden name unknown.')

add_person('M_MordechaiDavid', name='Mordechai David Jakubowicz', displayName='Mordechai David Jakubowicz', given='Mordechai David', surname='Jakubowicz', sex='M', living=False,
           generation=6, line='morton', confidence='medium-high',
           birth={'date': '', 'display': '', 'place': ''}, death={'date': '', 'display': '', 'place': ''},
           summary='Father named on the gravestones of both Hannah Goldstein (Chana bat Mordechai David) and Abraham Jakubowitz (Avraham ben R’ Mordechai David), and as David or Morris in the Michigan death indexes; husband of Rose. Dates unknown.',
           story=['Mordechai David Jakubowicz is named as the father of Hannah Goldstein in the Hebrew on her gravestone — Chana bat Mordechai David — and as the father of Abraham Jakubowitz on his joint stone — Avraham ben R’ Mordechai David. The Michigan death indexes give Hannah’s parents as David and Rose and Abraham’s as Morris and Rose; Morris is an anglicized form of Mordechai.',
                  'The shared father’s name, the shared mother’s name Rose, the same Radomsko-area district (Kraszewice and Niedośpielin) and the shared destination of Detroit make Hannah and Abraham probably brother and sister. No record explicitly states the relationship. Mordechai David’s own dates, parents and birthplace are unknown.'],
           facts=[{'label': 'Name', 'value': 'Mordechai David Jakubowicz (indexed as David and as Morris)', 'confidence': 'medium-high'},
                  {'label': 'Wife', 'value': 'Rose (maiden name unknown)', 'confidence': 'medium-high'},
                  {'label': 'Children', 'value': 'Hannah Goldstein and Abraham Jakubowitz, probably siblings', 'confidence': 'medium-high'},
                  {'label': 'Dates', 'value': 'Unknown', 'confidence': 'open'}],
           sources=['X83', 'X84', 'X85'], tags=['jakubowicz', 'polish-jewish'], notes='Surname Jakubowicz inferred from the children’s variants (Jakubowicz/Jakubowitz/Jacobs); not directly recorded for the father.')

add_person('M_RoseJak', name='Rose Jakubowicz', displayName='Rose Jakubowicz', given='Rose', surname='Jakubowicz', sex='F', living=False,
           generation=6, line='morton', confidence='medium-high',
           birth={'date': '', 'display': '', 'place': ''}, death={'date': '', 'display': '', 'place': ''},
           summary='Wife of Mordechai David Jakubowicz and mother of Hannah Goldstein and Abraham Jakubowitz, named as Rose in both Michigan death index entries. Maiden name and dates unknown.',
           story=['Rose is named as the mother of Hannah Goldstein (“David, Rose”) and of Abraham Jakubowitz (“Morris, Rose”) in the Michigan death indexes. Together with the matching father’s name Mordechai David on the two gravestones, that makes Hannah and Abraham probably siblings. Rose’s maiden name, parents, dates and birthplace are unknown.'],
           facts=[{'label': 'Name', 'value': 'Rose Jakubowicz', 'confidence': 'medium-high'},
                  {'label': 'Husband', 'value': 'Mordechai David Jakubowicz', 'confidence': 'medium-high'},
                  {'label': 'Children', 'value': 'Hannah Goldstein and Abraham Jakubowitz, probably siblings', 'confidence': 'medium-high'},
                  {'label': 'Maiden name', 'value': 'Unknown', 'confidence': 'open'}],
           sources=['X83', 'X84', 'X85'], tags=['jakubowicz', 'polish-jewish'], notes='ID M_RoseJak used because M_RoseJ is already Goldie’s sister Rose Jacobs Jakubowitz Mankoff.')

add_person('M_YisraelBaruch', name='Yisrael Baruch Birencholc', displayName='Yisrael Baruch Birencholc', given='Yisrael Baruch', surname='Birencholc', sex='M', living=False,
           generation=6, line='morton', confidence='medium-high',
           birth={'date': '', 'display': '', 'place': ''}, death={'date': '', 'display': '', 'place': ''},
           summary='Father of Dora Zyslja Birencholc, named on her gravestone as Yisrael Baruch (Dvora Zisl bat R’ Yisrael Baruch). Dates, wife and parents unknown.',
           story=['Yisrael Baruch Birencholc is named as Dora’s father in the Hebrew inscription on her joint gravestone with Abraham: Dvora Zisl bat R’ Yisrael Baruch. JRI-Poland records Dora’s birth at Szczekociny in 1876 as BIRENCHOLC, Dwojra Zyslja, act 50, and also indexes a Boruch Birencholc born at Szczekociny in 1876 (act 22). Whether Boruch or the Częstochowa Birenholc family of Baruch and Mindl were relatives is unproved; they remain unlinked research leads only.'],
           facts=[{'label': 'Name', 'value': 'Yisrael Baruch Birencholc', 'confidence': 'medium-high'},
                  {'label': 'Child', 'value': 'Dora Zyslja Birencholc, b. 29 May 1876, Szczekociny', 'confidence': 'medium-high'},
                  {'label': 'Wife', 'value': 'Unknown', 'confidence': 'open'},
                  {'label': 'Dates', 'value': 'Unknown', 'confidence': 'open'}],
           sources=['X85', 'X86', 'X88'], tags=['birencholc', 'polish-jewish'], notes='Named on daughter’s gravestone. The Częstochowa Birenholc Holocaust cluster is an unlinked lead, not family.')

# Enrich David's siblings with manifest names / parents already in place (sources only)
sib_manifest = {
    'M_Jonas': 'Jonas Goldstein (line 23, age 18, b. 1903)',
    'M_Arthur': 'Abram Goldstein (line 16, age 17, b. 1904)',
    'M_Seymour': 'Szyja Goldstein (line 17, age 16, b. 1905)',
    'M_Herman': 'Chaim Goldstein (line 19, age 11, b. 1910)',
    'M_Rose': 'Sura Goldstein (line 20, age 9, b. 1912)',
    'M_CarlG': 'Kopel Goldstein (line 21, age 4, b. 1917)',
    'M_Morris': 'Moszek Goldstein (line 22, age 1, b. 1920)',
}
for _pid, _manifest in sib_manifest.items():
    if _pid in people:
        people[_pid]['notes'] = (people[_pid].get('notes', '') + ' S.S. Finland manifest (13 June 1921), line entry: ' + _manifest + '.').strip()
        for _sid in ('X75', 'X85'):
            if _sid not in people[_pid].setdefault('sources', []):
                people[_pid]['sources'].append(_sid)

# Spouse entries: dates, places and refreshed notes
set_spouse('H_John', 'H_Clarabell', '8 June 1898', 'Butte, Silver Bow County, Montana', 'Married 8 June 1898; Silver Bow County license')
set_spouse('H_Ahnfeldt', 'H_Anna', '', 'Sweden (probable)', 'Parents of Clara B. Ahnfeldt; named on her 1898, 1909 and 1918 marriage records')
set_spouse('H_ThomasTyley', 'H_MariaSalsman', '28 October 1837', 'St. Paul’s Church, Halifax, Nova Scotia', 'Married 28 October 1837')
set_spouse('H_Charles', 'H_Sarah', '28 September 1890', 'St Thomas, Bethnal Green, London', 'Married 28 September 1890; GRO index reads “Lipscoomb”')
set_spouse('H_FrederickGeorgeLipscomb', 'H_MaryAnnLaw', '28 October 1860', 'St Luke, Finsbury (Old Street), London', 'Married 28 October 1860')
set_spouse('H_WilliamBurgess', 'H_EdithShort', 'June quarter 1871', 'Clifton, Bristol, England (probable)', 'Probably the William Dawe Burgess–Edith Short marriage, June quarter 1871')
set_spouse('M_Israel', 'M_HannahG', '1901', '', 'Married 1901 per family memorials')
set_spouse('M_Abraham', 'M_Dora', '1900', 'Szczekociny, Poland', 'Married 1900 at Szczekociny; JRI-Poland marriage act 12')
set_spouse('M_David', 'M_Goldie', '16 August 1932', 'Windsor, Essex County, Ontario, Canada', 'Married 16 August 1932; Ontario marriage index (David Morton and Goldye Jakubowitz)')
set_spouse('M_MosheAharon', 'M_SarahG', '', '', 'Parents of Israel Goldstein (death index and gravestone)')
set_spouse('M_MordechaiDavid', 'M_RoseJak', '', '', 'Parents of Hannah Goldstein and, probably, Abraham Jakubowitz')

# ---------------------------------------------------------------------------
# 5. Places: add Wolfville & Greenwich, Riseberga & Barkåkra, Windsor
# ---------------------------------------------------------------------------
places.extend([
    {'id': 'wolfville', 'name': 'Wolfville & Greenwich, Nova Scotia', 'modernName': 'Wolfville and Greenwich, Kings County, Nova Scotia, Canada',
     'lat': 45.0917, 'lng': -64.3634, 'dates': '1799–1909',
     'summary': 'Kings County home of Thomas Tyley Hancock and Maria Catherine Salsman and the probable birthplace of John A. Hancock, the Montana miner murdered in 1909.',
     'history': 'Thomas Tyley Hancock (1799–1869), a sea captain and Justice of the Peace, and Maria Catherine Salsman (1818–1894) raised their family at Wolfville and Greenwich, Kings County, Nova Scotia. A 1909 Nova Scotia newspaper clipping calls the murdered John A. Hancock a brother of Thomas Hancock of Greenwich and Charles Hancock of White Rock. A Kings County John Hancock born in 1859 appears in the 1871 census index; no baptism or birth record naming his parents has been found, and his Montana death certificate instead said Boston, Massachusetts.',
     'personIds': ['H_John', 'H_ThomasTyley', 'H_MariaSalsman', 'H_CharlesAlbert', 'H_ThomasTyleyJr', 'H_SidneyTyley', 'H_SarahJane', 'H_MarthaEmily'],
     'eventIds': ['e_john_wolfville_1871'], 'image': ''},
    {'id': 'riseberga', 'name': 'Riseberga & Barkåkra, Skåne', 'modernName': 'Riseberga and Barkåkra parishes, Skåne, Sweden',
     'lat': 56.0500, 'lng': 13.1333, 'dates': '1876',
     'summary': 'Probable Swedish birthplace of Clara B. Ahnfeldt: the DDSS register records Clara Elise born at Riseberga on 17 February 1876 to Anna Andersson, a maid from Barkåkra.',
     'history': 'Riksarkivet’s DDSS birth register records one Clara Elise born on 17 February 1876 in Riseberga parish, Kristianstads län, out of wedlock, with no father named; her mother Anna Andersson, a maid aged 40, lived at Barkåkra. A Swedish emigration index records a Clara Elise Ahnfeldt leaving Kristianstad county for Amerika. The identification with Clara B. Ahnfeldt Steinbock rests on the exact date, forenames, mother’s name and county, and is rated probable (medium), not proved; no Carl Ahnfeldt has been found in Swedish records.',
     'personIds': ['H_Clarabell', 'H_Anna', 'H_Ahnfeldt'], 'eventIds': ['e_clara_birth'], 'image': ''},
    {'id': 'windsor', 'name': 'Windsor, Ontario', 'modernName': 'Windsor, Essex County, Ontario, Canada',
     'lat': 42.3149, 'lng': -83.0364, 'dates': '1932',
     'summary': 'City across the Detroit River where David Morton and Goldye Jakubowitz married on 16 August 1932.',
     'history': 'The Ontario marriage index records “David Morton” and “Goldye Jakubowitz” marrying in Windsor, Essex County, on 16 August 1932. Couples from Detroit commonly crossed to Windsor to marry; no Michigan marriage record for the couple was found. David and Goldie were probably first cousins through their parents Hannah and Abraham.',
     'personIds': ['M_David', 'M_Goldie'], 'eventIds': ['e_david_goldie_marriage_1932'], 'image': ''},
])
_place_by_id = {p['id']: p for p in places}
_place_by_id['montana'].update({
    'dates': '1871–1909',
    'summary': 'Sidney A. Hancock’s birthplace; the state where his father John A. Hancock mined, married Clara Ahnfeldt at Butte in 1898, and was murdered at Helena in 1909.',
    'history': 'John A. Hancock married Clara Ahnfeldt at Butte in 1898 and worked as a miner around Helena and Missoula; he was murdered at Helena on 16 January 1909 and buried at Forestvale Cemetery. Clara married H. C. Steinbock at Helena in 1909. The 1900 census index places John, Clara and baby Sidney in Lewis and Clark County, while Sidney’s 1974 death certificate says he was born in Montana. John’s own origins point east to Nova Scotia; his death certificate said Boston, Massachusetts.',
    'personIds': ['H_Sidney', 'H_John', 'H_Clarabell', 'H_Ahnfeldt', 'H_Anna'],
    'eventIds': ['e_sidney_birth', 'e_1898_hancock_marriage', 'e_john_hancock_death', 'e_clara_steinbock_marriage_1909'],
})
_place_by_id['mile_end'].update({
    'dates': '1895–1907',
    'summary': 'Birth district of Violet May Lipscombe (1898), Winifred Geraldine (1895) and the family home in the 1901 census; Florence Maud was born at nearby Poplar in 1891.',
    'history': 'Charles Bromes Lipscombe and Sarah Ann Burgess married at Bethnal Green in 1890 and lived at Mile End Old Town in 1901 with Florence, Winifred and Violet; Charles was a sewing-machine mechanic. The family left England in March 1907 and arrived at Portland, Maine, in April. Winifred Geraldine and Violet May were both registered at Mile End.',
    'personIds': ['H_Violet', 'H_Winifred', 'H_FlorenceMaud', 'H_Charles', 'H_Sarah'],
    'eventIds': ['e_violet_birth', 'e_lipscombe_marriage_1890', 'e_lipscombe_1907_arrival'],
})
_place_by_id['seattle'].update({
    'dates': '1899–present',
    'summary': 'Puget Sound home of the Hancocks, Lipscombes and Justuses: the 1926 and 1956 marriages, the Lipscombe family from 1910, Clara Steinbock’s death in 1930, and the Montessori school Madeleine founded.',
    'history': 'Charles and Sarah Lipscombe settled in Seattle with their daughters after arriving at Portland, Maine, in 1907; Winifred married Leo Fix in King County in 1926 with her parents as witnesses, seven weeks before Violet married Sidney Hancock. Sidney’s mother Clara Ahnfeldt Steinbock died in Seattle in 1930. Sidney and Violet’s son Robert married Marta Justus in 1956, and Madeleine Justus founded Spring Valley Montessori School in 1951.',
    'personIds': ['H_Sidney', 'H_Violet', 'H_Robert', 'H_Clarabell', 'H_Charles', 'H_Sarah', 'H_Winifred', 'H_FlorenceMaud', 'J_Marta', 'J_Madeleine', 'J_George', 'I002', 'I001'],
    'eventIds': ['e_1926_wedding', 'e_winifred_fix_marriage', 'e_clara_death', 'e_1949_seattle', 'e_1950_census', 'e_1951_school', 'e_1956_wedding', 'e_greg_birth', 'e_sarah_lipscombe_death', 'e_charles_lipscombe_death', 'e_1974_sidney_death'],
})
_place_by_id['detroit'].update({
    'dates': '1901–1987',
    'summary': 'Home of the Goldstein and Jakubowitz families, birthplace of Carl Bernard Morton, and the Morton family home at 18317 Sorrento.',
    'history': 'Israel and Hannah Goldstein settled in Detroit, where their son Dr. David G. Morton practiced medicine and married Goldie Jakubowitz. The 1930 census records Israel and Hannah with David (entered as Morton), Herman, Rose, Carl and Morris; the 1940 census records David and Goldie with Carl and Marion, and Israel and Hannah with Carl and Morris. The 1950 census places David, Goldie, Carl, Marian and Hannah at 18317 Sorrento — the same address in Carl’s 1960 University of Michigan entry. David, Goldie, Israel, Hannah, Abraham, Dora and most of their children are buried at Clover Hill Park and Machpelah cemeteries.',
    'personIds': ['I004', 'M_David', 'M_Goldie', 'M_Marian', 'M_Hannah', 'M_Israel', 'M_HannahG', 'M_Jonas', 'M_Arthur', 'M_Seymour', 'M_Herman', 'M_Rose', 'M_CarlG', 'M_Morris', 'M_Abraham', 'M_Dora', 'M_MosheAharon', 'M_SarahG', 'M_MordechaiDavid', 'M_RoseJak', 'M_YisraelBaruch'],
    'eventIds': ['e_goldstein_1930_census', 'e_carl_birth', 'e_morton_1940_census', 'e_1940_hannah_goldstein_death', 'e_1943_israel_goldstein_death', 'e_1948_abraham_jakubowitz_death', 'e_1950_morton_census', 'e_goldie_morton_death', 'e_marian_death', 'e_carl_death'],
})
_place_by_id['toronto'].update({
    'dates': '1910',
    'summary': 'Birthplace of Goldie Jakubowitz Morton (memorial and gravestone; the 1940 and 1950 censuses instead say Michigan).',
    'history': 'The Jakubowitz family lived for a time in Toronto, where Goldie was born on 9 March 1910, daughter of Abraham Jakubowitz and Dora Zyslja Birencholc. Her Ontario birth record has not been found, and the 1940 and 1950 censuses give Michigan as her birthplace; Toronto is retained from her gravestone and memorial with the conflict noted. By 1932 she was in Detroit and married David Morton across the river in Windsor.',
    'personIds': ['M_Goldie', 'M_Abraham', 'M_Dora'], 'eventIds': ['e_goldie_jakubowitz_birth'], 'image': '',
})
_place_by_id['czestochowa'].update({
    'dates': '1876–1921',
    'summary': 'Polish-Jewish hometown area of Dr. David G. Morton (born Goldstein) and his seven siblings; the family left for America in June 1921.',
    'history': 'Israel Goldstein (Goldsztaejn) and Hannah Jakubowicz raised eight children in the Częstochowa area before the family emigrated to Detroit; Hannah and the eight children sailed on the S.S. Finland from Antwerp, arriving at Ellis Island on 13 June 1921. The family’s earlier records lie at Piotrków Trybunalski (Israel’s 1873 birth) and Szczekociny and Niedośpielin (the Jakubowicz–Birencholc marriage and births). In America three sons became Morton, one became Gould, and three kept Goldstein. Unlinked Holocaust candidate clusters in Częstochowa are research leads only, not proved relatives.',
    'personIds': ['M_David', 'M_Israel', 'M_HannahG', 'M_Jonas', 'M_Arthur', 'M_Seymour', 'M_Herman', 'M_Rose', 'M_CarlG', 'M_Morris', 'M_MosheAharon', 'M_SarahG', 'M_MordechaiDavid', 'M_RoseJak'],
    'eventIds': ['e_david_birth'],
    'image': 'assets/photos/david_g_morton_gravestone.jpg',
})

# ---------------------------------------------------------------------------
# 6. Events: update old ones and add 20 new ones
# ---------------------------------------------------------------------------
_new_events = [
    # Hancock / Ahnfeldt
    {'id': 'e_john_wolfville_1871', 'year': 1871, 'date': '1871', 'title': 'John Hancock in Wolfville, Kings County, Nova Scotia',
     'body': 'A 1871 Census of Canada index entry records a John Hancock, born 1859, in Kings County, Nova Scotia; a FamilySearch tree places him in Wolfville in the household of Charles A. Hancock. The sheet preview is too small to read the household, so the entry and the family placement are suggestive, not proof. Thomas Tyley Hancock and Maria Catherine Salsman lived at Wolfville and Greenwich.',
     'placeId': 'wolfville', 'personIds': ['H_John', 'H_ThomasTyley', 'H_MariaSalsman', 'H_CharlesAlbert'], 'sourceIds': ['X46', 'X54', 'X55', 'X42'], 'line': 'hancock', 'image': '', 'confidence': 'medium'},
    {'id': 'e_clara_birth', 'year': 1876, 'date': '17 February 1876', 'title': 'Clara Elise is born in Riseberga, Skåne',
     'body': 'Riksarkivet’s DDSS birth register records Clara Elise, born out of wedlock on 17 February 1876 in Riseberga parish, Kristianstads län, to Anna Andersson, a maid aged 40 from Barkåkra. No father is named. The date, forenames, mother’s name and county make this probably Clara B. Ahnfeldt, later Clara B. Steinbock, but no Swedish record ties the child to Carl Ahnfeldt.',
     'placeId': 'riseberga', 'personIds': ['H_Clarabell', 'H_Anna'], 'sourceIds': ['X53', 'X52', 'X47'], 'line': 'hancock', 'image': '', 'confidence': 'medium'},
    {'id': 'e_john_hancock_death', 'year': 1909, 'date': '16 January 1909', 'title': 'John A. Hancock is murdered in Helena and buried at Forestvale',
     'body': 'John A. Hancock, a miner and former president of the Mount Helena Miners’ Union, is lured to St. John’s Hospital in Helena by a decoy note and found dying of a fractured skull. He dies on 16 January 1909 and is buried at Forestvale Cemetery on 18 January, in the plot owned by “Mrs John Hancock,” Lakeside 64. His death certificate gives his parents as “Do not know,” his birthplace as Boston, Massachusetts, and his wife Clara as informant. The coroner’s inquest ends without a named killer.',
     'placeId': 'montana', 'personIds': ['H_John', 'H_Clarabell', 'H_Sidney'], 'sourceIds': ['X39', 'X40', 'X41', 'X42', 'X43', 'X44', 'X47'], 'line': 'hancock', 'image': 'assets/docs/john_a_hancock_death_certificate_1909.jpg', 'confidence': 'high'},
    {'id': 'e_clara_steinbock_marriage_1909', 'year': 1909, 'date': '17 August 1909', 'title': 'Clara Belle Hancock marries H. C. Steinbock in Helena',
     'body': 'Clara Belle Hancock, widow of John A. Hancock, marries H. C. Steinbock at Helena, Lewis and Clark County, Montana, on 17 August 1909. The license gives her age as 33, born Sweden, daughter of Carl Ahnfeldt and Anna Anderson; Steinbock is 28, of New York City, born Woodbury, New Jersey, son of Ford Steinbock and Margaret Kutz.',
     'placeId': 'montana', 'personIds': ['H_Clarabell', 'H_Ahnfeldt', 'H_Anna'], 'sourceIds': ['X48'], 'line': 'hancock', 'image': 'assets/docs/steinbock_hancock_marriage_1909.jpg', 'confidence': 'high'},
    {'id': 'e_clara_spokane_1910', 'year': 1910, 'date': '1910', 'title': 'Harry and Clara Steinbock in Spokane, Washington',
     'body': 'The 1910 census finds Harry and Clara B. Steinbock in Spokane, Washington, married about a year; Clara is 34, born Sweden, both parents Swedish. Sidney Hancock, then about ten, is not in their household; a 1910 census index records a Sidney Hancock in Lewis and Clark County, Montana.',
     'placeId': '', 'personIds': ['H_Clarabell', 'H_Ahnfeldt'], 'sourceIds': ['X50'], 'line': 'hancock', 'image': '', 'confidence': 'high'},
    {'id': 'e_clara_steinbock_remarriage_1918', 'year': 1918, 'date': '17 June 1918', 'title': 'Harry and Clara Steinbock remarry at Bellingham',
     'body': 'Harry C. Steinbock and Mrs Clara B. Steinbock, both of Seattle, marry again at Bellingham, Whatcom County, Washington, on 17 June 1918. It is her third marriage and his second, and her maiden name is given as Clara Belle Hancock, daughter of Carl Ahnfeldt and Anna Anderson. A Spokane divorce about 1915 is probable from the “previously married” entries but has not been documented.',
     'placeId': 'seattle', 'personIds': ['H_Clarabell', 'H_Ahnfeldt', 'H_Anna'], 'sourceIds': ['X49'], 'line': 'hancock', 'image': 'assets/docs/steinbock_remarriage_1918.jpg', 'confidence': 'high'},
    {'id': 'e_clara_king_1920', 'year': 1920, 'date': '1920', 'title': 'The Steinbocks and Sidney Hancock on the 1920 King County census',
     'body': 'The 1920 census index records Harry C. Steinbock (about 39) and Clara B. Steinbock (about 39) in King County, Washington, on the same census sheet as Sidney Hancock (about 20). The relationship column is not legible on the public preview, but the shared sheet is consistent with Sidney living with his mother and stepfather in Seattle.',
     'placeId': 'seattle', 'personIds': ['H_Clarabell', 'H_Sidney'], 'sourceIds': ['X51'], 'line': 'hancock', 'image': '', 'confidence': 'medium-high'},

    # Lipscombe / Burgess
    {'id': 'e_lipscombe_marriage_1890', 'year': 1890, 'date': '28 September 1890', 'title': 'Charles Bromes Lipscombe marries Sarah Ann Burgess at Bethnal Green',
     'body': 'Charles Bromes Lipscomb and Sarah Ann Burgess marry on 28 September 1890 at St Thomas, Bethnal Green, London. The GRO index enters the groom as “Lipscoomb, Charles Bromes” in the September quarter, Bethnal Green, 1C 569; the London parish index names his father as Frederick George and hers as William Henry.',
     'placeId': 'mile_end', 'personIds': ['H_Charles', 'H_Sarah', 'H_FrederickGeorgeLipscomb', 'H_WilliamBurgess'], 'sourceIds': ['X60', 'X61'], 'line': 'hancock', 'image': '', 'confidence': 'high'},
    {'id': 'e_lipscombe_1907_arrival', 'year': 1907, 'date': '10 April 1907', 'title': 'The Lipscombe family arrives at Portland, Maine',
     'body': 'Charles, Sarah, Florence, Winifred and Violet Lipscombe arrive at Portland, Maine, on 10 April 1907 aboard the Kensington from Liverpool; the outward list records their departure from England on 28 March 1907. By 1910 the family is in Seattle.',
     'placeId': '', 'personIds': ['H_Charles', 'H_Sarah', 'H_FlorenceMaud', 'H_Winifred', 'H_Violet'], 'sourceIds': ['X68', 'X67', 'X70'], 'line': 'hancock', 'image': '', 'confidence': 'high'},
    {'id': 'e_lipscombe_1910_trip', 'year': 1910, 'date': '17 November 1910', 'title': 'Charles, Sarah, Winifred and Violet Lipscombe return via Quebec',
     'body': 'Charles, Sarah Ann, Winifred and Violet Lipscombe left England on 8 November 1910 and arrived at Quebec on 17 November 1910, with final destination indexed as Vancouver. Florence is not on the 1910 lists; she married in Kitsap County, Washington, in 1917.',
     'placeId': '', 'personIds': ['H_Charles', 'H_Sarah', 'H_Winifred', 'H_Violet'], 'sourceIds': ['X67', 'X69'], 'line': 'hancock', 'image': '', 'confidence': 'high'},
    {'id': 'e_florence_bacon_marriage', 'year': 1917, 'date': '17 February 1917', 'title': 'Florence Maud Lipscombe marries S. E. Bacon in Kitsap County',
     'body': 'Florence Lipscombe, eldest daughter of Charles and Sarah Lipscombe, marries S. E. Bacon on 17 February 1917 at Orchard, Kitsap County, Washington. Both give King County as their residence; the certificate is signed by both and filed on 23 March 1917.',
     'placeId': 'seattle', 'personIds': ['H_FlorenceMaud', 'H_Charles', 'H_Sarah'], 'sourceIds': ['X74'], 'line': 'hancock', 'image': '', 'confidence': 'high'},
    {'id': 'e_winifred_fix_marriage', 'year': 1926, 'date': '25 July 1926', 'title': 'Winifred Geraldine Lipscombe marries Leo Fix, witnessed by her parents',
     'body': 'Winifred Geraldine Lipscombe marries Leo Fix at Highland Park M.E. Church, King County, Washington, on 25 July 1926. Her parents Charles Lipscombe and Sarah Anne Lipscombe are the witnesses, and William C. Bowman — the same minister who married Violet and Sidney Hancock seven weeks earlier — officiates.',
     'placeId': 'seattle', 'personIds': ['H_Winifred', 'H_Charles', 'H_Sarah'], 'sourceIds': ['X73', 'X03'], 'line': 'hancock', 'image': 'assets/docs/winifred_lipscombe_fix_marriage_1926.jpg', 'confidence': 'high'},
    {'id': 'e_sarah_lipscombe_death', 'year': 1945, 'date': '22 August 1945', 'title': 'Sarah Ann Burgess Lipscombe dies in Seattle on her 75th birthday',
     'body': 'Sarah Ann Lipscombe, widow of Charles, dies at 8051 19th N.E., Seattle, on 22 August 1945, her seventy-fifth birthday. Her death certificate gives her birth at Bristol on 22 August 1870, her father William Burgess and her mother Edith Short; she had lived in Washington 38 years.',
     'placeId': 'seattle', 'personIds': ['H_Sarah', 'H_Charles', 'H_WilliamBurgess', 'H_EdithShort'], 'sourceIds': ['X72'], 'line': 'hancock', 'image': 'assets/docs/sarah_ann_lipscombe_death_certificate_1945.jpg', 'confidence': 'high'},
    {'id': 'e_charles_lipscombe_death', 'year': 1953, 'date': '2 March 1953', 'title': 'Charles Bromes Lipscombe dies in Seattle',
     'body': 'Charles Bromer Lipscombe, sewing-machine mechanic, dies widowed at 8523 12th N.W., Seattle, on 2 March 1953, aged 83. His death certificate gives his birth in London on 30 August 1869, his father “Fredrick Lipscombe” and his mother Mary Ann Law.',
     'placeId': 'seattle', 'personIds': ['H_Charles', 'H_Sarah', 'H_FrederickGeorgeLipscomb', 'H_MaryAnnLaw'], 'sourceIds': ['X71'], 'line': 'hancock', 'image': 'assets/docs/charles_bromes_lipscombe_death_certificate_1953.jpg', 'confidence': 'high'},

    # Morton / Goldstein / Jakubowitz
    {'id': 'e_israel_goldstein_birth', 'year': 1873, 'date': '10 September 1873', 'title': 'Israel Goldsztaejn is born in Piotrków Trybunalski',
     'body': 'Israel Goldsztaejn, later Israel Goldstein, is born in Piotrków Trybunalski, Poland, on 10 September 1873 to Moshe Aaron and Sarah Goldstein. JRI-Poland indexes the birth as GOLDSZTEJN, Izrael, 1873, act 97; his gravestone gives his age as 70 in 1943. The Michigan death index’s birth year of 1879 is an error.',
     'placeId': 'czestochowa', 'personIds': ['M_Israel', 'M_MosheAharon', 'M_SarahG'], 'sourceIds': ['X86', 'X85', 'X83', 'X33'], 'line': 'morton', 'image': 'assets/photos/israel_goldstein_gravestone.jpg', 'confidence': 'high'},
    {'id': 'e_goldstein_arrival_1921', 'year': 1921, 'date': '13 June 1921', 'title': 'Hannah Goldstein and eight children arrive on the S.S. Finland',
     'body': 'Chana Goldstein (age 42) and eight children — Abram (17), Szyja (16), Mordka (14), Chaim (11), Sura (9), Kopel (4), Moszek (1) and Jonas (18) — arrive at Ellis Island on 13 June 1921 aboard the S.S. Finland from Antwerp via Southampton. The names and birth years match Hannah and her eight children; father Israel is not on the page. A Canadian arrival for an “Israel Goldestein” at Montreal on 19 December 1920 is a possible but unconfirmed record of the father.',
     'placeId': '', 'personIds': ['M_HannahG', 'M_David', 'M_Jonas', 'M_Arthur', 'M_Seymour', 'M_Herman', 'M_Rose', 'M_CarlG', 'M_Morris'], 'sourceIds': ['X75', 'X76', 'X77', 'X87'], 'line': 'morton', 'image': '', 'confidence': 'high'},
    {'id': 'e_david_naturalization_1926', 'year': 1926, 'date': '28 June 1926', 'title': 'David files a naturalization declaration as “Morton David Goldstein”',
     'body': 'In Detroit on 28 June 1926 David Goldstein files a Declaration of Intention under the combined name “Morton David Goldstein,” born 15 November 1907. It is the earliest record of the Morton name in the family papers, seven years before 1933 and long before the Holocaust. A 1937 index row for David Goldstein is probably his later petition or oath but is unconfirmed.',
     'placeId': 'detroit', 'personIds': ['M_David'], 'sourceIds': ['X82'], 'line': 'morton', 'image': '', 'confidence': 'high'},
    {'id': 'e_goldstein_1930_census', 'year': 1930, 'date': '1930', 'title': 'The Goldstein household in Detroit: David recorded as “Morton”',
     'body': 'The 1930 census indexes Israel and Hannah Goldstein (as Isadel and Anna Goldstien) in Detroit with David, Herman, Rose, Carl and Morris. David, then single, is entered as “Morton” while the rest are Goldstien — the name change in use by 1930. No 1930 entry for Goldie has been found.',
     'placeId': 'detroit', 'personIds': ['M_Israel', 'M_HannahG', 'M_David', 'M_Herman', 'M_Rose', 'M_CarlG', 'M_Morris'], 'sourceIds': ['X78'], 'line': 'morton', 'image': '', 'confidence': 'high'},
    {'id': 'e_david_goldie_marriage_1932', 'year': 1932, 'date': '16 August 1932', 'title': 'David Morton marries Goldye Jakubowitz in Windsor, Ontario',
     'body': 'David Morton and Goldye Jakubowitz marry on 16 August 1932 in Windsor, Essex County, Ontario, across the river from Detroit. The Ontario index gives his birth year as about 1908 and hers as about 1910. David’s mother Hannah and Goldie’s father Abraham were probably siblings, which would make the couple first cousins.',
     'placeId': 'windsor', 'personIds': ['M_David', 'M_Goldie', 'M_HannahG', 'M_Abraham'], 'sourceIds': ['X81', 'X85'], 'line': 'morton', 'image': '', 'confidence': 'high'},
    {'id': 'e_morton_1940_census', 'year': 1940, 'date': '1940', 'title': 'The Morton and Goldstein households in Detroit in 1940',
     'body': 'The 1940 census records David and Goldie Morton in Detroit with Carl (about 1) and Marion (an infant); Goldie’s birthplace is given as Michigan, conflicting with Toronto on her gravestone and memorial. Israel and Hannah Goldstein are recorded in a separate Detroit household with Carl and Morris.',
     'placeId': 'detroit', 'personIds': ['M_David', 'M_Goldie', 'I004', 'M_Marian', 'M_Israel', 'M_HannahG', 'M_CarlG', 'M_Morris'], 'sourceIds': ['X79', 'X80'], 'line': 'morton', 'image': '', 'confidence': 'high'},
]
_existing_event_ids = {e['id'] for e in events}
for _e in _new_events:
    if _e['id'] not in _existing_event_ids:
        events.append(_e)

# refresh existing events with the new evidence
for _e in events:
    if _e['id'] == 'e_1898_hancock_marriage':
        _e.update({'year': 1898, 'date': '8 June 1898', 'title': 'John A. Hancock marries Clara Ahnfeldt at Butte',
                   'body': 'John A. Hancock and Clara Ahnfeldt marry on 8 June 1898 at Butte, Silver Bow County, Montana, according to the original Silver Bow County marriage license and certificate. The license gives Clara’s age as 22, her birthplace Sweden, and her parents as Carl Ahnfeldt and Anna Anderson. Their son Sidney A. Hancock is born in Montana on 19 May 1899. The Anaconda Standard later recalled that Hancock “was married in Butte, June 8th, 1898.”',
                   'placeId': 'montana', 'personIds': ['H_John', 'H_Clarabell', 'H_Ahnfeldt', 'H_Anna'],
                   'sourceIds': ['X47', 'X43', 'X48', 'X53'], 'line': 'hancock',
                   'image': 'assets/docs/hancock_ahnfeldt_marriage_1898.jpg', 'confidence': 'high'})
    elif _e['id'] == 'e_violet_birth':
        _e.update({'date': '11 September 1898', 'title': 'Violet May Lipscombe is born in Mile End, London',
                   'body': 'Violet May Lipscombe is born at Mile End, East London, on 11 September 1898 and registered in the December quarter of 1898 at Mile End (1C 506). She is the daughter of Charles Bromes Lipscombe and Sarah Ann Burgess, and the youngest of their three daughters with Florence Maud and Winifred Geraldine. The 1901 census finds the family at Mile End Old Town.',
                   'placeId': 'mile_end', 'personIds': ['H_Violet', 'H_Charles', 'H_Sarah', 'H_Winifred', 'H_FlorenceMaud'],
                   'sourceIds': ['X02', 'X20', 'X56', 'X62'], 'line': 'hancock', 'image': '', 'confidence': 'high'})
    elif _e['id'] == 'e_sidney_birth':
        _e['body'] = 'Sidney A. Hancock is born on 19 May 1899 in Montana to John A. Hancock and Clara Ahnfeldt (recorded as Clarabell Ahnsefeldt on his 1974 death certificate). The 1900 census index places a John A. and Clara C. Hancock household in Lewis and Clark County, Montana, with a son Sydney A., born May 1899. He later moves to Seattle and becomes a painter.'
        if 'X45' not in _e['sourceIds']:
            _e['sourceIds'].append('X45')
    elif _e['id'] == 'e_1926_wedding':
        _e['body'] = 'Sidney A. Hancock and Violet M. Lipscombe marry at Violet’s home at 9642 18th Avenue SW in Seattle on 6 June 1926. The witness read as “Winifred S. Lipscombe” is almost certainly Violet’s sister Winifred Geraldine, who married Leo Fix seven weeks later with their parents Charles and Sarah Anne Lipscombe as witnesses and the same officiant, William C. Bowman.'
        if 'X73' not in _e['sourceIds']:
            _e['sourceIds'].append('X73')
    elif _e['id'] == 'e_clara_death':
        _e['body'] = 'Clara B. Steinbock, born Clara Ahnfeldt in Sweden on 17 February 1876, dies at 1106 Pike Street, Seattle, aged 53. Her death certificate names her father Ahnfeldt, her mother Anna, and her husband Harry C. Steinbock. She is the mother of Sidney A. Hancock. Her parents are named on her marriage records as Carl Ahnfeldt and Anna Anderson/Andersson; her birth was probably the 17 February 1876 Clara Elise recorded at Riseberga, Skåne.'
        for _sid in ('X48', 'X49', 'X53'):
            if _sid not in _e['sourceIds']:
                _e['sourceIds'].append(_sid)
    elif _e['id'] == 'e_david_birth':
        _e['body'] = 'David G. Goldstein — later Dr. David G. Morton — is born in Częstochowa, Poland, on 15 November 1907 to Israel Goldsztaejn (Goldstein) and Hannah Jakubowicz (Jacobs). He arrives at Ellis Island as Mordka Goldstein on 13 June 1921, files as Morton David Goldstein in 1926, becomes a physician in Detroit, and marries Goldie Jakubowitz in Windsor, Ontario, in 1932.'
        for _sid in ('X75', 'X77', 'X86'):
            if _sid not in _e['sourceIds']:
                _e['sourceIds'].append(_sid)
    elif _e['id'] == 'e_goldie_jakubowitz_birth':
        _e['body'] = 'Goldie, daughter of Polish-Jewish immigrants Abraham Jakubowitz and Dora Zyslja Birencholc, is born in Toronto on 9 March 1910 according to her gravestone and memorial; the 1940 and 1950 censuses say Michigan, and no Ontario birth index entry has been found, so the conflict is kept visible. In 1932 she marries David Morton across the river in Windsor, Ontario.'
        if 'X81' not in _e['sourceIds']:
            _e['sourceIds'].append('X81')
    elif _e['id'] == 'e_1940_hannah_goldstein_death':
        _e['body'] = 'Hannah Jacobs Goldstein, born Chana Jakubowicz on 10 July 1883 in Kraszewice, Poland, dies in Detroit on 19 May 1940 aged 56. The Michigan death index (as Anna Goldstein) gives her parents as David and Rose; her gravestone carries the Hebrew Chana bat Mordechai David. She was the mother of eight children, including Dr. David G. Morton, and probably the sister of Abraham Jakubowitz.'
        for _sid in ('X83', 'X85', 'X75', 'X76'):
            if _sid not in _e['sourceIds']:
                _e['sourceIds'].append(_sid)
    elif _e['id'] == 'e_1943_israel_goldstein_death':
        _e['body'] = 'Israel Goldstein (Goldsztaejn), born in Piotrków Trybunalski on 10 September 1873 to Moshe Aaron and Sarah Goldstein, dies in Detroit on 14 September 1943 aged 70. His gravestone reads Yisrael bar Moshe Aharon; the Michigan death index names his parents Moses Aaron and Sarah (birth year 1879 there is an error). His children kept Goldstein, took the name Morton, or became Gould.'
        for _sid in ('X83', 'X85', 'X86'):
            if _sid not in _e['sourceIds']:
                _e['sourceIds'].append(_sid)
    elif _e['id'] == 'e_1948_abraham_jakubowitz_death':
        _e['body'] = 'Abraham Jakubowitz, born in Niedośpielin, Poland, on 15 November 1878 and father of Goldie Jakubowitz Morton, dies in Detroit on 22 August 1948 (death index: 21 August 1948), aged 69. His gravestone reads Avraham ben R’ Mordechai David, and the death index gives his parents as Morris and Rose. He is buried with Dora at Machpelah Cemetery, Ferndale.'
        for _sid in ('X84', 'X85', 'X86'):
            if _sid not in _e['sourceIds']:
                _e['sourceIds'].append(_sid)
    elif _e['id'] == 'e_1950_morton_census':
        _e['body'] = 'The 1950 census records Dr. David Morton, 42, physician, born Poland; Goldie Morton, 40, born Michigan; Carl, 12; Marion, 10; and Hannah, 2, at 18317 Sorrento in Detroit. The same address appears in Carl’s 1960 University of Michigan entry. David had arrived in 1921 as Mordka Goldstein, filed as Morton David Goldstein in 1926, and married Goldie in Windsor in 1932.'
    elif _e['id'] == 'e_goldie_morton_death':
        _e['body'] = 'Goldie Jakubowitz Morton, born in Toronto on 9 March 1910 (1940 and 1950 censuses say Michigan) and wife of Dr. David G. Morton, dies in Southfield, Michigan, on 8 June 1971, aged 61. She is buried at Clover Hill Park Cemetery, Birmingham, under “Beloved wife and mother.”'
    elif _e['id'] == 'e_carl_birth':
        _e['body'] = 'Carl Bernard Morton is born in Detroit on 17 April 1938 to Dr. David G. Morton, a physician born in Częstochowa, Poland, and Goldie Jakubowitz Morton, born in Toronto to Polish-Jewish parents. The 1940 census lists him with his parents and baby sister Marion. He will earn degrees at the University of Michigan and Wayne State University and become an obstetrician-gynecologist.'
        for _sid in ('X79',):
            if _sid not in _e['sourceIds']:
                _e['sourceIds'].append(_sid)

# ---------------------------------------------------------------------------
# 7. Artifacts: 12 new images and transcriptions
# ---------------------------------------------------------------------------
_new_artifacts = [
    {'id': 'a_john_hancock_death_1909', 'title': 'Death certificate of John A. Hancock, 16 January 1909', 'date': '16 January 1909', 'place': 'Helena, Lewis and Clark County, Montana', 'kind': 'record',
     'image': 'assets/docs/john_a_hancock_death_certificate_1909.jpg', 'thumb': 'assets/thumbs/john_a_hancock_death_certificate_1909.jpg',
     'personIds': ['H_John', 'H_Clarabell', 'H_Sidney'], 'sourceId': 'X39',
     'transcription': 'Form V. S. No. 3, Commonwealth of Montana, Bureau of Vital Statistics, Certificate of Death. File No. 120; Registered No. 16. Place of death: Lewis & Clark County, Helena, St. John’s Hospital. Full name: John A. Hancock; male; white; age 47 years; married. Birthplace: “Boston Mass.” Father: “Do not know”; birthplace of father: “Do not know”; maiden name of mother: “Do not know”; birthplace of mother: “Do not know.” Occupation: “Miner.” How long resident of Montana: “about 30 years.” Informant: “Clara Hancock, 533 S. Rodney.” Date of death: Jan. 16, 1909. Cause: “Traumatic fracture of skull.” Place of burial: “Forest Vale”; date of burial: Jan. 18, 1909. Undertaker: [Jacobs & Co.], 129 Broadway. Filed Jan. 18, 1909.',
     'translation': '', 'language': 'English',
     'context': 'The state death certificate of Sidney Hancock’s father, showing his occupation as miner, his death by a fractured skull, burial at Forest Vale, his wife Clara as informant, and his parents unknown. His birthplace here — Boston, Massachusetts — conflicts with the Nova Scotia origin indicated by his family and the 1871 census index; the burial index records the cause as “MURDERED.”',
     'credit': 'Ancestry, Montana, U.S., State Deaths, 1907–2024, collection 5437, record 734577, image 47791_1220706333_0139-00124 (public preview)', 'featured': True},
    {'id': 'a_john_hancock_headstone', 'title': 'Headstone of John A. Hancock at Forestvale Cemetery', 'date': '16 January 1909 (stone); photographed for Find a Grave', 'place': 'Forestvale Cemetery, Helena, Montana (plot Lakeside 64)', 'kind': 'photograph',
     'image': 'assets/photos/john_a_hancock_headstone_1909.jpg', 'thumb': 'assets/thumbs/john_a_hancock_headstone_1909.jpg',
     'personIds': ['H_John'], 'sourceId': 'X41',
     'transcription': 'HANCOCK / JOHN A. / DEC. 14, 1860 / JAN. 16, 1909',
     'translation': '', 'language': 'English',
     'context': 'The stone in Forestvale’s Lakeside plot 64, the lot recorded in the burial index as owned by “Mrs John Hancock” for the murdered John A. Hancock. It gives 14 December 1860, while the Find a Grave memorial header says 1858, the 1900 census index says December 1862, and the death certificate implies about 1861; the year conflict is kept visible.',
     'credit': 'Find a Grave memorial 105657082', 'featured': True},
    {'id': 'a_hancock_kings_county_clipping', 'title': '“Kings County Man Murdered in Helena, Montana” — 1909 newspaper clipping', 'date': 'Butte Miner, 17 January 1909 (undated scrapbook clipping)', 'place': 'Nova Scotia scrapbook / Helena, Montana', 'kind': 'record',
     'image': 'assets/docs/john_hancock_kings_county_clipping_1909.jpg', 'thumb': 'assets/thumbs/john_hancock_kings_county_clipping_1909.jpg',
     'personIds': ['H_John', 'H_ThomasTyleyJr', 'H_CharlesAlbert'], 'sourceId': 'X42',
     'transcription': '“Kings County Man Murdered in Helena, Montana. John Hancock Lured to His Death by a Note Ostensibly From a Sick Friend.” “The following account of the murder of John Hancock is from the ‘Butte Miner’ of Jan 17th. Mr. Hancock is a brother of Thomas Hancock, Greenwich and Charles Hancock of White Rock. He left home about 30 years ago and found his way to Montana and engaged in mining. He was home about 22 years ago and his relatives here have had no word from him for eighteen years. He was 51 years of age.” … “HELENA, Jan 16 — Responding to a message purporting to be from George Sutherland, secretary of the Mount Helena Miners’ Union, an old friend, requesting him to come immediately to St. John’s Hospital, where he (Sutherland) was sick, John Hancock, a miner, who has lived here for the past 20 years, left his residence at South Rodney street about 10.30 o’clock last night, and was found this morning at 5:00 o’clock lying on the sidewalk 10 feet from the front door of the hospital in a dying condition. His head was smashed with some blunt instrument. He died this evening without regaining consciousness. It was found today the message was a decoy to lure Hancock to his death.”',
     'translation': '', 'language': 'English',
     'context': 'The newspaper clipping that links the murdered Montana miner to Kings County, Nova Scotia, naming his brothers Thomas of Greenwich and Charles of White Rock, both placed in the family of Thomas Tyley Hancock and Maria Catherine Salsman. The clipping was pasted into a scrapbook and is hosted on John’s Find a Grave memorial. No civil record of his baptism or parentage has been found; the link is medium-high.',
     'credit': 'Scrapbook clipping hosted on Find a Grave memorial 105657082 (photo 3); Butte Miner, 17 January 1909', 'featured': True},
    {'id': 'a_hancock_ahnfeldt_marriage_1898', 'title': 'Silver Bow County marriage license and certificate — John A. Hancock and Clara Ahnfeldt, 1898', 'date': '8 June 1898', 'place': 'Butte, Silver Bow County, Montana', 'kind': 'record',
     'image': 'assets/docs/hancock_ahnfeldt_marriage_1898.jpg', 'thumb': 'assets/thumbs/hancock_ahnfeldt_marriage_1898.jpg',
     'personIds': ['H_John', 'H_Clarabell', 'H_Ahnfeldt', 'H_Anna'], 'sourceId': 'X47',
     'transcription': 'State of Montana, County of Silver Bow — Marriage License and Certificate. “This certifies … John A. Hancock and Clara Ahnfeldt were joined in marriage by me on the Eighth day of June A.D. 1898 at Butte in the said County and State [of Montana] …” License: Clara Ahnfeldt, age 22, birthplace Sweden, father “… Ahnfeldt,” mother “… whose maiden name was Anna Anderson” (partly legible). The same image is indexed under “Carl Ahnfeldt” (record 135310964).',
     'translation': '', 'language': 'English',
     'context': 'The original Silver Bow County record of the marriage that derivative indexes had placed only vaguely in Montana in 1898. It supplies Clara’s parents, Carl Ahnfeldt and Anna Anderson, and her Swedish birth. The Anaconda Standard later recalled that Hancock “was married in Butte, June 8th, 1898.”',
     'credit': 'Ancestry, Montana, U.S., County Marriages, 1865–1987, collection 61578, record 90310964, image 48279_555242-00219 (public preview)', 'featured': True},
    {'id': 'a_steinbock_hancock_marriage_1909', 'title': 'Lewis and Clark County marriage license — H. C. Steinbock and Clara Belle Hancock, 1909', 'date': '17 August 1909', 'place': 'Helena, Lewis and Clark County, Montana', 'kind': 'record',
     'image': 'assets/docs/steinbock_hancock_marriage_1909.jpg', 'thumb': 'assets/thumbs/steinbock_hancock_marriage_1909.jpg',
     'personIds': ['H_Clarabell', 'H_Ahnfeldt', 'H_Anna'], 'sourceId': 'X48',
     'transcription': 'State of Montana, County of Lewis and Clark — Marriage License and Certificate. Groom: H. C. Steinbock, residence New York City, N.Y., age 28, not previously married, born Woodbury, New Jersey, son of F. (Ford) Steinbock and Margaret Kutz. Bride: Clara Belle Hancock, residence Helena, Montana, age 33, widow, born Sweden, daughter of Carl Ahnfeldt and Anna Anderson. “I … united H. C. Steinbock and Clara Belle Hancock on the 17th day of August 1909 at Helena”; officiant Charles E. Miller; filed 18 September 1909.',
     'translation': '', 'language': 'English',
     'context': 'Clara, widowed seven months after John A. Hancock’s murder, married H. C. (Harry C.) Steinbock at Helena. The license names her parents as Carl Ahnfeldt and Anna Anderson, correcting the derivative “Anna Lindquist.”',
     'credit': 'Ancestry, Montana, U.S., County Marriages, 1865–1987, collection 61578, record 90580530, image 48279_555436-00102 (public preview)', 'featured': False},
    {'id': 'a_steinbock_remarriage_1918', 'title': 'Whatcom County marriage certificate — Harry C. and Clara B. Steinbock, 1918', 'date': '17 June 1918', 'place': 'Bellingham, Whatcom County, Washington', 'kind': 'record',
     'image': 'assets/docs/steinbock_remarriage_1918.jpg', 'thumb': 'assets/thumbs/steinbock_remarriage_1918.jpg',
     'personIds': ['H_Clarabell', 'H_Ahnfeldt', 'H_Anna'], 'sourceId': 'X49',
     'transcription': 'Washington State Board of Health, Certificate of Marriage, License No. 3894. Groom: Harry C. Steinbock, residence Seattle, age 39, second marriage, born N.J., father Ford Steinbock (b. N.J.), mother Marguerite Kutz (b. N.J.). Bride: Mrs Clara B. Steinbock, residence Seattle, third marriage, born Sweden, father Carl Ahnfeldt (b. Sweden), mother Anna Anderson (b. Sweden). “Maiden Name of the Bride, if she was previously Married”: “Clara Belle Hancock.” Married 17 June 1918 in Bellingham, Whatcom County, Washington.',
     'translation': '', 'language': 'English',
     'context': 'Harry and Clara Steinbock’s remarriage (her third marriage, his second) after a probable divorce about 1915. The certificate again names her parents Carl Ahnfeldt and Anna Anderson and her maiden name Clara Belle Hancock; in 1920 the couple shared a census sheet in King County with Sidney Hancock.',
     'credit': 'Ancestry, Washington, U.S., Marriage Records, 1854–2013, collection 2378, record 6456764, image 45654_B283975-01619 (public preview)', 'featured': False},
    {'id': 'a_charles_lipscombe_death_1953', 'title': 'Death certificate of Charles Bromer [Bromes] Lipscombe, 1953', 'date': '2 March 1953', 'place': 'Seattle, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/charles_bromes_lipscombe_death_certificate_1953.jpg', 'thumb': 'assets/thumbs/charles_bromes_lipscombe_death_certificate_1953.jpg',
     'personIds': ['H_Charles', 'H_Sarah', 'H_Violet', 'H_FrederickGeorgeLipscomb', 'H_MaryAnnLaw'], 'sourceId': 'X71',
     'transcription': 'Washington State Department of Health, Certificate of Death, State File No. 4715. Charles Bromer Lipscombe; male; white; widowed; died 2 March 1953 at 8523 12th N.W., Seattle, King County, Washington; usual residence Seattle; length of stay 45 years; occupation “Sewing Machine Mechanic”; born 30 August 1869 at London, England; father “Fredrick Lipscombe”; mother’s maiden name “Mary Ann Law”; informant “Family Records”; removal 4 March 1953 to A. A. Wright & Son, Seattle.',
     'translation': '', 'language': 'English',
     'context': 'Violet’s father’s death certificate names his London birth, occupation, parents Frederick Lipscombe and Mary Ann Law, and 45 years in the U.S. The middle name is handwritten “Bromer,” while his 1890 marriage records read “Bromes”; the 1869 birth index gives only Charles.',
     'credit': 'Washington State Archives, Digital Archives, Department of Health death certificates, record AC8A4EBE004E613271BABF726B62A042', 'featured': True},
    {'id': 'a_sarah_lipscombe_death_1945', 'title': 'Death certificate of Sarah Ann Burgess Lipscombe, 1945', 'date': '22 August 1945', 'place': 'Seattle, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/sarah_ann_lipscombe_death_certificate_1945.jpg', 'thumb': 'assets/thumbs/sarah_ann_lipscombe_death_certificate_1945.jpg',
     'personIds': ['H_Sarah', 'H_Charles', 'H_Violet', 'H_WilliamBurgess', 'H_EdithShort'], 'sourceId': 'X72',
     'transcription': 'Washington State Department of Health, Certificate of Death, State File No. 3676, Registration No. 8797. Sarah Ann Lipscombe; female; white; married; husband “Charles”; died 22 August 1945 at 8051 19th N.E., Seattle, King County, Washington; length of stay 38 years; born 22 August 1870 at Bristol, England; occupation “Housewife”; father “William Burgess” (born England); mother “Edith Short” (born England); informant “Family Records”; burial/removal 27 August 1945, Washelli, by Arthur A. Wright & Son.',
     'translation': '', 'language': 'English',
     'context': 'Violet’s mother’s death certificate gives her Bristol birth and parents William Burgess and Edith Short. The father’s full forename is unresolved: her 1890 marriage index says William Henry, the 1871 Clifton marriage index for Edith Short says William Dawe, and this certificate says only William.',
     'credit': 'Washington State Archives, Digital Archives, Department of Health death certificates, record 683B13BE0966FCCF0769BC9500EC8D1A', 'featured': True},
    {'id': 'a_winifred_lipscombe_fix_marriage_1926', 'title': 'King County marriage certificate — Leo Fix and Winifred Geraldine Lipscombe, 1926', 'date': '25 July 1926', 'place': 'Highland Park, King County, Washington', 'kind': 'record',
     'image': 'assets/docs/winifred_lipscombe_fix_marriage_1926.jpg', 'thumb': 'assets/thumbs/winifred_lipscombe_fix_marriage_1926.jpg',
     'personIds': ['H_Winifred', 'H_Charles', 'H_Sarah', 'H_Violet', 'H_Sidney'], 'sourceId': 'X73',
     'transcription': 'State of Washington, County of King — Marriage Certificate No. 97094. License dated 23 July 1926. “This Certifies, that the undersigned … did on the 25th day of July A.D. 1926, at the Highland Park M.E. Church … join in Lawful Wedlock … Leo Fix … and Winifred Geraldine Lipscombe … in the presence of Charles Lipscombe and Sarah Anne Lipscombe witnesses.” Officiant William C. Bowman. Filed July 30 1926. King County reference kingcoarchmcvol12_622.',
     'translation': '', 'language': 'English',
     'context': 'Winifred Geraldine Lipscombe’s marriage certificate names Charles and Sarah Anne Lipscombe as witnesses — direct evidence that the Winifred born at Mile End in 1895 was their daughter. Winifred married seven weeks after Violet and Sidney Hancock, with the same officiant; the Hancock certificate names “Winifred S. Lipscombe” as witness.',
     'credit': 'Washington State Archives, Digital Archives, King County marriage records, record 4AFAA7364AF2D9C5E55796C9FB10CCFB', 'featured': False},
    {'id': 'a_israel_goldstein_gravestone', 'title': 'Gravestone of Israel Goldstein — Hebrew name Yisrael bar Moshe Aharon', 'date': '1943 (stone); photographed 2022', 'place': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'kind': 'photograph',
     'image': 'assets/photos/israel_goldstein_gravestone.jpg', 'thumb': 'assets/thumbs/israel_goldstein_gravestone.jpg',
     'personIds': ['M_Israel', 'M_MosheAharon', 'M_SarahG'], 'sourceId': 'X85',
     'transcription': 'BELOVED FATHER / ISRAEL GOLDSTEIN / SEPT. 14, 1943 – AGE 70. Hebrew: ישראל בר משה אהרן — Yisrael bar Moshe Aharon (“Israel son of Moses Aaron”).',
     'translation': 'Israel son of Moses Aaron.', 'language': 'English / Hebrew',
     'context': 'The Hebrew line on Israel Goldstein’s stone names his father, Moshe Aaron, matching the Michigan death index’s parents “Moses Aaron, Sarah” and the JRI-Poland birth entry for Izrael Goldsztejn at Piotrków Trybunalski in 1873, act 97. The age 70 supports 1873 rather than the 1879 birth year in the death index.',
     'credit': 'Find a Grave memorial 233695715; photograph by Love Always Renee (2022)', 'featured': False},
    {'id': 'a_hannah_goldstein_gravestone', 'title': 'Gravestone of Hannah Goldstein — Hebrew name Chana bat Mordechai David', 'date': '1940 (stone); photographed 2022', 'place': 'Clover Hill Park Cemetery, Birmingham, Michigan', 'kind': 'photograph',
     'image': 'assets/photos/hannah_goldstein_gravestone.jpg', 'thumb': 'assets/thumbs/hannah_goldstein_gravestone.jpg',
     'personIds': ['M_HannahG', 'M_Abraham', 'M_MordechaiDavid', 'M_RoseJak'], 'sourceId': 'X85',
     'transcription': 'BELOVED MOTHER / HANNAH GOLDSTEIN / MAY 19, 1940 – AGE 62. Hebrew: חנה בת מרדכי דוד — Chana bat Mordechai David (“Hannah daughter of Mordechai David”).',
     'translation': 'Hannah daughter of Mordechai David.', 'language': 'English / Hebrew',
     'context': 'The stone names Hannah’s father as Mordechai David. Abraham Jakubowitz’s joint stone names the same father, and the Michigan death indexes give both mothers as Rose. The shared names make Hannah and Abraham probably siblings — and their children David Morton and Goldie Jakubowitz probably first cousins. The link is an inference, rated medium-high.',
     'credit': 'Find a Grave memorial 233695706; photograph by Love Always Renee (2022)', 'featured': False},
    {'id': 'a_abraham_dora_jakubowitz_gravestone', 'title': 'Joint gravestone of Abraham and Dora Jakubowitz — Hebrew names', 'date': '1948 / 1964 (stone); photographed 2023', 'place': 'Machpelah Cemetery, Ferndale, Michigan', 'kind': 'photograph',
     'image': 'assets/photos/abraham_dora_jakubowitz_gravestone.jpg', 'thumb': 'assets/thumbs/abraham_dora_jakubowitz_gravestone.jpg',
     'personIds': ['M_Abraham', 'M_Dora', 'M_MordechaiDavid', 'M_YisraelBaruch'], 'sourceId': 'X85',
     'transcription': 'JAKUBOWITZ. Right: BELOVED FATHER / ABRAHAM / 1878–1948. Hebrew: אברהם בן ר׳ מרדכי דוד — Avraham ben R’ Mordechai David. Left: BELOVED MOTHER / DORA / 1878–1964. Hebrew: דבורה זיסל בת ר׳ ישראל ברוך — Dvora Zisl bat R’ Yisrael Baruch.',
     'translation': 'Abraham son of Rabbi Mordechai David; Dvora Zisl daughter of Rabbi Yisrael Baruch.',
     'language': 'English / Hebrew',
     'context': 'The joint stone of Goldie’s parents. The Hebrew names give Abraham’s father as Mordechai David and Dora’s father as Yisrael Baruch. Dora’s stone year 1878 conflicts with the JRI-Poland birth record of 1876 (act 50) and the memorial date of 29 May 1876; 1876 is kept. Abraham’s father matches the father named on Hannah Goldstein’s stone.',
     'credit': 'Find a Grave memorial 51688133 (2023 photograph; the same joint stone is listed on 51688138)', 'featured': True},
]
_existing_artifact_ids = {a['id'] for a in artifacts}
for _a in _new_artifacts:
    if _a['id'] not in _existing_artifact_ids:
        artifacts.append(_a)

# Refresh spouse display names after all renames
for _pid, _p in people.items():
    for _sp in _p.get('spouses', []):
        if _sp.get('id') in people:
            _sp['name'] = people[_sp['id']].get('displayName', _sp.get('name', ''))
