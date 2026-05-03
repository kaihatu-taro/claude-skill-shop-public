"""
note 原稿用「ハイブリッド説明型 図解 11枚」を生成。

戦略:
- AI生成（Replicate Flux 1.1 Pro）= ほっこり系背景・水彩風（テキストなし）
- Pillow オーバーレイ = タイトル・矢印・番号・ラベル（正確な日本語）

参照する黄金律:
- illustrations_v4 のキャラ世界観・ほっこりタッチ
- diagrams フォルダの構造（左右配置・矢印方向・ラベル位置）を継承
- 1図1メッセージ・矢印番号・限定パレット

対象 note: ありがとう3さん（70歳）向け
「Claude Code おはよう/おやすみ運用術 〜超初心者版〜」 ¥3,980
"""
from __future__ import annotations

import io
import math
import os
import sys
import time
from pathlib import Path

import httpx
import replicate
from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFilter, ImageFont

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ----------------------------- 環境 -----------------------------
load_dotenv("d:/ClaudeCode/video-kobo-rumi/.env")
TOKEN = os.environ.get("REPLICATE_API_TOKEN", "")
if not TOKEN:
    print("[ERROR] REPLICATE_API_TOKEN not set", file=sys.stderr)
    sys.exit(1)
os.environ["REPLICATE_API_TOKEN"] = TOKEN

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "output" / "note_images" / "diagrams_v2"
BASE_DIR = OUT_DIR / "base"
OUT_DIR.mkdir(parents=True, exist_ok=True)
BASE_DIR.mkdir(parents=True, exist_ok=True)

# ----------------------------- カラー -----------------------------
W, H = 1280, 720
CREAM = "#FDF5EF"
DARK = "#1A1A1A"
ORANGE = "#D97757"
ORANGE_LIGHT = "#F0B89A"
ORANGE_DARK = "#B85A3D"
GRAY = "#555555"
GRAY_LIGHT = "#BBBBBB"
BLUE = "#3A7CA3"
BLUE_LIGHT = "#A8C7DB"
GREEN = "#5B8C5A"
RED = "#C45A5A"
WHITE = "#FFFFFF"

FONT_BOLD = [
    "C:/Windows/Fonts/YuGothB.ttc",
    "C:/Windows/Fonts/meiryob.ttc",
    "C:/Windows/Fonts/msgothic.ttc",
]


def hex_to_rgba(hex_color: str, alpha: int = 255) -> tuple:
    """#RRGGBB を (r, g, b, a) のタプルに"""
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def safe_font_size(requested: int, minimum: int = 24) -> int:
    """フォントサイズが最低基準を下回らないよう強制（70歳読者が一目で読めるサイズ保証）"""
    return max(requested, minimum)


def find_jp_font(size: int) -> ImageFont.FreeTypeFont:
    # 70歳の読者が一目で読めるよう、24px 未満は 24px に底上げ
    size = safe_font_size(size, 24)
    for p in FONT_BOLD:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def text_w(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0]


def text_h(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[3] - bbox[1]


# ----------------------------- 共通スタイル -----------------------------
STYLE_SUFFIX = (
    " Soft Japanese watercolor illustration style, warm cream pastel background, "
    "limited palette of soft orange (#D97757), dark gray, and accent blue, "
    "kawaii heartwarming professional educational tone, gentle brush strokes, "
    "leaving generous empty space at top and bottom for text overlay. "
    "ABSOLUTELY NO TEXT, NO LETTERS, NO WORDS, NO ALPHABET, NO JAPANESE CHARACTERS, "
    "NO NUMBERS, NO SYMBOLS, NO WRITING, NO SIGNS, NO LABELS, NO LOGOS in the image at all. "
    "Pure visual illustration only. 16:9 aspect ratio."
)

ELDERLY_DESC = (
    "elderly 70-year-old Japanese man with white hair and one playful black wavy "
    "strand sticking up on his head, round glasses, soft blue cardigan, gentle "
    "warm smile, "
)
AI_DESC = (
    "friendly round orange anthropomorphic AI mascot character with simple cute face, "
)


# ----------------------------- 11枚の定義 -----------------------------
IMAGES = [
    # 1) 0.2 6アイテムアイコンセット
    {
        "id": "0_2_six_items",
        "ai_prompt": (
            "A wooden desk top scene viewed from above at a slight angle, with six "
            "soft watercolor objects arranged in a 3x2 grid: a small laptop computer, "
            "a steaming green tea cup with rising steam, a fluffy white cloud shape, "
            "a small blue square tile shape, a small lined notepad, and a small "
            "blooming flower in a tiny pot. Each object has its own clear space around it. "
            "Generous empty space at the top for a title."
            + STYLE_SUFFIX
        ),
        "title": "用意するもの 6つ",
        "subtitle": "これだけあれば始められます",
        "overlay_type": "six_items_grid",
        "overlay_labels": ["PC", "お茶", "GitHub", "VSCode", "メモ帳", "お花"],
    },
    # 2) 1.2 朝のシーケンス
    {
        "id": "1_2_morning_sequence",
        "ai_prompt": (
            f"A cozy morning scene by a sunny window. {ELDERLY_DESC}sitting peacefully "
            f"at a wooden desk holding a steaming green tea cup with a content smile. "
            f"Beside him a {AI_DESC}gently opening a glowing diary book with soft "
            f"light rays radiating outward. Soft warm morning sunrise light streaming "
            f"through the window. Centered composition, leaving LARGE empty space at "
            f"the BOTTOM for a 3-step flow card overlay."
            + STYLE_SUFFIX
        ),
        "title": "朝の流れ",
        "subtitle": "「おはよう」ひとことで自動的に進む",
        "overlay_type": "3_step_flow",
        "overlay_steps": [
            ("STEP 1", "「おはよう」", "あなたが言う", ORANGE),
            ("STEP 2", "日記を読む", "Claudeが思い出す", BLUE),
            ("STEP 3", "現在地が分かる", "続きから始められる", GREEN),
        ],
    },
    # 3) 1.3 夜の6つの自動処理
    {
        "id": "1_3_night_inforaph",
        "ai_prompt": (
            f"A peaceful night scene. {ELDERLY_DESC}in soft pajamas sitting calmly "
            f"at his desk in soft purple-blue moonlight, eyes gently closed with a "
            f"content smile. A {AI_DESC}floats above him with arms spread wide, gentle "
            f"magical glow surrounding it, soft stars and tiny floating sparkles drifting "
            f"around suggesting many automatic tasks happening. Centered composition with "
            f"generous space all around for a radial 6-item overlay. Soft moonlight."
            + STYLE_SUFFIX
        ),
        "title": "「おやすみ」で 6つ自動",
        "subtitle": "ひとことで全部やってくれる",
        "overlay_type": "radial_6_with_center",
        "overlay_center": "おやすみ",
        "overlay_items": [
            "メモリ更新",
            "会話を保存",
            "GitHubに保存",
            "今日の反省",
            "明日の予定",
            "おやすみなさい",
        ],
    },
    # 4) 3.3 別コミット概念
    {
        "id": "3_3_separate_commits",
        "ai_prompt": (
            f"A horizontal split scene. {ELDERLY_DESC}in the center looking at two "
            f"large wooden chest of drawers - one on the LEFT with overflowing messy "
            f"papers spilling out chaotically (looking troubled), one on the RIGHT "
            f"with neatly organized labeled drawers each containing tidy stacks (looking "
            f"satisfied). Soft cream watercolor background with subtle vertical divider. "
            f"Generous empty space at TOP and BOTTOM for headers and footer text."
            + STYLE_SUFFIX
        ),
        "title": "コミットは分けよう",
        "subtitle": "あとから探しやすくなる",
        "overlay_type": "left_right_compare",
        "overlay_left": {
            "header": "混ぜる ×",
            "color": RED,
            "box_title": "1つのコミット",
            "items": [
                "・ コードを直した",
                "・ メモを書いた",
                "・ 設定を変えた",
                "・ また別のコード",
                "・ メモも追加",
            ],
            "footer": "あとで分からなくなる…",
        },
        "overlay_right": {
            "header": "分ける ◎",
            "color": GREEN,
            "boxes": [
                ("コミット 1", ["・ コードを直した", "・ 設定を変えた"]),
                ("コミット 2", ["・ メモを書いた", "・ メモも追加"]),
            ],
        },
    },
    # 5) 3.6 git clone→おはよう 4コマ
    {
        "id": "3_6_4panel_flow",
        "ai_prompt": (
            f"A horizontal four-panel comic strip scene with soft rounded borders "
            f"between panels. PANEL 1: {ELDERLY_DESC}sitting at a new clean PC, hands "
            f"poised on keyboard, looking determined. PANEL 2: same man pointing to a "
            f"folder icon shape on screen, focused expression. PANEL 3: same man with "
            f"hands raised in soft cheer as a {AI_DESC}appears with a glow on the screen. "
            f"PANEL 4: same man smiling brightly with the AI mascot beside him, both "
            f"looking content. Soft cream watercolor background. Generous empty space "
            f"at the TOP for title and labels above each panel."
            + STYLE_SUFFIX
        ),
        "title": "別のPCで続きをする 4ステップ",
        "subtitle": "クローンして・移動して・起動・あいさつ",
        "overlay_type": "4_panel_top_labels",
        "overlay_panels": [
            ("①", "git clone"),
            ("②", "cd 移動"),
            ("③", "claude 起動"),
            ("④", "おはよう"),
        ],
    },
    # 6) 4.4 フォルダツリー
    {
        "id": "4_4_folder_tree",
        "ai_prompt": (
            f"A central composition showing a large softly glowing orange notebook "
            f"with a heart icon on its cover, opened in the middle of the scene with "
            f"gentle light radiating. Below it, four smaller blank paper cards arranged "
            f"in a row, connected to the central notebook by gentle curved branching "
            f"lines like a tree. {ELDERLY_DESC}standing on the right looking up at the "
            f"notebook with wonder and a soft smile, hand on chin. Soft cream watercolor "
            f"background. Generous empty space at TOP for title."
            + STYLE_SUFFIX
        ),
        "title": "メモリの樹形図",
        "subtitle": "MEMORY.md がぜんぶの入口",
        "overlay_type": "tree_root_branches",
        "overlay_root": "MEMORY.md",
        "overlay_root_sub": "（インデックス）",
        "overlay_branches": ["feedback", "project", "reference", "user"],
    },
    # 7) 5.1 三者間同期図 ★最重要
    {
        "id": "5_1_three_pc_sync",
        "ai_prompt": (
            f"Three soft watercolor scenes connected horizontally. LEFT: an elderly "
            f"Japanese man with white hair and round glasses sitting at a desktop PC "
            f"on an office desk with a coffee cup, gentle smile. CENTER (slightly "
            f"higher): a large fluffy white cloud floating in the sky, glowing softly "
            f"with a gentle inner light. RIGHT: the same elderly Japanese man at home, "
            f"sitting on a cozy sofa with a laptop on a low wooden table, with a "
            f"potted plant beside him. Soft curved waves connecting all three scenes. "
            f"Generous empty space at TOP for title and BOTTOM for labels and arrows."
            + STYLE_SUFFIX
        ),
        "title": "2台のPCをGitHubでつなぐ",
        "subtitle": "事務所PC ⇄ GitHub ⇄ 自宅PC",
        "overlay_type": "three_pc_sync",
        "overlay_left": "事務所PC",
        "overlay_center": "GitHub",
        "overlay_right": "自宅PC",
        "overlay_arrow_top": "push（保存）",
        "overlay_arrow_bottom": "pull（読込）",
    },
    # 8) 5.2 4メリットアイコン
    {
        "id": "5_2_four_merits",
        "ai_prompt": (
            f"A horizontal four-panel scene with soft rounded borders between panels. "
            f"PANEL 1: a large pink heart shape with a small house and PC inside "
            f"(symbolizing working anywhere). PANEL 2: a soft glowing shield with a "
            f"checkmark shape (symbolizing safety, no data loss). PANEL 3: a stack of "
            f"old paper records with sparkles (symbolizing past history). PANEL 4: two "
            f"smiling figures (an elderly man and a young woman) holding hands "
            f"(symbolizing family sharing). Soft cream watercolor background. "
            f"Generous empty space at TOP for title and BOTTOM for labels."
            + STYLE_SUFFIX
        ),
        "title": "GitHubの4つのうれしさ",
        "subtitle": "2台でつなぐと こんなに便利",
        "overlay_type": "4_merits_bottom",
        "overlay_merits": [
            "どこでも作業",
            "データ消失なし",
            "過去履歴",
            "家族と分担",
        ],
    },
    # 9) 5.3 git clone 4ステップ
    {
        "id": "5_3_git_clone_steps",
        "ai_prompt": (
            f"A horizontal four-panel comic strip with soft rounded panel dividers. "
            f"PANEL 1: {ELDERLY_DESC}gently creating a new folder on a desk, both "
            f"hands placing it down. PANEL 2: same man pointing at a glowing cloud "
            f"with download arrows flowing down to his PC. PANEL 3: same man pressing "
            f"a single key on a keyboard, soft glow. PANEL 4: same man with hands open "
            f"in a welcoming gesture, a {AI_DESC}beside him. Soft cream watercolor "
            f"background. Generous empty space at TOP for title and BOTTOM for step labels."
            + STYLE_SUFFIX
        ),
        "title": "別のPCで始める 4ステップ",
        "subtitle": "クローンして 起動するだけ",
        "overlay_type": "4_step_horizontal",
        "overlay_steps": [
            ("①", "フォルダ作成"),
            ("②", "git clone"),
            ("③", "load-memory.sh"),
            ("④", "claude 起動"),
        ],
    },
    # 10) 6.4 スクショキー説明
    {
        "id": "6_4_screenshot_keys",
        "ai_prompt": (
            f"A close-up softly-lit watercolor scene of {ELDERLY_DESC}'s gentle hands "
            f"resting on a clean keyboard, with three keys highlighted by soft glowing "
            f"outlines. The keyboard takes up the lower half of the image, viewed at a "
            f"slight angle. Above the keyboard, soft floating sparkles. Soft cream "
            f"watercolor background. Generous empty space at TOP for title and at the "
            f"position of the highlighted keys for key-name labels."
            + STYLE_SUFFIX
        ),
        "title": "画面を切り取る合言葉",
        "subtitle": "3つのキーを同時押し",
        "overlay_type": "screenshot_keys",
        "overlay_keys": ["Win", "Shift", "S"],
        "overlay_caption": "画面の一部を切り取れる",
    },
    # 11) 7.2 プロジェクト地図
    {
        "id": "7_2_project_map",
        "ai_prompt": (
            f"A soft watercolor map-like scene with a central wooden desk holding a "
            f"laptop, where {ELDERLY_DESC}sits smiling. Around the central desk, four "
            f"smaller blank folder shapes float in different positions (top-left, "
            f"top-right, bottom-left, bottom-right), each connected to the center by "
            f"gentle dotted curved paths. A {AI_DESC}floats near the center. Soft "
            f"cream watercolor background. Generous empty space at TOP for title and "
            f"around each folder for project labels."
            + STYLE_SUFFIX
        ),
        "title": "プロジェクトの地図",
        "subtitle": "中心にあなた・周りにフォルダ",
        "overlay_type": "project_map",
        "overlay_center": "あなたのPC",
        "overlay_projects": [
            "投資Rumi",
            "空き家Rumi",
            "動画工房",
            "claude-skill-shop",
        ],
    },
]


# ----------------------------- Replicate ベース生成 -----------------------------
def generate_base(item: dict) -> Path:
    out = BASE_DIR / f"{item['id']}_base.png"
    if out.exists() and out.stat().st_size > 10000:
        print(f"  [SKIP] base exists: {out.name}")
        return out

    print(f"  [Replicate] generating base for {item['id']}...")
    output = replicate.run(
        "black-forest-labs/flux-1.1-pro",
        input={
            "prompt": item["ai_prompt"],
            "aspect_ratio": "16:9",
            "output_format": "png",
            "output_quality": 95,
            "safety_tolerance": 2,
            "prompt_upsampling": True,
        },
    )

    if isinstance(output, list):
        url_or_file = output[0]
    else:
        url_or_file = output

    if hasattr(url_or_file, "read"):
        data = url_or_file.read()
    else:
        with httpx.Client(timeout=180) as client:
            resp = client.get(str(url_or_file))
            resp.raise_for_status()
            data = resp.content

    out.write_bytes(data)
    print(f"  [OK] saved: {out.name} ({len(data) // 1024} KB)")
    return out


# ----------------------------- 共通描画ヘルパー -----------------------------
def overlay_translucent_box(img, box, color=(255, 255, 255, 215), radius=20):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle(box, radius=radius, fill=color)
    base = img.convert("RGBA")
    base.alpha_composite(layer)
    return base.convert("RGB")


def draw_title_with_outline(draw, x, y, text, font, fill=DARK, stroke_w=4, stroke_fill="white"):
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_fill)


def draw_arrow(draw, x0, y0, x1, y1, color=ORANGE, width=8, head=14):
    draw.line([x0, y0, x1, y1], fill=color, width=width)
    angle = math.atan2(y1 - y0, x1 - x0)
    hx1 = x1 - head * math.cos(angle - math.pi / 6)
    hy1 = y1 - head * math.sin(angle - math.pi / 6)
    hx2 = x1 - head * math.cos(angle + math.pi / 6)
    hy2 = y1 - head * math.sin(angle + math.pi / 6)
    draw.polygon([(x1, y1), (hx1, hy1), (hx2, hy2)], fill=color)


def draw_translucent_rect(img, box, fill=(255, 255, 255, 230), outline=None, outline_w=4, radius=18):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle(box, radius=radius, fill=fill)
    if outline:
        ld.rounded_rectangle(box, radius=radius, outline=outline, width=outline_w)
    img.paste(layer, (0, 0), layer)


def add_title_block(img, item, band_h=110):
    """タイトル+サブタイトルを上部に半透明バンドで配置"""
    title = item.get("title", "")
    sub = item.get("subtitle", "")

    img2 = overlay_translucent_box(img, (0, 0, W, band_h), color=(255, 255, 255, 225), radius=0)
    img.paste(img2, (0, 0))
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(48)
    tw = text_w(draw, title, f_title)
    draw_title_with_outline(draw, (W - tw) // 2, 14, title, f_title, fill=DARK, stroke_w=2, stroke_fill="white")

    if sub:
        f_sub = find_jp_font(26)
        sw = text_w(draw, sub, f_sub)
        draw.text(((W - sw) // 2, 70), sub, font=f_sub, fill=GRAY)

    # アクセント線
    draw.rectangle([W // 2 - 60, band_h - 8, W // 2 + 60, band_h - 4], fill=ORANGE)


# ----------------------------- 1) 6アイテムグリッド -----------------------------
def add_six_items_grid(img, item):
    labels = item["overlay_labels"]
    draw = ImageDraw.Draw(img)
    cols, rows = 3, 2
    cell_w = W // cols
    top_offset = 130
    cell_h = (H - top_offset - 30) // rows

    for i, label in enumerate(labels):
        col = i % cols
        row = i // cols
        cx = col * cell_w + cell_w // 2
        # ラベルはセル下部
        cy = top_offset + row * cell_h + cell_h - 50

        f = find_jp_font(30)
        lw = text_w(draw, label, f)
        bw = lw + 50
        bh = 56
        bx = cx - bw // 2
        by = cy - bh // 2
        draw_translucent_rect(img, (bx, by, bx + bw, by + bh), fill=(255, 255, 255, 240), outline=ORANGE, outline_w=3, radius=14)
        draw_title_with_outline(draw, cx - lw // 2, by + (bh - text_h(draw, label, f)) // 2 - 4, label, f, fill=DARK, stroke_w=2, stroke_fill="white")


# ----------------------------- 2) 3ステップフロー（朝） -----------------------------
def add_3_step_flow(img, item):
    steps = item["overlay_steps"]  # [(STEP_n, label, sub, color)]
    draw = ImageDraw.Draw(img)
    n = len(steps)
    margin_x = 40
    gap = 24
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 200
    y = H - card_h - 30

    for i, (step, label, sub, color) in enumerate(steps):
        x = margin_x + i * (card_w + gap)
        draw_translucent_rect(img, (x, y, x + card_w, y + card_h), fill=(255, 255, 255, 235), outline=color, outline_w=4, radius=18)

        # STEPバッジ
        badge_w = 130
        badge_h = 48
        bx = x + 18
        by = y + 14
        draw_translucent_rect(img, (bx, by, bx + badge_w, by + badge_h), fill=hex_to_rgba(color), radius=14)
        f_step = find_jp_font(24)
        sw = text_w(draw, step, f_step)
        draw.text((bx + (badge_w - sw) // 2, by + (badge_h - text_h(draw, step, f_step)) // 2 - 2), step, font=f_step, fill="white")

        # 大ラベル
        f_label = find_jp_font(32)
        lw = text_w(draw, label, f_label)
        draw_title_with_outline(draw, x + (card_w - lw) // 2, y + 78, label, f_label, fill=DARK, stroke_w=2, stroke_fill="white")

        # サブ
        f_sub = find_jp_font(26)
        sw = text_w(draw, sub, f_sub)
        draw.text((x + (card_w - sw) // 2, y + 138), sub, font=f_sub, fill=GRAY)

        # 矢印
        if i < n - 1:
            ax0 = x + card_w + 2
            ax1 = x + card_w + gap - 2
            ay = y + card_h // 2
            draw_arrow(draw, ax0, ay, ax1, ay, color=ORANGE, width=8, head=14)


# ----------------------------- 3) 中央＋放射6項目（夜） -----------------------------
def add_radial_6_with_center(img, item):
    items = item["overlay_items"]
    center_text = item.get("overlay_center", "おやすみ")
    draw = ImageDraw.Draw(img)
    cx, cy = W // 2, H // 2 + 40
    cr = 80

    # 中央円
    draw_translucent_rect(img, (cx - cr, cy - cr, cx + cr, cy + cr), fill=hex_to_rgba(ORANGE), outline=DARK, outline_w=3, radius=cr)
    f_c = find_jp_font(32)
    tw = text_w(draw, center_text, f_c)
    draw_title_with_outline(draw, cx - tw // 2, cy - 22, center_text, f_c, fill="white", stroke_w=2, stroke_fill=ORANGE_DARK)
    f_zzz = find_jp_font(24)
    zw = text_w(draw, "Zzz", f_zzz)
    draw.text((cx - zw // 2, cy + 20), "Zzz", font=f_zzz, fill="white")

    radius = 240
    box_w, box_h = 240, 72
    palette = [BLUE, GREEN, ORANGE_DARK, "#9B59B6", "#E67E22", "#34495E"]

    for i, label in enumerate(items):
        ang = -math.pi / 2 + i * (2 * math.pi / 6)
        ix = cx + int(math.cos(ang) * radius)
        iy = cy + int(math.sin(ang) * radius)
        color = palette[i % len(palette)]

        # 線
        sx = cx + int(math.cos(ang) * (cr + 4))
        sy = cy + int(math.sin(ang) * (cr + 4))
        ex = cx + int(math.cos(ang) * (radius - box_w // 2 + 8))
        ey = cy + int(math.sin(ang) * (radius - box_h // 2 + 8))
        draw.line([sx, sy, ex, ey], fill=GRAY, width=3)

        # 箱
        x0 = ix - box_w // 2
        y0 = iy - box_h // 2
        x1 = ix + box_w // 2
        y1 = iy + box_h // 2
        draw_translucent_rect(img, (x0, y0, x1, y1), fill=(255, 255, 255, 245), outline=color, outline_w=3, radius=14)

        # 番号
        nbx = x0 + 8
        nby = y0 + 14
        draw.ellipse([nbx, nby, nbx + 44, nby + 44], fill=color, outline=DARK, width=2)
        f_num = find_jp_font(26)
        num = str(i + 1)
        nw = text_w(draw, num, f_num)
        draw.text((nbx + 22 - nw // 2, nby + 7), num, font=f_num, fill="white")

        # テキスト
        f = find_jp_font(24)
        lw = text_w(draw, label, f)
        text_zone_x = x0 + 60
        text_zone_w = box_w - 60
        draw.text((text_zone_x + (text_zone_w - lw) // 2, y0 + (box_h - text_h(draw, label, f)) // 2 - 2), label, font=f, fill=DARK)


# ----------------------------- 4) 左右比較（コミット） -----------------------------
def add_left_right_compare(img, item):
    left = item["overlay_left"]
    right = item["overlay_right"]
    draw = ImageDraw.Draw(img)

    col_w = 540
    gap = 36
    total = col_w * 2 + gap
    start_x = (W - total) // 2
    top_y = 130
    bot_y = H - 30

    # 左：混ぜる
    x0_l = start_x
    x1_l = start_x + col_w
    draw_translucent_rect(img, (x0_l, top_y, x1_l, bot_y), fill=(255, 255, 255, 235), outline=left["color"], outline_w=4, radius=20)

    # ヘッダ
    draw_translucent_rect(img, (x0_l, top_y, x1_l, top_y + 60), fill=hex_to_rgba(left["color"]), radius=20)
    f_h = find_jp_font(32)
    hw = text_w(draw, left["header"], f_h)
    draw_title_with_outline(draw, (x0_l + x1_l - hw) // 2, top_y + 12, left["header"], f_h, fill="white", stroke_w=2, stroke_fill=left["color"])

    # 内枠
    inner_y = top_y + 80
    inner_h = bot_y - inner_y - 60
    draw_translucent_rect(img, (x0_l + 24, inner_y, x1_l - 24, inner_y + inner_h), fill=(255, 245, 245, 240), outline=left["color"], outline_w=2, radius=12)

    f_box = find_jp_font(26)
    bw = text_w(draw, left["box_title"], f_box)
    draw.text((x0_l + (col_w - bw) // 2, inner_y + 14), left["box_title"], font=f_box, fill=left["color"])

    f_item = find_jp_font(24)
    for i, t in enumerate(left["items"]):
        draw.text((x0_l + 60, inner_y + 56 + i * 36), t, font=f_item, fill=DARK)

    f_foot = find_jp_font(24)
    fw = text_w(draw, left["footer"], f_foot)
    draw.text((x0_l + (col_w - fw) // 2, bot_y - 40), left["footer"], font=f_foot, fill=GRAY)

    # 右：分ける
    x0_r = start_x + col_w + gap
    x1_r = x0_r + col_w
    draw_translucent_rect(img, (x0_r, top_y, x1_r, bot_y), fill=(255, 255, 255, 235), outline=right["color"], outline_w=4, radius=20)

    draw_translucent_rect(img, (x0_r, top_y, x1_r, top_y + 60), fill=hex_to_rgba(right["color"]), radius=20)
    hw = text_w(draw, right["header"], f_h)
    draw_title_with_outline(draw, (x0_r + x1_r - hw) // 2, top_y + 14, right["header"], f_h, fill="white", stroke_w=2, stroke_fill=right["color"])

    box_y = top_y + 80
    each_h = (bot_y - box_y - 16) // 2
    for bi, (btitle, bitems) in enumerate(right["boxes"]):
        by = box_y + bi * (each_h + 8)
        draw_translucent_rect(img, (x0_r + 24, by, x1_r - 24, by + each_h - 8), fill=(240, 255, 240, 240), outline=right["color"], outline_w=2, radius=12)
        bw = text_w(draw, btitle, f_box)
        draw.text((x0_r + (col_w - bw) // 2, by + 12), btitle, font=f_box, fill=right["color"])
        for ii, t in enumerate(bitems):
            draw.text((x0_r + 60, by + 54 + ii * 36), t, font=f_item, fill=DARK)


# ----------------------------- 5) 4コマ（上ラベル） -----------------------------
def add_4_panel_top_labels(img, item):
    panels = item["overlay_panels"]
    draw = ImageDraw.Draw(img)
    n = len(panels)
    panel_w = W // n

    # 縦区切り線
    for i in range(1, n):
        draw.line([(panel_w * i, 130), (panel_w * i, H - 20)], fill=GRAY_LIGHT, width=2)

    # 各パネル上にラベル帯
    label_y = 130
    label_h = 90
    for i, (num, label) in enumerate(panels):
        cx = panel_w * i + panel_w // 2
        x0 = panel_w * i + 12
        x1 = panel_w * (i + 1) - 12
        draw_translucent_rect(img, (x0, label_y, x1, label_y + label_h), fill=(255, 255, 255, 235), outline=ORANGE, outline_w=3, radius=14)

        # 番号丸
        cr = 26
        ncx, ncy = x0 + cr + 10, label_y + label_h // 2
        draw.ellipse([ncx - cr, ncy - cr, ncx + cr, ncy + cr], fill=ORANGE, outline=DARK, width=2)
        f_num = find_jp_font(32)
        nw = text_w(draw, num, f_num)
        draw.text((ncx - nw // 2, ncy - 22), num, font=f_num, fill="white")

        # ラベル
        f = find_jp_font(26)
        lw = text_w(draw, label, f)
        text_x_start = ncx + cr + 10
        text_zone_w = x1 - text_x_start - 8
        draw.text((text_x_start + (text_zone_w - lw) // 2, label_y + (label_h - text_h(draw, label, f)) // 2 - 2), label, font=f, fill=DARK)


# ----------------------------- 6) 樹形図（root + 4枝） -----------------------------
def add_tree_root_branches(img, item):
    root = item["overlay_root"]
    root_sub = item.get("overlay_root_sub", "")
    branches = item["overlay_branches"]
    draw = ImageDraw.Draw(img)

    # rootラベル（中央上）
    f_r = find_jp_font(36)
    rw = text_w(draw, root, f_r)
    bw = rw + 80
    bh = 88
    bx = (W - bw) // 2
    by = 138
    draw_translucent_rect(img, (bx, by, bx + bw, by + bh), fill=(255, 255, 255, 245), outline=ORANGE, outline_w=4, radius=16)
    draw_title_with_outline(draw, bx + (bw - rw) // 2, by + 6, root, f_r, fill=ORANGE_DARK, stroke_w=2, stroke_fill="white")

    if root_sub:
        f_rs = find_jp_font(24)
        rsw = text_w(draw, root_sub, f_rs)
        draw.text((bx + (bw - rsw) // 2, by + 48), root_sub, font=f_rs, fill=GRAY)

    # 枝
    n = len(branches)
    margin_x = 60
    gap = 24
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 90
    cy = H - card_h - 50
    for i, label in enumerate(branches):
        x = margin_x + i * (card_w + gap)
        draw_translucent_rect(img, (x, cy, x + card_w, cy + card_h), fill=(255, 255, 255, 240), outline=BLUE, outline_w=3, radius=14)
        f = find_jp_font(26)
        lw = text_w(draw, label, f)
        draw_title_with_outline(draw, x + (card_w - lw) // 2, cy + (card_h - text_h(draw, label, f)) // 2 - 4, label, f, fill=DARK, stroke_w=2, stroke_fill="white")

        # 線（rootの下端→枝の上端）
        cx_branch = x + card_w // 2
        draw.line([W // 2, by + bh + 4, cx_branch, cy - 4], fill=ORANGE_LIGHT, width=3)


# ----------------------------- 7) 三者間PC同期図 ★最重要 -----------------------------
def add_three_pc_sync(img, item):
    left = item["overlay_left"]
    center = item["overlay_center"]
    right = item["overlay_right"]
    arrow_top = item.get("overlay_arrow_top", "")
    arrow_bottom = item.get("overlay_arrow_bottom", "")
    draw = ImageDraw.Draw(img)

    # 下部バンド（ラベル用）
    band_h = 130
    band_y = H - band_h - 10
    img2 = overlay_translucent_box(img, (0, band_y, W, H - 10), color=(255, 255, 255, 230), radius=0)
    img.paste(img2, (0, 0))
    draw = ImageDraw.Draw(img)

    # 3ラベル
    label_y = band_y + 40
    positions = [(W // 6, left, BLUE), (W // 2, center, ORANGE), (W * 5 // 6, right, BLUE)]
    f_label = find_jp_font(34)
    for cx, label, color in positions:
        lw = text_w(draw, label, f_label)
        # ラベルの背景丸
        bw = lw + 40
        bh = 56
        bx = cx - bw // 2
        bxy = label_y - 10
        draw_translucent_rect(img, (bx, bxy, bx + bw, bxy + bh), fill=(255, 255, 255, 250), outline=color, outline_w=3, radius=14)
        draw_title_with_outline(draw, cx - lw // 2, label_y, label, f_label, fill=color, stroke_w=2, stroke_fill="white")

    # 矢印（中盤に push/pull の双方向）
    # 矢印は背景上に描く（band より上）
    arrow_zone_y = band_y - 80

    # 左→中央 push
    ay_top = arrow_zone_y
    ay_bot = arrow_zone_y + 30
    x_l_start = W // 6 + 130
    x_l_end = W // 2 - 130
    # push（上向き矢印・左→中央）
    draw_arrow(draw, x_l_start, ay_top, x_l_end, ay_top, color=ORANGE, width=6, head=14)
    # pull（下向き矢印・中央→左）
    draw_arrow(draw, x_l_end, ay_bot, x_l_start, ay_bot, color=BLUE, width=6, head=14)

    # 中央→右 push
    x_r_start = W // 2 + 130
    x_r_end = W * 5 // 6 - 130
    draw_arrow(draw, x_r_end, ay_bot, x_r_start, ay_bot, color=BLUE, width=6, head=14)
    draw_arrow(draw, x_r_start, ay_top, x_r_end, ay_top, color=ORANGE, width=6, head=14)

    # 矢印ラベル
    if arrow_top:
        f_a = find_jp_font(24)
        lw = text_w(draw, arrow_top, f_a)
        # 左側上
        draw_title_with_outline(draw, (x_l_start + x_l_end) // 2 - lw // 2, ay_top - 36, arrow_top, f_a, fill=ORANGE_DARK, stroke_w=2, stroke_fill="white")
        # 右側上
        draw_title_with_outline(draw, (x_r_start + x_r_end) // 2 - lw // 2, ay_top - 36, arrow_top, f_a, fill=ORANGE_DARK, stroke_w=2, stroke_fill="white")

    if arrow_bottom:
        f_a = find_jp_font(24)
        lw = text_w(draw, arrow_bottom, f_a)
        draw_title_with_outline(draw, (x_l_start + x_l_end) // 2 - lw // 2, ay_bot + 28, arrow_bottom, f_a, fill=BLUE, stroke_w=2, stroke_fill="white")
        draw_title_with_outline(draw, (x_r_start + x_r_end) // 2 - lw // 2, ay_bot + 28, arrow_bottom, f_a, fill=BLUE, stroke_w=2, stroke_fill="white")


# ----------------------------- 8) 4メリット（下） -----------------------------
def add_4_merits_bottom(img, item):
    merits = item["overlay_merits"]
    draw = ImageDraw.Draw(img)
    n = len(merits)
    margin_x = 30
    gap = 16
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 110
    y = H - card_h - 24

    palette = [ORANGE, BLUE, GREEN, "#9B59B6"]
    for i, label in enumerate(merits):
        x = margin_x + i * (card_w + gap)
        color = palette[i % len(palette)]
        draw_translucent_rect(img, (x, y, x + card_w, y + card_h), fill=(255, 255, 255, 240), outline=color, outline_w=4, radius=16)

        # 番号
        cr = 26
        ncx, ncy = x + cr + 14, y + card_h // 2
        draw.ellipse([ncx - cr, ncy - cr, ncx + cr, ncy + cr], fill=color, outline=DARK, width=2)
        f_num = find_jp_font(28)
        num = str(i + 1)
        nw = text_w(draw, num, f_num)
        draw.text((ncx - nw // 2, ncy - 18), num, font=f_num, fill="white")

        # ラベル
        f = find_jp_font(26)
        lw = text_w(draw, label, f)
        text_x_start = ncx + cr + 8
        text_zone_w = card_w - (text_x_start - x) - 8
        draw.text((text_x_start + (text_zone_w - lw) // 2, y + (card_h - text_h(draw, label, f)) // 2 - 2), label, font=f, fill=DARK)


# ----------------------------- 9) 4ステップ横長 -----------------------------
def add_4_step_horizontal(img, item):
    steps = item["overlay_steps"]
    draw = ImageDraw.Draw(img)
    n = len(steps)
    margin_x = 30
    gap = 12
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 100
    y = H - card_h - 30

    for i, (num, label) in enumerate(steps):
        x = margin_x + i * (card_w + gap)
        accent = ORANGE if i % 2 == 0 else BLUE
        draw_translucent_rect(img, (x, y, x + card_w, y + card_h), fill=(255, 255, 255, 240), outline=accent, outline_w=4, radius=16)

        # 番号
        f_num = find_jp_font(40)
        nw = text_w(draw, num, f_num)
        draw_title_with_outline(draw, x + 16, y + 30, num, f_num, fill=accent, stroke_w=2, stroke_fill="white")

        # ラベル
        f = find_jp_font(26)
        lw = text_w(draw, label, f)
        text_x_start = x + 16 + nw + 14
        text_zone_w = card_w - (text_x_start - x) - 12
        draw.text((text_x_start + (text_zone_w - lw) // 2, y + (card_h - text_h(draw, label, f)) // 2 - 2), label, font=f, fill=DARK)

        # 矢印
        if i < n - 1:
            ax0 = x + card_w + 1
            ax1 = x + card_w + gap - 1
            ay = y + card_h // 2
            draw_arrow(draw, ax0, ay, ax1, ay, color=ORANGE, width=5, head=10)


# ----------------------------- 10) スクショキー説明 -----------------------------
def add_screenshot_keys(img, item):
    keys = item["overlay_keys"]
    caption = item.get("overlay_caption", "")
    draw = ImageDraw.Draw(img)

    # 中央にキー3つを「+」で並べる
    cy = H // 2 + 20
    n = len(keys)
    key_w = 180
    key_h = 110
    plus_w = 60
    total = key_w * n + plus_w * (n - 1)
    start_x = (W - total) // 2

    f_key = find_jp_font(40)
    f_plus = find_jp_font(56)
    for i, k in enumerate(keys):
        x = start_x + i * (key_w + plus_w)
        # キー
        draw_translucent_rect(img, (x, cy - key_h // 2, x + key_w, cy + key_h // 2), fill=(255, 255, 255, 250), outline=DARK, outline_w=4, radius=14)
        # キー上面（影）
        draw_translucent_rect(img, (x + 8, cy - key_h // 2 + 8, x + key_w - 8, cy - key_h // 2 + 24), fill=(220, 220, 220, 220), radius=6)
        kw = text_w(draw, k, f_key)
        draw_title_with_outline(draw, x + (key_w - kw) // 2, cy - text_h(draw, k, f_key) // 2 - 6, k, f_key, fill=DARK, stroke_w=2, stroke_fill="white")

        # +記号
        if i < n - 1:
            px = x + key_w + plus_w // 2
            pw = text_w(draw, "+", f_plus)
            draw_title_with_outline(draw, px - pw // 2, cy - 30, "+", f_plus, fill=ORANGE, stroke_w=3, stroke_fill="white")

    # キャプション
    if caption:
        f_cap = find_jp_font(28)
        cw = text_w(draw, caption, f_cap)
        cap_y = cy + key_h // 2 + 40
        draw_translucent_rect(img, ((W - cw) // 2 - 20, cap_y - 8, (W + cw) // 2 + 20, cap_y + text_h(draw, caption, f_cap) + 12), fill=(255, 245, 230, 240), outline=ORANGE, outline_w=2, radius=12)
        draw_title_with_outline(draw, (W - cw) // 2, cap_y, caption, f_cap, fill=DARK, stroke_w=2, stroke_fill="white")


# ----------------------------- 11) プロジェクト地図 -----------------------------
def add_project_map(img, item):
    center = item["overlay_center"]
    projects = item["overlay_projects"]
    draw = ImageDraw.Draw(img)

    cx, cy = W // 2, H // 2 + 20

    # 中央ラベル
    f_c = find_jp_font(28)
    cw = text_w(draw, center, f_c)
    bw = cw + 40
    bh = 56
    bx = cx - bw // 2
    by = cy - bh // 2
    draw_translucent_rect(img, (bx, by, bx + bw, by + bh), fill=hex_to_rgba(ORANGE), outline=DARK, outline_w=3, radius=16)
    draw_title_with_outline(draw, cx - cw // 2, cy - text_h(draw, center, f_c) // 2 - 4, center, f_c, fill="white", stroke_w=2, stroke_fill=ORANGE_DARK)

    # 4プロジェクト・四隅配置
    positions = [
        (W // 5, H // 2 - 80),       # 左上
        (W * 4 // 5, H // 2 - 80),   # 右上
        (W // 5, H * 4 // 5),        # 左下
        (W * 4 // 5, H * 4 // 5),    # 右下
    ]
    palette = [BLUE, GREEN, "#9B59B6", "#E67E22"]
    f = find_jp_font(24)
    for i, label in enumerate(projects[:4]):
        px, py = positions[i]
        color = palette[i % len(palette)]
        lw = text_w(draw, label, f)
        bw = lw + 40
        bh = 56
        bx = px - bw // 2
        by = py - bh // 2
        # 中央から線
        draw.line([cx, cy, px, py], fill=ORANGE_LIGHT, width=3)
        draw_translucent_rect(img, (bx, by, bx + bw, by + bh), fill=(255, 255, 255, 245), outline=color, outline_w=3, radius=14)
        draw_title_with_outline(draw, px - lw // 2, py - text_h(draw, label, f) // 2 - 4, label, f, fill=DARK, stroke_w=2, stroke_fill="white")


# ----------------------------- ディスパッチ -----------------------------
OVERLAY_DISPATCH = {
    "six_items_grid": add_six_items_grid,
    "3_step_flow": add_3_step_flow,
    "radial_6_with_center": add_radial_6_with_center,
    "left_right_compare": add_left_right_compare,
    "4_panel_top_labels": add_4_panel_top_labels,
    "tree_root_branches": add_tree_root_branches,
    "three_pc_sync": add_three_pc_sync,
    "4_merits_bottom": add_4_merits_bottom,
    "4_step_horizontal": add_4_step_horizontal,
    "screenshot_keys": add_screenshot_keys,
    "project_map": add_project_map,
}


def overlay_text_on_base(item: dict, base_path: Path) -> Path:
    img = Image.open(base_path).convert("RGB")
    img = img.resize((W, H), Image.Resampling.LANCZOS)

    add_title_block(img, item)
    fn = OVERLAY_DISPATCH.get(item.get("overlay_type"))
    if fn is not None:
        fn(img, item)

    out = OUT_DIR / f"{item['id']}.png"
    img.save(out, "PNG", optimize=True)
    return out


# ----------------------------- メイン -----------------------------
def main():
    print(f"[INFO] Output: {OUT_DIR}")
    print(f"[INFO] Base:   {BASE_DIR}")
    print(f"[INFO] Total {len(IMAGES)} images")
    print()

    results = []
    api_calls = 0
    for i, item in enumerate(IMAGES, 1):
        print(f"[{i:2d}/{len(IMAGES)}] {item['id']}")
        base_path = BASE_DIR / f"{item['id']}_base.png"
        need_api = not (base_path.exists() and base_path.stat().st_size > 10000)
        try:
            base = generate_base(item)
            if need_api:
                api_calls += 1
            out = overlay_text_on_base(item, base)
            results.append((item["id"], out, True))
            print(f"  -> {out.name}")
        except Exception as e:
            print(f"  [ERROR] {e}")
            import traceback
            traceback.print_exc()
            results.append((item["id"], None, False))

        # レート制限：実際にAPI叩いた時のみ間隔
        if i < len(IMAGES) and need_api:
            time.sleep(11)

    print()
    print("=" * 60)
    ok = sum(1 for _, _, s in results if s)
    print(f"[DONE] {ok}/{len(results)} images generated")
    print(f"[COST] Replicate API calls: {api_calls} x $0.04 = ${api_calls * 0.04:.2f}")
    for rid, p, s in results:
        mark = "[OK]" if s else "[FAIL]"
        print(f"  {mark} {rid}")


if __name__ == "__main__":
    main()
