# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from fd_core import *
from fd_people import *
from fd_places_events import places, events
from fd_artifacts import artifacts
from fd_extra import *  # 25 Dec 2026 addendum: Goldstein/Morton and Ahnfeldt/Steinbock
from fd_followup import *  # 25 Dec 2026 follow-up: sources X39-X88, parents, censuses, artifacts
from fd_justus import *  # 25 Dec 2026 Justus/Friedenthal/Goitein: sources X89-X131, generation fix, extended family
from fd_fredi import *  # 25 Dec 2026 Fredi/Alfredo Schönberger: sources X132-X155, Brazil/Europe follow-up
from fd_browse_dec25 import *  # 25 Dec 2026 browser re-pass ("Pass A"): sources X168-X183, Madeleine entry 931, Krausz, Justus/Friedenthal corrections
from fd_browse_dec25_passb import *  # 25 Dec 2026 browser re-pass ("Pass B"): sources X184-X208, Hancock 1950 census, Lipscombe, Boyer/Marshall, Morton death certificates
from fd_strat_dec26_c1 import *  # 26 Dec 2026 strategy pass C1: sources X209-X236, Fredi/Alfred Schönberger (1953 voyage, 2013 death), Justus arrivals/naturalisation, Braun Katalin correction
from fd_strat_dec26_c2 import *  # 26 Dec 2026 strategy pass C2: sources X237-X266, Hancock/Lipscombe/Steinbock, Nunnold/Wingen, Morton/Goldstein/Jakubowitz

OUT = os.path.join(ROOT, 'site', 'data', 'family.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# add extra source not in core
sources.append({'id':'X30','shortTitle':'Yad Vashem â€” Bandi Schonberger','title':'Page of Testimony â€” Bandi Schonberger','publisher':'Yad Vashem, Hall of Names','date':'undated','url':'https://collections.yadvashem.org/en/names/13744178','type':'Holocaust testimony','reliability':'family testimony, with scan','accessed':'2026-12-24','quote':'Bandi Schonberger was born in Nagyvarad in 1910, son of Armin and Juliska; lived in Oradea; murdered at Auschwitz in 1944.'})
source_ids.add('X30')

# clean relationship fields on deep people now that additions exist
people['I001']['father']='I002'; people['I001']['mother']='I003'
people['I002']['father']='H_Robert'; people['I002']['mother']='J_Marta'
# ensure I004/I005 parents untouched
# clean invalid refs
for pid,p in people.items():
    if p.get('father') not in people: p['father']=None
    if p.get('mother') not in people: p['mother']=None
    p['sources']=[s for s in p.get('sources',[]) if s in source_ids]
# recompute children/siblings + spouses
for pid,p in people.items():
    p['children']=[]; p['siblings']=[]
for pid,p in people.items():
    for par in (p.get('father'),p.get('mother')):
        if par:
            if pid not in people[par]['children']: people[par]['children'].append(pid)
for pid,p in people.items():
    ps=[x for x in (p.get('father'),p.get('mother')) if x]
    sib=set()
    for par in ps:
        for c in people[par]['children']:
            if c!=pid: sib.add(c)
    p['siblings']=sorted(sib)
# keep existing spouses but purge invalid and dedupe (keep explicit name-only spouses without an id)
for pid,p in people.items():
    seen=set(); ns=[]
    for s in p.get('spouses',[]):
        sid=s.get('id')
        if sid in people:
            key=sid
        elif not sid and s.get('name'):
            key=('name',s.get('name'))
        else:
            continue
        if key not in seen:
            seen.add(key); ns.append(s)
    p['spouses']=ns
# add co-parent spouses where missing (only for actual parents in data)
for pid,p in people.items():
    ps=[x for x in (p.get('father'),p.get('mother')) if x]
    if len(ps)==2:
        a,b=ps
        for x,y in ((a,b),(b,a)):
            if not any(s.get('id')==y for s in people[x]['spouses']):
                people[x]['spouses'].append({'id':y,'name':people[y]['displayName'],'date':'','place':'','note':'Co-parent'})

# sanitize content refs
for e in events:
    e['personIds']=[x for x in e.get('personIds',[]) if x in people]
    e['sourceIds']=[x for x in e.get('sourceIds',[]) if x in source_ids]
    if e.get('placeId') not in {p['id'] for p in places}: e['placeId']=''
for a in artifacts:
    a['personIds']=[x for x in a.get('personIds',[]) if x in people]
    if a.get('sourceId') not in source_ids: a['sourceId']=''
for pl in places:
    pl['personIds']=[x for x in pl.get('personIds',[]) if x in people]
    pl['eventIds']=[x for x in pl.get('eventIds',[]) if x in {e['id'] for e in events}]

# Chapters: load story_draft.json if available
chapters = []
story_json = os.path.join(ROOT,'research','story_chapters.json')
if os.path.exists(story_json):
    try:
        sj=json.load(open(story_json,encoding='utf-8'))
        if isinstance(sj,dict) and sj.get('chapters'):
            chapters=sj['chapters']
    except Exception as ex:
        print('story_draft parse warning:', ex)

if not chapters:
    chapters = [
     {'id':'ch1','number':'01','kicker':'Paternal line','title':'The Painter from Montana','subtitle':'Sidney Hancock, Violet Lipscombe, and the road to Seattle','paragraphs':['This chapter is being prepared from the research dossiers.','Sidney A. Hancock was born on 19 May 1899 in Montana, the son of John Hancock and Clarabell Ahnsefeldt as recorded on his death certificate. He became a painter in Seattle and in 1926 married Violet May Lipscombe, who had been born in Mile End, East London, in 1898. Their son Robert S. Hancock married Marta Justus in 1956.'],'image':'assets/photos/greg_goldie_wedding_2003.jpg','caption':'Madeleine â€œNanoâ€ Justus with Gregory Hancock and Goldie Morton on their wedding day, June 2003.','pullQuote':'Two certificates, a marriage and a death, carry a family across an ocean and a century.','personIds':['H_Sidney','H_Violet','H_Robert'],'sourceIds':['X01','X02','X03','X04']},
     {'id':'ch2','number':'02','kicker':'Oradea','title':'The World of Magda SchÃ¶nberger','subtitle':'A Jewish childhood in NagyvÃ¡rad, 1916â€“1944','paragraphs':['Madeleine Joan Justus was born Magda (Magdalena) SchÃ¶nberger on 2 October 1916 in NagyvÃ¡rad, then Austria-Hungary and now Oradea, Romania, to JenÅ‘ Schonberger and Janka nÃ©e Berger.','She studied at the University of Cluj, graduating in 1936, and trained in Vienna as a Montessori teacher. Her daughter Marta was born in 1937.'],'image':'assets/photos/nanos_family_1920s.jpg','caption':'Madeleineâ€™s family, 1920s.','pullQuote':'A name can outlast an empire.','personIds':['J_Madeleine','J_Jeno','J_Janka'],'sourceIds':['X06','X07','X09']},
     {'id':'ch3','number':'03','kicker':'Holocaust','title':'What Was Hidden, What Endured','subtitle':'Hiding Marta, surviving Auschwitz, returning home','paragraphs':['As deportations approached in 1944, Madeleine hid her seven-year-old daughter Marta with a Christian couple, posing as their developmentally disabled daughter.','Madeleine was deported to Auschwitz with her sister Gabriella. Gabriella died on a death march in 1945. Madeleine returned to Oradea in July 1945 to the daughter she had hidden.'],'image':'assets/docs/yad_gabriela_stern_page_of_testimony.jpg','caption':'Tibor Sternâ€™s Page of Testimony for his wife Gabriella, 1999.','pullQuote':'Her motherâ€™s decisions kept her alive.','personIds':['J_Madeleine','J_Marta','J_Gabriella','J_Tibor'],'sourceIds':['X11','X12','X13','X22']},
     {'id':'ch4','number':'04','kicker':'New world','title':'New York, Seattle, and the House That Justus Built','subtitle':'1948â€“2016','paragraphs':['Madeleine married George Robert Justus, a builder from HÅ‘gyÃ©sz, Hungary. Their sons Peter and Robert were born in New York.','The family moved to Seattle in 1949. In 1951 Madeleine founded what became the first private Montessori school in the Pacific Northwest; George built cedar homes that were shipped around the world.'],'image':'assets/photos/madeleine_portrait.jpg','caption':'Madeleine Justus, â€œNano.â€','pullQuote':'She began again in a borrowed language, and built a school.','personIds':['J_Madeleine','J_George','J_Peter','J_Robert'],'sourceIds':['X06','X07','X08','X10','X16']},
     {'id':'ch5','number':'05','kicker':'Maternal line','title':'Toledo, Detroit, Honolulu','subtitle':'The Mortons and Boyers','paragraphs':['Sharon Cecilia Boyer was born in Toledo in 1940, the eldest of ten children of Paul and Mary Boyer. Carl Bernard Morton was born in Detroit in 1938.','They married in 1966 and moved to Honolulu in 1972. Carl delivered more than ten thousand babies and helped found the Pacific In Vitro Fertilization Institute. Their daughter Goldie married Gregory Hancock in 2003.'],'image':'assets/photos/carl_morton_portrait.jpg','caption':'Dr. Carl Bernard Morton.','pullQuote':'Over ten thousand babies â€” and a family of their own.','personIds':['I004','I005','I003'],'sourceIds':['X18','X19']},
     {'id':'ch6','number':'06','kicker':'Deep roots','title':'The Long French-Canadian Road','subtitle':'From Anjou and the St. Lawrence to Vincennes and Toledo','paragraphs':['The Boyer line reaches back to Ã‰tienne Boyer of Fontaine-Milon, Anjou, who came to New France about 1660. His descendants lived near Montreal before Louis-Hector Boyer settled at Vincennes, Indiana, in the 1750s.','From the same broad Catholic world come the Nunnolds of the German Palatinate, the Marshalls of Alsace, and the Mackins of Ireland.'],'image':'assets/photos/justus_family_1985.jpg','caption':'The Justus family, 1985.','pullQuote':'Before Ohio there was Indiana; before Indiana, Quebec; before Quebec, Anjou.','personIds':['I048','I034','I008','I018'],'sourceIds':['S33','S30','S09','S59']},
     {'id':'ch7','number':'07','kicker':'Geography','title':'Names That Outlast Empires','subtitle':'Oradea, London, Montana, Seattle, Honolulu','paragraphs':['NagyvÃ¡rad became Oradea; the Austria-Hungary of Madeleineâ€™s birth became Romania. The East End of Violetâ€™s birth became a memory carried across an ocean.','Each generation moved, and each move left a record: a birth index, a marriage certificate, a census line, a death certificate, a testimony.'],'image':'assets/photos/nano_frida_none.jpg' if False else 'assets/photos/fredi_marta_nano_2000s.jpg','caption':'Fredi, Marta and Nano.','pullQuote':'Every family is a map with missing places.','personIds':['J_Madeleine','H_Violet','H_Sidney','I003'],'sourceIds':['X01','X02','X03','X12']},
     {'id':'ch8','number':'08','kicker':'Method','title':'How We Know','subtitle':'Sources, silences, and the work ahead','paragraphs':['This archive rests on civil certificates, census records, Yad Vashem testimonies, obituaries, birth indexes, published family trees, photographs and one ten-minute documentary made by Quinn Hancock in 2018.','Some names remain missing or unproved: Marta’s biological father, the identities of Madeleine’s other siblings, the baptism that would prove John A. Hancock’s Nova Scotia parents, how Clara Ahnfeldt acquired her surname, the full name of Sarah Ann Burgess’s father, and the Holocaust victims remembered but not yet named from the documents. They are named here as open questions, not filled with guesses.','If you know a date, a photograph, or a story that belongs here, add it. A family history is never finished.'],'image':'assets/photos/quinn_documentary_thumbnail.jpg','caption':'Quinn Hancockâ€™s 2018 National History Day documentary.','pullQuote':'What is remembered is not lost.','personIds':['I001','J_Madeleine'],'sourceIds':['X22','X25','X07','X18']}
    ]

# normalize chapters
for i,ch in enumerate(chapters):
    ch.setdefault('id', f'ch{i+1}')
    ch.setdefault('number', f'{i+1:02d}')
    ch.setdefault('kicker','')
    ch.setdefault('title','')
    ch.setdefault('subtitle','')
    ch.setdefault('paragraphs',[])
    if isinstance(ch.get('paragraphs'), str):
        ch['paragraphs']=[p.strip() for p in ch['paragraphs'].split('\n\n') if p.strip()]
    ch.setdefault('image','')
    ch.setdefault('caption','')
    ch.setdefault('pullQuote','')
    ch.setdefault('personIds',[])
    ch.setdefault('sourceIds',[])
    ch['personIds']=[x for x in ch.get('personIds',[]) if x in people] if 'people' in globals() else ch.get('personIds',[])
    ch['sourceIds']=[x for x in ch.get('sourceIds',[]) if x in source_ids]

meta = {
 'title':'The Hancocks & Mortons',
 'fullTitle':'The Hancocks & Mortons',
 'subtitle':'A Family History — from Oradea, Częstochowa and the East End to Puget Sound and Honolulu',
 'edition':'Family Edition',
 'rootId':'I001',
 'rootPersonId':'I001',
 'asOf':'26 December 2026',
 'statsNote':'A living archive. Dates and links carry confidence labels; open questions are named, not hidden.',
 'dedication':'For the Hancocks and Mortons — and for everyone whose name was nearly lost.'
}
lines = [
 {'id':'hancock','name':'Hancock','shortName':'Hancock','color':'#3f6f8f','deep':'#2b536d','soft':'#dbe7ee','blurb':'Hancock and Lipscombe'},
 {'id':'justus','name':'Justus','shortName':'Justus','color':'#c07a3e','deep':'#915724','soft':'#f3e3d2','blurb':'Schönberger and Justus'},
 {'id':'morton','name':'Morton','shortName':'Morton','color':'#557a5b','deep':'#3a5c40','soft':'#dfe9df','blurb':'Goldstein, Jakubowitz and Morton'},
 {'id':'boyer','name':'Boyer','shortName':'Boyer','color':'#a8586a','deep':'#7f3d4d','soft':'#f0dde2','blurb':'Boyer, Nunnold, Marshall and Mackin'}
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
def pkey(p):
    return (p.get('generation') or 99, 0 if str(p.get('id','')).startswith('I') else 1, str(p.get('id')))
people_list=sorted(people.values(), key=pkey)
downloads = [
 {'label':'Printable book','href':'book.html','description':'Print-ready HTML edition'},
 {'label':'PDF','href':'Hancock_Morton_Family_History.pdf','description':'Print-ready PDF'},
 {'label':'GEDCOM','href':'family.ged','description':'For genealogy software'},
 {'label':'JSON','href':'data/family.json','description':'All archive data'}
]
eras = [
 {'id':'origins','number':'I','range':'c. 1560–1758','label':'Old Worlds and New France','intro':'Anjou, Normandy, Montreal and Vincennes: the deep roots of the Boyer, Lamoureux, Gauder and Seguin families, and the first Boyer in the Illinois Country.'},
 {'id':'long19','number':'II','range':'1830–1913','label':'The Nineteenth Century','intro':'Alsace, Ireland, New York, London and Hungary: the families that would converge on Toledo, Seattle and Oradea.'},
 {'id':'interwar','number':'III','range':'1916–1943','label':'Between Two Wars','intro':'A Jewish childhood in Nagyvárad, a marriage in Seattle, a family in Detroit and Toledo, and a world closing in.'},
 {'id':'war','number':'IV','range':'1944–1945','label':'The Holocaust','intro':'Hiding Marta, deportation from Oradea, Auschwitz, the death marches, and the return.'},
 {'id':'newlife','number':'V','range':'1948–1987','label':'New Lives','intro':'New York and Seattle; a Montessori school and a cedar-home business; a marriage in King County; the Mortons of Detroit; and farewells in Detroit, Toledo and Honolulu.'},
 {'id':'recent','number':'VI','range':'2003–2026','label':'The Living Family','intro':'Weddings, memory, a documentary made by a great-grandson, and two farewells in Toledo.'}
]
era_map={
 'e_etienne_born':'origins','e_etienne_canada':'origins','e_louis_hector_baptism':'origins','e_louis_hector_vincennes':'origins',
 'e_marshall_mackin':'long19','e_nunnold_birth':'long19','e_violet_birth':'long19','e_sidney_birth':'long19','e_paul_birth':'long19','e_george_birth':'long19','e_1898_hancock_marriage':'long19','e_david_birth':'long19','e_goldie_jakubowitz_birth':'long19',
 'e_oradea_birth':'interwar','e_gabriella_birth':'interwar','e_1926_wedding':'interwar','e_clara_death':'interwar','e_1936_cluj':'interwar','e_marta_birth':'interwar','e_carl_birth':'interwar','e_1940_hannah_goldstein_death':'interwar','e_sharon_birth':'interwar','e_1943_israel_goldstein_death':'interwar',
 'e_hiding':'war','e_deportation':'war','e_gabriella_death':'war','e_reunion':'war',
 'e_george_madeleine':'newlife','e_1949_seattle':'newlife','e_1948_abraham_jakubowitz_death':'newlife','e_1950_census':'newlife','e_1950_morton_census':'newlife','e_1951_school':'newlife','e_1951_resolution':'newlife','e_1956_wedding':'newlife','e_greg_birth':'newlife','e_carl_sharon_marry':'newlife','e_honolulu_move':'newlife','e_goldie_birth':'newlife','e_goldie_morton_death':'newlife','e_1974_sidney_death':'newlife','e_marian_death':'newlife','e_david_morton_death':'newlife',
 'e_2003_wedding':'recent','e_marta_death':'recent','e_madeleine_death':'recent','e_documentary':'recent','e_sharon_death':'recent','e_carl_death':'recent',
 # 25 Dec follow-up events
 'e_john_wolfville_1871':'long19','e_clara_birth':'long19','e_john_hancock_death':'long19','e_clara_steinbock_marriage_1909':'long19','e_clara_spokane_1910':'long19',
 'e_lipscombe_marriage_1890':'long19','e_lipscombe_1907_arrival':'long19','e_lipscombe_1910_trip':'long19','e_israel_goldstein_birth':'long19',
 'e_clara_steinbock_remarriage_1918':'interwar','e_clara_king_1920':'interwar','e_florence_bacon_marriage':'interwar','e_winifred_fix_marriage':'interwar',
 'e_david_naturalization_1926':'interwar','e_goldstein_arrival_1921':'interwar','e_goldstein_1930_census':'interwar','e_david_goldie_marriage_1932':'interwar','e_morton_1940_census':'interwar',
 'e_sarah_lipscombe_death':'war','e_charles_lipscombe_death':'newlife',
 # 25 Dec Justus / Friedenthal / Goitein events
 'e_ignac_marriage_1902':'long19','e_lajos_friderika_marriage_1912':'long19','e_rafael_death_1913':'long19','e_ferenc_birth_1915':'long19',
 'e_josef_hodonin_1916':'interwar','e_jozsef_birth_1918':'interwar','e_janos_birth_1920':'interwar','e_benedek_death_1921':'interwar',
 'e_adolfine_death_1927':'interwar','e_hogyesz_kehillah_1929':'interwar',
 'e_george_madeleine_marriage_1946':'newlife','e_krausz_divorce_1946':'newlife','e_krausz_madeleine_marriage_1935':'interwar','e_moricz_nina_marriage_1882':'long19',
 'e_jozsef_erzsebet_marriage_1938':'interwar','e_ferenc_etelka_marriage_1940':'interwar',
 'e_tolna_deportation_1944':'war','e_lajos_friderica_murdered':'war','e_sisters_auschwitz_1944':'war','e_miksa_family_1944':'war','e_ferenc_war_1945':'war',
 'e_janos_brazil_1952':'newlife','e_roberto_birth_1955':'newlife','e_gabor_arrival_1956':'newlife','e_jozsef_haifa_1976':'newlife','e_george_death_1995':'newlife',
 'e_ferenc_death_2003':'recent','e_lidia_death_2005':'recent','e_janos_death_2013':'recent',
 # 25 Dec Fredi / Alfredo Schönberger follow-up events
 'e_jeno_marriage_1914':'long19','e_fredi_birth':'interwar',
 'e_fredi_marriage_1953':'newlife','e_alfred_rio_arrival_1953':'newlife','e_alfred_resp_1953':'newlife','e_madeleine_brazil_1961':'newlife',
 'e_eivor_death_2001':'recent','e_snb_article_2002':'recent','e_snb_articles_2004':'recent',
 # 25 Dec Europe pass-2 correction events
 'e_jeno_death_1945':'war',
 # 25 Dec 2026 browser re-pass ("Pass A")
 'e_schonberger_klein_death_1916':'interwar',
 # 25 Dec 2026 browser re-pass ("Pass B")
 'e_hancock_1950_census':'newlife', 'e_jack_lipscombe_birth':'long19', 'e_jack_lipscombe_death':'recent', 'e_winifred_fix_death':'newlife',
 'e_nunnold_marshall_marriage':'long19', 'e_harold_nunnold_birth':'long19', 'e_charles_boyer_civil_war':'long19', 'e_charles_boyer_death':'long19',
 'e_mary_catherine_nunnold_birth':'interwar', 'e_urbain_tessier_born':'origins', 'e_pierre_you_death':'origins',
 'e_goldstein_czestochowa_marriage_1901':'long19', 'e_herman_goldstein_death_1949':'newlife', 'e_dora_jakubowitz_death_1964':'newlife', 'e_rose_mankoff_death_1954':'newlife',
 # 26 Dec 2026 strategy pass C1 (Fredi/Schönberger + Justus)
 'e_fredi_voyage_1953':'newlife', 'e_fredi_death_2013':'recent', 'e_eivor_inventory_2012':'recent',
 'e_fredi_sao_paulo_1969_1972':'newlife', 'e_jeno_buchenwald_1944':'war', 'e_janos_florida_1949':'newlife',
 'e_justus_arrival_1948':'newlife', 'e_george_arrival_1948':'newlife', 'e_peter_birth_1948':'newlife',
 'e_justus_naturalization_1954':'newlife', 'e_justus_ny_arrivals_1958_1961':'newlife',
 'e_gabor_bano_draft_1942':'interwar', 'e_samuel_friedenthal_census_1905':'long19', 'e_sidney_friedenthal_marriage_1922':'interwar',
 'e_alfred_stockholm_passport_1952':'newlife',
 # 26 Dec 2026 strategy pass C2 (Hancock/Lipscombe, Boyer/Nunnold/Marsal, Morton/Goldstein)
 'e_sidney_wwi_draft_1918':'interwar', 'e_hancock_1871_census':'long19', 'e_hancock_1900_soundex':'long19',
 'e_clara_emigration_1887':'long19', 'e_school_census_jack_1921_1926':'interwar',
 'e_harry_steinbock_draft_1917':'interwar', 'e_harry_steinbock_draft_1942':'interwar', 'e_harry_steinbock_death_1949':'newlife',
 'e_marsal_birth_1811':'long19', 'e_marsal_schantz_marriage_1834':'long19', 'e_chretien_marsal_1841_table':'long19',
 'e_nunnold_parents_marriage_1840':'long19', 'e_nunnold_cousins_1824':'long19', 'e_seneca_directory_1894':'long19',
 'e_toledo_phone_1950':'newlife', 'e_goldsteins_bakery_1936':'interwar', 'e_jakubowitz_bakery_1936':'interwar'
}
for e in events:
    e['era']=era_map.get(e['id'],'recent')
place_meta={
 'oradea':('Romania','Bihor / Transylvania','justus','Nagyvárad · Großwardein · Grosswardein'),
 'hovgyesz':('Hungary','Tolna County','justus','Hogyesz'),
 'seattle':('United States','Washington','hancock',''),
 'mile_end':('England','London','hancock',''),
 'montana':('United States','Montana','hancock',''),
 'toledo':('United States','Ohio','boyer',''),
 'detroit':('United States','Michigan','morton',''),
 'czestochowa':('Poland','Silesian Voivodeship','morton','Częstochówka · Czestochowa'),
 'toronto':('Canada','Ontario','morton',''),
 'honolulu':('United States','Hawai‘i','morton',''),
 'vincennes':('United States','Indiana','boyer',''),
 'montreal':('Canada','Québec','boyer','Ville-Marie · L’Ancienne-Lorette · Sainte-Anne-de-Bellevue'),
 'anjou':('France','Anjou','boyer',''),
 'perche':('France','Normandy','boyer',''),
 'rochester':('United States','New York','boyer',''),
 'waterloo':('United States','New York','boyer',''),
 'greencastle':('United States','Indiana','boyer',''),
 'wingen':('France','Alsace','boyer','Wingen-sur-Moder'),
 'wolfville':('Canada','Nova Scotia','hancock','Wolfville · Greenwich · Kings County'),
 'riseberga':('Sweden','Skåne','hancock','Riseberga · Barkåkra · Kristianstad'),
 'windsor':('Canada','Ontario','morton','Windsor · Essex County'),
 'pecs':('Hungary','Baranya County','justus','Pécs · Fünfkirchen'),
 'kecskemet':('Hungary','Bács-Kiskun County','justus','Kecskemét'),
 'sao_paulo':('Brazil','São Paulo','justus','São Paulo'),
 'new_york':('United States','New York','justus','New York City'),
 'budapest':('Hungary','Central Hungary','justus','Buda · Pest · Óbuda'),
 'belem':('Brazil','Pará','justus','Belém · Belém do Pará'),
 'rio_de_janeiro':('Brazil','Rio de Janeiro','justus','Rio de Janeiro'),
 'satu_mare':('Romania','Satu Mare County','justus','Satu Mare · Szatmárnémeti · Satmar'),
 'haifa':('Israel','Haifa District','justus','Haifa · חֵיפָה'),
 'austin':('United States','Texas','hancock',''),
 'stockholm':('Sweden','Stockholm County','justus','Stockholm'),
 'hamburg':('Germany','Hamburg','justus','Hamburg'),
 'buchenwald':('Germany','Thuringia','justus','KL Buchenwald · Buchenwald-Wille (near Weimar)'),
 'marseille':('France','Bouches-du-Rhône','justus','Marseille'),
}
for pl in places:
    m=place_meta.get(pl['id'],('','','',''))
    pl['country']=m[0]; pl['region']=m[1]; pl['tone']=m[2]
    if m[3]: pl['historicNames']=m[3]
    pl.setdefault('labelOffset',[0,0])

# give chapters descriptive kickers
kickers={'ch1':'Paternal line · Hancock, Ahnfeldt & Lipscombe','ch2':'Oradea · The Schönberger family','ch3':'The Holocaust','ch4':'New world · Seattle','ch5':'Maternal line · Morton, Goldstein, Jakubowitz & Boyer','ch6':'Deep roots · France, Quebec, Vincennes','ch7':'Geography · Names that outlast empires','ch8':'Method · How we know'}
for ch in chapters:
    if ch.get('id') in kickers: ch['kicker']=kickers[ch['id']]
if not any(ch.get('cover') for ch in chapters):
    cover={
      'id':'cover','cover':True,'number':'0','kicker':'','title':'For the Hancocks & the Mortons',
      'subtitle':'A Family History — from Oradea, Częstochowa and London to Puget Sound and Honolulu',
      'paragraphs':[
        'This archive gathers what records, photographs and family memory can support about the Hancocks, Mortons, Justuses and Boyers, and says where the record stops.',
        'Dates and relationships carry one of four labels: documented, family-reported, lead, or unknown.'
      ],
      'image':'assets/photos/nanos_family_1920s.jpg','caption':'Madeleine’s family, 1920s. MuchLoved memorial.',
      'personIds':['I001'],'sourceIds':['X07','X22']
    }
    chapters.insert(0,cover)

# Shape relation arrays and portraits for the app drawer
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
        p['parentNotes']=[{'name':'Not named in any record','role':'Father','note':'Marta’s biological father is not named in surviving records. Ladislau (László) Krausz, Madeleine’s husband from 7 May 1935 to 9 January 1946, is the strongest lead; no record names him as her father.','confidence':'unknown'}]
data={'meta':meta,'lines':lines,'people':people_list,'sources':sources,'artifacts':artifacts,'events':events,'places':places,'chapters':chapters,'downloads':downloads,'eras':eras}

with open(OUT,'w',encoding='utf-8') as f:
    json.dump(data,f,ensure_ascii=False,indent=1); f.write('\n')

# validation
missing_parents=[(p['id'],p.get('father'),p.get('mother')) for p in people_list if (p.get('father') and p['father'] not in people) or (p.get('mother') and p['mother'] not in people)]
missing_src=[]
for grp in ('people','events','artifacts','chapters'):
    for x in data[grp]:
        ss=(x.get('sources') or x.get('sourceIds') or [])[:]
        if x.get('sourceId'): ss.append(x['sourceId'])
        for sid in ss:
            if sid and sid not in source_ids: missing_src.append((grp,x.get('id'),sid))
print('WROTE',OUT)
print('people',len(people_list),'sources',len(sources),'events',len(events),'places',len(places),'artifacts',len(artifacts),'chapters',len(chapters))
print('missing parents',missing_parents[:8])
print('missing sources',sorted(set(missing_src))[:12])
print('max generation', max(int(p.get('generation') or 0) for p in people_list))

