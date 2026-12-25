import re,io
t=io.open(r'captures/yadvm-schonberger-details.txt',encoding='utf-8').read()
blocks=re.split(r'={10} (\d+) ={10}',t)
out=[]
for i in range(1,len(blocks),2):
    rid=blocks[i]; txt=blocks[i+1]
    m=re.search(r'Home > Collections > Names > ([^\n]+)',txt)
    title=m.group(1).strip() if m else '?'
    det=re.findall(r'Record Details.{0,40}?Submit corrections and additions\s+(.*?)\s+\d+\s+\* Automatic translation',txt,re.S)
    out.append('\n===== '+rid+' | '+title+' =====')
    for j,d in enumerate(det[:8]):
        lines=[x.strip() for x in d.split('\n') if x.strip()]
        # pair up key/value
        pairs=[]
        for k in range(0,len(lines)-1,2):
            pairs.append(lines[k]+': '+lines[k+1])
        out.append('  DETAIL %d: %s'%(j+1,' | '.join(pairs)[:1200]))
io.open(r'captures/yadvm-parsed.txt','w',encoding='utf-8').write('\n'.join(out))
