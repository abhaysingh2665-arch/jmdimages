"""Chooses the next products, draws their cover slides and writes INSTAGRAM/next.json."""
import json, os, lib
N = int(os.environ.get("POSTS_PER_RUN") or 2)
done = lib.posted(os.path.join(lib.HERE, "posted.json"))
todo = [p for p in lib.products() if p["asin"] not in done][:N]
nxt = []
for p in todo:
    cover = os.path.join(lib.HERE, "covers", p["asin"] + ".jpg"); lib.make_cover(p, cover)
    imgs = [lib.url(cover)] + [lib.url(x) for x in (p["main"], p["detail"]) if x]
    nxt.append({"asin": p["asin"], "images": imgs, "caption": lib.caption(p)})
json.dump(nxt, open(os.path.join(lib.HERE, "next.json"), "w"), indent=1, ensure_ascii=False)
print(len(nxt), "post(s) prepared;", len([p for p in lib.products() if p["asin"] not in done]), "products left in total")
