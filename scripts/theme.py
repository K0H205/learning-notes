#!/usr/bin/env python3
"""テーマ（デザイントークン）と favicon の同期と検査。

  python3 scripts/theme.py apply   # theme.css の内容を各HTMLの THEME ブロックへ反映
  python3 scripts/theme.py check   # ブロックの一致、色・角丸の直書きを検査
"""
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / ".claude/skills/write-topic-html"
THEME = (SKILL / "theme.css").read_text(encoding="utf-8").strip("\n")
BLOCK = re.compile(r"/\* THEME:BEGIN.*?/\* THEME:END \*/", re.S)
FAV_BLOCK = re.compile(r"<!-- FAVICON:BEGIN -->.*?<!-- FAVICON:END -->", re.S)


def favicon_block():
    svg = (SKILL / "favicon.svg").read_text(encoding="utf-8")
    svg = re.sub(r">\s+<", "><", svg.strip()).replace('"', "'")
    uri = urllib.parse.quote(svg, safe="'=:/,;()")
    return ('<!-- FAVICON:BEGIN -->\n<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,' + uri
            + '">\n<!-- FAVICON:END -->')

HEX = re.compile(r"(?<![\w&])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RADIUS = re.compile(r"border-radius\s*:\s*\d")


def files():
    return [ROOT / "index.html", *sorted((ROOT / "topics").glob("*/index.html")), SKILL / "template.html"]


def apply():
    status = 0
    for f in files():
        text = f.read_text(encoding="utf-8")
        m = BLOCK.search(text)
        if not m:
            print(f"NG: {f.relative_to(ROOT)}: THEME ブロックがありません")
            status = 1
            continue
        new = text[: m.start()] + THEME + text[m.end():]
        fav = favicon_block()
        fm = FAV_BLOCK.search(new)
        if fm:
            new = new[: fm.start()] + fav + new[fm.end():]
        else:
            new = new.replace("<title>", fav + "\n<title>", 1)
        if new != text:
            f.write_text(new, encoding="utf-8")
            print(f"更新: {f.relative_to(ROOT)}")
    return status


def check():
    errors = 0
    for f in files():
        rel = f.relative_to(ROOT)
        text = f.read_text(encoding="utf-8")
        m = BLOCK.search(text)
        if not m:
            print(f"NG: {rel}: THEME ブロックがありません")
            errors += 1
            continue
        if m.group(0) != THEME:
            print(f"NG: {rel}: THEME ブロックが theme.css と一致しません（python3 scripts/theme.py apply で同期）")
            errors += 1
        fm = FAV_BLOCK.search(text)
        if not fm:
            print(f"NG: {rel}: FAVICON ブロックがありません（python3 scripts/theme.py apply で追加）")
            errors += 1
        elif fm.group(0) != favicon_block():
            print(f"NG: {rel}: FAVICON ブロックが favicon.svg と一致しません（python3 scripts/theme.py apply で同期）")
            errors += 1
        outside = FAV_BLOCK.sub("", text[: m.start()] + text[m.end():])
        for line_no, line in enumerate(outside.splitlines(), 1):
            if HEX.search(line) and 'href="#' not in line:
                print(f"NG: {rel}: 色の直書き（var(--*) を使う）: {line.strip()[:70]}")
                errors += 1
            if RADIUS.search(line):
                print(f"NG: {rel}: border-radius の直書き（var(--r) など）: {line.strip()[:70]}")
                errors += 1
    return 1 if errors else 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    sys.exit({"apply": apply, "check": check}.get(cmd, lambda: (print(__doc__), 2)[1])())
