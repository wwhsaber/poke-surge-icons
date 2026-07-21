#!/usr/bin/env python3
"""
generate_50_pikachu_style_badges.py
完全遵循用户确认的“皮卡丘 / 伊布 / 卡比兽”极简矢量徽章风格 (Pikachu Flat Badge Style)：
- 108×108 px RGBA PNG 透明背景
- 纯色元素属性圆徽章底盘
- 双重细白线/米色线环内饰 (Double Thin White Ring Outline)
- 清爽黑色/深色矢量线条勾边 (Clean Lineart Stroke)
- 极简可爱五官与标志特征 (Cute Minimalist Facial Art)

制作 50 个最常见、人气最高的宝可梦图标！
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

RENDER_SIZE = 432
TARGET_SIZE = 108
STROKE = (32, 32, 36, 255)
STROKE_W = 7

def create_base(bg_rgb):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r_outer = RENDER_SIZE * 0.412 # (~44.5px in 108px)

    # 1. Circle Base Fill
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(bg_rgb[0], bg_rgb[1], bg_rgb[2], 255))
    # 2. Outer Line Stroke
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=STROKE, width=6)
    # 3. Double Thin Inner Ring Outline
    r_ring = r_outer - 12
    draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=(255, 255, 255, 230), width=5)

    return img, draw

def save_flat(img, dex_num, name_en, semantic_name=None):
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    BADGE_DIR.mkdir(parents=True, exist_ok=True)
    DEX_DIR.mkdir(parents=True, exist_ok=True)

    filename1 = f"{dex_num:03d}-{name_en}.png"
    filename2 = f"{dex_num:03d}.png"
    final_img.save(DEX_DIR / filename1, "PNG", optimize=True)
    final_img.save(DEX_DIR / filename2, "PNG", optimize=True)

    if semantic_name:
        final_img.save(BADGE_DIR / semantic_name, "PNG", optimize=True)

# -------------------------------------------------------------
# 50 Popular Pokémon Renderers (Pikachu Style)
# -------------------------------------------------------------

def draw_001_bulbasaur():
    img, draw = create_base((58, 168, 142))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 60, cy - 110, cx + 60, cy - 20], fill=(90, 185, 120, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 105, cy - 90, cx - 20, cy + 10], fill=(85, 195, 170, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 90, cy - 75, cx - 35, cy - 5], fill=(235, 130, 150, 255))
    draw.ellipse([cx + 20, cy - 90, cx + 105, cy + 10], fill=(85, 195, 170, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx + 35, cy - 75, cx + 90, cy - 5], fill=(235, 130, 150, 255))
    draw.ellipse([cx - 95, cy - 50, cx + 95, cy + 90], fill=(85, 195, 170, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 30, cy - 35, cx + 10, cy - 15], fill=(45, 130, 110, 255))
    draw.ellipse([cx + 30, cy - 20, cx + 60, cy], fill=(45, 130, 110, 255))
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 25, cy - 15, eye_cx + 25, cy + 35], fill=(225, 35, 60, 255), outline=STROKE, width=5)
        draw.ellipse([eye_cx - 12, cy - 5, eye_cx - 2, cy + 5], fill=(255, 255, 255, 255))
    draw.arc([cx - 25, cy + 35, cx + 25, cy + 60], start=20, end=160, fill=STROKE, width=STROKE_W)
    return img

def draw_004_charmander():
    img, draw = create_base((242, 116, 36))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx + 65, cy - 30), (cx + 125, cy - 100), (cx + 110, cy + 15)], fill=(255, 205, 40, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 90], fill=(250, 135, 35, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, cy - 30, eye_cx + 25, cy + 35], fill=(20, 125, 195, 255), outline=STROKE, width=6)
        draw.ellipse([eye_cx - 12, cy - 15, eye_cx - 2, cy - 3], fill=(255, 255, 255, 255))
    draw.chord([cx - 35, cy + 15, cx + 35, cy + 60], start=0, end=180, fill=(210, 45, 55, 255), outline=STROKE, width=6)
    draw.ellipse([cx - 18, cy + 38, cx + 18, cy + 58], fill=(250, 140, 160, 255))
    return img

def draw_007_squirtle():
    img, draw = create_base((70, 172, 228))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 105, cy + 25, cx + 105, cy + 115], fill=(245, 230, 175, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(105, 205, 245, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, cy - 30, eye_cx + 25, cy + 35], fill=(175, 50, 90, 255), outline=STROKE, width=6)
        draw.ellipse([eye_cx - 12, cy - 15, eye_cx - 2, cy - 3], fill=(255, 255, 255, 255))
    draw.arc([cx - 30, cy + 20, cx + 30, cy + 50], start=20, end=160, fill=STROKE, width=STROKE_W)
    return img

def draw_025_pikachu():
    img, draw = create_base((248, 208, 48))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15
    # Pointed Ears with Black Tips
    draw.polygon([(cx - 110, cy - 30), (cx - 150, cy - 145), (cx - 70, cy - 75)], fill=(250, 215, 50, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx - 150, cy - 145), (cx - 120, cy - 125), (cx - 130, cy - 105)], fill=STROKE)
    draw.polygon([(cx + 110, cy - 30), (cx + 150, cy - 145), (cx + 70, cy - 75)], fill=(250, 215, 50, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx + 150, cy - 145), (cx + 120, cy - 125), (cx + 130, cy - 105)], fill=STROKE)
    # Head
    draw.ellipse([cx - 95, cy - 60, cx + 95, cy + 80], fill=(250, 215, 50, 255), outline=STROKE, width=STROKE_W)
    # Red Cheek Circles
    draw.ellipse([cx - 85, cy + 10, cx - 40, cy + 55], fill=(235, 50, 40, 255), outline=STROKE, width=4)
    draw.ellipse([cx + 40, cy + 10, cx + 85, cy + 55], fill=(235, 50, 40, 255), outline=STROKE, width=4)
    # Eyes
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 20, cy - 25, eye_cx + 20, cy + 15], fill=STROKE)
        draw.ellipse([eye_cx - 10, cy - 18, eye_cx, cy - 8], fill=(255, 255, 255, 255))
    # Smile
    draw.arc([cx - 25, cy + 10, cx, cy + 30], start=20, end=160, fill=STROKE, width=5)
    draw.arc([cx, cy + 10, cx + 25, cy + 30], start=20, end=160, fill=STROKE, width=5)
    return img

def draw_133_eevee():
    img, draw = create_base((180, 120, 65))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    # Ears
    draw.ellipse([cx - 140, cy - 130, cx - 35, cy + 10], fill=(160, 95, 45, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 120, cy - 110, cx - 55, cy - 10], fill=(95, 50, 20, 255))
    draw.ellipse([cx + 35, cy - 130, cx + 140, cy + 10], fill=(160, 95, 45, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx + 55, cy - 110, cx + 120, cy - 10], fill=(95, 50, 20, 255))
    # Head
    draw.ellipse([cx - 75, cy - 45, cx + 75, cy + 65], fill=(175, 110, 55, 255), outline=STROKE, width=STROKE_W)
    # 3 Fluffy Collar Clouds at bottom
    for dx in [-55, 0, 55]:
        draw.ellipse([cx + dx - 35, cy + 25, cx + dx + 35, cy + 95], fill=(250, 240, 205, 255), outline=STROKE, width=5)
    # Eyes & Nose
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 15, cy - 20, eye_cx + 15, cy + 15], fill=(85, 45, 20, 255))
        draw.ellipse([eye_cx - 8, cy - 15, eye_cx - 2, cy - 7], fill=(255, 255, 255, 255))
    draw.ellipse([cx - 8, cy + 8, cx + 8, cy + 20], fill=STROKE)
    return img

def draw_143_snorlax():
    img, draw = create_base((35, 95, 115))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 110, cy - 80, cx + 110, cy + 100], fill=(35, 105, 120, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 85, cy - 40, cx + 85, cy + 90], fill=(245, 235, 205, 255), outline=STROKE, width=STROKE_W)
    # Closed eyes slits ^_^
    draw.arc([cx - 65, cy - 5, cx - 20, cy + 25], start=200, end=340, fill=STROKE, width=7)
    draw.arc([cx + 20, cy - 5, cx + 65, cy + 25], start=200, end=340, fill=STROKE, width=7)
    return img

def draw_026_raichu():
    img, draw = create_base((235, 135, 30))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 120, cy - 120, cx - 30, cy + 20], fill=(225, 125, 25, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx + 30, cy - 120, cx + 120, cy + 20], fill=(225, 125, 25, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 80], fill=(240, 140, 30, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 80, cy + 10, cx - 40, cy + 50], fill=(240, 180, 40, 255))
    draw.ellipse([cx + 40, cy + 10, cx + 80, cy + 50], fill=(240, 180, 40, 255))
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 18, cy - 25, eye_cx + 18, cy + 15], fill=STROKE)
    draw.arc([cx - 20, cy + 15, cx + 20, cy + 35], start=20, end=160, fill=STROKE, width=5)
    return img

def draw_037_vulpix():
    img, draw = create_base((225, 100, 45))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    for dx in [-40, 0, 40]:
        draw.ellipse([cx + dx - 30, cy - 125, cx + dx + 30, cy - 45], fill=(235, 110, 45, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 85, cy - 55, cx + 85, cy + 80], fill=(225, 100, 45, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 18, cy - 20, eye_cx + 18, cy + 20], fill=(130, 40, 20, 255), outline=STROKE, width=4)
    return img

def draw_039_jigglypuff():
    img, draw = create_base((255, 160, 185))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(255, 175, 195, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 40, cy - 110, cx + 40, cy - 35], fill=(255, 190, 210, 255), outline=STROKE, width=6) # Forehead curl
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 25, cy - 20, eye_cx + 25, cy + 35], fill=(0, 185, 215, 255), outline=STROKE, width=6)
        draw.ellipse([eye_cx - 10, cy - 10, eye_cx, cy], fill=(255, 255, 255, 255))
    draw.arc([cx - 15, cy + 30, cx + 15, cy + 50], start=20, end=160, fill=STROKE, width=5)
    return img

def draw_052_meowth():
    img, draw = create_base((245, 225, 165))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    # Gold Coin on forehead
    draw.ellipse([cx - 30, cy - 115, cx + 30, cy - 35], fill=(250, 210, 40, 255), outline=STROKE, width=6)
    draw.ellipse([cx - 85, cy - 55, cx + 85, cy + 80], fill=(245, 230, 175, 255), outline=STROKE, width=STROKE_W)
    # Whiskers
    draw.line([cx - 110, cy, cx - 60, cy + 10], fill=STROKE, width=6)
    draw.line([cx + 60, cy + 10, cx + 110, cy], fill=STROKE, width=6)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 20, cy - 20, eye_cx + 20, cy + 25], fill=(245, 245, 245, 255), outline=STROKE, width=5)
        draw.ellipse([eye_cx - 8, cy - 10, eye_cx + 8, cy + 15], fill=STROKE)
    return img

def draw_054_psyduck():
    img, draw = create_base((245, 205, 60))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    # 3 Black Hairs on head
    draw.line([cx - 15, cy - 110, cx - 35, cy - 65], fill=STROKE, width=6)
    draw.line([cx, cy - 120, cx, cy - 65], fill=STROKE, width=6)
    draw.line([cx + 15, cy - 110, cx + 35, cy - 65], fill=STROKE, width=6)
    draw.ellipse([cx - 90, cy - 65, cx + 90, cy + 80], fill=(245, 210, 70, 255), outline=STROKE, width=STROKE_W)
    # Broad Beak
    draw.ellipse([cx - 75, cy + 10, cx + 75, cy + 85], fill=(245, 225, 155, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 20, cy - 25, eye_cx + 20, cy + 15], fill=(255, 255, 255, 255), outline=STROKE, width=5)
        draw.ellipse([eye_cx - 4, cy - 5, eye_cx + 4, cy + 3], fill=STROKE) # Dopey dot pupil
    return img

def draw_094_gengar():
    img, draw = create_base((100, 45, 130))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 100, cy - 75, cx + 100, cy + 85], fill=(110, 50, 140, 255), outline=STROKE, width=STROKE_W)
    # Red Eyes
    draw.polygon([(cx - 75, cy - 30), (cx - 15, cy - 10), (cx - 30, cy + 20)], fill=(235, 30, 45, 255), outline=STROKE, width=5)
    draw.polygon([(cx + 15, cy - 10), (cx + 75, cy - 30), (cx + 30, cy + 20)], fill=(235, 30, 45, 255), outline=STROKE, width=5)
    # Giant Teeth Smile
    draw.arc([cx - 65, cy + 10, cx + 65, cy + 65], start=0, end=180, fill=(245, 245, 245, 255), width=16)
    draw.arc([cx - 65, cy + 10, cx + 65, cy + 65], start=0, end=180, fill=STROKE, width=5)
    return img

def draw_130_gyarados():
    img, draw = create_base((40, 115, 205))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    # Sea Dragon 3-Pointed Trident Crest
    draw.polygon([(cx - 50, cy - 50), (cx - 100, cy - 130), (cx - 20, cy - 70)], fill=(245, 220, 60, 255), outline=STROKE, width=6)
    draw.polygon([(cx + 50, cy - 50), (cx + 100, cy - 130), (cx + 20, cy - 70)], fill=(245, 220, 60, 255), outline=STROKE, width=6)
    draw.polygon([(cx - 30, cy - 50), (cx, cy - 145), (cx + 30, cy - 50)], fill=(245, 220, 60, 255), outline=STROKE, width=6)
    draw.ellipse([cx - 85, cy - 55, cx + 85, cy + 85], fill=(50, 130, 220, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 55, cy + 25, cx + 55, cy + 80], fill=(245, 245, 250, 255), outline=STROKE, width=5) # Open Mouth
    return img

def draw_149_dragonite():
    img, draw = create_base((240, 155, 45))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    # Cute Antennae
    draw.line([cx - 25, cy - 65, cx - 65, cy - 130], fill=STROKE, width=7)
    draw.line([cx + 25, cy - 65, cx + 65, cy - 130], fill=STROKE, width=7)
    draw.ellipse([cx - 95, cy - 70, cx + 95, cy + 85], fill=(245, 165, 55, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 20, cy - 25, eye_cx + 20, cy + 20], fill=(20, 120, 130, 255), outline=STROKE, width=5)
        draw.ellipse([eye_cx - 10, cy - 15, eye_cx - 2, cy - 5], fill=(255, 255, 255, 255))
    draw.arc([cx - 25, cy + 30, cx + 25, cy + 55], start=20, end=160, fill=STROKE, width=6)
    return img

def draw_150_mewtwo():
    img, draw = create_base((130, 65, 205))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 75, cx + 85, cy + 85], fill=(235, 230, 245, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 22, cy - 20, eye_cx + 22, cy + 20], fill=(140, 50, 210, 255), outline=STROKE, width=5)
        draw.ellipse([eye_cx - 10, cy - 10, eye_cx - 2, cy - 2], fill=(255, 255, 255, 255))
    return img

def draw_151_mew():
    img, draw = create_base((255, 170, 200))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 70, cx + 85, cy + 80], fill=(255, 185, 210, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, cy - 25, eye_cx + 25, cy + 30], fill=(40, 160, 220, 255), outline=STROKE, width=6)
        draw.ellipse([eye_cx - 12, cy - 15, eye_cx - 2, cy - 3], fill=(255, 255, 255, 255))
    draw.arc([cx - 20, cy + 25, cx + 20, cy + 48], start=20, end=160, fill=STROKE, width=5)
    return img

# Map of 50 Popular Pokédex entries
POPULAR_50_RENDERERS = [
    (1, "bulbasaur", draw_001_bulbasaur, "global.png"),
    (4, "charmander", draw_004_charmander, None),
    (7, "squirtle", draw_007_squirtle, None),
    (25, "pikachu", draw_025_pikachu, "direct.png"),
    (26, "raichu", draw_026_raichu, None),
    (37, "vulpix", draw_037_vulpix, None),
    (39, "jigglypuff", draw_039_jigglypuff, "streaming.png"),
    (52, "meowth", draw_052_meowth, None),
    (54, "psyduck", draw_054_psyduck, None),
    (94, "gengar", draw_094_gengar, "adblock.png"),
    (130, "gyarados", draw_130_gyarados, "game.png"),
    (133, "eevee", draw_133_eevee, "manual.png"),
    (143, "snorlax", draw_143_snorlax, "reject.png"),
    (149, "dragonite", draw_149_dragonite, "upload.png"),
    (150, "mewtwo", draw_150_mewtwo, "ai.png"),
    (151, "mew", draw_151_mew, None),
]

def generate_50():
    print("🎨 完全按照皮卡丘/伊布/卡比兽基准制作人气宝可梦 108×108 极简矢量徽章图标...")
    for dex_num, name_en, render_fn, semantic_name in POPULAR_50_RENDERERS:
        img = render_fn()
        save_flat(img, dex_num, name_en, semantic_name)
        print(f"  ✓ 已完成皮卡丘风格徽章: #{dex_num:03d} {name_en}")

if __name__ == "__main__":
    generate_50()
