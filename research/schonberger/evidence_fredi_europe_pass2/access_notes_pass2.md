# Pass-2 access notes (Descoperă / FamilySearch)

**Date:** 2026-12-25

## Descoperă (National Archives of Romania)

- The Oradea civil-registration subfond is `BH-F-00032-01509` ("REGISTRE DE STARE CIVILĂ (Oradea, Episcopia Bihor, Seleuș)", 1895–1920, **100 children**), Descoperă node **9746791**. Children listed via `admin-ajax.php?action=get_node_children` (GET) and saved in `node_children_test_100.json` / `oradea_children_parsed.tsv`.
- Online content is attached as **whole-register PDF parts of ~90–100 MB each**, plus a small `_IDX.pdf` (generated index of names, dates, register page and TIFF image name). There is no page-level image endpoint and no Range support.
- **Oradea birth registers (Oradea – născuți):**

  | Cota | Dates | Descoperă cid | Online files |
  |---|---|---|---|
  | BH-F-00032-01509-00058 | 1914.07.09–1915.06.30 | 9919010 | 6 PDFs + IDX |
  | BH-F-00032-01509-00059 | 1915.06.30–1916.12.22 | 9919011 | 6 PDFs + IDX |
  | BH-F-00032-01509-00060 | 1916.12.22–1918.06.25 | 9919012 | 7 PDFs + IDX |
  | BH-F-00032-01509-00061 | 1918.06.25–1919.10.10 | 9919013 | 6 PDFs + IDX |
  | **BH-F-00032-01509-00062** | **1919.10.10–1920.08.14** | **9919014** | **0 files (catalogue entry only)** |
  | **BH-F-00032-01509-00063** | **1920.08.14–1920.12.31** | **9919015** | **0 files (catalogue entry only)** |
  | BH-F-00032-01509-00087 | 1921.01.01–1921.12.16 | 15534160 | 0 files |
  | BH-F-00032-01509-00088 | 1921.12.16–1921.12.31 | 15534161 | 0 files |
  | BH-F-00032-01509-00089 | 1922.01.01–1923.02.04 | 15534162 | 0 files |
  | BH-F-00032-01509-00090 | 1923.02.04–1924.04.09 | 15534163 | 0 files |
  | **BH-F-00032-01509-00098** (alphabetical birth index) | **1916–1921** | **15534171** | **0 files** |

  Checked by counting `/api/media/file` links in the cota HTML or `files` list from the cota page: 0 for all 1920–1924 registers and the 1916–1921 birth index. The 1919.10.10–1920.08.14 book (00062) is the register that would contain a birth of 31 March 1920. The 1916–1921 alphabetical index would have pointed to the entry but is also not online.

- Cota pages saved: `cota_9919011.html`, `cota_9919012.html`, `cota_9919013.html`, `cota_9919014.html`, `cota_9919015.html`; status table `oradea_birth_books_online_status.tsv/.json`.

- Expected image numbers from the IDX PDFs (`parse_idx.py`, `idx_stats.py`):
  - book 00059: IDX max image ~359; 6 parts (last 23.83 MB) → target image `00059_0309.TIFF` falls in part 05 (`mediaId` 593811, ~98.86 MB).
  - book 00060: IDX max image ~375; 7 parts → target `00060_0342.TIFF` falls in part 07 (`mediaId` 593820, 95,500,425 bytes).
  - book 00033 (marriages 1913–1914): IDX max image ~302; 6 parts → target `00033_0171.TIFF` falls in part 04 (`mediaId` 593676, ~98.85 MB).

- **HTTP access tests (25 Dec 2026):**
  - `HEAD https://descopera.arhivelenationale.ro/api/media/file?id=9919012&type=fisiere&mediaId=593820` → `HTTP/1.1 200`, `Content-Type: application/octet-stream`, `Content-Length: 95500425`, `Content-Disposition: attachment; filename=BH-FD-00032-01509-0060_07.PDF`. No `Accept-Ranges` header.
  - `GET` with `Range: bytes=0-999` → **HTTP 200**, full `Content-Length: 95500425` (Range ignored), 1,392,401 bytes received in 30 s (~45 KB/s).
  - Single-stream speed tests: ~40–57 KB/s per connection; two simultaneous connections each ~55–57 KB/s (per-connection throttle). There is no page-level endpoint in the cota HTML; only links to the `_IDX.pdf` and whole-part PDFs.
  - Another `curl --parallel` attempt was stopped by us at 32 MB (not a server failure). A later 3-stream attempt was killed by the tool's 5-minute background timeout before completion. Final attempt: 3 parallel curl jobs started in a normal (non-`background:true`) shell with a longer allowance; see report for completion status.
- Because the archive does not support byte ranges, an interrupted PDF download cannot be resumed; any restart begins from byte 0.

## FamilySearch

- `https://www.familysearch.org/search/catalog/1452460` and record search URLs redirect logged-out Chrome to `https://ident.familysearch.org/en/identity/login/` (sign-in required). No login was attempted and no images were viewed. "Hungary, Civil Registration, 1895–1980" (collection 1452460) is described as containing browsable images of births to about 1920, including Bihar county, but the catalogue/film numbers could not be inspected logged out.
- FamilySearch was therefore not a usable alternative for reading the 1920 Oradea birth entry in this session.

## Descoperă search form

- Advanced search (`/cautare-campuri/`) is a WordPress ACF form; no simple URL-based name-search endpoint was identified. Name index values used here come from the `_IDX.pdf` files and Hungarian Records' transcription of the Descoperă name index.
