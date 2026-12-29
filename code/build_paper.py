"""Build paper.html (animated) and the PDF from paper/paper.md.
Needs pandoc; the PDF step also needs Playwright and Chrome."""
import html, os, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLE = "The Inner Simulation"
SUB = "Experience as a rendering, spacetime as an interface, and what would prove it wrong"
NAV = pathlib.Path(__file__).with_name("nav.html").read_text()

md = (ROOT / "paper/paper.md").read_text()
def fig(m):
    cap = subprocess.run(["pandoc", "-f", "markdown", "-t", "html"], input=m[2], text=True, capture_output=True, check=True).stdout
    cap = re.sub(r"</?p>", "", cap).strip()
    return f'\n```{{=html}}\n<figure id="fig-{m[1]}"><div data-fig="{m[1]}"><p>This figure is an animation and needs JavaScript.</p></div><figcaption>{cap}</figcaption></figure>\n```\n'
md, n = re.subn(r'::: \{\.fig data-fig="(\w+)" data-cap="(.*?)"\}\n:::', fig, md)
assert n == md.count("<figure id=") and ".fig data-fig" not in md, n
def cite(m):
    nums = re.findall(r"@(\d+)", m[0])
    return "`[" + ", ".join(f'<a class="cite" href="#ref-{k}">{k}</a>' for k in nums) + "]`{=html}"
md = re.sub(r"\[@\d+(?:; @\d+)*\]", cite, md)
body = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--mathml", "--wrap=none"], input=md, text=True, capture_output=True, check=True).stdout
k = 0
toc = []
def num(m):
    global k
    if "unnumbered" in m[0]: return m[0]
    k += 1; toc.append((m[1], m[2])); return f'<h2 id="{m[1]}">{k}. {m[2]}</h2>'
body = re.sub(r'<h2[^>]*?id="([^"]+)"[^>]*>(.*?)</h2>', num, body)
body = body.replace("<table", '<div class="tw"><table').replace("</table>", "</table></div>")
body = re.sub(r"<colgroup>.*?</colgroup>", "", body, flags=re.S)
head, refs = body.split('<div id="refs-list">')
i = 0
def li(m):
    global i; i += 1; return f'<li id="ref-{i}"'
refs = re.sub(r"<li", li, refs)
cited = {int(x) for x in re.findall(r"#ref-(\d+)", head)}
assert cited == set(range(1, i + 1)), (i, set(range(1, i + 1)) ^ cited)
body = head + '<div id="refs-list">' + refs
tochtml = '<details class="toc"><summary>Contents</summary><ol>' + "".join(f'<li><a href="#{a}">{b}</a></li>' for a, b in toc) + "</ol></details>"
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}: the paper</title><meta name="description" content="{html.escape(SUB)}">
<link rel="stylesheet" href="assets/site.css"><script src="assets/data/sheet.js" defer></script><script src="assets/data/tests.js" defer></script><script src="assets/data/private.js" defer></script><script src="assets/data/fourth.js" defer></script><script src="assets/data/hole.js" defer></script><script src="assets/data/mind.js" defer></script><script src="assets/data/harder.js" defer></script><script src="assets/anim.js" defer></script></head>
<body><a class="skip" href="#main">Skip to the paper</a><div class="wrap">{NAV}</div>
<main class="paper" id="main"><header><h1>{TITLE}</h1><p class="sub">{SUB}</p>
<p class="by">Kyle Cox<br>Version 2.10, 29 December 2026. Not peer reviewed.</p>
<p class="noprint"><a class="btn" href="paper/the-inner-simulation.pdf">Download PDF</a></p></header>
{tochtml}
{body}
</main><div class="wrap"><footer>The code and data behind the figures are in <a href="https://github.com/Kshot3000/The-Simulation-">the repository</a>.</footer></div></body></html>
"""
(ROOT / "paper.html").write_text(page)
print("paper.html written;", i, "references,", n, "figures")
if "--pdf" in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=next(c for c in ("/usr/bin/google-chrome", "/opt/pw-browsers/chromium") if os.path.exists(c)))
        pg = b.new_page(viewport=dict(width=640, height=900), device_scale_factor=2)
        pg.goto((ROOT / "paper.html").as_uri() + "?still"); pg.wait_for_timeout(800)
        pg.emulate_media(media="print")
        pg.evaluate("document.documentElement.dataset.observer='1';document.dispatchEvent(new Event('observerchange'));FIGURES.all.forEach(FIGURES.size);FIGURES.drawAll()")
        pg.pdf(path=str(ROOT / "paper/the-inner-simulation.pdf"), prefer_css_page_size=True, display_header_footer=True,
               header_template="<span></span>", footer_template='<div style="width:100%;text-align:center;font:9px sans-serif;color:#46546b"><span class="pageNumber"></span></div>')
        b.close(); print("PDF written")
