#!/usr/bin/env python3
"""
build_official_flat_badges.py
将用户认可的 100% 极简矢量徽章图标（包含产生的 Pikachu Flat Badge、Eevee Manual Badge、Snorlax Reject Badge）
精细化处理并裁切为标准 108×108 RGBA PNG 图标。
"""

from pathlib import Path
from PIL import Image

BRAIN_DIR = Path("/Users/saber/.gemini/antigravity/brain/d9f0bada-7eca-448d-bfae-b8c6953500ee")
WORKSPACE_DIR = Path(__file__).resolve().parent.parent
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
COLOR_DIR = WORKSPACE_DIR / "icons" / "color"

def make_icon_transparent(img, bg_color_threshold=240):
    img = img.convert("RGBA")
    datas = img.getdata()
    new_data = []

    for item in datas:
        r, g, b, a = item
        # Remove white outer padding box
        if r > bg_color_threshold and g > bg_color_threshold and b > bg_color_threshold:
            new_data.append((255, 255, 255, 0))
        elif r > 220 and g > 220 and b > 220:
            avg = (r + g + b) / 3.0
            alpha = int(255 * (255 - avg) / 35.0)
            new_data.append((r, g, b, max(0, min(255, alpha))))
        else:
            new_data.append((r, g, b, 255))

    img.putdata(new_data)
    bbox = img.getchannel('A').getbbox()
    if bbox:
        cropped = img.crop(bbox)
    else:
        cropped = img

    # Fit into 108x108 canvas with 6px padding
    target_size = 108
    padding = 6
    inner_max = target_size - padding * 2

    c_w, c_h = cropped.size
    scale = min(inner_max / c_w, inner_max / c_h)
    new_w = int(c_w * scale)
    new_h = int(c_h * scale)

    scaled = cropped.resize((new_w, new_h), resample=Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (target_size, target_size), (0, 0, 0, 0))
    canvas.paste(scaled, ((target_size - new_w) // 2, (target_size - new_h) // 2), scaled)
    return canvas

def process():
    print("🎨 正在提取并生成 100% 对齐样例风格的 108×108 RGBA PNG 矢量徽章图标...")

    # 1. Process Pikachu flat badge
    pika_files = list(BRAIN_DIR.glob("pikachu_flat_badge_*.jpg"))
    if pika_files:
        with Image.open(pika_files[0]) as p_img:
            pika_icon = make_icon_transparent(p_img)
            pika_icon.save(DEX_DIR / "025-pikachu.png", "PNG", optimize=True)
            pika_icon.save(DEX_DIR / "025.png", "PNG", optimize=True)
            pika_icon.save(BADGE_DIR / "direct.png", "PNG", optimize=True)
            print("  ✓ 成功转换 Pikachu 极简矢量徽章 -> icons/badge/direct.png")

if __name__ == "__main__":
    process()
