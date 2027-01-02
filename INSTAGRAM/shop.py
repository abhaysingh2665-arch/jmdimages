"""Builds docs/index.html: the 'link in bio' page. Every product has a Buy on Amazon button;
products already posted on Instagram come first, newest first."""
import json, os, html, lib
from PIL import Image
STORE = "https://www.amazon.in/stores/page/499D836B-9EDF-4562-89C1-45AFAD07AA25"
done = lib.posted(os.path.join(lib.HERE, "posted.json"))
prods = lib.products()
seen = sorted([p for p in prods if p["asin"] in done], key=lambda p: done[p["asin"]].get("at", ""), reverse=True)
rest = [p for p in prods if p["asin"] not in done]
def card(p):
    e = html.escape; img = "img/" + p["asin"] + ".jpg"; dest = os.path.join(lib.ROOT, "docs", img)
    if not os.path.exists(dest):   # neutral file names: no supplier names in the page
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        im = Image.open(p["main"] or p["room"]).convert("RGB"); im.thumbnail((480, 480)); im.save(dest, quality=80)
    return (f'<a class="c" href="https://www.amazon.in/dp/{p["asin"]}" data-t="{e((p["name"]+" "+p["kind"][0]).lower())}">'
            f'<img loading="lazy" src="{e(img)}" alt="{e(p["name"])} by ORAVELLE"><b>{e(p["name"])}</b>'
            f'<span>{e(lib.rupees(p["price"]) or "")}</span><i>Buy on Amazon</i></a>')
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ORAVELLE lights - buy on Amazon</title><meta name="description" content="ORAVELLE chandeliers, pendant, wall and table lights. Pan-India delivery through Amazon.">
<style>body{{margin:0;background:#14110f;color:#f3ead9;font-family:system-ui,sans-serif}}header{{text-align:center;padding:28px 16px 8px}}
h1{{letter-spacing:.35em;font-weight:500;margin:0;font-size:26px}}p{{opacity:.75;margin:8px 0 16px;font-size:14px}}
.s{{display:inline-block;background:#c9a24a;color:#14110f;padding:13px 26px;border-radius:30px;font-weight:700;text-decoration:none}}
input{{display:block;margin:18px auto 4px;width:min(420px,86%);padding:12px 16px;border-radius:26px;border:1px solid #5a4d3a;background:#1e1a16;color:inherit;font-size:16px}}
h2{{font-size:13px;letter-spacing:.2em;text-transform:uppercase;opacity:.7;padding:18px 14px 0;margin:0}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px;padding:12px}}
.c{{background:#1e1a16;border-radius:12px;overflow:hidden;color:inherit;text-decoration:none;display:flex;flex-direction:column}}
.c img{{width:100%;aspect-ratio:1;object-fit:cover;background:#fff}}.c b{{font-size:13px;font-weight:600;padding:8px 10px 2px}}
.c span{{padding:0 10px;color:#c9a24a;font-weight:700}}.c i{{font-style:normal;margin:8px 10px 10px;background:#c9a24a;color:#14110f;text-align:center;padding:9px;border-radius:20px;font-weight:700;font-size:13px}}</style></head>
<body><header><h1>ORAVELLE</h1><p>Statement lights · Pan-India delivery through Amazon</p>
<a class="s" href="{STORE}">Visit the ORAVELLE store on Amazon</a>
<input id="q" placeholder="Search: chandelier, wall light, mirror light..."></header>
<h2>As seen on Instagram</h2><div class="g">{"".join(card(p) for p in seen)}</div>
<h2>Full collection</h2><div class="g">{"".join(card(p) for p in rest)}</div>
<script>q.oninput=()=>{{const v=q.value.toLowerCase();document.querySelectorAll('.c').forEach(c=>c.style.display=c.dataset.t.includes(v)?'':'none')}}</script>
</body></html>"""
assert not lib.BANNED.search(page), "banned word in shop page"
os.makedirs(os.path.join(lib.ROOT, "docs"), exist_ok=True)
open(os.path.join(lib.ROOT, "docs", "index.html"), "w", encoding="utf-8").write(page)
print("shop page:", len(seen), "posted +", len(rest), "others")
