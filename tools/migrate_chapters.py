"""백업한 neuroverse.fyi HTML(backup/site)에서 교재 원고를 Starlight용 Markdown으로 옮긴다.

- 본문: 각 장의 <div class="prose"> HTML을 Markdown으로 변환
- 수식: KaTeX 결과물에는 원본 TeX가 없으므로, 'AI에게 물어보기' 블록(data-text)에 들어 있던
        원고 Markdown에서 $...$ 를 순서대로 가져와 다시 넣는다
- 위젯: Starlight :::caution 안내 + 원래 위젯의 데이터(data-* 속성)를 HTML 주석으로 보존
- 목차(부/장 순서): backup/markdown/{book}.md 에서 읽어 src/sidebar.generated.mjs 생성

사용법:  python tools/migrate_chapters.py
"""
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "backup" / "site"
MDDIR = ROOT / "backup" / "markdown"
OUT = ROOT / "src" / "content" / "docs"
BOOKS = {"clear": "AI 바로 알기 편", "basics": "기초 이론 편"}
VOID = {"br", "img", "input", "hr", "meta", "source", "link", "wbr", "col"}
KNOWN_PATHS = ("/clear/", "/basics/", "/about/", "/contribute/")
log = {"links": set(), "unknown_div": set(), "widgets": [], "math_mismatch": []}


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.children = tag, dict(attrs), parent, []

    @property
    def cls(self):
        return (self.attrs.get("class") or "").split()

    def find(self, pred):
        for c in self.children:
            if isinstance(c, Node):
                if pred(c):
                    return c
                r = c.find(pred)
                if r:
                    return r
        return None

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {})
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse(s):
    b = Builder()
    b.feed(s)
    return b.root


def ws(s):
    return re.sub(r"\s+", " ", s)


def esc(s):
    s = s.replace("\\", "\\\\")
    for ch in "*_`$":
        s = s.replace(ch, "\\" + ch)
    return s.replace("<", "&lt;")


def fix_href(h):
    h = h or ""
    if h.startswith("https://neuroverse.fyi"):
        h = h[len("https://neuroverse.fyi"):] or "/"
    if h.startswith("/") and not h.startswith(KNOWN_PATHS):
        log["links"].add(h)
    return h


class Ctx:
    def __init__(self, math):
        self.math = math
        self.mi = 0

    def next_math(self):
        if self.mi < len(self.math):
            m = self.math[self.mi]
            self.mi += 1
            return m
        return None


def inline(node, ctx):
    out = []
    for c in node.children:
        if isinstance(c, str):
            out.append(esc(ws(c)))
            continue
        t, cl = c.tag, c.cls
        if t in ("script", "style", "button", "input", "svg"):
            continue
        if "katex-display" in cl or "katex" in cl:
            m = ctx.next_math()
            out.append(m if m else f"`{ws(c.text())}`")
            continue
        inner = inline(c, ctx)
        core = inner.strip()
        if t in ("strong", "b"):
            out.append(f"**{core}**" if core else "")
        elif t in ("em", "i"):
            out.append(f"*{core}*" if core else "")
        elif t == "code":
            out.append("`" + ws(c.text()) + "`")
        elif t == "a":
            h = c.attrs.get("href", "")
            out.append(core if h.startswith("#") else f"[{core}]({fix_href(h)})")
        elif t == "br":
            out.append("<br>")
        elif t in ("mark", "sup", "sub", "kbd"):
            out.append(f"<{t}>{core}</{t}>")
        else:
            out.append(inner)
    s = "".join(out)
    return re.sub(r" {2,}", " ", s)


def para(s):
    s = s.strip()
    if re.match(r"^(#|>|[-+] |\d+[.)] )", s):
        s = "\\" + s
    return s


def widget(node, nxt_script):
    name = node.cls[1] if len(node.cls) > 1 else node.tag
    comp = ""
    if nxt_script is not None:
        m = re.search(r"/_astro/([A-Za-z0-9]+)\.astro", nxt_script.attrs.get("src", ""))
        comp = m.group(1) if m else ""
    hint = node.find(lambda n: "pw-hint" in n.cls)
    label = node.find(lambda n: "pw-label" in n.cls)
    note = next((c for c in node.children if isinstance(c, Node) and c.tag == "p" and "note" in c.cls), None)
    aria = node.find(lambda n: n.attrs.get("role") == "img" and n.attrs.get("aria-label"))
    cap = node.find(lambda n: n.tag == "figcaption")
    desc = next((ws(x.text()).strip() for x in (hint, label, cap) if x is not None), "")
    if not desc and aria is not None:
        desc = aria.attrs["aria-label"]
    if not desc and node.attrs.get("aria-label"):
        desc = node.attrs["aria-label"]
    data = {k: v for k, v in node.attrs.items() if k.startswith("data-") and not k.startswith("data-astro")}
    title = f"위젯 이전 예정 · {comp or name}"
    lines = [f":::caution[{title}]"]
    lines.append(f"원래 사이트의 인터랙티브 위젯이 있던 자리입니다. 안내 문구: “{esc(desc)}”" if desc
                 else "원래 사이트의 인터랙티브 위젯(그림)이 있던 자리입니다.")
    if note is not None and note is not hint:
        lines.append("")
        lines.append(f"위젯 하단 문구: “{esc(ws(note.text()).strip())}”")
    lines.append(":::")
    block = "\n".join(lines)
    if data:
        payload = json.dumps(data, ensure_ascii=False).replace("--", "- -")
        block = f"<!-- widget:{comp or name} data={payload} -->\n\n" + block
    log["widgets"].append(comp or name)
    return block


def blocks(node, ctx):
    out = []
    kids = [c for c in node.children if not (isinstance(c, str) and not c.strip())]
    buf = []  # inline content that sits directly inside a block container

    def flush():
        if buf:
            tmp = Node("p", {})
            tmp.children = buf[:]
            s = para(inline(tmp, ctx))
            if s:
                out.append(s)
            buf.clear()

    for i, c in enumerate(kids):
        if isinstance(c, str):
            buf.append(c)
            continue
        t, cl = c.tag, c.cls
        if t in ("script", "style"):
            continue
        if t in ("strong", "b", "em", "i", "a", "code", "span", "mark", "br") and "katex-display" not in cl:
            buf.append(c)
            continue
        flush()
        if t == "p":
            s = para(inline(c, ctx))
            if s:
                out.append(s)
        elif re.fullmatch(r"h[1-6]", t):
            out.append("#" * int(t[1]) + " " + inline(c, ctx).strip())
        elif t in ("ul", "ol"):
            out.append(listmd(c, ctx, 0))
        elif t == "pre":
            lang = c.attrs.get("data-language", "")
            lang = "" if lang == "plaintext" else lang
            code = c.text().rstrip("\n")
            out.append(f"```{lang}\n{code}\n```")
        elif t == "table":
            out.append(table(c, ctx))
        elif t == "blockquote":
            inner = "\n\n".join(blocks(c, ctx))
            out.append("\n".join("> " + l if l else ">" for l in inner.split("\n")))
        elif t == "aside" and "recent" in cl:
            lab = c.find(lambda n: "recent-label" in n.cls)
            body = c.find(lambda n: "recent-body" in n.cls)
            src = c.find(lambda n: "recent-src" in n.cls)
            parts = blocks(body, ctx) if body else []
            if src is not None:
                links = [f"[{esc(ws(a.text()).strip())}]({fix_href(a.attrs.get('href'))})"
                         for a in src.children if isinstance(a, Node) and a.tag == "a"]
                if links:
                    parts.append("출처: " + " · ".join(links))
            label = ws(lab.text()).strip() if lab else "요즘 소식"
            out.append(f":::tip[{label}]\n" + "\n\n".join(parts) + "\n:::")
        elif t == "aside":
            lab = c.find(lambda n: "aside-label" in n.cls)
            body = c.find(lambda n: "aside-body" in n.cls)
            label = ws(lab.text()).strip() if lab else ""
            kind = "caution" if "조심" in label else "note"
            inner = "\n\n".join(blocks(body if body else c, ctx))
            out.append(f":::{kind}[{label}]\n{inner}\n:::" if label else f":::{kind}\n{inner}\n:::")
        elif t == "details":
            summ = c.find(lambda n: n.tag == "summary")
            stext = esc(ws(summ.text()).strip()) if summ else "더 보기"
            body = Node("div", {})
            body.children = [x for x in c.children if x is not summ]
            inner = "\n\n".join(blocks(body, ctx))
            out.append(f"<details>\n<summary>{stext}</summary>\n\n{inner}\n\n</details>")
        elif "katex-display" in cl:
            m = ctx.next_math()
            out.append(m if m else f"`{ws(c.text())}`")
        elif t == "figure" and c.find(lambda n: "ring" in n.cls):
            out.append(nest_figure(c))
        elif "pw" in cl or t in ("figure", "canvas", "fieldset", "form"):
            nxt = kids[i + 1] if i + 1 < len(kids) and isinstance(kids[i + 1], Node) and kids[i + 1].tag == "script" else None
            out.append(widget(c, nxt))
        elif t == "hr":
            out.append("---")
        elif t in ("div", "section", "article"):
            if cl:
                log["unknown_div"].add(" ".join(cl))
            out.extend(blocks(c, ctx))
        else:
            log["unknown_div"].add(t)
            out.extend(blocks(c, ctx))
    flush()
    return out


def nest_figure(fig):
    """포함 관계 그림(고리 안의 고리)을 들여쓴 목록으로 바꾼다."""
    lines, ring, depth = [], fig.find(lambda n: "ring" in n.cls), 0
    while ring is not None:
        name = ring.find(lambda n: "name" in n.cls)
        note = ring.find(lambda n: "note" in n.cls)
        lines.append("  " * depth + f"- **{esc(ws(name.text()).strip())}**: {esc(ws(note.text()).strip())}")
        ring = next((c for c in ring.children if isinstance(c, Node) and "ring" in c.cls), None)
        depth += 1
    cap = fig.find(lambda n: n.tag == "figcaption")
    if cap is not None:
        lines += ["", f"*{esc(ws(cap.text()).strip())}*"]
    lines += ["", "<!-- 원래 사이트에서는 고리 안에 고리가 들어간 그림이었습니다. 그림으로 다시 그려도 좋습니다. -->"]
    return "\n".join(lines)


def listmd(node, ctx, depth):
    lines, n = [], 0
    ordered = node.tag == "ol"
    for li in node.children:
        if not isinstance(li, Node) or li.tag != "li":
            continue
        n += 1
        marker = f"{n}. " if ordered else "- "
        pad = "   " * depth if ordered else "  " * depth
        inl = Node("li", {})
        inl.children = [x for x in li.children if not (isinstance(x, Node) and x.tag in ("ul", "ol", "p"))]
        ps = [x for x in li.children if isinstance(x, Node) and x.tag == "p"]
        text = inline(inl, ctx).strip()
        if ps:
            text = (text + " " if text else "") + " ".join(inline(p, ctx).strip() for p in ps)
        lines.append(pad + marker + text.strip())
        for sub in li.children:
            if isinstance(sub, Node) and sub.tag in ("ul", "ol"):
                lines.append(listmd(sub, ctx, depth + 1))
    return "\n".join(lines)


def table(node, ctx):
    rows = []
    for tr in iter_tag(node, "tr"):
        cells = [inline(td, ctx).strip().replace("|", "\\|") for td in tr.children
                 if isinstance(td, Node) and td.tag in ("td", "th")]
        rows.append(cells)
    if not rows:
        return ""
    w = max(len(r) for r in rows)
    rows = [r + [""] * (w - len(r)) for r in rows]
    md = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * w]
    md += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(md)


def iter_tag(node, tag):
    for c in node.children:
        if isinstance(c, Node):
            if c.tag == tag:
                yield c
            else:
                yield from iter_tag(c, tag)


def toc(book):
    md = (MDDIR / f"{book}.md").read_text(encoding="utf-8")
    parts = []
    for m in re.finditer(r"\n(\d+)부\n\n## (.+?)\n\n(.+?)\n\n(.*?)(?=\n-\s*\n\n\d+부|\Z)", md, re.S):
        chs = re.findall(r"\[\s*(\d+\.\d+)\s+(.+?)\s*\]\(/" + book + r"/([^/]+)/\)", m.group(4))
        parts.append({"n": int(m.group(1)), "title": m.group(2).strip(), "desc": m.group(3).strip(),
                      "chapters": [{"num": a, "title": b, "slug": c} for a, b, c in chs]})
    head = re.search(r"# (.+?)\n\n(.*?)\n\n(.+?)\n\n(.+?)\n", md, re.S)
    return parts


def chapter(book, slug):
    h = (SITE / book / slug / "index.html").read_text(encoding="utf-8")
    title = html.unescape(re.search(r"<h1>(.*?)</h1>", h, re.S).group(1)).strip()
    lm = re.search(r'<p class="pnv-lede">(.*?)</p>', h, re.S)
    lede = ws(html.unescape(re.sub(r"<[^>]+>", "", lm.group(1)))).strip() if lm else ""
    a = h.find('<div class="prose">')
    b = h.find('<div class="ask"', a)
    if b < 0:
        b = h.find('<nav class="pn', a)
    prose = h[a + len('<div class="prose">'):b]
    prose = re.sub(r"</div>\s*$", "", prose.rstrip())
    dt = re.search(r'data-text="(.*?)" data-astro', h, re.S)
    math = []
    if dt:
        src = html.unescape(dt.group(1))
        math = re.findall(r"\$\$.*?\$\$|\$[^$\n]+?\$", src, re.S)
        math = [("\n" + m.strip() + "\n") if m.startswith("$$") else m for m in math]
        math = [("$$\n" + m.strip()[2:-2].strip() + "\n$$") if m.strip().startswith("$$") else m for m in math]
    ctx = Ctx(math)
    tree = parse(prose)
    body = "\n\n".join(x for x in blocks(tree, ctx) if x.strip())
    if ctx.mi != len(math):
        log["math_mismatch"].append(f"{book}/{slug}: used {ctx.mi} of {len(math)}")
    return title, lede, body


def yq(s):
    return json.dumps(s, ensure_ascii=False)


def main():
    sidebar = []
    stats = {}
    for book, bname in BOOKS.items():
        parts = toc(book)
        (OUT / book).mkdir(parents=True, exist_ok=True)
        order = 0
        groups = []
        total = sum(len(p["chapters"]) for p in parts)
        for p in parts:
            items = []
            for ch in p["chapters"]:
                order += 1
                before = len(log["widgets"])
                title, lede, body = chapter(book, ch["slug"])
                ch["widgets"] = log["widgets"][before:]
                fm = (f"---\ntitle: {yq(title)}\ndescription: {yq(lede)}\n"
                      f"sidebar:\n  order: {order}\n  label: {yq(ch['num'] + ' ' + title)}\n---\n\n")
                (OUT / book / f"{ch['slug']}.md").write_text(fm + body + "\n", encoding="utf-8")
                items.append({"label": f"{ch['num']} {title}", "slug": f"{book}/{ch['slug']}"})
            groups.append({"label": f"{p['n']}부 · {p['title']}", "collapsed": True, "items": items})
        # book index page
        idx = re.search(r"# (.+?)\n\n\s*(.*?)\n\n(.+?)\n\n(.+?)\n", (MDDIR / f"{book}.md").read_text(encoding="utf-8"), re.S)
        heading = ws((idx.group(1) + " " + idx.group(2)).strip()) if idx else bname
        lead = idx.group(4).strip() if idx else ""
        lines = [f"---\ntitle: {yq(bname)}\ndescription: {yq(lead)}\nsidebar:\n  order: 0\n  label: \"이 책에 대해\"\n---\n",
                 f"**{heading}**\n", f"{lead}\n", f"총 {len(parts)}부 {total}장. [처음부터 읽기 →](/{book}/{parts[0]['chapters'][0]['slug']}/)\n"]
        for p in parts:
            lines.append(f"## {p['n']}부 · {p['title']}\n")
            lines.append(f"{p['desc']}\n")
            for ch in p["chapters"]:
                lines.append(f"- [{ch['num']} {ch['title']}](/{book}/{ch['slug']}/)")
            lines.append("")
        (OUT / book / "index.md").write_text("\n".join(lines), encoding="utf-8")
        sidebar.append({"label": f"{list(BOOKS).index(book) + 1}권 · {bname}",
                        "items": [{"label": "이 책에 대해", "slug": book}] + groups})
        stats[book] = {"chapters": order, "parts": [(p["n"], p["title"], [(c["num"], c["slug"], c["widgets"]) for c in p["chapters"]]) for p in parts]}

    (ROOT / "src" / "sidebar.generated.mjs").write_text(
        "// tools/migrate_chapters.py 가 생성한 파일입니다. 장을 추가하면 여기에도 한 줄 추가하세요.\n"
        "export const bookSidebar = " + json.dumps(sidebar, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")

    rep = {"stats": stats, "links_outside_books": sorted(log["links"]),
           "unknown_containers": sorted(log["unknown_div"]), "math_mismatch": log["math_mismatch"]}
    (ROOT / "backup" / "migration-report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
    for book, s in stats.items():
        print(book, s["chapters"], "chapters")
        for n, t, chs in s["parts"]:
            print(f"  {n}부 {t}: " + ", ".join(f"{a} {b}" + (f" [{'/'.join(w)}]" if w else "") for a, b, w in chs))
    print("links outside books:", sorted(log["links"]))
    print("unknown containers:", sorted(log["unknown_div"]))
    print("math mismatch:", log["math_mismatch"])


if __name__ == "__main__":
    main()
