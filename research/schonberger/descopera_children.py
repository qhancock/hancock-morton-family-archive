import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
cid = sys.argv[1]
pat = sys.argv[2] if len(sys.argv) > 2 else ''
u = 'https://descopera.arhivelenationale.ro/cota/?cid=' + cid
req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
h = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')
print('LEN', len(h))
for m in re.finditer(r'<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', h, re.S):
    href = m.group(1)
    txt = re.sub(r'<[^>]+>', ' ', m.group(2))
    txt = re.sub(r'\s+', ' ', txt).strip()
    if 'cid=' in href and (not pat or re.search(pat, txt, re.I)):
        print(txt[:160], '=>', href[:200])
# also look for next/ajax endpoints
for m in re.finditer(r'(api/[a-zA-Z0-9_/\-?=&.]+)', h):
    v = m.group(1)
    if 'media' not in v: print('API', v[:200])
