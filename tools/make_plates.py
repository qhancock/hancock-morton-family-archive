from PIL import Image, ImageDraw, ImageFont
import os
out=r'C:\Users\Quinn\HancockFamilyHistory\site\assets\docs'
W,H=1400,1000
bg=(246,238,220); ink=(43,36,28); muted=(110,90,65)
def wrap(draw,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        test=(cur+' '+w).strip()
        if draw.textlength(test,font=font)<=maxw: cur=test
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def plate(name,kicker,title,lines,footer):
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    # border lines
    d.rectangle([45,45,W-45,H-45],outline=(170,140,100),width=3)
    d.rectangle([58,58,W-58,H-58],outline=(200,175,140),width=1)
    fs=lambda n: ImageFont.truetype(r'C:\Windows\Fonts\georgia.ttf',n)
    fsi=lambda n: ImageFont.truetype(r'C:\Windows\Fonts\georgiai.ttf',n)
    d.text((100,100),kicker.upper(),font=fs(22),fill=muted)
    d.text((100,145),title,font=fs(56),fill=ink)
    d.line([100,225,W-100,225],fill=(170,140,100),width=2)
    y=270
    f=fs(31)
    for line in lines:
        if line.startswith('“') or line.startswith('"'):
            f=fsi(40); col=ink
        elif line.startswith('—'):
            f=fs(25); col=muted
        else:
            f=fs(29); col=ink
        for ln in wrap(d,line,f,W-220):
            d.text((110,y),ln,font=f,fill=col); y+=int(f.size*1.5)
        y+=14
    d.line([100,H-120,W-100,H-120],fill=(200,175,140),width=1)
    for ln in wrap(d,footer,fsi(21),W-220):
        d.text((110,H-100),ln,font=fsi(21),fill=muted); break
    im.save(os.path.join(out,name))
plate('statutes_1951_plate.png','A transcription plate · 65 Statutes at Large B32 · 1951',
      'A name from the 1951 Congress',
      ['“A-6989540, Justus, Madeleine or Magda, formerly Madeleine Krausz (nee Magdalena Schonberger).”',
       'The 82nd Congress, on 4 May 1951, passed a concurrent resolution favoring the granting of permanent residence to a list of displaced persons. Among them: a Montessori teacher from Oradea, traveling under two earlier names.',
       '— 65 Stat. B28–B32; Congressional Record, 6 March 1951'],
      'Typeset excerpt created for this family archive from the public statute. The original page is in the Statutes at Large, vol. 65.')
plate('census_1950_plate.png','A transcription plate · Thirteenth Census of the United States · 1950',
      '2827 30th Avenue West, Seattle',
      ['George R. Justus, 36, born Hungary; proprietor, food business; not yet a citizen. Madeline J. Justus, 33, born Hungary. Martha E. Justus, 12, born Romania. Peter G. Justus, 2, born New York. A household of four, with a maid, Hedwig Renyi, 61, from Austria.',
       '— Enumeration District 11-40-274, sheet dated 14 April 1950'],
      'Typeset excerpt from the indexed 1950 census (FamilySearch ark 1:1 6X1W-35ZV). The original census image has not been reproduced here.')
