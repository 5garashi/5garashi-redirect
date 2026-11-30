# ファイル名 / File: check_redirect.py
# 概要 / Description: 転送用のページ（手元のファイルと公開中のページ）が www.5garashi.com へ移すかを確かめる
# 作成者 / Author: 5garashi.com設計事務所 / 5garashi.com Design Office
# 作成日 / Created: 2026-11-30
# ライセンス / License: MIT
# SPDX-License-Identifier: MIT
"""Check the 5garashi.com redirect.

Usage:
  python -I tools/check_redirect.py          # local files only
  python -I tools/check_redirect.py --live   # local files and the published site
Exit code 0 when every check passes, 1 otherwise.
"""
import pathlib
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET = "https://www.5garashi.com"
SCRIPT = 'location.replace("https://www.5garashi.com" + location.pathname + location.search + location.hash)'
DOMAIN = "5garashi.com"
UA = "Mozilla/5.0 (redirect check)"


class Collect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def check_page(name, text, fails):
    p = Collect()
    p.feed(text)
    metas = [a for t, a in p.tags if t == "meta"]
    refresh = [a.get("content", "") for a in metas if a.get("http-equiv", "").lower() == "refresh"]
    if not refresh or TARGET + "/" not in refresh[0]:
        fails.append(f"{name}: meta refresh to {TARGET}/ is missing")
    if SCRIPT not in text:
        fails.append(f"{name}: location.replace keeping the path is missing")
    if not any(t == "html" and a.get("lang") == "ja" for t, a in p.tags):
        fails.append(f'{name}: <html lang="ja"> is missing')
    links = [a.get("href") for t, a in p.tags if t == "a"]
    if TARGET + "/" not in links:
        fails.append(f"{name}: visible link to {TARGET}/ is missing")


def fetch(url):
    """Return (status, final_url, body) without following redirects for http."""
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    opener = urllib.request.build_opener(NoRedirect)
    last = "error"
    for _ in range(2):
        try:
            r = opener.open(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30)
            return r.status, r.headers.get("Location"), r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, e.headers.get("Location"), e.read().decode("utf-8", "replace")
        except Exception as e:
            last = f"error: {type(e).__name__}"
    return last, None, ""


def main():
    fails = []
    out = sys.stdout.buffer

    def say(s):
        out.write((s + "\n").encode("utf-8"))

    for name in ("index.html", "404.html"):
        check_page(name, (ROOT / name).read_text(encoding="utf-8"), fails)
    if (ROOT / "CNAME").read_text(encoding="utf-8").strip() != DOMAIN:
        fails.append(f"CNAME: must be {DOMAIN}")
    if not (ROOT / ".nojekyll").exists():
        fails.append(".nojekyll: missing")
    say(f"[local] {'OK' if not fails else 'NG'}")

    if "--live" in sys.argv:
        for url, want in ((f"https://{DOMAIN}/", 200), (f"https://{DOMAIN}/home", 404)):
            status, _, body = fetch(url)
            say(f"[live]  {status} {url}")
            if status != want:
                fails.append(f"{url}: status {status}, expected {want}")
            elif SCRIPT not in body:
                fails.append(f"{url}: redirect script not served")
        status, loc, _ = fetch(f"http://{DOMAIN}/")
        say(f"[live]  {status} http://{DOMAIN}/ -> {loc}")
        if status not in (301, 308) or not (loc or "").startswith(f"https://{DOMAIN}/"):
            fails.append(f"http://{DOMAIN}/: expected a redirect to https (Enforce HTTPS)")

    say("")
    if fails:
        say(f"NG: {len(fails)} problem(s)")
        for f in fails:
            say(f"  - {f}")
        return 1
    say("OK: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
