"""Makes data/templates.csv, data/templates.jsonl and README.md from the builder's catalogue.

Run from this folder: python build.py   (the builder must be the sibling folder)
Only published English templates go in, and only facts about them: no template files.
"""
import collections, csv, datetime, glob, json, os, re

BUILDER = '../workspace-templates-builder'
SITE = 'https://workspacetemplates.com'
EXTRA_FORMATS = {'google-docs': 'Google Docs', 'google-sheets': 'Google Sheets', 'google-slides': 'Google Slides',
                 'n8n': 'n8n', 'notion': 'Notion', 'microsoft-word': 'Microsoft Word', 'microsoft-excel': 'Microsoft Excel'}
FILES = {'docx': 'Word', 'xlsx': 'Excel', 'pptx': 'PowerPoint', 'json': 'n8n JSON', 'drawio': 'draw.io', 'csv': 'CSV', 'md': 'Markdown'}


def path(slug):
    slug = re.sub(r'-(google-docs|word)$', '-docs', slug)
    slug = re.sub(r'-(google-slides|powerpoint)$', '-slides', slug)
    return re.sub(r'-(google-sheets|excel)$', '-sheets', slug)


rows = []
for name in sorted(glob.glob(f'{BUILDER}/catalogue/templates/*.json')):
    with open(name, encoding='utf-8') as f:
        t = json.load(f)
    if not t.get('published') or t.get('lang', 'en') != 'en':
        continue
    rows.append({
        'id': path(t['slug']), 'title': t['title'], 'description': t['description'], 'category': t['category'],
        'type': t['templateType'], 'made_for': EXTRA_FORMATS[t['platform']],
        'download_formats': sorted({d['format'] for d in t['downloads']}), 'tags': t['tags'],
        'google_copy': bool(t.get('googleCopyUrl')), 'price': t['pricing'], 'updated': t['updatedAt'],
        'url': f"{SITE}/templates/{path(t['slug'])}/", '_slug': t['slug'],
    })
assert len({r['id'] for r in rows}) == len(rows), 'two templates share an address'

public = [{k: v for k, v in r.items() if k != '_slug'} for r in rows]
with open('data/templates.jsonl', 'w', encoding='utf-8', newline='\n') as f:
    for r in public:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
with open('data/templates.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, public[0].keys())
    w.writeheader()
    for r in public:
        w.writerow({k: '; '.join(v) if isinstance(v, list) else v for k, v in r.items()})

# The README lists the slugs in top100.txt: "## Group" lines, then one slug a line.
by_slug = {r['_slug']: r for r in rows}
listing, count = [], 0
if os.path.exists('top100.txt'):
    for line in open('top100.txt', encoding='utf-8').read().split('\n'):
        line = line.strip()
        if line.startswith('## '):
            listing += ['', line, '', '| Template | What it does | Opens in |', '| --- | --- | --- |']
        elif line:
            r = by_slug[line]
            files = ', '.join([r['made_for']] + [FILES[x] for x in r['download_formats']])
            listing.append(f"| [{r['title']}]({r['url']}) | {r['description'].replace('|', '/')} | {files} |")
            count += 1
stats = {'total': len(rows), 'listed': count, 'date': datetime.date.today().isoformat(),
         'by_category': collections.Counter(r['category'] for r in rows).most_common(),
         'by_made_for': collections.Counter(r['made_for'] for r in rows).most_common()}
for source, target in (('README.in.md', 'README.md'), ('dataset-card.in.md', 'data/README.md')):
    if os.path.exists(source):
        text = open(source, encoding='utf-8').read()
        text = text.replace('{{TOTAL}}', f"{len(rows):,}").replace('{{LISTED}}', str(count)).replace('{{DATE}}', stats['date'])
        text = text.replace('{{LIST}}', '\n'.join(listing).strip())
        text = text.replace('{{CATEGORIES}}', '\n'.join(f'| {k} | {v:,} |' for k, v in stats['by_category']))
        open(target, 'w', encoding='utf-8', newline='\n').write(text)
print(json.dumps(stats))
