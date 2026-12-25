#!/usr/bin/env python
"""Search Chevra Kadisha (Sao Paulo Jewish cemeteries) grave localization for Schonberger variants."""
import sys, re, html, urllib.request, urllib.parse, http.cookiejar, time

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
BASE = "https://chevrakadisha.org.br"


def query(nome="", sobrenome="", ano="", cemiterio=""):
    cj = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    op.addheaders = [("User-Agent", UA), ("Accept-Language", "pt-BR,pt;q=0.9")]
    page = op.open(BASE + "/localize", timeout=60).read().decode("utf-8", "replace")
    m = re.search(r'name="_token" value="([^"]+)"', page)
    token = m.group(1) if m else ""
    data = urllib.parse.urlencode({"_token": token, "form_type": "search", "nome": nome,
                                   "sobrenome": sobrenome, "ano_falecimento": ano, "cemiterio": cemiterio}).encode()
    req = urllib.request.Request(BASE + "/localize/resultados", data=data, headers={
        "Content-Type": "application/x-www-form-urlencoded", "Referer": BASE + "/localize",
        "User-Agent": UA, "Origin": BASE})
    r = op.open(req, timeout=60)
    return r.geturl(), r.read().decode("utf-8", "replace")


def textify(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", "\n", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n", s)
    return s.strip()


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        parts = arg.split("|")
        nome = parts[0] if len(parts) > 0 else ""
        sob = parts[1] if len(parts) > 1 else ""
        try:
            url, body = query(nome=nome, sobrenome=sob)
            t = textify(body)
            print("=====", repr(arg), "->", url)
            i = t.find("Resultado")
            if i < 0:
                i = t.find("Localize")
            print(t[i:i + 2500] if i >= 0 else t[:2500])
        except Exception as e:
            print("=====", arg, "ERR", repr(e))
        time.sleep(1.5)
