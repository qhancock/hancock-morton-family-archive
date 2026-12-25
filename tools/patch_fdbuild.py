# -*- coding: utf-8 -*-
import re
p=r'C:\Users\Quinn\HancockFamilyHistory\tools\fd_build.py'
s=open(p,encoding='utf-8').read()
start=s.index('meta = {')
end=s.index('def pkey(p):')
new='''meta = {
 'title':'The Hancocks & Mortons',
 'subtitle':'A Family History — from Oradea and the East End to Puget Sound and Honolulu',
 'edition':'Christmas 2026',
 'rootId':'I001',
 'rootPersonId':'I001',
 'asOf':'25 December 2026',
 'statsNote':'A living archive. Dates and links carry confidence labels; open questions are named, not hidden.',
 'dedication':'For the Hancocks and Mortons — and for everyone whose name was nearly lost.'
}
lines = [
 {'id':'hancock','name':'Hancock','shortName':'Hancock','color':'#3f6f8f','deep':'#2b536d','soft':'#dbe7ee','blurb':'Hancock and Lipscombe — Montana, Mile End and Seattle'},
 {'id':'justus','name':'Justus','shortName':'Justus','color':'#c07a3e','deep':'#915724','soft':'#f3e3d2','blurb':'Schönberger and Justus — Oradea, Hőgyész and Seattle'},
 {'id':'morton','name':'Morton','shortName':'Morton','color':'#557a5b','deep':'#3a5c40','soft':'#dfe9df','blurb':'Morton — Detroit, Toledo and Honolulu'},
 {'id':'boyer','name':'Boyer','shortName':'Boyer','color':'#a8586a','deep':'#7f3d4d','soft':'#f0dde2','blurb':'Boyer, Nunnold, Marshall and Mackin — Vincennes, Montreal, Alsace, Ireland'}
]
def conf_key(c):
    c=(c or '').lower()
    if c in ('high','medium-high','documented'): return 'documented'
    if c in ('family','family-reported'): return 'family'
    if c in ('unknown','open',''): return 'unknown'
    return 'lead'
for p in people.values():
    p['confidenceLevel']=p.get('confidence','')
    p['confidence']=conf_key(p.get('confidence'))
for e in events:
    e['confidenceLevel']=e.get('confidence','')
    e['confidence']=conf_key(e.get('confidence'))
for a in artifacts:
    a['kind']={'photograph':'Photograph','record':'Record','testimony':'Testimony','film':'Film','document plate':'Record'}.get(a.get('kind'),a.get('kind',''))
'''
s=s[:start]+new+s[end:]
# downloads block replace
ds=s.index('downloads = [')
de=s.index(']\ndata=',ds)+1
dnew='''downloads = [
 {'label':'Read & print the book','href':'book.html','description':'The illustrated chapters in a clean, print-ready edition.'},
 {'label':'Download printable PDF','href':'Hancock_Morton_Family_History.pdf','description':'The full family history as a PDF, ready to print and bind.'},
 {'label':'GEDCOM family file','href':'family.ged','description':'Import the family tree into any genealogy program.'},
 {'label':'Download the family data','href':'data/family.json','description':'Every person, source, place, event and artifact in one JSON file.'}
]'''
s=s[:ds]+dnew+s[de:]
open(p,'w',encoding='utf-8').write(s)
print('patched fd_build')
