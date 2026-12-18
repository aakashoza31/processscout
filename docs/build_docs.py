"""Build the website in docs/ (served by GitHub Pages from the docs/ folder):

    docs/index.html                landing page (from docs/site/index.template.html)
    docs/guide.html                README + VALIDATION
    docs/tutorials/*.html          tutorials (from docs/tutorials/*.md)
    docs/examples/bracket_report.html   a live HTML report
    docs/img/                      figures

    python docs/build_docs.py
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from processscout import __version__  # noqa: E402

REPO = "https://github.com/aakashoza31/processscout"
TUTORIALS = sorted(glob.glob(os.path.join(HERE, "tutorials", "*.md")))


def n_tests():
    out = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q"], cwd=ROOT,
                         capture_output=True, text=True).stdout
    m = re.search(r"(\d+) tests? collected", out)
    return int(m.group(1)) if m else len(re.findall(r"::test_", out))


def nav(prefix):
    return (f'<nav class="top"><a class="brand" href="{prefix}index.html">Process<b>Scout</b></a><div class="links">'
            f'<a href="{prefix}index.html#tutorials">Tutorials</a><a href="{prefix}guide.html">Documentation</a>'
            f'<a href="{prefix}guide.html#validation">What is checked</a><a class="ext" href="{REPO}">GitHub</a></div></nav>')


def side(prefix, toc_links):
    tut = "".join(f'<a href="{prefix}tutorials/{os.path.basename(t)[:-3]}.html">'
                  f'{open(t).readline().lstrip("# ").strip()}</a>' for t in TUTORIALS)
    return (f'<aside><div class="h">Documentation</div>{toc_links}'
            f'<div class="h">Tutorials</div>{tut}</aside>')


def page(title, body, prefix, toc_links=""):
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · ProcessScout</title>'
            f'<link rel="stylesheet" href="{prefix}site.css"></head><body>{nav(prefix)}'
            f'<div class="doc">{side(prefix, toc_links)}<main>{body}</main></div>'
            f'<footer>ProcessScout {__version__} · MIT licence · <a href="{REPO}">GitHub</a></footer></body></html>')


def md(text):
    m = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    return m.convert(text), m


def main(report=True):
    os.makedirs(os.path.join(HERE, "img"), exist_ok=True)
    for f in ("html_report.png", "diagnostics.png", "datasets.png", "repair.png"):
        src = os.path.join(ROOT, "paper", "figs", f)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(HERE, "img", f))
    shutil.copy(os.path.join(HERE, "site", "site.css"), os.path.join(HERE, "site.css"))
    tpl = open(os.path.join(HERE, "site", "index.template.html"), encoding="utf-8").read()
    tpl = tpl.replace("{{VERSION}}", __version__).replace("{{TESTS}}", str(n_tests())).replace("{{REPO}}", REPO)
    # every result number comes from paper/numbers.json (written by experiments/paper_numbers.py)
    nums = json.load(open(os.path.join(ROOT, "paper", "numbers.json")))
    tpl = re.sub(r"\{\{N:([\w.]+)\}\}", lambda m: str(nums[m.group(1)]).replace("{,}", ","), tpl)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(tpl)

    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    val = open(os.path.join(HERE, "VALIDATION.md"), encoding="utf-8").read()
    val = re.sub(r"^# Validation", "## Validation", val, flags=re.M)
    val = re.sub(r"^## (?!Validation)", "### ", val, flags=re.M)
    body, m = md(readme + "\n\n" + val)
    toc = "".join(f'<a href="guide.html#{t["id"]}">{t["name"]}</a>' for t in m.toc_tokens[0]["children"])
    open(os.path.join(HERE, "guide.html"), "w", encoding="utf-8").write(page("Documentation", body, "", toc))

    toc_t = '<a href="../guide.html">Guide</a><a href="../guide.html#validation">Validation</a>'
    for t in TUTORIALS:
        body, _ = md(open(t, encoding="utf-8").read())
        title = open(t).readline().lstrip("# ").strip()
        open(t[:-3] + ".html", "w", encoding="utf-8").write(page(title, body, "../", toc_t))

    if report:
        os.makedirs(os.path.join(HERE, "examples"), exist_ok=True)
        subprocess.run([sys.executable, "-m", "processscout.cli", "check", "examples/bracket.py",
                        "mounting_block", "--html", "docs/examples/bracket_report.html"],
                       cwd=ROOT, capture_output=True)
    print("site built in docs/")


if __name__ == "__main__":
    main(report="--no-report" not in sys.argv)
