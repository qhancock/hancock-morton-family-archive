import re, html, urllib.request, os
req=urllib.request.Request('https://mrs-justus.muchloved.com',headers={'User-Agent':'Mozilla/5.0'})
s=urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore')
pat=re.compile(r'<img src="(https://images\.muchloved\.com/[^"]+?)"\s+alt="([^"]*)"',re.S)
items=[(html.unescape(a).strip(),html.unescape(u)) for u,a in pat.findall(s)]
sel={0:'madeleine_portrait',1:'nanos_family_1920s',2:'nano_1930s',4:'nano_marta_apu_1940s',8:'marta_nano_1948',9:'nano_peter_1948',11:'marta_nano_apu_1950s',22:'nano_greg_1960s',32:'greg_chris_nano_1970s',47:'justus_family_1985',55:'hungary_1985',64:'nano_fredi_brazil_1990s',79:'fredi_marta_nano_2000s',80:'goldie_nano_2000s',93:'family_2002',106:'hawaii_2003_nano_julia_sydney',109:'greg_goldie_wedding_2003',122:'justus_family_2005',124:'nano_2006',138:'school_mourns'}
outdir=r'C:\Users\Quinn\HancockFamilyHistory\site\assets\photos'; os.makedirs(outdir,exist_ok=True)
for i,name in sel.items():
    a,u=items[i]
    base=u.split('?')[0]+'?t=635991215958800000'
    req=urllib.request.Request(base,headers={'User-Agent':'Mozilla/5.0'})
    try:
        data=urllib.request.urlopen(req,timeout=30).read()
        open(os.path.join(outdir,name+'.jpg'),'wb').write(data)
        print(i,name,len(data),a)
    except Exception as e: print('ERR',i,name,e)
