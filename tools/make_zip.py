# -*- coding: utf-8 -*-
import os, zipfile
ROOT=r'C:\Users\Quinn\HancockFamilyHistory'
out=os.path.join(ROOT,'Hancock_Morton_Christmas_Archive.zip')
inc_roots=['site','research']
exclude_parts=['work','captures','__pycache__','node_modules']
keep_research_files={'editorial_brief.md','assets_manifest.json','docs_manifest.json','lipscombe_notes.md','story_draft.md','story_draft.json','story_chapters.json','goldstein_addendum.md','clara_addendum.md','followup_dec25.md','followup_findings.json','lipscombe_followup.md','lipscombe_followup_findings.json','hungary_followup.md','hungary_followup_findings.json','america_followup.md','america_followup_findings.json','fredi_brazil_followup.md','fredi_brazil_followup_findings.json','fredi_europe_followup.md','fredi_europe_followup_findings.json','fredi_brazil_pass2.md','fredi_brazil_pass2_findings.json','fredi_europe_pass2.md','fredi_europe_pass2_findings.json'}
count=0; total=0
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    for rel in ['README.md','family.ged']:
        p=os.path.join(ROOT,rel)
        if os.path.exists(p): z.write(p,'Hancock_Morton_Christmas_Archive/'+rel); count+=1
    for root in ['site','research']:
        for dp,dn,fn in os.walk(os.path.join(ROOT,root)):
            relp=os.path.relpath(dp,ROOT)
            parts=relp.split(os.sep)
            if any(x in parts for x in exclude_parts): continue
            if any(p.startswith('evidence_') or p.endswith('_evidence') for p in parts): continue
            if root=='research' and relp!='research' and not any(os.path.exists(os.path.join(dp,f)) and f in keep_research_files for f in fn) and not any(f in ('dossier.md','facts.json') for f in fn):
                continue
            for f in fn:
                if root=='research' and relp=='research' and f not in keep_research_files: continue
                if root=='research' and f not in ('dossier.md','facts.json') and f not in keep_research_files: continue
                if f.endswith(('.pyc','.tmp')): continue
                p=os.path.join(dp,f); arc='Hancock_Morton_Christmas_Archive/'+os.path.relpath(p,ROOT).replace(os.sep,'/')
                z.write(p,arc); count+=1; total+=os.path.getsize(p)
    for rel in ['research/schonberger/browse_madeleine_dec25.md','research/schonberger/browse_madeleine_dec25_findings.json','research/justus/browse_dec25.md','research/justus/browse_dec25_findings.json',
                'research/hancock2/browse_dec25.md','research/hancock2/browse_dec25_findings.json','research/boyer/browse_dec25.md','research/boyer/browse_dec25_findings.json',
                'research/deep-ancestry/browse_dec25.md','research/deep-ancestry/browse_dec25_findings.json','research/morton/browse_dec25.md','research/morton/browse_dec25_findings.json',
                'research/schonberger/strat_dec26_fredi_brazil.md','research/schonberger/strat_dec26_fredi_brazil_findings.json',
                'research/schonberger/strat_dec26_fredi_europe.md','research/schonberger/strat_dec26_fredi_europe_findings.json',
                'research/justus/strat_dec26_justus.md','research/justus/strat_dec26_justus_findings.json',
                'research/hancock2/strat_dec26_hancock.md','research/hancock2/strat_dec26_hancock_findings.json',
                'research/boyer/strat_dec26_boyer.md','research/boyer/strat_dec26_boyer_findings.json',
                'research/morton/strat_dec26_morton.md','research/morton/strat_dec26_morton_findings.json']:
        p=os.path.join(ROOT,rel)
        if os.path.exists(p): z.write(p,'Hancock_Morton_Christmas_Archive/'+rel.replace(os.sep,'/')); count+=1; total+=os.path.getsize(p)
print('WROTE',out,'files',count,'uncompressed MB',round(total/1048576,1),'zip MB',round(os.path.getsize(out)/1048576,1))
