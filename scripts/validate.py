#!/usr/bin/env python3
"""
リポジトリ品質チェックツール（外部ライブラリ依存ゼロ・Python 3 標準ライブラリのみ）

検証内容:
  1. HTML 基本構造・アクセシビリティ・JSON-LD・相対アセットパス検証
  2. JSON ファイル構文検証（webmanifest / vercel.json / JSON-LD 実例）
  3. XML / SVG ファイル構文検証（sitemap.xml / icon.svg）
  4. JavaScript 構文検証（node が利用可能な場合）
  5. Markdown 内部リンク切れ検証

使い方:
  python3 scripts/validate.py
"""

from __future__ import annotations

import glob
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HtmlAuditor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.has_lang = False
        self.has_charset_utf8 = False
        self.has_viewport = False
        self.in_title = False
        self.title_text = ""
        self.has_main = False
        self.h1_count = 0
        self.img_missing_alt = 0
        self.in_jsonld = False
        self.current_jsonld = ""
        self.jsonld_blocks: list[str] = []
        self.local_refs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if tag == "html" and attr_map.get("lang", "").strip():
            self.has_lang = True
        elif tag == "meta":
            if attr_map.get("charset", "").lower() == "utf-8":
                self.has_charset_utf8 = True
            if attr_map.get("name", "").lower() == "viewport" and attr_map.get("content", "").strip():
                self.has_viewport = True
        elif tag == "title":
            self.in_title = True
        elif tag == "main":
            self.has_main = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "img":
            if "alt" not in attr_map:
                self.img_missing_alt += 1
        elif tag == "script":
            if attr_map.get("type", "").lower() == "application/ld+json":
                self.in_jsonld = True
                self.current_jsonld = ""
            src = attr_map.get("src", "").strip()
            if src.startswith(("./", "../")):
                self.local_refs.append(src)
        elif tag == "link":
            href = attr_map.get("href", "").strip()
            if href.startswith(("./", "../")):
                self.local_refs.append(href)
        elif tag == "a":
            href = attr_map.get("href", "").strip()
            if href.startswith(("./", "../")):
                self.local_refs.append(href)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self.in_jsonld:
            self.in_jsonld = False
            self.jsonld_blocks.append(self.current_jsonld)

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text += data
        if self.in_jsonld:
            self.current_jsonld += data


def check_html(errors: list[str]) -> int:
    html_files = sorted(
        glob.glob(str(ROOT / "template" / "*.html"))
        + glob.glob(str(ROOT / "examples" / "pages" / "*.html"))
    )
    for path_str in html_files:
        path = Path(path_str)
        rel = path.relative_to(ROOT)
        content = path.read_text(encoding="utf-8")

        if not content.lstrip().lower().startswith("<!doctype html>"):
            errors.append(f"[HTML] {rel}: <!DOCTYPE html> が先頭にありません")

        auditor = HtmlAuditor()
        auditor.feed(content)

        if not auditor.has_lang:
            errors.append(f"[HTML] {rel}: <html lang=\"...\"> が指定されていません")
        if not auditor.has_charset_utf8:
            errors.append(f"[HTML] {rel}: <meta charset=\"utf-8\"> が見つかりません")
        if not auditor.has_viewport:
            errors.append(f"[HTML] {rel}: <meta name=\"viewport\"> が見つかりません")
        if not auditor.title_text.strip():
            errors.append(f"[HTML] {rel}: <title> が空です")
        if not auditor.has_main:
            errors.append(f"[HTML] {rel}: <main> ランドマークが見つかりません")
        if auditor.h1_count != 1:
            errors.append(f"[HTML] {rel}: <h1> は1ページ1つを推奨（現在 {auditor.h1_count} 個）")
        if auditor.img_missing_alt > 0:
            errors.append(f"[HTML] {rel}: alt 属性のない <img> が {auditor.img_missing_alt} 件あります")

        for idx, block in enumerate(auditor.jsonld_blocks, start=1):
            try:
                json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"[JSON-LD] {rel} (block #{idx}): JSON 構文エラー: {exc}")

        for ref in auditor.local_refs:
            target = ref.split("#")[0].split("?")[0]
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"[HTML Ref] {rel}: 参照先が存在しません -> {ref}")

    return len(html_files)


def check_json(errors: list[str]) -> int:
    json_files = [
        ROOT / "template" / "site.webmanifest",
        ROOT / "template" / "server" / "vercel.json",
    ] + [Path(p) for p in sorted(glob.glob(str(ROOT / "examples" / "structured-data" / "*.json")))]

    for path in json_files:
        rel = path.relative_to(ROOT)
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"[JSON] {rel}: {exc}")

    return len(json_files)


def check_xml(errors: list[str]) -> int:
    xml_files = [
        ROOT / "template" / "sitemap.xml",
        ROOT / "template" / "assets" / "img" / "icon.svg",
    ]
    for path in xml_files:
        rel = path.relative_to(ROOT)
        try:
            ET.parse(path)
        except Exception as exc:
            errors.append(f"[XML] {rel}: {exc}")

    return len(xml_files)


def check_js(errors: list[str]) -> int:
    js_files = [Path(p) for p in sorted(glob.glob(str(ROOT / "template" / "assets" / "js" / "*.js")))]
    node_bin = shutil.which("node")
    if not node_bin:
        return 0
    for path in js_files:
        rel = path.relative_to(ROOT)
        proc = subprocess.run([node_bin, "--check", str(path)], capture_output=True, text=True)
        if proc.returncode != 0:
            errors.append(f"[JS] {rel}: {proc.stderr.strip()}")
    return len(js_files)


def check_markdown_links(errors: list[str]) -> tuple[int, int]:
    md_files = (
        [ROOT / "README.md"]
        + [Path(p) for p in sorted(glob.glob(str(ROOT / "docs" / "*.md")))]
        + [Path(p) for p in sorted(glob.glob(str(ROOT / "template" / "**" / "*.md"), recursive=True))]
        + [Path(p) for p in sorted(glob.glob(str(ROOT / "examples" / "**" / "*.md"), recursive=True))]
    )
    link_count = 0
    for path in md_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
            href = match.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = href.split("#")[0]
            if not target:
                continue
            link_count += 1
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"[MD Link] {rel}: リンク切れ -> {href}")
    return len(md_files), link_count


def main() -> int:
    errors: list[str] = []

    html_n = check_html(errors)
    json_n = check_json(errors)
    xml_n = check_xml(errors)
    js_n = check_js(errors)
    md_n, link_n = check_markdown_links(errors)

    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"Validation PASSED: "
        f"HTML({html_n}), JSON({json_n}), XML/SVG({xml_n}), JS({js_n}), "
        f"Markdown({md_n} files / {link_n} internal links)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
