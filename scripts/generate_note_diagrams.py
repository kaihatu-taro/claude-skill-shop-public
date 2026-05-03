"""
note 原稿用 Pillow 概念図解 11 枚を 1 スクリプトで一括生成。

対象 note: ありがとう3さん（70歳）向け
「Claude Code おはよう/おやすみ運用術 〜超初心者版〜」 ¥3,980

13本調査の成功要素「概念図解（フロー・比較・対比）」を反映。
全て Windows 標準フォントで描画し、環境依存しない。
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ----------------------------- 設定 -----------------------------
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "output" / "note_images" / "diagrams"
OUT_DIR.mkdir(parents=True, exist_ok=True)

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
SHADOW = (0, 0, 0, 80)


FONT_CANDIDATES_BOLD = [
    "C:/Windows/Fonts/YuGothB.ttc",
    "C:/Windows/Fonts/meiryob.ttc",
    "C:/Windows/Fonts/msgothic.ttc",
]
FONT_CANDIDATES_REG = [
    "C:/Windows/Fonts/YuGothM.ttc",
    "C:/Windows/Fonts/meiryo.ttc",
    "C:/Windows/Fonts/msgothic.ttc",
]


def find_jp_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    paths = FONT_CANDIDATES_BOLD if bold else FONT_CANDIDATES_REG
    for p in paths:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def make_canvas() -> Image.Image:
    return Image.new("RGB", (W, H), CREAM)


def text_size(draw: ImageDraw.ImageDraw, text: str, font) -> tuple[int, int]:
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    text: str,
    font,
    fill=DARK,
):
    w, h = text_size(draw, text, font)
    draw.text((cx - w // 2, cy - h // 2), text, font=font, fill=fill)


def draw_shadow_circle(img: Image.Image, cx: int, cy: int, r: int, blur: int = 8):
    """円の影をぼかして描画"""
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6], fill=(0, 0, 0, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    img.paste(shadow, (0, 0), shadow)


def draw_shadow_rect(
    img: Image.Image,
    box: tuple[int, int, int, int],
    radius: int = 16,
    blur: int = 8,
    offset: tuple[int, int] = (4, 6),
):
    """角丸矩形の影をぼかして描画"""
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    x0, y0, x1, y1 = box
    sd.rounded_rectangle(
        [x0 + offset[0], y0 + offset[1], x1 + offset[0], y1 + offset[1]],
        radius=radius,
        fill=(0, 0, 0, 90),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    img.paste(shadow, (0, 0), shadow)


# ----------------------------- アイコン描画 -----------------------------
def icon_pc(img: Image.Image, cx: int, cy: int, size: int = 90, color: str = BLUE):
    """ノートPCアイコン（立体感あり）"""
    draw = ImageDraw.Draw(img)
    w = size
    h = int(size * 0.7)
    # 影
    draw_shadow_rect(
        img, (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), radius=8, blur=6
    )
    # 画面（本体上面）
    draw.rounded_rectangle(
        [cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2 - 8],
        radius=8,
        fill=color,
        outline=DARK,
        width=3,
    )
    # 画面の中（明るい）
    draw.rounded_rectangle(
        [cx - w // 2 + 8, cy - h // 2 + 8, cx + w // 2 - 8, cy + h // 2 - 16],
        radius=4,
        fill="#E8F0F5",
    )
    # キーボード（下部の台座）
    draw.polygon(
        [
            (cx - w // 2 - 12, cy + h // 2 + 8),
            (cx + w // 2 + 12, cy + h // 2 + 8),
            (cx + w // 2, cy + h // 2 - 4),
            (cx - w // 2, cy + h // 2 - 4),
        ],
        fill=GRAY_LIGHT,
        outline=DARK,
    )


def icon_cloud(img: Image.Image, cx: int, cy: int, size: int = 120, color: str = WHITE):
    """雲アイコン（GitHub）— 重ねた円で立体感"""
    draw = ImageDraw.Draw(img)
    s = size
    # 影
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    parts = [
        (cx - s // 2 + 4, cy - 4, cx, cy + s // 2 + 4),
        (cx - s // 4 + 4, cy - s // 2 - 4, cx + s // 4 + 4, cy + s // 4 - 4),
        (cx + 4, cy - s // 4 - 4, cx + s // 2 + 4, cy + s // 4 + 4),
        (cx - s // 2 + 4, cy + 4, cx + s // 2 + 4, cy + s // 2 + 4),
    ]
    for p in parts:
        sd.ellipse(p, fill=(0, 0, 0, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(8))
    img.paste(shadow, (0, 0), shadow)

    # 雲本体（複数の円を重ねる）
    parts = [
        (cx - s // 2, cy - 8, cx, cy + s // 2),
        (cx - s // 4, cy - s // 2, cx + s // 4, cy + s // 4),
        (cx, cy - s // 4, cx + s // 2, cy + s // 4),
        (cx - s // 2, cy, cx + s // 2, cy + s // 2),
    ]
    for p in parts:
        draw.ellipse(p, fill=color, outline=DARK, width=3)
    # 上塗り（境界線消し）
    draw.ellipse(
        [cx - s // 2 + 4, cy + 4, cx + s // 2 - 4, cy + s // 2 - 4], fill=color
    )
    draw.ellipse(
        [cx - s // 4 + 4, cy - s // 2 + 4, cx + s // 4 - 4, cy + s // 4 - 4],
        fill=color,
    )

    # GitHubマーク（中央に小さい黒丸＋線）
    mr = s // 6
    draw.ellipse([cx - mr, cy - mr // 2, cx + mr, cy + mr * 3 // 2], fill=DARK)
    # しっぽ（猫風）
    draw.line(
        [cx + mr - 4, cy + mr, cx + mr + 6, cy + mr + 10], fill=DARK, width=4
    )


def icon_arrow(
    img: Image.Image,
    x0: int,
    y0: int,
    x1: int,
    y1: int,
    color: str = ORANGE,
    width: int = 10,
    head: int = 18,
    bidirectional: bool = False,
):
    """矢印（直線版）"""
    draw = ImageDraw.Draw(img)
    draw.line([x0, y0, x1, y1], fill=color, width=width)
    # 矢印の先（→）
    import math

    angle = math.atan2(y1 - y0, x1 - x0)
    hx1 = x1 - head * math.cos(angle - math.pi / 6)
    hy1 = y1 - head * math.sin(angle - math.pi / 6)
    hx2 = x1 - head * math.cos(angle + math.pi / 6)
    hy2 = y1 - head * math.sin(angle + math.pi / 6)
    draw.polygon([(x1, y1), (hx1, hy1), (hx2, hy2)], fill=color)

    if bidirectional:
        hx1 = x0 + head * math.cos(angle - math.pi / 6)
        hy1 = y0 + head * math.sin(angle - math.pi / 6)
        hx2 = x0 + head * math.cos(angle + math.pi / 6)
        hy2 = y0 + head * math.sin(angle + math.pi / 6)
        draw.polygon([(x0, y0), (hx1, hy1), (hx2, hy2)], fill=color)


def icon_chawan(img: Image.Image, cx: int, cy: int, size: int = 90):
    """茶碗アイコン"""
    draw = ImageDraw.Draw(img)
    w = size
    h = int(size * 0.55)
    draw_shadow_rect(img, (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), radius=20, blur=6)
    # 茶碗本体（台形）
    draw.polygon(
        [
            (cx - w // 2 + 8, cy - h // 2),
            (cx + w // 2 - 8, cy - h // 2),
            (cx + w // 2 - 18, cy + h // 2),
            (cx - w // 2 + 18, cy + h // 2),
        ],
        fill=ORANGE_LIGHT,
        outline=DARK,
    )
    # 中の液体
    draw.ellipse(
        [cx - w // 2 + 12, cy - h // 2 - 6, cx + w // 2 - 12, cy - h // 2 + 14],
        fill="#7B4F2C",
        outline=DARK,
        width=2,
    )
    # 湯気
    for dx in (-15, 0, 15):
        draw.arc(
            [cx + dx - 6, cy - h // 2 - 30, cx + dx + 6, cy - h // 2 - 10],
            0,
            180,
            fill=GRAY,
            width=3,
        )
        draw.arc(
            [cx + dx - 6, cy - h // 2 - 40, cx + dx + 6, cy - h // 2 - 20],
            180,
            360,
            fill=GRAY,
            width=3,
        )


def icon_github_logo(img: Image.Image, cx: int, cy: int, size: int = 90):
    """GitHubロゴ風アイコン（黒丸に猫マーク）"""
    draw = ImageDraw.Draw(img)
    r = size // 2
    draw_shadow_circle(img, cx, cy, r)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=DARK, outline=DARK)
    # 中の白い猫シルエット（簡略）
    # 顔
    draw.ellipse([cx - r // 2, cy - r // 3, cx + r // 2, cy + r // 2], fill=WHITE)
    # 耳
    draw.polygon(
        [(cx - r // 2 + 4, cy - r // 4), (cx - r // 3, cy - r // 2), (cx - r // 6, cy - r // 4)],
        fill=WHITE,
    )
    draw.polygon(
        [(cx + r // 2 - 4, cy - r // 4), (cx + r // 3, cy - r // 2), (cx + r // 6, cy - r // 4)],
        fill=WHITE,
    )
    # 目
    draw.ellipse([cx - r // 4, cy, cx - r // 8, cy + r // 6], fill=DARK)
    draw.ellipse([cx + r // 8, cy, cx + r // 4, cy + r // 6], fill=DARK)


def icon_vscode(img: Image.Image, cx: int, cy: int, size: int = 90):
    """VSCode風アイコン（青い菱形）"""
    draw = ImageDraw.Draw(img)
    r = size // 2
    draw_shadow_rect(img, (cx - r, cy - r, cx + r, cy + r), radius=12, blur=6)
    draw.rounded_rectangle(
        [cx - r, cy - r, cx + r, cy + r], radius=12, fill=BLUE, outline=DARK, width=3
    )
    # < > マーク
    f = find_jp_font(int(size * 0.5), bold=True)
    draw_centered_text(draw, cx, cy, "</>", f, fill=WHITE)


def icon_notepad(img: Image.Image, cx: int, cy: int, size: int = 90):
    """メモ帳アイコン"""
    draw = ImageDraw.Draw(img)
    w = int(size * 0.75)
    h = size
    draw_shadow_rect(img, (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), radius=8, blur=6)
    draw.rounded_rectangle(
        [cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2],
        radius=8,
        fill=WHITE,
        outline=DARK,
        width=3,
    )
    # 線（メモ）
    for i, y in enumerate(range(cy - h // 3, cy + h // 2 - 10, 12)):
        line_w = w - 24 if i % 2 == 0 else w - 40
        draw.line([cx - w // 2 + 12, y, cx - w // 2 + 12 + line_w, y], fill=GRAY, width=2)
    # トップのオレンジ帯
    draw.rectangle(
        [cx - w // 2, cy - h // 2, cx + w // 2, cy - h // 2 + 14], fill=ORANGE
    )


def icon_flower(img: Image.Image, cx: int, cy: int, size: int = 90):
    """お花アイコン"""
    draw = ImageDraw.Draw(img)
    r = size // 4
    # 影
    draw_shadow_circle(img, cx, cy, size // 2)
    # 花びら 5枚
    import math

    for i in range(5):
        ang = -math.pi / 2 + i * (2 * math.pi / 5)
        px = cx + int(math.cos(ang) * r * 1.2)
        py = cy + int(math.sin(ang) * r * 1.2)
        draw.ellipse(
            [px - r, py - r, px + r, py + r], fill=ORANGE_LIGHT, outline=DARK, width=2
        )
    # 中心
    draw.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=ORANGE, outline=DARK, width=2)


def icon_office_pc(img: Image.Image, cx: int, cy: int, size: int = 140):
    """事務所PC（デスクトップ＋机）— 5.1専用で大きく描く"""
    draw = ImageDraw.Draw(img)
    s = size
    # 机
    desk_y = cy + s // 2
    draw_shadow_rect(
        img,
        (cx - s, desk_y, cx + s, desk_y + 30),
        radius=4,
        blur=10,
        offset=(4, 8),
    )
    draw.rectangle([cx - s, desk_y, cx + s, desk_y + 30], fill="#A0826D", outline=DARK, width=3)
    # 机脚
    draw.rectangle([cx - s + 10, desk_y + 30, cx - s + 24, desk_y + 110], fill="#7A6248", outline=DARK)
    draw.rectangle([cx + s - 24, desk_y + 30, cx + s - 10, desk_y + 110], fill="#7A6248", outline=DARK)

    # モニター（デスクトップ）
    mw = int(s * 1.3)
    mh = int(s * 0.85)
    draw_shadow_rect(img, (cx - mw // 2, cy - mh // 2 - 10, cx + mw // 2, cy + mh // 2 - 10), radius=10, blur=8)
    draw.rounded_rectangle(
        [cx - mw // 2, cy - mh // 2 - 10, cx + mw // 2, cy + mh // 2 - 10],
        radius=10,
        fill=DARK,
        outline=DARK,
        width=3,
    )
    # 画面
    draw.rounded_rectangle(
        [cx - mw // 2 + 8, cy - mh // 2 - 2, cx + mw // 2 - 8, cy + mh // 2 - 18],
        radius=4,
        fill=BLUE_LIGHT,
    )
    # ターミナル風
    draw.rectangle(
        [cx - mw // 2 + 18, cy - mh // 2 + 10, cx + mw // 2 - 18, cy + mh // 2 - 28],
        fill="#2A2A3E",
    )
    f = find_jp_font(14, bold=True)
    draw.text(
        (cx - mw // 2 + 26, cy - mh // 2 + 18), "$ claude", font=f, fill="#7FFF7F"
    )
    draw.text((cx - mw // 2 + 26, cy - mh // 2 + 36), "> おはよう", font=f, fill=WHITE)

    # スタンド
    draw.polygon(
        [
            (cx - 20, cy + mh // 2 - 18),
            (cx + 20, cy + mh // 2 - 18),
            (cx + 30, desk_y),
            (cx - 30, desk_y),
        ],
        fill=GRAY,
        outline=DARK,
    )

    # コーヒーカップ（机上の小道具）
    cup_x = cx + s - 50
    cup_y = desk_y - 8
    draw.ellipse([cup_x - 16, cup_y - 24, cup_x + 16, cup_y], fill=ORANGE, outline=DARK, width=2)
    draw.arc([cup_x + 10, cup_y - 22, cup_x + 26, cup_y - 6], 270, 90, fill=DARK, width=3)


def icon_home_pc(img: Image.Image, cx: int, cy: int, size: int = 140):
    """自宅PC（ノートPC＋ソファ感）— 5.1専用"""
    draw = ImageDraw.Draw(img)
    s = size
    # ローテーブル
    desk_y = cy + s // 2
    draw_shadow_rect(
        img,
        (cx - s, desk_y, cx + s, desk_y + 24),
        radius=8,
        blur=10,
        offset=(4, 8),
    )
    draw.rounded_rectangle(
        [cx - s, desk_y, cx + s, desk_y + 24], radius=8, fill="#D4A373", outline=DARK, width=3
    )
    # 脚
    draw.rectangle([cx - s + 12, desk_y + 24, cx - s + 22, desk_y + 80], fill="#A88358", outline=DARK)
    draw.rectangle([cx + s - 22, desk_y + 24, cx + s - 12, desk_y + 80], fill="#A88358", outline=DARK)

    # ノートPC（本体）
    nw = int(s * 1.2)
    nh = int(s * 0.7)
    # 蓋部分
    draw_shadow_rect(img, (cx - nw // 2, cy - nh // 2, cx + nw // 2, cy + nh // 2 - 4), radius=8, blur=8)
    draw.rounded_rectangle(
        [cx - nw // 2, cy - nh // 2, cx + nw // 2, cy + nh // 2 - 4],
        radius=8,
        fill=DARK,
        outline=DARK,
        width=3,
    )
    # 画面
    draw.rounded_rectangle(
        [cx - nw // 2 + 8, cy - nh // 2 + 8, cx + nw // 2 - 8, cy + nh // 2 - 16],
        radius=4,
        fill="#FFE4B5",
    )
    # ターミナル
    draw.rectangle(
        [cx - nw // 2 + 18, cy - nh // 2 + 18, cx + nw // 2 - 18, cy + nh // 2 - 26],
        fill="#2A2A3E",
    )
    f = find_jp_font(14, bold=True)
    draw.text(
        (cx - nw // 2 + 26, cy - nh // 2 + 22), "$ おはよう", font=f, fill="#7FFF7F"
    )
    draw.text(
        (cx - nw // 2 + 26, cy - nh // 2 + 40), "> 続きから", font=f, fill=WHITE
    )

    # キーボード台（下）
    draw.polygon(
        [
            (cx - nw // 2 - 14, cy + nh // 2 + 10),
            (cx + nw // 2 + 14, cy + nh // 2 + 10),
            (cx + nw // 2 - 4, cy + nh // 2 - 8),
            (cx - nw // 2 + 4, cy + nh // 2 - 8),
        ],
        fill=GRAY_LIGHT,
        outline=DARK,
    )

    # 観葉植物（リビング感）
    pot_x = cx - s + 30
    pot_y = desk_y - 6
    draw.polygon(
        [
            (pot_x - 14, pot_y),
            (pot_x + 14, pot_y),
            (pot_x + 10, pot_y + 24),
            (pot_x - 10, pot_y + 24),
        ],
        fill="#8B4513",
        outline=DARK,
    )
    # 葉
    draw.ellipse([pot_x - 16, pot_y - 30, pot_x - 2, pot_y + 4], fill=GREEN, outline=DARK)
    draw.ellipse([pot_x + 2, pot_y - 36, pot_x + 18, pot_y], fill=GREEN, outline=DARK)
    draw.ellipse([pot_x - 8, pot_y - 24, pot_x + 6, pot_y - 4], fill="#7FAB7E", outline=DARK)


def icon_big_cloud(img: Image.Image, cx: int, cy: int, size: int = 200):
    """大きな雲（GitHub）— 5.1専用"""
    draw = ImageDraw.Draw(img)
    s = size
    # 影
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    parts = [
        (cx - s // 2, cy - 4, cx + 8, cy + s // 3),
        (cx - s // 3, cy - s // 2 + 12, cx + s // 3, cy + s // 4),
        (cx, cy - s // 3 + 4, cx + s // 2, cy + s // 4),
        (cx - s // 2, cy, cx + s // 2, cy + s // 3),
    ]
    for p in parts:
        sd.ellipse([p[0] + 8, p[1] + 12, p[2] + 8, p[3] + 12], fill=(0, 0, 0, 100))
    shadow = shadow.filter(ImageFilter.GaussianBlur(15))
    img.paste(shadow, (0, 0), shadow)

    # 本体
    parts = [
        (cx - s // 2, cy - 4, cx + 8, cy + s // 3),
        (cx - s // 3, cy - s // 2 + 12, cx + s // 3, cy + s // 4),
        (cx, cy - s // 3 + 4, cx + s // 2, cy + s // 4),
        (cx - s // 2, cy, cx + s // 2, cy + s // 3),
    ]
    for p in parts:
        draw.ellipse(p, fill=WHITE, outline=DARK, width=4)
    # 内側補正（境界線消し）
    inner_parts = [
        (cx - s // 2 + 6, cy + 6, cx + 2, cy + s // 3 - 6),
        (cx - s // 3 + 6, cy - s // 2 + 18, cx + s // 3 - 6, cy + s // 4 - 6),
        (cx + 6, cy - s // 3 + 10, cx + s // 2 - 6, cy + s // 4 - 6),
    ]
    for p in inner_parts:
        draw.ellipse(p, fill=WHITE)

    # GitHub文字
    f = find_jp_font(34, bold=True)
    draw_centered_text(draw, cx, cy + 4, "GitHub", f, fill=DARK)


# ----------------------------- 1) 0.2 6アイテム -----------------------------
def diagram_0_2_six_items():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    # タイトル
    f_title = find_jp_font(44, bold=True)
    f_label = find_jp_font(28, bold=True)
    draw_centered_text(draw, W // 2, 60, "用意するもの 6つ", f_title, fill=DARK)
    # アクセント横線
    draw.rectangle([W // 2 - 80, 100, W // 2 + 80, 106], fill=ORANGE)

    # 3列 × 2行
    cols, rows = 3, 2
    cell_w = W // cols
    top_offset = 160
    cell_h = (H - top_offset - 60) // rows

    items = [
        ("PC", icon_pc),
        ("お茶", icon_chawan),
        ("GitHub", icon_github_logo),
        ("VSCode", icon_vscode),
        ("メモ帳", icon_notepad),
        ("お花", icon_flower),
    ]

    for i, (label, drawer) in enumerate(items):
        col = i % cols
        row = i // cols
        cx = col * cell_w + cell_w // 2
        cy = top_offset + row * cell_h + cell_h // 2 - 30
        # アイコン
        if drawer == icon_pc:
            drawer(img, cx, cy, size=110, color=BLUE)
        else:
            drawer(img, cx, cy, size=110)
        # ラベル
        draw_centered_text(draw, cx, cy + 90, label, f_label, fill=DARK)

    img.save(OUT_DIR / "0_2_six_items.png", "PNG")
    print("[OK] 0_2_six_items.png")


# ----------------------------- 2) 1.2 朝のシーケンス -----------------------------
def diagram_1_2_morning_sequence():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(44, bold=True)
    f_step = find_jp_font(28, bold=True)
    f_label = find_jp_font(30, bold=True)

    draw_centered_text(draw, W // 2, 60, "朝の流れ", f_title, fill=DARK)
    draw.rectangle([W // 2 - 60, 100, W // 2 + 60, 106], fill=ORANGE)

    # 3つのステップを横並び
    box_w, box_h = 320, 280
    gap = 40
    total = 3 * box_w + 2 * gap
    start_x = (W - total) // 2
    cy = 410

    steps = [
        ("STEP 1", "「おはよう」", "あなたが言う", ORANGE),
        ("STEP 2", "日記を読む", "Claude が思い出す", BLUE),
        ("STEP 3", "現在地が分かる", "続きから始められる", GREEN),
    ]

    boxes = []
    for i, (step, label, sub, color) in enumerate(steps):
        x0 = start_x + i * (box_w + gap)
        x1 = x0 + box_w
        y0 = cy - box_h // 2
        y1 = cy + box_h // 2
        draw_shadow_rect(img, (x0, y0, x1, y1), radius=20, blur=10)
        draw.rounded_rectangle([x0, y0, x1, y1], radius=20, fill=WHITE, outline=color, width=4)
        # STEPバッジ
        draw.rounded_rectangle([x0 + 20, y0 + 20, x0 + 130, y0 + 60], radius=12, fill=color)
        draw_centered_text(draw, x0 + 75, y0 + 40, step, find_jp_font(22, bold=True), fill=WHITE)
        # 大きいラベル
        draw_centered_text(draw, (x0 + x1) // 2, y0 + 130, label, f_label, fill=DARK)
        # 説明
        draw_centered_text(
            draw, (x0 + x1) // 2, y0 + 200, sub, find_jp_font(22, bold=False), fill=GRAY
        )
        boxes.append((x0, x1, y0, y1))

    # 矢印（box間）
    for i in range(2):
        x_arr_start = boxes[i][1] + 4
        x_arr_end = boxes[i + 1][0] - 4
        icon_arrow(img, x_arr_start, cy, x_arr_end, cy, color=ORANGE, width=8, head=20)

    img.save(OUT_DIR / "1_2_morning_sequence.png", "PNG")
    print("[OK] 1_2_morning_sequence.png")


# ----------------------------- 3) 1.3 夜のインフォグラフィック -----------------------------
def diagram_1_3_night_inforaph():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(44, bold=True)
    draw_centered_text(draw, W // 2, 60, "「おやすみ」で 6つ自動", f_title, fill=DARK)
    draw.rectangle([W // 2 - 80, 100, W // 2 + 80, 106], fill=ORANGE)

    # 中央の円
    cx_c, cy_c = W // 2, H // 2 + 30
    cr = 90
    draw_shadow_circle(img, cx_c, cy_c, cr)
    draw.ellipse([cx_c - cr, cy_c - cr, cx_c + cr, cy_c + cr], fill=ORANGE, outline=DARK, width=4)
    f_center = find_jp_font(34, bold=True)
    draw_centered_text(draw, cx_c, cy_c - 12, "おやすみ", f_center, fill=WHITE)
    f_emoji = find_jp_font(28, bold=True)
    draw_centered_text(draw, cx_c, cy_c + 22, "Zzz", f_emoji, fill=WHITE)

    # 6項目を放射状配置
    items = [
        ("メモリ更新", BLUE),
        ("会話を保存", GREEN),
        ("GitHubに保存", ORANGE_DARK),
        ("今日の反省", "#9B59B6"),
        ("明日の予定", "#E67E22"),
        ("おやすみなさい", "#34495E"),
    ]
    import math

    box_w, box_h = 220, 70
    radius = 240
    f_item = find_jp_font(24, bold=True)
    for i, (text, color) in enumerate(items):
        ang = -math.pi / 2 + i * (2 * math.pi / 6)
        ix = cx_c + int(math.cos(ang) * radius)
        iy = cy_c + int(math.sin(ang) * radius)
        # 矢印（中心→項目）
        # 矢印は中心から手前まで
        end_x = cx_c + int(math.cos(ang) * (radius - box_w // 2 + 10))
        end_y = cy_c + int(math.sin(ang) * (radius - box_h // 2 + 10))
        start_x = cx_c + int(math.cos(ang) * (cr + 4))
        start_y = cy_c + int(math.sin(ang) * (cr + 4))
        draw.line([start_x, start_y, end_x, end_y], fill=GRAY, width=4)
        # 項目ボックス
        x0 = ix - box_w // 2
        y0 = iy - box_h // 2
        x1 = ix + box_w // 2
        y1 = iy + box_h // 2
        draw_shadow_rect(img, (x0, y0, x1, y1), radius=14, blur=6)
        draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=WHITE, outline=color, width=3)
        # 番号バッジ
        draw.ellipse([x0 + 10, y0 + 14, x0 + 50, y0 + 54], fill=color)
        draw_centered_text(draw, x0 + 30, y0 + 34, str(i + 1), find_jp_font(22, bold=True), fill=WHITE)
        # テキスト
        draw_centered_text(draw, x0 + 60 + (box_w - 60) // 2, iy, text, f_item, fill=DARK)

    img.save(OUT_DIR / "1_3_night_inforaph.png", "PNG")
    print("[OK] 1_3_night_inforaph.png")


# ----------------------------- 4) 3.3 別コミット概念図 -----------------------------
def diagram_3_3_separate_commits():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(44, bold=True)
    draw_centered_text(draw, W // 2, 60, "コミットは分けよう", f_title, fill=DARK)
    draw.rectangle([W // 2 - 80, 100, W // 2 + 80, 106], fill=ORANGE)

    # 左右2列
    col_w = 540
    gap = 40
    total = col_w * 2 + gap
    start_x = (W - total) // 2
    top_y = 150
    bot_y = H - 80
    col_h = bot_y - top_y

    # 左：混ぜたコミット ❌
    x0_l = start_x
    x1_l = start_x + col_w
    draw_shadow_rect(img, (x0_l, top_y, x1_l, bot_y), radius=20, blur=10)
    draw.rounded_rectangle([x0_l, top_y, x1_l, bot_y], radius=20, fill=WHITE, outline=RED, width=4)
    f_h = find_jp_font(32, bold=True)
    draw.rounded_rectangle([x0_l, top_y, x1_l, top_y + 70], radius=20, fill=RED)
    draw.rectangle([x0_l, top_y + 50, x1_l, top_y + 70], fill=RED)
    draw_centered_text(draw, (x0_l + x1_l) // 2, top_y + 35, "混ぜる ×", f_h, fill=WHITE)

    # 1つの大きなコミットの中にぐちゃぐちゃ
    f_item = find_jp_font(22, bold=True)
    inner_y = top_y + 110
    draw.rounded_rectangle(
        [x0_l + 30, inner_y, x1_l - 30, inner_y + 350],
        radius=12,
        fill="#FFF5F5",
        outline=RED,
        width=2,
    )
    draw_centered_text(draw, (x0_l + x1_l) // 2, inner_y + 30, "1つのコミット", find_jp_font(24, bold=True), fill=RED)
    items_l = [
        "・ コードを直した",
        "・ メモを書いた",
        "・ 設定を変えた",
        "・ また別のコード",
        "・ メモも追加",
    ]
    for i, t in enumerate(items_l):
        draw.text((x0_l + 60, inner_y + 80 + i * 36), t, font=f_item, fill=DARK)
    draw_centered_text(
        draw,
        (x0_l + x1_l) // 2,
        bot_y - 40,
        "あとで分からなくなる…",
        find_jp_font(20, bold=False),
        fill=GRAY,
    )

    # 右：分けたコミット ✅
    x0_r = start_x + col_w + gap
    x1_r = x0_r + col_w
    draw_shadow_rect(img, (x0_r, top_y, x1_r, bot_y), radius=20, blur=10)
    draw.rounded_rectangle([x0_r, top_y, x1_r, bot_y], radius=20, fill=WHITE, outline=GREEN, width=4)
    draw.rounded_rectangle([x0_r, top_y, x1_r, top_y + 70], radius=20, fill=GREEN)
    draw.rectangle([x0_r, top_y + 50, x1_r, top_y + 70], fill=GREEN)
    draw_centered_text(draw, (x0_r + x1_r) // 2, top_y + 35, "分ける ◎", f_h, fill=WHITE)

    # 2つの整理されたコミット
    box1_y = top_y + 110
    draw.rounded_rectangle(
        [x0_r + 30, box1_y, x1_r - 30, box1_y + 150],
        radius=12,
        fill="#F0FFF0",
        outline=GREEN,
        width=2,
    )
    draw_centered_text(draw, (x0_r + x1_r) // 2, box1_y + 30, "コミット 1", find_jp_font(24, bold=True), fill=GREEN)
    draw.text((x0_r + 60, box1_y + 70), "・ コードを直した", font=f_item, fill=DARK)
    draw.text((x0_r + 60, box1_y + 105), "・ 設定を変えた", font=f_item, fill=DARK)

    box2_y = box1_y + 180
    draw.rounded_rectangle(
        [x0_r + 30, box2_y, x1_r - 30, box2_y + 150],
        radius=12,
        fill="#F0FFF0",
        outline=GREEN,
        width=2,
    )
    draw_centered_text(draw, (x0_r + x1_r) // 2, box2_y + 30, "コミット 2", find_jp_font(24, bold=True), fill=GREEN)
    draw.text((x0_r + 60, box2_y + 70), "・ メモを書いた", font=f_item, fill=DARK)
    draw.text((x0_r + 60, box2_y + 105), "・ メモも追加", font=f_item, fill=DARK)

    img.save(OUT_DIR / "3_3_separate_commits.png", "PNG")
    print("[OK] 3_3_separate_commits.png")


# ----------------------------- 5) 3.6 git clone 4コマ -----------------------------
def diagram_3_6_4panel_flow():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(44, bold=True)
    draw_centered_text(draw, W // 2, 50, "別のPCで続きをする 4ステップ", f_title, fill=DARK)
    draw.rectangle([W // 2 - 100, 90, W // 2 + 100, 96], fill=ORANGE)

    # 2x2グリッド
    panel_w = 540
    panel_h = 250
    gap_x = 30
    gap_y = 30
    total_w = panel_w * 2 + gap_x
    start_x = (W - total_w) // 2
    start_y = 130

    panels = [
        ("①", "git clone", "GitHub からダウンロード", "$ git clone …"),
        ("②", "cd で移動", "そのフォルダに入る", "$ cd lumi-ai-secretary"),
        ("③", "claude を起動", "Claude を呼ぶ", "$ claude"),
        ("④", "「おはよう」", "続きから始まる", "> おはよう"),
    ]

    f_num = find_jp_font(60, bold=True)
    f_h = find_jp_font(32, bold=True)
    f_sub = find_jp_font(20, bold=False)
    f_cmd = find_jp_font(22, bold=True)

    for i, (num, head, sub, cmd) in enumerate(panels):
        col = i % 2
        row = i // 2
        x0 = start_x + col * (panel_w + gap_x)
        y0 = start_y + row * (panel_h + gap_y)
        x1 = x0 + panel_w
        y1 = y0 + panel_h
        draw_shadow_rect(img, (x0, y0, x1, y1), radius=18, blur=8)
        draw.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=WHITE, outline=ORANGE, width=3)

        # 番号バッジ
        draw.ellipse([x0 + 20, y0 + 20, x0 + 100, y0 + 100], fill=ORANGE)
        draw_centered_text(draw, x0 + 60, y0 + 60, num, f_num, fill=WHITE)

        # 見出し
        draw.text((x0 + 130, y0 + 28), head, font=f_h, fill=DARK)
        # 説明
        draw.text((x0 + 130, y0 + 75), sub, font=f_sub, fill=GRAY)
        # コマンド枠
        draw.rounded_rectangle(
            [x0 + 20, y0 + 130, x1 - 20, y1 - 20],
            radius=10,
            fill="#2A2A3E",
        )
        draw.text((x0 + 40, y0 + 165), cmd, font=f_cmd, fill="#7FFF7F")

    img.save(OUT_DIR / "3_6_4panel_flow.png", "PNG")
    print("[OK] 3_6_4panel_flow.png")


# ----------------------------- 6) 4.4 フォルダツリー図 -----------------------------
def diagram_4_4_folder_tree():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(42, bold=True)
    draw_centered_text(draw, W // 2, 50, "目次があれば本も読みやすい", f_title, fill=DARK)
    draw.rectangle([W // 2 - 80, 90, W // 2 + 80, 96], fill=ORANGE)

    # 左側：MEMORY.md（目次）
    left_x = 80
    left_y = 180
    box_w = 360
    box_h = 380
    draw_shadow_rect(img, (left_x, left_y, left_x + box_w, left_y + box_h), radius=18, blur=10)
    draw.rounded_rectangle(
        [left_x, left_y, left_x + box_w, left_y + box_h],
        radius=18,
        fill=WHITE,
        outline=ORANGE,
        width=4,
    )
    # ヘッダー
    draw.rounded_rectangle(
        [left_x, left_y, left_x + box_w, left_y + 70], radius=18, fill=ORANGE
    )
    draw.rectangle([left_x, left_y + 50, left_x + box_w, left_y + 70], fill=ORANGE)
    f_h = find_jp_font(28, bold=True)
    draw_centered_text(draw, left_x + box_w // 2, left_y + 35, "MEMORY.md", f_h, fill=WHITE)
    f_sub = find_jp_font(20, bold=True)
    draw_centered_text(draw, left_x + box_w // 2, left_y + 95, "目次（インデックス）", f_sub, fill=DARK)

    # 中身（リンク行）
    f_link = find_jp_font(20, bold=False)
    items = [
        "・ project_akiya.md",
        "・ project_yuumoa.md",
        "・ feedback_*.md",
        "・ research_*.md",
        "・ session-*.md",
    ]
    for i, t in enumerate(items):
        draw.text((left_x + 30, left_y + 140 + i * 40), t, font=f_link, fill=BLUE)

    # 右側：本体ファイル群
    right_x = 720
    files = [
        ("project_akiya.md", "#FFE4B5"),
        ("project_yuumoa.md", "#D4E8D4"),
        ("feedback_xxx.md", "#FBD3D3"),
        ("research_xxx.md", "#D9E5F5"),
        ("session-2026-05-03.md", "#E8D5F0"),
    ]
    f_file = find_jp_font(20, bold=True)
    file_w = 380
    file_h = 56
    file_gap = 14
    file_start_y = left_y + 30
    for i, (name, c) in enumerate(files):
        fx0 = right_x
        fy0 = file_start_y + i * (file_h + file_gap)
        fx1 = fx0 + file_w
        fy1 = fy0 + file_h
        draw_shadow_rect(img, (fx0, fy0, fx1, fy1), radius=10, blur=5)
        draw.rounded_rectangle([fx0, fy0, fx1, fy1], radius=10, fill=c, outline=DARK, width=2)
        # ファイルアイコン
        draw.rounded_rectangle(
            [fx0 + 14, fy0 + 12, fx0 + 50, fy0 + 44], radius=4, fill=WHITE, outline=DARK, width=2
        )
        draw.line([fx0 + 22, fy0 + 22, fx0 + 42, fy0 + 22], fill=GRAY, width=2)
        draw.line([fx0 + 22, fy0 + 30, fx0 + 42, fy0 + 30], fill=GRAY, width=2)
        draw.text((fx0 + 70, fy0 + 16), name, font=f_file, fill=DARK)

        # 矢印（目次→ファイル）
        arr_x0 = left_x + box_w + 10
        arr_y0 = left_y + 140 + i * 40 + 12 if i < len(items) else left_y + box_h // 2
        arr_x1 = fx0 - 10
        arr_y1 = (fy0 + fy1) // 2
        icon_arrow(img, arr_x0, arr_y0, arr_x1, arr_y1, color=ORANGE, width=4, head=12)

    img.save(OUT_DIR / "4_4_folder_tree.png", "PNG")
    print("[OK] 4_4_folder_tree.png")


# ----------------------------- 7) 5.1 ★最重要 3者間同期 -----------------------------
def diagram_5_1_three_pc_sync():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    # タイトル
    f_title = find_jp_font(48, bold=True)
    f_subtitle = find_jp_font(28, bold=True)
    draw_centered_text(draw, W // 2, 55, "魔法のように引き継ぐ", f_title, fill=DARK)
    draw.rectangle([W // 2 - 100, 100, W // 2 + 100, 108], fill=ORANGE)
    draw_centered_text(
        draw,
        W // 2,
        140,
        "事務所PC ⇄ GitHub ⇄ 自宅PC",
        f_subtitle,
        fill=GRAY,
    )

    # 3つのアイコン位置
    y_center = 400
    left_x = 220
    mid_x = W // 2
    right_x = W - 220

    # 事務所PC
    icon_office_pc(img, left_x, y_center - 20, size=130)
    # GitHub雲
    icon_big_cloud(img, mid_x, y_center - 30, size=200)
    # 自宅PC
    icon_home_pc(img, right_x, y_center - 20, size=130)

    # 矢印（双方向）— 上：push、下：pull で2本
    # 事務所PC → GitHub: push
    arr_y_top = y_center - 110
    arr_y_bot = y_center + 50
    # 左ペア
    icon_arrow(img, left_x + 130, arr_y_top, mid_x - 130, arr_y_top, color=ORANGE, width=10, head=22)
    icon_arrow(img, mid_x - 130, arr_y_bot, left_x + 130, arr_y_bot, color=BLUE, width=10, head=22)
    # 右ペア
    icon_arrow(img, mid_x + 130, arr_y_top, right_x - 130, arr_y_top, color=BLUE, width=10, head=22)
    icon_arrow(img, right_x - 130, arr_y_bot, mid_x + 130, arr_y_bot, color=ORANGE, width=10, head=22)

    # 矢印ラベル
    f_lbl = find_jp_font(22, bold=True)
    # push
    draw_centered_text(draw, (left_x + mid_x) // 2, arr_y_top - 26, "git push（保存）", f_lbl, fill=ORANGE_DARK)
    draw_centered_text(draw, (mid_x + right_x) // 2, arr_y_top - 26, "git push（保存）", f_lbl, fill=ORANGE_DARK)
    # pull
    draw_centered_text(draw, (left_x + mid_x) // 2, arr_y_bot + 22, "git pull（読込）", f_lbl, fill=BLUE)
    draw_centered_text(draw, (mid_x + right_x) // 2, arr_y_bot + 22, "git pull（読込）", f_lbl, fill=BLUE)

    # 各アイコン下のラベル
    f_devlbl = find_jp_font(28, bold=True)
    label_y = y_center + 200
    # ラベル背景
    for cx, txt, color in [
        (left_x, "事務所PC", "#5C6E91"),
        (mid_x, "GitHub（雲）", DARK),
        (right_x, "自宅PC", "#9B6E5C"),
    ]:
        bw = 200
        bh = 50
        draw_shadow_rect(img, (cx - bw // 2, label_y, cx + bw // 2, label_y + bh), radius=12, blur=6)
        draw.rounded_rectangle(
            [cx - bw // 2, label_y, cx + bw // 2, label_y + bh],
            radius=12,
            fill=WHITE,
            outline=color,
            width=3,
        )
        draw_centered_text(draw, cx, label_y + bh // 2, txt, f_devlbl, fill=color)

    # 下部の補足メッセージ
    f_msg = find_jp_font(26, bold=True)
    draw_centered_text(
        draw, W // 2, H - 40, "どこにいても 同じ続きから始められる", f_msg, fill=ORANGE_DARK
    )

    img.save(OUT_DIR / "5_1_three_pc_sync.png", "PNG")
    print("[OK] 5_1_three_pc_sync.png  *** MOST IMPORTANT ***")


# ----------------------------- 8) 5.2 4メリット -----------------------------
def diagram_5_2_four_merits():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(44, bold=True)
    draw_centered_text(draw, W // 2, 60, "GitHub 4つのいいこと", f_title, fill=DARK)
    draw.rectangle([W // 2 - 80, 100, W // 2 + 80, 106], fill=ORANGE)

    # 4個水平
    cols = 4
    cell_w = W // cols
    cy = H // 2 + 40

    items = [
        ("どこでも作業", "事務所も自宅もOK", BLUE),
        ("データ消失なし", "雲に保存される", GREEN),
        ("過去履歴", "昨日にも戻れる", ORANGE_DARK),
        ("家族と分担", "みんなで使える", "#9B59B6"),
    ]

    f_label = find_jp_font(26, bold=True)
    f_sub = find_jp_font(20, bold=False)

    for i, (label, sub, color) in enumerate(items):
        cx = i * cell_w + cell_w // 2
        # 円アイコン背景
        r = 75
        draw_shadow_circle(img, cx, cy - 30, r)
        draw.ellipse([cx - r, cy - 30 - r, cx + r, cy - 30 + r], fill=color, outline=DARK, width=3)
        # 中の番号
        f_num = find_jp_font(60, bold=True)
        draw_centered_text(draw, cx, cy - 30, str(i + 1), f_num, fill=WHITE)
        # ラベル
        draw_centered_text(draw, cx, cy + 70, label, f_label, fill=DARK)
        draw_centered_text(draw, cx, cy + 105, sub, f_sub, fill=GRAY)

    img.save(OUT_DIR / "5_2_four_merits.png", "PNG")
    print("[OK] 5_2_four_merits.png")


# ----------------------------- 9) 5.3 git clone 4ステップ -----------------------------
def diagram_5_3_git_clone_steps():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(44, bold=True)
    draw_centered_text(draw, W // 2, 60, "git clone で続きを始める 4ステップ", f_title, fill=DARK)
    draw.rectangle([W // 2 - 100, 100, W // 2 + 100, 106], fill=ORANGE)

    # 横長フロー
    box_w = 240
    box_h = 220
    gap = 50
    total = 4 * box_w + 3 * gap
    start_x = (W - total) // 2
    cy = H // 2 + 30

    steps = [
        ("①", "フォルダ作成", "ClaudeCode フォルダ", BLUE),
        ("②", "git clone", "GitHubから取り出す", ORANGE_DARK),
        ("③", "load-memory.sh", "メモリを読み込む", GREEN),
        ("④", "claude 起動", "Claude を呼ぶ", "#9B59B6"),
    ]

    f_num = find_jp_font(50, bold=True)
    f_h = find_jp_font(24, bold=True)
    f_sub = find_jp_font(18, bold=False)

    boxes = []
    for i, (num, head, sub, color) in enumerate(steps):
        x0 = start_x + i * (box_w + gap)
        x1 = x0 + box_w
        y0 = cy - box_h // 2
        y1 = cy + box_h // 2
        draw_shadow_rect(img, (x0, y0, x1, y1), radius=18, blur=8)
        draw.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=WHITE, outline=color, width=4)
        # 番号
        draw.ellipse([x0 + box_w // 2 - 35, y0 + 20, x0 + box_w // 2 + 35, y0 + 90], fill=color)
        draw_centered_text(draw, x0 + box_w // 2, y0 + 55, num, f_num, fill=WHITE)
        # 見出し
        draw_centered_text(draw, (x0 + x1) // 2, y0 + 130, head, f_h, fill=DARK)
        # 説明
        draw_centered_text(draw, (x0 + x1) // 2, y0 + 175, sub, f_sub, fill=GRAY)
        boxes.append((x0, x1, y0, y1))

    # 矢印
    for i in range(3):
        icon_arrow(
            img, boxes[i][1] + 6, cy, boxes[i + 1][0] - 6, cy, color=ORANGE, width=8, head=18
        )

    img.save(OUT_DIR / "5_3_git_clone_steps.png", "PNG")
    print("[OK] 5_3_git_clone_steps.png")


# ----------------------------- 10) 6.4 Win+Shift+S -----------------------------
def diagram_6_4_screenshot_keys():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(44, bold=True)
    draw_centered_text(draw, W // 2, 60, "画面の一部を切り取る", f_title, fill=DARK)
    draw.rectangle([W // 2 - 80, 100, W // 2 + 80, 106], fill=ORANGE)

    # キー3つ + 「+」記号
    key_w = 200
    key_h = 200
    gap = 80
    plus_w = 60
    total = key_w * 3 + plus_w * 2 + gap * 4
    # 画面中央
    cx_center = W // 2
    cy_center = H // 2 + 20

    # 3つのキーを並べる： Win + Shift + S
    keys = ["Win", "Shift", "S"]
    colors = [BLUE, BLUE, ORANGE]

    # 配置計算
    unit_w = key_w + plus_w
    start_x = cx_center - (key_w * 3 + plus_w * 2) // 2

    f_key = find_jp_font(54, bold=True)
    f_key_small = find_jp_font(42, bold=True)
    f_plus = find_jp_font(70, bold=True)

    for i, (k, c) in enumerate(zip(keys, colors)):
        x0 = start_x + i * (key_w + plus_w)
        x1 = x0 + key_w
        y0 = cy_center - key_h // 2
        y1 = cy_center + key_h // 2
        # キー影
        draw_shadow_rect(img, (x0, y0, x1, y1), radius=20, blur=10)
        # キー本体（立体感：上面、下面、明暗）
        # 下の暗い部分
        draw.rounded_rectangle([x0, y0 + 8, x1, y1], radius=20, fill="#666666", outline=DARK, width=3)
        # 上の明るいキートップ
        draw.rounded_rectangle([x0, y0, x1, y1 - 12], radius=20, fill=c, outline=DARK, width=3)
        # ハイライト
        draw.rounded_rectangle(
            [x0 + 20, y0 + 14, x1 - 20, y0 + 30], radius=8, fill="#FFFFFF60"
        )
        # キーラベル
        font_use = f_key_small if k != "S" else f_key
        draw_centered_text(draw, (x0 + x1) // 2, (y0 + y1) // 2 - 6, k, font_use, fill=WHITE)

        # 「+」を間に置く
        if i < 2:
            plus_cx = x1 + plus_w // 2
            draw_centered_text(draw, plus_cx, cy_center, "+", f_plus, fill=ORANGE_DARK)

    # 下の説明
    f_desc = find_jp_font(30, bold=True)
    draw_centered_text(
        draw, W // 2, cy_center + key_h // 2 + 60, "→ 画面の一部を切り取れます", f_desc, fill=DARK
    )
    f_sub = find_jp_font(22, bold=False)
    draw_centered_text(
        draw,
        W // 2,
        cy_center + key_h // 2 + 110,
        "Claude に画像を貼って質問できる",
        f_sub,
        fill=GRAY,
    )

    img.save(OUT_DIR / "6_4_screenshot_keys.png", "PNG")
    print("[OK] 6_4_screenshot_keys.png")


# ----------------------------- 11) 7.2 親フォルダ地図 -----------------------------
def diagram_7_2_project_map():
    img = make_canvas()
    draw = ImageDraw.Draw(img)

    f_title = find_jp_font(42, bold=True)
    draw_centered_text(draw, W // 2, 50, "あなたのPCに広がる プロジェクトの地図", f_title, fill=DARK)
    draw.rectangle([W // 2 - 100, 90, W // 2 + 100, 96], fill=ORANGE)

    # 中央：ありがとう3さんのPC
    cx_c, cy_c = W // 2, H // 2 + 60
    cr = 90
    draw_shadow_circle(img, cx_c, cy_c, cr, blur=12)
    draw.ellipse([cx_c - cr, cy_c - cr, cx_c + cr, cy_c + cr], fill=ORANGE, outline=DARK, width=4)
    f_center = find_jp_font(26, bold=True)
    draw_centered_text(draw, cx_c, cy_c - 18, "ありがとう3", f_center, fill=WHITE)
    draw_centered_text(draw, cx_c, cy_c + 14, "さんのPC", f_center, fill=WHITE)

    # 周囲のプロジェクトフォルダ
    projects = [
        ("投資Rumi", "#5B8C5A"),
        ("空き家Rumi", BLUE),
        ("動画工房", "#9B59B6"),
        ("AI秘書", ORANGE_DARK),
        ("家族動画", "#E67E22"),
        ("YouTube", "#C0392B"),
        ("Lumi", "#16A085"),
        ("ノート原稿", "#7B68EE"),
    ]
    import math

    radius = 240
    f_proj = find_jp_font(20, bold=True)
    box_w, box_h = 180, 60

    for i, (name, color) in enumerate(projects):
        ang = -math.pi / 2 + i * (2 * math.pi / len(projects))
        ix = cx_c + int(math.cos(ang) * radius)
        iy = cy_c + int(math.sin(ang) * radius)

        # 接続線（点線風）
        # 中心から手前まで
        end_x = cx_c + int(math.cos(ang) * (radius - box_w // 2 + 6))
        end_y = cy_c + int(math.sin(ang) * (radius - box_h // 2 + 6))
        start_x = cx_c + int(math.cos(ang) * (cr + 4))
        start_y = cy_c + int(math.sin(ang) * (cr + 4))
        # 点線で描画
        steps_n = 14
        for s in range(steps_n):
            if s % 2 == 0:
                t0 = s / steps_n
                t1 = (s + 1) / steps_n
                px0 = int(start_x + (end_x - start_x) * t0)
                py0 = int(start_y + (end_y - start_y) * t0)
                px1 = int(start_x + (end_x - start_x) * t1)
                py1 = int(start_y + (end_y - start_y) * t1)
                draw.line([px0, py0, px1, py1], fill=GRAY, width=3)

        # フォルダボックス
        x0 = ix - box_w // 2
        y0 = iy - box_h // 2
        x1 = ix + box_w // 2
        y1 = iy + box_h // 2
        draw_shadow_rect(img, (x0, y0, x1, y1), radius=12, blur=6)

        # フォルダアイコン風（タブ付き）
        tab_w = 60
        tab_h = 12
        draw.rounded_rectangle(
            [x0, y0 - tab_h, x0 + tab_w, y0 + 4], radius=4, fill=color, outline=DARK, width=2
        )
        draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=color, outline=DARK, width=2)
        # ラベル
        draw_centered_text(draw, ix, iy + 4, name, f_proj, fill=WHITE)

    img.save(OUT_DIR / "7_2_project_map.png", "PNG")
    print("[OK] 7_2_project_map.png")


# ----------------------------- main -----------------------------
def main():
    print(f"出力先: {OUT_DIR}")
    print("=" * 60)
    diagram_0_2_six_items()
    diagram_1_2_morning_sequence()
    diagram_1_3_night_inforaph()
    diagram_3_3_separate_commits()
    diagram_3_6_4panel_flow()
    diagram_4_4_folder_tree()
    diagram_5_1_three_pc_sync()
    diagram_5_2_four_merits()
    diagram_5_3_git_clone_steps()
    diagram_6_4_screenshot_keys()
    diagram_7_2_project_map()
    print("=" * 60)
    print(f"完了: 11枚 -> {OUT_DIR}")


if __name__ == "__main__":
    main()
