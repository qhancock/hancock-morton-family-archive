# -*- coding: utf-8 -*-
import json, os
ROOT = r'C:\Users\Quinn\HancockFamilyHistory'
data = json.load(open(os.path.join(ROOT, 'research', 'story_chapters.json'), encoding='utf-8'))
out = ['# The Hancocks & Mortons — Story Draft (updated 25 December 2026)', '']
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
