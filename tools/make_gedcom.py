# -*- coding: utf-8 -*-
import json, os, re
ROOT=r'C:\Users\Quinn\HancockFamilyHistory'
d=json.load(open(os.path.join(ROOT,'site','data','family.json'),encoding='utf-8'))
people={p['id']:p for p in d['people']}
# map ids to GEDCOM xrefs
ids={pid:f'@{i+1}@' for i,pid in enumerate(people)}
# families from co-parent children
fam_pairs=[]
seen=set()
for p in d['people']:
    fa,mo=p.get('father'),p.get('mother')
    if fa and mo and fa in people and mo in people:
        key=tuple(sorted([fa,mo]))
        if key not in seen:
            seen.add(key); fam_pairs.append((key[0],key[1]))
# extra spouse pairs with no children from spouses arrays
for p in d['people']:
    for s in p.get('spouses',[]):
        if s.get('id') in people:
            key=tuple(sorted([p['id'],s['id']]))
            if key not in seen:
                seen.add(key); fam_pairs.append((key[0],key[1]))
fam_of_pair={pair:f'@F{i+1}@' for i,pair in enumerate(fam_pairs)}
child_fam={}
for p in d['people']:
    fa,mo=p.get('father'),p.get('mother')
    if fa and mo and fa in people and mo in people:
        child_fam[p['id']]=fam_of_pair[tuple(sorted([fa,mo]))]

def clean_date(s):
    if not s: return ''
    s=str(s)
    m=re.match(r'^(\d{4})-(\d{2})-(\d{2})',s)
    if m: return f'{m.group(1)}-{m.group(2)}-{m.group(3)}'
    m=re.match(r'^(\d{4})',s)
    return m.group(1) if m else s[:40]

lines=[]
def add(level,tag,val=''):
    lines.append(f'{level} {tag} {val}'.rstrip())
add(0,'HEAD'); add(1,'SOUR','Hancock-Morton Family History'); add(1,'SUBM','@SUB1@'); add(1,'GEDC'); add(2,'VERS','5.5.1'); add(2,'FORM','LINEAGE-LINKED'); add(1,'CHAR','UTF-8'); add(1,'LANG','en'); add(1,'DATE','25 DEC 2026')
add(0,'@SUB1@','SUBM'); add(1,'NAME','Hancock-Morton Family History Archive'); add(1,'NOTE','A living family archive; confidence labels and open questions are documented in site/data/family.json and research/.')
# individuals
for p in d['people']:
    x=ids[p['id']]
    add(0,x,'INDI')
    given=p.get('given',''); sur=p.get('surname','')
    name=(given+' /'+(sur or '')+'/').strip()
    add(1,'NAME',name)
    sex={'M':'M','F':'F'}.get(p.get('sex',''),'U'); add(1,'SEX',sex)
    b=p.get('birth') or {}; dd=p.get('death') or {}
    bd=clean_date(b.get('date') or b.get('display') if not p.get('living') else '')
    if bd and ('living' not in bd.lower()) and ('private' not in bd.lower()):
        add(1,'BIRT'); add(2,'DATE',bd)
        if b.get('place'): add(2,'PLAC',b['place'])
    ddte=clean_date(dd.get('date') or dd.get('display'))
    if ddte and ddte!='Living' and 'private' not in ddte.lower():
        add(1,'DEAT'); add(2,'DATE',ddte)
        if dd.get('place'): add(2,'PLAC',dd['place'])
    if p.get('summary'): add(1,'NOTE',str(p['summary']).replace('\n',' ')[:900])
    for c in p.get('children',[]):
        cid=c.get('id') if isinstance(c,dict) else c
        if cid in people and cid in child_fam:
            add(1,'FAMS',child_fam[cid])
    # families as spouse
    for pair,fid in fam_of_pair.items():
        if p['id'] in pair:
            add(1,'FAMS',fid)
    if p.get('sources'):
        for sid in p['sources'][:8]:
            add(1,'SOUR',sid)
# families
for pair,fid in fam_of_pair.items():
    a,b=pair
    add(0,fid,'FAM'); add(1,'HUSB',ids[a]) if people[a].get('sex')=='M' else add(1,'WIFE',ids[a])
    add(1,'WIFE',ids[b]) if people[a].get('sex')=='M' else add(1,'HUSB',ids[b])
    for c in people[a].get('children',[]):
        cid=c.get('id') if isinstance(c,dict) else c
        if cid in people and people[cid].get('father')==a and people[cid].get('mother')==b:
            add(1,'CHIL',ids[cid])
        elif cid in people and people[cid].get('father')==b and people[cid].get('mother')==a:
            add(1,'CHIL',ids[cid])
add(0,'TRLR')
out=os.path.join(ROOT,'family.ged')
open(out,'w',encoding='utf-8',newline='\n').write('\n'.join(lines)+'\n')
print('WROTE',out,'individuals',len(people),'families',len(fam_pairs),'lines',len(lines))
