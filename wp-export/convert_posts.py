# Run from the repo root: python3 wp-export/convert_posts.py
import json, glob, os, re, html
from html.parser import HTMLParser
ROOT = os.getcwd()
EX = os.path.join(ROOT, 'wp-export', 'extracted'); SC = os.path.join(ROOT, 'wp-export', 'scraped')
OUT = os.path.join(ROOT, 'src', 'content', 'insights')
os.makedirs(OUT, exist_ok=True)

class MD(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.o = []; s.list = []; s.href = None
    def handle_starttag(s, t, a):
        a = dict(a)
        if t in ('h1', 'h2'): s.o.append('\n\n## ')
        elif t == 'h3': s.o.append('\n\n### ')
        elif t in ('h4', 'h5', 'h6'): s.o.append('\n\n#### ')
        elif t == 'p': s.o.append('\n\n')
        elif t in ('ul', 'ol'): s.list.append([t, 0]); s.o.append('\n')
        elif t == 'li':
            l = s.list[-1] if s.list else ['ul', 0]; l[1] += 1
            s.o.append('\n' + '  ' * (len(s.list) - 1) + (f'{l[1]}. ' if l[0] == 'ol' else '- '))
        elif t in ('strong', 'b'): s.o.append('**')
        elif t in ('em', 'i'): s.o.append('*')
        elif t == 'br': s.o.append('\\\n')
        elif t == 'blockquote': s.o.append('\n\n> ')
        elif t == 'a': s.href = a.get('href'); s.o.append('[')
    def handle_endtag(s, t):
        if t in ('strong', 'b'): s.o.append('**')
        elif t in ('em', 'i'): s.o.append('*')
        elif t in ('ul', 'ol'):
            if s.list: s.list.pop()
            s.o.append('\n')
        elif t == 'a': s.o.append(f']({s.href})' if s.href else ']'); s.href = None
        elif t in ('h1','h2','h3','h4','h5','h6','p'): s.o.append('\n')
    def handle_data(s, d): s.o.append(re.sub(r'\s+', ' ', d))
    def text(s):
        x = ''.join(s.o)
        x = re.sub(r'\*\*[ \t]*\*\*', '', x)                 # empty bold
        x = re.sub(r'\*\*([^*\n]*?)[ \t]+\*\*', r'**\1** ', x)
        x = re.sub(r'\*\*[ \t]+([^*\n]*?)\*\*', r' **\1**', x)
        x = re.sub(r'(?<!\\)[ \t]+\n', '\n', x); x = re.sub(r'\n{3,}', '\n\n', x)
        return x.strip() + '\n'

def short(text, n=155):
    text = re.sub(r'\s+', ' ', text).strip()
    if len(text) <= n: return text
    cut = text[:n].rsplit(' ', 1)[0].rstrip(',;:-')
    return cut + '…' if not cut.endswith('.') else cut

from collections import Counter
recs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(EX, 'post-*.json')))]
dupes = {d for d, n in Counter(r['seo_description'].strip() for r in recs).items() if d and n > 1}
def fits(title, d):
    w = {x for x in re.findall(r'[a-z]{5,}', title.lower())}
    return len([x for x in w if x in d.lower()]) >= 2
review = []
for f in sorted(glob.glob(os.path.join(EX, 'post-*.json'))):
    e = json.load(open(f)); slug = e['slug']
    p = MD(); p.feed(e['body_html']); body = p.text()
    scp = os.path.join(SC, slug + '.json')
    live = json.load(open(scp)) if os.path.exists(scp) else {}
    desc, how = e['seo_description'].strip(), 'yoast'
    if desc in dupes and not fits(e['title'], desc): desc = ''
    lm = (live.get('meta_description') or '').strip()
    if not desc and lm and lm not in dupes: desc, how = lm, 'live meta'
    if not desc:
        first = next((l for l in body.split('\n\n') if len(l.strip()) > 60 and not l.startswith(('#', '-', '>', '1.'))), '').replace('\\\n', ' ')
        desc, how = short(re.sub(r'[*_\[\]]|\(http[^)]*\)', '', first)), 'GENERATED from first paragraph'
    desc = short(desc.replace('\\', ''), 300 if how != 'GENERATED from first paragraph' else 155)
    fm = ['---', f'title: {json.dumps(e["title"], ensure_ascii=False)}', f'description: {json.dumps(desc, ensure_ascii=False)}',
          f'pubDate: {e["date"][:10]}', 'featuredImageAlt: ""', 'category: "Consulting"', 'tags: []', 'featured: false', 'draft: false', 'sample: false', '---', '']
    open(os.path.join(OUT, slug + '.md'), 'w', encoding='utf8').write('\n'.join(fm) + '\n' + body)
    words = len(body.split())
    review.append((slug, how, words)); print(f'{how:30} {words:5}w  {slug[:60]}')
with open(os.path.join(ROOT, 'wp-export', 'NEEDS-REVIEW.md'), 'w') as r:
    r.write('# Needs review\n\n## Post descriptions written by script (check or rewrite)\n')
    for s, h, w in review:
        if h.startswith('GENERATED'): r.write(f'- {s}\n')
print(f'\n{len(review)} posts written to src/content/insights/')
