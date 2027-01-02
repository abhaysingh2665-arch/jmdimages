"""Writes INSTAGRAM/tracker.csv and INSTAGRAM/TRACKER.md: every product in the inventory list with
its Instagram status (posted / waiting / cannot post + reason), so nothing is missed."""
import csv, collections, os, lib
done = lib.posted(os.path.join(lib.HERE, "posted.json"))
queue = {p["asin"]: i + 1 for i, p in enumerate(p for p in lib.products() if p["asin"] not in done)}
rows = []; count = collections.Counter()
for r in csv.DictReader(open(os.path.join(lib.HERE, "products.csv"), encoding="utf-8")):
    rng = "Black Mamba" if r["folder"].startswith("BLACKBAMBA") else r["folder"].split("-")[1] if r["folder"].startswith("JMD-") else {"ORV": "ORAVELLE heroes", "GEO": "Geo", "DELITON": "Deliton"}.get(r["folder"].split("-")[0].split("/")[0].upper(), r["folder"].split("-")[0])
    a = r["asin"]
    if a in lib.EXCLUDE: st, note = "Cannot post", lib.EXCLUDE[a]
    elif a not in done and lib.held(r): st, note = "Held back", lib.held(r)
    elif a in done: st, note = "Posted", done[a].get("at", "")
    elif a in queue: st, note = "Waiting", f"queue position {queue[a]}"
    else:
        st = "Cannot post"
        note = "stock is 0" if r["qty"] in ("", "0") else "no usable image in the repo" if not (lib.pick(r["folder"], "1_main") or lib.pick(r["folder"], "2_room")) else "name could not be cleaned"
    count[(rng, st)] += 1
    rows.append([a, rng, lib.parse(r["title"])[0], r["price"], r["qty"], st, note, f"https://www.amazon.in/dp/{a}"])
order = {"Cannot post": 0, "Held back": 1, "Waiting": 2, "Posted": 3}
rows.sort(key=lambda x: (order[x[5]], x[1], x[6]))
with open(os.path.join(lib.HERE, "tracker.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["ASIN", "Range", "Product", "Price", "Stock", "Instagram status", "Note", "Amazon link"]); w.writerows(rows)
ranges = sorted({k[0] for k in count}); tot = collections.Counter()
md = ["# Instagram posting tracker", "", "| Range | Posted | Waiting | Held back | Cannot post | Total |", "|---|---|---|---|---|---|"]
for g in ranges:
    p, q, h, c = count[(g, "Posted")], count[(g, "Waiting")], count[(g, "Held back")], count[(g, "Cannot post")]
    tot.update(p=p, q=q, h=h, c=c); md.append(f"| {g} | {p} | {q} | {h} | {c} | {p+q+h+c} |")
md.append(f"| **All** | **{tot['p']}** | **{tot['q']}** | **{tot['h']}** | **{tot['c']}** | **{sum(tot.values())}** |")
bad = [r for r in rows if r[5] == "Cannot post"]
if bad: md += ["", "## Cannot post (needs fixing)"] + [f"- {r[0]} {r[2] or '(no name)'}: {r[6]}" for r in bad]
md += ["", "Full list: tracker.csv in this folder."]
open(os.path.join(lib.HERE, "TRACKER.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print("\n".join(md[:12]))
