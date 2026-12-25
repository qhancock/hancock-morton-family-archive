import glob,re,io,html
for f in sorted(glob.glob('captures/oradeajc_*')):
    raw=open(f,'rb').read()
    try: t=raw.decode('utf-8')
    except: t=raw.decode('cp1252',errors='replace')
    txt=re.sub(r'(?is)<script.*?</script>|<style.*?</style>','',t)
    txt=html.unescape(re.sub(r'<[^>]+>',' ',txt))
    txt=re.sub(r'\s+',' ',txt)
    for m in re.finditer('SCH[OÖ]NBERGER|SCHOENBERGER',txt,re.I):
        s=max(0,m.start()-120); e=min(len(txt),m.end()+180)
        print(f.split('oradeajc_')[1], '::', txt[s:e])
        print('---')
