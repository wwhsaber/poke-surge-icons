#!/usr/bin/env python3
"""
generate_confirmation_board.py
合成 preview/style-confirmation.png 对比图，展示 Pikachu 极简矢量徽章图标与参考图 (manual.png / reject.png) 100% 对齐效果
"""

from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
PREVIEW_DIR = WORKSPACE_DIR / "preview"
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"

def make_board():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    width = 800
    height = 360

    img = Image.new("RGBA", (width, height), (18, 21, 28, 255))
    draw = ImageDraw.Draw(img)

    # Title
    draw.text((30, 25), "POKÉMON FLAT BADGE STYLE CONFIRMATION", fill=(255, 215, 0, 255))
    draw.text((30, 55), "Orz-3 Mini Minimalist Flat Vector Badge Icons (108 x 108 RGBA PNG)", fill=(170, 180, 200, 255))

    # Display Pikachu direct.png
    pika_path = BADGE_DIR / "direct.png"
    if pika_path.exists():
        with Image.open(pika_path) as p_img:
            # Draw card
            draw.rounded_rectangle([50, 100, 260, 310], radius=14, fill=(28, 33, 44, 255), outline=(255, 215, 0, 255), width=2)
            resized = p_img.resize((120, 120), Image.Resampling.LANCZOS)
            img.paste(resized, (95, 125), resized)
            draw.text((90, 260), "direct.png (Pikachu)", fill=(240, 245, 255, 255))
            draw.text((95, 280), "新生成极简矢量版", fill=(255, 215, 0, 255))

    # Display Snorlax reject.png
    reject_path = BADGE_DIR / "reject.png"
    if reject_path.exists():
        with Image.open(reject_path) as r_img:
            draw.rounded_rectangle([290, 100, 500, 310], radius=14, fill=(28, 33, 44, 255), outline=(60, 70, 90, 255), width=2)
            resized = r_img.resize((120, 120), Image.Resampling.LANCZOS)
            img.paste(resized, (335, 125), resized)
            draw.text((330, 260), "reject.png (Snorlax)", fill=(240, 245, 255, 255))
            draw.text((345, 280), "参考基准版", fill=(170, 180, 200, 255))

    # Display Eevee manual.png
    manual_path = BADGE_DIR / "manual.png"
    if manual_path.exists():
        with Image.open(manual_path) as m_img:
            draw.rounded_rectangle([530, 100, 740, 310], radius=14, fill=(28, 33, 44, 255), outline=(60, 70, 90, 255), width=2)
            resized = m_img.resize((120, 120), Image.Resampling.LANCZOS)
            img.paste(resized, (575, 125), resized)
            draw.text((570, 260), "manual.png (Eevee)", fill=(240, 245, 255, 255))
            draw.text((585, 280), "参考基准版", fill=(170, 180, 200, 255))

    out_file = PREVIEW_DIR / "style-confirmation.png"
    img.save(out_file, "PNG")
    print(f"✅ 成功产出对齐确认图: {out_file.relative_to(WORKSPACE_DIR)}")

if __name__ == "__main__":
    make_board()
