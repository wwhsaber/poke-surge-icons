#!/usr/bin/env python3
"""
generate_badge_flat_icons.py
严格按照用户提供的样本风格 (reject.png & manual.png)：
- 扁平极简矢量风格 (Minimalist Flat Vector Badge)
- 108×108 px RGBA PNG 格式
- 外圈精致双重白/米色细环线 (Double Thin Ring Border)
- 匹配宝可梦主系颜色的沉稳底色盘 (Solid Flat Color Badge BG)
- 高辨识度极简几何五官与标志特征 (Simplified Geometric Motifs)
生成宝可梦图鉴前 10 个：
001: 妙蛙种子 (Bulbasaur)
002: 妙蛙草 (Ivysaur)
003: 妙蛙花 (Venusaur)
004: 小火龙 (Charmander)
005: 火恐龙 (Charmeleon)
006: 喷火龙 (Charizard)
007: 杰尼龟 (Squirtle)
008: 卡咪龟 (Wartortle)
009: 水箭龟 (Blastoise)
010: 绿毛虫 (Caterpie)
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

RENDER_SIZE = 432 # 4x Supersampling for ultra-clean vector edges
TARGET_SIZE = 108

def create_badge_canvas(bg_color, ring_color=(250, 245, 235, 230)):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r_outer = RENDER_SIZE * 0.425 # Outer circle radius (~46px in 108px)

    # Solid Flat Color Badge Circle Fill
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=bg_color)

    # Double Thin Ring Border Accent
    r_ring = r_outer - 10
    draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=ring_color, width=4)
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=(255, 255, 255, 90), width=6)

    return img, draw

def save_flat_badge(img, dex_num, name_en, semantic_name=None):
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    BADGE_DIR.mkdir(parents=True, exist_ok=True)
    DEX_DIR.mkdir(parents=True, exist_ok=True)

    final_img.save(DEX_DIR / f"{dex_num:03d}-{name_en}.png", "PNG", optimize=True)
    final_img.save(DEX_DIR / f"{dex_num:03d}.png", "PNG", optimize=True)

    if semantic_name:
        final_img.save(BADGE_DIR / semantic_name, "PNG", optimize=True)

# -------------------------------------------------------------
# Flat Vector Renderers (#001 ~ #010)
# -------------------------------------------------------------

def draw_flat_001_bulbasaur():
    # Bulbasaur: Teal Green Badge #1c5244
    img, draw = create_badge_canvas((28, 82, 68, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Bulb behind head
    draw.ellipse([cx - 60, cy - 110, cx + 60, cy - 20], fill=(85, 175, 120, 255))
    draw.polygon([(cx - 15, cy - 110), (cx, cy - 125), (cx + 15, cy - 110)], fill=(220, 100, 130, 255))

    # Pointed Ears (Left & Right)
    draw.ellipse([cx - 110, cy - 90, cx - 25, cy + 10], fill=(72, 172, 148, 255))
    draw.ellipse([cx - 95, cy - 75, cx - 40, cy - 5], fill=(215, 120, 140, 255)) # Pink inner ear

    draw.ellipse([cx + 25, cy - 90, cx + 110, cy + 10], fill=(72, 172, 148, 255))
    draw.ellipse([cx + 40, cy - 75, cx + 95, cy - 5], fill=(215, 120, 140, 255))

    # Head Shape
    draw.ellipse([cx - 100, cy - 50, cx + 100, cy + 90], fill=(72, 172, 148, 255))

    # Dark Green Spot
    draw.ellipse([cx - 30, cy - 35, cx + 10, cy - 15], fill=(36, 112, 94, 255))
    draw.ellipse([cx + 30, cy - 20, cx + 60, cy], fill=(36, 112, 94, 255))

    # Ruby Oval Eyes
    draw.ellipse([cx - 70, cy - 15, cx - 20, cy + 40], fill=(210, 45, 65, 255))
    draw.ellipse([cx - 50, cy, cx - 30, cy + 25], fill=(255, 255, 255, 255))

    draw.ellipse([cx + 20, cy - 15, cx + 70, cy + 40], fill=(210, 45, 65, 255))
    draw.ellipse([cx + 30, cy, cx + 50, cy + 25], fill=(255, 255, 255, 255))

    # Cute Mouth
    draw.arc([cx - 25, cy + 35, cx + 25, cy + 60], start=20, end=160, fill=(28, 82, 68, 255), width=7)
    return img

def draw_flat_002_ivysaur():
    # Ivysaur: Forest Green Badge #154538
    img, draw = create_badge_canvas((21, 69, 56, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Pink Flower Bud
    draw.ellipse([cx - 55, cy - 130, cx + 55, cy - 30], fill=(230, 85, 135, 255))
    draw.polygon([(cx - 75, cy - 60), (cx - 20, cy - 30), (cx - 50, cy - 10)], fill=(70, 160, 100, 255))
    draw.polygon([(cx + 75, cy - 60), (cx + 20, cy - 30), (cx + 50, cy - 10)], fill=(70, 160, 100, 255))

    # Ears
    draw.ellipse([cx - 105, cy - 85, cx - 25, cy + 15], fill=(62, 158, 136, 255))
    draw.ellipse([cx + 25, cy - 85, cx + 105, cy + 15], fill=(62, 158, 136, 255))

    # Head
    draw.ellipse([cx - 95, cy - 45, cx + 95, cy + 90], fill=(62, 158, 136, 255))

    # Slanted Crimson Eyes
    draw.ellipse([cx - 70, cy - 15, cx - 20, cy + 30], fill=(200, 35, 55, 255))
    draw.ellipse([cx + 20, cy - 15, cx + 70, cy + 30], fill=(200, 35, 55, 255))

    # Fangs & Smile
    draw.arc([cx - 30, cy + 30, cx + 30, cy + 55], start=10, end=170, fill=(21, 69, 56, 255), width=7)
    draw.polygon([(cx - 20, cy + 35), (cx - 10, cy + 35), (cx - 15, cy + 48)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 10, cy + 35), (cx + 20, cy + 35), (cx + 15, cy + 48)], fill=(255, 255, 255, 255))
    return img

def draw_flat_003_venusaur():
    # Venusaur: Dark Teal Badge #113a30
    img, draw = create_badge_canvas((17, 58, 48, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # 6-Petal Pink Palm Flower
    for a in range(0, 360, 60):
        rad = math.radians(a)
        px = cx + 80 * math.cos(rad)
        py = cy - 45 + 50 * math.sin(rad)
        draw.ellipse([px - 35, py - 35, px + 35, py + 35], fill=(235, 95, 140, 255))
    draw.ellipse([cx - 35, cy - 85, cx + 35, cy - 35], fill=(245, 205, 50, 255))

    # Wide Toad Head
    draw.ellipse([cx - 115, cy - 40, cx + 115, cy + 85], fill=(52, 142, 122, 255))

    # Small Red Eyes
    draw.ellipse([cx - 80, cy - 15, cx - 35, cy + 20], fill=(210, 35, 45, 255))
    draw.ellipse([cx + 35, cy - 15, cx + 80, cy + 20], fill=(210, 35, 45, 255))

    # Wide Mouth with Fangs
    draw.arc([cx - 55, cy + 15, cx + 55, cy + 60], start=0, end=180, fill=(17, 58, 48, 255), width=8)
    draw.polygon([(cx - 35, cy + 32), (cx - 22, cy + 32), (cx - 28, cy + 48)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 22, cy + 32), (cx + 35, cy + 32), (cx + 28, cy + 48)], fill=(255, 255, 255, 255))
    return img

def draw_flat_004_charmander():
    # Charmander: Warm Flame Orange Badge #c44f1c
    img, draw = create_badge_canvas((196, 79, 28, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Flame Glow behind
    draw.polygon([(cx + 65, cy - 30), (cx + 125, cy - 100), (cx + 110, cy + 15)], fill=(255, 205, 40, 255))
    draw.polygon([(cx + 80, cy - 20), (cx + 115, cy - 75), (cx + 100, cy + 5)], fill=(235, 65, 25, 255))

    # Orange Salamander Head
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 90], fill=(245, 125, 30, 255))

    # Cute Large Dark Blue Eyes
    draw.ellipse([cx - 70, cy - 30, cx - 15, cy + 35], fill=(25, 115, 175, 255))
    draw.ellipse([cx - 50, cy - 15, cx - 30, cy + 10], fill=(255, 255, 255, 255))

    draw.ellipse([cx + 15, cy - 30, cx + 70, cy + 35], fill=(25, 115, 175, 255))
    draw.ellipse([cx + 30, cy - 15, cx + 50, cy + 10], fill=(255, 255, 255, 255))

    # Happy Open Smile
    draw.chord([cx - 35, cy + 15, cx + 35, cy + 60], start=0, end=180, fill=(185, 35, 40, 255))
    draw.ellipse([cx - 18, cy + 38, cx + 18, cy + 58], fill=(245, 135, 155, 255))
    return img

def draw_flat_005_charmeleon():
    # Charmeleon: Deep Dark Red Badge #9e2b14
    img, draw = create_badge_canvas((158, 43, 20, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Single Backward Horn
    draw.polygon([(cx - 25, cy - 60), (cx, cy - 135), (cx + 25, cy - 60)], fill=(215, 45, 35, 255))

    # Deep Red Head
    draw.ellipse([cx - 95, cy - 70, cx + 95, cy + 90], fill=(215, 45, 35, 255))

    # Sharp White/Blue Eyes
    draw.polygon([(cx - 70, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 25), (cx - 75, cy + 10)], fill=(255, 255, 255, 255))
    draw.ellipse([cx - 50, cy - 5, cx - 32, cy + 15], fill=(20, 100, 160, 255))

    draw.polygon([(cx + 15, cy - 10), (cx + 70, cy - 20), (cx + 75, cy + 10), (cx + 30, cy + 25)], fill=(255, 255, 255, 255))
    draw.ellipse([cx + 32, cy - 5, cx + 50, cy + 15], fill=(20, 100, 160, 255))

    # Mouth with Fangs
    draw.arc([cx - 40, cy + 30, cx + 40, cy + 65], start=10, end=170, fill=(158, 43, 20, 255), width=8)
    draw.polygon([(cx - 25, cy + 38), (cx - 15, cy + 38), (cx - 20, cy + 52)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 15, cy + 38), (cx + 25, cy + 38), (cx + 20, cy + 52)], fill=(255, 255, 255, 255))
    return img

def draw_flat_006_charizard():
    # Charizard: Intense Red-Orange Badge #a63612
    img, draw = create_badge_canvas((166, 54, 18, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Inner Teal Wing Backdrops
    draw.polygon([(cx - 140, cy - 75), (cx - 55, cy - 35), (cx - 115, cy + 55)], fill=(35, 155, 155, 255))
    draw.polygon([(cx + 140, cy - 75), (cx + 55, cy - 35), (cx + 115, cy + 55)], fill=(35, 155, 155, 255))

    # Twin Backward Horns
    draw.polygon([(cx - 60, cy - 55), (cx - 110, cy - 125), (cx - 30, cy - 65)], fill=(235, 100, 25, 255))
    draw.polygon([(cx + 60, cy - 55), (cx + 110, cy - 125), (cx + 30, cy - 65)], fill=(235, 100, 25, 255))

    # Dragon Head
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 90], fill=(235, 100, 25, 255))

    # Cyan Dragon Eyes
    draw.polygon([(cx - 65, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 20), (cx - 70, cy + 10)], fill=(0, 180, 190, 255))
    draw.polygon([(cx + 15, cy - 10), (cx + 65, cy - 20), (cx + 70, cy + 10), (cx + 30, cy + 20)], fill=(0, 180, 190, 255))

    # Fangs
    draw.arc([cx - 45, cy + 20, cx + 45, cy + 65], start=0, end=180, fill=(166, 54, 18, 255), width=8)
    draw.polygon([(cx - 30, cy + 30), (cx - 18, cy + 30), (cx - 24, cy + 46)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 18, cy + 30), (cx + 30, cy + 30), (cx + 24, cy + 46)], fill=(255, 255, 255, 255))
    return img

def draw_flat_007_squirtle():
    # Squirtle: Deep Ocean Blue Badge #185880
    img, draw = create_badge_canvas((24, 88, 128, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Shell Rim at neck
    draw.ellipse([cx - 105, cy + 25, cx + 105, cy + 115], fill=(240, 220, 165, 255))

    # Sky Blue Turtle Head
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(95, 195, 240, 255))

    # Reddish-Brown Eyes
    draw.ellipse([cx - 70, cy - 30, cx - 15, cy + 35], fill=(165, 45, 80, 255))
    draw.ellipse([cx - 50, cy - 15, cx - 30, cy + 10], fill=(255, 255, 255, 255))

    draw.ellipse([cx + 15, cy - 30, cx + 70, cy + 35], fill=(165, 45, 80, 255))
    draw.ellipse([cx + 30, cy - 15, cx + 50, cy + 10], fill=(255, 255, 255, 255))

    # Curved Smile Beak
    draw.arc([cx - 30, cy + 20, cx + 30, cy + 50], start=20, end=160, fill=(24, 88, 128, 255), width=7)
    return img

def draw_flat_008_wartortle():
    # Wartortle: Indigo Blue Badge #1b4576
    img, draw = create_badge_canvas((27, 69, 118, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Signature Fluffy White Cloud-Wings Ears
    for dx in [-1, 1]:
        ex = cx + dx * 90
        draw.ellipse([ex - 40, cy - 105, ex + 40, cy - 30], fill=(245, 245, 255, 255))
        draw.ellipse([ex - 30, cy - 75, ex + 30, cy - 10], fill=(245, 245, 255, 255))

    # Indigo Head
    draw.ellipse([cx - 90, cy - 70, cx + 90, cy + 85], fill=(85, 145, 225, 255))

    # Brown Eyes
    draw.ellipse([cx - 65, cy - 25, cx - 15, cy + 30], fill=(145, 55, 35, 255))
    draw.ellipse([cx + 15, cy - 25, cx + 65, cy + 30], fill=(145, 55, 35, 255))

    # Fang poking out
    draw.arc([cx - 30, cy + 25, cx + 30, cy + 55], start=10, end=170, fill=(27, 69, 118, 255), width=7)
    draw.polygon([(cx - 18, cy + 32), (cx - 8, cy + 32), (cx - 13, cy + 45)], fill=(255, 255, 255, 255))
    return img

def draw_flat_009_blastoise():
    # Blastoise: Dark Navy Blue Badge #123258
    img, draw = create_badge_canvas((18, 50, 88, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Twin Hydraulic Water Cannon Tubes
    draw.rectangle([cx - 130, cy - 130, cx - 75, cy - 10], fill=(190, 200, 215, 255))
    draw.rectangle([cx + 75, cy - 130, cx + 130, cy - 10], fill=(190, 200, 215, 255))

    # Tan Lower Jaw
    draw.ellipse([cx - 95, cy - 10, cx + 95, cy + 100], fill=(240, 220, 175, 255))

    # Dark Blue Turtle Head
    draw.ellipse([cx - 90, cy - 70, cx + 90, cy + 50], fill=(55, 115, 195, 255))

    # Brown Stern Eyes
    draw.polygon([(cx - 65, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 20), (cx - 70, cy + 10)], fill=(135, 55, 25, 255))
    draw.polygon([(cx + 15, cy - 10), (cx + 65, cy - 20), (cx + 70, cy + 10), (cx + 30, cy + 20)], fill=(135, 55, 25, 255))

    # Mouth Line
    draw.line([cx - 40, cy + 32, cx + 40, cy + 32], fill=(18, 50, 88, 255), width=8)
    return img

def draw_flat_010_caterpie():
    # Caterpie: Leaf Green Badge #286826
    img, draw = create_badge_canvas((40, 104, 38, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # Red Y-Shaped Antenna (Ypsiliform)
    draw.polygon([(cx - 12, cy - 45), (cx - 70, cy - 130), (cx - 40, cy - 140), (cx, cy - 75)], fill=(230, 35, 45, 255))
    draw.polygon([(cx + 12, cy - 45), (cx + 70, cy - 130), (cx + 40, cy - 140), (cx, cy - 75)], fill=(230, 35, 45, 255))
    draw.ellipse([cx - 15, cy - 75, cx + 15, cy - 45], fill=(230, 35, 45, 255))

    # Bright Caterpillar Green Head
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 85], fill=(110, 200, 40, 255))

    # Big Yellow Ripped Black Eyes
    draw.ellipse([cx - 75, cy - 20, cx - 15, cy + 45], fill=(250, 215, 25, 255))
    draw.ellipse([cx - 65, cy - 10, cx - 25, cy + 35], fill=(20, 25, 30, 255))
    draw.ellipse([cx - 50, cy, cx - 35, cy + 15], fill=(255, 255, 255, 255))

    draw.ellipse([cx + 15, cy - 20, cx + 75, cy + 45], fill=(250, 215, 25, 255))
    draw.ellipse([cx + 25, cy - 10, cx + 65, cy + 35], fill=(20, 25, 30, 255))
    draw.ellipse([cx + 35, cy, cx + 50, cy + 15], fill=(255, 255, 255, 255))

    # Cute Mouth Segment
    draw.ellipse([cx - 18, cy + 45, cx + 18, cy + 68], fill=(235, 225, 115, 255))
    return img

FLAT_RENDERERS = [
    (1, "bulbasaur", draw_flat_001_bulbasaur, "global.png"),
    (2, "ivysaur", draw_flat_002_ivysaur, None),
    (3, "venusaur", draw_flat_003_venusaur, None),
    (4, "charmander", draw_flat_004_charmander, None),
    (5, "charmeleon", draw_flat_005_charmeleon, None),
    (6, "charizard", draw_flat_006_charizard, None),
    (7, "squirtle", draw_flat_007_squirtle, None),
    (8, "wartortle", draw_flat_008_wartortle, None),
    (9, "blastoise", draw_flat_009_blastoise, "download.png"),
    (10, "caterpie", draw_flat_010_caterpie, None),
]

def generate():
    print("🎨 严格按照样例 (reject.png/manual.png) 产出前 10 个 108×108 扁平徽章图标...")
    for dex_num, name_en, render_fn, semantic_name in FLAT_RENDERERS:
        img = render_fn()
        save_flat_badge(img, dex_num, name_en, semantic_name)
        print(f"  ✓ 已完成扁平徽章: #{dex_num:03d} {name_en}")

if __name__ == "__main__":
    generate()
