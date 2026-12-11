# Run from the repo root: python3 wp-export/route_patch.py
import os, re, subprocess, glob
MOVES = [  # (from, to, import depth drops by one?)
    ("src/pages/insights/[slug].astro", "src/pages/[slug].astro", True),
    ("src/pages/insights/index.astro", "src/pages/blog/index.astro", False),
    ("src/pages/insights/category/[category].astro", "src/pages/category/[category].astro", True),
    ("src/pages/insights/tag/[tag].astro", "src/pages/tag/[tag].astro", True),
    ("src/pages/services/[slug].astro", "src/pages/service/[slug].astro", False),
]
def sh(*a): subprocess.run(a, check=True)
for src, dst, drop in MOVES:
    if not os.path.exists(src):
        print("skip (already moved?):", src); continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try: sh("git", "mv", src, dst)
    except Exception: os.rename(src, dst)
    if drop:
        t = open(dst, encoding="utf8").read()
        t = re.sub(r'(from\s+")\.\./', r'\1', t)  # remove one "../" from every relative import
        open(dst, "w", encoding="utf8").write(t)
    print("moved", src, "->", dst)
RULES = [
    (r'/insights/category/\$\{([^}]*)\}', r'/category/${\1}/'),
    (r'/insights/tag/\$\{([^}]*)\}', r'/tag/${\1}/'),
    (r'/insights/\$\{([^}]*\.id)\}', r'/${\1}/'),
    (r'(href[=:]\s*\{?")/insights(")', r'\1/blog/\2'),
    (r'/services/\$\{([^}]*)\}', r'/service/${\1}/'),
]
total = 0
for f in glob.glob("src/**/*", recursive=True):
    if not f.endswith((".astro", ".ts")) or f.startswith("src/content"): continue
    t = open(f, encoding="utf8").read(); o = t
    for pat, rep in RULES:
        t, n = re.subn(pat, rep, t); total += n
    if t != o: open(f, "w", encoding="utf8").write(t); print("updated", f)
print("link rewrites:", total)
print("\nLeftovers to check (should be only the content-collection name):")
subprocess.run("grep -rn '/insights\\|/services/' src --include='*.astro' --include='*.ts' | grep -v '^src/content' | cut -c1-140", shell=True)
