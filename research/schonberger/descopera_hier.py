import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
cid = sys.argv[1]
u = 'https://descopera.arhivelenationale.ro/cota/?cid=' + cid
req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
h = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')
# anchors with text
for m in re.finditer(r'<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', h, re.S):
    href = m.group(1)
    txt = re.sub(r'<[^>]+>', ' ', m.group(2))
    txt = re.sub(r'\s+', ' ', txt).strip()
    if 'cid=' in href and (txt or 'cota' in href):
        print(txt[:120], '=>', href[:200])
    elif re.search(r'arhiv|fond|colect|regist|nivel|struct|tree|copil', href, re.I):
        print('LINK', txt[:80], '=>', href[:200])
