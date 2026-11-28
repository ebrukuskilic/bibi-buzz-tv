"""Uploads the day's videos to YouTube with the YouTube Data API (no browser, no computer needed): every video of every date on the
"media" branch (index.json) that is not on the channel yet, oldest date first.  Public, made for kids, Education, the designed
thumbnail for long videos, and the playlist that fits its title.

Secrets (repository settings): YT_CLIENT_ID, YT_CLIENT_SECRET (the OAuth client of the Google Cloud project) and YT_REFRESH_TOKEN (the
channel owner's one-time permission).  Run by .github/workflows/upload.yml.

  python tools/yt_upload.py [--dry] [--only d010-C1,d010-T1] [--dates 2026-11-29]
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = "ebrukuskilic/bibi-buzz-tv"
RAW = "https://raw.githubusercontent.com/%s/media/" % REPO
API = "https://www.googleapis.com/youtube/v3/"

# the channel owner does not want pigs in any video (25 Nov 2026): these are never uploaded
BAN = re.compile(r"pig|domuz|^(The Three Little Pigs|Üç Küçük Domuz|The Tortoise and the Hare|Tavşan ile Kaplumbağa|The Gingerbread Man|"
                 r"Zencefilli Kurabiye Adam|Old MacDonald Had a Farm|Dedenin Çiftliği|Learn Colors for Kids \| Purple, Pink|"
                 r"Learn Farm Animals for Kids \| Cow, Pig|The Enormous Turnip|Dev Şalgam|Stone Soup|Taş Çorbası|The Princess and the Pea|"
                 r"Bezelye Prenses|The Little Red Hen|Küçük Kırmızı Tavuk)", re.I)


def lesson(t):
    return not re.search(r"Compilation|Minutes of Learning|Fairy Tale|Masal|Kids Song|Nursery Rhyme|Şarkı|#Shorts", t)


# playlist (the start of its title) -> which video titles go in it (the first rule that fits wins; the same rules as tools/studio_playlists.js)
RULES = [
    ("Kids Shorts", lambda t: "#Shorts" in t),
    ("Long Videos for Kids", lambda t: re.search(r"Compilation|Minutes of Learning", t)),
    ("Fairy Tales & Bedtime Stories", lambda t: re.search(r"Fairy Tale Story|Bedtime Story", t)),
    ("Türkçe Masallar", lambda t: "Türkçe Masal" in t),
    ("Çocuk Şarkıları", lambda t: "Çocuk Şarkısı" in t),
    ("Kids Songs & Nursery Rhymes", lambda t: re.search(r"Kids Song|Nursery Rhyme", t)),
    ("ABC Alphabet", lambda t: lesson(t) and re.search(r"ABC|Alphabet", t)),
    ("Numbers, Colors & Shapes", lambda t: lesson(t) and re.search(r"Count|Number|Color|Shape", t)),
    ("First Words for Kids", lambda t: lesson(t) and re.search(r"Fruit|Vegetable|Food|Clothes|Toys|At Home|School", t)),
    ("Animals & Nature", lambda t: lesson(t) and re.search(r"Animal|Bird|Bug|Insect|Nature|Weather|Space", t)),
    ("English Speaking for Kids", lambda t: lesson(t) and re.search(r"Speaking|Say It|Say Hello|Manners|Feelings", t)),
    ("Learn English for Kids", lambda t: lesson(t)),
]


class QuotaError(Exception):
    pass


def http(method, url, data=None, headers=None, tries=4):
    for i in range(tries):
        req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            if re.search(r"quotaExceeded|uploadLimitExceeded|rateLimitExceeded|dailyLimitExceeded", body):
                raise QuotaError(body[:400])
            if e.code >= 500 and i < tries - 1:
                time.sleep(5 * (i + 1))
                continue
            raise RuntimeError("%s %s -> HTTP %d %s" % (method, url.split("?")[0], e.code, body[:600]))
        except (urllib.error.URLError, TimeoutError) as e:
            if i < tries - 1:
                time.sleep(5 * (i + 1))
                continue
            raise


class YT:
    def __init__(self):
        body = urllib.parse.urlencode(dict(client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                                           refresh_token=os.environ["YT_REFRESH_TOKEN"], grant_type="refresh_token")).encode()
        _, _, b = http("POST", "https://oauth2.googleapis.com/token", body, {"Content-Type": "application/x-www-form-urlencoded"})
        self.tok = json.loads(b)["access_token"]

    def h(self, extra=None):
        d = {"Authorization": "Bearer " + self.tok}
        d.update(extra or {})
        return d

    def get(self, path, **q):
        _, _, b = http("GET", API + path + "?" + urllib.parse.urlencode(q), headers=self.h())
        return json.loads(b)

    def post(self, path, body, **q):
        _, _, b = http("POST", API + path + "?" + urllib.parse.urlencode(q), json.dumps(body).encode(), self.h({"Content-Type": "application/json"}))
        return json.loads(b)

    def pages(self, path, n=10, **q):
        tok = None
        for _ in range(n):
            if tok:
                q["pageToken"] = tok
            r = self.get(path, maxResults=50, **q)
            yield from r.get("items", [])
            tok = r.get("nextPageToken")
            if not tok:
                break

    def channel_titles(self):
        ch = self.get("channels", part="contentDetails", mine="true")["items"][0]
        up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
        return {it["snippet"]["title"] for it in self.pages("playlistItems", 20, part="snippet", playlistId=up)}

    def playlists(self):
        return [(p["snippet"]["title"], p["id"]) for p in self.pages("playlists", 5, part="snippet", mine="true")]

    def upload(self, v, data):
        lang = "tr" if v.get("lang") == "tr" else "en"
        tags, n = [], 0
        for t in v.get("tags", []):
            t = t.replace("<", "").replace(">", "").replace('"', "")
            if t and n + len(t) + 3 <= 480:
                tags.append(t)
                n += len(t) + 3
        meta = dict(snippet=dict(title=v["title"][:100], description=v.get("description", "")[:4900], tags=tags, categoryId="27",
                                 defaultLanguage=lang, defaultAudioLanguage=lang),
                    status=dict(privacyStatus="public", selfDeclaredMadeForKids=True, embeddable=True, license="youtube",
                                containsSyntheticMedia=False))
        _, hd, _ = http("POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status&notifySubscribers=true",
                        json.dumps(meta).encode(), self.h({"Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4",
                                                           "X-Upload-Content-Length": str(len(data))}))
        loc = hd.get("Location") or hd.get("location")
        _, _, b = http("PUT", loc, data, self.h({"Content-Type": "video/mp4"}))
        return json.loads(b)["id"]

    def thumb(self, vid, jpg):
        http("POST", "https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=" + vid, jpg, self.h({"Content-Type": "image/jpeg"}))

    def add(self, pl, vid):
        self.post("playlistItems", dict(snippet=dict(playlistId=pl, resourceId=dict(kind="youtube#video", videoId=vid))), part="snippet")


def fetch(path):
    _, _, b = http("GET", RAW + path + "?t=%d" % time.time())
    return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true", help="only say what would be uploaded")
    ap.add_argument("--only", default="", help="video ids, comma separated")
    ap.add_argument("--dates", default="", help="dates, comma separated (default: every date in index.json)")
    a = ap.parse_args()
    only = {x.strip() for x in a.only.split(",") if x.strip()}
    dates = [d for d in a.dates.split(",") if d] or sorted(json.loads(fetch("index.json"))["dates"])
    yt = YT()
    have = yt.channel_titles()
    pls = yt.playlists()
    print("on the channel: %d videos; playlists: %d; dates: %s" % (len(have), len(pls), ", ".join(dates)))
    rep = dict(published=[], skipped_pig=[], failed=[], thumbs={}, playlists={}, stopped="")
    for d in dates:
        try:
            man = json.loads(fetch(d + "/manifest.json"))
        except Exception as e:
            print("no manifest for", d, e)
            continue
        for v in man.get("videos", []):
            if only and v["id"] not in only:
                continue
            if v["title"] in have:
                continue
            if BAN.search(v.get("title", "")) or BAN.search(v.get("description", "")):
                rep["skipped_pig"].append(v["title"])
                continue
            print("->", d, v["id"], v["title"])
            if a.dry:
                continue
            try:
                parts = v.get("parts") or [v["file"]]
                data = b"".join(fetch(d + "/" + p) for p in parts)
                vid = yt.upload(v, data)
            except QuotaError as e:
                rep["stopped"] = "YouTube quota / upload limit: " + str(e)[:200]
                break
            except Exception as e:
                rep["failed"].append("%s: %s" % (v["id"], e))
                print("   FAILED", e)
                continue
            have.add(v["title"])
            short = v.get("type") == "short"
            url = ("https://youtube.com/shorts/" if short else "https://youtu.be/") + vid
            rep["published"].append(dict(id=v["id"], title=v["title"], url=url))
            print("   published", url)
            if not short:
                try:
                    yt.thumb(vid, fetch(d + "/" + v["id"] + ".jpg"))
                    rep["thumbs"][v["id"]] = "set"
                except Exception as e:
                    rep["thumbs"][v["id"]] = "failed: " + str(e)[:160]
            name = next((n for n, f in RULES if f(v["title"])), None)
            pl = next((i for t, i in pls if name and t.startswith(name)), None)
            if pl:
                try:
                    yt.add(pl, vid)
                    rep["playlists"][v["id"]] = name
                except Exception as e:
                    rep["playlists"][v["id"]] = "failed: " + str(e)[:160]
        if rep["stopped"]:
            break
    out = json.dumps(rep, ensure_ascii=False, indent=1)
    print(out)
    s = os.environ.get("GITHUB_STEP_SUMMARY")
    if s:
        with open(s, "a") as f:
            f.write("## YouTube upload\n\n")
            for p in rep["published"]:
                f.write("- [%s](%s)\n" % (p["title"], p["url"]))
            if not rep["published"]:
                f.write("Nothing new to upload.\n")
            f.write("\n```json\n" + out + "\n```\n")
    return 1 if rep["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
