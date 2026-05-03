"""
note 完成原稿を HTML化してブラウザで見られるようにする。
"""
from __future__ import annotations
import sys
from pathlib import Path

import markdown

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "output" / "note_001a_ohayou_oyasumi_beginner_with_images_protected.md"
DST = ROOT / "output" / "note完成原稿プレビュー.html"

CSS = """
<style>
body {
  font-family: 'Yu Gothic', 'Meiryo', 'MS Gothic', sans-serif;
  max-width: 800px;
  margin: 0 auto;
  padding: 40px 30px;
  background: #FDF5EF;
  color: #1A1A1A;
  font-size: 18px;
  line-height: 1.85;
}
h1 {
  border-bottom: 4px solid #D97757;
  padding-bottom: 12px;
  font-size: 32px;
  margin-top: 50px;
  color: #1A1A1A;
}
h2 {
  border-left: 6px solid #D97757;
  padding-left: 16px;
  font-size: 26px;
  margin-top: 36px;
  color: #1A1A1A;
}
h3 {
  font-size: 22px;
  color: #555;
  margin-top: 28px;
}
img {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
  margin: 20px 0;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}
blockquote {
  border-left: 4px solid #D97757;
  background: #FFF8DC;
  padding: 12px 20px;
  margin: 20px 0;
  border-radius: 4px;
}
code {
  background: #f0e8df;
  padding: 2px 8px;
  border-radius: 4px;
  font-family: 'Consolas', monospace;
  font-size: 16px;
}
pre {
  background: #2d2d2d;
  color: #f8f8f2;
  padding: 16px 20px;
  border-radius: 8px;
  overflow-x: auto;
  font-size: 15px;
}
pre code {
  background: transparent;
  color: inherit;
  padding: 0;
}
table {
  border-collapse: collapse;
  width: 100%;
  margin: 20px 0;
}
th, td {
  border: 1px solid #ddd;
  padding: 10px 14px;
  text-align: left;
}
th {
  background: #D97757;
  color: white;
}
hr {
  border: none;
  border-top: 2px dashed #ccc;
  margin: 40px 0;
}
.notice-banner {
  background: #FFF8DC;
  border: 3px solid #D97757;
  padding: 16px 20px;
  border-radius: 8px;
  font-size: 16px;
  margin-bottom: 30px;
}
</style>
"""

HTML_HEAD = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<title>note 完成原稿プレビュー - ありがとう3</title>
""" + CSS + """
</head>
<body>
<div class="notice-banner">
  📖 <b>note 完成原稿プレビュー</b><br>
  ※ note にコピペした時の見え方とほぼ同じです。<br>
  ※ ¥3,980 / 約20,000字 / 25枚の画像入り / 5層コピー対策済
</div>
"""

HTML_TAIL = "</body></html>"


def main():
    if not SRC.exists():
        print(f"[ERROR] {SRC} が見つかりません")
        sys.exit(1)

    text = SRC.read_text(encoding="utf-8")

    html_body = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "nl2br"],
    )

    full_html = HTML_HEAD + html_body + HTML_TAIL

    DST.write_text(full_html, encoding="utf-8")
    print(f"[OK] {DST}")
    print(f"     サイズ: {DST.stat().st_size / 1024:.1f} KB")
    print(f"     入力: {SRC.name}")
    print(f"     入力サイズ: {SRC.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
