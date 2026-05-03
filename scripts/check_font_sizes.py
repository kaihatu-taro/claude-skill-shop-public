"""
note 画像生成スクリプト群の font サイズ違反チェッカー（再発防止）。

ルール:
  1280x720 画像で、find_jp_font(N) / find_font(..., size=N) の N が 24 未満なら違反。
  70歳の読者が一目で読めるサイズ未満は ¥3,980 有料記事のブランド毀損。

使い方:
  python scripts/check_font_sizes.py
  → 違反があれば exit code 1 で終了。CI/pre-commit に組み込み可能。

対象スクリプト:
  - generate_hybrid_illustrations.py（イラスト v4 用）
  - generate_hybrid_diagrams.py（図解 v2 用）
  - generate_evidence_based_cover.py（サムネ用）
  - その他、find_jp_font / find_font(size=) を呼ぶ全スクリプト
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"

# 70歳読者向け最低基準
MIN_SIZE = 24

# 対象スクリプト（明示）
TARGET_SCRIPTS = [
    "generate_hybrid_illustrations.py",
    "generate_hybrid_diagrams.py",
    "generate_evidence_based_cover.py",
    "compose_final_cover.py",
    "generate_note_illustrations_pillow.py",
    "regenerate_illustrations_explanatory.py",
    "generate_note_illustrations.py",
    "generate_note_diagrams.py",
    "make_cover_image_v1.py",
    "reoverlay_all_from_base.py",
]

# パターン:
#   find_jp_font(28)
#   find_font(..., size=28)
#   find_font("YuGothB.ttc", size=28)
PATTERNS = [
    re.compile(r"find_jp_font\(\s*(\d+)\s*\)"),
    re.compile(r"find_font\([^)]*?\bsize\s*=\s*(\d+)\s*\)"),
    re.compile(r"ImageFont\.truetype\([^)]*?,\s*(\d+)\s*\)"),
]


def check_script(path: Path) -> list[tuple[int, int, str]]:
    """
    スクリプト中の小さいフォント呼び出しを検出。

    Returns:
        違反一覧 [(行番号, サイズ, 行内容)]
    """
    if not path.exists():
        return []

    violations: list[tuple[int, int, str]] = []
    text = path.read_text(encoding="utf-8")
    for ln_no, line in enumerate(text.splitlines(), 1):
        # コメント行は除外
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        for pat in PATTERNS:
            for m in pat.finditer(line):
                size = int(m.group(1))
                if size < MIN_SIZE:
                    violations.append((ln_no, size, line.strip()))
    return violations


def main() -> int:
    print("=" * 60)
    print(f"フォントサイズ違反チェック（最低 {MIN_SIZE}px ・70歳向け）")
    print("=" * 60)

    total_violations = 0
    checked = 0
    for name in TARGET_SCRIPTS:
        p = SCRIPTS_DIR / name
        if not p.exists():
            print(f"  [SKIP] not found: {name}")
            continue
        checked += 1
        violations = check_script(p)
        if violations:
            print(f"\n  [NG] {name} ({len(violations)} violation(s)):")
            for ln, sz, body in violations:
                print(f"     line {ln}: size={sz}px  | {body[:80]}")
            total_violations += len(violations)
        else:
            print(f"  [OK] {name}")

    print("\n" + "=" * 60)
    print(f"検査済: {checked} ファイル  違反: {total_violations} 箇所")
    if total_violations == 0:
        print("結果: 全スクリプトが 24px 未満ゼロ ✅（70歳読者の可読性確保）")
        return 0
    else:
        print("結果: 違反あり ❌（生成前に修正してください）")
        return 1


if __name__ == "__main__":
    sys.exit(main())
