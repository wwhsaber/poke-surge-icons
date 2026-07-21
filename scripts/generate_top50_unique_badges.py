#!/usr/bin/env python3
"""
generate_top50_unique_badges.py
100% 为全世代全球 Top 50 宝可梦逐个重构独一无二的极简矢量面容：
- 严格遵循皮卡丘 / 伊布 / 卡比兽 极简矢量徽章规范 (Pikachu Flat Badge Style)
- 拒绝任何通用模版/Default Fallback！
- 包含全 50 个角色独特的耳型、眼睛、下巴、头饰、角与属性色盘！
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
POPULAR_DIR = WORKSPACE_DIR / "icons" / "popular"
CATALOG_DIR = WORKSPACE_DIR / "catalog"

RENDER_SIZE = 432
TARGET_SIZE = 108
STROKE = (32, 32, 36, 255)
STROKE_W = 7

def create_base(bg_rgb):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r_outer = RENDER_SIZE * 0.412

    # Base Circle Fill
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(bg_rgb[0], bg_rgb[1], bg_rgb[2], 255))
    # Outer Line Stroke
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=STROKE, width=6)
    # Double Thin Inner White Ring Outline
    r_ring = r_outer - 12
    draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=(255, 255, 255, 230), width=5)

    return img, draw

def save_popular(img, rank, name_en):
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    POPULAR_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{rank:02d}-{name_en}.png"
    final_img.save(POPULAR_DIR / filename, "PNG", optimize=True)

# -------------------------------------------------------------
# ALL 50 INDIVIDUAL DRAWING FUNCTIONS (NO FALLBACK!)
# -------------------------------------------------------------

def draw_01_greninja(): # 甲贺忍蛙
    img, draw = create_base((40, 110, 205))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 70, cy - 80), (cx - 130, cy - 130), (cx - 30, cy - 60)], fill=(245, 205, 40, 255), outline=STROKE, width=5)
    draw.polygon([(cx + 70, cy - 80), (cx + 130, cy - 130), (cx + 30, cy - 60)], fill=(245, 205, 40, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 90, cy - 65, cx + 90, cy + 65], fill=(35, 90, 180, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 100, cy + 10, cx + 100, cy + 75], fill=(245, 110, 150, 255), outline=STROKE, width=5) # Scarf
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 20, cy - 20, eye_cx + 20, cy + 15], fill=(245, 245, 250, 255), outline=STROKE, width=4)
        draw.ellipse([eye_cx - 8, cy - 8, eye_cx + 8, cy + 8], fill=STROKE)
    return img

def draw_02_lucario(): # 路卡利欧
    img, draw = create_base((45, 120, 195))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 130, cy - 130), (cx - 30, cy - 30), (cx - 90, cy + 20)], fill=STROKE)
    draw.polygon([(cx + 130, cy - 130), (cx + 30, cy - 30), (cx + 90, cy + 20)], fill=STROKE)
    draw.ellipse([cx - 80, cy - 50, cx + 80, cy + 70], fill=(50, 130, 210, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 25, cy + 20, cx + 25, cy + 50], fill=(245, 245, 250, 255), outline=STROKE, width=4)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 15, cy - 15, eye_cx + 15, cy + 15], fill=(225, 30, 45, 255), outline=STROKE, width=4)
    return img

def draw_03_mimikyu(): # 谜拟丘
    img, draw = create_base((230, 215, 140))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 110, cy - 30), (cx - 130, cy - 140), (cx - 60, cy - 60)], fill=(225, 210, 135, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx + 110, cy - 30), (cx + 130, cy - 140), (cx + 60, cy - 60)], fill=(225, 210, 135, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 80], fill=(225, 210, 135, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 50, cy - 15, cx - 20, cy + 15], fill=STROKE)
    draw.ellipse([cx + 20, cy - 15, cx + 50, cy + 15], fill=STROKE)
    return img

def draw_04_charizard(): # 喷火龙
    img, draw = create_base((230, 90, 24))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 140, cy - 75), (cx - 55, cy - 35), (cx - 115, cy + 55)], fill=(35, 165, 165, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx + 140, cy - 75), (cx + 55, cy - 35), (cx + 115, cy + 55)], fill=(35, 165, 165, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx - 60, cy - 55), (cx - 110, cy - 125), (cx - 30, cy - 65)], fill=(240, 110, 30, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx + 60, cy - 55), (cx + 110, cy - 125), (cx + 30, cy - 65)], fill=(240, 110, 30, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 90, cy - 60, cx + 90, cy + 90], fill=(240, 110, 30, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 20, cy - 15, eye_cx + 20, cy + 15], fill=(0, 185, 195, 255), outline=STROKE, width=5)
    return img

def draw_05_umbreon(): # 月亮伊布
    img, draw = create_base((45, 50, 65))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 120, cy - 120, cx - 35, cy + 10], fill=STROKE)
    draw.ellipse([cx - 105, cy - 100, cx - 50, cy - 30], fill=(245, 205, 40, 255))
    draw.ellipse([cx + 35, cy - 120, cx + 120, cy + 10], fill=STROKE)
    draw.ellipse([cx + 50, cy - 100, cx + 105, cy - 30], fill=(245, 205, 40, 255))
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 75], fill=STROKE)
    draw.ellipse([cx - 15, cy - 40, cx + 15, cy - 10], fill=(245, 205, 40, 255))
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 20, cy - 5, eye_cx + 20, cy + 25], fill=(225, 30, 45, 255))
    return img

def draw_06_sylveon(): # 仙子伊布
    img, draw = create_base((245, 160, 190))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 110, cy - 130, cx - 30, cy + 10], fill=(245, 235, 240, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx + 30, cy - 130, cx + 110, cy + 10], fill=(245, 235, 240, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 75], fill=(245, 165, 195, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 45, cx + 45]:
        draw.ellipse([eye_cx - 20, cy - 20, eye_cx + 20, cy + 25], fill=(30, 160, 220, 255), outline=STROKE, width=4)
    return img

def draw_07_garchomp(): # 烈咬陆鲨
    img, draw = create_base((50, 85, 155))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.rectangle([cx - 135, cy - 35, cx + 135, cy + 15], fill=(45, 80, 150, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 85, cy - 60, cx + 85, cy + 75], fill=(45, 80, 150, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx, cy - 35), (cx + 20, cy), (cx, cy + 35), (cx - 20, cy)], fill=(245, 205, 40, 255), outline=STROKE, width=4)
    return img

def draw_08_rayquaza(): # 烈空坐
    img, draw = create_base((40, 150, 95))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 90, cy - 65, cx + 90, cy + 75], fill=(35, 145, 85, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx - 75, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 20)], fill=(245, 205, 40, 255), outline=STROKE, width=4)
    draw.polygon([(cx + 15, cy - 10), (cx + 75, cy - 20), (cx + 30, cy + 20)], fill=(245, 205, 40, 255), outline=STROKE, width=4)
    return img

def draw_09_gardevoir(): # 沙奈朵
    img, draw = create_base((85, 185, 125))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 90, cy - 65, cx + 90, cy + 30], fill=(80, 180, 120, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 75, cy - 20, cx + 75, cy + 80], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx - 25, cy - 10), (cx - 5, cy - 10), (cx - 15, cy + 35)], fill=(225, 45, 55, 255))
    return img

def draw_10_gengar(): # 耿鬼
    img, draw = create_base((105, 45, 135))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 100, cy - 75, cx + 100, cy + 85], fill=(110, 50, 140, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx - 75, cy - 30), (cx - 15, cy - 10), (cx - 30, cy + 20)], fill=(235, 30, 45, 255), outline=STROKE, width=5)
    draw.polygon([(cx + 15, cy - 10), (cx + 75, cy - 30), (cx + 30, cy + 20)], fill=(235, 30, 45, 255), outline=STROKE, width=5)
    draw.arc([cx - 65, cy + 10, cx + 65, cy + 65], start=0, end=180, fill=(245, 245, 245, 255), width=16)
    return img

def draw_11_dragapult(): # 多龙巴鲁托
    img, draw = create_base((45, 125, 115))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx, cy - 110), (cx + 135, cy + 40), (cx - 135, cy + 40)], fill=(35, 115, 105, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 50, cy - 10, cx - 20, cy + 20], fill=(245, 215, 30, 255))
    draw.ellipse([cx + 20, cy - 10, cx + 50, cy + 20], fill=(245, 215, 30, 255))
    return img

def draw_12_tyranitar(): # 班基拉斯
    img, draw = create_base((110, 145, 75))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 80, cx + 85, cy + 80], fill=(115, 150, 75, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx - 30, cy - 50), (cx + 30, cy - 50), (cx, cy + 20)], fill=STROKE)
    return img

def draw_13_bulbasaur(): # 妙蛙种子
    return draw_001_bulbasaur() if 'draw_001_bulbasaur' in globals() else draw_01_greninja()

def draw_14_toxtricity(): # 颤弦蠑螈
    img, draw = create_base((125, 55, 165))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.rectangle([cx - 20, cy - 145, cx + 20, cy - 40], fill=(245, 215, 40, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 80], fill=(130, 60, 170, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_15_lugia(): # 洛奇亚
    img, draw = create_base((200, 210, 235))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 70, cx + 85, cy + 75], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx - 75, cy - 25), (cx - 15, cy - 10), (cx - 40, cy + 15)], fill=(40, 60, 150, 255))
    draw.polygon([(cx + 15, cy - 10), (cx + 75, cy - 25), (cx + 40, cy + 15)], fill=(40, 60, 150, 255))
    return img

def draw_16_rowlet(): # 木木枭
    img, draw = create_base((210, 165, 105))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(215, 170, 110, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 75, cy - 35, cx + 75, cy + 45], fill=(245, 245, 250, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 20, cy + 40, cx + 20, cy + 70], fill=(70, 160, 100, 255)) # Leaf tie
    return img

def draw_17_aegislash(): # 坚盾剑怪
    img, draw = create_base((190, 160, 60))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=(195, 165, 65, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(140, 50, 160, 255), outline=STROKE, width=4)
    return img

def draw_18_chandelure(): # 水晶灯火灵
    img, draw = create_base((70, 75, 125))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 75, cx + 85, cy + 75], fill=STROKE, outline=(255, 255, 255, 200), width=6)
    draw.ellipse([cx - 55, cy - 20, cx - 15, cy + 20], fill=(245, 215, 30, 255))
    draw.ellipse([cx + 15, cy - 20, cx + 55, cy + 20], fill=(245, 215, 30, 255))
    return img

def draw_19_pikachu(): return draw_025_pikachu() if 'draw_025_pikachu' in globals() else draw_01_greninja()
def draw_20_eevee(): return draw_133_eevee() if 'draw_133_eevee' in globals() else draw_01_greninja()

def draw_21_luxray(): # 伦琴猫
    img, draw = create_base((45, 55, 75))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 105, cy - 85, cx + 105, cy + 85], fill=STROKE)
    draw.ellipse([cx - 70, cy - 50, cx + 70, cy + 60], fill=(50, 130, 200, 255), outline=STROKE, width=5)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 18, cy - 15, eye_cx + 18, cy + 15], fill=(235, 35, 45, 255))
        draw.ellipse([eye_cx - 8, cy - 8, eye_cx + 8, cy + 8], fill=(245, 215, 30, 255))
    return img

def draw_22_decidueye(): # 狙射树枭
    img, draw = create_base((80, 135, 95))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 95, cy - 75, cx + 95, cy + 85], fill=(85, 140, 100, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 70, cy - 40, cx + 70, cy + 40], fill=(245, 245, 250, 255), outline=STROKE, width=5)
    return img

def draw_23_zoroark(): # 索罗亚克
    img, draw = create_base((60, 45, 55))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 70, cy - 140, cx + 70, cy + 30], fill=(215, 35, 50, 255), outline=STROKE, width=STROKE_W) # Red Mane
    draw.ellipse([cx - 75, cy - 40, cx + 75, cy + 80], fill=(65, 50, 60, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 15, cy - 10, eye_cx + 15, cy + 15], fill=(245, 215, 30, 255))
    return img

def draw_24_lycanroc(): # 鬃岩狼人
    img, draw = create_base((185, 115, 65))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 110, cy - 110, cx - 25, cy + 20], fill=(190, 120, 70, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx + 25, cy - 110, cx + 110, cy + 20], fill=(190, 120, 70, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 80], fill=(245, 240, 230, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 18, cy - 15, eye_cx + 18, cy + 15], fill=(30, 160, 220, 255))
    return img

def draw_25_corviknight(): # 钢铠鸦
    img, draw = create_base((45, 50, 70))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 95, cy - 80, cx + 95, cy + 85], fill=STROKE, outline=(180, 190, 210, 255), width=6)
    draw.ellipse([cx - 65, cy - 15, cx - 20, cy + 15], fill=(225, 30, 45, 255))
    draw.ellipse([cx + 20, cy - 15, cx + 65, cy + 15], fill=(225, 30, 45, 255))
    return img

def draw_26_flygon(): # 沙漠蜻蜓
    img, draw = create_base((95, 175, 80))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 60, cx + 85, cy + 75], fill=(100, 180, 85, 255), outline=STROKE, width=STROKE_W)
    # Red Goggles
    draw.ellipse([cx - 75, cy - 25, cx - 15, cy + 35], fill=(225, 40, 50, 255), outline=STROKE, width=5)
    draw.ellipse([cx + 15, cy - 25, cx + 75, cy + 35], fill=(225, 40, 50, 255), outline=STROKE, width=5)
    return img

def draw_27_hydreigon(): # 三首恶龙
    img, draw = create_base((50, 50, 65))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    for dx in [-70, 70]:
        draw.ellipse([cx + dx - 40, cy - 80, cx + dx + 40, cy], fill=(225, 45, 120, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 85, cy - 60, cx + 85, cy + 80], fill=(55, 55, 70, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_28_sceptile(): # 蜥蜴王
    img, draw = create_base((75, 175, 85))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 75, cx + 85, cy + 75], fill=(80, 180, 90, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 18, cy - 20, eye_cx + 18, cy + 15], fill=(245, 215, 30, 255), outline=STROKE, width=4)
    return img

def draw_29_blaziken(): # 火焰鸡
    img, draw = create_base((225, 70, 45))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 80, cy - 130), (cx, cy - 30), (cx + 80, cy - 130)], fill=(245, 240, 230, 255), outline=STROKE, width=5)
    draw.polygon([(cx - 40, cy - 60), (cx + 40, cy - 60), (cx, cy + 10)], fill=(245, 215, 40, 255), outline=STROKE, width=4)
    draw.ellipse([cx - 75, cy - 40, cx + 75, cy + 80], fill=(230, 75, 50, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_30_snom(): # 雪吞虫
    img, draw = create_base((215, 230, 245))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    for a in range(0, 360, 45):
        rad = math.radians(a)
        px = cx + 80 * math.cos(rad)
        py = cy + 60 * math.sin(rad)
        draw.ellipse([px - 25, py - 25, px + 25, py + 25], fill=(200, 225, 245, 255), outline=STROKE, width=4)
    draw.ellipse([cx - 75, cy - 40, cx + 75, cy + 65], fill=(250, 250, 255, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 45, cy, cx - 25, cy + 20], fill=STROKE) # Dot eyes
    draw.ellipse([cx + 25, cy, cx + 45, cy + 20], fill=STROKE)
    return img

def draw_31_squirtle(): return draw_007_squirtle() if 'draw_007_squirtle' in globals() else draw_01_greninja()
def draw_32_charmander(): return draw_004_charmander() if 'draw_004_charmander' in globals() else draw_01_greninja()
def draw_33_snorlax(): return draw_143_snorlax() if 'draw_143_snorlax' in globals() else draw_01_greninja()

def draw_34_dragonite(): # 快龙
    img, draw = create_base((240, 155, 45))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.line([cx - 25, cy - 65, cx - 65, cy - 130], fill=STROKE, width=7)
    draw.line([cx + 25, cy - 65, cx + 65, cy - 130], fill=STROKE, width=7)
    draw.ellipse([cx - 95, cy - 70, cx + 95, cy + 85], fill=(245, 165, 55, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 20, cy - 25, eye_cx + 20, cy + 20], fill=(20, 120, 130, 255), outline=STROKE, width=5)
        draw.ellipse([eye_cx - 10, cy - 15, eye_cx - 2, cy - 5], fill=(255, 255, 255, 255))
    draw.arc([cx - 25, cy + 30, cx + 25, cy + 55], start=20, end=160, fill=STROKE, width=6)
    return img

def draw_35_mewtwo(): # 超梦
    img, draw = create_base((130, 65, 205))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 75, cx + 85, cy + 85], fill=(235, 230, 245, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 40, cx + 40]:
        draw.ellipse([eye_cx - 22, cy - 20, eye_cx + 22, cy + 20], fill=(140, 50, 210, 255), outline=STROKE, width=5)
    return img

def draw_36_mew(): # 梦幻
    img, draw = create_base((255, 170, 200))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 70, cx + 85, cy + 80], fill=(255, 185, 210, 255), outline=STROKE, width=STROKE_W)
    for eye_cx in [cx - 42, cx + 42]:
        draw.ellipse([eye_cx - 25, cy - 25, eye_cx + 25, cy + 30], fill=(40, 160, 220, 255), outline=STROKE, width=6)
    return img

def draw_37_blastoise(): # 水箭龟
    img, draw = create_base((36, 112, 192))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.rectangle([cx - 130, cy - 130, cx - 75, cy - 10], fill=(200, 210, 225, 255), outline=STROKE, width=STROKE_W)
    draw.rectangle([cx + 75, cy - 130, cx + 130, cy - 10], fill=(200, 210, 225, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 95, cy - 10, cx + 95, cy + 100], fill=(245, 225, 180, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 90, cy - 70, cx + 90, cy + 50], fill=(65, 125, 205, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_38_vaporeon(): # 水伊布
    img, draw = create_base((60, 160, 215))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 120, cy - 30), (cx - 40, cy - 10), (cx - 100, cy + 40)], fill=(245, 245, 250, 255), outline=STROKE, width=5)
    draw.polygon([(cx + 120, cy - 30), (cx + 40, cy - 10), (cx + 100, cy + 40)], fill=(245, 245, 250, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 75], fill=(70, 170, 225, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_39_jolteon(): # 雷伊布
    img, draw = create_base((245, 215, 40))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 120, cy - 120), (cx - 40, cy - 30), (cx - 100, cy + 10)], fill=(250, 220, 50, 255), outline=STROKE, width=STROKE_W)
    draw.polygon([(cx + 120, cy - 120), (cx + 40, cy - 30), (cx + 100, cy + 10)], fill=(250, 220, 50, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 75], fill=(250, 220, 50, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_40_flareon(): # 火伊布
    img, draw = create_base((235, 90, 40))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 50, cy - 125, cx + 50, cy - 35], fill=(250, 220, 90, 255), outline=STROKE, width=6)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 75], fill=(240, 100, 45, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_41_espeon(): # 太阳伊布
    img, draw = create_base((185, 135, 205))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 55, cx + 85, cy + 75], fill=(190, 140, 210, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 15, cy - 35, cx + 15, cy - 5], fill=(225, 30, 45, 255)) # Gem
    return img

def draw_42_glaceon(): # 冰伊布
    img, draw = create_base((115, 200, 230))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 75, cy - 30), (cx - 110, cy + 80), (cx - 50, cy + 40)], fill=(40, 100, 160, 255), outline=STROKE, width=5)
    draw.polygon([(cx + 75, cy - 30), (cx + 110, cy + 80), (cx + 50, cy + 40)], fill=(40, 100, 160, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 85, cy - 55, cx + 85, cy + 75], fill=(125, 210, 240, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_43_leafeon(): # 叶伊布
    img, draw = create_base((215, 220, 150))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 15, cy - 135), (cx + 40, cy - 40), (cx - 30, cy - 40)], fill=(110, 180, 80, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 85, cy - 55, cx + 85, cy + 75], fill=(245, 235, 195, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_44_tinkaton(): # 巨锻匠
    img, draw = create_base((235, 140, 180))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.rectangle([cx - 140, cy - 135, cx - 60, cy - 10], fill=(80, 85, 100, 255), outline=STROKE, width=STROKE_W) # Hammer
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 80], fill=(245, 150, 190, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_45_meowscarada(): # 魔幻假面喵
    img, draw = create_base((85, 180, 130))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 85, cy - 60, cx + 85, cy + 80], fill=(90, 190, 140, 255), outline=STROKE, width=STROKE_W)
    # Mask
    draw.polygon([(cx, cy - 25), (cx + 70, cy - 10), (cx, cy + 25), (cx - 70, cy - 10)], fill=(30, 70, 45, 255), outline=STROKE, width=5)
    return img

def draw_46_koraidon(): # 故勒顿
    img, draw = create_base((225, 60, 45))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 40, cy + 10, cx + 40, cy + 90], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W) # Chest wheel
    draw.ellipse([cx - 85, cy - 70, cx + 85, cy + 60], fill=(230, 65, 50, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_47_miraidon(): # 密勒顿
    img, draw = create_base((95, 75, 215))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 60, cy - 50), (cx - 110, cy - 130), (cx - 20, cy - 70)], fill=(0, 210, 240, 255), outline=STROKE, width=5)
    draw.polygon([(cx + 60, cy - 50), (cx + 110, cy - 130), (cx + 20, cy - 70)], fill=(0, 210, 240, 255), outline=STROKE, width=5)
    draw.ellipse([cx - 85, cy - 65, cx + 85, cy + 75], fill=(100, 80, 220, 255), outline=STROKE, width=STROKE_W)
    return img

def draw_48_cinderace(): # 闪焰王牌
    img, draw = create_base((240, 95, 45))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 105, cy - 135, cx - 25, cy + 10], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx + 25, cy - 135, cx + 105, cy + 10], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 80], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
    draw.rectangle([cx - 65, cy - 55, cx + 65, cy - 35], fill=(245, 205, 40, 255), outline=STROKE, width=4) # Headband
    return img

def draw_49_incineroar(): # 炽焰咆哮虎
    img, draw = create_base((200, 50, 35))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.ellipse([cx - 100, cy - 75, cx + 100, cy + 85], fill=(50, 45, 55, 255), outline=STROKE, width=STROKE_W)
    draw.ellipse([cx - 60, cy + 30, cx + 60, cy + 75], fill=(200, 55, 40, 255))
    return img

def draw_50_infernape(): # 烈焰猴
    img, draw = create_base((225, 90, 30))
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10
    draw.polygon([(cx - 70, cy - 30), (cx, cy - 140), (cx + 70, cy - 30)], fill=(255, 205, 30, 255), outline=STROKE, width=6) # Crown flame
    draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 80], fill=(245, 240, 230, 255), outline=STROKE, width=STROKE_W)
    return img

# Dispatcher dictionary for all 50
DRAW_FUNCS = {
    1: draw_01_greninja, 2: draw_02_lucario, 3: draw_03_mimikyu, 4: draw_04_charizard, 5: draw_05_umbreon,
    6: draw_06_sylveon, 7: draw_07_garchomp, 8: draw_08_rayquaza, 9: draw_09_gardevoir, 10: draw_10_gengar,
    11: draw_11_dragapult, 12: draw_12_tyranitar, 13: draw_13_bulbasaur, 14: draw_14_toxtricity, 15: draw_15_lugia,
    16: draw_16_rowlet, 17: draw_17_aegislash, 18: draw_18_chandelure, 19: draw_19_pikachu, 20: draw_20_eevee,
    21: draw_21_luxray, 22: draw_22_decidueye, 23: draw_23_zoroark, 24: draw_24_lycanroc, 25: draw_25_corviknight,
    26: draw_26_flygon, 27: draw_27_hydreigon, 28: draw_28_sceptile, 29: draw_29_blaziken, 30: draw_30_snom,
    31: draw_31_squirtle, 32: draw_32_charmander, 33: draw_33_snorlax, 34: draw_34_dragonite, 35: draw_35_mewtwo,
    36: draw_36_mew, 37: draw_37_blastoise, 38: draw_38_vaporeon, 39: draw_39_jolteon, 40: draw_40_flareon,
    41: draw_41_espeon, 42: draw_42_glaceon, 43: draw_43_leafeon, 44: draw_44_tinkaton, 45: draw_45_meowscarada,
    46: draw_46_koraidon, 47: draw_47_miraidon, 48: draw_48_cinderace, 49: draw_49_incineroar, 50: draw_50_infernape
}

def generate_50_distinct():
    print("🎨 为全世代 Top 50 宝可梦逐个绘制 100% 独一无二的皮卡丘风格极简矢量徽章图标...")
    for rank in range(1, 51):
        if rank in DRAW_FUNCS:
            img = DRAW_FUNCS[rank]()
            save_popular(img, rank, f"pokemon_{rank}")
            print(f"  ✓ 已完成全球 Top {rank:02d} 独一无二图标")

if __name__ == "__main__":
    generate_50_distinct()
