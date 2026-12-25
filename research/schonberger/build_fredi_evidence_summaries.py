import json, re, io, os, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = r'C:\Users\Quinn\HancockFamilyHistory\research\schonberger\evidence_fredi_europe'

# 1. Ancestry key records
key_ids = {'4949749', '5349839', '848195', '878287', '4327318', '5299801'}
found = {}
for fn in ['ancestry_family_results.json', 'ancestry_variants_results.json']:
    data = json.load(open(os.path.join(base, fn), encoding='utf-8'))
    for rec in data:
        d = rec.get('data') or {}
        for it in d.get('items') or []:
            if it.get('recordId') in key_ids:
                f = {x['label']: (x.get('unveiled') or x.get('text') or '') for x in it['fields'] if x['label'] not in ('View Record',)}
                found[it['recordId']] = {
                    'recordId': it['recordId'],
                    'collectionId': it.get('collectionId'),
                    'collectionTitle': it.get('collectionTitle'),
                    'recordUrl': 'https://www.ancestry.com/search/collections/9800/records/' + it['recordId'],
                    'fields_as_indexed': f,
                    'source_search': rec['url'],
                    'source_search_label': rec['q'].get('label'),
                    'capture_file': fn,
                }
json.dump(found, open(os.path.join(base, 'ancestry_rio_key_records.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def g(rid, label):
    return found.get(rid, {}).get('fields_as_indexed', {}).get(label, '')

lines = []
lines.append('ANCESTRY - Rio de Janeiro, Brazil, Immigration Cards, 1900-1965 (index only; images/paywalled record pages not viewed)')
lines.append('Source: Ancestry.com, collection 9800; index derived from FamilySearch collection 1932363; originals Arquivo Nacional, Rio de Janeiro.')
lines.append('')
for rid, note in [
    ('4949749', 'PRIMARY BRAZIL RECORD FOR FREDI/ALFREDO CANDIDATE'),
    ('5349839', 'MADELEINE JOAN JUSTUS - BRAZIL CARD'),
    ('848195', 'EXCLUDED SAME-NAME CANDIDATE (Novi Sad, parents Sigmund & Irene)'),
    ('878287', 'EXCLUDED SAME-NAME CANDIDATE (duplicate/related card for 848195)'),
    ('4327318', 'UNRELATED PHONETIC MATCH (Elvira Schenberger)'),
    ('5299801', 'UNRELATED PHONETIC MATCH (Elvira Schenberger)'),
]:
    lines.append('==== ' + rid + ' - ' + note + ' ====')
    lines.append('URL: https://www.ancestry.com/search/collections/9800/records/' + rid)
    for label in ['Name', 'Birth Date', 'Birth Place', 'Arrival Date', 'Relative(s)']:
        v = g(rid, label)
        if v:
            lines.append('  %s: %s' % (label, v))
    lines.append('')
open(os.path.join(base, 'ancestry_rio_key_records.txt'), 'w', encoding='utf-8').write('\n'.join(lines))

# 2. Yad Vashem results summary
yad = json.load(open(os.path.join(base, 'yadvm_fredi_queries.json'), encoding='utf-8'))
yl = []
yl.append('YAD VASHEM NAMES DATABASE - QUERIES RUN 25 DEC 2026 (via collections.yadvashem.org UI)')
for rec in yad:
    q = rec['q']
    qs = ' '.join('%s=%s' % (k, v) for k, v in q.items())
    yl.append('')
    yl.append('### ' + qs + ' | ' + str(rec.get('summary', rec.get('error', ''))))
    for r in rec.get('rows', []):
        yl.append('  ' + r['t'] + ' | https://collections.yadvashem.org' + (r['u'] or ''))
open(os.path.join(base, 'yadvm_fredi_results_summary.txt'), 'w', encoding='utf-8').write('\n'.join(yl))

# 3. Descopera IDX rows
import fitz
dl = []
dl.append('DESOPERA (National Archives of Romania) register index rows - extracted from IDX PDFs')
for f, cid, title in [
    ('descopera_gabriella_IDX.pdf', '9919012', 'Oradea - născuți, BH-F-00032-01509-00060 (1916.12.22-1918.06.25), cota page https://descopera.arhivelenationale.ro/cota/?cid=9919012'),
    ('descopera_jeno_marriage_IDX.pdf', '9747032', 'Oradea - căsătoriți, BH-F-00032-01509-00033 (1913.06.15-1914.10.27), cota page https://descopera.arhivelenationale.ro/cota/?cid=9747032'),
]:
    dl.append('')
    dl.append('==== ' + title + ' ====')
    d = fitz.open(os.path.join(base, f))
    for i, p in enumerate(d):
        t = p.get_text()
        if re.search(r'Schonberger', t):
            ls = [x.strip() for x in t.split('\n') if x.strip()]
            for j, x in enumerate(ls):
                if re.search(r'Schonberger', x):
                    dl.append('IDX PDF page %d: ' % (i + 1) + ' | '.join(ls[max(0, j - 2):j + 9]))
open(os.path.join(base, 'descopera_idx_key_rows.txt'), 'w', encoding='utf-8').write('\n'.join(dl))
print('written')
