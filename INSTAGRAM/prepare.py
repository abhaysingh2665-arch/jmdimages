"""Chooses the next products, draws their cover slides and writes INSTAGRAM/next.json."""
import json, os, lib
import datetime
# Stepped pace, 16 runs a day: 1 per run (16 a day) to 4 Jan, 2 per run (32) from 5 Jan, 3 per run (48) from 9 Jan 2027.
today = (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).date()
N = 1 if today < datetime.date(2027, 1, 5) else 2 if today < datetime.date(2027, 1, 9) else 3
N = int(os.environ.get("POSTS_PER_RUN") or N)
done = lib.posted(os.path.join(lib.HERE, "posted.json"))
todo = [p for p in lib.products() if p["asin"] not in done][:N]
nxt = []
for p in todo:
    cover = os.path.join(lib.HERE, "covers", p["asin"] + ".jpg"); lib.make_cover(p, cover)
    imgs = [lib.url(cover)] + [lib.url(x) for x in (p["main"], p["detail"]) if x]
    nxt.append({"asin": p["asin"], "images": imgs, "caption": lib.caption(p)})
json.dump(nxt, open(os.path.join(lib.HERE, "next.json"), "w"), indent=1, ensure_ascii=False)
print(len(nxt), "post(s) prepared;", len([p for p in lib.products() if p["asin"] not in done]), "products left in total")
