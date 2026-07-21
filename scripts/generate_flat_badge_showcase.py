#!/usr/bin/env python3
"""
generate_flat_badge_showcase.py
合成前 10 个宝可梦极简扁平徽章图标预览图 (preview/dex10-flat-badge-showcase.png)
"""

from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

POKEMON_LIST = [
    (1, "001-bulbasaur.png", "妙蛙种子", "Bulbasaur"),
    (2, "002-ivysaur.png", "妙蛙草", "Ivysaur"),
    (3, "003-venusaur.png", "妙蛙花", "Venusaur"),
    (4, "004-charmander.png", "小火龙", "Charmander"),
    (5, "005-charmeleon.png", "火恐龙", "Charmeleon"),
    (6, "006-charizard.png", "喷火龙", "Charizard"),
    (7, "007-squirtle.png", "杰尼龟", "Squirtle"),
    (8, "008-wartortle.png", "卡咪龟", "Wartortle"),
    (9, "009-blastoise.png", "水箭龟", "Blastoise"),
    (10, "010-caterpie.png", "绿毛虫", "Caterpie")
]

def make_showcase():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    width = 1000
    height = 460

    img = Image.new("RGBA", (width, height), (18, 21, 28, 255))
    draw = ImageDraw.Draw(img)

    # Header
    draw.text((40, 25), "POKÉMON BADGE STYLE (#001 - #010) FLAT VECTOR SHOWCASE", fill=(255, 215, 0, 255))
    draw.text((40, 55), "108 x 108 RGBA PNG Minimalist Flat Badge Icons (Matching reject.png & manual.png)", fill=(170, 180, 200, 255))

    # Render 2 rows of 5
    for idx, (num, filename, name_zh, name_en) in enumerate(POKEMON_LIST):
        col = idx % 5
        row = idx // 5
        x = 40 + col * 185
        y = 100 + row * 170

        # Card container background
        draw.rounded_rectangle([x, y, x + 165, y + 150], radius=14, fill=(28, 33, 44, 255), outline=(50, 60, 80, 255), width=2)

        icon_file = DEX_DIR / filename
        if icon_file.exists():
            with Image.open(icon_file) as icon:
                resized = icon.resize((84, 84), Image.Resampling.LANCZOS)
                img.paste(resized, (x + 40, y + 15), resized)

        draw.text((x + 45, y + 105), f"#{num:03d} {name_zh}", fill=(240, 245, 255, 255))
        draw.text((x + 50, y + 125), name_en, fill=(140, 150, 170, 255))

    out_file = PREVIEW_DIR / "dex10-flat-badge-showcase.png"
    img.save(out_file, "PNG")
    print(f"✅ 成功合成极简扁平徽章展示图: {out_file.relative_to(WORKSPACE_DIR)}")

if __name__ == "__main__":
    make_showcase()
