# Run from the repo root: python3 wp-export/build_landing.py
import json, glob, os, re, html, shutil
ROOT = os.getcwd()
EX = os.path.join(ROOT, 'wp-export', 'extracted'); SC = os.path.join(ROOT, 'wp-export', 'scraped')
def txt(s):
    s = re.sub(r'<(?!/?strong\b)[^>]+>', '', s)          # keep only <strong>
    s = html.unescape(s).replace('\xa0', ' ')
    return re.sub(r'\s+', ' ', s).strip()
def blocks(body):
    b = re.sub(r'(?i)<h2[^>]*>(.*?)</h2>', r'\n\n@@H2@@\1\n\n', body, flags=re.S)
    head, sep, tail = b.partition('@@H2@@')
    tail = re.sub(r'(?i)<strong>', '\n\n<strong>', tail)
    b = head + sep + tail
    b = re.sub(r'(?i)</p>|</li>|<li[^>]*>|<p[^>]*>|<br\s*/?>\s*\n|</?[ou]l[^>]*>', '\n\n', b)
    return [x for x in (txt(p) if not p.strip().startswith('@@H2@@') else p.strip() for p in re.split(r'\n\s*\n', b)) if x]
def first_sentences(t, n=170):
    out = ''
    for s in re.split(r'(?<=[.!?])\s+', t):
        if len(out) + len(s) + 1 > n and out: break
        out = (out + ' ' + s).strip()
    return out if len(out) <= n + 40 else out[:n].rsplit(' ', 1)[0] + '…'
def clean_title(t): return re.sub(r'^\d+[.)]\s*', '', t).strip(' :–-')
def strip_strong(t): return re.sub(r'</?strong>', '', t).strip()

PAGES = [("sage", "/sage/"), ("web-scraping", "/web-scraping/"), ("oracle-fusion-erp-solution", "/oracle-fusion-erp-solution/")]
out = []
for slug, path in PAGES:
    e = json.load(open(os.path.join(EX, f'page-{slug}.json'))); bl = blocks(e['body_html'])
    intro_paras, sections = [], []
    for b in bl:
        if b.startswith('@@H2@@'):
            sections.append({'heading': txt(b[6:]).rstrip(':').strip(), 'lead': [], 'items': [], 'closing': []}); continue
        if not sections: intro_paras.append(strip_strong(b)); continue
        cur = sections[-1]
        m = re.match(r'^<strong>(.*?)</strong>\s*:?\s*(.*)$', b)
        if m and len(strip_strong(m.group(1))) < 90:
            cur['items'].append({'title': clean_title(strip_strong(m.group(1))), 'text': strip_strong(m.group(2)).lstrip(': ').strip()})
        elif cur['items'] and not cur['items'][-1]['text'] and not cur['closing']: cur['items'][-1]['text'] = strip_strong(b)
        elif cur['items']: cur['closing'].append(strip_strong(b))
        else: cur['lead'].append(strip_strong(b))
    sections = [x for x in sections if x['items'] or x['lead'] or x['closing']]
    intro = intro_paras[0] if intro_paras else ''
    out.append({'slug': slug, 'path': path, 'title': e['title'].strip(), 'summary': first_sentences(intro) if intro else e['title'],
                'intro': intro, 'overview': intro_paras[1:], 'points': [], 'sections': sections})
    print(f"{slug:30} sections={[len(x['items']) for x in sections]} closing={[len(x['closing']) for x in sections]}")
os.makedirs(os.path.join(ROOT, 'src', 'data'), exist_ok=True)
open(os.path.join(ROOT, 'src', 'data', 'landing.ts'), 'w', encoding='utf8').write('export const landing = ' + json.dumps(out, indent=2, ensure_ascii=False) + ';\n')
COMP = open(os.path.join(ROOT, 'src', 'pages', 'service', '[slug].astro'), encoding='utf8').read()
# Build the shared component from the current service template
comp = COMP.replace('"../../', '"../')
a = comp.index('export function getStaticPaths()'); b = comp.index('const { service } = Astro.props;')
comp = comp[:a] + 'interface Props { service: any; }\n' + comp[b:]
os.makedirs(os.path.join(ROOT, 'src', 'components'), exist_ok=True)
open(os.path.join(ROOT, 'src', 'components', 'ServiceDetail.astro'), 'w', encoding='utf8').write(comp)
slugpage = """---
import { services } from "../../data/services";
import ServiceDetail from "../../components/ServiceDetail.astro";

export function getStaticPaths() {
  return services.map((service) => ({ params: { slug: service.slug }, props: { service } }));
}
const { service } = Astro.props;
---
<ServiceDetail service={service} />
"""
open(os.path.join(ROOT, 'src', 'pages', 'service', '[slug].astro'), 'w', encoding='utf8').write(slugpage)
for s in out:
    open(os.path.join(ROOT, 'src', 'pages', s['slug'] + '.astro'), 'w', encoding='utf8').write(f"""---
import {{ landing }} from "../data/landing";
import ServiceDetail from "../components/ServiceDetail.astro";
const service = landing.find((s) => s.slug === "{s['slug']}");
---
<ServiceDetail service={{service}} />
""")
print('done: component + 3 root pages + src/data/landing.ts')
