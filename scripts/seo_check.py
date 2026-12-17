import os
import re
import json
import subprocess
import xml.etree.ElementTree as ET

BASE = "https://kidsvalleybagless.in"
errors = []

def check_asset(url_path, source_file):
    if not url_path.startswith("/") or url_path.startswith("//"):
        return
    clean = url_path.split("?")[0].split("#")[0]
    if clean == "/":
        target = os.path.join("dist", "index.html")
    else:
        cand1 = os.path.join("dist", clean.lstrip("/"))
        cand2 = os.path.join("dist", clean.strip("/"), "index.html")
        target = cand1 if os.path.isfile(cand1) else cand2
    if not os.path.isfile(target):
        errors.append(f"Broken local ref {url_path} in {source_file}")

# 1. Check all HTML files in dist/
titles = {}
descs = {}
html_files = []
for root, _, files in os.walk("dist"):
    for fn in files:
        if fn.endswith(".html"):
            html_files.append(os.path.join(root, fn))

for fp in sorted(html_files):
    txt = open(fp, encoding="utf-8").read()
    head = txt.split("</head>")[0]
    if "./favicon.ico" in txt or "./assets/" in txt:
        errors.append(f"Relative ./ asset path in {fp}")
    if head.count("<title>") != 1:
        errors.append(f"Expected 1 <title> in {fp}")
    if "404.html" not in fp:
        if head.count('rel="canonical"') != 1:
            errors.append(f"Expected 1 canonical in {fp}")
        if head.count('name="description"') != 1:
            errors.append(f"Expected 1 meta description in {fp}")
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', head, re.S):
            try:
                json.loads(m.group(1))
            except Exception as exc:
                errors.append(f"Invalid JSON-LD in {fp}: {exc}")

    is_noindex = "noindex" in head
    t = re.search(r"<title>(.*?)</title>", head, re.S).group(1).strip()
    if not is_noindex and "404.html" not in fp:
        if t in titles:
            errors.append(f"Duplicate title '{t}' in {fp} and {titles[t]}")
        titles[t] = fp
        dm = re.search(r'<meta name="description" content="([^"]*)"', head)
        d = dm.group(1) if dm else ""
        if d in descs:
            errors.append(f"Duplicate description in {fp} and {descs[d]}")
        descs[d] = fp

    # Check H1 count on full static SEO pages (not SPA shell)
    if 'class="kv-seo-wrap"' in txt:
        h1s = re.findall(r"<h1\b", txt)
        if len(h1s) != 1:
            errors.append(f"Expected 1 <h1> in {fp}, got {len(h1s)}")

    for attr in ("href", "src"):
        for m in re.finditer(rf'{attr}="(/[^"]*)"', txt):
            check_asset(m.group(1), fp)

# 2. Check sitemap.xml
sm_tree = ET.parse("dist/sitemap.xml")
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
locs = [el.text.strip() for el in sm_tree.findall(".//s:loc", ns)]
for loc in locs:
    assert loc.startswith(BASE), errors.append(f"Bad sitemap loc {loc}")
    rel = loc[len(BASE):]
    fp = "dist/index.html" if rel == "/" else os.path.join("dist", rel.strip("/"), "index.html")
    if not os.path.isfile(fp):
        errors.append(f"Sitemap target missing: {fp}")
    else:
        head = open(fp, encoding="utf-8").read().split("</head>")[0]
        if "noindex" in head:
            errors.append(f"Noindex page in sitemap: {loc}")

# 3. Check robots.txt & rss.xml & logo size
robots = open("dist/robots.txt", encoding="utf-8").read()
if f"Sitemap: {BASE}/sitemap.xml" not in robots:
    errors.append("robots.txt missing Sitemap directive")

ET.parse("dist/rss.xml")
logo_sz = os.path.getsize("dist/images/logo.png")
if logo_sz > 51200:
    errors.append(f"logo.png exceeds 50 KB budget: {logo_sz} bytes")

# 4. Check JS syntax
res = subprocess.run(["node", "--check", "dist/assets/index-DsFv3oBt.js"], capture_output=True, text=True)
if res.returncode != 0:
    errors.append(f"JS syntax check failed: {res.stderr}")

print(f"Checked {len(html_files)} HTML files, {len(locs)} sitemap URLs, logo.png={logo_sz}B.")
if errors:
    for e in errors:
        print("ERROR:", e)
    raise SystemExit(1)
print("ALL SEO CHECKS PASSED!")
