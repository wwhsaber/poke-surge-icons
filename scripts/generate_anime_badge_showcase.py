#!/usr/bin/env python3
"""
generate_anime_badge_showcase.py
合成真实日漫插画徽章图标展示图 (preview/anime-badge-showcase.png)
"""

from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

ANIME_LIST = [
    (1, "001-bulbasaur.png", "妙蛙种子", "Bulbasaur"),
    (2, "002-ivysaur.png", "妙蛙草", "Ivysaur"),
    (3, "003-venusaur.png", "妙蛙花", "Venusaur"),
    (4, "004-charmander.png", "小火龙", "Charmander"),
    (5, "005-charmeleon.png", "火恐龙", "Charmeleon"),
    (6, "006-charizard.png", "喷火龙", "Charizard"),
    (7, "007-squirtle.png", "杰尼龟", "Squirtle"),
    (25, "025-pikachu.png", "皮卡丘", "Pikachu")
]

def make_showcase():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    width = 960
    height = 440

    img = Image.new("RGBA", (width, height), (18, 21, 28, 255))
    draw = ImageDraw.Draw(img)

    # Header
    draw.text((40, 25), "POKÉMON JAPANESE ANIME BADGE SHOWCASE", fill=(255, 215, 0, 255))
    draw.text((40, 55), "108 x 108 RGBA PNG Authentic Japanese Anime Artwork inside Double-Ring Circular Badges", fill=(170, 180, 200, 255))

    # Render 2 rows of 4
    for idx, (num, filename, name_zh, name_en) in enumerate(ANIME_LIST):
        col = idx % 4
        row = idx // 4
        x = 50 + col * 220
        y = 100 + row * 165

        # Card container background
        draw.rounded_rectangle([x, y, x + 195, y + 145], radius=14, fill=(28, 33, 44, 255), outline=(50, 60, 80, 255), width=2)

        icon_file = DEX_DIR / filename
        if icon_file.exists():
            with Image.open(icon_file) as icon:
                resized = icon.resize((84, 84), Image.Resampling.LANCZOS)
                img.paste(resized, (x + 55, y + 15), resized)

        draw.text((x + 60, y + 105), f"#{num:03d} {name_zh}", fill=(240, 245, 255, 255))
        draw.text((x + 65, y + 123), name_en, fill=(140, 150, 170, 255))

    out_file = PREVIEW_DIR / "anime-badge-showcase.png"
    img.save(out_file, "PNG")
    print(f"✅ 成功合成日漫风格徽章展示图: {out_file.relative_to(WORKSPACE_DIR)}")

if __name__ == "__main__":
    make_showcase()
