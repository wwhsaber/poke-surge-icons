#!/usr/bin/env python3
"""
build_top10_flat_badges.py
100% 对齐 Pikachu / Eevee / Snorlax 极简矢量徽章规范 (Orz-3 mini 样式)：
- 4x 超采样 (432x432 -> 108x108 RGBA PNG)
- 纯色圆徽章底盘 + 1.5px 内侧细白环圈 (Double Thin White Ring Outline)
- 经典黑/深色线条勾边 (Clean Dark Stroke Outlines)
- 极简矢量色块面容 (Flat Solid Vector Color Fills)
完美制作宝可梦全国图鉴前 10 个图标 (#001 ~ #010)。
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

RENDER_SIZE = 432 # 4x supersampling
TARGET_SIZE = 108

# Dark Stroke Color for Lineart (Matching Pikachu flat badge)
STROKE_COLOR = (32, 32, 35, 255)
STROKE_W = 7

def create_badge_base(bg_rgb):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r_outer = RENDER_SIZE * 0.412 # Outer circle radius (~45px in 108px)

    # 1. Badge Base Circle Fill
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(bg_rgb[0], bg_rgb[1], bg_rgb[2], 255))

    # 2. Outer Line Outline
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=STROKE_COLOR, width=6)

    # 3. Inner Thin White Ring (Double Ring Feature)
    r_ring = r_outer - 12
    draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=(255, 255, 255, 230), width=5)

    return img, draw

def save_flat_icon(img, dex_num, name_en):
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    BADGE_DIR.mkdir(parents=True, exist_ok=True)
    DEX_DIR.mkdir(parents=True, exist_ok=True)

    filename1 = f"{dex_num:03d}-{name_en}.png"
    filename2 = f"{dex_num:03d}.png"

    final_img.save(DEX_DIR / filename1, "PNG", optimize=True)
    final_img.save(DEX_DIR / filename2, "PNG", optimize=True)

# -------------------------------------------------------------
# Vector Avatar Renderers (#001 ~ #010)
# -------------------------------------------------------------

def draw_001_bulbasaur():
    img, draw = create_badge_base((58, 168, 142)) # Teal badge
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Plant Bulb Peaking Behind
    draw.ellipse([cx - 60, cy - 110, cx + 60, cy - 20], fill=(90, 185, 120, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Ears (Left & Right)
    draw.ellipse([cx - 105, cy - 90, cx - 20, cy + 10], fill=(85, 195, 170, 255), outline=STROKE_COLOR, width=STROKE_W)
    draw.ellipse([cx - 90, cy - 75, cx - 35, cy - 5], fill=(235, 130, 150, 255)) # Inner pink

    draw.ellipse([cx + 20, cy - 90, cx + 105, cy + 10], fill=(85, 195, 170, 255), outline=STROKE_COLOR, width=STROKE_W)
    draw.ellipse([cx + 35, cy - 75, cx + 90, cy - 5], fill=(235, 130, 150, 255))

    # Main Head
    draw.ellipse([cx - 95, cy - 50, cx + 95, cy + 90], fill=(85, 195, 170, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Dark Spots
    draw.ellipse([cx - 30, cy - 35, cx + 10, cy - 15], fill=(45, 130, 110, 255))
    draw.ellipse([cx + 30, cy - 20, cx + 60, cy], fill=(45, 130, 110, 255))

    # Ruby Oval Eyes with White Catchlight
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 25, cy - 15, eye_cx + 25, cy + 35], fill=(225, 35, 60, 255), outline=STROKE_COLOR, width=5)
        draw.ellipse([eye_cx - 12, cy - 5, eye_cx - 2, cy + 5], fill=(255, 255, 255, 255))

    # Cute Smile Line
    draw.arc([cx - 25, cy + 35, cx + 25, cy + 60], start=20, end=160, fill=STROKE_COLOR, width=STROKE_W)
    return img

def draw_002_ivysaur():
    img, draw = create_badge_base((42, 148, 124))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Pink Flower Bud
    draw.ellipse([cx - 55, cy - 125, cx + 55, cy - 25], fill=(235, 80, 130, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Ears
    draw.ellipse([cx - 100, cy - 85, cx - 20, cy + 15], fill=(72, 178, 152, 255), outline=STROKE_COLOR, width=STROKE_W)
    draw.ellipse([cx + 20, cy - 85, cx + 100, cy + 15], fill=(72, 178, 152, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Head
    draw.ellipse([cx - 90, cy - 45, cx + 90, cy + 90], fill=(72, 178, 152, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Eyes
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, cy - 15, eye_cx + 25, cy + 30], fill=(215, 30, 50, 255), outline=STROKE_COLOR, width=5)
        draw.ellipse([eye_cx - 10, cy - 5, eye_cx - 2, cy + 3], fill=(255, 255, 255, 255))

    # Fangs & Smile
    draw.arc([cx - 30, cy + 30, cx + 30, cy + 55], start=10, end=170, fill=STROKE_COLOR, width=STROKE_W)
    draw.polygon([(cx - 20, cy + 35), (cx - 10, cy + 35), (cx - 15, cy + 48)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    draw.polygon([(cx + 10, cy + 35), (cx + 20, cy + 35), (cx + 15, cy + 48)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    return img

def draw_003_venusaur():
    img, draw = create_badge_base((28, 124, 102))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # 6-Petal Flower
    for a in range(0, 360, 60):
        rad = math.radians(a)
        px = cx + 80 * math.cos(rad)
        py = cy - 45 + 50 * math.sin(rad)
        draw.ellipse([px - 35, py - 35, px + 35, py + 35], fill=(240, 95, 140, 255), outline=STROKE_COLOR, width=5)
    draw.ellipse([cx - 35, cy - 85, cx + 35, cy - 35], fill=(245, 205, 50, 255), outline=STROKE_COLOR, width=5)

    # Wide Head
    draw.ellipse([cx - 110, cy - 40, cx + 110, cy + 85], fill=(60, 160, 135, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Red Eyes
    for eye_cx in [cx - 50, cx + 50]:
        draw.ellipse([eye_cx - 22, cy - 15, eye_cx + 22, cy + 20], fill=(215, 30, 45, 255), outline=STROKE_COLOR, width=5)

    # Wide Jaw Fangs
    draw.arc([cx - 55, cy + 15, cx + 55, cy + 60], start=0, end=180, fill=STROKE_COLOR, width=STROKE_W)
    draw.polygon([(cx - 35, cy + 32), (cx - 22, cy + 32), (cx - 28, cy + 48)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    draw.polygon([(cx + 22, cy + 32), (cx + 35, cy + 32), (cx + 28, cy + 48)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    return img

def draw_004_charmander():
    img, draw = create_badge_base((242, 116, 36)) # Orange badge
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Flame Tail Glow
    draw.polygon([(cx + 65, cy - 30), (cx + 125, cy - 100), (cx + 110, cy + 15)], fill=(255, 205, 40, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Head
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 90], fill=(250, 135, 35, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Cute Large Dark Blue Eyes
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, cy - 30, eye_cx + 25, cy + 35], fill=(20, 125, 195, 255), outline=STROKE_COLOR, width=6)
        draw.ellipse([eye_cx - 12, cy - 15, eye_cx - 2, cy - 3], fill=(255, 255, 255, 255))

    # Smile with Tongue
    draw.chord([cx - 35, cy + 15, cx + 35, cy + 60], start=0, end=180, fill=(210, 45, 55, 255), outline=STROKE_COLOR, width=6)
    draw.ellipse([cx - 18, cy + 38, cx + 18, cy + 58], fill=(250, 140, 160, 255))
    return img

def draw_005_charmeleon():
    img, draw = create_badge_base((216, 68, 32))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Backward Horn
    draw.polygon([(cx - 25, cy - 60), (cx, cy - 135), (cx + 25, cy - 60)], fill=(225, 50, 35, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Red Head
    draw.ellipse([cx - 95, cy - 70, cx + 95, cy + 90], fill=(225, 50, 35, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Eyes
    for eye_cx in [cx - 42, cx + 42]:
        draw.polygon([(eye_cx - 25, cy - 20), (eye_cx + 25, cy - 10), (eye_cx + 15, cy + 25), (eye_cx - 30, cy + 15)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=5)
        draw.ellipse([eye_cx - 10, cy - 5, eye_cx + 10, cy + 15], fill=(20, 105, 165, 255))

    # Fangs
    draw.arc([cx - 40, cy + 30, cx + 40, cy + 65], start=10, end=170, fill=STROKE_COLOR, width=STROKE_W)
    draw.polygon([(cx - 25, cy + 38), (cx - 15, cy + 38), (cx - 20, cy + 52)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    draw.polygon([(cx + 15, cy + 38), (cx + 25, cy + 38), (cx + 20, cy + 52)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    return img

def draw_006_charizard():
    img, draw = create_badge_base((230, 88, 24))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Teal Wings
    draw.polygon([(cx - 140, cy - 75), (cx - 55, cy - 35), (cx - 115, cy + 55)], fill=(35, 165, 165, 255), outline=STROKE_COLOR, width=STROKE_W)
    draw.polygon([(cx + 140, cy - 75), (cx + 55, cy - 35), (cx + 115, cy + 55)], fill=(35, 165, 165, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Horns
    draw.polygon([(cx - 60, cy - 55), (cx - 110, cy - 125), (cx - 30, cy - 65)], fill=(240, 110, 30, 255), outline=STROKE_COLOR, width=STROKE_W)
    draw.polygon([(cx + 60, cy - 55), (cx + 110, cy - 125), (cx + 30, cy - 65)], fill=(240, 110, 30, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Dragon Head
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 90], fill=(240, 110, 30, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Cyan Eyes
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 20, cy - 15, eye_cx + 20, cy + 15], fill=(0, 185, 195, 255), outline=STROKE_COLOR, width=5)

    # Fangs
    draw.arc([cx - 45, cy + 20, cx + 45, cy + 65], start=0, end=180, fill=STROKE_COLOR, width=STROKE_W)
    draw.polygon([(cx - 30, cy + 30), (cx - 18, cy + 30), (cx - 24, cy + 46)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    draw.polygon([(cx + 18, cy + 30), (cx + 30, cy + 30), (cx + 24, cy + 46)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    return img

def draw_007_squirtle():
    img, draw = create_badge_base((70, 172, 228)) # Azure blue badge
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Shell Rim at neck
    draw.ellipse([cx - 105, cy + 25, cx + 105, cy + 115], fill=(245, 230, 175, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Head
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(105, 205, 245, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Reddish-Brown Eyes
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, cy - 30, eye_cx + 25, cy + 35], fill=(175, 50, 90, 255), outline=STROKE_COLOR, width=6)
        draw.ellipse([eye_cx - 12, cy - 15, eye_cx - 2, cy - 3], fill=(255, 255, 255, 255))

    # Smile Beak
    draw.arc([cx - 30, cy + 20, cx + 30, cy + 50], start=20, end=160, fill=STROKE_COLOR, width=STROKE_W)
    return img

def draw_008_wartortle():
    img, draw = create_badge_base((52, 142, 218))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Fluffy Cloud Wings Ears
    for dx in [-1, 1]:
        ex = cx + dx * 90
        draw.ellipse([ex - 40, cy - 105, ex + 40, cy - 30], fill=(245, 245, 255, 255), outline=STROKE_COLOR, width=STROKE_W)
        draw.ellipse([ex - 30, cy - 75, ex + 30, cy - 10], fill=(245, 245, 255, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Head
    draw.ellipse([cx - 90, cy - 70, cx + 90, cy + 85], fill=(95, 155, 235, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Eyes
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 22, cy - 25, eye_cx + 22, cy + 30], fill=(155, 60, 40, 255), outline=STROKE_COLOR, width=6)
        draw.ellipse([eye_cx - 10, cy - 12, eye_cx - 2, cy - 3], fill=(255, 255, 255, 255))

    # Fang
    draw.arc([cx - 30, cy + 25, cx + 30, cy + 55], start=10, end=170, fill=STROKE_COLOR, width=STROKE_W)
    draw.polygon([(cx - 18, cy + 32), (cx - 8, cy + 32), (cx - 13, cy + 45)], fill=(255, 255, 255, 255), outline=STROKE_COLOR, width=3)
    return img

def draw_009_blastoise():
    img, draw = create_badge_base((36, 112, 192))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Cannons
    draw.rectangle([cx - 130, cy - 130, cx - 75, cy - 10], fill=(200, 210, 225, 255), outline=STROKE_COLOR, width=STROKE_W)
    draw.rectangle([cx + 75, cy - 130, cx + 130, cy - 10], fill=(200, 210, 225, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Tan Jaw
    draw.ellipse([cx - 95, cy - 10, cx + 95, cy + 100], fill=(245, 225, 180, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Head
    draw.ellipse([cx - 90, cy - 70, cx + 90, cy + 50], fill=(65, 125, 205, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Brown Eyes
    for eye_cx in [cx - 45, cx + 45]:
        draw.polygon([(eye_cx - 20, cy - 15), (eye_cx + 20, cy - 10), (eye_cx + 15, cy + 20), (eye_cx - 25, cy + 15)], fill=(145, 60, 30, 255), outline=STROKE_COLOR, width=5)

    # Mouth Line
    draw.line([cx - 40, cy + 32, cx + 40, cy + 32], fill=STROKE_COLOR, width=STROKE_W)
    return img

def draw_010_caterpie():
    img, draw = create_badge_base((108, 196, 40)) # Green badge
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # Red Y Antenna
    draw.polygon([(cx - 12, cy - 45), (cx - 70, cy - 130), (cx - 40, cy - 140), (cx, cy - 75)], fill=(235, 40, 50, 255), outline=STROKE_COLOR, width=6)
    draw.polygon([(cx + 12, cy - 45), (cx + 70, cy - 130), (cx + 40, cy - 140), (cx, cy - 75)], fill=(235, 40, 50, 255), outline=STROKE_COLOR, width=6)
    draw.ellipse([cx - 15, cy - 75, cx + 15, cy - 45], fill=(235, 40, 50, 255), outline=STROKE_COLOR, width=5)

    # Head
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 85], fill=(120, 215, 50, 255), outline=STROKE_COLOR, width=STROKE_W)

    # Yellow Ring Black Eyes
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 30, cy - 20, eye_cx + 30, cy + 45], fill=(255, 220, 30, 255), outline=STROKE_COLOR, width=6)
        draw.ellipse([eye_cx - 20, cy - 10, eye_cx + 20, cy + 35], fill=(20, 25, 30, 255))
        draw.ellipse([eye_cx - 10, cy, eye_cx + 5, cy + 15], fill=(255, 255, 255, 255))

    # Mouth
    draw.ellipse([cx - 18, cy + 45, cx + 18, cy + 68], fill=(240, 230, 120, 255), outline=STROKE_COLOR, width=5)
    return img

TOP10_RENDERERS = [
    (1, "bulbasaur", draw_001_bulbasaur),
    (2, "ivysaur", draw_002_ivysaur),
    (3, "venusaur", draw_003_venusaur),
    (4, "charmander", draw_004_charmander),
    (5, "charmeleon", draw_005_charmeleon),
    (6, "charizard", draw_006_charizard),
    (7, "squirtle", draw_007_squirtle),
    (8, "wartortle", draw_008_wartortle),
    (9, "blastoise", draw_009_blastoise),
    (10, "caterpie", draw_010_caterpie)
]

def generate_all():
    print("🎨 按照 Pikachu / Eevee / Snorlax 基准制作前 10 个 108×108 极简矢量徽章图标...")
    for dex_num, name_en, render_fn in TOP10_RENDERERS:
        img = render_fn()
        save_flat_icon(img, dex_num, name_en)
        print(f"  ✓ 成功产出图鉴徽章图标: #{dex_num:03d} {name_en}")

if __name__ == "__main__":
    generate_all()
