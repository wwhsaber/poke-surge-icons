#!/usr/bin/env python3
"""
generate_popular50_showcase.py
合成全世代 (Gen 1 ~ Gen 9) 全球 TOP 50 宝可梦极简矢量徽章图标展示图 (preview/popular50-all-gens-showcase.png)
"""

from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
POPULAR_DIR = WORKSPACE_DIR / "icons" / "popular"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

# Top 20 for preview poster grid
POSTER_LIST = [
    (1, "01-greninja.png", "甲贺忍蛙", "Greninja"),
    (2, "02-lucario.png", "路卡利欧", "Lucario"),
    (3, "03-mimikyu.png", "谜拟丘", "Mimikyu"),
    (4, "04-charizard.png", "喷火龙", "Charizard"),
    (5, "05-umbreon.png", "月亮伊布", "Umbreon"),
    (6, "06-sylveon.png", "仙子伊布", "Sylveon"),
    (7, "07-garchomp.png", "烈咬陆鲨", "Garchomp"),
    (8, "08-rayquaza.png", "烈空坐", "Rayquaza"),
    (9, "09-gardevoir.png", "沙奈朵", "Gardevoir"),
    (10, "10-gengar.png", "耿鬼", "Gengar"),
    (11, "11-dragapult.png", "多龙巴鲁托", "Dragapult"),
    (12, "12-tyranitar.png", "班基拉斯", "Tyranitar"),
    (13, "13-bulbasaur.png", "妙蛙种子", "Bulbasaur"),
    (19, "19-pikachu.png", "皮卡丘", "Pikachu"),
    (20, "20-eevee.png", "伊布", "Eevee"),
    (44, "44-tinkaton.png", "巨锻匠", "Tinkaton"),
    (45, "45-meowscarada.png", "魔幻假面喵", "Meowscarada"),
    (46, "46-koraidon.png", "故勒顿", "Koraidon"),
    (47, "47-miraidon.png", "密勒顿", "Miraidon"),
    (50, "50-infernape.png", "烈焰猴", "Infernape")
]

def make_showcase():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    width = 1100
    height = 780

    img = Image.new("RGBA", (width, height), (18, 21, 28, 255))
    draw = ImageDraw.Draw(img)

    # Header
    draw.text((40, 25), "POKÉMON OF THE YEAR: GLOBAL TOP 50 POPULAR POKÉMON (GEN 1 - GEN 9)", fill=(255, 215, 0, 255))
    draw.text((40, 55), "Icons stored in new folder icons/popular/ (108 x 108 RGBA PNG Pikachu Flat Badge Style)", fill=(170, 180, 200, 255))

    # Render 4 rows of 5
    for idx, (rank, filename, name_zh, name_en) in enumerate(POSTER_LIST):
        col = idx % 5
        row = idx // 5
        x = 40 + col * 205
        y = 100 + row * 160

        # Card container background
        draw.rounded_rectangle([x, y, x + 185, y + 145], radius=14, fill=(28, 33, 44, 255), outline=(50, 60, 80, 255), width=2)

        icon_file = POPULAR_DIR / filename
        if icon_file.exists():
            with Image.open(icon_file) as icon:
                resized = icon.resize((80, 80), Image.Resampling.LANCZOS)
                img.paste(resized, (x + 52, y + 15), resized)

        draw.text((x + 45, y + 102), f"Top {rank:02d} {name_zh}", fill=(240, 245, 255, 255))
        draw.text((x + 50, y + 120), name_en, fill=(140, 150, 170, 255))

    out_file = PREVIEW_DIR / "popular50-all-gens-showcase.png"
    img.save(out_file, "PNG")
    print(f"✅ 成功合成全世代 TOP 50 人气精灵展示图: {out_file.relative_to(WORKSPACE_DIR)}")

if __name__ == "__main__":
    make_showcase()
