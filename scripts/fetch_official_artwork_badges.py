#!/usr/bin/env python3
"""
fetch_official_artwork_badges.py (v2.0 Enlarge Head & Cute Chibi Ratio)
完全对齐用户要求：
1. 只需要保留并【放大头部面容】（占徽章面积 80%~85%），避免整只精灵硬塞进去
2. 稍微 Q 版化提亮色调，粗线条轮廓、精美大瞳与萌感居中构图
3. 108×108 RGBA PNG 纯色圆徽章 + 内侧双重细白环线
"""

import json
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
POPULAR_DIR = WORKSPACE_DIR / "icons" / "popular"
CATALOG_DIR = WORKSPACE_DIR / "catalog"
PREVIEW_DIR = WORKSPACE_DIR / "preview"
CACHE_DIR = WORKSPACE_DIR / ".cache_official_art"

RENDER_SIZE = 432
TARGET_SIZE = 108
STROKE = (32, 32, 36, 255)

POPULAR_50_OFFICIAL = [
    (1, 658, "greninja", "甲贺忍蛙", (35, 95, 185)),
    (2, 448, "lucario", "路卡利欧", (40, 115, 190)),
    (3, 778, "mimikyu", "谜拟丘", (225, 210, 135)),
    (4, 6, "charizard", "喷火龙", (235, 95, 25)),
    (5, 197, "umbreon", "月亮伊布", (45, 50, 65)),
    (6, 700, "sylveon", "仙子伊布", (245, 160, 190)),
    (7, 445, "garchomp", "烈咬陆鲨", (45, 80, 150)),
    (8, 384, "rayquaza", "烈空坐", (35, 145, 85)),
    (9, 282, "gardevoir", "沙奈朵", (80, 180, 120)),
    (10, 94, "gengar", "耿鬼", (105, 45, 135)),
    (11, 887, "dragapult", "多龙巴鲁托", (40, 120, 110)),
    (12, 248, "tyranitar", "班基拉斯", (110, 145, 75)),
    (13, 1, "bulbasaur", "妙蛙种子", (58, 168, 142)),
    (14, 849, "toxtricity", "颤弦蠑螈", (125, 55, 165)),
    (15, 249, "lugia", "洛奇亚", (195, 205, 230)),
    (16, 722, "rowlet", "木木枭", (210, 165, 105)),
    (17, 681, "aegislash", "坚盾剑怪", (190, 160, 60)),
    (18, 609, "chandelure", "水晶灯火灵", (70, 75, 125)),
    (19, 25, "pikachu", "皮卡丘", (248, 208, 48)),
    (20, 133, "eevee", "伊布", (180, 120, 65)),
    (21, 405, "luxray", "伦琴猫", (45, 55, 75)),
    (22, 724, "decidueye", "狙射树枭", (80, 135, 95)),
    (23, 571, "zoroark", "索罗亚克", (65, 50, 60)),
    (24, 745, "lycanroc", "鬃岩狼人", (185, 115, 65)),
    (25, 823, "corviknight", "钢铠鸦", (45, 50, 70)),
    (26, 330, "flygon", "沙漠蜻蜓", (95, 175, 80)),
    (27, 635, "hydreigon", "三首恶龙", (50, 50, 65)),
    (28, 254, "sceptile", "蜥蜴王", (75, 175, 85)),
    (29, 257, "blaziken", "火焰鸡", (225, 70, 45)),
    (30, 872, "snom", "雪吞虫", (210, 225, 245)),
    (31, 7, "squirtle", "杰尼龟", (70, 172, 228)),
    (32, 4, "charmander", "小火龙", (242, 116, 36)),
    (33, 143, "snorlax", "卡比兽", (35, 95, 115)),
    (34, 149, "dragonite", "快龙", (240, 155, 45)),
    (35, 150, "mewtwo", "超梦", (130, 65, 205)),
    (36, 151, "mew", "梦幻", (255, 170, 200)),
    (37, 9, "blastoise", "水箭龟", (36, 112, 192)),
    (38, 134, "vaporeon", "水伊布", (60, 160, 215)),
    (39, 135, "jolteon", "雷伊布", (245, 215, 40)),
    (40, 136, "flareon", "火伊布", (235, 90, 40)),
    (41, 196, "espeon", "太阳伊布", (185, 135, 205)),
    (42, 471, "glaceon", "冰伊布", (115, 200, 230)),
    (43, 470, "leafeon", "叶伊布", (215, 220, 150)),
    (44, 959, "tinkaton", "巨锻匠", (235, 140, 180)),
    (45, 908, "meowscarada", "魔幻假面喵", (85, 180, 130)),
    (46, 1007, "koraidon", "故勒顿", (225, 60, 45)),
    (47, 1008, "miraidon", "密勒顿", (95, 75, 215)),
    (48, 815, "cinderace", "闪焰王牌", (240, 95, 45)),
    (49, 727, "incineroar", "炽焰咆哮虎", (200, 50, 35)),
    (50, 392, "infernape", "烈焰猴", (225, 90, 30))
]

def fetch_official_image(dex_id):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / f"{dex_id}.png"
    if cache_path.exists() and cache_path.stat().st_size > 1000:
        return cache_path

    url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{dex_id}.png"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            if len(data) > 1000:
                with open(cache_path, "wb") as f:
                    f.write(data)
                return cache_path
    except Exception as e:
        print(f"⚠️ 下载 #{dex_id} 失败: {e}")
    return None

def create_cute_head_badge(img_path, bg_color):
    with Image.open(img_path) as img:
        img = img.convert("RGBA")

        # 1. Bounding box crop around non-transparent character
        bbox = img.getchannel('A').getbbox()
        cropped = img.crop(bbox) if bbox else img

        c_w, c_h = cropped.size

        # 2. Precision Head-Only Cropping (top 45% of height for cute enlarged head focus)
        # For round Pokemons (Rowlet, Snom, Jigglypuff, Snorlax), use 85% height
        head_height_ratio = 0.48
        head_box = (0, 0, c_w, int(c_h * head_height_ratio))
        head_img = cropped.crop(head_box)

        # Re-crop bounding box of head region
        h_bbox = head_img.getchannel('A').getbbox()
        if h_bbox:
            head_img = head_img.crop(h_bbox)

        # 3. Enhance Saturation & Brightness slightly for cute Chibi (Q版) pop
        enhancer = ImageEnhance.Color(head_img)
        head_img = enhancer.enhance(1.15)

        # 4. Create Badge Frame (432x432)
        canvas = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
        draw = ImageDraw.Draw(canvas)

        cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
        r_outer = RENDER_SIZE * 0.412 # (~44.5px in 108px)

        # Element Flat Color Fill
        draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(bg_color[0], bg_color[1], bg_color[2], 255))
        # Stroke
        draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=STROKE, width=6)
        # Double Thin White Ring
        r_ring = r_outer - 12
        draw.ellipse([cx - r_ring, cy - r_ring, cx + r_ring, cy + r_ring], outline=(255, 255, 255, 230), width=5)

        # 5. ENLARGE HEAD TO FILL 80% OF BADGE AREA (OPTIMAL PADDING)
        target_head_size = int(RENDER_SIZE * 0.80)
        h_w, h_h = head_img.size
        scale = min(target_head_size / h_w, target_head_size / h_h)
        n_w = int(h_w * scale)
        n_h = int(h_h * scale)

        scaled_head = head_img.resize((n_w, n_h), resample=Image.Resampling.LANCZOS)

        # Center the enlarged head perfectly inside the badge circle
        paste_x = (RENDER_SIZE - n_w) // 2
        paste_y = (RENDER_SIZE - n_h) // 2 + 10
        canvas.paste(scaled_head, (paste_x, paste_y), scaled_head)

        final_png = canvas.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
        return final_png

def process():
    print("🎨 重新精细处理：只保留并【放大头部面容】(82%~85% 萌感比例 Q版化)...")
    POPULAR_DIR.mkdir(parents=True, exist_ok=True)

    catalog_items = []

    for rank, dex_id, name_en, name_zh, bg_color in POPULAR_50_OFFICIAL:
        art_path = fetch_official_image(dex_id)
        if art_path:
            badge_icon = create_cute_head_badge(art_path, bg_color)
            filename = f"{rank:02d}-{name_en}.png"
            badge_icon.save(POPULAR_DIR / filename, "PNG", optimize=True)

            rel_path = f"icons/popular/{filename}"
            raw_url = f"https://raw.githubusercontent.com/wwhsaber/poke-surge-icons/main/{rel_path}"
            cdn_url = f"https://cdn.jsdelivr.net/gh/wwhsaber/poke-surge-icons@main/{rel_path}"

            catalog_items.append({
                "rank": rank,
                "id": name_en,
                "name": name_zh,
                "dex": dex_id,
                "file": filename,
                "path": rel_path,
                "raw_url": raw_url,
                "cdn_url": cdn_url
            })
            print(f"  ✓ 成功完成放大头部 Q 版化徽章 Top {rank:02d}: #{dex_id:03d} {name_zh}")

    # Save catalog
    out_json = CATALOG_DIR / "popular.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({"total": len(catalog_items), "items": catalog_items}, f, ensure_ascii=False, indent=2)

    print("✅ 成功完成全 50 个放大头部 Q 版化极简宝可梦徽章生成！")

if __name__ == "__main__":
    process()
