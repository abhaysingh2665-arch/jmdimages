"""Shared logic: product list, ORAVELLE-only naming, captions and cover images."""
import csv, glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
RAW = "https://raw.githubusercontent.com/abhaysingh2665-arch/jmdimages/main/"
BANNED = re.compile(r"\b(deliton|geo|tlc|f ?plus|fulux|jmd)\b", re.I)
SOURCES = {"deliton", "geo", "tlc"}
EXCLUDE = {"B0HWXRYYF8": "held back: uses the Hello Kitty character (trademark risk)"}
KINDS = [("mirror light", "Mirror light", "bathroom and vanity", ["mirrorlight", "bathroomdecor"]),
         ("chandelier", "Chandelier", "living room and hall", ["chandelier", "jhumar"]),
         ("floor lamp", "Floor lamp", "living room and reading corner", ["floorlamp", "livingroomdecor"]),
         ("table lamp", "Table lamp", "bedside and study", ["tablelamp", "bedroomdecor"]),
         ("ceiling light", "Ceiling light", "living room and bedroom", ["ceilinglight", "livingroomdecor"]),
         ("pendant light", "Pendant light", "dining table and living room", ["pendantlight", "hanginglights"]),
         ("hanging light", "Hanging light", "dining table and living room", ["hanginglights", "pendantlight"]),
         ("wall light", "Wall light", "living room and bedroom", ["walllight", "walldecor"])]
SEARCH = {"mirror light": "bathroom mirror light, LED vanity light, wash basin light",
          "chandelier": "jhumar for living room, chandelier for hall, modern chandelier for home",
          "floor lamp": "floor lamp for living room, corner lamp, standing lamp for home",
          "table lamp": "bedside lamp, table lamp for bedroom, study lamp",
          "ceiling light": "ceiling lights for living room, false ceiling light, bedroom ceiling light",
          "pendant light": "hanging lights for dining table, pendant lights for living room, hanging lamp",
          "hanging light": "hanging lights for living room, dining table hanging light, hanging lamp",
          "wall light": "wall lights for living room, wall lamp for bedroom, fancy wall light",
          "light": "fancy lights for home, decorative lights for living room"}
def parse(title):
    """'ORAVELLE Deliton DL349W White and Milky Wall Light, 1 x G4 Holder, 27 cm – tail' -> name, specs, kind"""
    toks = title.split()
    if toks and toks[0].upper() == "ORAVELLE": toks = toks[1:]
    if toks and re.match(r"(tlc|geo|deliton)-", toks[0], re.I): toks = toks[1:]      # 'TLC-2016/1 Pink ...'
    elif toks and toks[0].lower() in SOURCES:
        toks = toks[1:]
        while toks and (re.search(r"\d", toks[0]) or toks[0] in "-–" or toks[0].endswith("-") or re.fullmatch(r"[A-Z-]{1,8}", toks[0]) and ("-" in toks[0] or len(toks[0]) <= 3)): toks = toks[1:]
    head = re.split(r"\s[–-]\s", " ".join(toks), 1)[0]
    name, _, specs = head.partition(",")
    name = re.split(r"\s+for\s+", name.strip(), 1, flags=re.I)[0].strip(); specs = specs.strip(" ,")
    if len(specs) > 70 or "(" in specs: specs = ""          # hero titles: keep the caption clean
    low = title.lower()
    kind = next((k for k in KINDS if k[0] in low), ("light", "Designer light", "your home", ["homelighting", "homedecor"]))
    return name, specs, kind
def rupees(p):
    try: n = int(round(float(p)))
    except Exception: return ""
    s = str(n)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]; head = re.sub(r"(\d)(?=(\d\d)+$)", r"\1,", head); s = head + "," + tail
    return "₹" + s
def pick(folder, part):
    fs = sorted(f for f in glob.glob(os.path.join(ROOT, folder, f"*_{part}_*.jpg")) if "_c1" not in f) \
         or sorted(glob.glob(os.path.join(ROOT, folder, f"*_{part}_*.jpg")))
    return fs[-1] if fs else None
def held(r):
    """Ranges whose photos are blown-up catalogue cut-outs (soft, with stray lines): not good enough to post."""
    f = r["folder"]
    if f.startswith("GEO"): return "held back: photo quality (catalogue cut-out)"
    if f.startswith("DELITON") and not [x for x in glob.glob(os.path.join(ROOT, f, "*_1_main_v*.jpg")) if "_c1" not in x]: return "held back: no finished photo yet"
    return ""
def products():
    out = []
    for r in csv.DictReader(open(os.path.join(HERE, "products.csv"), encoding="utf-8")):
        if r["qty"] in ("", "0"): continue
        if r["asin"] in EXCLUDE: continue
        if held(r): continue
        name, specs, kind = parse(r["title"])
        if not name or BANNED.search(name + " " + specs): continue
        room = pick(r["folder"], "2_room") or pick(r["folder"], "5_lifestyle")
        main = pick(r["folder"], "1_main"); detail = pick(r["folder"], "3_detail")
        if not (room or main): continue
        r.update(name=name, specs=specs, kind=kind, room=room, main=main, detail=detail)
        out.append(r)
    # hero ranges first, then rotate through the kinds so the feed stays mixed
    rank = lambda p: 0 if p["folder"].startswith("JMD-TLC") else 1 if p["folder"].startswith("BLACKBAMBA") else 2
    hero = sorted([p for p in out if p["folder"].startswith(("BLACKBAMBA", "JMD-TLC", "ORV-"))], key=rank)
    rest = [p for p in out if p not in hero]
    def band(p):
        try: v = float(p["price"])
        except Exception: v = 1e9
        return 0 if v <= 3000 else 1 if v <= 6000 else 2 if v <= 10000 else 3
    mixed = []
    for b in range(4):                      # mass-market first, premium last
        groups = {}
        for p in rest:
            if band(p) == b: groups.setdefault(p["kind"][0], []).append(p)
        while any(groups.values()):
            for k in list(groups):
                if groups[k]: mixed.append(groups[k].pop(0))
    return hero + mixed
def caption(p):
    kind = p["kind"]; price = rupees(p["price"])
    ROOM = {"mirror light": ["bathroomdesign", "vanitylights", "modernbathroom"], "chandelier": ["livingroomdecor", "luxurylighting", "diningroomdecor"],
            "floor lamp": ["cozycorner", "luxurylighting", "readingnook"], "table lamp": ["bedsidelamp", "studytable", "luxurylighting"],
            "ceiling light": ["falseceiling", "bedroomdecor", "luxurylighting"], "pendant light": ["diningroomdecor", "livingroomdecor", "luxurylighting"],
            "hanging light": ["diningroomdecor", "livingroomdecor", "luxurylighting"], "wall light": ["livingroomdecor", "bedroomdecor", "luxurylighting"]}
    pool = [t for t in ROOM.get(kind[0], ["livingroomdecor", "luxurylighting", "homelighting"]) if t not in kind[3]]
    extra = pool[sum(map(ord, p["asin"])) % len(pool)]          # rotates by product, stays the same for a given product
    tags = " ".join("#" + t for t in (kind[3] + [extra, "homedecorindia", "oravelle"]))
    lines = [f"{p['name']} for {kind[2]}, by ORAVELLE." + (f" {price} with pan-India delivery." if price else " Pan-India delivery."),
             "", (p["specs"] + ". " if p["specs"] else "") + "Ships anywhere in India through Amazon, with easy returns.",
             "", f"Buy on Amazon: amazon.in/dp/{p['asin']}",
             "", "Looking for " + SEARCH.get(kind[0], SEARCH["light"]) + "? Save this for your home makeover and share it with whoever is doing up their house.",
             "", tags]
    cap = "\n".join(lines)
    assert not BANNED.search(cap), cap
    return cap
def url(path): return RAW + os.path.relpath(path, ROOT).replace(os.sep, "/")
def make_cover(p, dest):
    from PIL import Image, ImageDraw, ImageFont
    FONT = os.path.join(HERE, "fonts", "Montserrat.ttf")
    def F(s, w):
        f = ImageFont.truetype(FONT, s)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        return f
    GOLD = (212, 178, 110); BG = (16, 13, 10); CREAM = (232, 224, 210); W, H = 1080, 1350
    src = Image.open(p["room"] or p["main"]).convert("RGB"); sw, sh = src.size
    cw = min(sw, int(sh * W / H)); x0 = (sw - cw) // 2
    im = src.crop((x0, 0, x0 + cw, sh)).resize((W, H), Image.LANCZOS)
    g = Image.new("L", (1, H), 0)
    for y in range(H):
        a = max(0, min(1, (y - 700) / (H - 700) * 1.45)); 
        if y < 170: a = max(a, (1 - y / 170) * 0.6)
        g.putpixel((0, y), int(255 * a))
    im.paste(Image.new("RGB", (W, H), BG), (0, 0), g.resize((W, H)))
    d = ImageDraw.Draw(im)
    def spaced(x, y, t, f, fill, s):
        for c in t: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + s
    def width(t, f, s): return sum(d.textlength(c, font=f) + s for c in t) - s
    f = F(30, 500); spaced((W - width("ORAVELLE", f, 14)) / 2, 54, "ORAVELLE", f, GOLD, 14)
    # product name, fitted to two lines
    for size in (92, 82, 72, 64, 56, 48):
        f = F(size, 800); words = p["name"].split(); lines = [""]
        for w in words:
            t = (lines[-1] + " " + w).strip()
            if d.textlength(t, font=f) <= W - 140: lines[-1] = t
            else: lines.append(w)
        if len(lines) <= 2: break
    lines = lines[:2]; lh = int(size * 1.12); y = 1150 - lh * len(lines)
    spaced(70, y - 52, p["kind"][1].upper(), F(28, 600), GOLD, 7)
    for ln in lines: d.text((64, y), ln, font=f, fill="white"); y += lh
    if p["specs"]: d.text((70, 1166), p["specs"][:58], font=F(30, 400), fill=CREAM)
    price = rupees(p["price"]); x = 70
    if price:
        f = F(36, 700); w = d.textlength(price, font=f)
        d.rounded_rectangle((70, 1234, 70 + w + 52, 1296), radius=31, fill=GOLD); d.text((96, 1243), price, font=f, fill=BG); x = 70 + w + 52 + 26
    d.text((x, 1232), "Pan-India delivery  ·  Buy on Amazon", font=F(24, 500), fill=CREAM)
    d.text((x, 1262), f"amazon.in/dp/{p['asin']}", font=F(32, 700), fill="white")
    os.makedirs(os.path.dirname(dest), exist_ok=True); im.save(dest, quality=92)
def posted(path):
    return json.load(open(path)) if os.path.exists(path) else {}
