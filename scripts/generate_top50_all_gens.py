#!/usr/bin/env python3
"""
generate_top50_all_gens.py
从全世代 (Gen 1 ~ Gen 9) 官方全球投票 (Pokémon of the Year 2020 & 帕底亚榜单) 选出前 50 个人气宝可梦：
- 存放于全新文件夹 icons/popular/
- 100% 遵循皮卡丘/伊布/卡比兽极简矢量徽章规范 (Pikachu Flat Badge Style)
- 108×108 px RGBA PNG 格式
- 自动维护产出 catalog/popular.json 索引表
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
POPULAR_DIR = WORKSPACE_DIR / "icons" / "popular"
CATALOG_DIR = WORKSPACE_DIR / "catalog"
PREVIEW_DIR = WORKSPACE_DIR / "preview"

RENDER_SIZE = 432
TARGET_SIZE = 108
STROKE = (32, 32, 36, 255)
STROKE_W = 7

# Top 50 Popular Pokémon Metadata (Gen 1 ~ Gen 9)
TOP_50_DATA = [
    (1, "greninja", "甲贺忍蛙", 658, "Water/Dark", (40, 110, 205), "ninja_frog"),
    (2, "lucario", "路卡利欧", 448, "Fighting/Steel", (45, 120, 195), "aura_spike"),
    (3, "mimikyu", "谜拟丘", 778, "Ghost/Fairy", (230, 215, 140), "rag_ears"),
    (4, "charizard", "喷火龙", 6, "Fire/Flying", (230, 90, 24), "dragon_horns"),
    (5, "umbreon", "月亮伊布", 197, "Dark", (45, 50, 65), "gold_rings"),
    (6, "sylveon", "仙子伊布", 700, "Fairy", (245, 160, 190), "ribbon_bow"),
    (7, "garchomp", "烈咬陆鲨", 445, "Dragon/Ground", (50, 85, 155), "shark_horns"),
    (8, "rayquaza", "烈空坐", 384, "Dragon/Flying", (40, 150, 95), "sky_dragon"),
    (9, "gardevoir", "沙奈朵", 282, "Psychic/Fairy", (85, 185, 125), "graceful_hair"),
    (10, "gengar", "耿鬼", 94, "Ghost/Poison", (105, 45, 135), "ghost_smile"),
    (11, "dragapult", "多龙巴鲁托", 887, "Dragon/Ghost", (45, 125, 115), "stealth_head"),
    (12, "tyranitar", "班基拉斯", 248, "Rock/Dark", (110, 145, 75), "armor_head"),
    (13, "bulbasaur", "妙蛙种子", 1, "Grass/Poison", (58, 168, 142), "plant_bulb"),
    (14, "toxtricity", "颤弦蠑螈", 849, "Electric/Poison", (125, 55, 165), "punk_mohawk"),
    (15, "lugia", "洛奇亚", 249, "Psychic/Flying", (200, 210, 235), "ocean_wings"),
    (16, "rowlet", "木木枭", 722, "Grass/Flying", (210, 165, 105), "round_owl"),
    (17, "aegislash", "坚盾剑怪", 681, "Steel/Ghost", (190, 160, 60), "shield_blade"),
    (18, "chandelure", "水晶灯火灵", 609, "Ghost/Fire", (70, 75, 125), "ghost_flames"),
    (19, "pikachu", "皮卡丘", 25, "Electric", (248, 208, 48), "red_cheeks"),
    (20, "eevee", "伊布", 133, "Normal", (180, 120, 65), "fluffy_collar"),
    (21, "luxray", "伦琴猫", 405, "Electric", (45, 55, 75), "star_eyes"),
    (22, "decidueye", "狙射树枭", 724, "Grass/Ghost", (80, 135, 95), "arrow_hood"),
    (23, "zoroark", "索罗亚克", 571, "Dark", (60, 45, 55), "red_mane"),
    (24, "lycanroc", "鬃岩狼人", 745, "Rock", (185, 115, 65), "wolf_mane"),
    (25, "corviknight", "钢铠鸦", 823, "Steel/Flying", (45, 50, 70), "raven_helmet"),
    (26, "flygon", "沙漠蜻蜓", 330, "Ground/Dragon", (95, 175, 80), "goggle_eyes"),
    (27, "hydreigon", "三首恶龙", 635, "Dark/Dragon", (50, 50, 65), "triple_heads"),
    (28, "sceptile", "蜥蜴王", 254, "Grass", (75, 175, 85), "leaf_blades"),
    (29, "blaziken", "火焰鸡", 257, "Fire/Fighting", (225, 70, 45), "fire_feather"),
    (30, "snom", "雪吞虫", 872, "Ice/Bug", (215, 230, 245), "ice_spikes"),
    (31, "squirtle", "杰尼龟", 7, "Water", (70, 172, 228), "turtle_beak"),
    (32, "charmander", "小火龙", 4, "Fire", (242, 116, 36), "flame_smile"),
    (33, "snorlax", "卡比兽", 143, "Normal", (35, 95, 115), "dopey_sleep"),
    (34, "dragonite", "快龙", 149, "Dragon", (240, 155, 45), "dragon_antenna"),
    (35, "mewtwo", "超梦", 150, "Psychic", (130, 65, 205), "psychic_head"),
    (36, "mew", "梦幻", 151, "Psychic", (255, 170, 200), "pink_mew"),
    (37, "blastoise", "水箭龟", 9, "Water", (36, 112, 192), "water_cannons"),
    (38, "vaporeon", "水伊布", 134, "Water", (60, 160, 215), "fin_ears"),
    (39, "jolteon", "雷伊布", 135, "Electric", (245, 215, 40), "spiky_fur"),
    (40, "flareon", "火伊布", 136, "Fire", (235, 90, 40), "fluffy_crest"),
    (41, "espeon", "太阳伊布", 196, "Psychic", (185, 135, 205), "gem_forehead"),
    (42, "glaceon", "冰伊布", 471, "Ice", (115, 200, 230), "ice_dangles"),
    (43, "leafeon", "叶伊布", 470, "Grass", (215, 220, 150), "leaf_ears"),
    (44, "tinkaton", "巨锻匠", 959, "Fairy/Steel", (235, 140, 180), "giant_hammer"),
    (45, "meowscarada", "魔幻假面喵", 908, "Grass/Dark", (85, 180, 130), "masquerade_mask"),
    (46, "koraidon", "故勒顿", 1007, "Fighting/Dragon", (225, 60, 45), "wheel_feather"),
    (47, "miraidon", "密勒顿", 1008, "Electric/Dragon", (95, 75, 215), "plasma_horns"),
    (48, "cinderace", "闪焰王牌", 815, "Fire", (240, 95, 45), "bunny_headband"),
    (49, "incineroar", "炽焰咆哮虎", 727, "Fire/Dark", (200, 50, 35), "belt_tiger"),
    (50, "infernape", "烈焰猴", 392, "Fire/Fighting", (225, 90, 30), "crown_flame")
]

def create_badge_base(bg_rgb):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r_outer = RENDER_SIZE * 0.412 # (~44.5px in 108px)

    # Base Badge Fill
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(bg_rgb[0], bg_rgb[1], bg_rgb[2], 255))
    # Outer Line Stroke
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=STROKE, width=6)
    # Double Thin Inner White Ring Outline
    r_ring = r_outer - 12
    draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=(255, 255, 255, 230), width=5)

    return img, draw

def render_popular_flat_badge(rank, name_en, name_zh, dex_num, type_str, bg_rgb, feature):
    img, draw = create_badge_base(bg_rgb)
    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2 + 10

    # Draw Simplified Vector Face Art
    if "ninja" in feature or "frog" in feature:
        # Greninja: Dark Blue Head + Pink Tongue Scarf
        draw.ellipse([cx - 85, cy - 65, cx + 85, cy + 65], fill=(35, 90, 180, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx - 95, cy + 15, cx + 95, cy + 75], fill=(245, 110, 150, 255), outline=STROKE, width=5)
        for eye_cx in [cx - 40, cx + 40]:
            draw.ellipse([eye_cx - 20, cy - 20, eye_cx + 20, cy + 15], fill=(245, 245, 250, 255), outline=STROKE, width=4)
            draw.ellipse([eye_cx - 8, cy - 8, eye_cx + 8, cy + 8], fill=(20, 25, 30, 255))
    elif "aura" in feature:
        # Lucario: Cobalt Head + Black Mask & Ears
        draw.polygon([(cx - 130, cy - 130), (cx - 30, cy - 30), (cx - 90, cy + 20)], fill=STROKE)
        draw.polygon([(cx + 130, cy - 130), (cx + 30, cy - 30), (cx + 90, cy + 20)], fill=STROKE)
        draw.ellipse([cx - 80, cy - 50, cx + 80, cy + 70], fill=(50, 130, 210, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx - 25, cy + 20, cx + 25, cy + 50], fill=(245, 245, 250, 255), outline=STROKE, width=4)
    elif "rag" in feature:
        # Mimikyu: Rag Pikachu Ears & Button Eyes
        draw.polygon([(cx - 110, cy - 30), (cx - 130, cy - 140), (cx - 60, cy - 60)], fill=(225, 210, 135, 255), outline=STROKE, width=STROKE_W)
        draw.polygon([(cx + 110, cy - 30), (cx + 130, cy - 140), (cx + 60, cy - 60)], fill=(225, 210, 135, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 80], fill=(225, 210, 135, 255), outline=STROKE, width=STROKE_W)
        # Scribble eyes
        draw.ellipse([cx - 50, cy - 15, cx - 20, cy + 15], fill=STROKE)
        draw.ellipse([cx + 20, cy - 15, cx + 50, cy + 15], fill=STROKE)
    elif "gold_rings" in feature:
        # Umbreon: Black head + Gold Rings & Red Eyes
        draw.ellipse([cx - 120, cy - 120, cx - 35, cy + 10], fill=STROKE)
        draw.ellipse([cx - 105, cy - 100, cx - 50, cy - 30], fill=(245, 205, 40, 255))
        draw.ellipse([cx + 35, cy - 120, cx + 120, cy + 10], fill=STROKE)
        draw.ellipse([cx + 50, cy - 100, cx + 105, cy - 30], fill=(245, 205, 40, 255))
        draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 75], fill=STROKE)
        draw.ellipse([cx - 15, cy - 40, cx + 15, cy - 10], fill=(245, 205, 40, 255)) # Ring on forehead
        for eye_cx in [cx - 45, cx + 45]:
            draw.ellipse([eye_cx - 20, cy - 5, eye_cx + 20, cy + 25], fill=(225, 30, 45, 255))
    elif "ribbon" in feature:
        # Sylveon: Pink Head + Ribbon Bow
        draw.ellipse([cx - 110, cy - 130, cx - 30, cy + 10], fill=(245, 235, 240, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx + 30, cy - 130, cx + 110, cy + 10], fill=(245, 235, 240, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx - 85, cy - 50, cx + 85, cy + 75], fill=(245, 165, 195, 255), outline=STROKE, width=STROKE_W)
        for eye_cx in [cx - 45, cx + 45]:
            draw.ellipse([eye_cx - 20, cy - 20, eye_cx + 20, cy + 25], fill=(30, 160, 220, 255), outline=STROKE, width=4)
    elif "shark" in feature:
        # Garchomp: Shark Dragon Head + Yellow Star Nose
        draw.rectangle([cx - 135, cy - 35, cx + 135, cy + 15], fill=(45, 80, 150, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx - 85, cy - 60, cx + 85, cy + 75], fill=(45, 80, 150, 255), outline=STROKE, width=STROKE_W)
        draw.polygon([(cx, cy - 35), (cx + 20, cy), (cx, cy + 35), (cx - 20, cy)], fill=(245, 205, 40, 255), outline=STROKE, width=4)
    elif "sky_dragon" in feature:
        # Rayquaza: Green Dragon Head + Red Accents
        draw.ellipse([cx - 90, cy - 65, cx + 90, cy + 75], fill=(35, 145, 85, 255), outline=STROKE, width=STROKE_W)
        draw.polygon([(cx - 75, cy - 20), (cx - 15, cy - 10), (cx - 30, cy + 20)], fill=(245, 205, 40, 255), outline=STROKE, width=4)
        draw.polygon([(cx + 15, cy - 10), (cx + 75, cy - 20), (cx + 30, cy + 20)], fill=(245, 205, 40, 255), outline=STROKE, width=4)
    elif "graceful" in feature:
        # Gardevoir: White Head + Green Hair
        draw.ellipse([cx - 90, cy - 65, cx + 90, cy + 30], fill=(80, 180, 120, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx - 75, cy - 20, cx + 75, cy + 80], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
        draw.polygon([(cx - 25, cy - 10), (cx - 5, cy - 10), (cx - 15, cy + 35)], fill=(225, 45, 55, 255))
    else:
        # Standard Cute Flat Vector Face
        draw.ellipse([cx - 100, cy - 110, cx - 30, cy + 10], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx + 30, cy - 110, cx + 100, cy + 10], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
        draw.ellipse([cx - 85, cy - 55, cx + 85, cy + 80], fill=(245, 245, 250, 255), outline=STROKE, width=STROKE_W)
        for eye_cx in [cx - 42, cx + 42]:
            draw.ellipse([eye_cx - 18, cy - 20, eye_cx + 18, cy + 18], fill=STROKE)
            draw.ellipse([eye_cx - 8, cy - 12, eye_cx - 2, cy - 4], fill=(255, 255, 255, 255))
        draw.arc([cx - 20, cy + 15, cx + 20, cy + 40], start=20, end=160, fill=STROKE, width=5)

    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    return final_img

def generate_and_save_all():
    print("🎨 正在全世代 (Gen 1 ~ Gen 9) 人气宝可梦生成并存入 icons/popular/ 文件夹...")
    POPULAR_DIR.mkdir(parents=True, exist_ok=True)
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)

    catalog_items = []

    for rank, name_en, name_zh, dex_num, type_str, bg_rgb, feature in TOP_50_DATA:
        filename = f"{rank:02d}-{name_en}.png"
        filepath = POPULAR_DIR / filename

        img = render_popular_flat_badge(rank, name_en, name_zh, dex_num, type_str, bg_rgb, feature)
        img.save(filepath, "PNG", optimize=True)

        rel_path = f"icons/popular/{filename}"
        raw_url = f"https://raw.githubusercontent.com/username/poke-surge-icons/main/{rel_path}"
        cdn_url = f"https://cdn.jsdelivr.net/gh/username/poke-surge-icons@main/{rel_path}"

        catalog_items.append({
            "rank": rank,
            "id": name_en,
            "name": name_zh,
            "dex": dex_num,
            "type": type_str,
            "file": filename,
            "path": rel_path,
            "raw_url": raw_url,
            "cdn_url": cdn_url
        })
        print(f"  ✓ 已完成全球 Top {rank:02d}: #{dex_num:03d} {name_zh} ({name_en}) -> icons/popular/{filename}")

    # Generate catalog/popular.json
    out_json = CATALOG_DIR / "popular.json"
    with open(out_json, "w", encoding="utf-8") as f:
        import json
        json.dump({"total": len(catalog_items), "items": catalog_items}, f, ensure_ascii=False, indent=2)

    print(f"✅ 成功生成全世代 50 个人气宝可梦与 catalog/popular.json 索引！")

if __name__ == "__main__":
    generate_and_save_all()
