#!/usr/bin/env python3
"""
composite_japanese_anime_badges.py
将真实日漫风格 (Japanese Anime Artwork) 宝可梦头像与精致圆徽章 (Double Thin Ring Border)
合成出兼具日漫插画与 108×108 RGBA PNG 徽章质感的高清图标。
"""

from pathlib import Path
from PIL import Image, ImageDraw

BRAIN_DIR = Path("/Users/saber/.gemini/antigravity/brain/d9f0bada-7eca-448d-bfae-b8c6953500ee")
WORKSPACE_DIR = Path(__file__).resolve().parent.parent
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

RENDER_SIZE = 432
TARGET_SIZE = 108

# Mappings of JPG files to dex numbers & badge colors
ANIME_MAP = [
    ("bulbasaur_anime", 1, "bulbasaur", (40, 160, 130)),
    ("ivysaur_anime", 2, "ivysaur", (30, 140, 110)),
    ("venusaur_anime", 3, "venusaur", (20, 120, 95)),
    ("charmander_anime", 4, "charmander", (240, 110, 30)),
    ("charmeleon_anime", 5, "charmeleon", (210, 50, 30)),
    ("charizard_anime", 6, "charizard", (220, 85, 20)),
    ("squirtle_anime", 7, "squirtle", (60, 160, 230)),
    ("pikachu_anime", 25, "pikachu", (245, 195, 30)),
]

def make_anime_badge(jpg_path, bg_color):
    with Image.open(jpg_path) as img:
        img = img.convert("RGBA")

        # 1. Remove white background to alpha
        datas = img.getdata()
        new_data = []
        for item in datas:
            r, g, b, a = item
            if r > 235 and g > 235 and b > 235:
                new_data.append((255, 255, 255, 0))
            elif r > 215 and g > 215 and b > 215:
                avg = (r + g + b) / 3.0
                alpha = int(255 * (255 - avg) / 40.0)
                new_data.append((r, g, b, max(0, min(255, alpha))))
            else:
                new_data.append((r, g, b, 255))
        img.putdata(new_data)

        # Crop to character bounding box
        bbox = img.getchannel('A').getbbox()
        cropped = img.crop(bbox) if bbox else img

        # 2. Create Badge Canvas (432x432)
        canvas = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
        draw = ImageDraw.Draw(canvas)

        cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
        r_outer = RENDER_SIZE * 0.412 # (~44.5px in 108px)

        # Flat Element Color Badge Fill
        draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(bg_color[0], bg_color[1], bg_color[2], 255))

        # Double Thin White Ring Border
        draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=(30, 30, 35, 255), width=6)
        r_ring = r_outer - 12
        draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=(255, 255, 255, 230), width=5)

        # 3. Scale Anime Character to fit inside badge circle (70% size)
        max_char_size = int(RENDER_SIZE * 0.65)
        c_w, c_h = cropped.size
        scale = min(max_char_size / c_w, max_char_size / c_h)
        n_w = int(c_w * scale)
        n_h = int(c_h * scale)

        scaled = cropped.resize((n_w, n_h), resample=Image.Resampling.LANCZOS)

        # Paste character centered inside badge
        paste_x = (RENDER_SIZE - n_w) // 2
        paste_y = (RENDER_SIZE - n_h) // 2 + 5
        canvas.paste(scaled, (paste_x, paste_y), scaled)

        # 4. Downsample to 108x108 RGBA PNG
        final_png = canvas.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
        return final_png

def process():
    print("🎨 合成真实日漫风格 (Japanese Anime Artwork) 宝可梦圆徽章图标...")

    for key, num, name_en, bg_color in ANIME_MAP:
        matching = [f for f in BRAIN_DIR.glob("*.jpg") if key.lower() in f.name.lower()]
        if matching:
            jpg_file = matching[0]
            icon_png = make_anime_badge(jpg_file, bg_color)

            filename1 = f"{num:03d}-{name_en}.png"
            filename2 = f"{num:03d}.png"

            icon_png.save(DEX_DIR / filename1, "PNG", optimize=True)
            icon_png.save(DEX_DIR / filename2, "PNG", optimize=True)

            if name_en == "pikachu":
                icon_png.save(BADGE_DIR / "direct.png", "PNG", optimize=True)

            print(f"  ✓ 已完成日漫徽章: #{num:03d} {name_en}")

if __name__ == "__main__":
    process()
