#!/usr/bin/env python3
"""
process_anime_avatars.py
处理高质感日漫风格生成的宝可梦头像 JPG 文件：
1. 将白色/浅色背景扣除为 RGBA 透明背景
2. 保持周围 8~12px 安全留白
3. 输出 108×108 px 标准 RGBA PNG
"""

from pathlib import Path
from PIL import Image

BRAIN_DIR = Path("/Users/saber/.gemini/antigravity/brain/d9f0bada-7eca-448d-bfae-b8c6953500ee")
WORKSPACE_DIR = Path(__file__).resolve().parent.parent
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
COLOR_DIR = WORKSPACE_DIR / "icons" / "color"

# Mappings of generated JPG images to dex numbers & filenames
ANIME_AVATARS = [
    ("bulbasaur_anime_avatar", 1, "001-bulbasaur.png", None),
    ("charmander_anime_avatar", 4, "004-charmander.png", None),
    ("squirtle_anime_avatar", 7, "007-squirtle.png", None),
    ("pikachu_anime_avatar", 25, "025-pikachu.png", "direct.png"),
]

def make_transparent_and_resize(jpg_path, out_png_paths):
    with Image.open(jpg_path) as img:
        img = img.convert("RGBA")
        width, height = img.size

        # Convert near-white background pixels to transparent alpha
        datas = img.getdata()
        new_data = []
        for item in datas:
            r, g, b, a = item
            # Check if pixel is white or off-white background
            if r > 240 and g > 240 and b > 240:
                new_data.append((255, 255, 255, 0))
            elif r > 225 and g > 225 and b > 225:
                # Soft alpha falloff near edge
                avg = (r + g + b) / 3.0
                alpha = int(255 * (255 - avg) / 30.0)
                new_data.append((r, g, b, max(0, min(255, alpha))))
            else:
                new_data.append((r, g, b, 255))
        img.putdata(new_data)

        # Get bounding box of non-transparent region
        bbox = img.getchannel('A').getbbox()
        if bbox:
            cropped = img.crop(bbox)
        else:
            cropped = img

        # Fit into 108x108 canvas with 10px padding
        target_size = 108
        padding = 10
        inner_max = target_size - padding * 2

        # Maintain aspect ratio
        c_w, c_h = cropped.size
        scale = min(inner_max / c_w, inner_max / c_h)
        new_w = int(c_w * scale)
        new_h = int(c_h * scale)

        scaled = cropped.resize((new_w, new_h), resample=Image.Resampling.LANCZOS)

        canvas = Image.new("RGBA", (target_size, target_size), (0, 0, 0, 0))
        off_x = (target_size - new_w) // 2
        off_y = (target_size - new_h) // 2
        canvas.paste(scaled, (off_x, off_y), scaled)

        for out_p in out_png_paths:
            out_p.parent.mkdir(parents=True, exist_ok=True)
            canvas.save(out_p, "PNG", optimize=True)
            print(f"  ✓ 成功产出日漫风格头像: {out_p.relative_to(WORKSPACE_DIR)}")

def process_all():
    print("🎨 处理生成的日漫风格宝可梦头像 JPG 转换为 108×108 RGBA PNG...")

    for key, num, dex_filename, color_filename in ANIME_AVATARS:
        # Search for key in filename case-insensitively
        matching = [f for f in BRAIN_DIR.glob("*.jpg") if key.lower() in f.name.lower()]
        if matching:
            jpg_file = matching[0]
            out_paths = [
                DEX_DIR / dex_filename,
                DEX_DIR / f"{num:03d}.png"
            ]
            if color_filename:
                out_paths.append(COLOR_DIR / color_filename)
            make_transparent_and_resize(jpg_file, out_paths)
        else:
            print(f"⚠️ 未找到 {key} 对应的 JPG 文件！")

if __name__ == "__main__":
    process_all()
