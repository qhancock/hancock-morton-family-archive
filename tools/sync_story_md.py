# -*- coding: utf-8 -*-
"""Refresh research/story_draft.md and research/story_draft.json from research/story_chapters.json."""
import json, os
ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
data = json.load(open(os.path.join(ROOT, 'research', 'story_chapters.json'), encoding='utf-8'))
out = ['# The Hancocks & Mortons — Story Draft (updated 26 December 2026)', '']
for c in data['chapters']:
    out.append('## %s. %s' % (c.get('number'), c.get('title')))
    if c.get('subtitle'):
        out.append('*%s*' % c['subtitle'])
    out.append('')
    for p in c.get('paragraphs', []):
        out.append(p)
        out.append('')
open(os.path.join(ROOT, 'research', 'story_draft.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('synced research/story_draft.md')

# --- story_draft.json (same content, structured) ---
OLD = os.path.join(ROOT, 'research', 'story_draft.json')
old = {}
if os.path.exists(OLD):
    try:
        old = json.load(open(OLD, encoding='utf-8'))
    except Exception:
        old = {}
cover_markdown = old.get('cover_markdown') or ('# The Hancocks & Mortons\n\n### A Family History, from Oradea, Częstochowa and the East End to Puget Sound and Honolulu\n\n**Christmas 2026**')
chapters = []
tot_body = 0
tot_all = 0
for c in data['chapters']:
    paras = list(c.get('paragraphs', []))
    sources_line = ''
    body_paras = paras
    if paras and paras[-1].lstrip().startswith('*Sources'):
        sources_line = paras[-1].strip()
        body_paras = paras[:-1]
    wb = len(' '.join(body_paras).split())
    wa = len(' '.join(paras).split())
    tot_body += wb
    tot_all += wa
    chapters.append({
        'id': c.get('id', ''),
        'number': c.get('number', ''),
        'title': c.get('title', ''),
        'subtitle': c.get('subtitle', ''),
        'body_markdown': '\n\n'.join(body_paras),
        'sources_line': sources_line,
        'words_body': wb,
        'words_including_sources': wa,
        'image': c.get('image', ''),
        'caption': c.get('caption', ''),
        'pullQuote': c.get('pullQuote', ''),
        'personIds': c.get('personIds', []),
        'sourceIds': c.get('sourceIds', []),
    })
notes = [
    '**1950 U.S. census, George R. Justus household (14 April 1950).** Original NARA sheet read: Seattle, King County, Washington, ED 40-274, sheet 75, lines 6–10, 2827 30th Ave W. George R. Justus, head, 36, born Hungary, “No” for naturalization, 78 hrs, proprietor, specialty frozen foods, own business; Madeline J. Justus, wife, 33, born Hungary, “No”, 78 hrs, proprietor, frozen foods, own business; Martha E. Justus, daughter, 12, born Romania, “No”; Peter G. Justus, son, 2, born New York; Hedwig Rengei, maid, 61, widow, born Austria. No Robert Justus in the household. The earlier FamilySearch index rendering “Forgon Foods” is an index error; the original sheet says “specialty frozen foods” and “frozen foods”.',
    old.get('additional_text_artifact_notes', ['', '', ''])[1] if len(old.get('additional_text_artifact_notes', [])) > 1 else '',
    '**Yad Vashem item 1724006 (Friderica Justus).** The scan is a Hungarian Emlék-Lap completed in São Paulo on 4 October 1984 by János Justus, naming her father with the surname Friedenthal (his given name left blank), birthplace “Mucsi, Hungary,” birth date 1 May 1889, residence Harc, and death “deportálás 1944 jun. Auschwitz”; relationship “édesanyám” (my mother). The 1912 Hőgyész marriage entry (no. 34) gives her birth as 3 May 1889; the conflict is kept in the book.',
    '**Hőgyész register entries 94 and 34.** The original 1913 Hőgyész civil birth register image shows György Jusztus, entry no. 94, registered 20 August 1913, born 14 August 1913, parents Jusztus Lajos (bérkocsis, 23) and Friedenthal Friderika (22). The original 1912 marriage register image shows Jusztus Lajos and Friedenthal Friderika, entry no. 34, Hőgyész, 3 November 1912. The companion Hungary follow-up report misread these as 1913 entry 45 and 1911 entry 84; a correction note is printed at the top of research/justus/hungary_followup.md and the archive uses 94 and 34 throughout. The underlying evidence images are preserved.',
]
notes = [n for n in notes if n]
meta = {
    'title': 'The Hancocks & Mortons',
    'subtitle': 'A Family History, from Oradea and the English coast to Puget Sound and Honolulu',
    'edition': 'Christmas 2026',
    'status': 'draft for review — updated 25 December 2026 with the Justus / Friedenthal / Goitein integration',
    'generated_from': 'research/story_chapters.json (see research/story_draft.md)',
    'evidence_labels': old.get('meta', {}).get('evidence_labels') or {
        'documented': 'supported by a primary/civil record, contemporaneous record, or near-contemporary obituary/testimony',
        'family-reported': 'supplied by family or a family source; plausible but not independently proved',
        'lead': 'a plausible clue not yet proven',
        'open': 'no reliable answer yet',
    },
    'word_counts': {
        'narrative_excluding_sources_lines': tot_body,
        'narrative_including_sources_lines': tot_all,
    },
}
new = {
    'meta': meta,
    'cover_markdown': cover_markdown,
    'chapters': chapters,
    'captions': old.get('captions', []),
    'additional_text_artifact_notes': notes,
}
json.dump(new, open(OLD, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('synced research/story_draft.json — chapters', len(chapters), 'words', tot_all)
