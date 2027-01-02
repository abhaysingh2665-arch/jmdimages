"""Comment-to-DM: when someone comments LINK / PRICE / BUY on one of our posts, send them a direct
message with the Amazon link for that exact product (Meta's official private-reply API).
Looks at posts from the last 7 days (Meta only allows a private reply within 7 days of the comment).
Sends only when IG_DM_LIVE=1; otherwise it just lists what it would send."""
import csv, datetime, json, os, re, sys, urllib.parse, urllib.request, urllib.error
import lib
HOST = os.environ.get("IG_API_HOST") or "https://graph.facebook.com"
UID = os.environ.get("IG_USER_ID", ""); TOK = os.environ.get("IG_ACCESS_TOKEN", "")
LIVE = os.environ.get("IG_DM_LIVE", "") == "1"
STORE = "https://www.amazon.in/stores/page/499D836B-9EDF-4562-89C1-45AFAD07AA25"
WORDS = re.compile(r"\b(link|price|buy|cost|rate|details|pp)\b", re.I)
PP = os.path.join(lib.HERE, "posted.json"); RP = os.path.join(lib.HERE, "replied.json")
def api(path, post=None, **q):
    q["access_token"] = TOK
    if post is None:
        req = urllib.request.Request(f"{HOST}/{path}?" + urllib.parse.urlencode(q))
    else:
        req = urllib.request.Request(f"{HOST}/{path}?" + urllib.parse.urlencode(q), data=json.dumps(post).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return {"error": f"{e.code}: {e.read().decode()[:300]}"}
    except Exception as e:
        return {"error": type(e).__name__}
if not (UID and TOK): print("Secrets missing - nothing done."); sys.exit(0)
posted = lib.posted(PP); replied = lib.posted(RP)
info = {}
for r in csv.DictReader(open(os.path.join(lib.HERE, "products.csv"), encoding="utf-8")):
    if r["asin"] in posted: info[r["asin"]] = (lib.parse(r["title"])[0], lib.rupees(r["price"]))
cut = (datetime.datetime.utcnow() - datetime.timedelta(days=7)).isoformat()
seen = sent = 0
for asin, post in posted.items():
    if post.get("at", "") < cut or not post.get("media_id"): continue
    res = api(f"{post['media_id']}/comments", fields="id,text,timestamp", limit="100")
    if "error" in res: print("Could not read comments on", asin, "-", res["error"]); continue
    for c in res.get("data", []):
        seen += 1
        if c["id"] in replied or not WORDS.search(c.get("text", "")): continue
        name, price = info.get(asin, ("this light", ""))
        text = (f"Thanks for your interest in ORAVELLE! Here is the Amazon link for the {name}" + (f" ({price})" if price else "") +
                f": https://www.amazon.in/dp/{asin}\n\nPan-India delivery and easy returns through Amazon.\nSee all our lights: {STORE}")
        assert not lib.BANNED.search(text)
        if not LIVE: print("WOULD SEND for", asin, "->", text.replace("\n", " | ")); continue
        r = api(f"{UID}/messages", post={"recipient": {"comment_id": c["id"]}, "message": {"text": text}})
        if "error" in r: print("DM failed for a comment on", asin, "-", r["error"]); continue
        api(f"{c['id']}/replies", post={}, message="Sent you the Amazon link by DM. Please check your message requests.")
        replied[c["id"]] = {"asin": asin, "at": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"}
        json.dump(replied, open(RP, "w"), indent=1); sent += 1
print(f"Comments read: {seen}; links sent: {sent}; mode: {'LIVE' if LIVE else 'preview only'}")
