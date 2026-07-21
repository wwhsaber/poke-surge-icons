#!/usr/bin/env python3
"""
generate_popular_showcase.py
合成人气宝可梦皮卡丘风格极简矢量徽章图标展示图 (preview/popular-pikachu-style-showcase.png)
"""

from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

POPULAR_SHOWCASE = [
    (1, "001-bulbasaur.png", "妙蛙种子", "Bulbasaur"),
    (4, "004-charmander.png", "小火龙", "Charmander"),
    (7, "007-squirtle.png", "杰尼龟", "Squirtle"),
    (25, "025-pikachu.png", "皮卡丘", "Pikachu"),
    (26, "026-raichu.png", "雷丘", "Raichu"),
    (37, "037-vulpix.png", "六尾", "Vulpix"),
    (39, "039-jigglypuff.png", "胖丁", "Jigglypuff"),
    (52, "052-meowth.png", "喵喵", "Meowth"),
    (54, "054-psyduck.png", "可达鸭", "Psyduck"),
    (94, "094-gengar.png", "耿鬼", "Gengar"),
    (130, "130-gyarados.png", "暴鲤龙", "Gyarados"),
    (133, "133-eevee.png", "伊布", "Eevee"),
    (143, "143-snorlax.png", "卡比兽", "Snorlax"),
    (149, "149-dragonite.png", "快龙", "Dragonite"),
    (150, "150-mewtwo.png", "超梦", "Mewtwo"),
    (151, "151-mew.png", "梦幻", "Mew")
]

def make_showcase():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    width = 1000
    height = 760

    img = Image.new("RGBA", (width, height), (18, 21, 28, 255))
    draw = ImageDraw.Draw(img)

    # Header
    draw.text((40, 25), "POPULAR POKÉMON PIKACHU STYLE BADGE SHOWCASE", fill=(255, 215, 0, 255))
    draw.text((40, 55), "108 x 108 RGBA PNG Minimalist Flat Vector Badge Icons (100% Matching Pikachu / Eevee / Snorlax)", fill=(170, 180, 200, 255))

    # Render 4 rows of 4
    for idx, (num, filename, name_zh, name_en) in enumerate(POPULAR_SHOWCASE):
        col = idx % 4
        row = idx // 4
        x = 50 + col * 220
        y = 100 + row * 160

        # Card container background
        draw.rounded_rectangle([x, y, x + 195, y + 145], radius=14, fill=(28, 33, 44, 255), outline=(50, 60, 80, 255), width=2)

        icon_file = DEX_DIR / filename
        if icon_file.exists():
            with Image.open(icon_file) as icon:
                resized = icon.resize((84, 84), Image.Resampling.LANCZOS)
                img.paste(resized, (x + 55, y + 15), resized)

        draw.text((x + 55, y + 105), f"#{num:03d} {name_zh}", fill=(240, 245, 255, 255))
        draw.text((x + 60, y + 123), name_en, fill=(140, 150, 170, 255))

    out_file = PREVIEW_DIR / "popular-pikachu-style-showcase.png"
    img.save(out_file, "PNG")
    print(f"✅ 成功合成人气精灵皮卡丘风格展示图: {out_file.relative_to(WORKSPACE_DIR)}")

if __name__ == "__main__":
    make_showcase()
