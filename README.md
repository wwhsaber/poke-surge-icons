# poke-surge-icons ⚡️

> 专为 **Surge**（及 Quantumult X / Loon 等客户端）打造的“宝可梦主题”语义化策略组图标库。

![poke-surge-icons Banner](preview/style-board.png)

## ✨ 特点

1. **语义解耦设计**：采用 `global.png`、`direct.png`、`auto.png` 等策略用途命名文件，配置引用后无需因替换具体角色而更改 Surge 配置文件。
2. **双视觉风格**：
   - `icons/color/`: 108×108 px 透明底，含浅色微描边，完美适配 macOS & iOS 明暗主题模式。
   - `icons/badge/`: 108×108 px 属性专属渐变徽章，深浅界面识别度极佳。
3. **标准规范**：严格遵循 108×108 px RGBA PNG 规格，四周保留 8~12px 安全留白，单张体积控制在 30 KB 以内。
4. **双源 CDN 支持**：提供 GitHub Raw 直链与 jsDelivr 加速 CDN 直链。

---

## ⚡️ Surge 使用方法

在 Surge 配置文件 (`.conf`) 的 `[Proxy Group]` 策略组中添加 `icon-url` 参数：

```ini
[Proxy Group]
# 1. 全局代理 (Arceus / 阿尔宙斯)
⚡️ 全局代理 = select, 🇭🇰 香港节点, 🇯🇵 日本节点, 🇺🇸 美国节点, icon-url=https://raw.githubusercontent.com/username/poke-surge-icons/main/icons/color/global.png

# 2. 自动选择 (Rotom / 洛托姆)
⚡️ 自动选择 = url-test, 🇭🇰 香港节点, 🇯🇵 日本节点, url=http://www.gstatic.com/generate_204, interval=300, icon-url=https://raw.githubusercontent.com/username/poke-surge-icons/main/icons/color/auto.png

# 3. 直接连接 (Pikachu / 皮卡丘)
⚡️ 直接连接 = select, DIRECT, icon-url=https://raw.githubusercontent.com/username/poke-surge-icons/main/icons/color/direct.png

# 4. 代理入口 (Hoopa / 胡帕)
⚡️ 节点选择 = select, ⚡️ 自动选择, 🇭🇰 香港节点, icon-url=https://raw.githubusercontent.com/username/poke-surge-icons/main/icons/color/proxy.png

# 5. AI 服务 (Mewtwo / 超梦)
🤖 AI 服务 = select, 🇺🇸 美国节点, 🇯🇵 日本节点, icon-url=https://raw.githubusercontent.com/username/poke-surge-icons/main/icons/color/ai.png
```

> **💡 CDN 加速备用链接**（使用 jsDelivr）：
> `https://cdn.jsdelivr.net/gh/username/poke-surge-icons@main/icons/color/global.png`

---

## 🎨 第一期 (v0.1) 语义映射一览表

| 文件名 | 策略用途 | 映射宝可梦 | Color 透明版 | Badge 徽章版 |
|---|---|---|---|---|
| `global.png` | 全局代理 | 阿尔宙斯 (Arceus) | `icons/color/global.png` | `icons/badge/global.png` |
| `proxy.png` | 代理入口 | 胡帕 (Hoopa) | `icons/color/proxy.png` | `icons/badge/proxy.png` |
| `direct.png` | 直连 / 局域网 | 皮卡丘 (Pikachu) | `icons/color/direct.png` | `icons/badge/direct.png` |
| `auto.png` | 自动选择 | 洛托姆 (Rotom) | `icons/color/auto.png` | `icons/badge/auto.png` |
| `manual.png` | 手动选择 | 伊布 (Eevee) | `icons/color/manual.png` | `icons/badge/manual.png` |
| `speedtest.png` | 延迟测试 | 烈焰马 (Rapidash) | `icons/color/speedtest.png` | `icons/badge/speedtest.png` |
| `reject.png` | 拒绝 / 拦截 | 卡比兽 (Snorlax) | `icons/color/reject.png` | `icons/badge/reject.png` |
| `adblock.png` | 广告拦截 | 魔墙人偶 (Mr. Mime) | `icons/color/adblock.png` | `icons/badge/adblock.png` |
| `ai.png` | AI 服务 | 超梦 (Mewtwo) | `icons/color/ai.png` | `icons/badge/ai.png` |
| `streaming.png` | 流媒体 | 胖丁 (Jigglypuff) | `icons/color/streaming.png` | `icons/badge/streaming.png` |
| `game.png` | 游戏节点 | 路卡利欧 (Lucario) | `icons/color/game.png` | `icons/badge/game.png` |
| `final.png` | 最终规则 | 大师球 (Master Ball) | `icons/color/final.png` | `icons/badge/final.png` |

---

## 🛠 开发与维护

```bash
# 校验所有图标尺寸与文件规格
python3 scripts/verify_icons.py

# 自动生成 catalog/ 索引 JSON
python3 scripts/build_catalog.py
```

---

## 📄 声明与许可

- 本项目遵循 [MIT License](LICENSE)。
- 宝可梦角色名称与原型版权归 任天堂、Game Freak 及 The Pokémon Company 所有。详见 [DISCLAIMER.md](DISCLAIMER.md)。
