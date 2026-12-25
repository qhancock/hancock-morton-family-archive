#!/usr/bin/env python
"""Query DuckDuckGo lite and Brave Search HTML for exact-phrase genealogy queries.
Saves parsed results to research/schonberger/search_log/ (raw html kept in a temp dir)."""
import sys, os, re, html, time, urllib.parse, subprocess, json, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # not used strictly
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "search_log")
RAW = os.path.join(os.environ.get("TEMP", "."), "fredi_search_raw")
os.makedirs(OUT, exist_ok=True)
os.makedirs(RAW, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def curl(url, out):
    subprocess.run(["curl.exe", "-s", "-L", "--compressed", "-A", UA,
                    "-H", "Accept-Language: pt-BR,pt;q=0.9,en;q=0.8",
                    url, "-o", out], timeout=60)


def textify(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", "\n", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n", s)
    return s.strip()


def ddg(q, region="br-pt"):
    url = "https://lite.duckduckgo.com/lite/?q=" + urllib.parse.quote(q) + "&kl=" + region
    raw = os.path.join(RAW, "ddg_" + hashlib.md5((q + region).encode()).hexdigest() + ".html")
    curl(url, raw)
    s = open(raw, encoding="utf-8", errors="ignore").read()
    t = textify(s)
    # cut navigation block
    m = re.search(r"(Past Year|Any Time)\n(.*)", t)
    body = m.group(2) if m else t
    return url, body


def brave(q):
    url = "https://search.brave.com/search?q=" + urllib.parse.quote(q)
    raw = os.path.join(RAW, "brave_" + hashlib.md5(q.encode()).hexdigest() + ".html")
    curl(url, raw)
    s = open(raw, encoding="utf-8", errors="ignore").read()
    # extract result blocks
    blocks = re.findall(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>', s, flags=re.S)
    seen = set()
    out = []
    for u, inner in blocks:
        if any(x in u for x in ["brave.com", "search.brave"]):
            continue
        tx = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner))).strip()
        if len(tx) < 12 or (u, tx[:40]) in seen:
            continue
        seen.add((u, tx[:40]))
        out.append(u + " | " + tx[:220])
    return url, "\n".join(out) if out else textify(s)[:3000]


def main():
    engine = sys.argv[1]
    qs = sys.argv[2:]
    for q in qs:
        try:
            if engine == "ddg":
                url, body = ddg(q)
            else:
                url, body = brave(q)
        except Exception as e:
            body = "ERROR " + repr(e)
            url = ""
        fn = os.path.join(OUT, engine + "_" + re.sub(r"[^A-Za-z0-9]+", "_", q)[:80].strip("_") + ".txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write("QUERY: " + q + "\nURL: " + url + "\n\n" + body + "\n")
        print("=" * 10, engine, q)
        print(body[:1500])
        time.sleep(2.5)


if __name__ == "__main__":
    main()
