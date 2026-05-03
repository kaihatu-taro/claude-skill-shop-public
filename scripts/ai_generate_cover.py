"""
note カバー画像を Replicate Flux 1.1 Pro で AI 生成。
3パターン（水彩・3D・ミニマル）を並列生成して比較できるようにする。

実行: python scripts/ai_generate_cover.py
コスト: $0.04 × 3 = $0.12（約¥18）
時間: 約1-2分
"""
from __future__ import annotations
import io
import os
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

import httpx
import replicate
from dotenv import load_dotenv
from PIL import Image

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "output" / "cover_images" / "ai_generated"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# .env 読込（動画工房Rumi の .env を流用）
VIDEO_KOBO_ENV = Path("d:/ClaudeCode/video-kobo-rumi/.env")
load_dotenv(VIDEO_KOBO_ENV)
TOKEN = os.environ.get("REPLICATE_API_TOKEN", "")

if not TOKEN or TOKEN.startswith("r8_xxx"):
    print(f"[ERROR] REPLICATE_API_TOKEN が未設定")
    print(f"[INFO] 読込先: {VIDEO_KOBO_ENV}")
    sys.exit(1)

os.environ["REPLICATE_API_TOKEN"] = TOKEN
print(f"[INFO] Token loaded (head: {TOKEN[:12]}...)")

MODEL = "black-forest-labs/flux-1.1-pro"

PATTERNS = [
    {
        "id": "A_watercolor",
        "label": "A: 水彩イラスト風（温かみ・パレ🐵風）",
        "prompt": (
            "Soft Japanese watercolor illustration of a kind elderly Japanese man "
            "in his 70s with white hair and one playful black wavy single hair "
            "standing up on top of his head like an antenna, wearing round glasses "
            "and a cozy blue knitted sweater, warmly shaking hands with an "
            "adorable orange anthropomorphic friendly AI robot character with big "
            "expressive eyes and a sweet smile representing Claude AI. Both "
            "characters are smiling at each other genuinely. Soft morning sunlight "
            "streaming from upper left, gentle pastel pink and cream gradient "
            "background, traditional Japanese watercolor style, kawaii, gentle "
            "brush strokes with subtle color bleeds, heartwarming and cozy "
            "atmosphere, professional book illustration quality. "
            "Composition: two characters centered, looking at each other, "
            "16:9 aspect ratio, no text or letters in image."
        ),
    },
    {
        "id": "B_3d_pixar",
        "label": "B: 3D アニメ風（カラフル・キャッチー・ねぎ風）",
        "prompt": (
            "Vibrant 3D Pixar Disney style illustration of a cheerful elderly "
            "Japanese man in his 70s with white hair and one playful curly black "
            "single hair standing up on top of his head like a charming antenna, "
            "wearing round glasses and a soft blue sweater, joyfully shaking "
            "hands with a cute round orange friendly AI robot character with "
            "large expressive shining eyes and a beaming smile representing "
            "Claude AI. Both smiling warmly at each other. Bright sunny morning, "
            "vibrant cheerful colors, soft pink-orange-cream gradient sky "
            "background, polished 3D render, professional animation studio "
            "quality, dynamic engaging composition, warm soft lighting, "
            "high detail, charming character design, "
            "16:9 aspect ratio, no text or letters in image."
        ),
    },
    {
        "id": "C_minimal_picture_book",
        "label": "C: 絵本ミニマル風（洗練・大人向け・なおき風）",
        "prompt": (
            "Elegant minimalist children's picture book illustration featuring a "
            "serene elderly Japanese man in his 70s with white hair and one "
            "playful single black wavy hair standing up on top of his head, "
            "wearing round glasses and a soft pale blue cardigan, gently shaking "
            "hands with a sleek minimalist orange friendly AI robot companion "
            "with simple expressive eyes representing Claude AI. Both with subtle "
            "gentle smiles. Quiet peaceful morning atmosphere, sophisticated "
            "muted pastel palette of cream, dusty pink and warm orange, clean "
            "elegant flat illustration style with subtle textures, refined and "
            "calm composition, high-end picture book aesthetic, generous white "
            "space, premium feel, "
            "16:9 aspect ratio, no text or letters in image."
        ),
    },
]


def generate_one(pattern: dict) -> tuple[str, Path | None, str]:
    """1つのプロンプトで画像生成→保存"""
    pid = pattern["id"]
    print(f"\n[{pid}] Generating...")
    print(f"    {pattern['label']}")
    try:
        output = replicate.run(
            MODEL,
            input={
                "prompt": pattern["prompt"],
                "aspect_ratio": "16:9",
                "output_format": "png",
                "output_quality": 95,
                "safety_tolerance": 2,
                "prompt_upsampling": True,
            },
        )
        # output is FileOutput or list[FileOutput] or URL string
        if isinstance(output, list):
            url_or_file = output[0]
        else:
            url_or_file = output

        # 取得
        if hasattr(url_or_file, "read"):
            data = url_or_file.read()
        else:
            url = str(url_or_file)
            with httpx.Client(timeout=90) as client:
                resp = client.get(url)
                resp.raise_for_status()
                data = resp.content

        out_path = OUT_DIR / f"note_cover_{pid}.png"
        out_path.write_bytes(data)
        size_kb = out_path.stat().st_size / 1024
        print(f"[{pid}] OK: {out_path.name} ({size_kb:.0f} KB)")
        return pid, out_path, ""
    except Exception as e:
        msg = f"{type(e).__name__}: {e}"
        print(f"[{pid}] ERROR: {msg}")
        return pid, None, msg


def main():
    print("=" * 60)
    print("note カバー画像 AI 生成（Replicate Flux 1.1 Pro）")
    print(f"パターン数: {len(PATTERNS)}")
    print(f"想定コスト: ${0.04 * len(PATTERNS):.2f} (約¥{int(6 * len(PATTERNS))})")
    print(f"出力先: {OUT_DIR}")
    print("=" * 60)

    # 並列実行
    results = []
    with ThreadPoolExecutor(max_workers=3) as ex:
        futures = {ex.submit(generate_one, p): p["id"] for p in PATTERNS}
        for future in as_completed(futures):
            results.append(future.result())

    # サマリー
    print("\n" + "=" * 60)
    print("結果")
    success = [r for r in results if r[1] is not None]
    fail = [r for r in results if r[1] is None]
    print(f"  成功: {len(success)} / {len(PATTERNS)}")
    if fail:
        print(f"  失敗:")
        for pid, _, err in fail:
            print(f"    {pid}: {err}")

    # 比較画像生成（成功分のみ）
    if len(success) >= 1:
        make_comparison(success)


def make_comparison(success: list[tuple[str, Path, str]]) -> None:
    """3案を横に並べた比較画像を作る"""
    from PIL import ImageDraw, ImageFont

    def find_jp_font(size: int) -> ImageFont.FreeTypeFont:
        for p in [
            "C:/Windows/Fonts/YuGothB.ttc",
            "C:/Windows/Fonts/meiryob.ttc",
            "C:/Windows/Fonts/msgothic.ttc",
        ]:
            if Path(p).exists():
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    continue
        return ImageFont.load_default()

    pattern_lookup = {p["id"]: p for p in PATTERNS}

    card_w = 560
    card_h = int(card_w * 9 / 16) + 90  # 画像 + ラベル
    cols = len(success)
    gap = 20
    margin = 40
    title_h = 100
    total_w = card_w * cols + gap * (cols - 1) + margin * 2
    total_h = title_h + card_h + margin * 2

    canvas = Image.new("RGB", (total_w, total_h), (245, 245, 248))
    draw = ImageDraw.Draw(canvas)

    f_h1 = find_jp_font(36)
    f_label = find_jp_font(22)

    draw.text((margin, 30), "AI生成 note カバー 3案 比較",
              font=f_h1, fill=(30, 30, 40))
    draw.text((margin, 75),
              "好きな案の番号（A/B/C）を教えてください。微調整も可能です。",
              font=find_jp_font(18), fill=(100, 100, 110))

    x = margin
    y = title_h + margin
    for pid, path, _ in success:
        img = Image.open(path).convert("RGB")
        img_w_in = card_w
        img_h_in = int(card_w * 9 / 16)
        img_resized = img.resize((img_w_in, img_h_in), Image.Resampling.LANCZOS)
        canvas.paste(img_resized, (x, y))
        # ラベル
        label = pattern_lookup[pid]["label"]
        draw.text((x + 10, y + img_h_in + 12), label,
                  font=f_label, fill=(30, 30, 40))
        # 枠
        draw.rectangle((x - 1, y - 1, x + img_w_in, y + img_h_in),
                       outline=(220, 220, 230), width=2)
        x += card_w + gap

    out_path = ROOT / "output" / "cover_images" / "ai_cover_comparison.png"
    canvas.save(out_path, "PNG", optimize=True)
    print(f"\n[OK] 比較画像保存: {out_path}")


if __name__ == "__main__":
    main()
