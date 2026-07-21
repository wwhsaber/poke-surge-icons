#!/usr/bin/env python3
"""
generate_icons.py
高质量 4x 超采样渲染脚本，为 v0.1 产出 12 个核心语义图标：
- icons/color/*.png (108x108 RGBA 透明版)
- icons/badge/*.png (108x108 RGBA 属性徽章版)
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
COLOR_DIR = WORKSPACE_DIR / "icons" / "color"
BADGE_DIR = WORKSPACE_DIR / "icons" / "badge"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

RENDER_SIZE = 432 # 4x supersampling (432 -> 108)
TARGET_SIZE = 108

# Color Palette Definitions
C_WHITE = (255, 255, 255, 255)
C_DARK_OUTLINE = (28, 28, 30, 240)
C_LIGHT_OUTLINE = (255, 255, 255, 220)

def create_base(badge=False, badge_colors=((40, 40, 50), (20, 20, 30))):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    if badge:
        # Draw smooth rounded circular badge background with dual gradient glow
        r = RENDER_SIZE * 0.415
        cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
        # Radial / Vertical Gradient fill
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                dist = math.hypot(x - cx, y - cy)
                if dist <= r:
                    t = (y - (cy - r)) / (2 * r)
                    r_c = int(badge_colors[0][0] * (1 - t) + badge_colors[1][0] * t)
                    g_c = int(badge_colors[0][1] * (1 - t) + badge_colors[1][1] * t)
                    b_c = int(badge_colors[0][2] * (1 - t) + badge_colors[1][2] * t)
                    alpha = 255
                    if dist > r - 3:
                        alpha = int(255 * (r - dist) / 3)
                    img.putpixel((x, y), (r_c, g_c, b_c, max(0, min(255, alpha))))

        # Inner ring highlight
        draw.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], outline=(255, 255, 255, 50), width=6)

    return img, draw

def save_icon(img, filepath):
    # Downsample from 432 to 108 with LANCZOS resampling for maximum crispness
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    final_img.save(filepath, "PNG", optimize=True)

# -------------------------------------------------------------
# Icon Drawing Functions (Render at 432x432)
# -------------------------------------------------------------

def draw_global(badge=False):
    # Arceus / 阿尔宙斯: Sacred Wheel / Cross Flange Ring (Gold & Diamond White)
    bg_colors = ((245, 220, 140), (200, 160, 40)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Draw Outer Ring & Gems
    ring_r = 140
    # Outer Ring
    draw.ellipse([cx - ring_r, cy - ring_r, cx + ring_r, cy + ring_r], outline=(255, 215, 0, 255), width=28)
    draw.ellipse([cx - ring_r, cy - ring_r, cx + ring_r, cy + ring_r], outline=(120, 90, 10, 255), width=6)

    # 4 Cross Jewels (Green/Gold Diamonds)
    for angle in [0, 90, 180, 270]:
        rad = math.radians(angle)
        jx = cx + (ring_r) * math.cos(rad)
        jy = cy + (ring_r) * math.sin(rad)
        s = 22
        draw.polygon([(jx, jy - s), (jx + s, jy), (jx, jy + s), (jx - s, jy)], fill=(40, 200, 140, 255), outline=(255, 255, 255, 255))

    # Inner Divine Wheel Core
    draw.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=(255, 250, 230, 255), outline=(218, 165, 32, 255), width=12)
    # Center Gem
    draw.polygon([(cx, cy - 35), (cx + 25, cy), (cx, cy + 35), (cx - 25, cy)], fill=(255, 215, 0, 255))
    return img

def draw_proxy(badge=False):
    # Hoopa / 胡帕: Dimensional Portal Ring (Violet & Gold)
    bg_colors = ((120, 40, 140), (60, 20, 90)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Portal vortex
    for i in range(5, 0, -1):
        r = i * 28
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140 - i*20, 30, 180 + i*10, 230))

    # Golden Hoop Ring
    draw.ellipse([cx - 130, cy - 130, cx + 130, cy + 130], outline=(255, 215, 0, 255), width=32)
    draw.ellipse([cx - 146, cy - 146, cx + 146, cy + 146], outline=(255, 245, 180, 255), width=6)
    draw.ellipse([cx - 114, cy - 114, cx + 114, cy + 114], outline=(180, 130, 0, 255), width=6)
    return img

def draw_direct(badge=False):
    # Pikachu / 皮卡丘: Electric Lightning & Pikachu Ears Motif
    bg_colors = ((255, 210, 40), (230, 160, 0)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Ear outlines (Left & Right)
    draw.polygon([(cx - 110, cy - 30), (cx - 150, cy - 150), (cx - 70, cy - 80)], fill=(255, 215, 0, 255), outline=(40, 40, 40, 255))
    draw.polygon([(cx - 150, cy - 150), (cx - 120, cy - 130), (cx - 130, cy - 110)], fill=(40, 40, 40, 255))

    draw.polygon([(cx + 110, cy - 30), (cx + 150, cy - 150), (cx + 70, cy - 80)], fill=(255, 215, 0, 255), outline=(40, 40, 40, 255))
    draw.polygon([(cx + 150, cy - 150), (cx + 120, cy - 130), (cx + 130, cy - 110)], fill=(40, 40, 40, 255))

    # Center Lightning Bolt
    pts = [(cx - 20, cy - 120), (cx + 60, cy - 120), (cx + 10, cy - 20), (cx + 70, cy - 20),
           (cx - 50, cy + 130), (cx - 10, cy + 30), (cx - 60, cy + 30)]
    draw.polygon(pts, fill=(255, 235, 50, 255), outline=(220, 120, 0, 255))
    return img

def draw_auto(badge=False):
    # Rotom / 洛托姆: Plasma Electric Orange Body & Cyan Antenna Glow
    bg_colors = ((255, 100, 30), (180, 40, 20)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Cyan Electric Aura Ring
    draw.ellipse([cx - 145, cy - 145, cx + 145, cy + 145], outline=(0, 230, 255, 220), width=18)

    # Plasma Body (Pointy top droplet)
    pts = [(cx, cy - 150), (cx + 90, cy + 60), (cx, cy + 120), (cx - 90, cy + 60)]
    draw.polygon(pts, fill=(255, 90, 20, 255), outline=(255, 255, 255, 255))

    # Eyes (Cyan & White)
    draw.ellipse([cx - 55, cy - 10, cx - 15, cy + 50], fill=(255, 255, 255, 255))
    draw.ellipse([cx + 15, cy - 10, cx + 55, cy + 50], fill=(255, 255, 255, 255))
    draw.ellipse([cx - 45, cy + 5, cx - 25, cy + 40], fill=(0, 200, 240, 255))
    draw.ellipse([cx + 25, cy + 5, cx + 45, cy + 40], fill=(0, 200, 240, 255))
    return img

def draw_manual(badge=False):
    # Eevee / 伊布: Warm Chestnut Brown Ears & Fluffy Cream Collar
    bg_colors = ((210, 150, 90), (140, 80, 40)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Long Pointy Ears
    draw.ellipse([cx - 160, cy - 140, cx - 40, cy + 20], fill=(160, 90, 45, 255), outline=(90, 45, 20, 255))
    draw.ellipse([cx - 140, cy - 120, cx - 60, cy], fill=(210, 130, 80, 255))

    draw.ellipse([cx + 40, cy - 140, cx + 160, cy + 20], fill=(160, 90, 45, 255), outline=(90, 45, 20, 255))
    draw.ellipse([cx + 60, cy - 120, cx + 140, cy], fill=(210, 130, 80, 255))

    # Cream Fluff Collar
    for dx in [-70, 0, 70]:
        draw.ellipse([cx + dx - 50, cy + 30, cx + dx + 50, cy + 120], fill=(250, 240, 210, 255), outline=(200, 170, 120, 255))

    # Cute Head Center
    draw.ellipse([cx - 70, cy - 40, cx + 70, cy + 70], fill=(185, 115, 60, 255))
    return img

def draw_speedtest(badge=False):
    # Rapidash / 烈焰马: Fiery Flame Crest & Speed Lines
    bg_colors = ((255, 80, 40), (200, 20, 10)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Outer Red Flame
    draw.polygon([(cx - 120, cy + 100), (cx - 40, cy - 130), (cx + 40, cy - 40), (cx + 130, cy - 140), (cx + 110, cy + 100)], fill=(255, 50, 30, 255))
    # Inner Yellow Flame
    draw.polygon([(cx - 80, cy + 80), (cx - 20, cy - 80), (cx + 20, cy - 20), (cx + 80, cy - 90), (cx + 70, cy + 80)], fill=(255, 220, 0, 255))

    # White Speed Slash Lines
    for y_off in [-40, 10, 60]:
        draw.line([cx - 140, cy + y_off, cx + 140, cy + y_off - 30], fill=(255, 255, 255, 240), width=14)
    return img

def draw_reject(badge=False):
    # Snorlax / 卡比兽: Sleeping Teal Face & Stop Barrier Motif
    bg_colors = ((40, 90, 110), (15, 45, 60)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Teal Snorlax Head
    draw.ellipse([cx - 130, cy - 100, cx + 130, cy + 120], fill=(35, 105, 120, 255), outline=(20, 60, 70, 255))
    # Cream Face Mask
    draw.ellipse([cx - 95, cy - 50, cx + 95, cy + 105], fill=(245, 235, 205, 255))

    # Sleeping Closed Eye Slits (^_^)
    draw.arc([cx - 75, cy - 10, cx - 25, cy + 30], start=200, end=340, fill=(30, 60, 70, 255), width=10)
    draw.arc([cx + 25, cy - 10, cx + 75, cy + 30], start=200, end=340, fill=(30, 60, 70, 255), width=10)

    # Red Barrier Prohibited Bar Overlay
    draw.ellipse([cx - 145, cy - 145, cx + 145, cy + 145], outline=(230, 40, 40, 240), width=24)
    draw.line([cx - 100, cy + 100, cx + 100, cy - 100], fill=(230, 40, 40, 240), width=24)
    return img

def draw_adblock(badge=False):
    # Mr. Mime / 魔墙人偶: Invisible Barrier Shield & Pink Motif
    bg_colors = ((240, 100, 160), (160, 40, 100)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Hexagonal Barrier Shield
    r = 135
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(30, 390, 60)]
    draw.polygon(pts, fill=(255, 180, 210, 220), outline=(255, 60, 140, 255))

    # Barrier grid pattern
    r2 = 85
    pts2 = [(cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a))) for a in range(30, 390, 60)]
    draw.polygon(pts2, outline=(255, 255, 255, 240), width=10)

    # White Glove Icon Motif in center
    draw.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(255, 255, 255, 255))
    return img

def draw_ai(badge=False):
    # Mewtwo / 超梦: Psychic Psystrike Orb & Violet Energy Aura
    bg_colors = ((130, 70, 210), (70, 20, 130)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Outer Psychic Waves
    for r_val, a_val in [(145, 100), (120, 160), (95, 220)]:
        draw.ellipse([cx - r_val, cy - r_val, cx + r_val, cy + r_val], outline=(200, 140, 255, a_val), width=16)

    # Pale Violet Mewtwo Core Orb
    draw.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=(240, 230, 255, 255), outline=(160, 90, 240, 255), width=12)
    # Inner Psy-spark
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(160, 60, 240, 255))
    return img

def draw_streaming(badge=False):
    # Jigglypuff / 胖丁: Bubblegum Pink Curl & Musical Notes
    bg_colors = ((255, 140, 180), (210, 70, 130)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Pink Round Head
    draw.ellipse([cx - 120, cy - 100, cx + 120, cy + 120], fill=(255, 175, 200, 255), outline=(210, 90, 130, 255))

    # Signature Forehead Tuft Curl
    draw.ellipse([cx - 45, cy - 130, cx + 45, cy - 40], fill=(255, 195, 215, 255), outline=(210, 90, 130, 255))

    # Cyan Cute Eyes
    draw.ellipse([cx - 75, cy - 10, cx - 20, cy + 55], fill=(0, 180, 210, 255), outline=(255, 255, 255, 255))
    draw.ellipse([cx + 20, cy - 10, cx + 75, cy + 55], fill=(0, 180, 210, 255), outline=(255, 255, 255, 255))

    # Musical Eighth Note Motif (Gold/White)
    draw.ellipse([cx + 80, cy - 110, cx + 120, cy - 70], fill=(255, 215, 0, 255))
    draw.rectangle([cx + 110, cy - 130, cx + 120, cy - 80], fill=(255, 215, 0, 255))
    return img

def draw_game(badge=False):
    # Lucario / 路卡利欧: Aura Guardian Cobalt Blue & Steel Spike Motif
    bg_colors = ((40, 110, 180), (15, 50, 100)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    # Black Mask / Ears (Left & Right)
    draw.polygon([(cx - 140, cy - 140), (cx - 40, cy - 30), (cx - 100, cy + 20)], fill=(40, 45, 55, 255))
    draw.polygon([(cx + 140, cy - 140), (cx + 40, cy - 30), (cx + 100, cy + 20)], fill=(40, 45, 55, 255))

    # Cobalt Blue Head Center
    draw.polygon([(cx, cy - 120), (cx + 70, cy + 50), (cx, cy + 110), (cx - 70, cy + 50)], fill=(50, 130, 210, 255), outline=(255, 255, 255, 255))

    # Steel Chest Spike (White Diamond)
    draw.polygon([(cx, cy - 20), (cx + 30, cy + 20), (cx, cy + 60), (cx - 30, cy + 20)], fill=(245, 245, 250, 255))
    return img

def draw_final(badge=False):
    # Master Ball / 大师球: Iconic Purple & Magenta Master Ball
    bg_colors = ((120, 30, 140), (60, 10, 80)) if badge else None
    img, draw = create_base(badge, bg_colors)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2

    r = 135
    # Upper Half (Master Ball Purple)
    draw.chord([cx - r, cy - r, cx + r, cy + r], start=180, end=360, fill=(130, 40, 160, 255), outline=(30, 30, 30, 255))
    # Lower Half (White)
    draw.chord([cx - r, cy - r, cx + r, cy + r], start=0, end=180, fill=(245, 245, 250, 255), outline=(30, 30, 30, 255))

    # Two Pink bumps on top (Master ball bumps)
    draw.ellipse([cx - 110, cy - 110, cx - 50, cy - 50], fill=(240, 60, 140, 255))
    draw.ellipse([cx + 50, cy - 110, cx + 110, cy - 50], fill=(240, 60, 140, 255))

    # Center Belt Line & Button
    draw.line([cx - r, cy, cx + r, cy], fill=(30, 30, 30, 255), width=18)
    draw.ellipse([cx - 45, cy - 45, cx + 45, cy + 45], fill=(30, 30, 30, 255))
    draw.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], fill=(255, 255, 255, 255))
    draw.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(240, 240, 245, 255), outline=(150, 150, 150, 255))
    return img

# Map of semantic filenames to render functions
SEMANTIC_RENDERERS = {
    "global.png": draw_global,
    "proxy.png": draw_proxy,
    "direct.png": draw_direct,
    "auto.png": draw_auto,
    "manual.png": draw_manual,
    "speedtest.png": draw_speedtest,
    "reject.png": draw_reject,
    "adblock.png": draw_adblock,
    "ai.png": draw_ai,
    "streaming.png": draw_streaming,
    "game.png": draw_game,
    "final.png": draw_final,
}

def generate():
    print("🎨 开始生成 v0.1 宝可梦 Surge 语义图标 (12x2共24张)...")

    for filename, render_fn in SEMANTIC_RENDERERS.items():
        # 1. Color Transparent Version
        color_img = render_fn(badge=False)
        save_icon(color_img, COLOR_DIR / filename)

        # 2. Badge Version
        badge_img = render_fn(badge=True)
        save_icon(badge_img, BADGE_DIR / filename)

        print(f"  ✓ 生成: {filename} (Color + Badge)")

    print("\n✨ 全部 24 张图标渲染完成！")

if __name__ == "__main__":
    generate()
