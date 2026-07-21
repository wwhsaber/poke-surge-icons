# poke-surge-icons: Grok / Midjourney 提示词与图标生成规范指南

本指南专为 **Grok / Midjourney / Stable Diffusion** 设计，用于批量生成符合 **Surge / Quantumult X** 策略组图标规范的 **宝可梦极简圆徽章图标 (108 × 108 RGBA PNG)**。

> **Grok Build 说明**：当前 Imagine API 会对宝可梦角色触发内容审核。推荐路径：
> 1. 在 Grok 网页 / Midjourney / SD 中用本清单生成图 → 放入 `source/` → 运行后处理脚本；或
> 2. 直接使用程序化生成：`./venv/bin/python scripts/generate_poke_flat_badges.py`

---

## 📐 一、图标的核心视觉规范 (Core Specifications)

| 规范项目 | 标准要求 |
|---|---|
| **图像尺寸** | `108 × 108 px` 方形 |
| **文件格式** | `RGBA PNG` (外围 4 个角透明背景) |
| **文件大小** | 单个文件 `< 30 KB` (建议经过 PNG8 / TinyPNG 压缩) |
| **留白安全边距** | 徽章外圈距离图像边缘留出至少 `6 ~ 8 px` 留白 |
| **主体比例** | 宝可梦头部/面部居中放大，占据圆徽章面积的 `80% ~ 85%` |
| **徽章框样式** | 纯色/微渐变属性底盘 + **双重细白线/米色线环内边框 (Double Thin White Ring)** |
| **艺术画风** | 极简 Q 版矢量插画 (Minimalist 2D Chibi Flat Vector)、清晰描边、大瞳高光 |
| **输出目录** | AI 原图 → `source/`；成品 → `icons/poke/` |

---

## 🎨 二、Grok / Midjourney 通用 Master Prompt 模板

### 1. 结构公式 (Formula)
```text
[Subject Pokémon] cute face head avatar, centered inside a circular [Attribute Color] badge background, double thin white ring inner border, Orz-3 mini icon style, minimalist 2D flat vector art, bold clean lineart outline, glossy eyes, isolated on plain white background, 1:1 ratio, flat design, no gradients, vector logo aesthetic
```

### 2. 反向提示词 (Negative Prompt / `--no`)
```text
3d render, realistic, photographic, text, label, watermark, busy background, full body, shadow outside circle, square border
```

### 3. 命名约定
将生成文件命名为 `{rank:02d}-{id}.png` 或 `{rank:02d}-{id}.jpg` 放入 `source/`，例如：
- `01-greninja.png`
- `19-pikachu.jpg`

---

## 📋 三、全世代 Top 50 人气宝可梦 Grok 专用 Prompt 复制清单

直接复制以下 Prompt 给 Grok / Midjourney 即可生成（`--ar 1:1` 为 Midjourney 参数，Grok Imagine 请省略）：

### 01. 甲贺忍蛙 (Greninja)
> `Cute enlarged head avatar of Greninja, centered inside a circular deep blue badge background with double thin white ring border, pink tongue scarf wrapped around neck, yellow ninja ear points, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 02. 路卡利欧 (Lucario)
> `Cute enlarged head avatar of Lucario, centered inside a circular cobalt blue badge background with double thin white ring border, black eyes mask, twin black ears, red ruby eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 03. 谜拟丘 (Mimikyu)
> `Cute enlarged head avatar of Mimikyu cloth disguise, centered inside a circular cream yellow badge background with double thin white ring border, floppy black-tipped ears, drawn black eyes, pink cheek blush, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 04. 喷火龙 (Charizard)
> `Cute enlarged head avatar of Charizard dragon, centered inside a circular flame orange badge background with double thin white ring border, twin backward dragon horns, blue glossy eyes, white fangs, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 05. 月亮伊布 (Umbreon)
> `Cute enlarged head avatar of Umbreon, centered inside a circular dark navy badge background with double thin white ring border, yellow ring oval on forehead, yellow ear ring bands, ruby red eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 06. 仙子伊布 (Sylveon)
> `Cute enlarged head avatar of Sylveon, centered inside a circular pastel pink badge background with double thin white ring border, pink and blue ribbon bow tie, cyan shiny eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 07. 烈咬陆鲨 (Garchomp)
> `Cute enlarged head avatar of Garchomp shark dragon, centered inside a circular deep blue badge background with double thin white ring border, yellow 4-point star on nose, hammerhead fins, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 08. 烈空坐 (Rayquaza)
> `Cute enlarged head avatar of Rayquaza green sky dragon, centered inside a circular emerald green badge background with double thin white ring border, red horn fins, yellow ring patterns, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 09. 沙奈朵 (Gardevoir)
> `Cute enlarged head avatar of Gardevoir, centered inside a circular mint green badge background with double thin white ring border, elegant green hair, white face, red chest fin, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 10. 耿鬼 (Gengar)
> `Cute enlarged head avatar of Gengar ghost, centered inside a circular purple badge background with double thin white ring border, sinister red eyes, wide white teeth smile, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 11. 多龙巴鲁托 (Dragapult)
> `Cute enlarged head avatar of Dragapult stealth dragon, centered inside a circular teal badge background with double thin white ring border, triangular head shape, yellow missile eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 12. 班基拉斯 (Tyranitar)
> `Cute enlarged head avatar of Tyranitar rock dinosaur, centered inside a circular olive green badge background with double thin white ring border, spiky green armor plates, dark triangular face mask, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 13. 妙蛙种子 (Bulbasaur)
> `Cute enlarged head avatar of Bulbasaur, centered inside a circular teal green badge background with double thin white ring border, green plant bulb on back, red eyes, pink ear insides, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 14. 颤弦蝾螈 (Toxtricity)
> `Cute enlarged head avatar of Toxtricity punk lizard, centered inside a circular violet badge background with double thin white ring border, yellow mohawk crest, electric punk face, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 15. 洛奇亚 (Lugia)
> `Cute enlarged head avatar of Lugia legendary bird, centered inside a circular soft silver-blue badge background with double thin white ring border, white head, deep blue eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 16. 木木枭 (Rowlet)
> `Cute enlarged head avatar of Rowlet owl, centered inside a circular warm tan badge background with double thin white ring border, round white face disk, green leaf bowtie, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 17. 坚盾剑怪 (Aegislash)
> `Cute enlarged head avatar of Aegislash sword shield ghost, centered inside a circular gold badge background with double thin white ring border, circular shield face, purple eye gem center, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 18. 水晶灯火灵 (Chandelure)
> `Cute enlarged head avatar of Chandelure chandelier ghost, centered inside a circular indigo badge background with double thin white ring border, black body, yellow flame eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 19. 皮卡丘 (Pikachu - direct.png)
> `Cute enlarged face avatar of Pikachu, centered inside a circular warm yellow badge background with double thin white ring border, black-tipped ears, red cheek circles, dark eyes, smiling mouth, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 20. 伊布 (Eevee - manual.png)
> `Cute enlarged head avatar of Eevee, centered inside a circular warm brown badge background with double thin white ring border, long ears with dark inner shadow, fluffy cream collar clouds at neck, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 21. 伦琴猫 (Luxray)
> `Cute enlarged head avatar of Luxray electric lion, centered inside a circular dark slate badge background with double thin white ring border, black mane, blue face mask, red-yellow X-ray eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 22. 狙射树枭 (Decidueye)
> `Cute enlarged head avatar of Decidueye archer owl, centered inside a circular forest green badge background with double thin white ring border, white face mask, hooded leaf feathers, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 23. 索罗亚克 (Zoroark)
> `Cute enlarged head avatar of Zoroark dark fox, centered inside a circular charcoal badge background with double thin white ring border, flowing red mane crest, yellow sly eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 24. 鬃岩狼人 (Lycanroc)
> `Cute enlarged head avatar of Lycanroc rock wolf, centered inside a circular sandy orange badge background with double thin white ring border, cream face, pointed rock ears, cyan eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 25. 钢铠鸦 (Corviknight)
> `Cute enlarged head avatar of Corviknight steel raven, centered inside a circular gunmetal badge background with double thin white ring border, armored black bird helm, glowing red eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 26. 沙漠蜻蜓 (Flygon)
> `Cute enlarged head avatar of Flygon desert dragonfly, centered inside a circular lime green badge background with double thin white ring border, red goggle eyes, smooth green snout, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 27. 三首恶龙 (Hydreigon)
> `Cute enlarged head avatar of Hydreigon dark hydra, centered inside a circular dark purple-gray badge background with double thin white ring border, central head plus two pink side heads, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 28. 蜥蜴王 (Sceptile)
> `Cute enlarged head avatar of Sceptile leaf gecko, centered inside a circular vivid green badge background with double thin white ring border, leaf crest, yellow reptile eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 29. 火焰鸡 (Blaziken)
> `Cute enlarged head avatar of Blaziken fire chicken, centered inside a circular fire orange badge background with double thin white ring border, tall white crest feathers, yellow V blaze on forehead, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 30. 雪吞虫 (Snom)
> `Cute enlarged head avatar of Snom ice caterpillar, centered inside a circular icy pale blue badge background with double thin white ring border, fluffy snow puffs, tiny black dot eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 31. 杰尼龟 (Squirtle)
> `Cute enlarged head avatar of Squirtle, centered inside a circular sky blue badge background with double thin white ring border, cream belly shell rim, reddish cheeks, happy eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 32. 小火龙 (Charmander)
> `Cute enlarged head avatar of Charmander, centered inside a circular flame orange badge background with double thin white ring border, blue glossy eyes, flame tip on tail visible near neck, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 33. 卡比兽 (Snorlax - reject.png)
> `Cute enlarged face avatar of sleeping Snorlax, centered inside a circular dark teal badge background with double thin white ring border, cream mask face, happy closed eyes ^_^, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 34. 快龙 (Dragonite)
> `Cute enlarged head avatar of Dragonite orange dragon, centered inside a circular golden orange badge background with double thin white ring border, twin antennae, turquoise eyes, friendly smile, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 35. 超梦 (Mewtwo)
> `Cute enlarged head avatar of Mewtwo psychic cat, centered inside a circular violet badge background with double thin white ring border, pale lavender face, purple almond eyes, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 36. 梦幻 (Mew)
> `Cute enlarged head avatar of Mew pink myth, centered inside a circular soft pink badge background with double thin white ring border, large blue eyes, tiny smile, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 37. 水箭龟 (Blastoise)
> `Cute enlarged head avatar of Blastoise cannon turtle, centered inside a circular ocean blue badge background with double thin white ring border, twin gray water cannons on shoulders, cream jaw, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 38. 水伊布 (Vaporeon)
> `Cute enlarged head avatar of Vaporeon, centered inside a circular aqua blue badge background with double thin white ring border, white fin collar, sleek blue head, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 39. 雷伊布 (Jolteon)
> `Cute enlarged head avatar of Jolteon, centered inside a circular electric yellow badge background with double thin white ring border, spiky white-yellow fur mane ears, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 40. 火伊布 (Flareon)
> `Cute enlarged head avatar of Flareon, centered inside a circular fire orange badge background with double thin white ring border, fluffy yellow mane crest, orange fox face, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 41. 太阳伊布 (Espeon)
> `Cute enlarged head avatar of Espeon, centered inside a circular soft lilac badge background with double thin white ring border, red forehead gem, forked ear tips, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 42. 冰伊布 (Glaceon)
> `Cute enlarged head avatar of Glaceon, centered inside a circular icy cyan badge background with double thin white ring border, blue crystal ear tips, sleek light-blue face, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 43. 叶伊布 (Leafeon)
> `Cute enlarged head avatar of Leafeon, centered inside a circular pale leaf-green badge background with double thin white ring border, green leaf sprout on head, cream face, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 44. 巨锻匠 (Tinkaton)
> `Cute enlarged head avatar of Tinkaton fairy smith, centered inside a circular rose pink badge background with double thin white ring border, oversized gray hammer beside head, pink hair tuft, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 45. 魔幻假面喵 (Meowscarada)
> `Cute enlarged head avatar of Meowscarada magician cat, centered inside a circular emerald badge background with double thin white ring border, dark green masquerade mask, green fur, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 46. 故勒顿 (Koraidon)
> `Cute enlarged head avatar of Koraidon ancient dragon, centered inside a circular scarlet badge background with double thin white ring border, white chest wheel plate, fierce red head, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 47. 密勒顿 (Miraidon)
> `Cute enlarged head avatar of Miraidon future dragon, centered inside a circular indigo-violet badge background with double thin white ring border, cyan antenna fins, mechanical purple head, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 48. 闪焰王牌 (Cinderace)
> `Cute enlarged head avatar of Cinderace fire rabbit, centered inside a circular flame orange badge background with double thin white ring border, tall white ears, yellow headband, white face, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 49. 炽焰咆哮虎 (Incineroar)
> `Cute enlarged head avatar of Incineroar fire tiger wrestler, centered inside a circular dark red badge background with double thin white ring border, black face, red belly flame pattern, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

### 50. 烈焰猴 (Infernape)
> `Cute enlarged head avatar of Infernape fire monkey, centered inside a circular orange badge background with double thin white ring border, yellow flame crown on head, cream face, minimalist flat 2D vector style, bold dark lineart, Orz-3 mini icon style, isolated on plain white background --ar 1:1`

---

## ⚙️ 四、后处理自动化脚本 (Post-Processing Script)

### A. AI 原图路径（Grok 网页 / Midjourney / SD）

将生成的 JPG/PNG 放入 `source/`（文件名建议 `{rank:02d}-{id}.png`），然后运行：

```bash
./venv/bin/python scripts/process_poke_source.py
```

该脚本将自动完成：
1. **抠图去除白色背景**，转换为 RGBA 透明背景。
2. **重采样至标准 `108 × 108 px`**。
3. **保持 6~8 px 留白安全边距**。
4. **写入 `icons/poke/`**，并更新 `catalog/poke.json` 与 `catalog/index.json`。

### B. 程序化极简矢量路径（推荐，规格稳定）

无需 AI 出图，直接按本规范用 PIL 绘制：

```bash
./venv/bin/python scripts/generate_poke_flat_badges.py
./venv/bin/python scripts/verify_icons.py
```

输出：`icons/poke/{rank:02d}-{id}.png`（50 张 108×108 RGBA）。

### C. 校验

```bash
./venv/bin/python scripts/verify_icons.py
```
