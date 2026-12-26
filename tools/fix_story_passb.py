# -*- coding: utf-8 -*-
"""Repair and finalize chapter 5/6/8 Pass B text in research/story_chapters.json."""
import json
import os

ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
PATH = os.path.join(ROOT, 'research', 'story_chapters.json')
data = json.load(open(PATH, encoding='utf-8'))
C = {c['id']: c for c in data['chapters']}

# --- ch5 add Abraham death date 21 August 1948 ---
c5 = C['ch5']
for i, p in enumerate(c5['paragraphs']):
    if 'His 1948 Michigan death certificate gives 15 December 1878' in p and 'Find a Grave’s 22 August is the burial date' not in p:
        c5['paragraphs'][i] = p.replace(
            'His 1948 Michigan death certificate gives 15 December 1878 (the stone says 15 November), records him as retired, widowed of Dora who was then 69, and names his mother only as “Rose ?”, her maiden name not known to the informant.',
            'His 1948 Michigan death certificate gives 15 December 1878 (the stone says 15 November), records him as retired, widowed of Dora who was then 69, and names his mother only as “Rose ?”, her maiden name not known to the informant. He died on 21 August 1948 at 4226 Buena Vista, Detroit; Find a Grave’s 22 August is the burial date.'
        )

# --- ch6 add Rose Prumnicki link in Nunnold paragraph ---
c6 = C['ch6']
for i, p in enumerate(c6['paragraphs']):
    if 'Henry’s parents were Henry Nunnold (1841–1896)' in p and 'Rose Prumnicki' not in p:
        c6['paragraphs'][i] = p.replace(
            'Her parents were Henry B. Nunnold (1870–1952), born in Rochester, New York, and Mary Catherine Marshall (1873–1961), born in Waterloo, New York, married at Rochester on 26 June 1900 and buried in Toledo.',
            'Her parents were Henry B. Nunnold (1870–1952), born in Rochester, New York, and Mary Catherine Marshall (1873–1961), born in Waterloo, New York, married at Rochester on 26 June 1900 and buried in Toledo. Her mother’s mother, Hannah Goldstein’s 1940 death certificate records, was Rose Prumnicki (see chapter 5).'
        )

# --- ch8: rebuild cleanly (remove duplicated paragraphs and update bullets) ---
c8 = C['ch8']
paras = c8['paragraphs']


def first(prefix):
    for p in paras:
        if p.startswith(prefix):
            return p
    raise SystemExit('missing para: ' + prefix)


p0 = first('This book rests on paper and on people')
p1 = first('The re-pass also sharpened the rule')
p2 = first('The strongest documents are civil and official')
p_bul = first('- Who was Marta Justus’s biological father')
p_warn = first('Warnings about look-alikes.')
p_src = first('*Sources & notes:*')

new_b = []
for b in p_bul.split('\n'):
    if b.startswith('- Can a Nova Scotia baptism or other record name John A. Hancock'):
        new_b.append('- Can a Nova Scotia baptism or other record name John A. Hancock as a son of Thomas Tyley Hancock and Maria Catherine Salsman, and explain why his Montana records said Boston? His death, burial and probable parents are documented; the parent link is medium-high. The 1871 census index gives John Hancock of Wolfville, born 1859 in Nova Scotia, but the image is paywalled and the Paulsen Salzmann genealogy omits John. The 1900 census index row for John A. Hancock and Clara C. in Helena Ward 7, Lewis and Clark, Montana, likewise awaits its image. “Archibald” as Sidney’s middle name is still unproved.')
    elif b.startswith('- How did Clara Ahnfeldt acquire the surname Ahnfeldt'):
        new_b.append('- How did Clara Ahnfeldt acquire the surname Ahnfeldt, and was the Riseberga Clara Elise born in 1876 really her? The identification is probable, not proved; Carl Ahnfeldt has not been found in Swedish records, and Riksarkivet’s image host returned HTTP 503 in the December re-pass.')
    elif b.startswith('- Was Sarah Ann Burgess'):
        new_b.append('- Was Sarah Ann Burgess’s father William Henry Burgess, William Dawe Burgess, or a third form? And what was the family’s 1901 Mile End street address? The 1890 and 1871 London parish register images remain behind Ancestry’s subscription wall, and no GRO certificate was ordered. Winifred Geraldine Lipscombe Fix’s death in 1955 is now documented from her shared marker with Leo Fix, but her death certificate and obituary were not read.')
    elif b.startswith('- Will a record name Hannah Jakubowicz and Abraham Jakubowitz as siblings'):
        new_b.append('- Will a record name Hannah Jakubowicz and Abraham Jakubowitz as siblings, making David and Goldie first cousins? Three original Michigan death certificates and two Hebrew stones make the link probable (strong) — Hannah’s 1940 certificate gives David Jacobs and Rose Prumnicki, Abraham’s 1948 gives Morris Jakubowitz and “Rose ?” — but no single record states it. JRI-Poland’s index row places their marriage at Częstochowa in 1901 (act 51); the act image, which should name Hannah’s parents, remains unviewed. Abraham’s 1948 obituary names a sister Mrs. D. Brame of Toledo and a brother M. A. Jacobs of New York — leads not yet traced. Israel’s likely second wife Rebecca Krasner/Krasnow is likewise an open lead.')
    elif b.startswith('- Which Goldstein or Birenholc relatives remained in Poland'):
        new_b.append('- Which Goldstein or Birenholc relatives remained in Poland and were murdered in the Holocaust? No victim is yet matched. Yad Vashem was searched again with the new names — Prumnicki and its variants, Goldstein with Moshe Aaron and Sarah, Jakubowicz born Częstochowa with Mordechai David or Rose — and no relative was found; the Częstochowa Birenholc family and the Moshe Aaron Goldstein household are unlinked leads only.')
    elif b.startswith('- Is Mary Catherine Marshall a daughter of Christian Marshall'):
        new_b.append('- Mary Catherine Marshall’s parentage is now proved at the level of derivative/transcribed direct records and two images viewed: the shared headstone of Christian Marshall and Catherine Mackin at Waterloo (“1841–1899 / 1847–1914”), Catherine’s 1914 obituary naming “Mrs. Henry Nunnold, of Detroit,” and the SS-5/NUMIDENT extracts for Mary Catherine Nunnold and Frederick G. Marshall. Still unviewed are the original SS-5 images, the 1880 census household page and the St Mary’s Waterloo baptism and marriage registers.')
    elif b.startswith('- Who was the father of Henry Nunnold (1841–1896)'):
        new_b.append('- Who was the father of Henry Nunnold (1841–1896), and how does he connect to the Nunnolds of Hornbach? The Rochester family lot at Holy Sepulchre (Anna Maria Nunnold, 1813 – 18 August 1896, listed as his mother), the St. Joseph baptism naming Peter Nunnold “from Neuhornbach, Pfalz, Bavaria,” and the matching Rochester sibling set make the Hornbach/Neuhornbach family and Anna Maria as his mother probable (medium-high). No record names Henry’s father; the Merkel tree’s “John Nunnold & Anna Maria Dietrich” is unsourced and conflicts with the Find a Grave and Hornbach material. Whether the 1900 Rochester marriage of Henry B. Nunnold and Mary Catherine Marshall (26 June 1900 per derivative/index evidence) can be documented from the certificate is also open, as is the original Michigan birth record for Harold W. Nunnold.')
        new_b.append('- Did Sidney and Violet Hancock have a son John? The 1940 and 1950 census households name only Jacqueline and Robert; the MyHeritage “3 children: John Hancock and 2 other children” snippet is unsupported, and no record of a John child was found.')
        new_b.append('- Where are the original SS-5 forms for Mary Catherine Nunnold and Frederick G. Marshall, the 1880 census household of Christian and Catherine Marshall at Waterloo, and the Częstochowa marriage act 51 of 1901 and birth acts of 1902–1912? All are identified but their images remain unviewed (Ancestry/FamilySearch paywalls or JRI-Poland account).')
        new_b.append('- Which family were the parents of François Charles Marsal and Françoise Schantz? Two Geneanet trees name Louis Marsal and Marie Madeleine Kochert, and Jean-Georges Frédéric Schantz and Marguerite Dentzel, and place François Charles’s death at Waterloo, New York, on 2 September 1887; the Wingen acts (1811 acte 4, 1834 acte 9) were not viewed and remain to be checked at the Archives du Bas-Rhin.')
    else:
        new_b.append(b)
p_bul_new = '\n'.join(new_b)

extra_warn = (' On the Hancock and Boyer lines the re-pass adds further look-alikes and conflicts to keep apart: the 1871 census John Hancock of Wolfville is index-only and omitted by the Paulsen genealogy; the 1900 census John A. Hancock of Helena is index-only; Sidney’s 1930/1940/1950 record gives only “A.” not Archibald; the 1930 index makes Jack Lipscombe born about 1925 though he was born in 1914; the 1940 index calls Robert “F.” though the 1956 marriage record says S.; two Vincennes census Charles Boyers (1880 and 1900) are not the Civil War veteran who died in 1887; the 1934–1940 Israel Goldstein certificate date of 1879 is an error for 1873; the 1943 certificate’s “Sarah Malamud” is an uncertain reading; “Rebecca Krasner/Krasnow” is probably a second wife, not Hannah; the 1914 Marshall obituary’s “Mrs. Henry Nunnold” is Mary Catherine Marshall, not a different Nunnold; and the Merkel tree’s “John Nunnold and Anna Maria Dietrich” is not adopted.')
if 'further look-alikes and conflicts' not in p_warn:
    p_warn = p_warn.rstrip() + extra_warn

extra_src = ' Browser re-pass of 25 December 2026 ("Pass B"): `research/hancock2/browse_dec25.md`, `browse_dec25_findings.json`; `research/boyer/browse_dec25.md`, `browse_dec25_findings.json`; `research/deep-ancestry/browse_dec25.md`, `browse_dec25_findings.json`; `research/morton/browse_dec25.md`, `browse_dec25_findings.json`; sources X184–X208 (1950 Hancock census; 1930/1940 indexes; Lipscombe 1920/1930 indexes; Jack Lipscombe obituary and Find a Grave; Evergreen-Washelli headstones; index-only Hancock leads and access blocks; Marshall/Mackin headstone and obituary; SS-5 extracts; Holy Sepulchre Nunnold lot; Merkel/WikiTree; Ancestry index rows; sortedbyname extracts; Charles Boyer headstone and Civil War index; Fichier Origine fiches; Geneanet Marsal/Schantz trees; Michigan death certificates; Detroit Jewish News obituaries; JRI-Poland Częstochowa rows; negative searches).'
if 'Pass B' not in p_src:
    p_src = p_src.rstrip() + extra_src

c8['paragraphs'] = [p0, p1, p2, 'Some open questions, kept visible:', p_bul_new, p_warn, p_src]

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('repaired ch8; chapter 8 paragraphs:', len(c8['paragraphs']))
print('ch5 21aug:', any('21 August 1948' in p for p in C['ch5']['paragraphs']))
print('ch6 prumnicki:', any('Rose Prumnicki' in p for p in C['ch6']['paragraphs']))
