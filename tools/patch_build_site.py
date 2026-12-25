p=r'C:\Users\Quinn\HancockFamilyHistory\tools\build_site.py'
s=open(p,encoding='utf-8').read()
old='''        for c in (p.get("children") or []) + (p.get("siblings") or []):
            if c not in pids:
                w.append(f"person '{p.get('id')}': related id '{c}' is not a known person id")
'''
new='''        for c in (p.get("children") or []) + (p.get("siblings") or []):
            cid = c.get("id") if isinstance(c, dict) else c
            if cid not in pids:
                w.append(f"person '{p.get('id')}': related id '{cid}' is not a known person id")
'''
if old not in s: print('old relation block not found')
s=s.replace(old,new)
old2='''        if p.get("portrait") and not (SITE / p["portrait"]).exists():
            w.append(f"person '{p.get('id')}': portrait '{p.get('portrait')}' not found under site/")
'''
new2='''        portrait = p.get("portrait")
        psrc = portrait.get("src") if isinstance(portrait, dict) else portrait
        if psrc and not re.match(r"^(https?:|data:)", psrc) and not (SITE / psrc).exists():
            w.append(f"person '{p.get('id')}': portrait '{psrc}' not found under site/")
'''
if old2 not in s: print('old portrait block not found')
s=s.replace(old2,new2)
open(p,'w',encoding='utf-8').write(s)
print('patched build_site validation')
