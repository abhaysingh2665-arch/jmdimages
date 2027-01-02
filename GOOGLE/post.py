"""Posts the next ORAVELLE product from INSTAGRAM/queue.json as an update on the
Google Business Profile, with a Shop button linking to Amazon.
Secrets: GBP_CLIENT_ID, GBP_CLIENT_SECRET, GBP_REFRESH_TOKEN, GBP_ACCOUNT_ID, GBP_LOCATION_ID.
DRY_RUN=1 prints what would be posted and changes nothing."""
import datetime, json, os, sys, urllib.parse, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SP = os.path.join(HERE, "posted.json")
E = os.environ.get; DRY = E("DRY_RUN", "") == "1"; N = int(E("POSTS_PER_RUN", "1"))
need = ["GBP_CLIENT_ID", "GBP_CLIENT_SECRET", "GBP_REFRESH_TOKEN", "GBP_ACCOUNT_ID", "GBP_LOCATION_ID"]
def http(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method="POST")
    try: return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e: sys.exit(f"Google API error {e.code}: {e.read().decode()[:500]}")
sys.path.insert(0, os.path.join(ROOT, "INSTAGRAM")); import lib
queue = [{"asin": p["asin"], "caption": lib.caption(p), "images": [lib.url(p["room"] or p["main"])]} for p in lib.products()]
posted = json.load(open(SP)) if os.path.exists(SP) else {}
todo = [p for p in queue if p["asin"] not in posted][:N]
if not todo: print("Nothing left to post."); sys.exit(0)
if not DRY and not all(E(k) for k in need):
    print("Not set up yet: add the GBP_* secrets. Nothing posted."); sys.exit(0)
tok = None
for p in todo:
    text = p["caption"].split("#")[0]                       # hashtags do nothing on Google
    text = "\n".join(l for l in text.splitlines() if "amazon.in" not in l and "link in bio" not in l and "Save this" not in l).strip()
    body = {"languageCode": "en-IN", "topicType": "STANDARD", "summary": text + "\n\nTap Shop to buy on Amazon.",
            "callToAction": {"actionType": "SHOP", "url": f"https://www.amazon.in/dp/{p['asin']}"},
            "media": [{"mediaFormat": "PHOTO", "sourceUrl": p["images"][0]}]}
    print("Posting", p["asin"])
    if DRY: print(json.dumps(body, indent=1, ensure_ascii=False)); continue
    if not tok:
        tok = http("https://oauth2.googleapis.com/token", urllib.parse.urlencode({
            "client_id": E("GBP_CLIENT_ID"), "client_secret": E("GBP_CLIENT_SECRET"),
            "refresh_token": E("GBP_REFRESH_TOKEN"), "grant_type": "refresh_token"}).encode())["access_token"]
    r = http(f"https://mybusiness.googleapis.com/v4/accounts/{E('GBP_ACCOUNT_ID')}/locations/{E('GBP_LOCATION_ID')}/localPosts",
             json.dumps(body).encode(), {"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    posted[p["asin"]] = {"at": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", "name": r.get("name")}
    json.dump(posted, open(SP, "w"), indent=1)
    print("Published", r.get("name"))
