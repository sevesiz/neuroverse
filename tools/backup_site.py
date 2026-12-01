"""neuroverse.fyi 사이트 백업 스크립트.

같은 도메인의 모든 페이지를 따라가며
  backup/site/     : 원본 HTML, CSS, JS, 이미지 (배포본 그대로)
  backup/markdown/ : 각 페이지 본문을 Markdown으로 변환한 것 (원고 재활용용)
  backup/pages.json: 수집한 페이지 목록과 제목
을 저장한다. 표준 라이브러리만 사용.

사용법:  python tools/backup_site.py
"""
import json
import re
import sys
import time
import urllib.request
from collections import deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag

BASE = "https://neuroverse.fyi/"
HOST = urlparse(BASE).netloc
ROOT = Path(__file__).resolve().parent.parent / "backup"
SITE = ROOT / "site"
MD = ROOT / "markdown"
UA = "Mozilla/5.0 (site-backup)"
SKIP_PREFIX = ("/login", "/signup", "/write", "/cdn-cgi", "/api/", "/auth")
ASSET_EXT = (".css", ".js", ".mjs", ".svg", ".png", ".jpg", ".jpeg", ".webp",
             ".gif", ".ico", ".woff", ".woff2", ".json", ".xml", ".txt", ".webmanifest")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.headers.get("Content-Type", ""), r.read()


def local_path(url):
    p = urlparse(url).path or "/"
    if p.endswith("/"):
        p += "index.html"
    elif "." not in p.rsplit("/", 1)[-1]:
        p += "/index.html"
    return SITE / p.lstrip("/")


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.assets = set(), set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.links.add(a["href"])
        for key in ("src", "href"):
            v = a.get(key)
            if v and (tag in ("script", "img", "source", "link", "image", "use")):
                self.assets.add(v)
        if a.get("srcset"):
            for part in a["srcset"].split(","):
                self.assets.add(part.strip().split(" ")[0])


class MdParser(HTMLParser):
    """<main>(없으면 <body>) 안의 본문을 단순 Markdown으로 변환."""
    BLOCK = {"p", "div", "section", "article", "li", "tr", "br", "figure", "blockquote",
             "h1", "h2", "h3", "h4", "h5", "h6", "pre", "table", "ul", "ol"}
    SKIP = {"script", "style", "noscript", "svg", "nav", "header", "footer", "button", "form"}

    def __init__(self):
        super().__init__()
        self.out, self.skip, self.in_main, self.saw_main = [], 0, 0, False
        self.title, self._t = "", False
        self.href = None
        self.pre = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._t = True
        if tag == "main":
            self.in_main += 1
            self.saw_main = True
        if tag in self.SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        if tag in self.BLOCK:
            self.out.append("\n\n")
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.out.append("#" * int(tag[1]) + " ")
        elif tag == "li":
            self.out.append("- ")
        elif tag == "blockquote":
            self.out.append("> ")
        elif tag == "pre":
            self.out.append("```\n")
            self.pre += 1
        elif tag in ("strong", "b"):
            self.out.append("**")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag == "a":
            self.href = a.get("href")
            self.out.append("[")
        elif tag == "img":
            self.out.append(f"![{a.get('alt', '')}]({a.get('src', '')})")

    def handle_endtag(self, tag):
        if tag == "title":
            self._t = False
        if tag == "main":
            self.in_main -= 1
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == "pre":
            self.out.append("\n```")
            self.pre -= 1
        elif tag in ("strong", "b"):
            self.out.append("**")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag == "a":
            self.out.append(f"]({self.href or ''})")
            self.href = None
        if tag in self.BLOCK:
            self.out.append("\n\n")

    def handle_data(self, data):
        if self._t:
            self.title += data.strip()
        if self.skip:
            return
        self.out.append(data if self.pre else re.sub(r"\s+", " ", data))

    def markdown(self):
        text = "".join(self.out)
        text = re.sub(r"\[\s*\]\([^)]*\)", "", text)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip() + "\n"


def main_only(html):
    m = re.search(r"<main\b.*?</main>", html, re.S | re.I)
    return m.group(0) if m else html


def norm(url):
    url, _ = urldefrag(url)
    u = urlparse(url)
    if u.netloc != HOST or u.scheme not in ("http", "https"):
        return None
    return f"https://{HOST}{u.path or '/'}" + (f"?{u.query}" if u.query else "")


def main():
    SITE.mkdir(parents=True, exist_ok=True)
    MD.mkdir(parents=True, exist_ok=True)
    queue, seen, assets_seen = deque([BASE]), {BASE}, set()
    pages, failed = [], []

    for extra in ("sitemap.xml", "robots.txt"):
        try:
            st, ct, body = fetch(BASE + extra)
            lp = SITE / extra
            lp.write_bytes(body)
            for loc in re.findall(rb"<loc>(.*?)</loc>", body):
                u = norm(loc.decode().strip())
                if u and u not in seen:
                    seen.add(u)
                    queue.append(u)
        except Exception:
            pass

    while queue:
        url = queue.popleft()
        path = urlparse(url).path
        if path.startswith(SKIP_PREFIX):
            continue
        try:
            st, ct, body = fetch(url)
        except Exception as e:
            failed.append({"url": url, "error": str(e)})
            print("FAIL", url, e, file=sys.stderr)
            continue
        lp = local_path(url)
        lp.parent.mkdir(parents=True, exist_ok=True)
        lp.write_bytes(body)
        if "html" not in ct:
            continue
        html = body.decode("utf-8", "replace")
        lpz = LinkParser()
        lpz.feed(html)
        for href in lpz.links:
            u = norm(urljoin(url, href))
            if u and u not in seen and not urlparse(u).path.lower().endswith(ASSET_EXT):
                seen.add(u)
                queue.append(u)
        for src in lpz.assets | set(re.findall(r'url\(["\']?([^)"\']+)', html)):
            u = norm(urljoin(url, src))
            if u and u not in assets_seen and urlparse(u).path.lower().endswith(ASSET_EXT):
                assets_seen.add(u)

        mp = MdParser()
        mp.feed(html)
        title = mp.title
        mp2 = MdParser()
        mp2.feed(main_only(html))
        md = mp2.markdown()
        rel = path.strip("/") or "index"
        out = MD / (rel + ".md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\nsource: {url}\n---\n\n{md}",
                       encoding="utf-8")
        pages.append({"url": url, "title": title, "chars": len(md)})
        print(f"OK  {len(pages):4d}  {url}  ({len(md)} chars)")
        time.sleep(0.3)

    # 자산(CSS/JS/이미지) 다운로드 + CSS 내부 참조
    aq = deque(sorted(assets_seen))
    done = set()
    while aq:
        u = aq.popleft()
        if u in done:
            continue
        done.add(u)
        try:
            st, ct, body = fetch(u)
        except Exception as e:
            failed.append({"url": u, "error": str(e)})
            continue
        lp = local_path(u)
        lp.parent.mkdir(parents=True, exist_ok=True)
        lp.write_bytes(body)
        if u.endswith(".css"):
            for ref in re.findall(r'url\(["\']?([^)"\']+)', body.decode("utf-8", "replace")):
                v = norm(urljoin(u, ref))
                if v and v not in done:
                    aq.append(v)
        time.sleep(0.1)

    (ROOT / "pages.json").write_text(json.dumps(
        {"base": BASE, "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S"),
         "pages": pages, "assets": len(done), "failed": failed},
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n페이지 {len(pages)}개, 자산 {len(done)}개, 실패 {len(failed)}개 -> {ROOT}")


if __name__ == "__main__":
    main()
