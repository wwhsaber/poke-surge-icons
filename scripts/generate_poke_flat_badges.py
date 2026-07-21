#!/usr/bin/env python3
"""
generate_poke_flat_badges.py
高精细度 Top 50 极简圆徽章 → icons/poke/

规范：
- 648px 矢量绘制 → 降采样至 108×108 RGBA
- 纯色属性底盘 + 双细白线内环 + 深色线描
- 头部居中 80–85%，分层五官 / 高光 / 内耳 / 标志纹样
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from urllib.parse import quote

from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
POKE_DIR = WORKSPACE_DIR / "icons" / "poke"
CATALOG_DIR = WORKSPACE_DIR / "catalog"

RENDER = 648  # 6× final for crisp downsample
TARGET = 108
S = (28, 28, 32, 255)
SW = 8
W = (255, 255, 255, 255)
CREAM = (252, 246, 232, 255)
SOFT = (255, 255, 255, 70)

GITHUB_USER = "your-github-username"
REPO = "poke-surge-icons"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO}/{BRANCH}"
CDN = f"https://cdn.jsdelivr.net/gh/{GITHUB_USER}/{REPO}@{BRANCH}"

META = {
    1: ("greninja", "甲贺忍蛙", 658, (32, 92, 188)),
    2: ("lucario", "路卡利欧", 448, (42, 118, 202)),
    3: ("mimikyu", "谜拟丘", 778, (236, 222, 150)),
    4: ("charizard", "喷火龙", 6, (232, 98, 32)),
    5: ("umbreon", "月亮伊布", 197, (42, 44, 58)),
    6: ("sylveon", "仙子伊布", 700, (246, 158, 188)),
    7: ("garchomp", "烈咬陆鲨", 445, (42, 84, 158)),
    8: ("rayquaza", "烈空坐", 384, (32, 148, 92)),
    9: ("gardevoir", "沙奈朵", 282, (78, 178, 124)),
    10: ("gengar", "耿鬼", 94, (104, 48, 138)),
    11: ("dragapult", "多龙巴鲁托", 887, (38, 132, 122)),
    12: ("tyranitar", "班基拉斯", 248, (102, 142, 72)),
    13: ("bulbasaur", "妙蛙种子", 1, (52, 162, 138)),
    14: ("toxtricity", "颤弦蝾螈", 849, (122, 52, 162)),
    15: ("lugia", "洛奇亚", 249, (188, 202, 232)),
    16: ("rowlet", "木木枭", 722, (202, 158, 98)),
    17: ("aegislash", "坚盾剑怪", 681, (188, 158, 52)),
    18: ("chandelure", "水晶灯火灵", 609, (62, 58, 118)),
    19: ("pikachu", "皮卡丘", 25, (250, 208, 42)),
    20: ("eevee", "伊布", 133, (178, 118, 62)),
    21: ("luxray", "伦琴猫", 405, (42, 50, 70)),
    22: ("decidueye", "狙射树枭", 724, (72, 132, 92)),
    23: ("zoroark", "索罗亚克", 571, (56, 44, 54)),
    24: ("lycanroc", "鬃岩狼人", 745, (192, 122, 72)),
    25: ("corviknight", "钢铠鸦", 823, (44, 50, 68)),
    26: ("flygon", "沙漠蜻蜓", 330, (92, 176, 78)),
    27: ("hydreigon", "三首恶龙", 635, (50, 48, 62)),
    28: ("sceptile", "蜥蜴王", 254, (58, 168, 78)),
    29: ("blaziken", "火焰鸡", 257, (222, 68, 42)),
    30: ("snom", "雪吞虫", 872, (208, 226, 246)),
    31: ("squirtle", "杰尼龟", 7, (68, 168, 222)),
    32: ("charmander", "小火龙", 4, (242, 122, 38)),
    33: ("snorlax", "卡比兽", 143, (32, 98, 118)),
    34: ("dragonite", "快龙", 149, (238, 152, 42)),
    35: ("mewtwo", "超梦", 150, (128, 72, 198)),
    36: ("mew", "梦幻", 151, (255, 168, 202)),
    37: ("blastoise", "水箭龟", 9, (32, 108, 188)),
    38: ("vaporeon", "水伊布", 134, (52, 158, 212)),
    39: ("jolteon", "雷伊布", 135, (246, 212, 38)),
    40: ("flareon", "火伊布", 136, (232, 88, 38)),
    41: ("espeon", "太阳伊布", 196, (182, 132, 208)),
    42: ("glaceon", "冰伊布", 471, (102, 198, 232)),
    43: ("leafeon", "叶伊布", 470, (202, 212, 132)),
    44: ("tinkaton", "巨锻匠", 959, (236, 138, 178)),
    45: ("meowscarada", "魔幻假面喵", 908, (72, 172, 122)),
    46: ("koraidon", "故勒顿", 1007, (222, 58, 42)),
    47: ("miraidon", "密勒顿", 1008, (92, 72, 212)),
    48: ("cinderace", "闪焰王牌", 815, (236, 98, 48)),
    49: ("incineroar", "炽焰咆哮虎", 727, (188, 48, 38)),
    50: ("infernape", "烈焰猴", 392, (222, 92, 32)),
}


# ---------------------------------------------------------------------------
# Drawing primitives
# ---------------------------------------------------------------------------

def base(bg):
    """Create badge canvas. Character is drawn freely; finish() clips + redraws rings."""
    img = Image.new("RGBA", (RENDER, RENDER), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = RENDER / 2
    r = RENDER * 0.412
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*bg, 255))
    return img, d, cx, cy


def finish(img: Image.Image) -> Image.Image:
    """Clip to circular badge and paint outer stroke + double white rings on top."""
    cx = cy = RENDER / 2
    r = RENDER * 0.412
    # circular alpha mask
    mask = Image.new("L", (RENDER, RENDER), 0)
    ImageDraw.Draw(mask).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    clipped = Image.new("RGBA", (RENDER, RENDER), (0, 0, 0, 0))
    clipped.paste(img, (0, 0), mask)

    d = ImageDraw.Draw(clipped)
    # outer dark stroke
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=S, width=10)
    # double thin white rings (always on top, readable)
    r1 = r - 15
    r2 = r - 26
    d.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], outline=(255, 255, 255, 245), width=5)
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], outline=(255, 255, 255, 210), width=3)
    # soft top sheen inside rings
    d.arc(
        [cx - r + 22, cy - r + 16, cx + r - 22, cy - r + 100],
        start=200, end=340, fill=(255, 255, 255, 40), width=8,
    )
    return clipped


def oval(d, box, fill, outline=S, w=SW):
    if outline is None:
        d.ellipse(box, fill=fill)
    else:
        d.ellipse(box, fill=fill, outline=outline, width=w)


def poly(d, pts, fill, outline=S, w=6):
    if outline is None:
        d.polygon(pts, fill=fill)
    else:
        d.polygon(pts, fill=fill, outline=outline, width=w)


def line(d, a, b, fill=S, w=5):
    d.line([a, b], fill=fill, width=w)


def ring(d, cx, cy, r_out, r_in, fill, outline=S, w=4):
    oval(d, [cx - r_out, cy - r_out, cx + r_out, cy + r_out], fill, outline, w)
    oval(d, [cx - r_in, cy - r_in, cx + r_in, cy + r_in], (0, 0, 0, 0) if False else None)
    # punch hole by redrawing with bg-like? better: draw outer then inner with transparent — PIL can't punch.
    # Use donut via mask-less: caller passes inner fill of head color. Provide helper with inner_fill:
    pass


def donut(d, cx, cy, r_out, r_in, fill, inner_fill, outline=S, w=4):
    oval(d, [cx - r_out, cy - r_out, cx + r_out, cy + r_out], fill, outline, w)
    oval(d, [cx - r_in, cy - r_in, cx + r_in, cy + r_in], inner_fill, None, 0)


def eye_glossy(d, ex, ey, rx=22, ry=26, iris=(40, 40, 48, 255), sclera=W, pupil_r=9, hi=True):
    """Layered eye: sclera → iris → pupil → dual highlight."""
    oval(d, [ex - rx, ey - ry, ex + rx, ey + ry], sclera, S, 5)
    if iris:
        oval(d, [ex - rx * 0.72, ey - ry * 0.55, ex + rx * 0.72, ey + ry * 0.85], iris, None, 0)
    oval(d, [ex - pupil_r, ey - pupil_r * 0.3, ex + pupil_r, ey + pupil_r * 1.2], S, None, 0)
    if hi:
        d.ellipse([ex - 10, ey - ry + 6, ex - 2, ey - ry + 16], fill=W)
        d.ellipse([ex + 2, ey - 2, ex + 7, ey + 4], fill=(255, 255, 255, 180))


def eye_simple(d, ex, ey, r=20, fill=S, hi=True):
    oval(d, [ex - r, ey - r, ex + r, ey + r * 1.1], fill, S, 5)
    if hi:
        d.ellipse([ex - 9, ey - r + 4, ex - 1, ey - r + 14], fill=W)
        d.ellipse([ex + 2, ey + 2, ex + 7, ey + 8], fill=(255, 255, 255, 160))


def blush(d, cx, cy, side, color=(255, 150, 170, 200), rx=18, ry=12):
    ex = cx + side * 70
    oval(d, [ex - rx, cy - ry, ex + rx, cy + ry], color, None, 0)


def smile_arc(d, cx, cy, half=30, drop=14, w=6):
    d.arc([cx - half, cy, cx + half, cy + drop * 2], start=15, end=165, fill=S, width=w)


def highlight_dot(d, x, y, r=6):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 90))


def star4(d, cx, cy, r_out=28, r_in=12, fill=(250, 210, 40, 255)):
    pts = []
    for i in range(8):
        ang = math.radians(-90 + i * 45)
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    poly(d, pts, fill, S, 4)


# ---------------------------------------------------------------------------
# 01–10
# ---------------------------------------------------------------------------

def d01_greninja():
    img, d, cx, cy = base(META[1][3])
    cy += 10
    blue = (22, 68, 160, 255)
    blue2 = (40, 95, 185, 255)
    pink = (248, 108, 150, 255)
    pink2 = (255, 145, 175, 255)
    yel = (252, 214, 48, 255)
    # yellow horns with gradient tip shade
    for side in (-1, 1):
        poly(d, [
            (cx + side * 48, cy - 55),
            (cx + side * 138, cy - 165),
            (cx + side * 12, cy - 72),
        ], yel, S, 7)
        poly(d, [
            (cx + side * 100, cy - 130),
            (cx + side * 138, cy - 165),
            (cx + side * 95, cy - 145),
        ], (230, 180, 30, 255), None, 0)
    # head layers
    oval(d, [cx - 105, cy - 78, cx + 105, cy + 58], blue)
    oval(d, [cx - 70, cy - 70, cx + 70, cy + 30], blue2, None, 0)
    # brow ridges
    for side in (-1, 1):
        poly(d, [
            (cx + side * 55, cy - 55),
            (cx + side * 75, cy - 35),
            (cx + side * 40, cy - 30),
        ], (15, 50, 130, 255), None, 0)
    # tongue scarf wrap
    d.pieslice([cx - 125, cy - 5, cx + 125, cy + 110], 195, 345, fill=pink, outline=S, width=6)
    oval(d, [cx - 115, cy + 18, cx + 115, cy + 95], pink, S, 6)
    # scarf highlight
    oval(d, [cx - 80, cy + 25, cx + 40, cy + 55], pink2, None, 0)
    # hanging tip with crease
    poly(d, [(cx - 20, cy + 70), (cx, cy + 138), (cx + 20, cy + 70)], pink, S, 5)
    line(d, (cx, cy + 78), (cx, cy + 120), (220, 80, 125, 255), 3)
    # eyes — large white ninja eyes
    for side in (-1, 1):
        ex = cx + side * 48
        oval(d, [ex - 32, cy - 38, ex + 32, cy + 14], W, S, 5)
        oval(d, [ex - 12, cy - 18, ex + 12, cy + 4], S, None, 0)
        d.ellipse([ex - 8, cy - 28, ex - 2, cy - 20], fill=W)
    # water bubble cheek marks
    for side in (-1, 1):
        oval(d, [cx + side * 78 - 8, cy + 8, cx + side * 78 + 8, cy + 22], (15, 50, 130, 255), None, 0)
    return img


def d02_lucario():
    img, d, cx, cy = base(META[2][3])
    cy += 8
    blue = (48, 132, 218, 255)
    blue_d = (30, 100, 180, 255)
    # black spike ears (continuous mask silhouette)
    for side in (-1, 1):
        poly(d, [
            (cx + side * 28, cy - 35),
            (cx + side * 155, cy - 158),
            (cx + side * 95, cy + 15),
            (cx + side * 40, cy + 5),
        ], S, None, 0)
        # ear edge highlight
        line(d, (cx + side * 50, cy - 40), (cx + side * 130, cy - 130), (70, 70, 80, 255), 4)
    # head
    oval(d, [cx - 95, cy - 58, cx + 95, cy + 82], blue)
    # black eye mask band with soft edge
    d.ellipse([cx - 95, cy - 48, cx + 95, cy + 28], fill=S)
    # lower face blue restore
    d.ellipse([cx - 78, cy + 5, cx + 78, cy + 82], fill=blue)
    # cheek dark
    oval(d, [cx - 95, cy + 20, cx - 55, cy + 70], blue_d, None, 0)
    oval(d, [cx + 55, cy + 20, cx + 95, cy + 70], blue_d, None, 0)
    # cream muzzle with nose
    oval(d, [cx - 42, cy + 18, cx + 42, cy + 70], CREAM, S, 5)
    oval(d, [cx - 10, cy + 38, cx + 10, cy + 54], S, None, 0)
    # red glossy eyes on mask
    for side in (-1, 1):
        ex = cx + side * 40
        oval(d, [ex - 18, cy - 24, ex + 18, cy + 10], (232, 38, 52, 255), S, 4)
        d.ellipse([ex - 8, cy - 18, ex - 1, cy - 9], fill=W)
        d.ellipse([ex + 2, cy - 4, ex + 7, cy + 2], fill=(255, 180, 180, 200))
    # chest spike
    poly(d, [(cx - 14, cy + 62), (cx, cy + 100), (cx + 14, cy + 62)], blue, S, 4)
    poly(d, [(cx - 6, cy + 68), (cx, cy + 88), (cx + 6, cy + 68)], CREAM, None, 0)
    return img


def d03_mimikyu():
    img, d, cx, cy = base(META[3][3])
    cy += 12
    cloth = (232, 218, 145, 255)
    cloth_d = (210, 195, 120, 255)
    # floppy ears with black tips + stitch lines
    for side in (-1, 1):
        poly(d, [
            (cx + side * 55, cy - 42),
            (cx + side * 142, cy - 168),
            (cx + side * 22, cy - 58),
        ], cloth, S, 7)
        poly(d, [
            (cx + side * 142, cy - 168),
            (cx + side * 105, cy - 128),
            (cx + side * 90, cy - 158),
        ], S, None, 0)
        line(d, (cx + side * 70, cy - 70), (cx + side * 110, cy - 130), cloth_d, 3)
    # body cloth
    oval(d, [cx - 102, cy - 58, cx + 102, cy + 100], cloth)
    # cloth folds
    d.arc([cx - 60, cy - 20, cx + 10, cy + 40], 30, 150, fill=cloth_d, width=3)
    d.arc([cx - 10, cy + 10, cx + 70, cy + 60], 20, 140, fill=cloth_d, width=3)
    # stick eyes (uneven)
    oval(d, [cx - 52, cy - 18, cx - 22, cy + 14], S, None, 0)
    oval(d, [cx + 28, cy - 8, cx + 56, cy + 22], S, None, 0)
    # blush
    blush(d, cx, cy + 32, -1, (255, 155, 175, 220), 20, 14)
    blush(d, cx, cy + 32, 1, (255, 155, 175, 220), 20, 14)
    # crooked zigzag mouth
    d.line([(cx - 22, cy + 38), (cx - 6, cy + 52), (cx + 10, cy + 34), (cx + 28, cy + 50)], fill=S, width=5)
    # torn fringe
    for dx, h in ((-55, 22), (-25, 30), (10, 24), (42, 28)):
        poly(d, [
            (cx + dx, cy + 78),
            (cx + dx + 16, cy + 78),
            (cx + dx + 8, cy + 78 + h),
        ], cloth, S, 3)
    # dust speck
    d.ellipse([cx + 60, cy - 30, cx + 70, cy - 20], fill=cloth_d)
    return img


def d04_charizard():
    img, d, cx, cy = base(META[4][3])
    cy += 8
    orange = (242, 118, 38, 255)
    orange_d = (210, 90, 28, 255)
    teal = (28, 168, 172, 255)
    teal_d = (20, 140, 145, 255)
    # horns back-curved
    for side in (-1, 1):
        poly(d, [
            (cx + side * 32, cy - 58),
            (cx + side * 95, cy - 165),
            (cx + side * 8, cy - 72),
        ], orange, S, 7)
        poly(d, [
            (cx + side * 55, cy - 100),
            (cx + side * 95, cy - 165),
            (cx + side * 70, cy - 130),
        ], orange_d, None, 0)
    # teal outer ear-wings with rib
    for side in (-1, 1):
        poly(d, [
            (cx + side * 78, cy - 35),
            (cx + side * 158, cy - 62),
            (cx + side * 108, cy + 42),
        ], teal, S, 6)
        line(d, (cx + side * 90, cy - 20), (cx + side * 140, cy - 40), teal_d, 4)
    # head
    oval(d, [cx - 92, cy - 62, cx + 92, cy + 55], orange)
    # elongated snout
    oval(d, [cx - 58, cy + 5, cx + 58, cy + 105], orange, S, 6)
    oval(d, [cx - 45, cy + 28, cx + 45, cy + 100], CREAM, S, 5)
    # snout ridge shadow
    oval(d, [cx - 20, cy + 10, cx + 20, cy + 40], orange_d, None, 0)
    # blue eyes
    for side in (-1, 1):
        ex = cx + side * 40
        eye_glossy(d, ex, cy - 22, rx=22, ry=24, iris=(0, 160, 195, 255), sclera=(200, 245, 250, 255), pupil_r=7)
    # nostrils
    oval(d, [cx - 22, cy + 50, cx - 8, cy + 64], S, None, 0)
    oval(d, [cx + 8, cy + 50, cx + 22, cy + 64], S, None, 0)
    # fangs
    poly(d, [(cx - 32, cy + 78), (cx - 20, cy + 105), (cx - 10, cy + 78)], W, S, 3)
    poly(d, [(cx + 10, cy + 78), (cx + 20, cy + 105), (cx + 32, cy + 78)], W, S, 3)
    # brow
    line(d, (cx - 58, cy - 42), (cx - 22, cy - 38), S, 5)
    line(d, (cx + 58, cy - 42), (cx + 22, cy - 38), S, 5)
    return img


def d05_umbreon():
    img, d, cx, cy = base(META[5][3])
    cy += 10
    yel = (252, 214, 48, 255)
    # ears
    for side in (-1, 1):
        oval(d, [cx + side * 35 - 55, cy - 145, cx + side * 35 + 55, cy + 20], S)
        donut(d, cx + side * 78, cy - 70, 38, 22, yel, S, S, 3)
    # head
    oval(d, [cx - 98, cy - 58, cx + 98, cy + 88], S, (55, 55, 70, 255), 4)
    # forehead ring
    donut(d, cx, cy - 28, 26, 14, yel, S, S, 3)
    # red eyes with slit
    for side in (-1, 1):
        ex = cx + side * 45
        oval(d, [ex - 22, cy - 5, ex + 22, cy + 35], (232, 38, 52, 255), None, 0)
        d.ellipse([ex - 5, cy + 2, ex + 5, cy + 26], fill=S)
        d.ellipse([ex - 8, cy + 2, ex - 2, cy + 10], fill=(255, 180, 180, 180))
    # cheek yellow dots (body rings hint)
    for side in (-1, 1):
        oval(d, [cx + side * 70 - 8, cy + 40, cx + side * 70 + 8, cy + 56], yel, None, 0)
    # nose
    oval(d, [cx - 8, cy + 38, cx + 8, cy + 52], (60, 60, 70, 255), None, 0)
    return img


def d06_sylveon():
    img, d, cx, cy = base(META[6][3])
    cy += 8
    pink = (252, 168, 198, 255)
    pink_d = (235, 130, 170, 255)
    cyan = (90, 178, 232, 255)
    # long cream ears
    for side in (-1, 1):
        oval(d, [cx + side * 30 - 55, cy - 160, cx + side * 30 + 55, cy + 25], CREAM, S, 6)
        # tip colors pink / blue
        tip = pink_d if side < 0 else cyan
        oval(d, [cx + side * 55 - 40, cy - 155, cx + side * 55 + 40, cy - 75], tip, S, 4)
        # ear fluff lines
        line(d, (cx + side * 40, cy - 40), (cx + side * 55, cy - 100), (230, 220, 210, 255), 3)
    # head
    oval(d, [cx - 95, cy - 52, cx + 95, cy + 88], pink)
    # forehead cream tuft
    oval(d, [cx - 28, cy - 58, cx + 28, cy - 10], CREAM, S, 4)
    # ribbon bow
    poly(d, [(cx - 60, cy + 48), (cx - 12, cy + 58), (cx - 58, cy + 95)], pink_d, S, 4)
    poly(d, [(cx + 60, cy + 48), (cx + 12, cy + 58), (cx + 58, cy + 95)], cyan, S, 4)
    oval(d, [cx - 20, cy + 50, cx + 20, cy + 85], CREAM, S, 4)
    # cyan eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 5, rx=22, ry=28, iris=(30, 160, 220, 255), sclera=W, pupil_r=8)
    blush(d, cx, cy + 28, -1, (255, 160, 190, 160), 16, 10)
    blush(d, cx, cy + 28, 1, (255, 160, 190, 160), 16, 10)
    smile_arc(d, cx, cy + 42, 20, 10, 5)
    return img


def d07_garchomp():
    img, d, cx, cy = base(META[7][3])
    cy += 10
    blue = (42, 88, 162, 255)
    blue_d = (28, 65, 130, 255)
    # hammerhead fins with ridge
    d.rounded_rectangle([cx - 168, cy - 48, cx + 168, cy + 30], radius=28, fill=blue, outline=S, width=7)
    line(d, (cx - 150, cy - 10), (cx + 150, cy - 10), blue_d, 4)
    # head
    oval(d, [cx - 92, cy - 70, cx + 92, cy + 88], blue)
    # underjaw
    oval(d, [cx - 70, cy + 30, cx + 70, cy + 95], blue_d, S, 5)
    # yellow star nose
    star4(d, cx, cy + 8, 32, 13, (252, 214, 48, 255))
    # red eyes under ridge
    for side in (-1, 1):
        ex = cx + side * 58
        oval(d, [ex - 18, cy - 38, ex + 18, cy - 4], (232, 42, 52, 255), S, 3)
        d.ellipse([ex - 6, cy - 30, ex + 2, cy - 18], fill=W)
    # jaw spikes
    for dx in (-55, 0, 55):
        poly(d, [
            (cx + dx - 14, cy + 62),
            (cx + dx, cy + 98),
            (cx + dx + 14, cy + 62),
        ], blue, S, 3)
    # snout highlight
    highlight_dot(d, cx - 30, cy - 40, 8)
    return img


def d08_rayquaza():
    img, d, cx, cy = base(META[8][3])
    cy += 6
    green = (32, 152, 92, 255)
    green_d = (22, 120, 70, 255)
    yel = (252, 214, 48, 255)
    red = (232, 48, 58, 255)
    # red horn fins with inner ridge
    for side in (-1, 1):
        poly(d, [
            (cx + side * 48, cy - 58),
            (cx + side * 105, cy - 165),
            (cx + side * 8, cy - 78),
        ], red, S, 7)
        line(d, (cx + side * 40, cy - 80), (cx + side * 85, cy - 140), (180, 30, 40, 255), 4)
    # serpentine head
    oval(d, [cx - 102, cy - 72, cx + 102, cy + 92], green)
    # lower jaw darker
    oval(d, [cx - 60, cy + 35, cx + 60, cy + 95], green_d, S, 4)
    # forehead yellow ring
    donut(d, cx, cy - 35, 32, 16, yel, green, S, 4)
    # cheek yellow rings
    for side in (-1, 1):
        donut(d, cx + side * 62, cy + 15, 34, 16, yel, green, S, 4)
    # yellow eyes
    for side in (-1, 1):
        ex = cx + side * 34
        oval(d, [ex - 20, cy - 28, ex + 20, cy + 8], yel, S, 4)
        oval(d, [ex - 8, cy - 16, ex + 8, cy], S, None, 0)
        d.ellipse([ex - 7, cy - 24, ex - 1, cy - 16], fill=W)
    # snout tip plates
    poly(d, [(cx - 20, cy + 50), (cx, cy + 95), (cx + 20, cy + 50)], green_d, S, 4)
    return img


def d09_gardevoir():
    img, d, cx, cy = base(META[9][3])
    cy += 4
    hair = (68, 168, 112, 255)
    hair_d = (48, 140, 90, 255)
    # green hair dome with sheen
    oval(d, [cx - 102, cy - 118, cx + 102, cy + 30], hair)
    oval(d, [cx - 50, cy - 110, cx + 30, cy - 40], (110, 200, 150, 90), None, 0)
    # side hair spikes
    for side in (-1, 1):
        poly(d, [
            (cx + side * 92, cy - 35),
            (cx + side * 165, cy + 62),
            (cx + side * 52, cy + 40),
        ], hair, S, 6)
        poly(d, [
            (cx + side * 100, cy - 10),
            (cx + side * 145, cy + 45),
            (cx + side * 80, cy + 30),
        ], hair_d, None, 0)
    # white face
    oval(d, [cx - 74, cy - 32, cx + 74, cy + 90], W)
    # face shade under hairline
    d.arc([cx - 70, cy - 35, cx + 70, cy + 20], 200, 340, fill=(230, 230, 235, 255), width=8)
    # red chest fin (layered)
    poly(d, [(cx - 10, cy - 2), (cx + 12, cy - 2), (cx + 2, cy + 78)], (232, 48, 58, 255), S, 5)
    poly(d, [(cx - 30, cy + 18), (cx - 8, cy + 12), (cx - 4, cy + 60)], (232, 48, 58, 255), S, 4)
    poly(d, [(cx - 4, cy + 15), (cx + 4, cy + 15), (cx, cy + 55)], (255, 120, 130, 255), None, 0)
    # red eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 32, cy + 18, rx=17, ry=22, iris=(200, 50, 70, 255), sclera=W, pupil_r=6)
    smile_arc(d, cx, cy + 52, 16, 9, 4)
    return img


def d10_gengar():
    img, d, cx, cy = base(META[10][3])
    cy += 10
    pur = (112, 52, 148, 255)
    pur_d = (85, 35, 115, 255)
    pur_l = (145, 80, 180, 255)
    # top spikes varied heights
    heights = (62, 78, 90, 78, 62)
    xs = (-82, -42, 0, 42, 82)
    for dx, h in zip(xs, heights):
        poly(d, [
            (cx + dx - 20, cy - 72),
            (cx + dx, cy - 72 - h),
            (cx + dx + 20, cy - 72),
        ], pur, S, 5)
        poly(d, [
            (cx + dx - 6, cy - 80),
            (cx + dx, cy - 72 - h + 8),
            (cx + dx + 4, cy - 80),
        ], pur_l, None, 0)
    # head
    oval(d, [cx - 112, cy - 78, cx + 112, cy + 102], pur)
    # cheek puff
    oval(d, [cx - 100, cy + 20, cx - 40, cy + 80], pur_d, None, 0)
    oval(d, [cx + 40, cy + 20, cx + 100, cy + 80], pur_d, None, 0)
    # red triangle eyes
    for side in (-1, 1):
        poly(d, [
            (cx + side * 72, cy - 28),
            (cx + side * 18, cy - 4),
            (cx + side * 38, cy + 28),
        ], (236, 38, 52, 255), S, 4)
        # eye shine
        d.ellipse([cx + side * 48 - 4, cy - 8, cx + side * 48 + 4, cy + 2], fill=(255, 150, 150, 200))
    # wide grin
    d.pieslice([cx - 78, cy + 5, cx + 78, cy + 85], 0, 180, fill=W, outline=S, width=5)
    # teeth
    for tx in range(-55, 60, 16):
        d.line([(cx + tx, cy + 38), (cx + tx, cy + 78)], fill=S, width=4)
    # gum line
    d.arc([cx - 70, cy + 8, cx + 70, cy + 50], 10, 170, fill=(255, 180, 190, 255), width=4)
    return img


# ---------------------------------------------------------------------------
# 11–20
# ---------------------------------------------------------------------------

def d11_dragapult():
    img, d, cx, cy = base(META[11][3])
    cy += 12
    teal = (32, 122, 112, 255)
    teal_l = (55, 155, 140, 255)
    # stealth triangle
    poly(d, [(cx, cy - 135), (cx + 158, cy + 62), (cx - 158, cy + 62)], teal, S, 8)
    # panel lines
    line(d, (cx, cy - 100), (cx - 80, cy + 40), teal_l, 3)
    line(d, (cx, cy - 100), (cx + 80, cy + 40), teal_l, 3)
    # yellow missile eyes
    for side in (-1, 1):
        ex = cx + side * 38
        oval(d, [ex - 24, cy - 18, ex + 24, cy + 28], (252, 218, 40, 255), S, 5)
        oval(d, [ex - 10, cy - 2, ex + 10, cy + 16], S, None, 0)
        d.ellipse([ex - 8, cy - 10, ex - 2, cy - 2], fill=W)
    # nose tip highlight
    poly(d, [(cx - 16, cy - 100), (cx, cy - 55), (cx + 16, cy - 100)], teal_l, S, 3)
    # belly plate
    oval(d, [cx - 40, cy + 20, cx + 40, cy + 55], (20, 90, 85, 255), S, 3)
    return img


def d12_tyranitar():
    img, d, cx, cy = base(META[12][3])
    cy += 8
    gr = (118, 152, 72, 255)
    gr_d = (90, 120, 55, 255)
    # armor spikes
    for dx, h in ((-58, 70), (0, 85), (58, 70)):
        poly(d, [
            (cx + dx - 24, cy - 72),
            (cx + dx, cy - 72 - h),
            (cx + dx + 24, cy - 72),
        ], gr, S, 5)
        poly(d, [
            (cx + dx - 8, cy - 80),
            (cx + dx, cy - 72 - h + 10),
            (cx + dx + 6, cy - 80),
        ], (150, 180, 100, 255), None, 0)
    # head
    oval(d, [cx - 102, cy - 72, cx + 102, cy + 95], gr)
    # plate ridges
    line(d, (cx - 70, cy - 20), (cx + 70, cy - 20), gr_d, 4)
    # black face plate
    poly(d, [(cx - 48, cy - 42), (cx + 48, cy - 42), (cx, cy + 48)], S, None, 0)
    poly(d, [(cx - 28, cy - 30), (cx + 28, cy - 30), (cx, cy + 25)], (50, 50, 55, 255), None, 0)
    # yellow eyes
    for side in (-1, 1):
        ex = cx + side * 58
        oval(d, [ex - 20, cy - 12, ex + 20, cy + 24], (252, 218, 42, 255), S, 4)
        oval(d, [ex - 7, cy - 2, ex + 7, cy + 14], S, None, 0)
        d.ellipse([ex - 6, cy - 8, ex, cy], fill=W)
    # jaw teeth hint
    for dx in (-30, 0, 30):
        poly(d, [(cx + dx - 8, cy + 55), (cx + dx, cy + 72), (cx + dx + 8, cy + 55)], W, S, 2)
    return img


def d13_bulbasaur():
    img, d, cx, cy = base(META[13][3])
    cy += 12
    body = (82, 198, 168, 255)
    body_d = (55, 160, 135, 255)
    # bulb
    oval(d, [cx - 60, cy - 145, cx + 60, cy - 28], (72, 162, 92, 255), S, 6)
    # bulb spots + stem
    oval(d, [cx - 28, cy - 115, cx - 5, cy - 92], (48, 120, 70, 255), None, 0)
    oval(d, [cx + 8, cy - 100, cx + 32, cy - 76], (48, 120, 70, 255), None, 0)
    oval(d, [cx - 12, cy - 150, cx + 12, cy - 125], (90, 180, 100, 255), S, 3)
    # ears
    for side in (-1, 1):
        oval(d, [cx + side * 30 - 55, cy - 105, cx + side * 30 + 55, cy + 10], body, S, 6)
        oval(d, [cx + side * 45 - 32, cy - 90, cx + side * 45 + 32, cy - 15], (248, 145, 165, 255), None, 0)
    # head
    oval(d, [cx - 102, cy - 52, cx + 102, cy + 98], body)
    # spots
    oval(d, [cx - 40, cy - 25, cx - 5, cy + 5], body_d, None, 0)
    oval(d, [cx + 22, cy - 8, cx + 55, cy + 22], body_d, None, 0)
    # red eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 44, cy + 5, rx=26, ry=32, iris=(225, 42, 68, 255), sclera=W, pupil_r=8)
    smile_arc(d, cx, cy + 50, 24, 13, 6)
    return img


def d14_toxtricity():
    img, d, cx, cy = base(META[14][3])
    cy += 10
    pur = (128, 58, 168, 255)
    pur_d = (95, 40, 130, 255)
    yel = (252, 218, 42, 255)
    # mohawk with spikes
    poly(d, [(cx - 34, cy - 52), (cx - 18, cy - 168), (cx + 18, cy - 168), (cx + 34, cy - 52)], yel, S, 6)
    for dx in (-18, 0, 18):
        poly(d, [(cx + dx - 10, cy - 168), (cx + dx, cy - 195), (cx + dx + 10, cy - 168)], yel, S, 3)
    # side hair tufts
    poly(d, [(cx - 80, cy - 40), (cx - 120, cy - 90), (cx - 60, cy - 20)], pur_d, S, 4)
    poly(d, [(cx + 80, cy - 40), (cx + 120, cy - 90), (cx + 60, cy - 20)], pur_d, S, 4)
    # head
    oval(d, [cx - 95, cy - 52, cx + 95, cy + 92], pur)
    # electric cheek marks
    for side in (-1, 1):
        pts = [
            (cx + side * 72, cy + 5),
            (cx + side * 88, cy + 22),
            (cx + side * 72, cy + 38),
            (cx + side * 85, cy + 52),
        ]
        d.line(pts, fill=yel, width=6)
    # yellow eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 40, cy - 2, rx=22, ry=26, iris=(252, 220, 50, 255), sclera=W, pupil_r=7)
    # smirk
    d.arc([cx - 28, cy + 38, cx + 40, cy + 72], 20, 160, fill=S, width=5)
    return img


def d15_lugia():
    img, d, cx, cy = base(META[15][3])
    cy += 8
    # neck
    oval(d, [cx - 55, cy + 25, cx + 55, cy + 125], W, S, 6)
    # head
    oval(d, [cx - 98, cy - 82, cx + 98, cy + 78], W)
    # head sheen
    oval(d, [cx - 50, cy - 70, cx + 20, cy - 10], (240, 245, 255, 255), None, 0)
    # crest
    poly(d, [(cx - 16, cy - 80), (cx, cy - 145), (cx + 16, cy - 80)], W, S, 5)
    # blue eye patches (signature)
    for side in (-1, 1):
        poly(d, [
            (cx + side * 75, cy - 32),
            (cx + side * 12, cy - 8),
            (cx + side * 42, cy + 25),
        ], (38, 58, 145, 255), S, 4)
        d.ellipse([cx + side * 42 - 6, cy - 10, cx + side * 42 + 4, cy + 2], fill=(120, 150, 220, 255))
    # beak tip
    poly(d, [(cx - 12, cy + 35), (cx, cy + 58), (cx + 12, cy + 35)], (220, 225, 235, 255), S, 3)
    smile_arc(d, cx, cy + 35, 18, 10, 4)
    return img


def d16_rowlet():
    img, d, cx, cy = base(META[16][3])
    cy += 10
    br = (202, 158, 98, 255)
    br_d = (170, 125, 70, 255)
    # body
    oval(d, [cx - 108, cy - 85, cx + 108, cy + 102], br)
    # feather texture arcs
    d.arc([cx - 80, cy - 40, cx - 20, cy + 30], 40, 150, fill=br_d, width=3)
    d.arc([cx + 20, cy - 40, cx + 80, cy + 30], 30, 140, fill=br_d, width=3)
    # white face disk
    oval(d, [cx - 82, cy - 42, cx + 82, cy + 58], W, S, 5)
    # leaf bowtie
    poly(d, [(cx - 38, cy + 58), (cx, cy + 48), (cx, cy + 82)], (70, 162, 98, 255), S, 4)
    poly(d, [(cx + 38, cy + 58), (cx, cy + 48), (cx, cy + 82)], (70, 162, 98, 255), S, 4)
    oval(d, [cx - 10, cy + 58, cx + 10, cy + 78], (50, 130, 75, 255), S, 2)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 36, cy + 2, r=18, fill=S)
    # beak
    poly(d, [(cx - 12, cy + 28), (cx, cy + 48), (cx + 12, cy + 28)], (80, 145, 70, 255), S, 3)
    return img


def d17_aegislash():
    img, d, cx, cy = base(META[17][3])
    cy += 4
    gold = (205, 175, 58, 255)
    gold_l = (235, 210, 100, 255)
    gold_d = (160, 130, 40, 255)
    # shield
    oval(d, [cx - 108, cy - 108, cx + 108, cy + 108], gold)
    # ornate rings
    oval(d, [cx - 78, cy - 78, cx + 78, cy + 78], gold_l, S, 5)
    oval(d, [cx - 55, cy - 55, cx + 55, cy + 55], gold_d, S, 4)
    # purple eye gem with facets
    oval(d, [cx - 38, cy - 38, cx + 38, cy + 38], (145, 52, 170, 255), S, 5)
    oval(d, [cx - 18, cy - 22, cx + 10, cy + 8], (190, 110, 220, 255), None, 0)
    d.ellipse([cx - 8, cy - 12, cx + 4, cy], fill=W)
    # blade above
    poly(d, [(cx - 20, cy - 108), (cx, cy - 172), (cx + 20, cy - 108)], (205, 215, 230, 255), S, 5)
    line(d, (cx, cy - 160), (cx, cy - 115), (160, 170, 185, 255), 4)
    # hilt dots
    for a in range(0, 360, 45):
        rad = math.radians(a)
        px = cx + 92 * math.cos(rad)
        py = cy + 92 * math.sin(rad)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=gold_l)
    return img


def d18_chandelure():
    img, d, cx, cy = base(META[18][3])
    cy += 10
    body = S
    # candle arms with flames
    for side in (-1, 1):
        ax = cx + side * 105
        oval(d, [ax - 28, cy - 95, ax + 28, cy - 18], (42, 42, 58, 255), S, 5)
        # layered flame
        poly(d, [(ax - 20, cy - 95), (ax, cy - 155), (ax + 20, cy - 95)], (252, 155, 40, 255), S, 4)
        poly(d, [(ax - 10, cy - 105), (ax, cy - 140), (ax + 10, cy - 105)], (255, 230, 90, 255), None, 0)
        poly(d, [(ax - 5, cy - 110), (ax, cy - 128), (ax + 5, cy - 110)], W, None, 0)
    # body
    oval(d, [cx - 95, cy - 75, cx + 95, cy + 92], body, (200, 200, 220, 255), 6)
    # crown points
    for dx in (-40, 0, 40):
        poly(d, [(cx + dx - 12, cy - 70), (cx + dx, cy - 110), (cx + dx + 12, cy - 70)], (50, 50, 65, 255), S, 3)
    # yellow flame eyes
    for side in (-1, 1):
        ex = cx + side * 42
        oval(d, [ex - 24, cy - 22, ex + 24, cy + 28], (252, 218, 42, 255), S, 4)
        oval(d, [ex - 10, cy - 8, ex + 10, cy + 14], (230, 100, 30, 255), None, 0)
        d.ellipse([ex - 6, cy - 16, ex, cy - 8], fill=W)
    # mouth flame
    poly(d, [(cx - 16, cy + 42), (cx, cy + 78), (cx + 16, cy + 42)], (252, 155, 40, 255), S, 3)
    return img


def d19_pikachu():
    img, d, cx, cy = base(META[19][3])
    cy += 16
    yel = (252, 218, 52, 255)
    yel_d = (230, 185, 35, 255)
    # ears with black tips
    for side in (-1, 1):
        poly(d, [
            (cx + side * 105, cy - 38),
            (cx + side * 158, cy - 168),
            (cx + side * 55, cy - 75),
        ], yel, S, 7)
        poly(d, [
            (cx + side * 158, cy - 168),
            (cx + side * 122, cy - 132),
            (cx + side * 132, cy - 105),
        ], S, None, 0)
        line(d, (cx + side * 90, cy - 60), (cx + side * 130, cy - 120), yel_d, 3)
    # head
    oval(d, [cx - 102, cy - 62, cx + 102, cy + 92], yel)
    # head sheen
    oval(d, [cx - 50, cy - 50, cx + 20, cy + 10], (255, 240, 120, 100), None, 0)
    # red cheeks
    for side in (-1, 1):
        oval(d, [cx + side * 68 - 28, cy + 15, cx + side * 68 + 28, cy + 65], (236, 52, 42, 255), S, 4)
        d.ellipse([cx + side * 68 - 12, cy + 22, cx + side * 68, cy + 38], fill=(255, 120, 110, 180))
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 44, cy - 12, r=22, fill=S)
    # smile (w shape)
    d.arc([cx - 30, cy + 12, cx, cy + 40], 20, 160, fill=S, width=5)
    d.arc([cx, cy + 12, cx + 30, cy + 40], 20, 160, fill=S, width=5)
    return img


def d20_eevee():
    img, d, cx, cy = base(META[20][3])
    cy += 10
    br = (178, 112, 58, 255)
    br_d = (140, 80, 40, 255)
    dark = (98, 52, 22, 255)
    # ears with dark inner + rim fur
    for side in (-1, 1):
        oval(d, [cx + side * 35 - 60, cy - 148, cx + side * 35 + 60, cy + 20], br, S, 7)
        oval(d, [cx + side * 50 - 40, cy - 125, cx + side * 50 + 40, cy - 5], dark, None, 0)
        # ear tip fluff
        oval(d, [cx + side * 70 - 15, cy - 140, cx + side * 70 + 15, cy - 105], br_d, None, 0)
    # head
    oval(d, [cx - 85, cy - 52, cx + 85, cy + 75], br)
    # forehead lighter
    oval(d, [cx - 35, cy - 45, cx + 35, cy + 5], (200, 140, 85, 255), None, 0)
    # cream collar clouds (3)
    for dx in (-58, 0, 58):
        oval(d, [cx + dx - 40, cy + 28, cx + dx + 40, cy + 108], (252, 242, 210, 255), S, 5)
        oval(d, [cx + dx - 18, cy + 38, cx + dx + 10, cy + 65], (255, 252, 240, 180), None, 0)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 40, cy - 10, r=17, fill=dark)
    # nose
    oval(d, [cx - 11, cy + 12, cx + 11, cy + 30], S, None, 0)
    smile_arc(d, cx, cy + 28, 16, 9, 4)
    return img


# ---------------------------------------------------------------------------
# 21–30
# ---------------------------------------------------------------------------

def d21_luxray():
    img, d, cx, cy = base(META[21][3])
    cy += 8
    # black mane with spikes
    oval(d, [cx - 122, cy - 100, cx + 122, cy + 100], S)
    for side in (-1, 1):
        poly(d, [
            (cx + side * 90, cy - 85),
            (cx + side * 140, cy - 155),
            (cx + side * 55, cy - 95),
        ], (252, 218, 42, 255), S, 5)
    # blue face mask
    oval(d, [cx - 78, cy - 52, cx + 78, cy + 72], (48, 128, 205, 255), S, 5)
    # face ridge
    line(d, (cx, cy - 50), (cx, cy + 40), (30, 90, 160, 255), 4)
    # X-ray eyes
    for side in (-1, 1):
        ex = cx + side * 36
        oval(d, [ex - 22, cy - 15, ex + 22, cy + 25], (232, 42, 52, 255), S, 4)
        oval(d, [ex - 10, cy - 4, ex + 10, cy + 16], (252, 218, 42, 255), None, 0)
        d.ellipse([ex - 4, cy + 2, ex + 4, cy + 10], fill=S)
    # black nose
    oval(d, [cx - 12, cy + 30, cx + 12, cy + 50], S, None, 0)
    return img


def d22_decidueye():
    img, d, cx, cy = base(META[22][3])
    cy += 8
    gr = (82, 142, 98, 255)
    gr_d = (55, 110, 75, 255)
    # hood feathers
    oval(d, [cx - 108, cy - 95, cx + 108, cy + 95], gr)
    for side in (-1, 1):
        poly(d, [
            (cx + side * 70, cy - 80),
            (cx + side * 120, cy - 40),
            (cx + side * 80, cy + 20),
        ], gr_d, S, 4)
    # leaf hood peak
    poly(d, [(cx - 42, cy - 95), (cx, cy - 158), (cx + 42, cy - 95)], gr_d, S, 5)
    # white face mask
    oval(d, [cx - 76, cy - 42, cx + 76, cy + 55], W, S, 5)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 34, cy + 2, r=17, fill=(30, 72, 48, 255))
    # beak
    poly(d, [(cx - 14, cy + 28), (cx, cy + 55), (cx + 14, cy + 28)], (205, 165, 75, 255), S, 3)
    return img


def d23_zoroark():
    img, d, cx, cy = base(META[23][3])
    cy += 10
    # flowing red mane
    poly(d, [
        (cx - 85, cy - 15),
        (cx - 50, cy - 165),
        (cx + 15, cy - 85),
        (cx + 55, cy - 155),
        (cx + 95, cy - 25),
        (cx + 55, cy + 30),
        (cx - 40, cy + 25),
    ], (222, 42, 58, 255), S, 6)
    # mane highlight streaks
    line(d, (cx - 30, cy - 40), (cx - 20, cy - 120), (255, 100, 110, 180), 5)
    line(d, (cx + 40, cy - 30), (cx + 35, cy - 110), (255, 100, 110, 180), 5)
    # head
    oval(d, [cx - 85, cy - 42, cx + 85, cy + 92], (62, 50, 60, 255))
    # snout
    oval(d, [cx - 38, cy + 22, cx + 38, cy + 78], (80, 65, 75, 255), S, 4)
    # yellow sly eyes
    for side in (-1, 1):
        ex = cx + side * 40
        oval(d, [ex - 20, cy - 10, ex + 20, cy + 24], (252, 218, 42, 255), S, 4)
        oval(d, [ex - 6, cy - 2, ex + 10, cy + 14], S, None, 0)
        d.ellipse([ex - 6, cy - 6, ex, cy + 2], fill=W)
    # claw cheek marks
    for i in range(3):
        y = cy + 18 + i * 14
        line(d, (cx + 48, y), (cx + 78, y - 10), (222, 42, 58, 255), 4)
    return img


def d24_lycanroc():
    img, d, cx, cy = base(META[24][3])
    cy += 10
    sand = (198, 128, 72, 255)
    sand_d = (160, 100, 55, 255)
    # rocky ears
    for side in (-1, 1):
        oval(d, [cx + side * 30 - 55, cy - 138, cx + side * 30 + 55, cy + 22], sand, S, 6)
        poly(d, [
            (cx + side * 70, cy - 130),
            (cx + side * 55, cy - 175),
            (cx + side * 35, cy - 120),
        ], sand_d, S, 4)
    # cream face
    oval(d, [cx - 95, cy - 52, cx + 95, cy + 92], CREAM)
    # rock patches on cheeks
    oval(d, [cx - 90, cy + 20, cx - 50, cy + 60], sand, S, 3)
    oval(d, [cx + 50, cy + 20, cx + 90, cy + 60], sand, S, 3)
    # cyan eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 5, rx=22, ry=24, iris=(28, 165, 220, 255), sclera=W, pupil_r=7)
    # nose
    oval(d, [cx - 14, cy + 28, cx + 14, cy + 52], S, None, 0)
    smile_arc(d, cx, cy + 48, 18, 10, 4)
    return img


def d25_corviknight():
    img, d, cx, cy = base(META[25][3])
    cy += 8
    steel = (180, 190, 210, 255)
    # armored head
    oval(d, [cx - 108, cy - 90, cx + 108, cy + 100], S, steel, 8)
    # helm plates
    d.arc([cx - 90, cy - 80, cx + 90, cy + 20], 200, 340, fill=steel, width=6)
    # crest ridge
    poly(d, [(cx - 32, cy - 90), (cx, cy - 155), (cx + 32, cy - 90)], (72, 78, 95, 255), S, 5)
    # silver beak
    poly(d, [(cx - 40, cy + 28), (cx, cy + 95), (cx + 40, cy + 28)], steel, S, 5)
    line(d, (cx, cy + 40), (cx, cy + 85), (140, 150, 170, 255), 4)
    # red eyes with glow
    for side in (-1, 1):
        ex = cx + side * 44
        oval(d, [ex - 22, cy - 22, ex + 22, cy + 18], (232, 42, 52, 255), S, 4)
        d.ellipse([ex - 8, cy - 14, ex + 4, cy], fill=(255, 160, 160, 220))
    return img


def d26_flygon():
    img, d, cx, cy = base(META[26][3])
    cy += 10
    gr = (98, 182, 82, 255)
    gr_d = (70, 150, 60, 255)
    # head
    oval(d, [cx - 95, cy - 62, cx + 95, cy + 85], gr)
    # snout
    oval(d, [cx - 50, cy + 20, cx + 50, cy + 85], gr_d, S, 4)
    # huge red goggles
    for side in (-1, 1):
        ex = cx + side * 48
        oval(d, [ex - 42, cy - 32, ex + 42, cy + 48], (232, 48, 58, 255), S, 6)
        oval(d, [ex - 28, cy - 18, ex + 28, cy + 32], (180, 30, 40, 255), None, 0)
        d.ellipse([ex - 20, cy - 12, ex - 2, cy + 6], fill=(255, 150, 150, 200))
    # bridge
    d.rectangle([cx - 12, cy - 2, cx + 12, cy + 22], fill=(232, 48, 58, 255), outline=S, width=3)
    # antennae with bulbs
    for side in (-1, 1):
        line(d, (cx + side * 30, cy - 55), (cx + side * 68, cy - 130), S, 6)
        oval(d, [cx + side * 68 - 14, cy - 145, cx + side * 68 + 14, cy - 117], gr, S, 3)
    return img


def d27_hydreigon():
    img, d, cx, cy = base(META[27][3])
    cy += 12
    dark = (52, 50, 65, 255)
    pink = (232, 58, 125, 255)
    # side heads
    for side in (-1, 1):
        sx = cx + side * 100
        oval(d, [sx - 45, cy - 105, sx + 45, cy - 2], pink, S, 5)
        # side eye
        oval(d, [sx - 12, cy - 65, sx + 12, cy - 38], S, None, 0)
        d.ellipse([sx - 6, cy - 60, sx, cy - 52], fill=W)
        # side fang
        poly(d, [(sx - 8, cy - 25), (sx, cy - 5), (sx + 8, cy - 25)], W, S, 2)
    # main head
    oval(d, [cx - 95, cy - 58, cx + 95, cy + 95], dark)
    # blue eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 5, rx=20, ry=22, iris=(100, 180, 220, 255), sclera=W, pupil_r=7)
    # fanged mouth
    d.pieslice([cx - 48, cy + 28, cx + 48, cy + 85], 0, 180, fill=W, outline=S, width=4)
    for tx in (-20, 0, 20):
        poly(d, [(cx + tx - 6, cy + 48), (cx + tx, cy + 70), (cx + tx + 6, cy + 48)], W, S, 2)
    return img


def d28_sceptile():
    img, d, cx, cy = base(META[28][3])
    cy += 8
    gr = (72, 178, 88, 255)
    gr_d = (50, 145, 65, 255)
    # leaf crest
    for i, dx in enumerate((-42, 0, 42)):
        h = 85 if i == 1 else 70
        poly(d, [
            (cx + dx - 22, cy - 62),
            (cx + dx, cy - 62 - h),
            (cx + dx + 22, cy - 62),
        ], gr, S, 5)
        line(d, (cx + dx, cy - 70), (cx + dx, cy - 62 - h + 10), gr_d, 3)
    # head
    oval(d, [cx - 95, cy - 62, cx + 95, cy + 90], gr)
    # yellow eyes with red rim
    for side in (-1, 1):
        ex = cx + side * 42
        oval(d, [ex - 26, cy - 25, ex + 26, cy + 28], (222, 52, 62, 255), S, 4)
        oval(d, [ex - 18, cy - 16, ex + 18, cy + 18], (252, 220, 50, 255), None, 0)
        oval(d, [ex - 7, cy - 5, ex + 7, cy + 10], S, None, 0)
        d.ellipse([ex - 6, cy - 12, ex, cy - 4], fill=W)
    # snout
    oval(d, [cx - 32, cy + 28, cx + 32, cy + 78], gr_d, S, 4)
    return img


def d29_blaziken():
    """火焰鸡：红头 + 高白羽冠 + 额黄 V 火纹 + 尖喙感"""
    img, d, cx, cy = base(META[29][3])
    cy += 8
    red = (228, 78, 52, 255)
    red_d = (190, 50, 35, 255)
    # tall white crest (3 feathers, wider base)
    for dx, tip_y, spread in ((-70, -150, 22), (0, -175, 26), (70, -150, 22)):
        poly(d, [
            (cx + dx * 0.25 - spread, cy - 35),
            (cx + dx, tip_y),
            (cx + dx * 0.25 + spread, cy - 35),
        ], W, S, 6)
        line(d, (cx + dx * 0.2, cy - 45), (cx + dx * 0.75, tip_y + 25), (230, 230, 235, 255), 3)
    # head
    oval(d, [cx - 92, cy - 48, cx + 92, cy + 90], red)
    # cheek darker
    oval(d, [cx - 90, cy + 15, cx - 40, cy + 70], red_d, None, 0)
    oval(d, [cx + 40, cy + 15, cx + 90, cy + 70], red_d, None, 0)
    # yellow V blaze on forehead
    poly(d, [
        (cx - 50, cy - 40),
        (cx, cy + 28),
        (cx + 50, cy - 40),
        (cx, cy - 5),
    ], (252, 218, 42, 255), S, 5)
    # eyes below V
    for side in (-1, 1):
        eye_glossy(d, cx + side * 40, cy + 22, rx=18, ry=18, iris=S, sclera=W, pupil_r=6)
    # small beak
    poly(d, [(cx - 14, cy + 48), (cx, cy + 72), (cx + 14, cy + 48)], (250, 200, 80, 255), S, 3)
    return img


def d30_snom():
    img, d, cx, cy = base(META[30][3])
    cy += 12
    snow = (250, 252, 255, 255)
    ice = (198, 222, 248, 255)
    # surrounding puffs
    for a in range(0, 360, 36):
        rad = math.radians(a)
        px = cx + 92 * math.cos(rad)
        py = cy + 58 * math.sin(rad)
        oval(d, [px - 32, py - 32, px + 32, py + 32], ice, S, 4)
        d.ellipse([px - 12, py - 16, px, py - 2], fill=(255, 255, 255, 160))
    # main body
    oval(d, [cx - 85, cy - 48, cx + 85, cy + 75], snow)
    # soft shadow under
    oval(d, [cx - 50, cy + 30, cx + 50, cy + 70], (230, 240, 250, 255), None, 0)
    # black eyes
    for side in (-1, 1):
        oval(d, [cx + side * 32 - 14, cy - 5, cx + side * 32 + 14, cy + 22], S, None, 0)
        d.ellipse([cx + side * 32 - 8, cy, cx + side * 32 - 2, cy + 8], fill=W)
    smile_arc(d, cx, cy + 28, 18, 11, 4)
    return img


# ---------------------------------------------------------------------------
# 31–40
# ---------------------------------------------------------------------------

def d31_squirtle():
    img, d, cx, cy = base(META[31][3])
    cy += 12
    blue = (98, 198, 242, 255)
    # shell rim
    oval(d, [cx - 112, cy + 22, cx + 112, cy + 125], (242, 228, 175, 255), S, 6)
    # shell pattern
    d.arc([cx - 90, cy + 40, cx + 90, cy + 110], 20, 160, fill=(210, 190, 140, 255), width=4)
    # head
    oval(d, [cx - 100, cy - 78, cx + 100, cy + 90], blue)
    # cheeks
    blush(d, cx, cy + 25, -1, (232, 95, 115, 220), 22, 16)
    blush(d, cx, cy + 25, 1, (232, 95, 115, 220), 22, 16)
    # eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 10, rx=28, ry=34, iris=(180, 52, 95, 255), sclera=W, pupil_r=9)
    smile_arc(d, cx, cy + 45, 24, 13, 6)
    return img


def d32_charmander():
    img, d, cx, cy = base(META[32][3])
    cy += 12
    org = (252, 142, 42, 255)
    # flame tail
    poly(d, [(cx + 72, cy + 15), (cx + 145, cy - 100), (cx + 108, cy + 48)], (255, 205, 45, 255), S, 6)
    poly(d, [(cx + 90, cy + 8), (cx + 132, cy - 60), (cx + 112, cy + 25)], (255, 105, 40, 255), None, 0)
    poly(d, [(cx + 100, cy + 0), (cx + 122, cy - 35), (cx + 112, cy + 10)], W, None, 0)
    # head
    oval(d, [cx - 100, cy - 75, cx + 100, cy + 95], org)
    # cream belly
    oval(d, [cx - 52, cy + 18, cx + 52, cy + 95], CREAM, S, 5)
    # blue eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 15, rx=26, ry=32, iris=(15, 120, 195, 255), sclera=(200, 240, 255, 255), pupil_r=8)
    # red mouth
    d.chord([cx - 32, cy + 22, cx + 32, cy + 62], 0, 180, fill=(212, 52, 58, 255), outline=S, width=4)
    return img


def d33_snorlax():
    img, d, cx, cy = base(META[33][3])
    cy += 10
    teal = (36, 108, 122, 255)
    teal_d = (25, 85, 100, 255)
    oval(d, [cx - 122, cy - 90, cx + 122, cy + 112], teal)
    # body shade
    oval(d, [cx - 80, cy + 20, cx + 80, cy + 100], teal_d, None, 0)
    # cream face mask
    oval(d, [cx - 92, cy - 42, cx + 92, cy + 102], (248, 238, 210, 255))
    # mask highlight
    oval(d, [cx - 40, cy - 20, cx + 20, cy + 40], (255, 250, 235, 180), None, 0)
    # closed happy eyes ^_^
    d.arc([cx - 70, cy - 5, cx - 22, cy + 35], 200, 340, fill=S, width=9)
    d.arc([cx + 22, cy - 5, cx + 70, cy + 35], 200, 340, fill=S, width=9)
    # tiny mouth
    oval(d, [cx - 10, cy + 42, cx + 10, cy + 58], S, None, 0)
    return img


def d34_dragonite():
    img, d, cx, cy = base(META[34][3])
    cy += 10
    org = (248, 165, 55, 255)
    org_d = (220, 135, 40, 255)
    # antennae
    for side in (-1, 1):
        line(d, (cx + side * 32, cy - 65), (cx + side * 78, cy - 155), S, 9)
        oval(d, [cx + side * 78 - 16, cy - 172, cx + side * 78 + 16, cy - 140], org, S, 4)
        d.ellipse([cx + side * 78 - 6, cy - 165, cx + side * 78 + 4, cy - 152], fill=(255, 200, 100, 200))
    # head
    oval(d, [cx - 100, cy - 72, cx + 100, cy + 95], org)
    # cheek
    oval(d, [cx - 95, cy + 10, cx - 45, cy + 60], org_d, None, 0)
    oval(d, [cx + 45, cy + 10, cx + 95, cy + 60], org_d, None, 0)
    # cream chin
    oval(d, [cx - 48, cy + 28, cx + 48, cy + 95], CREAM, S, 5)
    # turquoise eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 15, rx=24, ry=28, iris=(15, 128, 138, 255), sclera=W, pupil_r=8)
    smile_arc(d, cx, cy + 40, 26, 14, 6)
    return img


def d35_mewtwo():
    img, d, cx, cy = base(META[35][3])
    cy += 4
    face = (232, 224, 242, 255)
    face_d = (200, 190, 220, 255)
    # head crest tube
    oval(d, [cx - 28, cy - 155, cx + 28, cy - 42], face, S, 6)
    oval(d, [cx - 20, cy - 172, cx + 20, cy - 135], (182, 145, 215, 255), S, 4)
    d.ellipse([cx - 8, cy - 165, cx + 4, cy - 150], fill=(220, 190, 240, 200))
    # head
    oval(d, [cx - 95, cy - 68, cx + 95, cy + 95], face)
    # brow shade
    oval(d, [cx - 70, cy - 55, cx + 70, cy - 5], face_d, None, 0)
    # purple eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 5, rx=26, ry=26, iris=(140, 55, 200, 255), sclera=W, pupil_r=8)
    # stern mouth
    line(d, (cx - 22, cy + 42), (cx + 22, cy + 42), S, 5)
    return img


def d36_mew():
    img, d, cx, cy = base(META[36][3])
    cy += 10
    pink = (255, 182, 212, 255)
    pink_d = (245, 150, 190, 255)
    # head
    oval(d, [cx - 95, cy - 78, cx + 95, cy + 90], pink)
    # pointed ears
    for side in (-1, 1):
        poly(d, [
            (cx + side * 72, cy - 62),
            (cx + side * 110, cy - 145),
            (cx + side * 35, cy - 78),
        ], pink, S, 5)
        poly(d, [
            (cx + side * 75, cy - 85),
            (cx + side * 100, cy - 130),
            (cx + side * 55, cy - 90),
        ], pink_d, None, 0)
    # huge blue eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 5, rx=30, ry=36, iris=(40, 160, 220, 255), sclera=W, pupil_r=9)
    blush(d, cx, cy + 30, -1, (255, 150, 180, 160), 16, 10)
    blush(d, cx, cy + 30, 1, (255, 150, 180, 160), 16, 10)
    smile_arc(d, cx, cy + 48, 14, 8, 4)
    return img


def d37_blastoise():
    img, d, cx, cy = base(META[37][3])
    cy += 12
    blue = (58, 122, 202, 255)
    gray = (198, 208, 222, 255)
    gray_d = (160, 170, 185, 255)
    # cannons
    for side in (-1, 1):
        bx = cx + side * 108
        d.rounded_rectangle(
            [bx - 42, cy - 145, bx + 42, cy - 2],
            radius=14, fill=gray, outline=S, width=6,
        )
        # barrel rings
        d.arc([bx - 38, cy - 100, bx + 38, cy - 60], 0, 360, fill=gray_d, width=3)
        # hole
        oval(d, [bx - 24, cy - 138, bx + 24, cy - 92], S, None, 0)
        d.ellipse([bx - 12, cy - 128, bx + 4, cy - 110], fill=(60, 60, 70, 255))
    # cream jaw
    oval(d, [cx - 105, cy + 8, cx + 105, cy + 108], CREAM, S, 6)
    # head
    oval(d, [cx - 95, cy - 72, cx + 95, cy + 55], blue)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 42, cy - 20, r=20, fill=S)
    # brow ridge
    line(d, (cx - 70, cy - 40), (cx - 25, cy - 35), S, 5)
    line(d, (cx + 70, cy - 40), (cx + 25, cy - 35), S, 5)
    return img


def d38_vaporeon():
    img, d, cx, cy = base(META[38][3])
    cy += 8
    blue = (68, 168, 222, 255)
    blue_d = (40, 120, 180, 255)
    # white collar fins
    for side in (-1, 1):
        poly(d, [
            (cx + side * 140, cy - 22),
            (cx + side * 42, cy - 5),
            (cx + side * 115, cy + 55),
        ], W, S, 5)
        line(d, (cx + side * 90, cy + 5), (cx + side * 120, cy + 25), (230, 235, 245, 255), 3)
    # head fin
    poly(d, [(cx - 22, cy - 62), (cx, cy - 155), (cx + 22, cy - 62)], blue, S, 5)
    line(d, (cx, cy - 70), (cx, cy - 140), blue_d, 3)
    # head
    oval(d, [cx - 92, cy - 52, cx + 92, cy + 88], blue)
    # dark eye patches
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 5, rx=24, ry=28, iris=(30, 90, 150, 255), sclera=(160, 220, 245, 255), pupil_r=7)
    return img


def d39_jolteon():
    img, d, cx, cy = base(META[39][3])
    cy += 8
    yel = (252, 222, 52, 255)
    # spiky mane points
    spikes = [(-150, -95), (-110, -160), (-45, -140), (0, -170), (45, -140), (110, -160), (150, -95), (-130, -20), (130, -20)]
    for dx, dy in spikes:
        base_x = cx + dx * 0.3
        poly(d, [
            (base_x - 16, cy - 15),
            (cx + dx, cy + dy),
            (base_x + 16, cy - 15),
        ], yel, S, 5)
    # head
    oval(d, [cx - 90, cy - 52, cx + 90, cy + 85], yel)
    # white neck fluff
    for dx in (-48, 0, 48):
        oval(d, [cx + dx - 32, cy + 42, cx + dx + 32, cy + 102], W, S, 4)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 40, cy - 8, r=18, fill=S)
    return img


def d40_flareon():
    img, d, cx, cy = base(META[40][3])
    cy += 8
    org = (242, 102, 48, 255)
    yel = (252, 222, 95, 255)
    # fluffy yellow mane
    oval(d, [cx - 75, cy - 158, cx + 75, cy - 22], yel, S, 6)
    for dx in (-45, 0, 45):
        oval(d, [cx + dx - 32, cy - 150, cx + dx + 32, cy - 70], yel, S, 4)
        d.ellipse([cx + dx - 12, cy - 140, cx + dx + 5, cy - 115], fill=(255, 245, 180, 160))
    # ears
    for side in (-1, 1):
        oval(d, [cx + side * 40 - 50, cy - 110, cx + side * 40 + 50, cy + 10], org, S, 6)
    # head
    oval(d, [cx - 92, cy - 52, cx + 92, cy + 88], org)
    # snout
    oval(d, [cx - 30, cy + 22, cx + 30, cy + 68], (220, 85, 38, 255), S, 4)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 40, cy - 8, r=18, fill=S)
    return img


# ---------------------------------------------------------------------------
# 41–50
# ---------------------------------------------------------------------------

def d41_espeon():
    img, d, cx, cy = base(META[41][3])
    cy += 4
    lil = (192, 148, 212, 255)
    lil_d = (160, 115, 185, 255)
    # forked ears
    for side in (-1, 1):
        poly(d, [
            (cx + side * 42, cy - 42),
            (cx + side * 138, cy - 152),
            (cx + side * 72, cy - 28),
        ], lil, S, 6)
        # fork
        poly(d, [
            (cx + side * 115, cy - 125),
            (cx + side * 158, cy - 168),
            (cx + side * 100, cy - 140),
        ], lil, S, 4)
        poly(d, [
            (cx + side * 105, cy - 115),
            (cx + side * 162, cy - 105),
            (cx + side * 100, cy - 88),
        ], lil, S, 4)
        line(d, (cx + side * 70, cy - 60), (cx + side * 120, cy - 130), lil_d, 3)
    # head
    oval(d, [cx - 92, cy - 52, cx + 92, cy + 88], lil)
    # red gem with shine
    oval(d, [cx - 18, cy - 42, cx + 18, cy - 2], (232, 42, 58, 255), S, 4)
    d.ellipse([cx - 8, cy - 36, cx + 2, cy - 22], fill=(255, 140, 150, 220))
    # eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 2, rx=20, ry=24, iris=(90, 45, 140, 255), sclera=W, pupil_r=7)
    return img


def d42_glaceon():
    img, d, cx, cy = base(META[42][3])
    cy += 8
    ice = (122, 212, 242, 255)
    dark = (42, 102, 162, 255)
    # crystal ear fins
    for side in (-1, 1):
        poly(d, [
            (cx + side * 62, cy - 42),
            (cx + side * 140, cy - 18),
            (cx + side * 75, cy + 48),
        ], dark, S, 5)
        poly(d, [
            (cx + side * 52, cy - 58),
            (cx + side * 98, cy - 142),
            (cx + side * 18, cy - 72),
        ], ice, S, 5)
        # crystal facet lines
        line(d, (cx + side * 55, cy - 70), (cx + side * 85, cy - 120), (80, 170, 210, 255), 3)
    # head
    oval(d, [cx - 92, cy - 52, cx + 92, cy + 88], ice)
    # forehead crystal
    poly(d, [(cx - 16, cy - 52), (cx, cy - 92), (cx + 16, cy - 52)], dark, S, 4)
    d.ellipse([cx - 4, cy - 78, cx + 6, cy - 65], fill=(150, 210, 240, 200))
    # eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 40, cy - 2, rx=20, ry=24, iris=(30, 90, 150, 255), sclera=W, pupil_r=7)
    return img


def d43_leafeon():
    img, d, cx, cy = base(META[43][3])
    cy += 8
    cream = (248, 238, 198, 255)
    leaf = (102, 178, 78, 255)
    leaf_d = (70, 140, 55, 255)
    # leaf ears
    for side in (-1, 1):
        poly(d, [
            (cx + side * 50, cy - 42),
            (cx + side * 128, cy - 132),
            (cx + side * 18, cy - 58),
        ], leaf, S, 6)
        line(d, (cx + side * 45, cy - 55), (cx + side * 100, cy - 110), leaf_d, 3)
    # head sprout leaf
    poly(d, [(cx - 22, cy - 72), (cx + 55, cy - 158), (cx + 12, cy - 55)], leaf, S, 5)
    line(d, (cx + 5, cy - 72), (cx + 38, cy - 130), leaf_d, 4)
    # head
    oval(d, [cx - 92, cy - 52, cx + 92, cy + 88], cream)
    # brown eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 40, cy - 2, rx=18, ry=22, iris=(72, 102, 48, 255), sclera=W, pupil_r=6)
    # nose
    oval(d, [cx - 10, cy + 22, cx + 10, cy + 40], (122, 92, 52, 255), None, 0)
    smile_arc(d, cx, cy + 40, 16, 9, 4)
    return img


def d44_tinkaton():
    img, d, cx, cy = base(META[44][3])
    cy += 12
    pink = (248, 152, 192, 255)
    pink_d = (230, 120, 165, 255)
    # huge hammer
    d.rounded_rectangle([cx - 175, cy - 155, cx - 48, cy - 38], radius=12, fill=(78, 82, 98, 255), outline=S, width=6)
    # hammer face detail
    d.rounded_rectangle([cx - 165, cy - 145, cx - 58, cy - 48], radius=8, fill=(100, 105, 120, 255), outline=None, width=0)
    d.rectangle([cx - 122, cy - 38, cx - 95, cy + 35], fill=(125, 105, 85, 255), outline=S, width=4)
    # head
    oval(d, [cx - 82, cy - 52, cx + 95, cy + 92], pink)
    # hair tuft
    poly(d, [(cx + 22, cy - 52), (cx + 78, cy - 132), (cx + 58, cy - 40)], pink_d, S, 5)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 28 + 8, cy - 5, r=17, fill=S)
    smile_arc(d, cx + 8, cy + 38, 20, 11, 4)
    blush(d, cx + 5, cy + 28, -1, (255, 150, 180, 160), 14, 10)
    blush(d, cx + 5, cy + 28, 1, (255, 150, 180, 160), 14, 10)
    return img


def d45_meowscarada():
    img, d, cx, cy = base(META[45][3])
    cy += 8
    gr = (88, 188, 138, 255)
    gr_d = (55, 150, 105, 255)
    # ears
    for side in (-1, 1):
        poly(d, [
            (cx + side * 52, cy - 52),
            (cx + side * 108, cy - 158),
            (cx + side * 12, cy - 62),
        ], gr, S, 6)
        poly(d, [
            (cx + side * 58, cy - 75),
            (cx + side * 92, cy - 130),
            (cx + side * 35, cy - 72),
        ], (255, 162, 182, 255), None, 0)
    # head
    oval(d, [cx - 92, cy - 52, cx + 92, cy + 92], gr)
    # green under shade
    oval(d, [cx - 70, cy + 20, cx + 70, cy + 85], gr_d, None, 0)
    # dark masquerade mask (ornate)
    poly(d, [
        (cx - 85, cy - 15),
        (cx - 22, cy - 32),
        (cx, cy + 8),
        (cx + 22, cy - 32),
        (cx + 85, cy - 15),
        (cx + 75, cy + 28),
        (cx, cy + 45),
        (cx - 75, cy + 28),
    ], (25, 68, 42, 255), S, 5)
    # mask highlight edge
    line(d, (cx - 70, cy - 5), (cx - 20, cy - 18), (50, 100, 70, 255), 3)
    # yellow eyes through mask
    for side in (-1, 1):
        ex = cx + side * 36
        oval(d, [ex - 16, cy - 5, ex + 16, cy + 26], (252, 222, 85, 255), None, 0)
        oval(d, [ex - 6, cy + 2, ex + 6, cy + 18], S, None, 0)
        d.ellipse([ex - 5, cy + 2, ex, cy + 10], fill=W)
    return img


def d46_koraidon():
    """故勒顿：赤红古龙头 + 顶刺 + 白胸轮盘特征"""
    img, d, cx, cy = base(META[46][3])
    cy += 6
    red = (232, 62, 48, 255)
    red_d = (190, 40, 35, 255)
    # head spikes / crest
    for dx, h in ((-55, 75), (0, 95), (55, 75)):
        poly(d, [
            (cx + dx - 18, cy - 58),
            (cx + dx, cy - 58 - h),
            (cx + dx + 18, cy - 58),
        ], red, S, 5)
        poly(d, [
            (cx + dx - 6, cy - 70),
            (cx + dx, cy - 58 - h + 12),
            (cx + dx + 5, cy - 70),
        ], (255, 120, 90, 255), None, 0)
    # head
    oval(d, [cx - 98, cy - 65, cx + 98, cy + 70], red)
    # snout plate
    oval(d, [cx - 48, cy + 5, cx + 48, cy + 70], red_d, S, 5)
    # white chest wheel (signature) — lower center
    oval(d, [cx - 48, cy + 40, cx + 48, cy + 115], W, S, 6)
    # wheel hub rings
    oval(d, [cx - 28, cy + 55, cx + 28, cy + 105], (240, 240, 245, 255), S, 4)
    oval(d, [cx - 12, cy + 68, cx + 12, cy + 95], red, S, 3)
    # fierce eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 44, cy - 18, rx=20, ry=20, iris=S, sclera=W, pupil_r=7)
    # nostril slits
    oval(d, [cx - 14, cy + 30, cx - 4, cy + 42], S, None, 0)
    oval(d, [cx + 4, cy + 30, cx + 14, cy + 42], S, None, 0)
    return img


def d47_miraidon():
    img, d, cx, cy = base(META[47][3])
    cy += 4
    pur = (102, 82, 222, 255)
    pur_d = (70, 55, 170, 255)
    cyan = (0, 218, 242, 255)
    # cyan antenna fins
    for side in (-1, 1):
        poly(d, [
            (cx + side * 52, cy - 52),
            (cx + side * 125, cy - 155),
            (cx + side * 12, cy - 72),
        ], cyan, S, 6)
        line(d, (cx + side * 40, cy - 70), (cx + side * 100, cy - 130), (0, 180, 210, 255), 4)
        # energy tip
        oval(d, [cx + side * 115 - 12, cy - 165, cx + side * 115 + 12, cy - 140], W, S, 3)
    # head
    oval(d, [cx - 95, cy - 62, cx + 95, cy + 88], pur)
    # mechanical face plate
    oval(d, [cx - 58, cy - 22, cx + 58, cy + 60], pur_d, S, 5)
    # circuit lines
    line(d, (cx - 40, cy + 10), (cx + 40, cy + 10), cyan, 2)
    line(d, (cx, cy - 10), (cx, cy + 40), cyan, 2)
    # cyan eyes
    for side in (-1, 1):
        ex = cx + side * 34
        oval(d, [ex - 18, cy - 10, ex + 18, cy + 24], cyan, S, 4)
        oval(d, [ex - 6, cy - 2, ex + 6, cy + 14], S, None, 0)
        d.ellipse([ex - 5, cy - 6, ex, cy + 2], fill=W)
    # nose light
    oval(d, [cx - 14, cy + 32, cx + 14, cy + 55], cyan, None, 0)
    d.ellipse([cx - 6, cy + 36, cx + 4, cy + 48], fill=W)
    return img


def d48_cinderace():
    img, d, cx, cy = base(META[48][3])
    cy += 10
    # tall white ears
    for side in (-1, 1):
        oval(d, [cx + side * 30 - 50, cy - 165, cx + side * 30 + 50, cy + 25], W, S, 6)
        oval(d, [cx + side * 42 - 30, cy - 145, cx + side * 42 + 30, cy - 15], (255, 162, 182, 255), None, 0)
    # white face
    oval(d, [cx - 90, cy - 52, cx + 90, cy + 92], W)
    # yellow headband with fold
    d.rounded_rectangle([cx - 80, cy - 58, cx + 80, cy - 28], radius=8, fill=(252, 208, 42, 255), outline=S, width=4)
    line(d, (cx - 70, cy - 42), (cx + 70, cy - 42), (230, 180, 30, 255), 2)
    # eyes
    for side in (-1, 1):
        eye_simple(d, cx + side * 40, cy - 2, r=18, fill=S)
    # red nose
    oval(d, [cx - 14, cy + 28, cx + 14, cy + 52], (232, 72, 52, 255), S, 3)
    smile_arc(d, cx, cy + 48, 18, 10, 4)
    return img


def d49_incineroar():
    """炽焰咆哮虎：黑虎摔角手 + 红腹火焰带 + 白口鼻 + 獠牙"""
    img, d, cx, cy = base(META[49][3])
    cy += 6
    blk = (42, 38, 48, 255)
    red = (220, 55, 42, 255)
    # rounded tiger head
    oval(d, [cx - 110, cy - 88, cx + 110, cy + 100], blk)
    # ear tufts with red inside
    for side in (-1, 1):
        poly(d, [
            (cx + side * 70, cy - 70),
            (cx + side * 125, cy - 145),
            (cx + side * 35, cy - 80),
        ], blk, S, 5)
        poly(d, [
            (cx + side * 78, cy - 95),
            (cx + side * 112, cy - 130),
            (cx + side * 58, cy - 95),
        ], red, None, 0)
    # red wrestler belt / flame chin stripe (wide signature)
    oval(d, [cx - 75, cy + 35, cx + 75, cy + 105], red, S, 5)
    # flame tips on stripe
    for dx in (-40, -15, 15, 40):
        poly(d, [
            (cx + dx - 12, cy + 55),
            (cx + dx, cy + 35),
            (cx + dx + 12, cy + 55),
        ], (255, 160, 50, 255), None, 0)
    # yellow fierce eyes
    for side in (-1, 1):
        eye_glossy(d, cx + side * 42, cy - 20, rx=22, ry=22, iris=(252, 218, 42, 255), sclera=W, pupil_r=7)
    # white muzzle
    oval(d, [cx - 48, cy + 2, cx + 48, cy + 58], W, S, 5)
    # nose
    oval(d, [cx - 12, cy + 12, cx + 12, cy + 30], S, None, 0)
    # fangs hanging over muzzle
    poly(d, [(cx - 28, cy + 40), (cx - 16, cy + 72), (cx - 6, cy + 42)], W, S, 3)
    poly(d, [(cx + 6, cy + 42), (cx + 16, cy + 72), (cx + 28, cy + 40)], W, S, 3)
    # brow ridges
    line(d, (cx - 60, cy - 42), (cx - 22, cy - 28), S, 6)
    line(d, (cx + 60, cy - 42), (cx + 22, cy - 28), S, 6)
    return img


def d50_infernape():
    """烈焰猴：火猴 — 头顶云状火焰 + 棕毛环脸 + 奶油猴脸 + 怒眉"""
    img, d, cx, cy = base(META[50][3])
    cy += 8
    cream = (250, 235, 205, 255)
    brown = (145, 88, 48, 255)
    brown_d = (110, 65, 35, 255)
    # —— cloud-like flame crown (signature, not a pointy crown) ——
    # outer orange/yellow flame mass
    flame_blobs = [
        # main center plume
        (cx - 55, cy - 175, cx + 55, cy - 55),
        # left cloud puff
        (cx - 110, cy - 130, cx - 20, cy - 50),
        # right cloud puff
        (cx + 20, cy - 130, cx + 110, cy - 50),
        # top peak
        (cx - 30, cy - 195, cx + 30, cy - 100),
    ]
    for box in flame_blobs:
        oval(d, list(box), (255, 150, 40, 255), S, 5)
    # yellow inner flame
    for box in [
        (cx - 40, cy - 160, cx + 40, cy - 65),
        (cx - 85, cy - 120, cx - 30, cy - 60),
        (cx + 30, cy - 120, cx + 85, cy - 60),
    ]:
        oval(d, list(box), (255, 220, 60, 255), None, 0)
    # white-hot core
    oval(d, [cx - 18, cy - 145, cx + 18, cy - 85], W, None, 0)

    # —— brown fur head / mane ring (monkey silhouette) ——
    oval(d, [cx - 105, cy - 70, cx + 105, cy + 100], brown, S, 7)
    # ear nubs
    for side in (-1, 1):
        oval(d, [cx + side * 95 - 28, cy - 35, cx + side * 95 + 28, cy + 25], brown, S, 5)
        oval(d, [cx + side * 95 - 14, cy - 20, cx + side * 95 + 14, cy + 12], brown_d, None, 0)

    # —— cream monkey face mask (pointed chin) ——
    # main face oval
    oval(d, [cx - 72, cy - 45, cx + 72, cy + 85], cream, S, 6)
    # slightly pointed chin
    poly(d, [
        (cx - 40, cy + 55),
        (cx, cy + 105),
        (cx + 40, cy + 55),
    ], cream, S, 5)
    # face highlight
    oval(d, [cx - 30, cy - 25, cx + 15, cy + 25], (255, 250, 235, 200), None, 0)

    # —— angry eyes with thick brows ——
    for side in (-1, 1):
        # brow plate
        poly(d, [
            (cx + side * 55, cy - 28),
            (cx + side * 18, cy - 8),
            (cx + side * 22, cy + 2),
            (cx + side * 58, cy - 15),
        ], brown_d, S, 3)
        eye_simple(d, cx + side * 36, cy + 8, r=18, fill=S)

    # nose
    oval(d, [cx - 12, cy + 28, cx + 12, cy + 48], brown_d, None, 0)
    # determined mouth
    d.arc([cx - 28, cy + 48, cx + 28, cy + 78], 20, 160, fill=S, width=6)
    return img


DRAW = {
    1: d01_greninja, 2: d02_lucario, 3: d03_mimikyu, 4: d04_charizard, 5: d05_umbreon,
    6: d06_sylveon, 7: d07_garchomp, 8: d08_rayquaza, 9: d09_gardevoir, 10: d10_gengar,
    11: d11_dragapult, 12: d12_tyranitar, 13: d13_bulbasaur, 14: d14_toxtricity, 15: d15_lugia,
    16: d16_rowlet, 17: d17_aegislash, 18: d18_chandelure, 19: d19_pikachu, 20: d20_eevee,
    21: d21_luxray, 22: d22_decidueye, 23: d23_zoroark, 24: d24_lycanroc, 25: d25_corviknight,
    26: d26_flygon, 27: d27_hydreigon, 28: d28_sceptile, 29: d29_blaziken, 30: d30_snom,
    31: d31_squirtle, 32: d32_charmander, 33: d33_snorlax, 34: d34_dragonite, 35: d35_mewtwo,
    36: d36_mew, 37: d37_blastoise, 38: d38_vaporeon, 39: d39_jolteon, 40: d40_flareon,
    41: d41_espeon, 42: d42_glaceon, 43: d43_leafeon, 44: d44_tinkaton, 45: d45_meowscarada,
    46: d46_koraidon, 47: d47_miraidon, 48: d48_cinderace, 49: d49_incineroar, 50: d50_infernape,
}


def save(img: Image.Image, name_zh: str) -> Path:
    finished = finish(img)
    final = finished.resize((TARGET, TARGET), Image.Resampling.LANCZOS)
    POKE_DIR.mkdir(parents=True, exist_ok=True)
    path = POKE_DIR / f"{name_zh}.png"
    final.save(path, "PNG", optimize=True)
    return path


def write_catalog(items: list[dict]) -> None:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    (CATALOG_DIR / "poke.json").write_text(
        json.dumps({"total": len(items), "style": "poke", "items": items}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    index_path = CATALOG_DIR / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {"styles": [], "icons": {}}
    styles = list(index.get("styles") or [])
    if "poke" not in styles:
        styles.append("poke")
    index["styles"] = styles
    index["poke"] = {"total": len(items), "path": "icons/poke", "description": "Top 50 高精细极简圆徽章（中文文件名，无编号）"}
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def generate() -> None:
    print("🎨 高精细重绘 icons/poke/ Top 50（纯中文文件名）…")
    # remove old numbered / stale files
    if POKE_DIR.exists():
        for old in POKE_DIR.glob("*.png"):
            old.unlink()
    items = []
    for rank in range(1, 51):
        pid, name_zh, dex, _ = META[rank]
        path = save(DRAW[rank](), name_zh)
        kb = path.stat().st_size / 1024
        print(f"  ✓ {path.name:16s}  {kb:4.1f} KB")
        rel = f"icons/poke/{path.name}"
        rel_enc = "/".join(quote(seg) for seg in rel.split("/"))
        items.append({
            "rank": rank, "id": pid, "name": name_zh, "dex": dex,
            "file": path.name, "path": rel,
            "raw_url": f"{RAW}/{rel_enc}", "cdn_url": f"{CDN}/{rel_enc}",
        })
    write_catalog(items)
    print(f"✅ 完成 {len(items)} 张 → icons/poke/")


if __name__ == "__main__":
    generate()
