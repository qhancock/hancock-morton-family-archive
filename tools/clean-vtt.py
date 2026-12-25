import re, html
p=r'C:\Users\Quinn\AppData\Local\Temp\opencode\quinn-doc\doc.en.vtt'
lines=open(p,encoding='utf-8').read().splitlines()
out=[]; last=''
for l in lines:
    if '-->' in l or l.startswith('WEBVTT') or l.startswith('Kind:') or l.startswith('Language:') or not l.strip(): continue
    l=re.sub(r'<[^>]+>','',l); l=html.unescape(l).strip()
    if l==last: continue
    if l and not l.isdigit(): out.append(l); last=l
print('\n'.join(out))
