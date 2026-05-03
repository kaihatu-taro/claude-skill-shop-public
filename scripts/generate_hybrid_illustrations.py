"""
note 原稿用「ハイブリッド説明型イラスト 13枚」を生成。

戦略:
- AI生成（Replicate Flux 1.1 Pro）= ほっこり系キャラ絵・水彩風（テキストなし）
- Pillow オーバーレイ = タイトル・サブタイトル・矢印・番号・ステップカード（正確な日本語）

参照する黄金律:
- 既存 illustrations(v1/v3) のキャラ世界観を踏襲（白髪のシニア+オレンジAI）
- diagrams フォルダの Pillow テキスト品質（Yu Gothic Bold + 縁取り）
- Agent #5 章扉黄金律 + Agent #9 メタファー黄金律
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
OUT_DIR = ROOT / "output" / "note_images" / "illustrations_v4"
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
    " Soft Japanese watercolor illustration style, warm cream background, "
    "limited palette of soft orange (#D97757), dark gray, and accent blue, "
    "kawaii heartwarming professional educational tone, gentle brush strokes, "
    "leaving generous empty space at top and bottom for text overlay. "
    "ABSOLUTELY NO TEXT, NO LETTERS, NO WORDS, NO ALPHABET, NO JAPANESE CHARACTERS, "
    "NO NUMBERS, NO SYMBOLS, NO WRITING, NO SIGNS in the image at all. "
    "Pure visual illustration only. 16:9 aspect ratio."
)

# ----------------------------- 13枚の定義 -----------------------------
IMAGES = [
    {
        "id": "00_what_is_claude_code",
        "ai_prompt": (
            "An elderly 70-year-old Japanese man with white hair and one playful "
            "black wavy strand sticking up on his head, round glasses, soft blue "
            "cardigan, sitting at a wooden desk smiling gently. Beside him a friendly "
            "round orange anthropomorphic AI mascot character is reaching out helpfully. "
            "A glowing soft laptop in front. Floating gentle gear and code-stream "
            "shapes around them as decorative elements (no readable text). "
            "Composition centered, generous empty space at TOP and BOTTOM."
            + STYLE_SUFFIX
        ),
        "title": "Claude Codeとは？",
        "subtitle": "あなたの言葉をコードに変える4ステップ",
        "overlay_type": "4_step_flow",
        "overlay_steps": [
            ("1", "話しかける", "「○○して」"),
            ("2", "AIが考える", "Claudeが解釈"),
            ("3", "コードを書く", "プログラム生成"),
            ("4", "PCで動く", "結果が出る"),
        ],
    },
    {
        "id": "01_human_vs_claude",
        "ai_prompt": (
            "Side-by-side split composition with a vertical soft divider in the middle. "
            "LEFT SIDE: a tired exhausted human secretary surrounded by tall stacks of "
            "paperwork, scattered phones, looking overwhelmed, dim cool tones. "
            "RIGHT SIDE: the same elderly Japanese man with white hair sitting calmly "
            "at a clean tidy desk, with a small friendly orange AI mascot helping him, "
            "warm bright tones, peaceful atmosphere. "
            "Composition leaves clear empty space at the TOP for a title."
            + STYLE_SUFFIX
        ),
        "title": "人間の助手 vs Claude",
        "subtitle": "疲弊する手作業 から ほっこり自動化 へ",
        "overlay_type": "left_right_label",
        "overlay_left": ("人間の助手", "つかれる・忘れる", RED),
        "overlay_right": ("Claude", "つかれない・忘れない", GREEN),
    },
    {
        "id": "10_morning_evening",
        "ai_prompt": (
            "Two-panel watercolor scene divided by a soft vertical line. "
            "LEFT PANEL: morning scene, soft yellow sunrise light, the same elderly "
            "Japanese man with white hair holding a steaming teacup, smiling gently, "
            "small orange AI mascot waving good morning beside him. Sun icon shape in sky. "
            "RIGHT PANEL: evening scene, soft purple twilight, the same man in pajamas "
            "yawning peacefully, the orange AI mascot tucking him in, moon and stars in sky. "
            "Generous empty space at TOP for title."
            + STYLE_SUFFIX
        ),
        "title": "おはよう と おやすみ",
        "subtitle": "1日2回の合言葉で全部おまかせ",
        "overlay_type": "morning_evening",
        "overlay_morning": ("朝", "おはよう", "今日の続きを思い出す"),
        "overlay_evening": ("夜", "おやすみ", "今日の作業をぜんぶ保存"),
    },
    {
        "id": "14_memory_loss",
        "ai_prompt": (
            "Three figures in a horizontal sequence on warm cream background. "
            "LEFT: faded translucent silhouette of the same elderly Japanese man "
            "with white hair holding question marks, looking confused (representing "
            "past self forgetting). MIDDLE: a glowing orange notebook with a heart "
            "icon, gentle light rays radiating outward (representing memory). "
            "RIGHT: the same elderly man fully visible, smiling brightly, hand on "
            "chin nodding confidently (representing present self remembering). "
            "Empty space at top for title, gentle connecting flow between figures."
            + STYLE_SUFFIX
        ),
        "title": "なぜAIは忘れるのか",
        "subtitle": "MEMORY.md があれば思い出せる",
        "overlay_type": "3_node_flow",
        "overlay_nodes": [
            ("3ヶ月前の自分", "全部わすれた", GRAY),
            ("MEMORY.md", "思い出ノート", ORANGE),
            ("今の自分", "ぜんぶ思い出す", GREEN),
        ],
    },
    {
        "id": "20_morning_command_flow",
        "ai_prompt": (
            "The elderly Japanese man with white hair and round glasses sitting at "
            "his desk in soft morning light, holding a steaming teacup with a content "
            "smile. Beside him the orange AI mascot is opening a glowing diary book "
            "with light rays. Soft sunrise through window. "
            "Centered composition, leave LARGE empty space at the BOTTOM for a "
            "4-step flow card overlay."
            + STYLE_SUFFIX
        ),
        "title": "朝のコマンド・4ステップ",
        "subtitle": "「おはよう」ひとことで自動的に進む",
        "overlay_type": "4_step_flow",
        "overlay_steps": [
            ("1", "メモリ読込", "load-memory.sh"),
            ("2", "GitHub同期", "git pull"),
            ("3", "前回要点", "session-*.md"),
            ("4", "次の作業", "案内が出る"),
        ],
    },
    {
        "id": "30_night_six_actions",
        "ai_prompt": (
            "The elderly Japanese man with white hair in his pajamas, sitting "
            "peacefully in soft moonlight at his desk, eyes gently closed, smiling. "
            "The orange AI mascot floats above him with arms spread wide, a gentle "
            "magical glow surrounding it, soft stars and tiny floating sparkles "
            "drifting around (suggesting many automatic tasks happening). "
            "Centered composition with man slightly to LEFT, leave empty space "
            "on the RIGHT and BOTTOM for radial overlay."
            + STYLE_SUFFIX
        ),
        "title": "夜の6つの自動処理",
        "subtitle": "「おやすみ」ひとことで全部やってくれる",
        "overlay_type": "radial_6",
        "overlay_items": [
            "今日のメモ追記",
            "会話要点を保存",
            "進捗ファイル更新",
            "GitHubに送る",
            "他PCへ橋渡し",
            "明日の準備",
        ],
    },
    {
        "id": "40_memory_index_tree",
        "ai_prompt": (
            "A large central glowing orange notebook with a heart icon on its cover, "
            "softly radiating light. Below and around it, smaller paper cards "
            "(blank, no text) connected by gentle curved lines like a tree branching "
            "downward. Soft cream watercolor background. The elderly Japanese man "
            "with white hair stands to the right looking up at the notebook with "
            "wonder and a soft smile, hand on chin. "
            "Centered tree composition, generous empty space at TOP for title."
            + STYLE_SUFFIX
        ),
        "title": "メモリ index の樹形図",
        "subtitle": "MEMORY.md が全部の入口",
        "overlay_type": "tree_labels",
        "overlay_root": "MEMORY.md",
        "overlay_branches": [
            "project_xxx.md",
            "session-2026-05-03.md",
            "feedback_xxx.md",
            "research_xxx.md",
        ],
    },
    {
        "id": "50_pc_sync_three_node",
        "ai_prompt": (
            "Three soft watercolor scenes connected. LEFT: a desktop PC on an office "
            "desk with a small orange AI mascot beside it. CENTER (slightly higher): "
            "a large fluffy white cloud with a gentle GitHub-cat silhouette inside, "
            "glowing softly. RIGHT: a laptop on a cozy home table with the same orange "
            "AI mascot. The elderly Japanese man's friendly silhouette appears subtly "
            "between the scenes. Curved soft connecting waves between all three. "
            "Generous empty space at TOP for title and BOTTOM for labels."
            + STYLE_SUFFIX
        ),
        "title": "2台のPC × GitHub の三角",
        "subtitle": "事務所PC ⇄ GitHub ⇄ 自宅PC",
        "overlay_type": "3_node_pc_sync",
        "overlay_left": "事務所PC",
        "overlay_center": "GitHub",
        "overlay_right": "自宅PC",
    },
    {
        "id": "60_trouble_to_solve",
        "ai_prompt": (
            "A horizontal 3-stage transformation scene. LEFT: the elderly Japanese "
            "man with white hair holding his head, looking troubled, with a small "
            "thunder cloud above him (in pure shape, no text). MIDDLE: he is showing "
            "a sheet of paper to the friendly orange AI mascot who is listening "
            "intently. RIGHT: he is smiling brightly with a gentle sparkle of relief, "
            "the AI mascot beside him giving a thumbs up. Soft cream background. "
            "Empty space at TOP for title."
            + STYLE_SUFFIX
        ),
        "title": "困った！ から 解決！ まで",
        "subtitle": "3ステップで必ず抜け出せる",
        "overlay_type": "3_step_arrow",
        "overlay_steps": [
            ("1", "困った", "状況をメモ"),
            ("2", "見せる", "AIに状況共有"),
            ("3", "解決", "次の手が見える"),
        ],
    },
    {
        "id": "64_three_step_panel",
        "ai_prompt": (
            "A horizontal three-panel comic strip with soft rounded borders between "
            "panels. PANEL 1: the elderly Japanese man pours green tea into a teacup, "
            "calm composed face, soft steam rising. PANEL 2: same man gently pressing "
            "a key on his keyboard with both hands, soft light from screen, focused "
            "expression. PANEL 3: same man showing his laptop screen to a friendly "
            "orange AI mascot, both nodding in understanding. Soft cream background, "
            "watercolor style. Empty space at TOP for title and labels above each panel."
            + STYLE_SUFFIX
        ),
        "title": "困ったときの3コマ",
        "subtitle": "あわてず・写して・見せる",
        "overlay_type": "3_panel",
        "overlay_panels": [
            ("①", "お茶を一口"),
            ("②", "スクショを撮る"),
            ("③", "AIに見せる"),
        ],
    },
    {
        "id": "70_growth_progression",
        "ai_prompt": (
            "A horizontal growth sequence on soft cream background. LEFT: the elderly "
            "Japanese man holding one small glowing seed in his palm with curiosity. "
            "MIDDLE: same man with two small sprouting plants on his desk. RIGHT: same "
            "man with a happy smile surrounded by several flourishing plants and small "
            "open notebooks floating around him, the orange AI mascot beside him cheering. "
            "Soft sunlight, watercolor style. Empty space at TOP and BOTTOM."
            + STYLE_SUFFIX
        ),
        "title": "1つから複数へ・成長の道",
        "subtitle": "1プロジェクトから始めて広げる",
        "overlay_type": "3_step_arrow",
        "overlay_steps": [
            ("1", "1つ目", "まず慣れる"),
            ("2", "2つ目", "コピーで増やす"),
            ("3", "複数", "毎日の仕事に"),
        ],
    },
    {
        "id": "73_weekly_loop",
        "ai_prompt": (
            "A circular composition on soft cream background. In the center stands "
            "the elderly Japanese man with white hair smiling gently, the friendly "
            "orange AI mascot beside him. Around them, seven soft watercolor scene "
            "vignettes are arranged in a gentle circle (a teacup, a moon, a sun, a "
            "notebook, a laptop, a cloud, stars) — all blank with no text. Subtle "
            "circular connecting flow lines between them. Empty space at TOP corners."
            + STYLE_SUFFIX
        ),
        "title": "週間ループ・7日サイクル",
        "subtitle": "おはよう と おやすみ をくり返す",
        "overlay_type": "weekly_loop",
        "overlay_days": ["月", "火", "水", "木", "金", "土", "日"],
    },
    {
        "id": "99_seed_to_tree",
        "ai_prompt": (
            "A horizontal 5-stage growth sequence on soft cream background, gentle "
            "watercolor style. STAGE 1: a tiny seed in soft soil. STAGE 2: a small "
            "green sprout. STAGE 3: a young plant with leaves. STAGE 4: a small tree "
            "with pink and white flowers. STAGE 5: a magnificent large tree in full "
            "bloom. Beneath the final tree, the elderly Japanese man with white hair "
            "smiles peacefully looking up, the orange AI mascot beside him. Soft "
            "morning light. Empty space at TOP for title."
            + STYLE_SUFFIX
        ),
        "title": "種から大樹へ・あなたの成長",
        "subtitle": "今日まいた種は必ず大きく育つ",
        "overlay_type": "5_stage_growth",
        "overlay_stages": [
            ("①", "種"),
            ("②", "芽"),
            ("③", "若木"),
            ("④", "花"),
            ("⑤", "大樹"),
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
def draw_translucent_band(draw, box, fill_rgba=(255, 255, 255, 200)):
    # PIL の draw に直接 RGBA は載らないので、上にレイヤを paste することで実現
    pass


def overlay_translucent_box(img, box, color=(255, 255, 255, 215), radius=20):
    """半透明の角丸矩形を画像に重ねる（テキスト下の背景）"""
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


def draw_step_card(img, draw, x, y, w, h, num, label, sub, accent=ORANGE):
    """1つのステップカード（番号丸+ラベル+説明）を描画。戻り値なし"""
    # 半透明背景
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((x, y, x + w, y + h), radius=18, fill=(255, 255, 255, 230))
    ld.rounded_rectangle((x, y, x + w, y + h), radius=18, outline=accent, width=4)
    img.paste(layer, (0, 0), layer)

    # 番号丸
    cr = 28
    cx, cy = x + cr + 12, y + cr + 10
    draw.ellipse((cx - cr, cy - cr, cx + cr, cy + cr), fill=accent, outline=DARK, width=2)
    f_num = find_jp_font(36)
    nw = text_w(draw, num, f_num)
    draw.text((cx - nw // 2, cy - 22), num, font=f_num, fill="white")

    # ラベル
    f_label = find_jp_font(28)
    draw.text((x + 16, y + h // 2 - 8), label, font=f_label, fill=DARK)

    # サブ
    f_sub = find_jp_font(24)
    draw.text((x + 16, y + h - 40), sub, font=f_sub, fill=GRAY)


# ----------------------------- オーバーレイ・各タイプ -----------------------------
def add_title_block(img, item):
    """タイトル+サブタイトルを上部に半透明バンドで配置"""
    draw = ImageDraw.Draw(img)
    title = item.get("title", "")
    sub = item.get("subtitle", "")

    # 上部半透明白バンド
    band_h = 130 if sub else 100
    img2 = overlay_translucent_box(img, (0, 0, W, band_h), color=(255, 255, 255, 220), radius=0)
    # 元画像をそのまま差し替え
    img.paste(img2, (0, 0))
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(54)
    tw = text_w(draw, title, f_title)
    draw_title_with_outline(draw, (W - tw) // 2, 18, title, f_title, fill=DARK, stroke_w=3, stroke_fill="white")

    if sub:
        f_sub = find_jp_font(26)
        sw = text_w(draw, sub, f_sub)
        draw_title_with_outline(draw, (W - sw) // 2, 82, sub, f_sub, fill=GRAY, stroke_w=2, stroke_fill="white")


def add_4step_flow(img, item):
    """下部に4ステップカードを横並びに配置"""
    steps = item["overlay_steps"]
    n = len(steps)
    margin_x = 30
    gap = 16
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 160
    y = H - card_h - 24

    draw = ImageDraw.Draw(img)
    for i, (num, label, sub) in enumerate(steps):
        x = margin_x + i * (card_w + gap)
        accent = ORANGE if i % 2 == 0 else BLUE
        draw_step_card(img, draw, x, y, card_w, card_h, num, label, sub, accent)
        # 矢印（最後以外）
        if i < n - 1:
            ax0 = x + card_w + 2
            ax1 = x + card_w + gap - 2
            ay = y + card_h // 2
            draw_arrow(draw, ax0, ay, ax1, ay, color=ORANGE, width=6, head=10)


def add_left_right_label(img, item):
    """左右比較ラベルを下部に大きく"""
    left = item["overlay_left"]
    right = item["overlay_right"]
    draw = ImageDraw.Draw(img)

    band_y = H - 130
    img2 = overlay_translucent_box(img, (0, band_y, W, H), color=(255, 255, 255, 215), radius=0)
    img.paste(img2, (0, 0))
    draw = ImageDraw.Draw(img)

    # 中央分割線
    draw.line([(W // 2, band_y + 10), (W // 2, H - 10)], fill=GRAY_LIGHT, width=2)

    for side, (label, sub, accent) in [("L", left), ("R", right)]:
        cx = W // 4 if side == "L" else W * 3 // 4
        # 大ラベル
        f_main = find_jp_font(38)
        mw = text_w(draw, label, f_main)
        draw_title_with_outline(draw, cx - mw // 2, band_y + 20, label, f_main, fill=accent, stroke_w=2, stroke_fill="white")
        # サブ
        f_sub = find_jp_font(26)
        sw = text_w(draw, sub, f_sub)
        draw.text((cx - sw // 2, band_y + 75), sub, font=f_sub, fill=DARK)


def add_morning_evening(img, item):
    """左右に朝/夜ラベル+説明"""
    morning = item["overlay_morning"]  # (タグ, コマンド, 説明)
    evening = item["overlay_evening"]
    draw = ImageDraw.Draw(img)

    band_y = H - 150
    img2 = overlay_translucent_box(img, (0, band_y, W, H), color=(255, 255, 255, 215), radius=0)
    img.paste(img2, (0, 0))
    draw = ImageDraw.Draw(img)

    draw.line([(W // 2, band_y + 10), (W // 2, H - 10)], fill=GRAY_LIGHT, width=2)

    for side, (tag, cmd, desc), accent in [
        ("L", morning, "#E8A53D"),
        ("R", evening, "#5B6FB5"),
    ]:
        cx = W // 4 if side == "L" else W * 3 // 4
        # タグ（朝/夜）
        f_tag = find_jp_font(28)
        tw = text_w(draw, tag, f_tag)
        draw.text((cx - tw // 2, band_y + 12), tag, font=f_tag, fill=accent)
        # コマンド大
        f_cmd = find_jp_font(46)
        cw = text_w(draw, cmd, f_cmd)
        draw_title_with_outline(draw, cx - cw // 2, band_y + 48, cmd, f_cmd, fill=DARK, stroke_w=3, stroke_fill="white")
        # 説明
        f_desc = find_jp_font(26)
        dw = text_w(draw, desc, f_desc)
        draw.text((cx - dw // 2, band_y + 108), desc, font=f_desc, fill=GRAY)


def add_3_node_flow(img, item):
    """3ノード横並び（過去→Memory→現在）"""
    nodes = item["overlay_nodes"]  # [(label, sub, color)]
    draw = ImageDraw.Draw(img)
    n = len(nodes)
    margin_x = 50
    gap = 30
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 130
    y = H - card_h - 24

    for i, (label, sub, color) in enumerate(nodes):
        x = margin_x + i * (card_w + gap)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle((x, y, x + card_w, y + card_h), radius=18, fill=(255, 255, 255, 235))
        ld.rounded_rectangle((x, y, x + card_w, y + card_h), radius=18, outline=color, width=4)
        img.paste(layer, (0, 0), layer)

        f_label = find_jp_font(30)
        lw = text_w(draw, label, f_label)
        draw.text((x + (card_w - lw) // 2, y + 14), label, font=f_label, fill=DARK)
        f_sub = find_jp_font(26)
        sw = text_w(draw, sub, f_sub)
        draw.text((x + (card_w - sw) // 2, y + 64), sub, font=f_sub, fill=color)

        if i < n - 1:
            ax0 = x + card_w + 4
            ax1 = x + card_w + gap - 4
            ay = y + card_h // 2
            draw_arrow(draw, ax0, ay, ax1, ay, color=ORANGE, width=6, head=12)


def add_radial_6(img, item):
    """中央テキスト＋6項目を放射状に配置（右半分メイン）"""
    items = item["overlay_items"]
    draw = ImageDraw.Draw(img)
    cx, cy = W * 7 // 10, H // 2 + 20
    radius = 230

    # 中央
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(255, 255, 255, 235), outline=ORANGE, width=4)
    img.paste(layer, (0, 0), layer)
    f_c = find_jp_font(28)
    txt = "おやすみ"
    tw = text_w(draw, txt, f_c)
    draw.text((cx - tw // 2, cy - 16), txt, font=f_c, fill=ORANGE_DARK)

    angles = [-90, -30, 30, 90, 150, 210]
    for i, label in enumerate(items):
        a = math.radians(angles[i])
        ix = cx + int(radius * math.cos(a))
        iy = cy + int(radius * math.sin(a))
        # ラベル枠
        f = find_jp_font(26)
        lw = text_w(draw, label, f)
        bw = lw + 32
        bh = 52
        bx = ix - bw // 2
        by = iy - bh // 2
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle((bx, by, bx + bw, by + bh), radius=14, fill=(255, 255, 255, 240), outline=BLUE, width=3)
        img.paste(layer, (0, 0), layer)
        draw.text((bx + 16, by + 11), label, font=f, fill=DARK)

        # 線（中央から）
        # 中央円の外周から、ラベルの近い辺へ
        cxx = cx + int(75 * math.cos(a))
        cyy = cy + int(75 * math.sin(a))
        bxx = ix - int((bw / 2) * math.cos(a))
        byy = iy - int((bh / 2) * math.sin(a))
        draw.line([(cxx, cyy), (bxx, byy)], fill=ORANGE_LIGHT, width=3)


def add_tree_labels(img, item):
    """中央上にrootタグ、下に4枝ラベル"""
    root = item["overlay_root"]
    branches = item["overlay_branches"]
    draw = ImageDraw.Draw(img)

    # rootラベル（上中央）
    f_r = find_jp_font(34)
    rw = text_w(draw, root, f_r)
    bx = (W - rw - 60) // 2
    by = 145
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((bx, by, bx + rw + 60, by + 60), radius=16, fill=(255, 255, 255, 240), outline=ORANGE, width=4)
    img.paste(layer, (0, 0), layer)
    draw.text((bx + 30, by + 13), root, font=f_r, fill=ORANGE_DARK)

    # 枝（下部に4つ横並び）
    n = len(branches)
    margin_x = 40
    gap = 20
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 110
    y = H - card_h - 30
    for i, label in enumerate(branches):
        x = margin_x + i * (card_w + gap)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle((x, y, x + card_w, y + card_h), radius=14, fill=(255, 255, 255, 235), outline=BLUE, width=3)
        img.paste(layer, (0, 0), layer)

        f = find_jp_font(26)
        # 改行対応せず、長文は2分割表示
        if len(label) > 12:
            label1 = label[:12]
            label2 = label[12:]
            draw.text((x + 14, y + 18), label1, font=f, fill=DARK)
            draw.text((x + 14, y + 56), label2, font=f, fill=DARK)
        else:
            lw = text_w(draw, label, f)
            draw.text((x + (card_w - lw) // 2, y + (card_h - 32) // 2), label, font=f, fill=DARK)

        # 上から線
        draw_arrow(draw, x + card_w // 2, by + 60, x + card_w // 2, y - 4, color=ORANGE_LIGHT, width=4, head=10)


def add_3_node_pc_sync(img, item):
    """事務所PC ⇄ GitHub ⇄ 自宅PC の3ノードラベル（下部）"""
    left = item["overlay_left"]
    center = item["overlay_center"]
    right = item["overlay_right"]
    draw = ImageDraw.Draw(img)

    band_y = H - 110
    img2 = overlay_translucent_box(img, (0, band_y, W, H), color=(255, 255, 255, 215), radius=0)
    img.paste(img2, (0, 0))
    draw = ImageDraw.Draw(img)

    # 3ラベル
    positions = [(W // 6, left, BLUE), (W // 2, center, ORANGE), (W * 5 // 6, right, BLUE)]
    for cx, label, color in positions:
        f = find_jp_font(34)
        lw = text_w(draw, label, f)
        draw_title_with_outline(draw, cx - lw // 2, band_y + 30, label, f, fill=color, stroke_w=2, stroke_fill="white")

    # 矢印（双方向）
    ay = band_y + 55
    draw_arrow(draw, W // 6 + 90, ay, W // 2 - 90, ay, color=ORANGE, width=5, head=10)
    draw_arrow(draw, W // 2 - 90, ay + 14, W // 6 + 90, ay + 14, color=ORANGE, width=5, head=10)
    draw_arrow(draw, W // 2 + 90, ay, W * 5 // 6 - 90, ay, color=ORANGE, width=5, head=10)
    draw_arrow(draw, W * 5 // 6 - 90, ay + 14, W // 2 + 90, ay + 14, color=ORANGE, width=5, head=10)


def add_3_step_arrow(img, item):
    """下部に3ステップカード+矢印"""
    steps = item["overlay_steps"]
    n = len(steps)
    margin_x = 60
    gap = 20
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 160
    y = H - card_h - 24

    draw = ImageDraw.Draw(img)
    for i, (num, label, sub) in enumerate(steps):
        x = margin_x + i * (card_w + gap)
        accent = [RED, ORANGE, GREEN][i] if i < 3 else ORANGE
        draw_step_card(img, draw, x, y, card_w, card_h, num, label, sub, accent)
        if i < n - 1:
            ax0 = x + card_w + 2
            ax1 = x + card_w + gap - 2
            ay = y + card_h // 2
            draw_arrow(draw, ax0, ay, ax1, ay, color=ORANGE, width=6, head=12)


def add_3_panel(img, item):
    """3コマ漫画用：上部に番号+説明バー、画像3等分位置に縦線"""
    panels = item["overlay_panels"]
    draw = ImageDraw.Draw(img)
    n = len(panels)
    panel_w = W // n

    # 縦区切り線
    for i in range(1, n):
        draw.line([(panel_w * i, 130), (panel_w * i, H - 100)], fill=GRAY_LIGHT, width=2)

    # 下部にラベル
    band_y = H - 90
    img2 = overlay_translucent_box(img, (0, band_y, W, H), color=(255, 255, 255, 220), radius=0)
    img.paste(img2, (0, 0))
    draw = ImageDraw.Draw(img)

    for i, (num, label) in enumerate(panels):
        cx = panel_w * i + panel_w // 2
        # 番号
        f_num = find_jp_font(36)
        nw = text_w(draw, num, f_num)
        draw_title_with_outline(draw, cx - nw // 2, band_y + 8, num, f_num, fill=ORANGE_DARK, stroke_w=2, stroke_fill="white")
        # ラベル
        f = find_jp_font(24)
        lw = text_w(draw, label, f)
        draw.text((cx - lw // 2, band_y + 52), label, font=f, fill=DARK)


def add_weekly_loop(img, item):
    """円環の周りに7曜日ラベルを配置"""
    days = item["overlay_days"]
    draw = ImageDraw.Draw(img)
    cx, cy = W // 2, H // 2 + 30
    radius = 260

    # 7点
    for i, d in enumerate(days):
        a = math.radians(-90 + 360 * i / 7)
        ix = cx + int(radius * math.cos(a))
        iy = cy + int(radius * math.sin(a))
        r = 32
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        accent = ORANGE if i in (5, 6) else BLUE
        ld.ellipse((ix - r, iy - r, ix + r, iy + r), fill=(255, 255, 255, 240), outline=accent, width=4)
        img.paste(layer, (0, 0), layer)
        f = find_jp_font(28)
        dw = text_w(draw, d, f)
        dh = text_h(draw, d, f)
        draw.text((ix - dw // 2, iy - dh // 2 - 4), d, font=f, fill=DARK)

    # 矢印（円環）
    for i in range(7):
        a0 = math.radians(-90 + 360 * i / 7 + 18)
        a1 = math.radians(-90 + 360 * ((i + 1) % 7) / 7 - 18)
        x0 = cx + int(radius * math.cos(a0))
        y0 = cy + int(radius * math.sin(a0))
        x1 = cx + int(radius * math.cos(a1))
        y1 = cy + int(radius * math.sin(a1))
        draw_arrow(draw, x0, y0, x1, y1, color=ORANGE_LIGHT, width=4, head=10)


def add_5_stage_growth(img, item):
    """5段階の成長ラベルを下部に等間隔"""
    stages = item["overlay_stages"]
    n = len(stages)
    margin_x = 30
    gap = 14
    total_w = W - margin_x * 2
    card_w = (total_w - gap * (n - 1)) // n
    card_h = 90
    y = H - card_h - 30

    draw = ImageDraw.Draw(img)
    for i, (num, label) in enumerate(stages):
        x = margin_x + i * (card_w + gap)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        accent = [GREEN, GREEN, ORANGE, ORANGE_DARK, ORANGE_DARK][i] if i < 5 else ORANGE
        ld.rounded_rectangle((x, y, x + card_w, y + card_h), radius=14, fill=(255, 255, 255, 235), outline=accent, width=4)
        img.paste(layer, (0, 0), layer)

        f_num = find_jp_font(34)
        nw = text_w(draw, num, f_num)
        draw.text((x + (card_w - nw) // 2, y + 12), num, font=f_num, fill=accent)
        f = find_jp_font(24)
        lw = text_w(draw, label, f)
        draw.text((x + (card_w - lw) // 2, y + 52), label, font=f, fill=DARK)

        if i < n - 1:
            ax0 = x + card_w + 1
            ax1 = x + card_w + gap - 1
            ay = y + card_h // 2
            draw_arrow(draw, ax0, ay, ax1, ay, color=ORANGE, width=4, head=8)


# ----------------------------- 合成 -----------------------------
OVERLAY_DISPATCH = {
    "4_step_flow": add_4step_flow,
    "left_right_label": add_left_right_label,
    "morning_evening": add_morning_evening,
    "3_node_flow": add_3_node_flow,
    "radial_6": add_radial_6,
    "tree_labels": add_tree_labels,
    "3_node_pc_sync": add_3_node_pc_sync,
    "3_step_arrow": add_3_step_arrow,
    "3_panel": add_3_panel,
    "weekly_loop": add_weekly_loop,
    "5_stage_growth": add_5_stage_growth,
}


def overlay_text_on_base(item: dict, base_path: Path) -> Path:
    img = Image.open(base_path).convert("RGB")
    img = img.resize((W, H), Image.Resampling.LANCZOS)

    # まずタイトル
    add_title_block(img, item)

    # 種別オーバーレイ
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
    for i, item in enumerate(IMAGES, 1):
        print(f"[{i:2d}/{len(IMAGES)}] {item['id']}")
        try:
            base = generate_base(item)
            out = overlay_text_on_base(item, base)
            results.append((item["id"], out, True))
            print(f"  -> {out.name}")
        except Exception as e:
            print(f"  [ERROR] {e}")
            results.append((item["id"], None, False))

        # レート制限: Replicate 6req/min。実際にAPI叩いた時のみ間隔
        if i < len(IMAGES):
            time.sleep(11)

    print()
    print("=" * 60)
    ok = sum(1 for _, _, s in results if s)
    print(f"[DONE] {ok}/{len(results)} images generated")
    for rid, p, s in results:
        mark = "[OK]" if s else "[FAIL]"
        print(f"  {mark} {rid}")


if __name__ == "__main__":
    main()
