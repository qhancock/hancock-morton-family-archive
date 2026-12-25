import re, html, urllib.request
req=urllib.request.Request('https://mrs-justus.muchloved.com',headers={'User-Agent':'Mozilla/5.0'})
s=urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore')
pat=re.compile(r'<img src="(https://images\.muchloved\.com/[^"]+?)"\s+alt="([^"]*)"',re.S)
items=[(html.unescape(a).strip(),html.unescape(u)) for u,a in pat.findall(s)]
print(len(items))
for i,(a,u) in enumerate(items):
    print(i, a)
