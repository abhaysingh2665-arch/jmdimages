"""Square, watermarked post images for posting by hand (browser capture route).
Usage: python snap.py <count>  -> writes INSTAGRAM/snap/<asin>.jpg and snap_batch.json
Order: mass-market first (Rs 1,000-3,000), mixed by type, cheapest ranges before premium."""
import json, os, sys, lib
from PIL import Image, ImageDraw, ImageFont
FONT = os.path.join(lib.HERE, "fonts", "Montserrat.ttf")
def F(s, w):
    f = ImageFont.truetype(FONT, s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
GOLD = (212, 178, 110); BG = (16, 13, 10); CREAM = (232, 224, 210); S = 1080
def order():
    P = lib.products(); price = lambda p: float(p["price"] or 0)
    band = lambda p: 0 if 1000 <= price(p) <= 3000 else 1 if price(p) <= 6000 else 2
    out = []
    for b in (0, 1, 2):
        grp = {}
        for p in [p for p in P if band(p) == b]: grp.setdefault(p["kind"][0], []).append(p)
        while any(grp.values()):
            for k in list(grp):
                if grp[k]: out.append(grp[k].pop(0))
    return out
def make(p, dest):
    src = Image.open(p["room"] or p["main"]).convert("RGB"); w, h = src.size; m = min(w, h)
    im = src.crop(((w - m) // 2, 0, (w - m) // 2 + m, m)).resize((S, S), Image.LANCZOS)
    # faint repeated watermark across the photo
    wm = Image.new("RGBA", (S * 2, S * 2), (0, 0, 0, 0)); dw = ImageDraw.Draw(wm); f = F(34, 600)
    for yy in range(0, S * 2, 210):
        for xx in range(-200 + (yy // 210 % 2) * 230, S * 2, 460):
            x = xx
            for c in "ORAVELLE": dw.text((x, yy), c, font=f, fill=(255, 255, 255, 34)); x += dw.textlength(c, font=f) + 10
    wm = wm.rotate(28, resample=Image.BICUBIC).crop((S // 2, S // 2, S // 2 + S, S // 2 + S))
    im = Image.alpha_composite(im.convert("RGBA"), wm).convert("RGB")
    g = Image.new("L", (1, S), 0)
    for y in range(S):
        a = max(0, min(1, (y - 600) / (S - 600) * 1.7))
        if y < 140: a = max(a, (1 - y / 140) * 0.6)
        g.putpixel((0, y), int(255 * a))
    im.paste(Image.new("RGB", (S, S), BG), (0, 0), g.resize((S, S))); d = ImageDraw.Draw(im)
    def spaced(x, y, t, f, fill, s):
        for c in t: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + s
    f = F(34, 600); tw = sum(d.textlength(c, font=f) + 14 for c in "ORAVELLE") - 14
    spaced((S - tw) / 2, 44, "ORAVELLE", f, GOLD, 14)
    for size in (84, 74, 64, 56, 48):
        f = F(size, 800); lines = [""]
        for wd in p["name"].split():
            t = (lines[-1] + " " + wd).strip()
            if d.textlength(t, font=f) <= S - 130: lines[-1] = t
            else: lines.append(wd)
        if len(lines) <= 2: break
    lines = lines[:2]; lh = int(size * 1.12); y = 900 - lh * len(lines)
    spaced(62, y - 48, p["kind"][1].upper(), F(28, 600), GOLD, 7)
    for ln in lines: d.text((56, y), ln, font=f, fill="white"); y += lh
    if p["specs"]: d.text((62, 912), p["specs"][:56], font=F(30, 400), fill=CREAM)
    price = lib.rupees(p["price"]); f = F(40, 700); w = d.textlength(price, font=f)
    d.rounded_rectangle((62, 972, 62 + w + 56, 1040), radius=34, fill=GOLD); d.text((90, 982), price, font=f, fill=BG)
    x = 62 + w + 56 + 26
    d.text((x, 968), "Pan-India delivery  ·  Buy on Amazon", font=F(26, 500), fill=CREAM)
    d.text((x, 1000), f"amazon.in/dp/{p['asin']}", font=F(36, 700), fill="white")
    os.makedirs(os.path.dirname(dest), exist_ok=True); im.save(dest, quality=92)
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    done = lib.posted(os.path.join(lib.HERE, "posted.json"))
    batch = []
    for p in [p for p in order() if p["asin"] not in done][:n]:
        dest = os.path.join(lib.HERE, "snap", p["asin"] + ".jpg"); make(p, dest)
        batch.append({"asin": p["asin"], "name": p["name"], "price": p["price"], "image": lib.url(dest), "caption": lib.caption(p)})
    json.dump(batch, open(os.path.join(lib.HERE, "snap_batch.json"), "w"), indent=1, ensure_ascii=False)
    for b in batch: print(b["asin"], "|", b["name"], "|", b["price"])
