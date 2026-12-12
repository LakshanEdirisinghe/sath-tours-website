#!/usr/bin/env python3
"""Download the site's photos from Unsplash using the official (free) Unsplash API.

1. Get a free Access Key: https://unsplash.com/developers -> Register as a developer ->
   New Application -> accept the terms -> copy the "Access Key".
2. Run:  python tools/download_images.py
   (it asks for the key; or set it first:  set UNSPLASH_KEY=your_key   on Windows)
3. Generate responsive WebP files:  python tools/optimize_images.py
4. Rebuild the pages:  python tools/build.py

Free demo keys allow 50 requests per hour. If the limit is reached the script stops
politely: just run it again an hour later. Files already downloaded are skipped.
This downloader uses the standard library; image optimization requires Pillow."""
import glob, json, os, re, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from data_images import IMAGES

OUT = os.path.join(ROOT, "assets", "img")
os.makedirs(OUT, exist_ok=True)

key = os.environ.get("UNSPLASH_KEY") or input("Paste your Unsplash Access Key: ").strip()
if not key:
    sys.exit("No key given.")

# only fetch photos the pages actually use
used = set()
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    used |= set(re.findall(r"assets/img/([A-Za-z0-9_-]+)\.jpg", open(f, encoding="utf-8").read()))
todo = [k for k in IMAGES if k in used]

def get(url, headers=None):
    h = {"Accept-Version": "v1", "User-Agent": "SATH-Tours-site-setup"}
    h.update(headers or {})
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60) as r:
        return r.read()

ok = skipped = 0
failed = []
for name in todo:
    pid = IMAGES[name][0]
    dest = os.path.join(OUT, name + ".jpg")
    if os.path.exists(dest) and os.path.getsize(dest) > 5000:
        skipped += 1
        continue
    try:
        meta = json.loads(get(f"https://api.unsplash.com/photos/{pid}", {"Authorization": f"Client-ID {key}"}))
        raw = meta["urls"]["raw"]
        sep = "&" if "?" in raw else "?"
        data = get(raw + sep + "w=1600&q=80&fm=jpg&fit=max")
        with open(dest, "wb") as f:
            f.write(data)
        # Unsplash API guideline: register the download
        try:
            get(meta["links"]["download_location"], {"Authorization": f"Client-ID {key}"})
        except Exception:
            pass
        ok += 1
        print("ok  ", name)
    except urllib.error.HTTPError as e:
        if e.code in (403, 429):
            print("\nRate limit reached (50/hour on a free key). Run this script again in about an hour.")
            break
        if e.code == 401:
            sys.exit("\nThe Access Key was not accepted (401). Check you copied the Access Key, not the Secret key.")
        failed.append((name, pid, f"HTTP {e.code}"))
        print("FAIL", name, pid, e.code)
    except Exception as e:
        failed.append((name, pid, str(e)))
        print("FAIL", name, pid, e)
    time.sleep(0.3)

print(f"\ndone: {ok} downloaded, {skipped} already there, {len(failed)} failed")
for n, p, why in failed:
    print(f"  {n}.jpg  <-  https://unsplash.com/photos/{p}   ({why})")
if failed:
    print("For failed ones: open the link, click Download, save as assets/img/<name>.jpg")
