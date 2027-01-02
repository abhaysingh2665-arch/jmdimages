"""Builds INSTAGRAM/queue.json from INSTAGRAM/products.csv.
Only clean photos are used (room / main / detail). Captions say ORAVELLE only."""
import csv, glob, json, os, re
RAW = "https://raw.githubusercontent.com/abhaysingh2665-arch/jmdimages/main/"
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
TAGS = "#oravelle #homedecorindia #lighting #interiordesignindia #homelighting #luxuryhomes"
HOOKS = {"crystal chandelier": "Light that owns the room.",
         "glass pendant light": "A warm glow over the table.",
         "LED wall light": "A clean line of light for a modern wall.",
         "wall light": "Small light, big difference to the wall."}
BANNED = re.compile(r"deliton|geo\b|tlc|f ?plus|fulux|jmd", re.I)
def pick(folder, prefix, part):
    fs = sorted(glob.glob(os.path.join(ROOT, folder, f"{prefix}_{part}_*.jpg")))
    fs = [f for f in fs if "_c1" not in f] or fs
    return fs[-1] if fs else None   # highest version
old = {}
qp = os.path.join(HERE, "queue.json")
if os.path.exists(qp):
    old = {p["asin"]: p for p in json.load(open(qp))}
out = []
for r in csv.DictReader(open(os.path.join(HERE, "products.csv"))):
    imgs = [pick(r["folder"], r["prefix"], p) for p in ("2_room", "1_main", "3_detail")]
    imgs = [RAW + os.path.relpath(i, ROOT) for i in imgs if i]
    if not imgs: continue
    name = f"ORAVELLE {r['kind']}" + (f" in {r['finish']}" if r["finish"] else "")
    cap = (f"{HOOKS.get(r['kind'], 'Designed for Indian homes.')}\n\n{name}.\n"
           f"Buy on Amazon: amazon.in/dp/{r['asin']}\n(tap the link in our bio to shop)\n\n{TAGS}")
    assert not BANNED.search(cap), cap
    prev = old.get(r["asin"], {})
    out.append({"asin": r["asin"], "images": imgs, "caption": cap,
                "posted": prev.get("posted", False), "posted_at": prev.get("posted_at"), "media_id": prev.get("media_id")})
json.dump(out, open(qp, "w"), indent=1, ensure_ascii=False)
print(len(out), "posts in queue;", sum(1 for p in out if not p["posted"]), "not yet posted")
