# -*- coding: utf-8 -*-
p=r'C:\Users\Quinn\HancockFamilyHistory\tools\fd_build.py'
s=open(p,encoding='utf-8').read()
anchor='with open(OUT,\'w\',encoding=\'utf-8\') as f:'
eras_code='''eras = [
 {'id':'origins','number':'I','range':'c. 1560–1758','label':'Old Worlds and New France','intro':'Anjou, Normandy, Montreal and Vincennes: the deep roots of the Boyer, Lamoureux, Gauder and Seguin families, and the first Boyer in the Illinois Country.'},
 {'id':'long19','number':'II','range':'1830–1913','label':'The Nineteenth Century','intro':'Alsace, Ireland, New York, London and Hungary: the families that would converge on Toledo, Seattle and Oradea.'},
 {'id':'interwar','number':'III','range':'1916–1943','label':'Between Two Wars','intro':'A Jewish childhood in Nagyvárad, a marriage in Seattle, a family in Detroit and Toledo, and a world closing in.'},
 {'id':'war','number':'IV','range':'1944–1945','label':'The Holocaust','intro':'Hiding Marta, deportation from Oradea, Auschwitz, the death marches, and the return.'},
 {'id':'newlife','number':'V','range':'1948–1974','label':'New Lives','intro':'New York and Seattle; a Montessori school and a cedar-home business; a marriage in King County; Detroit, Toledo and Honolulu.'},
 {'id':'recent','number':'VI','range':'2003–2026','label':'The Living Family','intro':'Weddings, memory, a documentary made by a great-grandson, and two farewells in Toledo.'}
]
era_map={
 'e_etienne_born':'origins','e_etienne_canada':'origins','e_louis_hector_baptism':'origins','e_louis_hector_vincennes':'origins',
 'e_marshall_mackin':'long19','e_nunnold_birth':'long19','e_violet_birth':'long19','e_sidney_birth':'long19','e_paul_birth':'long19','e_george_birth':'long19',
 'e_oradea_birth':'interwar','e_gabriella_birth':'interwar','e_1926_wedding':'interwar','e_1936_cluj':'interwar','e_marta_birth':'interwar','e_carl_birth':'interwar','e_sharon_birth':'interwar',
 'e_hiding':'war','e_deportation':'war','e_gabriella_death':'war','e_reunion':'war',
 'e_george_madeleine':'newlife','e_1949_seattle':'newlife','e_1950_census':'newlife','e_1951_school':'newlife','e_1951_resolution':'newlife','e_1956_wedding':'newlife','e_greg_birth':'newlife','e_carl_sharon_marry':'newlife','e_honolulu_move':'newlife','e_goldie_birth':'newlife','e_1974_sidney_death':'newlife',
 'e_2003_wedding':'recent','e_marta_death':'recent','e_madeleine_death':'recent','e_documentary':'recent','e_sharon_death':'recent','e_carl_death':'recent'
}
for e in events:
    e['era']=era_map.get(e['id'],'recent')

'''
if 'eras = [' not in s:
    s=s.replace(anchor,eras_code+anchor)
# add eras into data dict
s=s.replace("'chapters':chapters,'downloads':downloads}","'chapters':chapters,'downloads':downloads,'eras':eras}")
open(p,'w',encoding='utf-8').write(s)
print('patched eras')
