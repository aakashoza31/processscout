"""Build docs/index.html (one self-contained page) from README.md and docs/VALIDATION.md."""
import os
import re

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSS = """body{font:15px/1.6 -apple-system,Segoe UI,Roboto,sans-serif;color:#1d2330;margin:0;background:#f6f7f9}
nav{position:fixed;top:0;left:0;bottom:0;width:220px;background:#1d2330;color:#c9cfda;padding:22px 18px;overflow:auto}
nav b{color:#fff;font-size:17px;display:block;margin-bottom:14px}nav a{color:#c9cfda;text-decoration:none;display:block;padding:3px 0;font-size:13.5px}
nav a:hover{color:#fff}main{margin-left:256px;max-width:880px;padding:28px 36px 60px;background:#fff;min-height:100vh}
h1{font-size:28px;margin-top:0}h2{border-bottom:1px solid #e6e9ee;padding-bottom:4px;margin-top:34px}
code,pre{background:#f0f2f5;border-radius:6px;font-size:13px}code{padding:1px 5px}pre{padding:12px 14px;overflow:auto}pre code{padding:0;background:none}
table{border-collapse:collapse;width:100%;font-size:13.5px;margin:10px 0}td,th{border:1px solid #e3e6eb;padding:6px 8px;vertical-align:top;text-align:left}
th{background:#f6f7f9}strong{color:#111}"""


def page():
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    val = open(os.path.join(HERE, "VALIDATION.md"), encoding="utf-8").read()
    val = re.sub(r"^# Validation", "## Validation", val, flags=re.M)
    val = re.sub(r"^## (?!Validation)", "### ", val, flags=re.M)
    body = md.convert(readme + "\n\n" + val)
    links = "".join(f'<a href="#{t["id"]}">{t["name"]}</a>' for t in md.toc_tokens[0]["children"]) if md.toc_tokens else ""
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>ProcessScout</title>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style></head>'
            f'<body><nav><b>ProcessScout</b>{links}</nav><main>{body}</main></body></html>')


if __name__ == "__main__":
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page())
    print("docs/index.html written")
