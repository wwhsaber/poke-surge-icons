#!/usr/bin/env python3
"""
build_catalog.py
自动扫描 icons/ 目录并生成：
- catalog/color.json
- catalog/badge.json
- catalog/index.json
"""

import json
from pathlib import Path

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
ICONS_DIR = WORKSPACE_DIR / "icons"
CATALOG_DIR = WORKSPACE_DIR / "catalog"

GITHUB_USER = "wwhsaber" # 可替换为用户部署后的 Repository
REPO_NAME = "poke-surge-icons"
BRANCH = "main"

RAW_BASE_URL = f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO_NAME}/{BRANCH}"
JSDELIVR_BASE_URL = f"https://cdn.jsdelivr.net/gh/{GITHUB_USER}/{REPO_NAME}@{BRANCH}"

SEMANTIC_METADATA = {
    "global.png": {"name": "全局代理", "pokemon": "Arceus (阿尔宙斯)", "description": "接管全部流量或全局规则", "category": "core"},
    "proxy.png": {"name": "代理入口", "pokemon": "Hoopa (胡帕)", "description": "默认代理与主节点选择", "category": "core"},
    "direct.png": {"name": "直接连接", "pokemon": "Pikachu (皮卡丘)", "description": "直连/局域网 bypass 规则", "category": "core"},
    "auto.png": {"name": "自动选择", "pokemon": "Rotom (洛托姆)", "description": "自动测速与最优节点选择", "category": "core"},
    "manual.png": {"name": "手动选择", "pokemon": "Eevee (伊布)", "description": "手动切换多种备份节点", "category": "core"},
    "speedtest.png": {"name": "延迟测试", "pokemon": "Rapidash (烈焰马)", "description": "低延迟与极速测试组", "category": "tool"},
    "reject.png": {"name": "拒绝连接", "pokemon": "Snorlax (卡比兽)", "description": "规则拦截与丢弃数据包", "category": "security"},
    "adblock.png": {"name": "广告拦截", "pokemon": "Mr. Mime (魔墙人偶)", "description": "广告与恶意追踪屏障", "category": "security"},
    "ai.png": {"name": "AI 服务", "pokemon": "Mewtwo (超梦)", "description": "ChatGPT, Claude 等 AI 节点", "category": "service"},
    "streaming.png": {"name": "流媒体", "pokemon": "Jigglypuff (胖丁)", "description": "YouTube, Netflix, Disney+ 等", "category": "media"},
    "game.png": {"name": "游戏节点", "pokemon": "Lucario (路卡利欧)", "description": "Steam, Switch, PSN 加速", "category": "game"},
    "final.png": {"name": "最终规则", "pokemon": "Master Ball (大师球)", "description": "MATCH / FINAL 漏网之鱼兜底", "category": "core"}
}

def build():
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)

    categories = ["color", "badge", "dex"]
    index_data = {"styles": categories, "icons": {}}

    for style in categories:
        style_dir = ICONS_DIR / style
        catalog_items = []

        if style_dir.exists():
            for png_file in sorted(style_dir.glob("*.png")):
                filename = png_file.name
                meta = SEMANTIC_METADATA.get(filename, {
                    "name": filename.replace(".png", "").capitalize(),
                    "pokemon": "Custom Pokémon",
                    "description": "自定义语义节点",
                    "category": "custom"
                })

                rel_path = f"icons/{style}/{filename}"
                raw_url = f"{RAW_BASE_URL}/{rel_path}"
                cdn_url = f"{JSDELIVR_BASE_URL}/{rel_path}"

                item = {
                    "id": filename.replace(".png", ""),
                    "file": filename,
                    "style": style,
                    "name": meta["name"],
                    "pokemon": meta["pokemon"],
                    "category": meta["category"],
                    "description": meta["description"],
                    "path": rel_path,
                    "raw_url": raw_url,
                    "cdn_url": cdn_url
                }
                catalog_items.append(item)

                if item["id"] not in index_data["icons"]:
                    index_data["icons"][item["id"]] = {
                        "name": meta["name"],
                        "pokemon": meta["pokemon"],
                        "category": meta["category"],
                        "description": meta["description"],
                        "styles": {}
                    }
                index_data["icons"][item["id"]]["styles"][style] = {
                    "path": rel_path,
                    "raw_url": raw_url,
                    "cdn_url": cdn_url
                }

        out_file = CATALOG_DIR / f"{style}.json"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump({"total": len(catalog_items), "items": catalog_items}, f, ensure_ascii=False, indent=2)
        print(f"✅ 已成功更新 {out_file.relative_to(WORKSPACE_DIR)} ({len(catalog_items)} 个图标)")

    index_out = CATALOG_DIR / "index.json"
    with open(index_out, "w", encoding="utf-8") as f:
        json.dump(index_data, f, ensure_ascii=False, indent=2)
    print(f"✅ 已成功更新 {index_out.relative_to(WORKSPACE_DIR)}")

if __name__ == "__main__":
    build()
