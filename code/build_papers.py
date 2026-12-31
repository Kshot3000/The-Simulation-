"""Build every companion paper in papers/<slug>/ and the list at papers/index.html.

Each folder holds paper.md, meta.json and, if it has animations, figures.js and
data.js. Usage: python3 code/build_papers.py [--pdf] [slug ...]   (needs pandoc;
--pdf also needs Playwright and Chrome). With no slug, all papers are built."""
import html, json, os, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "https://github.com/Kshot3000/The-Simulation-"
NAV = (ROOT / "code/nav.html").read_text()


def pandoc(text, *args):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--mathml", "--wrap=none", *args],
                          input=text, text=True, capture_output=True, check=True).stdout


def shell(title, desc, up, body, scripts=""):
    nav = NAV.replace('href="', f'href="{up}')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{up}assets/site.css"><script src="{up}assets/anim.js" defer></script>{scripts}</head>
<body><a class="skip" href="#main">Skip to the paper</a><div class="wrap">{nav}</div>
{body}
<div class="wrap"><footer>By Kyle Cox. Open source: code and data are in <a href="{REPO}">the repository</a>.</footer></div></body></html>
"""


def build(folder):
    meta = json.loads((folder / "meta.json").read_text())
    md = (folder / "paper.md").read_text()

    def fig(m):
        cap = re.sub(r"</?p>", "", pandoc(m[2])).strip()
        return (f'\n```{{=html}}\n<figure id="fig-{m[1]}"><div data-fig="{m[1]}"><p>This figure is an animation and needs '
                f'JavaScript.</p></div><figcaption>{cap}</figcaption></figure>\n```\n')
    md = re.sub(r'::: \{\.fig data-fig="(\w+)" data-cap="(.*?)"\}\n:::', fig, md)
    md = re.sub(r"\[@\d+(?:; @\d+)*\]", lambda m: "`[" + ", ".join(
        f'<a class="cite" href="#ref-{k}">{k}</a>' for k in re.findall(r"@(\d+)", m[0])) + "]`{=html}", md)
    body, n = pandoc(md), 0

    def num(m):
        nonlocal n
        if "unnumbered" in m[0]:
            return m[0]
        n += 1
        return f'<h2 id="{m[1]}">{n}. {m[2]}</h2>'
    body = re.sub(r'<h2[^>]*?id="([^"]+)"[^>]*>(.*?)</h2>', num, body)
    body = body.replace("<table", '<div class="tw"><table').replace("</table>", "</table></div>")
    body = re.sub(r"<colgroup>.*?</colgroup>", "", body, flags=re.S)
    head, refs = body.split('<div id="refs-list">')
    count = iter(range(1, 999))
    refs = re.sub(r"<li", lambda m: f'<li id="ref-{next(count)}"', refs)
    cited, listed = {int(x) for x in re.findall(r"#ref-(\d+)", head)}, refs.count("<li id=")
    assert cited == set(range(1, listed + 1)), f"{folder.name}: citations and references differ: {cited ^ set(range(1, listed + 1))}"
    scripts = "".join(f'<script src="{s}" defer></script>' for s in ("data.js", "figures.js") if (folder / s).exists())
    (folder / "index.html").write_text(shell(meta["title"], meta["sub"], "../../", f"""<main class="paper" id="main"><header><h1>{meta['title']}</h1><p class="sub">{meta['sub']}</p>
<p class="by">Kyle Cox<br>{meta['shown']}. Not peer reviewed.</p>
<p class="noprint"><a class="btn" href="{meta['pdf']}">Download PDF</a></p></header>
{head}<div id="refs-list">{refs}
</main>""", scripts))
    print(folder.name, "built;", listed, "references")


def pdf(folder):
    from playwright.sync_api import sync_playwright
    meta = json.loads((folder / "meta.json").read_text())
    chrome = next(c for c in ("/usr/bin/google-chrome", "/opt/pw-browsers/chromium") if os.path.exists(c))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome)
        pg = b.new_page(viewport=dict(width=640, height=900), device_scale_factor=2)
        pg.goto((folder / "index.html").as_uri() + "?still"); pg.wait_for_timeout(800)
        pg.emulate_media(media="print")
        pg.evaluate("document.documentElement.dataset.observer='1';document.dispatchEvent(new Event('observerchange'));FIGURES.all.forEach(FIGURES.size);FIGURES.drawAll()")
        pg.pdf(path=str(folder / meta["pdf"]), prefer_css_page_size=True, display_header_footer=True,
               header_template="<span></span>", footer_template='<div style="width:100%;text-align:center;font:9px sans-serif;color:#46546b"><span class="pageNumber"></span></div>')
        b.close()
    print(folder.name, "PDF written")


folders = sorted(p.parent for p in (ROOT / "papers").glob("*/meta.json"))
want = [a for a in sys.argv[1:] if not a.startswith("--")]
for f in folders:
    if not want or f.name in want:
        build(f)
        if "--pdf" in sys.argv:
            pdf(f)
metas = sorted(((json.loads((f / "meta.json").read_text()), f.name) for f in folders), key=lambda x: (x[0]["date"], x[1]), reverse=True)
items = "\n".join(f'<li><strong><a href="{s}/index.html">{m["title"]}</a></strong><br>{m["shown"]}. {m["blurb"]} <a href="{s}/{m["pdf"]}">PDF</a></li>' for m, s in metas)
(ROOT / "papers/index.html").write_text(shell("Papers: The Inner Simulation", "Short papers that each take on one open question, from The Inner Simulation and beyond.", "../",
    f'<main class="paper" id="main"><header><h1>Papers</h1><p class="sub">Each one takes a single open question, fixes the pass rules first, and reports what happened, failures included.</p></header>\n<ul class="work">\n{items}\n<li><strong><a href="../paper.html">The Inner Simulation</a></strong><br>The main paper, which these build on.</li>\n</ul></main>'))
print("papers/index.html lists", len(metas))
