# Run from the repo root: python3 wp-export/build_stories.py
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
        if t in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'): s.o.append('\n\n## ')
        elif t == 'p': s.o.append('\n\n')
        elif t in ('ul', 'ol'): s.list.append([t, 0]); s.o.append('\n')
        elif t == 'li':
            l = s.list[-1] if s.list else ['ul', 0]; l[1] += 1
            s.o.append('\n' + '  ' * (len(s.list) - 1) + (f'{l[1]}. ' if l[0] == 'ol' else '- '))
        elif t in ('strong', 'b'): s.o.append('\x01')
        elif t in ('em', 'i'): s.o.append('*')
        elif t == 'br': s.o.append('\\\n')
        elif t == 'blockquote': s.o.append('\n\n> ')
        elif t == 'a': s.href = a.get('href'); s.o.append('[')
    def handle_endtag(s, t):
        if t in ('strong', 'b'): s.o.append('\x02')
        elif t in ('em', 'i'): s.o.append('*')
        elif t in ('ul', 'ol'):
            if s.list: s.list.pop()
            s.o.append('\n')
        elif t == 'a': s.o.append(f']({s.href})' if s.href else ']'); s.href = None
        elif t in ('h1','h2','h3','h4','h5','h6','p'): s.o.append('\n')
    def handle_data(s, d): s.o.append(re.sub(r'\s+', ' ', d))
    def text(s):
        x = ''.join(s.o)
        x = re.sub(r'\x01([^\x02]*)\x02', lambda m: (m.group(1) if not m.group(1).strip() else re.sub(r'^(\s*)(.*?)(\s*)$', lambda k: (k.group(1) + '**' + k.group(2) + '**' + k.group(3)) if '\n' not in k.group(2) else k.group(0), m.group(1), flags=re.S)), x, flags=re.S)
        x = x.replace('\x01', '').replace('\x02', '')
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

SERVICE_TITLES = {s.lower() for s in ['NetSuite','Yardi Voyager','Database Development','Application Development','Data Analytics','Microsoft Dynamics AX','Python Modules','IT Infrastructure Management','Enterprise Data Warehouse','ERP Implementation']}
def cut_widgets(html_):
    # drop the theme's related-services / recent-posts widgets that follow the real content
    for m in re.finditer(r'(?is)<h[1-6][^>]*>(.*?)</h[1-6]>', html_):
        t = re.sub(r'<[^>]+>', '', m.group(1)).strip().lower().replace('&amp;', '&')
        if '<a ' in m.group(1) or t in SERVICE_TITLES or t in STOP:
            return html_[:m.start()]
    return html_
STOP = {'featured services', 'we help to get solutions!', 'recent posts', 'our blog', 'latest news', 'our services will solve business problems'}
STORIES = ['operating-backbone-4000-unit-portfolio-2', 'operating-backbone-4000-unit-portfolio-3']
outdir = os.path.join(ROOT, 'src', 'content', 'stories'); os.makedirs(outdir, exist_ok=True)
for slug in STORIES:
    e = json.load(open(os.path.join(EX, f'page-{slug}.json')))
    p = MD(); p.feed(cut_widgets(e['body_html'])); body = p.text()
    body = re.sub(r'^\s*(Case study|Featured Services)\s*$', '', body, flags=re.M)
    def fix_para(par):
        if par.startswith(('#', '-', '>', '1.')) or '\\\n' not in par: return par
        lines = [l.strip() for l in par.split('\\\n') if l.strip()]
        out, run = [], []
        def flush():
            nonlocal run
            if len(run) >= 2: out.append('\n'.join('- ' + r for r in run))
            else: out.extend(run)
            run = []
        for l in lines:
            plain = re.sub(r'\*\*', '', l)
            if l.startswith('**') and l.endswith('**'): flush(); out.append(l); continue
            if len(plain) < 100 and not plain.endswith(('.', ':', '!', '?')): run.append(l)
            else: flush(); out.append(l)
        flush()
        # join: consecutive prose lines stay a paragraph with hard breaks, lists are blocks
        res, prev_list = [], False
        for o in out:
            is_list = o.startswith('- ')
            if is_list or prev_list or not res: res.append(o)
            else: res[-1] = res[-1] + '\\\n' + o
            prev_list = is_list
        return '\n\n'.join(res)
    body = '\n\n'.join(fix_para(p) for p in body.split('\n\n')); body = re.sub(r'\n{3,}', '\n\n', body).strip() + '\n'
    first = next((l for l in body.split('\n\n') if len(l.strip()) > 60 and not l.startswith(('#', '-', '>'))), '')
    desc = short(re.sub(r'[*_\[\]\\]', '', first).replace('\n', ' '), 155)
    fm = ['---', f'title: {json.dumps(e["title"].strip(), ensure_ascii=False)}', f'description: {json.dumps(desc, ensure_ascii=False)}', '---', '']
    open(os.path.join(outdir, slug + '.md'), 'w', encoding='utf8').write('\n'.join(fm) + '\n' + body)
    print(f'{slug}: {len(body.split())} words, {body.count(chr(10)+"## ")+body.startswith("## ")} sections')
# content collection
cc = os.path.join(ROOT, 'src', 'content.config.ts'); t = open(cc, encoding='utf8').read()
if 'const stories' not in t:
    stories = """const stories = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/stories" }),
  schema: z.object({ title: z.string(), description: z.string() }),
});

export const collections = { insights, stories };"""
    assert t.count('export const collections = { insights };') == 1
    open(cc, 'w', encoding='utf8').write(t.replace('export const collections = { insights };', stories))
    print('content.config.ts updated')
comp = """---
import { render } from "astro:content";
import BaseLayout from "../layouts/BaseLayout.astro";
import PageHero from "./PageHero.astro";
import CTA from "./CTA.astro";
interface Props { entry: any; }
const { entry } = Astro.props;
const { Content } = await render(entry);
---
<BaseLayout title={entry.data.title} description={entry.data.description}>
  <PageHero eyebrow="Case study" title={entry.data.title} intro={entry.data.description} />
  <section class="section">
    <div class="container narrow prose"><Content /></div>
  </section>
  <CTA eyebrow="Your story" title="Your challenge could be the next story." label="Discuss Your Challenge" />
</BaseLayout>
<style>
  .narrow { max-width: 760px; }
  .prose :global(h2) { font-size: var(--text-h3); margin-top: var(--space-12); }
  .prose :global(h2:first-child) { margin-top: 0; }
  .prose :global(p), .prose :global(li) { font-size: 1.125rem; line-height: 1.75; }
  .prose :global(ul), .prose :global(ol) { padding-left: 1.4rem; margin: 0 0 var(--space-4); }
  .prose :global(a) { color: var(--color-brand); text-underline-offset: 3px; }
</style>
"""
open(os.path.join(ROOT, 'src', 'components', 'StoryDetail.astro'), 'w', encoding='utf8').write(comp)
for slug in STORIES:
    open(os.path.join(ROOT, 'src', 'pages', slug + '.astro'), 'w', encoding='utf8').write(f"""---
import {{ getEntry }} from "astro:content";
import StoryDetail from "../components/StoryDetail.astro";
const entry = await getEntry("stories", "{slug}");
---
<StoryDetail entry={{entry}} />
""")
print('done: 2 stories, component, 2 root pages')
