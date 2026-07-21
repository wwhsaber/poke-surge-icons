#!/usr/bin/env python3
"""
generate_cel_shaded_badges.py
赛璐璐风格 (Cel-Shaded Anime Vector Badge) 徽章图标渲染引擎：
1. 经典圆徽章与双线边框 (Circular Badge with Double Outer Lines)
2. 极具硬核赛璐璐风格的明暗色块 (Sharp 2-Tone / 3-Tone Cel Shadows & Highlights)
3. 墨色黑/深色高对比度轮廓线 (Bold Anime Lineart)
4. 灵动有神的赛璐璐多重瞳孔光泽 (Glossy Anime Cel Eyes)
产出前 10 个首代宝可梦头像图标 (108×108 px RGBA PNG)。
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

RENDER_SIZE = 432 # 4x Supersampling for ultra-crisp anime lineart
TARGET_SIZE = 108

def create_cel_badge_canvas(bg_color, ring_color=(250, 245, 235, 240)):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r_outer = RENDER_SIZE * 0.425

    # Base Badge Circle
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=bg_color)

    # Cel Shaded Badge Shadow Layer (Bottom arc shadow inside badge)
    draw.chord([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], start=20, end=160, fill=(0, 0, 0, 40))

    # Double Thin Ring Border
    r_ring = r_outer - 10
    draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=ring_color, width=4)
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=(255, 255, 255, 100), width=6)

    return img, draw

def save_cel_badge(img, dex_num, name_en, semantic_name=None):
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    BADGE_DIR.mkdir(parents=True, exist_ok=True)
    DEX_DIR.mkdir(parents=True, exist_ok=True)

    final_img.save(DEX_DIR / f"{dex_num:03d}-{name_en}.png", "PNG", optimize=True)
    final_img.save(DEX_DIR / f"{dex_num:03d}.png", "PNG", optimize=True)
    if semantic_name:
        final_img.save(BADGE_DIR / semantic_name, "PNG", optimize=True)

# -------------------------------------------------------------
# Cel-Shaded Renderers (#001 ~ #010)
# -------------------------------------------------------------

def draw_cel_001_bulbasaur():
    img, draw = create_cel_badge_canvas((24, 76, 62, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Bulb (Base + Cel Shadow)
    draw.ellipse([cx - 65, cy - 115, cx + 65, cy - 15], fill=(70, 190, 110, 255), outline=(15, 50, 30, 255), width=7)
    draw.chord([cx - 65, cy - 115, cx + 65, cy - 15], start=0, end=180, fill=(40, 130, 70, 255)) # Cel shadow
    draw.polygon([(cx - 15, cy - 115), (cx, cy - 130), (cx + 15, cy - 115)], fill=(220, 90, 120, 255), outline=(15, 50, 30, 255), width=5)

    # Pointed Ears (Base + Shadow + Lineart)
    draw.polygon([(cx - 110, cy - 90), (cx - 20, cy - 40), (cx - 105, cy + 10)], fill=(75, 185, 155, 255), outline=(15, 50, 30, 255), width=7)
    draw.polygon([(cx - 95, cy - 75), (cx - 40, cy - 40), (cx - 95, cy)], fill=(220, 110, 130, 255), outline=(15, 50, 30, 255), width=5) # Inner ear

    draw.polygon([(cx + 110, cy - 90), (cx + 20, cy - 40), (cx + 105, cy + 10)], fill=(75, 185, 155, 255), outline=(15, 50, 30, 255), width=7)
    draw.polygon([(cx + 95, cy - 75), (cx + 40, cy - 40), (cx + 95, cy)], fill=(220, 110, 130, 255), outline=(15, 50, 30, 255), width=5)

    # Head (Base + Cel Shadow Block)
    draw.ellipse([cx - 100, cy - 50, cx + 100, cy + 90], fill=(75, 185, 155, 255), outline=(15, 50, 30, 255), width=7)
    draw.chord([cx - 100, cy - 50, cx + 100, cy + 90], start=20, end=160, fill=(40, 130, 110, 255)) # Hard cel shadow block

    # Dark Green Spots
    draw.ellipse([cx - 35, cy - 35, cx + 5, cy - 15], fill=(30, 100, 80, 255))
    draw.ellipse([cx + 35, cy - 20, cx + 65, cy], fill=(30, 100, 80, 255))

    # Glossy Cel Anime Eyes (Red + Dark Pupil + Highlights)
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 25, eye_cx - 15, eye_cx + 25, eye_cx + 40], fill=(230, 35, 55, 255), outline=(15, 50, 30, 255), width=6)
        draw.ellipse([eye_cx - 15, eye_cx, eye_cx + 15, eye_cx + 30], fill=(140, 10, 25, 255)) # Pupil shadow block
        draw.ellipse([eye_cx - 12, eye_cx - 5, eye_cx - 2, eye_cx + 5], fill=(255, 255, 255, 255)) # Top catchlight spot
        draw.ellipse([eye_cx + 4, eye_cx + 12, eye_cx + 12, eye_cx + 20], fill=(255, 255, 255, 255)) # Bottom shine

    # Smile Lineart
    draw.arc([cx - 25, cy + 35, cx + 25, cy + 60], start=20, end=160, fill=(15, 50, 30, 255), width=7)
    return img

def draw_cel_002_ivysaur():
    img, draw = create_cel_badge_canvas((18, 62, 50, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Pink Flower Bud (Cel Shaded Petals)
    draw.ellipse([cx - 55, cy - 130, cx + 55, cy - 30], fill=(235, 75, 125, 255), outline=(15, 45, 35, 255), width=7)
    draw.chord([cx - 55, cy - 130, cx + 55, cy - 30], start=0, end=180, fill=(175, 40, 85, 255)) # Petal shadow block

    # Ears
    draw.polygon([(cx - 105, cy - 85), (cx - 25, cy - 35), (cx - 105, cy + 15)], fill=(65, 168, 142, 255), outline=(15, 45, 35, 255), width=7)
    draw.polygon([(cx + 105, cy - 85), (cx + 25, cy - 35), (cx + 105, cy + 15)], fill=(65, 168, 142, 255), outline=(15, 45, 35, 255), width=7)

    # Head
    draw.ellipse([cx - 95, cy - 45, cx + 95, cy + 90], fill=(65, 168, 142, 255), outline=(15, 45, 35, 255), width=7)
    draw.chord([cx - 95, cy - 45, cx + 95, cy + 90], start=20, end=160, fill=(35, 118, 98, 255))

    # Slanted Fierce Crimson Cel Eyes
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 25, eye_cx - 15, eye_cx + 25, eye_cx + 30], fill=(210, 30, 50, 255), outline=(15, 45, 35, 255), width=6)
        draw.ellipse([eye_cx - 12, eye_cx - 5, eye_cx - 2, eye_cx + 5], fill=(255, 255, 255, 255))

    # Fangs & Mouth
    draw.arc([cx - 30, cy + 30, cx + 30, cy + 55], start=10, end=170, fill=(15, 45, 35, 255), width=7)
    draw.polygon([(cx - 20, cy + 35), (cx - 10, cy + 35), (cx - 15, cy + 48)], fill=(255, 255, 255, 255), outline=(15, 45, 35, 255), width=3)
    draw.polygon([(cx + 10, cy + 35), (cx + 20, cy + 35), (cx + 15, cy + 48)], fill=(255, 255, 255, 255), outline=(15, 45, 35, 255), width=3)
    return img

def draw_cel_003_venusaur():
    img, draw = create_cel_badge_canvas((15, 52, 42, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # 6-Petal Cel Flower
    for a in range(0, 360, 60):
        rad = math.radians(a)
        px = cx + 80 * math.cos(rad)
        py = cy - 45 + 50 * math.sin(rad)
        draw.ellipse([px - 35, py - 35, px + 35, py + 35], fill=(240, 85, 130, 255), outline=(15, 45, 35, 255), width=6)
    draw.ellipse([cx - 35, cy - 85, cx + 35, cy - 35], fill=(250, 200, 45, 255), outline=(15, 45, 35, 255), width=6)

    # Wide Head
    draw.ellipse([cx - 115, cy - 40, cx + 115, cy + 85], fill=(55, 152, 130, 255), outline=(15, 45, 35, 255), width=7)
    draw.chord([cx - 115, cy - 40, cx + 115, cy + 85], start=20, end=160, fill=(30, 105, 88, 255))

    # Red Cel Eyes
    for eye_cx in [cx - 55, cx + 55]:
        draw.ellipse([eye_cx - 22, eye_cx - 15, eye_cx + 22, eye_cx + 20], fill=(220, 30, 40, 255), outline=(15, 45, 35, 255), width=5)
        draw.ellipse([eye_cx - 8, eye_cx - 5, eye_cx - 2, eye_cx + 2], fill=(255, 255, 255, 255))

    # Fangs
    draw.arc([cx - 55, cy + 15, cx + 55, cy + 60], start=0, end=180, fill=(15, 45, 35, 255), width=8)
    draw.polygon([(cx - 35, cy + 32), (cx - 22, cy + 32), (cx - 28, cy + 48)], fill=(255, 255, 255, 255), outline=(15, 45, 35, 255), width=3)
    draw.polygon([(cx + 22, cy + 32), (cx + 35, cy + 32), (cx + 28, cy + 48)], fill=(255, 255, 255, 255), outline=(15, 45, 35, 255), width=3)
    return img

def draw_cel_004_charmander():
    img, draw = create_cel_badge_canvas((180, 70, 24, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Cel Flame Tail Glow
    draw.polygon([(cx + 65, cy - 30), (cx + 125, cy - 100), (cx + 110, cy + 15)], fill=(255, 215, 30, 255), outline=(120, 30, 10, 255), width=6)
    draw.polygon([(cx + 80, cy - 20), (cx + 115, cy - 75), (cx + 100, cy + 5)], fill=(240, 60, 20, 255))

    # Orange Head & Cel Shadow Block
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 90], fill=(250, 130, 30, 255), outline=(120, 30, 10, 255), width=7)
    draw.chord([cx - 95, cy - 75, cx + 95, cy + 90], start=20, end=160, fill=(195, 80, 15, 255)) # Cel shadow block

    # Cel Anime Blue Eyes (Base + Shadow + Catchlights)
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, eye_cx - 30, eye_cx + 25, eye_cx + 35], fill=(20, 125, 190, 255), outline=(120, 30, 10, 255), width=6)
        draw.ellipse([eye_cx - 18, eye_cx, eye_cx + 18, eye_cx + 30], fill=(10, 65, 110, 255)) # Pupil shadow
        draw.ellipse([eye_cx - 12, eye_cx - 12, eye_cx - 2, eye_cx - 2], fill=(255, 255, 255, 255)) # Top catchlight
        draw.ellipse([eye_cx + 4, eye_cx + 10, eye_cx + 12, eye_cx + 18], fill=(255, 255, 255, 255)) # Bottom shine

    # Smile with Tongue
    draw.chord([cx - 35, cy + 15, cx + 35, cy + 60], start=0, end=180, fill=(180, 30, 35, 255), outline=(120, 30, 10, 255), width=6)
    draw.ellipse([cx - 18, cy + 38, cx + 18, cy + 58], fill=(250, 140, 160, 255))
    return img

def draw_cel_005_charmeleon():
    img, draw = create_cel_badge_canvas((145, 38, 18, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Horn (Base + Lineart)
    draw.polygon([(cx - 25, cy - 60), (cx, cy - 135), (cx + 25, cy - 60)], fill=(225, 45, 35, 255), outline=(100, 15, 10, 255), width=7)

    # Red Head
    draw.ellipse([cx - 95, cy - 70, cx + 95, cy + 90], fill=(225, 45, 35, 255), outline=(100, 15, 10, 255), width=7)
    draw.chord([cx - 95, cy - 70, cx + 95, cy + 90], start=20, end=160, fill=(165, 25, 18, 255)) # Cel shadow

    # Slanted White/Blue Eyes
    draw.polygon([(cx - 70, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 25), (cx - 75, cy + 10)], fill=(255, 255, 255, 255), outline=(100, 15, 10, 255), width=5)
    draw.ellipse([cx - 50, cy - 5, cx - 32, cy + 15], fill=(15, 95, 155, 255))

    draw.polygon([(cx + 15, cy - 10), (cx + 70, cy - 20), (cx + 75, cy + 10), (cx + 30, cy + 25)], fill=(255, 255, 255, 255), outline=(100, 15, 10, 255), width=5)
    draw.ellipse([cx + 32, cy - 5, cx + 50, cy + 15], fill=(15, 95, 155, 255))

    # Mouth & Fangs
    draw.arc([cx - 40, cy + 30, cx + 40, cy + 65], start=10, end=170, fill=(100, 15, 10, 255), width=7)
    draw.polygon([(cx - 25, cy + 38), (cx - 15, cy + 38), (cx - 20, cy + 52)], fill=(255, 255, 255, 255), outline=(100, 15, 10, 255), width=3)
    draw.polygon([(cx + 15, cy + 38), (cx + 25, cy + 38), (cx + 20, cy + 52)], fill=(255, 255, 255, 255), outline=(100, 15, 10, 255), width=3)
    return img

def draw_cel_006_charizard():
    img, draw = create_cel_badge_canvas((152, 48, 16, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Teal Wings
    draw.polygon([(cx - 140, cy - 75), (cx - 55, cy - 35), (cx - 115, cy + 55)], fill=(30, 160, 160, 255), outline=(100, 15, 10, 255), width=7)
    draw.polygon([(cx + 140, cy - 75), (cx + 55, cy - 35), (cx + 115, cy + 55)], fill=(30, 160, 160, 255), outline=(100, 15, 10, 255), width=7)

    # Horns
    draw.polygon([(cx - 60, cy - 55), (cx - 110, cy - 125), (cx - 30, cy - 65)], fill=(240, 105, 25, 255), outline=(100, 15, 10, 255), width=7)
    draw.polygon([(cx + 60, cy - 55), (cx + 110, cy - 125), (cx + 30, cy - 65)], fill=(240, 105, 25, 255), outline=(100, 15, 10, 255), width=7)

    # Dragon Head
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 90], fill=(240, 105, 25, 255), outline=(100, 15, 10, 255), width=7)
    draw.chord([cx - 90, cy - 60, cx + 90, cy + 90], start=20, end=160, fill=(180, 65, 15, 255))

    # Cyan Cel Eyes
    draw.polygon([(cx - 65, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 20), (cx - 70, cy + 10)], fill=(0, 185, 195, 255), outline=(100, 15, 10, 255), width=5)
    draw.polygon([(cx + 15, cy - 10), (cx + 65, cy - 20), (cx + 70, cy + 10), (cx + 30, cy + 20)], fill=(0, 185, 195, 255), outline=(100, 15, 10, 255), width=5)

    # Fangs
    draw.arc([cx - 45, cy + 20, cx + 45, cy + 65], start=0, end=180, fill=(100, 15, 10, 255), width=8)
    draw.polygon([(cx - 30, cy + 30), (cx - 18, cy + 30), (cx - 24, cy + 46)], fill=(255, 255, 255, 255), outline=(100, 15, 10, 255), width=3)
    draw.polygon([(cx + 18, cy + 30), (cx + 30, cy + 30), (cx + 24, cy + 46)], fill=(255, 255, 255, 255), outline=(100, 15, 10, 255), width=3)
    return img

def draw_cel_007_squirtle():
    img, draw = create_cel_badge_canvas((20, 80, 120, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Shell Rim
    draw.ellipse([cx - 105, cy + 25, cx + 105, cy + 115], fill=(245, 225, 170, 255), outline=(20, 50, 80, 255), width=7)

    # Head
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(100, 200, 245, 255), outline=(20, 50, 80, 255), width=7)
    draw.chord([cx - 95, cy - 75, cx + 95, cy + 85], start=20, end=160, fill=(55, 145, 195, 255)) # Cel shadow

    # Reddish Brown Cel Eyes
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, eye_cx - 30, eye_cx + 25, eye_cx + 35], fill=(175, 45, 85, 255), outline=(20, 50, 80, 255), width=6)
        draw.ellipse([eye_cx - 18, eye_cx, eye_cx + 18, eye_cx + 30], fill=(95, 15, 45, 255))
        draw.ellipse([eye_cx - 12, eye_cx - 12, eye_cx - 2, eye_cx - 2], fill=(255, 255, 255, 255))
        draw.ellipse([eye_cx + 4, eye_cx + 10, eye_cx + 12, eye_cx + 18], fill=(255, 255, 255, 255))

    # Smile
    draw.arc([cx - 30, cy + 20, cx + 30, cy + 50], start=20, end=160, fill=(20, 50, 80, 255), width=7)
    return img

def draw_cel_008_wartortle():
    img, draw = create_cel_badge_canvas((24, 62, 110, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Fluffy Cloud Ears
    for dx in [-1, 1]:
        ex = cx + dx * 90
        draw.ellipse([ex - 40, cy - 105, ex + 40, cy - 30], fill=(245, 245, 255, 255), outline=(20, 50, 80, 255), width=6)
        draw.ellipse([ex - 30, cy - 75, ex + 30, cy - 10], fill=(245, 245, 255, 255), outline=(20, 50, 80, 255), width=6)

    # Head
    draw.ellipse([cx - 90, cy - 70, cx + 90, cy + 85], fill=(90, 150, 230, 255), outline=(20, 50, 80, 255), width=7)
    draw.chord([cx - 90, cy - 70, cx + 90, cy + 85], start=20, end=160, fill=(45, 95, 175, 255))

    # Brown Cel Eyes
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 22, eye_cx - 25, eye_cx + 22, eye_cx + 30], fill=(150, 55, 35, 255), outline=(20, 50, 80, 255), width=6)
        draw.ellipse([eye_cx - 10, eye_cx - 10, eye_cx - 2, eye_cx - 2], fill=(255, 255, 255, 255))

    # Fang
    draw.arc([cx - 30, cy + 25, cx + 30, cy + 55], start=10, end=170, fill=(20, 50, 80, 255), width=7)
    draw.polygon([(cx - 18, cy + 32), (cx - 8, cy + 32), (cx - 13, cy + 45)], fill=(255, 255, 255, 255), outline=(20, 50, 80, 255), width=3)
    return img

def draw_cel_009_blastoise():
    img, draw = create_cel_badge_canvas((15, 44, 80, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Cannons
    draw.rectangle([cx - 130, cy - 130, cx - 75, cy - 10], fill=(195, 205, 220, 255), outline=(15, 44, 80, 255), width=7)
    draw.rectangle([cx + 75, cy - 130, cx + 130, cy - 10], fill=(195, 205, 220, 255), outline=(15, 44, 80, 255), width=7)

    # Tan Jaw
    draw.ellipse([cx - 95, cy - 10, cx + 95, cy + 100], fill=(245, 225, 180, 255), outline=(15, 44, 80, 255), width=7)

    # Head
    draw.ellipse([cx - 90, cy - 70, cx + 90, cy + 50], fill=(60, 120, 200, 255), outline=(15, 44, 80, 255), width=7)
    draw.chord([cx - 90, cy - 70, cx + 90, cy + 50], start=20, end=160, fill=(30, 75, 145, 255))

    # Brown Cel Eyes
    draw.polygon([(cx - 65, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 20), (cx - 70, cy + 10)], fill=(140, 55, 25, 255), outline=(15, 44, 80, 255), width=5)
    draw.polygon([(cx + 15, cy - 10), (cx + 65, cy - 20), (cx + 70, cy + 10), (cx + 30, cy + 20)], fill=(140, 55, 25, 255), outline=(15, 44, 80, 255), width=5)

    # Mouth Line
    draw.line([cx - 40, cy + 32, cx + 40, cy + 32], fill=(15, 44, 80, 255), width=8)
    return img

def draw_cel_010_caterpie():
    img, draw = create_cel_badge_canvas((35, 96, 34, 255))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # Red Y-Shaped Antenna (Base + Lineart)
    draw.polygon([(cx - 12, cy - 45), (cx - 70, cy - 130), (cx - 40, cy - 140), (cx, cy - 75)], fill=(235, 35, 45, 255), outline=(20, 50, 20, 255), width=6)
    draw.polygon([(cx + 12, cy - 45), (cx + 70, cy - 130), (cx + 40, cy - 140), (cx, cy - 75)], fill=(235, 35, 45, 255), outline=(20, 50, 20, 255), width=6)
    draw.ellipse([cx - 15, cy - 75, cx + 15, cy - 45], fill=(235, 35, 45, 255), outline=(20, 50, 20, 255), width=5)

    # Caterpillar Green Head
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 85], fill=(115, 210, 45, 255), outline=(20, 50, 20, 255), width=7)
    draw.chord([cx - 90, cy - 60, cx + 90, cy + 85], start=20, end=160, fill=(65, 145, 25, 255)) # Cel shadow

    # Yellow Ripped Black Eyes
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 30, eye_cx - 20, eye_cx + 30, eye_cx + 45], fill=(255, 220, 30, 255), outline=(20, 50, 20, 255), width=6)
        draw.ellipse([eye_cx - 20, eye_cx - 10, eye_cx + 20, eye_cx + 35], fill=(20, 25, 30, 255))
        draw.ellipse([eye_cx - 10, eye_cx, eye_cx + 5, eye_cx + 15], fill=(255, 255, 255, 255))

    # Mouth Segment
    draw.ellipse([cx - 18, cy + 45, cx + 18, cy + 68], fill=(240, 230, 120, 255), outline=(20, 50, 20, 255), width=5)
    return img

CEL_RENDERERS = [
    (1, "bulbasaur", draw_cel_001_bulbasaur, "global.png"),
    (2, "ivysaur", draw_cel_002_ivysaur, None),
    (3, "venusaur", draw_cel_003_venusaur, None),
    (4, "charmander", draw_cel_004_charmander, None),
    (5, "charmeleon", draw_cel_005_charmeleon, None),
    (6, "charizard", draw_cel_006_charizard, None),
    (7, "squirtle", draw_cel_007_squirtle, None),
    (8, "wartortle", draw_cel_008_wartortle, None),
    (9, "blastoise", draw_cel_009_blastoise, "download.png"),
    (10, "caterpie", draw_cel_010_caterpie, None),
]

def generate():
    print("🎨 渲染产出前 10 个高对比赛璐璐风格 (Cel-Shaded Anime Vector Badge) 徽章图标...")
    for dex_num, name_en, render_fn, semantic_name in CEL_RENDERERS:
        img = render_fn()
        save_cel_badge(img, dex_num, name_en, semantic_name)
        print(f"  ✓ 已完成赛璐璐徽章: #{dex_num:03d} {name_en}")

if __name__ == "__main__":
    generate()
