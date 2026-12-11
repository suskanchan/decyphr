import json, re, html, os, csv
import xml.etree.ElementTree as ET
NS = {'wp': 'http://wordpress.org/export/1.2/', 'content': 'http://purl.org/rss/1.0/modules/content/',
      'excerpt': 'http://wordpress.org/export/1.2/excerpt/', 'dc': 'http://purl.org/dc/elements/1.1/'}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'extracted'); os.makedirs(OUT, exist_ok=True)
KEYS = ['title','sub_title','banner_title','text_editor','editor','description','description_text','title_text',
        'text','content','btn_text','ac_title','ac_content','heading']
SKIP_TYPES = {'divider','ct_navigation_menu','slider_revolution'}
def clean(t):
    t = re.sub(r'<(script|style).*?</\1>', '', t, flags=re.S)
    t = re.sub(r'\[/?[a-zA-Z_]+[^\]]*\]', '', t)  # shortcodes
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t).strip()
def walk(n, out):
    if isinstance(n, list):
        for x in n: walk(x, out)
    elif isinstance(n, dict):
        if n.get('elType') == 'widget' and n.get('widgetType') not in SKIP_TYPES:
            st = n.get('settings', {}) or {}
            parts = {}
            for k in KEYS:
                v = st.get(k)
                if isinstance(v, str) and len(clean(v)) > 1 and not v.startswith('http'):
                    parts[k] = clean(v)
            for k, v in st.items():
                if isinstance(v, list):
                    for row in v:
                        if isinstance(row, dict):
                            for kk in KEYS:
                                vv = row.get(kk)
                                if isinstance(vv, str) and len(clean(vv)) > 1:
                                    parts.setdefault('items', []).append({kk: clean(vv)})
            if parts: out.append({'widget': n.get('widgetType'), **parts})
        for v in n.get('elements', []) or []: walk(v, out)
def tx(el, tag):
    e = el.find(tag, NS); return (e.text or '') if e is not None else ''
rows = []
tree = ET.parse(os.path.join(HERE, 'decyphr.xml'))
for it in tree.getroot().find('channel').findall('item'):
    ptype, status = tx(it, 'wp:post_type'), tx(it, 'wp:status')
    if ptype not in ('page', 'post', 'service') or status != 'publish': continue
    slug = tx(it, 'wp:post_name')
    meta = {}
    for m in it.findall('wp:postmeta', NS):
        meta[tx(m, 'wp:meta_key')] = tx(m, 'wp:meta_value')
    cats = [(c.get('domain'), c.text) for c in it.findall('category')]
    body = tx(it, 'content:encoded')
    blocks = []
    src = 'post_content'
    if '_elementor_data' in meta:
        try:
            walk(json.loads(meta['_elementor_data']), blocks); src = 'elementor'
        except Exception as e:
            src = 'elementor-parse-error'
    rec = {'type': ptype, 'slug': slug, 'url': tx(it, 'link'), 'title': tx(it, 'title'),
           'date': tx(it, 'wp:post_date'), 'categories': [c for d, c in cats if d == 'category'],
           'tags': [c for d, c in cats if d == 'post_tag'], 'parent_id': tx(it, 'wp:post_parent'),
           'seo_title': meta.get('_yoast_wpseo_title', ''), 'seo_description': meta.get('_yoast_wpseo_metadesc', ''),
           'excerpt': clean(tx(it, 'excerpt:encoded')), 'template': meta.get('_wp_page_template', ''),
           'source': src, 'body_html': body, 'body_text': clean(body), 'elementor_blocks': blocks}
    name = f"{ptype}-{slug or tx(it,'wp:post_id')}.json"
    json.dump(rec, open(os.path.join(OUT, name), 'w'), indent=1, ensure_ascii=False)
    n_el = sum(len(' '.join(str(v) for v in b.values())) for b in blocks)
    rows.append([ptype, slug, rec['url'], src, len(rec['body_text']), len(blocks), n_el, rec['seo_title'] != '' or rec['seo_description'] != ''])
rows.sort()
with open(os.path.join(HERE, 'INVENTORY.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['type','slug','url','source','body_chars','el_blocks','el_chars','has_seo']); w.writerows(rows)
print(f'{len(rows)} published items extracted to wp-export/extracted/')
for r in rows: print(f'{r[0]:8} {r[3]:10} body={r[4]:6} blocks={r[5]:3} elchars={r[6]:6} {r[1][:55]}')
