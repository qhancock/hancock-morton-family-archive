#!/usr/bin/env python
"""Search Lycos (meta web search) and save parsed result snippets. Pace politely."""
import sys, os, re, html, time, urllib.parse, subprocess, hashlib

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "search_log")
RAW = os.path.join(os.environ.get("TEMP", "."), "fredi_search_raw")
os.makedirs(OUT, exist_ok=True); os.makedirs(RAW, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def lycos(q, page=1):
    url = "https://www.lycos.com/search?q=" + urllib.parse.quote(q)
    if page > 1:
        url += "&page=%d" % page
    raw = os.path.join(RAW, "lycos_" + hashlib.md5((q + str(page)).encode()).hexdigest() + ".html")
    subprocess.run(["curl.exe", "-s", "-L", "--compressed", "-A", UA, "--max-time", "40", url, "-o", raw], timeout=60)
    s = open(raw, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
    t = re.sub(r"<[^>]+>", "\n", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t).strip()
    i = t.find("Search results")
    j = t.find("\nNews\n")
    body = t[i:j] if i >= 0 and j > i else (t[i:] if i >= 0 else t)
    return url, body


if __name__ == "__main__":
    queries = []
    for a in sys.argv[1:]:
        if a.startswith("@"):
            with open(a[1:], "r", encoding="utf-8") as f:
                queries.extend([l.strip() for l in f if l.strip()])
        else:
            queries.append(a)
    for q in queries:
        url, body = lycos(q)
        fn = os.path.join(OUT, "lycos_" + re.sub(r"[^A-Za-z0-9]+", "_", q)[:80].strip("_") + ".txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write("QUERY: " + q + "\nURL: " + url + "\n\n" + body + "\n")
        print("=" * 8, q)
        print(body[:1800])
        time.sleep(3)
