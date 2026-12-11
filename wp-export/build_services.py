# Run from the repo root: python3 wp-export/build_services.py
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
services = []; review = []
for f in glob.glob(os.path.join(EX, 'service-*.json')):
    e = json.load(open(f)); bl = blocks(e['body_html'])
    intro_paras, sections = [], []
    for b in bl:
        if b.startswith('@@H2@@'):
            sections.append({'heading': txt(b[6:]).rstrip(':').strip(), 'lead': [], 'items': [], 'closing': []}); continue
        if not sections: intro_paras.append(strip_strong(b)); continue
        cur = sections[-1]
        m = re.match(r'^<strong>(.*?)</strong>\s*:?\s*(.*)$', b)
        if m and len(strip_strong(m.group(1))) < 90:
            cur['items'].append({'title': clean_title(strip_strong(m.group(1))), 'text': strip_strong(m.group(2)).lstrip(': ').strip()})
        elif cur['items']: cur['closing'].append(strip_strong(b))
        else: cur['lead'].append(strip_strong(b))
    sections = [x for x in sections if x['items'] or x['lead'] or x['closing']]
    fixed = sections[0]['items'] if sections else []
    intro = intro_paras[0] if intro_paras else ''
    s = {'slug': e['slug'], 'title': e['title'].strip(), 'summary': first_sentences(intro) if intro else e['title'],
         'intro': intro, 'overview': intro_paras[1:], 'points': [o['title'] for o in fixed], 'sections': sections}
    services.append(s)
    flag = []
    if len(intro) < 120: flag.append('THIN: no real body, intro only')
    if not sections: flag.append('no sections parsed')
    if any(len(o['text']) < 20 for x in sections for o in x['items']): flag.append('item with short text')
    if flag: review.append((e['slug'], '; '.join(flag)))
# order: as listed on the live /services/ page when possible
order = []
sp = os.path.join(SC, 'services.json')
if os.path.exists(sp):
    for l in json.load(open(sp)).get('links', []):
        m = re.search(r'/service/([^/]+)/', l['href'])
        if m and m.group(1) not in order: order.append(m.group(1))
rank = {s: i for i, s in enumerate(order)}
services.sort(key=lambda s: (rank.get(s['slug'], 999), s['title']))
old = os.path.join(ROOT, 'src', 'data', 'services.ts')
bak = os.path.join(ROOT, 'wp-export', 'services.sample.ts')
if os.path.exists(old) and not os.path.exists(bak): shutil.copy(old, bak)
open(old, 'w', encoding='utf8').write('export const services = ' + json.dumps(services, indent=2, ensure_ascii=False) + ';\n')
TEMPLATE = '''---
import BaseLayout from "../../layouts/BaseLayout.astro";
import PageHero from "../../components/PageHero.astro";
import SectionHeading from "../../components/SectionHeading.astro";
import CTA from "../../components/CTA.astro";
import { services } from "../../data/services";

export function getStaticPaths() {
  return services.map((service) => ({ params: { slug: service.slug }, props: { service } }));
}
const { service } = Astro.props;
const i = services.findIndex((s) => s.slug === service.slug);
const others = [1, 2, 3, 4].map((n) => services[(i + n) % services.length]);
const sections = service.sections ?? [];
---
<BaseLayout title={service.title} description={service.summary}>
  <PageHero eyebrow="Our services" title={service.title} intro={service.intro} />
  {service.overview && service.overview.length > 0 && (
    <section class="section">
      <div class="container prose">{service.overview.map((p) => <p>{p}</p>)}</div>
    </section>
  )}
  {sections.map((sec, n) => (
    <section class={n % 2 === 0 ? "section section--surface" : "section"}>
      <div class="container">
        <SectionHeading eyebrow={n === 0 ? "What's included" : "Why Decyphr"} title={sec.heading} />
        {sec.lead.length > 0 && <div class="prose">{sec.lead.map((p) => <p>{p}</p>)}</div>}
        {sec.items.length > 0 && <ul class="points">{sec.items.map((o) => <li class="card"><h3 class="t4">{o.title}</h3>{o.text && <p>{o.text}</p>}</li>)}</ul>}
        {sec.closing.length > 0 && <div class="closing prose">{sec.closing.map((p) => <p>{p}</p>)}</div>}
      </div>
    </section>
  ))}
  <section class="section">
    <div class="container">
      <SectionHeading eyebrow="Related services" title="Often combined with" />
      <div class="grid grid--2">
        {others.map((o) => <article class="card"><h3 class="t4">{o.title}</h3><p>{o.summary}</p><a class="link-arrow" href={`/service/${o.slug}/`}>Explore</a></article>)}
      </div>
    </div>
  </section>
  <CTA eyebrow="Next step" title={`Talk to us about ${service.title.toLowerCase()}.`} label="Discuss Your Needs" />
</BaseLayout>
<style>
  .points { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-4); }
  @media (min-width: 720px) { .points { grid-template-columns: repeat(2, 1fr); } }
  .prose { max-width: 760px; } .prose p { font-size: 1.125rem; line-height: 1.75; }
  .closing { margin-top: var(--space-8); }
</style>
'''
open(os.path.join(ROOT, 'src', 'pages', 'service', '[slug].astro'), 'w', encoding='utf8').write(TEMPLATE)
with open(os.path.join(ROOT, 'wp-export', 'NEEDS-REVIEW.md'), 'a') as r:
    r.write('\n## Services to check (parsed from WordPress)\n')
    for s, why in sorted(review): r.write(f'- {s}: {why}\n')
for s in services: print(f"{s['slug'][:30]:30} sections={[len(x['items']) for x in s['sections']]} closing={[len(x['closing']) for x in s['sections']]} lead={[len(x['lead']) for x in s['sections']]} overview={len(s['overview'])}")
print(f'\n{len(services)} services written to src/data/services.ts; flagged: {len(review)}')
