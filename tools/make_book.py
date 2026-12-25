# -*- coding: utf-8 -*-
import json, os, re, html
ROOT=r'C:\Users\Quinn\HancockFamilyHistory'
d=json.load(open(os.path.join(ROOT,'site','data','family.json'),encoding='utf-8'))
people={p['id']:p for p in d['people']}
lines={l['id']:l for l in d['lines']}
def esc(s): return html.escape(str(s or ''))
def md(s):
    s=esc(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)',r'<em>\1</em>',s)
    s=re.sub(r'`(.+?)`',r'<span class="mono">\1</span>',s)
    s=s.replace('\n','<br>')
    return s
# Ahnentafel
people_ahn=[]
def walk(pid,n,depth=0):
    if not pid or pid not in people or n>32767: return
    p=people[pid]; people_ahn.append((n,p,depth))
    walk(p.get('father'),n*2,depth+1); walk(p.get('mother'),n*2+1,depth+1)
walk(d['meta'].get('rootPersonId') or d['meta'].get('rootId') or 'I001',1)
people_ahn.sort(key=lambda x:x[0])
def life(p):
    b=p.get('birth',{}); dd=p.get('death',{})
    bs=b.get('display') or ''
    ds=dd.get('display') or ''
    if p.get('living'): return 'Living'
    if bs and ds: return f'{bs} – {ds}'
    if bs: return bs
    if ds: return f'd. {ds}'
    return 'dates unknown'
# compact ahnentafel grouped by generation
by_gen={}
for n,p,depth in people_ahn:
    g=p.get('generation') or (1+depth)
    by_gen.setdefault(g,[]).append((n,p))
ahn_html=[]
gen_names={1:'Quinn',2:'Parents',3:'Grandparents',4:'Great-grandparents',5:'Great-great-grandparents'}
for g in sorted(by_gen):
    label=gen_names.get(g, f'Generation {g} — {g-2}× great-grandparents')
    ahn_html.append(f'<h3>{esc(label)}</h3><div class="ahn-grid">')
    for n,p in by_gen[g]:
        line=lines.get(p.get('line'),{})
        ahn_html.append(f'<div class="ahn-row" style="--c:{line.get("color","#888")}"><span class="ahn-no">{n}</span><span class="ahn-name">{esc(p.get("displayName") or p.get("name"))}</span><span class="ahn-life">{esc(life(p))}</span></div>')
    ahn_html.append('</div>')
# chapters
ch_html=[]
for i,ch in enumerate(d['chapters']):
    paras=''
    for j,para in enumerate(ch.get('paragraphs',[])):
        if j==0:
            # drop cap on first plain text paragraph
            paras+=f'<p class="lead">{md(para)}</p>'
        else:
            paras+=f'<p>{md(para)}</p>'
    img=''
    if ch.get('image'):
        img=f'<figure><img src="{esc(ch["image"])}" alt=""><figcaption>{esc(ch.get("caption",""))}</figcaption></figure>'
    quote=f'<blockquote>{esc(ch.get("pullQuote",""))}</blockquote>' if ch.get('pullQuote') else ''
    ch_html.append(f'<section class="chapter"><div class="ch-head"><div class="ch-kicker">{esc(ch.get("kicker") or ("Chapter "+str(i+1)))}</div><div class="ch-num">{esc(ch.get("number") or f"{i+1:02d}")}</div><h1>{esc(ch.get("title",""))}</h1>{("<p class=sub>"+esc(ch["subtitle"])+"</p>") if ch.get("subtitle") else ""}</div>{quote}{img}<div class="ch-body">{paras}</div></section>')
# album
feat=[a for a in d['artifacts'] if a.get('featured')]
alb_html=[]
for a in feat:
    alb_html.append(f'<figure class="album-card"><img src="{esc(a["image"])}" alt="{esc(a["title"])}"><figcaption><strong>{esc(a["title"])}</strong><br><span>{esc(a.get("date",""))}{(" · "+esc(a["place"])) if a.get("place") else ""}</span><br><em>{esc(a.get("credit",""))}</em></figcaption></figure>')
# sources compact
src_html=[]
for s in d['sources']:
    src_html.append(f'<div class="src-item"><span class="src-id">{esc(s["id"])}</span> <strong>{esc(s.get("shortTitle") or s.get("title",""))}</strong>'+(f' — <span class="src-url">{esc(s.get("url",""))}</span>' if s.get("url") else '')+(f'<div class="src-q">{esc((s.get("quote") or "")[:260])}</div>' if s.get("quote") else '')+'</div>')
cover_lines=''.join(f'<span style="background:{l["color"]}"></span>' for l in d['lines'])
html_doc=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{esc(d['meta']['title'])} — Family History</title>
<style>
@page {{ size: Letter; margin: 0; }}
* {{ box-sizing: border-box; }}
html,body {{ margin:0; padding:0; background:#f7f2e7; color:#1e1b16; font-family: Georgia, 'Times New Roman', serif; }}
.page {{ width:8.5in; min-height:11in; padding:0.85in 0.9in 0.8in; position:relative; page-break-after:always; background:#f7f2e7; overflow:hidden; }}
.page:last-child {{ page-break-after:auto; }}
.page:after {{ content:attr(data-folio); position:absolute; bottom:.42in; left:0; right:0; text-align:center; font-family: 'Segoe UI', Arial, sans-serif; font-size:8pt; color:#8a7a66; letter-spacing:.12em; }}
.cover {{ background: radial-gradient(ellipse at 50% 25%, #efe3cd 0%, #f7f2e7 62%); padding:1.05in .9in .8in; display:flex; flex-direction:column; justify-content:space-between; }}
.cover .edition {{ font-family:'Segoe UI',Arial,sans-serif; font-size:9pt; letter-spacing:.28em; text-transform:uppercase; color:#9a6f3c; }}
.cover h1 {{ font-size:62pt; line-height:.95; font-weight:400; letter-spacing:-.02em; margin:.25in 0 .12in; }}
.cover h1 em {{ font-weight:400; color:#3f6f8f; }}
.cover .sub {{ font-size:17pt; line-height:1.35; font-style:italic; color:#5f5342; max-width:5.6in; }}
.cover .lines {{ display:flex; gap:7px; margin:.35in 0 .25in; }}
.cover .lines span {{ height:5px; flex:1; border-radius:4px; }}
.cover .dedication {{ font-size:13pt; line-height:1.5; border-left:2px solid #b0884a; padding-left:.22in; color:#4c4133; max-width:4.9in; }}
.cover .seal {{ width:.85in; height:.85in; border:1px solid #b0884a; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:8pt; letter-spacing:.18em; color:#9a6f3c; text-transform:uppercase; }}
.contents h1 {{ font-size:30pt; font-weight:400; margin:.2in 0 .28in; }}
.toc-item {{ display:flex; align-items:baseline; gap:10px; padding:.12in 0; border-bottom:1px solid #ded1bc; font-size:12.5pt; }}
.toc-item .n {{ font-family:'Segoe UI',Arial,sans-serif; font-size:8.5pt; color:#9a6f3c; width:.35in; letter-spacing:.08em; }}
.toc-item .t {{ flex:1; }}
.toc-item .p {{ font-family:'Segoe UI',Arial,sans-serif; font-size:8.5pt; color:#8a7a66; }}
.chapter {{ padding-top:.75in; }}
.ch-head {{ margin-bottom:.28in; }}
.ch-kicker {{ font-family:'Segoe UI',Arial,sans-serif; font-size:8pt; text-transform:uppercase; letter-spacing:.25em; color:#9a6f3c; margin-bottom:.08in; }}
.ch-num {{ font-size:64pt; line-height:.9; color:#d9c7ad; font-weight:400; margin-bottom:-.12in; }}
.ch-head h1 {{ font-size:31pt; font-weight:400; line-height:1.05; margin:.06in 0 .06in; letter-spacing:-.01em; }}
.ch-head .sub {{ font-style:italic; color:#685b49; font-size:12pt; margin:0; }}
blockquote {{ margin:.18in 0 .22in; padding:.12in 0 .12in .25in; border-left:2px solid #b0884a; font-size:16pt; line-height:1.35; font-style:italic; color:#334c40; }}
.ch-body p {{ font-size:10.7pt; line-height:1.58; margin:0 0 10pt; text-align:justify; hyphens:auto; }}
.ch-body p.lead:first-letter {{ float:left; font-size:46pt; line-height:.8; padding:5pt 7pt 0 0; color:#9a6f3c; }}
.ch-body p:last-child {{ font-family:'Segoe UI',Arial,sans-serif; font-size:8.2pt; line-height:1.45; color:#7b6d5a; text-align:left; border-top:1px solid #ded1bc; padding-top:7pt; }}
figure {{ margin:.18in 0 .22in; page-break-inside:avoid; }}
figure img {{ width:100%; max-height:4.3in; object-fit:contain; background:#efe8db; display:block; }}
figcaption {{ font-family:'Segoe UI',Arial,sans-serif; font-size:8pt; line-height:1.4; color:#6f614f; padding-top:5pt; }}
.ahn-page h1, .album-page h1, .sources-page h1 {{ font-size:30pt; font-weight:400; margin:.15in 0 .1in; }}
.ahn-page p.intro {{ font-style:italic; color:#665846; font-size:11pt; margin:0 0 .2in; }}
.ahn-page h3 {{ font-family:'Segoe UI',Arial,sans-serif; font-size:8pt; letter-spacing:.16em; text-transform:uppercase; color:#9a6f3c; margin:.16in 0 .06in; border-bottom:1px solid #ded1bc; padding-bottom:3pt; }}
.ahn-grid {{ column-count:2; column-gap:.3in; }}
.ahn-row {{ display:flex; gap:6px; align-items:baseline; font-size:8.2pt; line-height:1.3; padding:2.5pt 0; border-bottom:1px dotted #e4d8c4; break-inside:avoid; }}
.ahn-row:before {{ content:''; width:4px; height:4px; border-radius:50%; background:var(--c); flex:none; }}
.ahn-no {{ font-family:'Segoe UI',Arial,sans-serif; font-size:6.8pt; color:#9b8c78; width:24pt; flex:none; }}
.ahn-name {{ font-weight:bold; }}
.ahn-life {{ color:#756654; font-size:7.4pt; margin-left:auto; text-align:right; }}
.album-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:.24in; }}
.album-card {{ margin:0; break-inside:avoid; }}
.album-card img {{ width:100%; height:2.9in; object-fit:cover; background:#e8dfcf; }}
.album-card figcaption {{ font-size:8pt; }}
.album-card figcaption span {{ color:#7b6d5a; }}
.sources-page {{ font-size:8pt; }}
.sources-page .src-item {{ margin-bottom:5pt; line-height:1.35; break-inside:avoid; }}
.src-id {{ font-family:'Segoe UI',Arial,sans-serif; font-size:7pt; color:#9a6f3c; }}
.src-url {{ font-family:'Segoe UI',Arial,sans-serif; font-size:7pt; color:#5f6f7a; word-break:break-all; }}
.src-q {{ color:#6c5e4b; font-style:italic; font-size:7.4pt; margin-top:1pt; }}
.end {{ display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; background:radial-gradient(ellipse at 50% 40%, #efe5d2 0%, #f7f2e7 65%); }}
.end h1 {{ font-size:36pt; font-weight:400; margin:.2in 0; }}
.end p {{ max-width:4.8in; font-style:italic; color:#655744; font-size:13pt; line-height:1.55; }}
.mono {{ font-family:Consolas,monospace; font-size:.86em; }}
</style></head><body>
<section class="page cover" data-folio="">
  <div><div class="edition">Christmas 2026 · Family Archive</div><h1>The Hancocks<br><em>&amp; Mortons</em></h1><div class="sub">{esc(d['meta']['subtitle'])}</div><div class="lines">{cover_lines}</div></div>
  <div><div class="dedication">{esc(d['meta'].get('dedication',''))}</div><div style="margin-top:.3in"><div class="seal">H &amp; M</div></div></div>
</section>
<section class="page contents" data-folio="Contents">
  <h1>Contents</h1>
  {''.join(f'<div class="toc-item"><span class="n">{esc(ch.get("number",f"{i+1:02d}"))}</span><span class="t">{esc(ch.get("title",""))}</span><span class="p">{i+1}</span></div>' for i,ch in enumerate(d['chapters']))}
  <div class="toc-item"><span class="n">—</span><span class="t">The family in brief: Ahnentafel</span><span class="p">—</span></div>
  <div class="toc-item"><span class="n">—</span><span class="t">Album</span><span class="p">—</span></div>
  <div class="toc-item"><span class="n">—</span><span class="t">Sources &amp; further reading</span><span class="p">—</span></div>
  <p style="font-family:'Segoe UI',Arial,sans-serif;font-size:8pt;color:#7b6d5a;line-height:1.5;margin-top:.4in">A note on reading: <strong>Documented</strong> means a record or near-contemporary account says it. <strong>Family-reported</strong> means a relative remembered it or a family memorial printed it. <strong>Lead</strong> means a clue not yet checked. <strong>Open</strong> means no answer yet. The online archive at <span class="mono">site/index.html</span> carries the full source apparatus and confidence labels.</p>
</section>
{''.join(ch_html)}
<section class="page ahn-page" data-folio="The family in brief"><h1>The family in brief</h1><p class="intro">An Ahnentafel: every direct ancestor proved or plausibly identified in this edition, numbered from Quinn Morton Hancock (1). Unknown parents are simply absent.</p>{''.join(ahn_html)}</section>
<section class="page album-page" data-folio="Album"><h1>Album</h1><div class="album-grid">{''.join(alb_html)}</div></section>
<section class="page sources-page" data-folio="Sources"><h1>Sources &amp; further reading</h1><p style="font-size:8.5pt;font-style:italic;color:#6d5f4c">A selection of the principal sources. The complete register, with quotations, confidence notes and negative searches, sits in the research dossiers and in the online archive.</p>{''.join(src_html)}</section>
<section class="page end" data-folio=""><div class="seal">H &amp; M</div><h1>For the family</h1><p>“What is remembered is not lost.”<br><br>Christmas 2026</p><div class="lines" style="width:2.8in">{cover_lines}</div></section>
</body></html>'''
out=os.path.join(ROOT,'site','book.html')
open(out,'w',encoding='utf-8').write(html_doc)
print('WROTE',out,'chars',len(html_doc),'ahnentafel entries',len(people_ahn),'feature artifacts',len(feat),'sources',len(src_html))
