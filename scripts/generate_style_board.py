#!/usr/bin/env python3
"""
generate_style_board.py
合成 preview/style-board.png 展示图，供 README 与预览页面展示
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
ICONS_DIR = WORKSPACE_DIR / "icons"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

def create_board():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    width = 960
    height = 540

    board = Image.new("RGBA", (width, height), (22, 24, 29, 255))
    draw = ImageDraw.Draw(board)

    # Title Header
    draw.text((40, 30), "POKE-SURGE-ICONS", fill=(255, 215, 0, 255))
    draw.text((40, 60), "v0.1 Surge Semantic Icons Preview (Color vs Badge)", fill=(180, 190, 205, 255))

    # Dark Card Panel (Left)
    draw.rounded_rectangle([40, 100, 460, 500], radius=16, fill=(32, 36, 45, 255), outline=(50, 55, 70, 255))
    draw.text((60, 115), "Color Style (Transparent)", fill=(240, 245, 255, 255))

    # Light Card Panel (Right)
    draw.rounded_rectangle([500, 100, 920, 500], radius=16, fill=(245, 247, 250, 255), outline=(210, 215, 225, 255))
    draw.text((520, 115), "Badge Style (Attribute Badges)", fill=(30, 35, 45, 255))

    sample_icons = ["global.png", "proxy.png", "direct.png", "auto.png", "manual.png", "ai.png", "streaming.png", "game.png"]

    # Render Color Icons on Dark panel
    for idx, icon_name in enumerate(sample_icons):
        col = idx % 4
        row = idx // 4
        x = 65 + col * 95
        y = 160 + row * 160

        icon_path = ICONS_DIR / "color" / icon_name
        if icon_path.exists():
            with Image.open(icon_path) as icon:
                # Resize to 72x72 for grid display
                icon_resized = icon.resize((72, 72), Image.Resampling.LANCZOS)
                board.paste(icon_resized, (x, y), icon_resized)
                draw.text((x + 10, y + 80), icon_name.replace(".png", ""), fill=(170, 180, 200, 255))

    # Render Badge Icons on Light panel
    for idx, icon_name in enumerate(sample_icons):
        col = idx % 4
        row = idx // 4
        x = 525 + col * 95
        y = 160 + row * 160

        icon_path = ICONS_DIR / "badge" / icon_name
        if icon_path.exists():
            with Image.open(icon_path) as icon:
                icon_resized = icon.resize((72, 72), Image.Resampling.LANCZOS)
                board.paste(icon_resized, (x, y), icon_resized)
                draw.text((x + 10, y + 80), icon_name.replace(".png", ""), fill=(60, 70, 90, 255))

    out_file = PREVIEW_DIR / "style-board.png"
    board.save(out_file, "PNG")
    print(f"✅ 成功产出 {out_file.relative_to(WORKSPACE_DIR)}")

if __name__ == "__main__":
    create_board()
