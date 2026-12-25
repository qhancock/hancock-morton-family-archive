# -*- coding: utf-8 -*-
p=r'C:\Users\Quinn\HancockFamilyHistory\tools\fd_build.py'
s=open(p,encoding='utf-8').read()
# add fullTitle to meta
s=s.replace(" 'title':'The Hancocks & Mortons',\n", " 'title':'The Hancocks & Mortons',\n 'fullTitle':'The Hancocks & Mortons',\n")
# insert place enrich and cover chapter before data assignment line
anchor=[l for l in s.splitlines() if l.startswith('data={')][0]
extra='''place_meta={
 'oradea':('Romania','Bihor / Transylvania','justus','Nagyvárad · Großwardein · Grosswardein'),
 'hovgyesz':('Hungary','Tolna County','justus','Hogyesz'),
 'seattle':('United States','Washington','hancock',''),
 'mile_end':('England','London','hancock',''),
 'montana':('United States','Montana','hancock',''),
 'toledo':('United States','Ohio','boyer',''),
 'detroit':('United States','Michigan','morton',''),
 'honolulu':('United States','Hawai‘i','morton',''),
 'vincennes':('United States','Indiana','boyer',''),
 'montreal':('Canada','Québec','boyer','Ville-Marie · L’Ancienne-Lorette · Sainte-Anne-de-Bellevue'),
 'anjou':('France','Anjou','boyer',''),
 'perche':('France','Normandy','boyer',''),
 'rochester':('United States','New York','boyer',''),
 'waterloo':('United States','New York','boyer',''),
 'greencastle':('United States','Indiana','boyer',''),
 'wingen':('France','Alsace','boyer','Wingen-sur-Moder'),
}
for pl in places:
    m=place_meta.get(pl['id'],('','','',''))
    pl['country']=m[0]; pl['region']=m[1]; pl['tone']=m[2]
    if m[3]: pl['historicNames']=m[3]
    pl.setdefault('labelOffset',[0,0])

# give chapters descriptive kickers
kickers={'ch1':'Paternal line · Hancock & Lipscombe','ch2':'Oradea · The Schönberger family','ch3':'The Holocaust','ch4':'New world · Seattle','ch5':'Maternal line · Morton & Boyer','ch6':'Deep roots · France, Quebec, Vincennes','ch7':'Geography · Names that outlast empires','ch8':'Method · How we know'}
for ch in chapters:
    if ch.get('id') in kickers: ch['kicker']=kickers[ch['id']]
if not any(ch.get('cover') for ch in chapters):
    cover={
      'id':'cover','cover':True,'number':'0','kicker':'Christmas 2026 · A Family Archive','title':'For the Hancocks & the Mortons',
      'subtitle':'A Family History — from Oradea and the English coast to Puget Sound and Honolulu',
      'paragraphs':[
        'For the Hancocks and the Mortons. This is a living archive: it gathers what records, family memory and photographs can support about four families who met in Seattle in 1956, and it says so where the record stops.',
        'Four lines run through this book: **Hancock and Lipscombe**, from Montana and London to Seattle; **Schönberger and Justus**, from Oradea and Hőgyész to Seattle and Federal Way; **Boyer, Nunnold, Fogerty and Marshall**, from Vincennes, Montreal, Alsace and Rochester to Toledo; and **Morton**, from Detroit and Toledo to Honolulu and back.',
        '**Documented** means a record or near-contemporary account says it. **Family-reported** means a relative remembered it or a family memorial printed it. **Lead** means a clue not yet checked. **Open** means no answer yet. Every story has a source; every silence is admitted.'
      ],
      'image':'assets/photos/nanos_family_1920s.jpg','caption':'Madeleine’s family, 1920s. MuchLoved memorial.',
      'pullQuote':'What is remembered is not lost.','personIds':['I001'],'sourceIds':['X07','X22']
    }
    chapters.insert(0,cover)

'''
s=s.replace(anchor, extra+anchor)
open(p,'w',encoding='utf-8').write(s)
print('patched data2')
