#!/usr/bin/env python3
"""Baut index.html (eine handytaugliche Seite) aus README.md und allen Nuggets.
Aufruf: python3 tools/build_html.py   (braucht: pip install markdown)"""
import re, os, html, posixpath
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()

def fid(path):
    return "n-" + re.sub(r"[^a-z0-9]+", "-", path.lower().removesuffix(".md")).strip("-")

# Abschnitte und Nuggets in README-Reihenfolge
sections, cur = [], None
for line in readme.splitlines():
    m = re.match(r"^## (.+)", line)
    if m:
        cur = {"title": m.group(1).strip(), "items": []}; sections.append(cur); continue
    if cur is not None:
        for title, link in re.findall(r"\[([^\]]+)\]\(([^)#]+\.md)\)", line):
            if link not in [i["path"] for s in sections for i in s["items"]]:
                desc = line.split("|")[2].strip() if line.count("|") >= 3 else ""
                cur["items"].append({"path": link, "title": title, "desc": desc})
sections = [s for s in sections if s["items"]]

def convert(path):
    src = open(os.path.join(ROOT, path), encoding="utf-8").read()
    src = "\n".join(l for l in src.splitlines() if not re.match(r"^(⬅️|➡️)", l.strip()))
    m = re.match(r"^# (.+)\n", src); title = m.group(1).strip() if m else path
    src = src[m.end():] if m else src
    body = markdown.markdown(src, extensions=["tables", "fenced_code", "sane_lists"])
    def fix(mm):
        href = mm.group(1)
        if href.startswith(("http", "#")): return mm.group(0)
        target, _, frag = href.partition("#")
        tp = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
        return f'href="#{fid(tp)}"'
    body = re.sub(r'href="([^"]+)"', fix, body)
    body = re.sub(r"<table>", '<div class="tw"><table>', body).replace("</table>", "</table></div>")
    return title, body

nav, parts = [], []
for i, s in enumerate(sections):
    sid = f"s{i}"
    nav.append(f'<a href="#{sid}">{html.escape(s["title"])}</a>')
    cards = []
    for it in s["items"]:
        title, body = convert(it["path"])
        cards.append(f'''<details class="nug" id="{fid(it["path"])}">
<summary><span class="t">{html.escape(title)}</span><span class="d">{html.escape(it["desc"])}</span></summary>
<div class="body">{body}<p class="up"><a href="#{sid}">↑ {html.escape(s["title"])}</a></p></div></details>''')
    parts.append(f'<section id="{sid}"><h2>{html.escape(s["title"])}</h2>{"".join(cards)}</section>')

page = open(os.path.join(ROOT, "tools", "template.html"), encoding="utf-8").read()
page = page.replace("{{NAV}}", "".join(nav)).replace("{{CONTENT}}", "\n".join(parts))
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
print("index.html geschrieben:", sum(len(s["items"]) for s in sections), "Nuggets")
