#!/usr/bin/env python3
"""
process_poke_source.py
将 source/ 目录中的 AI 生成原图（Grok / Midjourney / SD）
处理为 Surge 规范 108×108 RGBA PNG，输出到 icons/poke/。

处理步骤：
1. 抠图去除白色背景 → RGBA
2. 按 alpha bbox 裁剪主体
3. 重采样并居中到 108×108，保留 6px 安全边距
4. 更新 catalog/poke.json 与 catalog/index.json
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import quote

from PIL import Image

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = WORKSPACE_DIR / "source"
POKE_DIR = WORKSPACE_DIR / "icons" / "poke"
CATALOG_DIR = WORKSPACE_DIR / "catalog"

TARGET_SIZE = 108
PADDING = 6
BG_THRESHOLD = 240
SOFT_THRESHOLD = 220

GITHUB_USER = "your-github-username"
REPO_NAME = "poke-surge-icons"
BRANCH = "main"
RAW_BASE = f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO_NAME}/{BRANCH}"
CDN_BASE = f"https://cdn.jsdelivr.net/gh/{GITHUB_USER}/{REPO_NAME}@{BRANCH}"

# rank -> (id, name_zh, dex)
POPULAR_META: dict[int, tuple[str, str, int]] = {
    1: ("greninja", "甲贺忍蛙", 658),
    2: ("lucario", "路卡利欧", 448),
    3: ("mimikyu", "谜拟丘", 778),
    4: ("charizard", "喷火龙", 6),
    5: ("umbreon", "月亮伊布", 197),
    6: ("sylveon", "仙子伊布", 700),
    7: ("garchomp", "烈咬陆鲨", 445),
    8: ("rayquaza", "烈空坐", 384),
    9: ("gardevoir", "沙奈朵", 282),
    10: ("gengar", "耿鬼", 94),
    11: ("dragapult", "多龙巴鲁托", 887),
    12: ("tyranitar", "班基拉斯", 248),
    13: ("bulbasaur", "妙蛙种子", 1),
    14: ("toxtricity", "颤弦蝾螈", 849),
    15: ("lugia", "洛奇亚", 249),
    16: ("rowlet", "木木枭", 722),
    17: ("aegislash", "坚盾剑怪", 681),
    18: ("chandelure", "水晶灯火灵", 609),
    19: ("pikachu", "皮卡丘", 25),
    20: ("eevee", "伊布", 133),
    21: ("luxray", "伦琴猫", 405),
    22: ("decidueye", "狙射树枭", 724),
    23: ("zoroark", "索罗亚克", 571),
    24: ("lycanroc", "鬃岩狼人", 745),
    25: ("corviknight", "钢铠鸦", 823),
    26: ("flygon", "沙漠蜻蜓", 330),
    27: ("hydreigon", "三首恶龙", 635),
    28: ("sceptile", "蜥蜴王", 254),
    29: ("blaziken", "火焰鸡", 257),
    30: ("snom", "雪吞虫", 872),
    31: ("squirtle", "杰尼龟", 7),
    32: ("charmander", "小火龙", 4),
    33: ("snorlax", "卡比兽", 143),
    34: ("dragonite", "快龙", 149),
    35: ("mewtwo", "超梦", 150),
    36: ("mew", "梦幻", 151),
    37: ("blastoise", "水箭龟", 9),
    38: ("vaporeon", "水伊布", 134),
    39: ("jolteon", "雷伊布", 135),
    40: ("flareon", "火伊布", 136),
    41: ("espeon", "太阳伊布", 196),
    42: ("glaceon", "冰伊布", 471),
    43: ("leafeon", "叶伊布", 470),
    44: ("tinkaton", "巨锻匠", 959),
    45: ("meowscarada", "魔幻假面喵", 908),
    46: ("koraidon", "故勒顿", 1007),
    47: ("miraidon", "密勒顿", 1008),
    48: ("cinderace", "闪焰王牌", 815),
    49: ("incineroar", "炽焰咆哮虎", 727),
    50: ("infernape", "烈焰猴", 392),
}

ID_TO_RANK = {meta[0]: rank for rank, meta in POPULAR_META.items()}

FILENAME_RE = re.compile(
    r"^(?:(?P<rank>\d{1,2})[-_])?(?P<key>.+?)(?:[-_].*)?\.(?:png|jpe?g|webp)$",
    re.IGNORECASE,
)

# Chinese name -> rank
NAME_TO_RANK = {meta[1]: rank for rank, meta in POPULAR_META.items()}


def make_icon_transparent(img: Image.Image, bg_color_threshold: int = BG_THRESHOLD) -> Image.Image:
    """Remove near-white background and fit into 108×108 with padding."""
    img = img.convert("RGBA")
    pixels = list(img.getdata())
    new_data = []

    for r, g, b, a in pixels:
        if r > bg_color_threshold and g > bg_color_threshold and b > bg_color_threshold:
            new_data.append((255, 255, 255, 0))
        elif r > SOFT_THRESHOLD and g > SOFT_THRESHOLD and b > SOFT_THRESHOLD:
            avg = (r + g + b) / 3.0
            alpha = int(255 * (255 - avg) / (255 - SOFT_THRESHOLD))
            new_data.append((r, g, b, max(0, min(255, alpha))))
        else:
            new_data.append((r, g, b, a if a < 255 else 255))

    img.putdata(new_data)
    bbox = img.getchannel("A").getbbox()
    cropped = img.crop(bbox) if bbox else img

    inner_max = TARGET_SIZE - PADDING * 2
    c_w, c_h = cropped.size
    scale = min(inner_max / max(c_w, 1), inner_max / max(c_h, 1))
    new_w = max(1, int(c_w * scale))
    new_h = max(1, int(c_h * scale))

    scaled = cropped.resize((new_w, new_h), resample=Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (TARGET_SIZE, TARGET_SIZE), (0, 0, 0, 0))
    canvas.paste(scaled, ((TARGET_SIZE - new_w) // 2, (TARGET_SIZE - new_h) // 2), scaled)
    return canvas


def resolve_meta(path: Path) -> tuple[int, str, str, int] | None:
    """Return (rank, id, name_zh, dex) from filename, or None."""
    m = FILENAME_RE.match(path.name)
    if not m:
        return None

    key = m.group("key")
    rank_raw = m.group("rank")
    key_l = key.lower()

    # pure Chinese name or Chinese after rank strip
    if key in NAME_TO_RANK:
        rank = NAME_TO_RANK[key]
        pid, name_zh, dex = POPULAR_META[rank]
        return rank, pid, name_zh, dex

    # English id
    if key_l in ID_TO_RANK:
        rank = ID_TO_RANK[key_l]
        pid, name_zh, dex = POPULAR_META[rank]
        return rank, pid, name_zh, dex

    if rank_raw:
        rank = int(rank_raw)
        if rank in POPULAR_META:
            pid, name_zh, dex = POPULAR_META[rank]
            return rank, pid, name_zh, dex

    return None


def write_catalog(items: list[dict]) -> None:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    items_sorted = sorted(items, key=lambda x: x["rank"])
    poke_catalog = {"total": len(items_sorted), "style": "poke", "items": items_sorted}
    (CATALOG_DIR / "poke.json").write_text(
        json.dumps(poke_catalog, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    index_path = CATALOG_DIR / "index.json"
    if index_path.exists():
        index_data = json.loads(index_path.read_text(encoding="utf-8"))
    else:
        index_data = {"styles": [], "icons": {}}

    styles = list(index_data.get("styles") or [])
    if "poke" not in styles:
        styles.append("poke")
    index_data["styles"] = styles
    index_data["poke"] = {
        "total": len(items_sorted),
        "path": "icons/poke",
        "description": "Top 50 极简圆徽章（Orz-3 / flat vector）",
    }
    index_path.write_text(
        json.dumps(index_data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def process() -> None:
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    POKE_DIR.mkdir(parents=True, exist_ok=True)

    sources = sorted(
        [
            p
            for p in SOURCE_DIR.iterdir()
            if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
        ]
    )

    if not sources:
        print(f"⚠️  source/ 目录为空：{SOURCE_DIR}")
        print("   请将 AI 生成的图片放入 source/ 后重试。")
        print("   或运行程序化生成：./venv/bin/python scripts/generate_poke_flat_badges.py")
        return

    print(f"🎨 处理 source/ → icons/poke/ （共 {len(sources)} 张）…")
    catalog_items: list[dict] = []
    # Keep existing poke icons not overwritten this run
    existing = {p.name: p for p in POKE_DIR.glob("*.png")}

    for src in sources:
        meta = resolve_meta(src)
        if meta is None:
            print(f"  ↷ 跳过无法识别的文件名: {src.name}")
            continue

        rank, pid, name_zh, dex = meta
        out_name = f"{name_zh}.png"
        out_path = POKE_DIR / out_name

        with Image.open(src) as im:
            icon = make_icon_transparent(im)
            icon.save(out_path, "PNG", optimize=True)

        size_kb = out_path.stat().st_size / 1024
        flag = " ⚠️ >30KB" if size_kb >= 30 else ""
        print(f"  ✓ {out_name}  ({size_kb:.1f} KB){flag}")

        rel = f"icons/poke/{out_name}"
        rel_enc = "/".join(quote(seg) for seg in rel.split("/"))
        catalog_items.append(
            {
                "rank": rank,
                "id": pid,
                "name": name_zh,
                "dex": dex,
                "file": out_name,
                "path": rel,
                "raw_url": f"{RAW_BASE}/{rel_enc}",
                "cdn_url": f"{CDN_BASE}/{rel_enc}",
            }
        )
        existing.pop(out_name, None)

    # Merge untouched existing icons into catalog
    for name, path in existing.items():
        stem = Path(name).stem
        meta = None
        # pure Chinese: 甲贺忍蛙.png
        if stem in NAME_TO_RANK:
            rank = NAME_TO_RANK[stem]
            pid, name_zh, dex = POPULAR_META[rank]
            meta = (rank, pid, name_zh, dex)
        else:
            m = re.match(r"^(\d{2})-(.+)$", stem)
            if m:
                rank = int(m.group(1))
                name_part = m.group(2)
                if rank in POPULAR_META:
                    pid, name_zh, dex = POPULAR_META[rank]
                    meta = (rank, pid, name_zh, dex)
                elif name_part in NAME_TO_RANK:
                    rank = NAME_TO_RANK[name_part]
                    pid, name_zh, dex = POPULAR_META[rank]
                    meta = (rank, pid, name_zh, dex)
                elif name_part.lower() in ID_TO_RANK:
                    rank = ID_TO_RANK[name_part.lower()]
                    pid, name_zh, dex = POPULAR_META[rank]
                    meta = (rank, pid, name_zh, dex)
            elif stem.lower() in ID_TO_RANK:
                rank = ID_TO_RANK[stem.lower()]
                pid, name_zh, dex = POPULAR_META[rank]
                meta = (rank, pid, name_zh, dex)
        if meta is None:
            continue
        rank, pid, name_zh, dex = meta
        rel = f"icons/poke/{name}"
        rel_enc = "/".join(quote(seg) for seg in rel.split("/"))
        catalog_items.append(
            {
                "rank": rank,
                "id": pid,
                "name": name_zh,
                "dex": dex,
                "file": name,
                "path": rel,
                "raw_url": f"{RAW_BASE}/{rel_enc}",
                "cdn_url": f"{CDN_BASE}/{rel_enc}",
            }
        )

    # de-dupe by rank (prefer newly processed)
    by_rank: dict[int, dict] = {}
    for item in sorted(catalog_items, key=lambda x: x["rank"]):
        by_rank[item["rank"]] = item

    write_catalog(list(by_rank.values()))
    print(f"✅ 完成：写入 {len(by_rank)} 条 catalog/poke.json")


if __name__ == "__main__":
    process()
