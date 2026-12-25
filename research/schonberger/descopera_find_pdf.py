import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for cid in sys.argv[1:]:
    u = 'https://descopera.arhivelenationale.ro/cota/?cid=' + cid
    req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
    h = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')
    print('====', cid, len(h))
    for m in re.finditer(r'''(?:href|src|action|data-[a-z-]+)=["']([^"']+)["']''', h):
        v = m.group(1)
        if re.search(r'pdf|file|get|download|media|viewer|storage', v, re.I):
            print('LINK', v[:400])
    for m in re.finditer(r'''["']([^"']*BH-FD-[^"']*)["']''', h):
        print('FILE', m.group(1)[:300])
    for m in re.finditer(r'''["']([^"']*\.pdf[^"']*)["']''', h, re.I):
        print('PDF', m.group(1)[:300])
