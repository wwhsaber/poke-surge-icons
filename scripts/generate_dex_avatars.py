#!/usr/bin/env python3
"""
generate_dex_avatars.py
精细重绘前 10 个首代宝可梦的高清头像插画图标 (108x108 RGBA PNG)：
001: 妙蛙种子 (Bulbasaur) - 双耳、红宝石大眼、青绿斑纹、背后宝蓝蕾丝/蕾苞
002: 妙蛙草 (Ivysaur) - 獠牙、坚毅绯红双眼、粉红花蕾
003: 妙蛙花 (Venusaur) - 宽头、虎牙、背靠巨型粉黄花朵
004: 小火龙 (Charmander) - 暖橙圆头、湛蓝大眼、开朗笑脸
005: 火恐龙 (Charmeleon) - 深红头颅、单顶角、犀利眼神
006: 喷火龙 (Charizard) - 龙头双角、蓝绿眼睛、龙牙与火光
007: 杰尼龟 (Squirtle) - 浅蓝圆头、紫红大眼、微笑龟嘴
008: 卡咪龟 (Wartortle) - 靛蓝头颅、羽毛状云朵白耳、小虎牙
009: 水箭龟 (Blastoise) - 粗犷蓝头、米色下颌、肩膀两侧双大水炮
010: 绿毛虫 (Caterpie) - 亮绿圆头、黑圈红瞳大眼、额头红色 Y 字触角
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"

RENDER_SIZE = 432 # 4x supersampling
TARGET_SIZE = 108

def create_base():
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    return img, draw

def save_avatar(img, dex_num, name_en):
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    filename1 = f"{dex_num:03d}-{name_en}.png"
    filename2 = f"{dex_num:03d}.png"
    DEX_DIR.mkdir(parents=True, exist_ok=True)
    final_img.save(DEX_DIR / filename1, "PNG", optimize=True)
    final_img.save(DEX_DIR / filename2, "PNG", optimize=True)

def draw_badge_bg(draw, bg_colors):
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r = RENDER_SIZE * 0.415 # Margin

    # Gradient circle
    for y in range(int(cy - r), int(cy + r) + 1):
        for x in range(int(cx - r), int(cx + r) + 1):
            dist = math.hypot(x - cx, y - cy)
            if dist <= r:
                t = (y - (cy - r)) / (2 * r)
                rc = int(bg_colors[0][0] * (1 - t) + bg_colors[1][0] * t)
                gc = int(bg_colors[0][1] * (1 - t) + bg_colors[1][1] * t)
                bc = int(bg_colors[0][2] * (1 - t) + bg_colors[1][2] * t)
                alpha = 255
                if dist > r - 3:
                    alpha = int(255 * (r - dist) / 3)
                draw.point((x, y), (rc, gc, bc, max(0, min(255, alpha))))

    # Highlight ring
    draw.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], outline=(255, 255, 255, 50), width=6)

# -------------------------------------------------------------
# 10 Detailed Avatar Renderers
# -------------------------------------------------------------

def draw_001_bulbasaur():
    img, draw = create_base()
    draw_badge_bg(draw, ((60, 190, 160), (20, 100, 80)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Plant Bulb peaking behind
    draw.polygon([(cx - 70, cy - 30), (cx, cy - 140), (cx + 70, cy - 30)], fill=(80, 200, 120, 255), outline=(30, 100, 50, 255), width=8)

    # Ears (Left & Right)
    draw.polygon([(cx - 100, cy - 90), (cx - 40, cy - 40), (cx - 110, cy + 10)], fill=(70, 175, 150, 255), outline=(30, 80, 60, 255), width=8)
    draw.polygon([(cx + 100, cy - 90), (cx + 40, cy - 40), (cx + 110, cy + 10)], fill=(70, 175, 150, 255), outline=(30, 80, 60, 255), width=8)
    # Inner Ear Pink
    draw.polygon([(cx - 90, cy - 75), (cx - 50, cy - 35), (cx - 95, cy)], fill=(230, 130, 150, 255))
    draw.polygon([(cx + 90, cy - 75), (cx + 50, cy - 35), (cx + 95, cy)], fill=(230, 130, 150, 255))

    # Main Head (Teal Blue-Green)
    draw.ellipse([cx - 105, cy - 65, cx + 105, cy + 95], fill=(70, 175, 150, 255), outline=(30, 80, 60, 255), width=8)

    # Dark Green Spots
    draw.ellipse([cx - 35, cy - 45, cx + 5, cy - 20], fill=(35, 110, 90, 255))
    draw.ellipse([cx + 35, cy - 30, cx + 65, cy - 5], fill=(35, 110, 90, 255))

    # Large Ruby Red Eyes
    # Left Eye
    draw.ellipse([cx - 75, cy - 25, cx - 20, cy + 40], fill=(230, 35, 60, 255), outline=(30, 80, 60, 255), width=6)
    draw.ellipse([cx - 65, cy - 15, cx - 40, cy + 15], fill=(160, 15, 35, 255))
    draw.ellipse([cx - 60, cy - 15, cx - 45, cy], fill=(255, 255, 255, 255)) # Pupil catchlight

    # Right Eye
    draw.ellipse([cx + 20, cy - 25, cx + 75, cy + 40], fill=(230, 35, 60, 255), outline=(30, 80, 60, 255), width=6)
    draw.ellipse([cx + 40, cy - 15, cx + 65, cy + 15], fill=(160, 15, 35, 255))
    draw.ellipse([cx + 45, cy - 15, cx + 60, cy], fill=(255, 255, 255, 255))

    # Snout nostrils & Smile
    draw.ellipse([cx - 12, cy + 28, cx - 4, cy + 34], fill=(30, 80, 60, 255))
    draw.ellipse([cx + 4, cy + 28, cx + 12, cy + 34], fill=(30, 80, 60, 255))
    draw.arc([cx - 30, cy + 35, cx + 30, cy + 65], start=20, end=160, fill=(30, 80, 60, 255), width=7)
    return img

def draw_002_ivysaur():
    img, draw = create_base()
    draw_badge_bg(draw, ((50, 170, 140), (15, 85, 65)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Pink Flower Bud on top/behind head
    draw.ellipse([cx - 60, cy - 135, cx + 60, cy - 25], fill=(240, 90, 140, 255), outline=(140, 30, 70, 255), width=8)

    # Pointed Ears
    draw.polygon([(cx - 105, cy - 85), (cx - 40, cy - 35), (cx - 110, cy + 15)], fill=(60, 160, 135, 255), outline=(20, 70, 50, 255), width=8)
    draw.polygon([(cx + 105, cy - 85), (cx + 40, cy - 35), (cx + 110, cy + 15)], fill=(60, 160, 135, 255), outline=(20, 70, 50, 255), width=8)

    # Head Body
    draw.ellipse([cx - 105, cy - 55, cx + 105, cy + 95], fill=(60, 160, 135, 255), outline=(20, 70, 50, 255), width=8)

    # Crimson Eyes (Fierce)
    draw.polygon([(cx - 75, cy - 20), (cx - 20, cy - 10), (cx - 30, cy + 35), (cx - 75, cy + 20)], fill=(220, 25, 45, 255), outline=(20, 70, 50, 255), width=6)
    draw.ellipse([cx - 55, cy - 10, cx - 40, cy + 10], fill=(255, 255, 255, 255))

    draw.polygon([(cx + 20, cy - 10), (cx + 75, cy - 20), (cx + 75, cy + 20), (cx + 30, cy + 35)], fill=(220, 25, 45, 255), outline=(20, 70, 50, 255), width=6)
    draw.ellipse([cx + 40, cy - 10, cx + 55, cy + 10], fill=(255, 255, 255, 255))

    # Fangs & Mouth
    draw.arc([cx - 35, cy + 30, cx + 35, cy + 65], start=10, end=170, fill=(20, 70, 50, 255), width=7)
    draw.polygon([(cx - 25, cy + 42), (cx - 15, cy + 42), (cx - 20, cy + 55)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 15, cy + 42), (cx + 25, cy + 42), (cx + 20, cy + 55)], fill=(255, 255, 255, 255))
    return img

def draw_003_venusaur():
    img, draw = create_base()
    draw_badge_bg(draw, ((40, 150, 120), (10, 75, 55)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # Giant Pink Flower Petals behind head
    for a in [0, 45, 90, 135, 180, 225, 270, 315]:
        rad = math.radians(a)
        px = cx + 95 * math.cos(rad)
        py = cy - 40 + 65 * math.sin(rad)
        draw.ellipse([px - 45, py - 45, px + 45, py + 45], fill=(245, 100, 150, 255), outline=(160, 30, 80, 255), width=6)
    draw.ellipse([cx - 40, cy - 90, cx + 40, cy - 30], fill=(255, 210, 50, 255)) # Yellow center

    # Broad Head
    draw.ellipse([cx - 120, cy - 50, cx + 120, cy + 85], fill=(50, 140, 120, 255), outline=(15, 60, 45, 255), width=8)

    # Small Red Eyes
    draw.ellipse([cx - 85, cy - 20, cx - 35, cy + 20], fill=(230, 30, 40, 255), outline=(15, 60, 45, 255), width=6)
    draw.ellipse([cx - 65, cy - 10, cx - 50, cy + 5], fill=(255, 255, 255, 255))

    draw.ellipse([cx + 35, cy - 20, cx + 85, cy + 20], fill=(230, 30, 40, 255), outline=(15, 60, 45, 255), width=6)
    draw.ellipse([cx + 50, cy - 10, cx + 65, cy + 5], fill=(255, 255, 255, 255))

    # Wide Jaw & Fangs
    draw.arc([cx - 60, cy + 15, cx + 60, cy + 65], start=0, end=180, fill=(15, 60, 45, 255), width=8)
    draw.polygon([(cx - 40, cy + 38), (cx - 25, cy + 38), (cx - 32, cy + 55)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 25, cy + 38), (cx + 40, cy + 38), (cx + 32, cy + 55)], fill=(255, 255, 255, 255))
    return img

def draw_004_charmander():
    img, draw = create_base()
    draw_badge_bg(draw, ((255, 140, 40), (200, 60, 10)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Flame Tail Aura in background
    draw.polygon([(cx + 70, cy - 40), (cx + 140, cy - 110), (cx + 120, cy + 10)], fill=(255, 215, 0, 255))
    draw.polygon([(cx + 85, cy - 30), (cx + 125, cy - 85), (cx + 110, cy)], fill=(255, 60, 20, 255))

    # Orange Head
    draw.ellipse([cx - 100, cy - 80, cx + 100, cy + 90], fill=(255, 135, 25, 255), outline=(160, 50, 0, 255), width=8)

    # Cute Large Teal Blue Eyes
    draw.ellipse([cx - 75, cy - 35, cx - 15, cy + 35], fill=(20, 130, 190, 255), outline=(160, 50, 0, 255), width=6)
    draw.ellipse([cx - 60, cy - 20, cx - 30, cy + 20], fill=(10, 60, 100, 255))
    draw.ellipse([cx - 55, cy - 20, cx - 40, cy - 5], fill=(255, 255, 255, 255)) # Shiny highlight

    draw.ellipse([cx + 15, cy - 35, cx + 75, cy + 35], fill=(20, 130, 190, 255), outline=(160, 50, 0, 255), width=6)
    draw.ellipse([cx + 30, cy - 20, cx + 60, cy + 20], fill=(10, 60, 100, 255))
    draw.ellipse([cx + 40, cy - 20, cx + 55, cy - 5], fill=(255, 255, 255, 255))

    # Cute Happy Open Smile
    draw.chord([cx - 40, cy + 15, cx + 40, cy + 65], start=0, end=180, fill=(220, 40, 50, 255), outline=(160, 50, 0, 255), width=6)
    draw.ellipse([cx - 20, cy + 40, cx + 20, cy + 62], fill=(255, 140, 160, 255)) # Tongue
    return img

def draw_005_charmeleon():
    img, draw = create_base()
    draw_badge_bg(draw, ((230, 60, 45), (150, 20, 15)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Single Sharp Horn extending back
    draw.polygon([(cx - 30, cy - 70), (cx, cy - 145), (cx + 30, cy - 70)], fill=(220, 45, 35, 255), outline=(130, 15, 10, 255), width=8)

    # Red Head
    draw.ellipse([cx - 100, cy - 75, cx + 100, cy + 90], fill=(220, 45, 35, 255), outline=(130, 15, 10, 255), width=8)

    # Sharp Glaring Eyes
    draw.polygon([(cx - 75, cy - 25), (cx - 15, cy - 10), (cx - 35, cy + 30), (cx - 80, cy + 15)], fill=(255, 255, 255, 255), outline=(130, 15, 10, 255), width=6)
    draw.ellipse([cx - 55, cy - 10, cx - 35, cy + 15], fill=(10, 80, 140, 255))

    draw.polygon([(cx + 15, cy - 10), (cx + 75, cy - 25), (cx + 80, cy + 15), (cx + 35, cy + 30)], fill=(255, 255, 255, 255), outline=(130, 15, 10, 255), width=6)
    draw.ellipse([cx + 35, cy - 10, cx + 55, cy + 15], fill=(10, 80, 140, 255))

    # Mouth with Fangs
    draw.arc([cx - 45, cy + 30, cx + 45, cy + 70], start=10, end=170, fill=(130, 15, 10, 255), width=8)
    draw.polygon([(cx - 30, cy + 42), (cx - 20, cy + 42), (cx - 25, cy + 56)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 20, cy + 42), (cx + 30, cy + 42), (cx + 25, cy + 56)], fill=(255, 255, 255, 255))
    return img

def draw_006_charizard():
    img, draw = create_base()
    draw_badge_bg(draw, ((245, 110, 20), (140, 30, 10)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Dragon Wings Backdrop (Teal Inside)
    draw.polygon([(cx - 145, cy - 80), (cx - 60, cy - 40), (cx - 120, cy + 60)], fill=(40, 170, 170, 255), outline=(140, 30, 10, 255), width=8)
    draw.polygon([(cx + 145, cy - 80), (cx + 60, cy - 40), (cx + 120, cy + 60)], fill=(40, 170, 170, 255), outline=(140, 30, 10, 255), width=8)

    # Twin Backward Horns
    draw.polygon([(cx - 65, cy - 60), (cx - 115, cy - 135), (cx - 35, cy - 70)], fill=(240, 105, 20, 255), outline=(140, 30, 10, 255), width=8)
    draw.polygon([(cx + 65, cy - 60), (cx + 115, cy - 135), (cx + 35, cy - 70)], fill=(240, 105, 20, 255), outline=(140, 30, 10, 255), width=8)

    # Main Dragon Head
    draw.ellipse([cx - 95, cy - 65, cx + 95, cy + 90], fill=(240, 105, 20, 255), outline=(140, 30, 10, 255), width=8)

    # Cyan Dragon Eyes
    draw.polygon([(cx - 70, cy - 25), (cx - 15, cy - 15), (cx - 30, cy + 25), (cx - 75, cy + 10)], fill=(0, 190, 200, 255), outline=(140, 30, 10, 255), width=6)
    draw.ellipse([cx - 50, cy - 10, cx - 35, cy + 10], fill=(0, 60, 80, 255))
    draw.ellipse([cx - 48, cy - 10, cx - 40, cy - 2], fill=(255, 255, 255, 255))

    draw.polygon([(cx + 15, cy - 15), (cx + 70, cy - 25), (cx + 75, cy + 10), (cx + 30, cy + 25)], fill=(0, 190, 200, 255), outline=(140, 30, 10, 255), width=6)
    draw.ellipse([cx + 35, cy - 10, cx + 50, cy + 10], fill=(0, 60, 80, 255))
    draw.ellipse([cx + 40, cy - 10, cx + 48, cy - 2], fill=(255, 255, 255, 255))

    # Dragon Snout & Fangs
    draw.arc([cx - 50, cy + 20, cx + 50, cy + 70], start=0, end=180, fill=(140, 30, 10, 255), width=8)
    draw.polygon([(cx - 35, cy + 32), (cx - 22, cy + 32), (cx - 28, cy + 50)], fill=(255, 255, 255, 255))
    draw.polygon([(cx + 22, cy + 32), (cx + 35, cy + 32), (cx + 28, cy + 50)], fill=(255, 255, 255, 255))
    return img

def draw_007_squirtle():
    img, draw = create_base()
    draw_badge_bg(draw, ((100, 190, 240), (30, 110, 170)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Shell Rim at base of neck
    draw.ellipse([cx - 110, cy + 20, cx + 110, cy + 115], fill=(245, 230, 180, 255), outline=(160, 110, 40, 255), width=8)

    # Smooth Light Blue Round Turtle Head
    draw.ellipse([cx - 100, cy - 80, cx + 100, cy + 85], fill=(115, 205, 245, 255), outline=(30, 100, 150, 255), width=8)

    # Reddish-Brown Eyes
    draw.ellipse([cx - 75, cy - 35, cx - 15, cy + 35], fill=(170, 50, 90, 255), outline=(30, 100, 150, 255), width=6)
    draw.ellipse([cx - 60, cy - 20, cx - 30, cy + 20], fill=(90, 15, 45, 255))
    draw.ellipse([cx - 55, cy - 20, cx - 40, cy - 5], fill=(255, 255, 255, 255))

    draw.ellipse([cx + 15, cy - 35, cx + 75, cy + 35], fill=(170, 50, 90, 255), outline=(30, 100, 150, 255), width=6)
    draw.ellipse([cx + 30, cy - 20, cx + 60, cy + 20], fill=(90, 15, 45, 255))
    draw.ellipse([cx + 40, cy - 20, cx + 55, cy - 5], fill=(255, 255, 255, 255))

    # Curved Smile Beak
    draw.arc([cx - 35, cy + 20, cx + 35, cy + 55], start=20, end=160, fill=(30, 100, 150, 255), width=7)
    return img

def draw_008_wartortle():
    img, draw = create_base()
    draw_badge_bg(draw, ((90, 150, 230), (25, 80, 160)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Signature Fluffy Cloud-like Ears (Left & Right)
    for dx in [-1, 1]:
        ex = cx + dx * 95
        draw.ellipse([ex - 45, cy - 110, ex + 45, cy - 30], fill=(245, 245, 255, 255), outline=(160, 180, 210, 255), width=6)
        draw.ellipse([ex - 35, cy - 80, ex + 35, cy - 10], fill=(245, 245, 255, 255), outline=(160, 180, 210, 255), width=6)

    # Indigo Blue Turtle Head
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(90, 150, 230, 255), outline=(20, 60, 130, 255), width=8)

    # Stern Brown Eyes
    draw.ellipse([cx - 70, cy - 30, cx - 15, cy + 30], fill=(150, 60, 40, 255), outline=(20, 60, 130, 255), width=6)
    draw.ellipse([cx - 55, cy - 15, cx - 30, cy + 15], fill=(80, 25, 10, 255))
    draw.ellipse([cx - 50, cy - 15, cx - 38, cy - 3], fill=(255, 255, 255, 255))

    draw.ellipse([cx + 15, cy - 30, cx + 70, cy + 30], fill=(150, 60, 40, 255), outline=(20, 60, 130, 255), width=6)
    draw.ellipse([cx + 30, cy - 15, cx + 55, cy + 15], fill=(80, 25, 10, 255))
    draw.ellipse([cx + 38, cy - 15, cx + 50, cy - 3], fill=(255, 255, 255, 255))

    # Fang poking out
    draw.arc([cx - 35, cy + 25, cx + 35, cy + 60], start=10, end=170, fill=(20, 60, 130, 255), width=7)
    draw.polygon([(cx - 20, cy + 35), (cx - 10, cy + 35), (cx - 15, cy + 48)], fill=(255, 255, 255, 255))
    return img

def draw_009_blastoise():
    img, draw = create_base()
    draw_badge_bg(draw, ((60, 120, 200), (15, 60, 130)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Twin Hydraulic Metallic Water Cannons behind shoulders!
    draw.rectangle([cx - 135, cy - 135, cx - 75, cy - 10], fill=(200, 210, 225, 255), outline=(80, 90, 110, 255), width=8)
    draw.ellipse([cx - 135, cy - 145, cx - 75, cy - 125], fill=(130, 140, 160, 255), outline=(80, 90, 110, 255), width=6)

    draw.rectangle([cx + 75, cy - 135, cx + 135, cy - 10], fill=(200, 210, 225, 255), outline=(80, 90, 110, 255), width=8)
    draw.ellipse([cx + 75, cy - 145, cx + 135, cy - 125], fill=(130, 140, 160, 255), outline=(80, 90, 110, 255), width=6)

    # Cream/Tan Lower Jaw
    draw.ellipse([cx - 100, cy - 10, cx + 100, cy + 105], fill=(245, 225, 180, 255), outline=(15, 50, 110, 255), width=8)

    # Dark Blue Turtle Head
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 55], fill=(60, 120, 200, 255), outline=(15, 50, 110, 255), width=8)

    # Heavy Brow & Brown Eyes
    draw.polygon([(cx - 70, cy - 25), (cx - 15, cy - 15), (cx - 30, cy + 20), (cx - 75, cy + 10)], fill=(140, 60, 30, 255), outline=(15, 50, 110, 255), width=6)
    draw.ellipse([cx - 50, cy - 10, cx - 35, cy + 10], fill=(50, 20, 10, 255))

    draw.polygon([(cx + 15, cy - 15), (cx + 70, cy - 25), (cx + 75, cy + 10), (cx + 30, cy + 20)], fill=(140, 60, 30, 255), outline=(15, 50, 110, 255), width=6)
    draw.ellipse([cx + 35, cy - 10, cx + 50, cy + 10], fill=(50, 20, 10, 255))

    # Stern Mouth Line
    draw.line([cx - 45, cy + 35, cx + 45, cy + 35], fill=(15, 50, 110, 255), width=8)
    return img

def draw_010_caterpie():
    img, draw = create_base()
    draw_badge_bg(draw, ((120, 210, 50), (45, 120, 15)))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 15

    # Signature Red Y-Shaped Antenna (Ypsiliform Horn) Sprouting on Forehead!
    draw.polygon([(cx - 15, cy - 50), (cx - 75, cy - 135), (cx - 45, cy - 145), (cx, cy - 80)], fill=(235, 40, 50, 255), outline=(140, 10, 20, 255), width=6)
    draw.polygon([(cx + 15, cy - 50), (cx + 75, cy - 135), (cx + 45, cy - 145), (cx, cy - 80)], fill=(235, 40, 50, 255), outline=(140, 10, 20, 255), width=6)
    draw.ellipse([cx - 15, cy - 80, cx + 15, cy - 50], fill=(235, 40, 50, 255))

    # Bright Caterpillar Green Round Head
    draw.ellipse([cx - 95, cy - 65, cx + 95, cy + 85], fill=(115, 205, 45, 255), outline=(30, 90, 10, 255), width=8)

    # Huge Round Black Ring Eyes with Yellow Rims
    draw.ellipse([cx - 80, cy - 25, cx - 15, cy + 45], fill=(255, 220, 30, 255), outline=(30, 90, 10, 255), width=6)
    draw.ellipse([cx - 70, cy - 15, cx - 25, cy + 35], fill=(20, 25, 30, 255))
    draw.ellipse([cx - 55, cy - 5, cx - 40, cy + 10], fill=(255, 255, 255, 255)) # Pupil

    draw.ellipse([cx + 15, cy - 25, cx + 80, cy + 45], fill=(255, 220, 30, 255), outline=(30, 90, 10, 255), width=6)
    draw.ellipse([cx + 25, cy - 15, cx + 70, cy + 35], fill=(20, 25, 30, 255))
    draw.ellipse([cx + 40, cy - 5, cx + 55, cy + 10], fill=(255, 255, 255, 255))

    # Cute Mouth Segment
    draw.ellipse([cx - 20, cy + 45, cx + 20, cy + 70], fill=(240, 230, 120, 255), outline=(30, 90, 10, 255), width=6)
    return img

RENDERERS = [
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

def generate():
    print("🎨 重绘前 10 个高清宝可梦角色头像 (108x108 RGBA PNG)...")
    for dex_num, name_en, render_fn in RENDERERS:
        img = render_fn()
        save_avatar(img, dex_num, name_en)
        print(f"  ✓ 已完成头像: #{dex_num:03d} {name_en}")

if __name__ == "__main__":
    generate()
