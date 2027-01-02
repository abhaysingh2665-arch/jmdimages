"""Posts the items in INSTAGRAM/next.json (made by prepare.py) to Instagram using Meta's official
Content Publishing API. Needs two secrets: IG_USER_ID and IG_ACCESS_TOKEN.
DRY_RUN=1 prints what would be posted and changes nothing."""
import datetime, json, os, sys, time, urllib.parse, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); QP = os.path.join(HERE, "next.json"); PP = os.path.join(HERE, "posted.json")
HOST = os.environ.get("IG_API_HOST") or "https://graph.facebook.com"
UID = os.environ.get("IG_USER_ID", ""); TOK = os.environ.get("IG_ACCESS_TOKEN", "")
DRY = os.environ.get("DRY_RUN", "") == "1"
def call(path, **params):
    params["access_token"] = TOK
    req = urllib.request.Request(f"{HOST}/{path}", data=urllib.parse.urlencode(params).encode(), method="POST")
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        sys.exit(f"Instagram API error {e.code}: {e.read().decode()[:500]}")
def wait_ready(cid):
    for _ in range(20):
        u = f"{HOST}/{cid}?fields=status_code&access_token={urllib.parse.quote(TOK)}"
        if json.load(urllib.request.urlopen(u, timeout=60)).get("status_code") in ("FINISHED", None): return
        time.sleep(5)
todo = json.load(open(QP)); done = json.load(open(PP)) if os.path.exists(PP) else {}
todo = [p for p in todo if p["asin"] not in done]
if not todo: print("Queue is empty - nothing to post."); sys.exit(0)
if not DRY and not (UID and TOK): print("Not set up yet: add the IG_USER_ID and IG_ACCESS_TOKEN secrets. Nothing posted."); sys.exit(0)
def room_left():
    """Posts still allowed in Meta's rolling 24 hours for this account (None if it cannot be read)."""
    try:
        u = f"{HOST}/{UID}/content_publishing_limit?fields=quota_usage,config&access_token={urllib.parse.quote(TOK)}"
        d = json.load(urllib.request.urlopen(u, timeout=60))["data"][0]
        return int(d["config"]["quota_total"]) - int(d["quota_usage"])
    except Exception as e:
        print("Could not read the publishing limit:", type(e).__name__); return None
for p in todo:
    if not DRY:
        left = room_left()
        if left is not None:
            print("Posts still allowed in this 24 hours:", left)
            if left <= 3: print("Close to Meta's daily cap - stopping here; the rest go out in later runs."); break
        time.sleep(int(os.environ.get("POST_GAP") or 20))
    print("Posting", p["asin"], len(p["images"]), "image(s)")
    if DRY: print(p["caption"], "\n", *p["images"], sep="\n"); continue
    if len(p["images"]) == 1:
        cid = call(f"{UID}/media", image_url=p["images"][0], caption=p["caption"])["id"]
    else:
        kids = [call(f"{UID}/media", image_url=u, is_carousel_item="true")["id"] for u in p["images"]]
        for k in kids: wait_ready(k)
        cid = call(f"{UID}/media", media_type="CAROUSEL", children=",".join(kids), caption=p["caption"])["id"]
    wait_ready(cid)
    mid = call(f"{UID}/media_publish", creation_id=cid)["id"]
    done[p["asin"]] = {"at": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", "media_id": mid}
    json.dump(done, open(PP, "w"), indent=1)
    print("Published", mid)
