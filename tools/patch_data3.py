p=r'C:\Users\Quinn\HancockFamilyHistory\tools\fd_build.py'
s=open(p,encoding='utf-8').read()
anchor=[l for l in s.splitlines() if l.startswith('data={')][0]
extra='''# Shape relation arrays and portraits for the app drawer
credit_by_portrait={'assets/photos/madeleine_portrait.jpg':'MuchLoved memorial for Madeleine Justus','assets/photos/marta_justus_foldi_portrait.jpg':'Bonney Watson obituary','assets/photos/carl_morton_portrait.jpg':'Walker Funeral Homes obituary','assets/photos/sharon_morton_portrait.jpg':'Walker Funeral Homes obituary'}
for p in people_list:
    port=p.get('portrait')
    if isinstance(port,str) and port:
        p['portrait']={'src':port,'alt':'Portrait of '+p['displayName'],'credit':credit_by_portrait.get(port,'')}
    elif not port:
        p['portrait']=None
    newkids=[]
    for cid in p.get('children',[]):
        cid=cid.get('id') if isinstance(cid,dict) else cid
        if cid in people:
            newkids.append({'id':cid,'name':people[cid]['displayName'],'note':'','confidence':people[cid].get('confidence','family')})
    p['children']=newkids
    newsib=[]
    for sid in p.get('siblings',[]):
        sid=sid.get('id') if isinstance(sid,dict) else sid
        if sid in people:
            newsib.append({'id':sid,'name':people[sid]['displayName'],'note':'','confidence':people[sid].get('confidence','family')})
    p['siblings']=newsib
    for sp in p.get('spouses',[]):
        sp.setdefault('status','')
        sp.setdefault('note','')
        sp.setdefault('confidence','documented')
    if p['id']=='J_Marta':
        p['parentNotes']=[{'name':'Not yet identified','role':'Father','note':'Marta’s biological father is not named in surviving records. Her mother’s earlier married name, Krausz (1951 federal record), is the strongest lead; no first name or birth record has been found.','confidence':'unknown'}]
    if p['id']=='I004':
        p['parentNotes']=[{'name':'Not yet identified','role':'Parents','note':'Carl’s parents have not been identified in the public records searched for this edition. The family lived at 18317 Sorrento, Detroit, in 1960 — the best next lead.','confidence':'unknown'}]

'''
s=s.replace(anchor,extra+anchor)
open(p,'w',encoding='utf-8').write(s)
print('patched data3')
