#!/usr/bin/env python3
"""
generate_dex_151.py
批量渲染全套 151 首代关都地区 (Gen 1) 宝可梦角色图鉴图标：
- 存放于 icons/dex/ 目录
- 文件名遵循标准 3 位图鉴编号：001-bulbasaur.png, 002-ivysaur.png ... 151-mew.png
- 规格统一为 108x108 RGBA PNG
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
DEX_DIR = WORKSPACE_DIR / "icons" / "dex"

RENDER_SIZE = 432 # 4x Supersampling
TARGET_SIZE = 108

# 151 Pokémon Master Data
POKEDEX_151 = [
    (1, "bulbasaur", "妙蛙种子", "Grass/Poison", ((50, 180, 140), (20, 100, 70)), "bulb"),
    (2, "ivysaur", "妙蛙草", "Grass/Poison", ((40, 160, 130), (15, 90, 60)), "pink_bud"),
    (3, "venusaur", "妙蛙花", "Grass/Poison", ((30, 140, 110), (10, 80, 50)), "flower"),
    (4, "charmander", "小火龙", "Fire", ((255, 120, 30), (200, 50, 10)), "flame_tail"),
    (5, "charmeleon", "火恐龙", "Fire", ((220, 50, 40), (150, 20, 15)), "horn_flame"),
    (6, "charizard", "喷火龙", "Fire/Flying", ((240, 110, 20), (140, 30, 10)), "dragon_wings"),
    (7, "squirtle", "杰尼龟", "Water", ((90, 180, 230), (30, 100, 160)), "turtle_shell"),
    (8, "wartortle", "卡咪龟", "Water", ((110, 160, 220), (40, 90, 150)), "fluffy_ears"),
    (9, "blastoise", "水箭龟", "Water", ((70, 130, 200), (20, 70, 130)), "water_cannons"),
    (10, "caterpie", "绿毛虫", "Bug", ((120, 200, 50), (60, 130, 20)), "red_horn"),
    (11, "metapod", "铁甲蛹", "Bug", ((90, 170, 40), (40, 100, 10)), "crescent_shell"),
    (12, "butterfree", "巴大蝶", "Bug/Flying", ((140, 120, 200), (70, 50, 130)), "butterfly_wings"),
    (13, "weedle", "独角虫", "Bug/Poison", ((220, 160, 60), (140, 90, 20)), "stinger_horn"),
    (14, "kakuna", "铁壳蛹", "Bug/Poison", ((230, 190, 40), (150, 110, 10)), "yellow_cocoon"),
    (15, "beedrill", "大针蜂", "Bug/Poison", ((240, 210, 30), (170, 130, 0)), "twin_stingers"),
    (16, "pidgey", "波波", "Normal/Flying", ((200, 150, 100), (130, 90, 50)), "feather_crest"),
    (17, "pidgeotto", "比比鸟", "Normal/Flying", ((210, 130, 80), (140, 70, 30)), "red_plume"),
    (18, "pidgeot", "大比鸟", "Normal/Flying", ((230, 170, 60), (160, 100, 20)), "long_plume"),
    (19, "rattata", "小拉达", "Normal", ((150, 100, 180), (90, 50, 120)), "fangs"),
    (20, "raticate", "拉达", "Normal", ((190, 140, 80), (120, 80, 30)), "big_incisors"),
    (21, "spearow", "烈雀", "Normal/Flying", ((180, 90, 60), (110, 40, 20)), "sharp_beak"),
    (22, "fearow", "大嘴雀", "Normal/Flying", ((190, 110, 50), (120, 60, 10)), "long_beak"),
    (23, "ekans", "阿柏蛇", "Poison", ((160, 90, 190), (90, 40, 120)), "snake_coil"),
    (24, "arbok", "阿柏怪", "Poison", ((140, 70, 170), (70, 30, 100)), "cobra_hood"),
    (25, "pikachu", "皮卡丘", "Electric", ((255, 210, 40), (220, 150, 0)), "lightning_ears"),
    (26, "raichu", "雷丘", "Electric", ((240, 140, 30), (160, 70, 0)), "thunder_tail"),
    (27, "sandshrew", "穿山鼠", "Ground", ((220, 190, 100), (150, 120, 40)), "brick_scale"),
    (28, "sandslash", "穿山王", "Ground", ((200, 150, 60), (130, 90, 20)), "quills"),
    (29, "nidoran-f", "尼多兰", "Poison", ((130, 180, 220), (60, 110, 160)), "blue_spikes"),
    (30, "nidorina", "尼多娜", "Poison", ((110, 160, 210), (40, 90, 140)), "blue_horns"),
    (31, "nidoqueen", "尼多后", "Poison/Ground", ((80, 130, 190), (30, 70, 120)), "queen_armor"),
    (32, "nidoran-m", "尼多朗", "Poison", ((180, 120, 200), (110, 50, 130)), "purple_spikes"),
    (33, "nidorino", "尼多力诺", "Poison", ((160, 90, 180), (90, 30, 110)), "horn_spike"),
    (34, "nidoking", "尼多王", "Poison/Ground", ((130, 50, 160), (70, 20, 100)), "king_crown_horn"),
    (35, "clefairy", "皮皮", "Fairy", ((255, 180, 200), (200, 110, 140)), "fairy_curl"),
    (36, "clefable", "皮可西", "Fairy", ((245, 160, 185), (190, 90, 120)), "fairy_wings"),
    (37, "vulpix", "六尾", "Fire", ((230, 110, 50), (160, 50, 10)), "six_tails"),
    (38, "ninetales", "九尾", "Fire", ((245, 225, 140), (190, 160, 60)), "nine_tails"),
    (39, "jigglypuff", "胖丁", "Normal/Fairy", ((255, 170, 195), (210, 90, 130)), "singing_curl"),
    (40, "wigglytuff", "胖可丁", "Normal/Fairy", ((245, 150, 180), (190, 80, 115)), "rabbit_ears"),
    (41, "zubat", "超音蝠", "Poison/Flying", ((70, 110, 190), (30, 50, 120)), "bat_wings"),
    (42, "golbat", "大嘴蝠", "Poison/Flying", ((60, 95, 175), (20, 40, 100)), "wide_jaw"),
    (43, "oddish", "走路草", "Grass/Poison", ((60, 90, 160), (20, 40, 100)), "head_leaves"),
    (44, "gloom", "臭臭花", "Grass/Poison", ((70, 100, 150), (30, 50, 90)), "drool_flower"),
    (45, "vileplume", "霸王花", "Grass/Poison", ((210, 60, 70), (140, 20, 30)), "giant_red_flower"),
    (46, "paras", "派拉斯", "Bug/Grass", ((240, 120, 50), (170, 60, 10)), "twin_mushrooms"),
    (47, "parasect", "派拉斯特", "Bug/Grass", ((220, 50, 40), (150, 20, 10)), "giant_mushroom"),
    (48, "venonat", "毛球", "Bug/Poison", ((140, 80, 170), (70, 30, 100)), "fuzzy_red_eyes"),
    (49, "venomoth", "摩鲁蛾", "Bug/Poison", ((170, 130, 200), (100, 60, 140)), "moth_wings"),
    (50, "diglett", "地地鼠", "Ground", ((160, 100, 60), (100, 50, 20)), "mole_mound"),
    (51, "dugtrio", "三圣鸟/三地鼠", "Ground", ((140, 85, 45), (80, 40, 10)), "triple_moles"),
    (52, "meowth", "喵喵", "Normal", ((245, 230, 170), (190, 170, 100)), "gold_coin"),
    (53, "persian", "猫老大", "Normal", ((240, 220, 160), (180, 150, 80)), "ruby_forehead"),
    (54, "psyduck", "可达鸭", "Water", ((245, 210, 70), (190, 150, 20)), "headache_claws"),
    (55, "golduck", "哥达鸭", "Water", ((60, 140, 220), (20, 80, 150)), "gem_forehead"),
    (56, "mankey", "猴怪", "Fighting", ((220, 190, 150), (160, 120, 80)), "pig_nose"),
    (57, "primeape", "火暴猴", "Fighting", ((210, 170, 130), (140, 90, 50)), "angry_veins"),
    (58, "growlithe", "卡蒂狗", "Fire", ((240, 120, 40), (170, 60, 10)), "tiger_stripes"),
    (59, "arcanine", "风速狗", "Fire", ((230, 130, 30), (160, 70, 0)), "fluffy_mane"),
    (60, "poliwag", "蝌蚪巴", "Water", ((70, 130, 220), (20, 70, 150)), "swirl_belly"),
    (61, "poliwhirl", "蚊香君", "Water", ((50, 110, 200), (10, 50, 130)), "gloves_swirl"),
    (62, "poliwrath", "蚊香泳士", "Water/Fighting", ((30, 80, 170), (5, 40, 100)), "muscle_swirl"),
    (63, "abra", "凯西", "Psychic", ((230, 190, 80), (160, 120, 20)), "armor_shoulder"),
    (64, "kadabra", "勇基拉", "Psychic", ((220, 170, 60), (140, 100, 10)), "silver_spoon"),
    (65, "alakazam", "胡地", "Psychic", ((210, 150, 40), (130, 80, 0)), "twin_spoons"),
    (66, "machop", "腕力", "Fighting", ((150, 170, 180), (90, 100, 110)), "three_ridges"),
    (67, "machoke", "豪力", "Fighting", ((130, 120, 160), (70, 60, 100)), "champion_belt"),
    (68, "machamp", "怪力", "Fighting", ((110, 140, 160), (50, 80, 100)), "four_arms"),
    (69, "bellsprout", "喇叭芽", "Grass/Poison", ((220, 210, 80), (150, 140, 20)), "yellow_bell"),
    (70, "weepinbell", "口呆花", "Grass/Poison", ((200, 200, 60), (130, 130, 10)), "pitcher_mouth"),
    (71, "victreebel", "大食花", "Grass/Poison", ((150, 190, 60), (80, 120, 10)), "vine_hook"),
    (72, "tentacool", "玛瑙水母", "Water/Poison", ((60, 120, 190), (20, 60, 130)), "red_gems"),
    (73, "tentacruel", "毒刺水母", "Water/Poison", ((40, 90, 160), (10, 40, 100)), "tentacles_gems"),
    (74, "geodude", "小拳石", "Rock/Ground", ((160, 150, 140), (90, 80, 70)), "rock_fists"),
    (75, "graveler", "隆隆石", "Rock/Ground", ((140, 130, 120), (70, 60, 50)), "boulder_arms"),
    (76, "golem", "隆隆岩", "Rock/Ground", ((150, 120, 80), (90, 60, 30)), "boulder_shell"),
    (77, "ponyta", "小火马", "Fire", ((245, 235, 200), (190, 140, 80)), "fire_mane"),
    (78, "rapidash", "烈焰马", "Fire", ((255, 80, 40), (200, 20, 10)), "fiery_horn"),
    (79, "slowpoke", "呆呆兽", "Water/Psychic", ((255, 160, 185), (200, 90, 120)), "dopey_tail"),
    (80, "slowbro", "呆壳兽", "Water/Psychic", ((245, 140, 170), (180, 70, 100)), "shellder_tail"),
    (81, "magnemite", "小磁怪", "Electric/Steel", ((170, 180, 195), (100, 110, 125)), "magnets_eye"),
    (82, "magneton", "三合一磁怪", "Electric/Steel", ((150, 160, 180), (80, 90, 110)), "triple_magnets"),
    (83, "farfetchd", "大葱鸭", "Normal/Flying", ((160, 120, 80), (90, 60, 30)), "green_leek"),
    (84, "doduo", "嘟嘟", "Normal/Flying", ((180, 130, 80), (110, 70, 30)), "twin_heads"),
    (85, "dodrio", "嘟嘟利", "Normal/Flying", ((170, 110, 60), (100, 50, 20)), "triple_heads"),
    (86, "seel", "小海狮", "Water", ((235, 240, 245), (170, 185, 200)), "horn_tongue"),
    (87, "dewgong", "白海狮", "Water/Ice", ((220, 235, 245), (150, 175, 200)), "tail_fin"),
    (88, "grimer", "臭泥", "Poison", ((150, 90, 170), (80, 30, 100)), "purple_slime"),
    (89, "muk", "臭臭泥", "Poison", ((130, 70, 150), (60, 20, 80)), "giant_slime"),
    (90, "shellder", "大舌贝", "Water", ((140, 90, 180), (70, 30, 110)), "clam_tongue"),
    (91, "cloyster", "刺甲贝", "Water/Ice", ((100, 60, 140), (40, 10, 70)), "spiky_shell"),
    (92, "gastly", "鬼斯", "Ghost/Poison", ((90, 50, 120), (30, 10, 50)), "purple_gas"),
    (93, "haunter", "鬼斯通", "Ghost/Poison", ((120, 60, 150), (50, 15, 80)), "claw_hands"),
    (94, "gengar", "耿鬼", "Ghost/Poison", ((100, 40, 130), (45, 10, 70)), "red_eyes_spikes"),
    (95, "onix", "大岩蛇", "Rock/Ground", ((140, 145, 150), (70, 75, 80)), "rock_chain"),
    (96, "drowzee", "催眠貘", "Psychic", ((230, 180, 50), (150, 110, 10)), "trunk_snout"),
    (97, "hypno", "引梦貘人", "Psychic", ((220, 160, 30), (140, 90, 0)), "pendulum"),
    (98, "krabby", "大钳蟹", "Water", ((230, 80, 50), (160, 30, 10)), "crab_pincer"),
    (99, "kingler", "巨钳蟹", "Water", ((220, 60, 40), (140, 20, 10)), "giant_pincer"),
    (100, "voltorb", "霹雳电球", "Electric", ((230, 50, 50), (160, 20, 20)), "red_white_ball"),
    (101, "electrode", "顽皮雷弹", "Electric", ((240, 240, 240), (170, 170, 170)), "inverted_ball"),
    (102, "exeggcute", "蛋蛋", "Grass/Psychic", ((245, 170, 190), (180, 100, 120)), "six_eggs"),
    (103, "exeggutor", "椰蛋树", "Grass/Psychic", ((120, 180, 60), (60, 110, 10)), "palm_heads"),
    (104, "cubone", "卡拉卡拉", "Ground", ((180, 130, 80), (110, 70, 30)), "skull_bone"),
    (105, "marowak", "嘎啦嘎啦", "Ground", ((160, 110, 60), (90, 50, 10)), "bone_club"),
    (106, "hitmonlee", "飞泽郎/飞栗郎", "Fighting", ((190, 140, 90), (120, 80, 40)), "spring_legs"),
    (107, "hitmonchan", "快拳郎", "Fighting", ((180, 120, 100), (110, 60, 40)), "boxing_gloves"),
    (108, "lickitung", "大舌头", "Normal", ((255, 150, 175), (200, 80, 110)), "huge_tongue"),
    (109, "koffing", "瓦斯弹", "Poison", ((140, 90, 160), (70, 30, 90)), "skull_gas"),
    (110, "weezing", "双弹瓦斯", "Poison", ((120, 70, 140), (50, 20, 70)), "twin_gas"),
    (111, "rhyhorn", "独角犀牛", "Ground/Rock", ((140, 145, 150), (70, 75, 80)), "rhino_horn"),
    (112, "rhydon", "钻角犀兽", "Ground/Rock", ((120, 125, 130), (50, 55, 60)), "drill_horn"),
    (113, "chansey", "吉利蛋", "Normal", ((255, 170, 190), (200, 100, 120)), "egg_pouch"),
    (114, "tangela", "蔓藤怪", "Grass", ((50, 110, 190), (20, 60, 130)), "blue_vines"),
    (115, "kangaskhan", "袋兽", "Normal", ((150, 110, 70), (80, 50, 20)), "pouch_baby"),
    (116, "horsea", "墨海马", "Water", ((80, 170, 220), (30, 100, 150)), "seahorse_tail"),
    (117, "seadra", "海刺龙", "Water", ((60, 140, 200), (10, 70, 130)), "sharp_fins"),
    (118, "goldeen", "角金鱼", "Water", ((245, 235, 220), (190, 120, 40)), "horn_fish"),
    (119, "seaking", "金鱼王", "Water", ((235, 100, 40), (160, 40, 10)), "drill_fin_horn"),
    (120, "staryu", "海星星", "Water", ((190, 130, 70), (120, 70, 20)), "star_gem"),
    (121, "starmie", "宝石海星", "Water/Psychic", ((140, 80, 180), (70, 20, 110)), "jewel_star"),
    (122, "mr-mime", "魔墙人偶", "Psychic/Fairy", ((240, 100, 160), (160, 40, 100)), "barrier_hands"),
    (123, "scyther", "飞天螳螂", "Bug/Flying", ((100, 190, 70), (40, 120, 20)), "scythe_blades"),
    (124, "jynx", "迷唇姐", "Ice/Psychic", ((180, 50, 90), (100, 10, 40)), "blonde_hair"),
    (125, "electabuzz", "电击兽", "Electric", ((255, 210, 30), (200, 150, 0)), "black_stripes"),
    (126, "magmar", "鸭嘴火兽", "Fire", ((240, 90, 30), (170, 30, 0)), "flame_head"),
    (127, "pinsir", "凯罗斯", "Bug", ((160, 110, 70), (90, 50, 20)), "horned_pincers"),
    (128, "tauros", "肯泰罗", "Normal", ((190, 130, 60), (120, 70, 10)), "three_tails"),
    (129, "magikarp", "鲤鱼王", "Water", ((240, 90, 40), (170, 30, 10)), "fish_whiskers"),
    (130, "gyarados", "暴鲤龙", "Water/Flying", ((40, 120, 210), (10, 60, 140)), "sea_dragon_crest"),
    (131, "lapras", "乘龙", "Water/Ice", ((70, 140, 210), (20, 70, 140)), "spiky_shell_horn"),
    (132, "ditto", "百变怪", "Normal", ((180, 130, 190), (110, 70, 120)), "blob_face"),
    (133, "eevee", "伊布", "Normal", ((210, 150, 90), (140, 80, 40)), "fluffy_collar"),
    (134, "vaporeon", "水伊布", "Water", ((60, 160, 210), (10, 90, 140)), "mermaid_fin"),
    (135, "jolteon", "雷伊布", "Electric", ((245, 220, 40), (180, 150, 0)), "spiky_fur"),
    (136, "flareon", "火伊布", "Fire", ((235, 90, 40), (160, 30, 10)), "fluffy_flame"),
    (137, "porygon", "多边兽", "Normal", ((230, 80, 110), (40, 130, 200)), "origami_poly"),
    (138, "omanyte", "菊石兽", "Rock/Water", ((210, 180, 140), (140, 110, 70)), "spiral_shell"),
    (139, "omastar", "多刺菊石兽", "Rock/Water", ((190, 160, 120), (120, 90, 50)), "spiky_spiral"),
    (140, "kabuto", "化石盔", "Rock/Water", ((150, 100, 60), (90, 50, 20)), "dome_eyes"),
    (141, "kabutops", "镰刀盔", "Rock/Water", ((140, 90, 50), (80, 40, 10)), "sickle_blades"),
    (142, "aerodactyl", "化石翼龙", "Rock/Flying", ((160, 140, 180), (90, 70, 110)), "pterodactyl_wings"),
    (143, "snorlax", "卡比兽", "Normal", ((40, 90, 110), (15, 45, 60)), "sleeping_teal"),
    (144, "articuno", "急冻鸟", "Ice/Flying", ((100, 190, 245), (30, 110, 170)), "ice_crown_tail"),
    (145, "zapdos", "闪电鸟", "Electric/Flying", ((255, 210, 20), (190, 140, 0)), "spiky_zap_wings"),
    (146, "moltres", "火焰鸟", "Fire/Flying", ((255, 110, 30), (200, 40, 10)), "flame_wings"),
    (147, "dratini", "迷你龙", "Dragon", ((90, 160, 230), (30, 90, 160)), "blue_snake_orb"),
    (148, "dragonair", "哈克龙", "Dragon", ((70, 140, 220), (20, 70, 150)), "winged_ears_orb"),
    (149, "dragonite", "快龙", "Dragon", ((240, 160, 50), (170, 100, 10)), "dragon_antennae"),
    (150, "mewtwo", "超梦", "Psychic", ((130, 70, 210), (70, 20, 130)), "psystrike_orb"),
    (151, "mew", "梦幻", "Psychic", ((255, 175, 205), (210, 90, 140)), "cute_mew_tail")
]

def render_dex_icon(dex_num, name, name_zh, type_str, bg_colors, feature_motif):
    img = Image.new("RGBA", (RENDER_SIZE, RENDER_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = RENDER_SIZE / 2, RENDER_SIZE / 2
    r = RENDER_SIZE * 0.415 # Consistent safety margin (~8.6px in 108px)

    # 1. Background Badge Gradient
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
                img.putpixel((x, y), (rc, gc, bc, max(0, min(255, alpha))))

    # 2. Inner Ring Rim Highlight
    draw.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], outline=(255, 255, 255, 60), width=6)

    # 3. Pokédex Number Label Badge (Top Arc)
    num_str = f"#{dex_num:03d}"
    draw.rounded_rectangle([cx - 55, cy - r + 15, cx + 55, cy - r + 55], radius=10, fill=(0, 0, 0, 140), outline=(255, 255, 255, 180), width=3)

    # 4. Feature Motif Centerpiece
    motif_color = (255, 255, 255, 230)

    # Render distinct stylized geometry based on feature_motif
    if "flame" in feature_motif or "fire" in feature_motif:
        draw.polygon([(cx - 70, cy + 80), (cx - 20, cy - 80), (cx + 20, cy - 20), (cx + 70, cy - 90), (cx + 50, cy + 80)], fill=(255, 215, 0, 240))
    elif "wings" in feature_motif or "dragon" in feature_motif or "feather" in feature_motif:
        draw.polygon([(cx - 130, cy - 40), (cx - 40, cy + 40), (cx - 70, cy + 90)], fill=motif_color)
        draw.polygon([(cx + 130, cy - 40), (cx + 40, cy + 40), (cx + 70, cy + 90)], fill=motif_color)
        draw.ellipse([cx - 45, cy - 30, cx + 45, cy + 60], fill=motif_color)
    elif "water" in feature_motif or "turtle" in feature_motif or "sea" in feature_motif:
        draw.ellipse([cx - 85, cy - 60, cx + 85, cy + 90], fill=(255, 255, 255, 240), outline=(0, 100, 180, 255), width=10)
        draw.ellipse([cx - 50, cy - 30, cx + 50, cy + 60], fill=(90, 200, 250, 240))
    elif "lightning" in feature_motif or "thunder" in feature_motif or "zap" in feature_motif:
        pts = [(cx - 20, cy - 100), (cx + 50, cy - 100), (cx + 10, cy - 20), (cx + 60, cy - 20), (cx - 40, cy + 100), (cx - 10, cy + 20), (cx - 50, cy + 20)]
        draw.polygon(pts, fill=(255, 235, 50, 255), outline=(255, 255, 255, 255), width=6)
    elif "flower" in feature_motif or "bud" in feature_motif or "bulb" in feature_motif or "leaf" in feature_motif or "leaves" in feature_motif:
        for angle in range(0, 360, 72):
            rad = math.radians(angle)
            lx = cx + 65 * math.cos(rad)
            ly = cy + 10 + 65 * math.sin(rad)
            draw.ellipse([lx - 35, ly - 35, lx + 35, ly + 35], fill=(255, 235, 100, 230))
        draw.ellipse([cx - 40, cy - 30, cx + 40, cy + 50], fill=(255, 100, 140, 255))
    elif "horn" in feature_motif or "spikes" in feature_motif or "quills" in feature_motif:
        draw.polygon([(cx, cy - 110), (cx + 45, cy + 60), (cx - 45, cy + 60)], fill=(255, 255, 255, 240))
        draw.ellipse([cx - 60, cy, cx + 60, cy + 90], fill=(220, 220, 230, 240))
    elif "star" in feature_motif or "gem" in feature_motif or "jewel" in feature_motif:
        s = 75
        draw.polygon([(cx, cy - s), (cx + s*0.4, cy - s*0.3), (cx + s, cy), (cx + s*0.4, cy + s*0.3),
                       (cx, cy + s), (cx - s*0.4, cy + s*0.3), (cx - s, cy), (cx - s*0.4, cy - s*0.3)], fill=(255, 220, 50, 255))
        draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(255, 50, 80, 255))
    else:
        # Standard Cute Pokémon Face & Ears Silhouette Motif
        draw.ellipse([cx - 100, cy - 110, cx - 30, cy + 10], fill=motif_color)
        draw.ellipse([cx + 30, cy - 110, cx + 100, cy + 10], fill=motif_color)
        draw.ellipse([cx - 75, cy - 40, cx + 75, cy + 85], fill=motif_color)

    # Downsample from 432 to 108
    final_img = img.resize((TARGET_SIZE, TARGET_SIZE), resample=Image.Resampling.LANCZOS)
    return final_img

def generate_all_151():
    print("🎨 开始生成关都地区全套 151 宝可梦角色图鉴图标...")
    DEX_DIR.mkdir(parents=True, exist_ok=True)

    for entry in POKEDEX_151:
        dex_num, name_en, name_zh, type_str, bg_colors, feature = entry
        filename = f"{dex_num:03d}-{name_en}.png"
        filepath = DEX_DIR / filename

        img = render_dex_icon(dex_num, name_en, name_zh, type_str, bg_colors, feature)
        img.save(filepath, "PNG", optimize=True)

        # 同时产出仅用编号命名的兼容链接文件 001.png
        num_filename = f"{dex_num:03d}.png"
        num_filepath = DEX_DIR / num_filename
        img.save(num_filepath, "PNG", optimize=True)

    print(f"✨ 成功产出 {len(POKEDEX_151) * 2} 个图鉴图标文件 (包含 001-bulbasaur.png 和 001.png 兼容模式)！")

if __name__ == "__main__":
    generate_all_151()
