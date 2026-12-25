# -*- coding: utf-8 -*-
import re, json, os
ROOT=r'C:\Users\Quinn\HancockFamilyHistory'
md=open(os.path.join(ROOT,'research','story_draft.md'),encoding='utf-8').read()
# stop at artifact captions
md_main=md.split('## Suggested artifact captions')[0]
parts=re.split(r'(?m)^## (\d+)\s+[^\n]*?([A-Z][^\n]*)$', md_main)
# parts: [preamble, num, title, body, num, title, body,...]
meta=[
 {'image':'assets/docs/sidney_violet_marriage_1926.png','caption':'Marriage certificate of Sidney A. Hancock and Violet M. Lipscombe, 6 June 1926. Washington State Archives.','pullQuote':'Sidney died on 6 June 1974, forty-eight years to the day after that wedding.','personIds':['H_Sidney','H_Violet','H_Robert','J_Marta'],'sourceIds':['X01','X02','X03','X04','X20','X21']},
 {'image':'assets/photos/nanos_family_1920s.jpg','caption':'Madeleine’s family, 1920s. MuchLoved memorial.','pullQuote':'Her parents stayed through most of those changes and died in the last one.','personIds':['J_Madeleine','J_Jeno','J_Janka','J_Gabriella'],'sourceIds':['X06','X07','X09','X11','X12','X13','X22']},
 {'image':'assets/docs/yad_gabriela_stern_page_of_testimony.jpg','caption':'Page of Testimony for Gabriela (Ela) Stern née Schonberger, submitted by her husband Tibor Stern in 1999. Yad Vashem.','pullQuote':'She died two days before liberation.','personIds':['J_Madeleine','J_Marta','J_Gabriella','J_Tibor'],'sourceIds':['X11','X12','X13','X22']},
 {'image':'assets/photos/madeleine_portrait.jpg','caption':'Madeleine Joan Justus, “Nano.” MuchLoved memorial.','pullQuote':'In 1951 Madeleine founded what became the first private Montessori school in the Pacific Northwest.','personIds':['J_Madeleine','J_George','J_Peter','J_Robert','J_Marta'],'sourceIds':['X06','X07','X08','X10','X16','X17','X27']},
 {'image':'assets/photos/carl_morton_portrait.jpg','caption':'Dr. Carl Bernard Morton (1938–2026). Walker Funeral Homes obituary.','pullQuote':'He brought over ten thousand babies into the world.','personIds':['I004','I005','I003','I002'],'sourceIds':['X18','X19']},
 {'image':'assets/photos/justus_family_1985.jpg','caption':'The Justus family, 1985. MuchLoved memorial.','pullQuote':'Before Ohio there was Indiana; before Indiana, Quebec; before Quebec, Anjou.','personIds':['I006','I008','I034','I048','I018'],'sourceIds':['S02','S04','S30','S31','S33']},
 {'image':'assets/photos/fredi_marta_nano_2000s.jpg','caption':'Fredi, Marta and Nano in the 2000s. MuchLoved memorial.','pullQuote':'The names are still being signed.','personIds':['J_Madeleine','J_Marta','H_Violet','H_Sidney','I003'],'sourceIds':['X01','X02','X03','X07','X12']},
 {'image':'assets/photos/quinn_documentary_thumbnail.jpg','caption':'Quinn Hancock’s 2018 National History Day documentary. YouTube.','pullQuote':'This is a living archive.','personIds':['I001','J_Madeleine'],'sourceIds':['X22','X25','X07']}
]
chapters=[]
idx=0
for i in range(1,len(parts),3):
    num=parts[i].strip(); title=parts[i+1].strip(); body=parts[i+2].strip()
    # remove trailing horizontal rule
    body=re.sub(r'\n-{3,}\s*$','',body).strip()
    paras=[p.strip() for p in re.split(r'\n\s*\n',body) if p.strip()]
    # clean markdown emphasis lightly but keep italics for notes
    m=meta[idx] if idx<len(meta) else {}
    ch={
      'id':f'ch{int(num)}','number':f'{int(num):02d}','kicker':f'Chapter {num}','title':title,
      'subtitle':'','paragraphs':paras,'image':m.get('image',''),'caption':m.get('caption',''),
      'pullQuote':m.get('pullQuote',''),'personIds':m.get('personIds',[]),'sourceIds':m.get('sourceIds',[])
    }
    chapters.append(ch); idx+=1
out=os.path.join(ROOT,'research','story_draft.json')
json.dump({'chapters':chapters},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('chapters',len(chapters),'words',sum(len(' '.join(c['paragraphs']).split()) for c in chapters))
for c in chapters: print(c['number'],c['title'],len(c['paragraphs']),'paras')
