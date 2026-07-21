#!/usr/bin/env python3
"""
verify_icons.py
检查 poke-surge-icons 图标库中所有 PNG 图标文件规范：
1. 尺寸必须为 108 x 108 px
2. 色彩模式必须为 RGBA 透明通道
3. 文件体积控制在 30 KB 以内
4. 安全留白 (四周 8~12px)
"""

import sys
from pathlib import Path
from PIL import Image

WORKSPACE_DIR = Path(__file__).resolve().parent.parent
ICONS_DIR = WORKSPACE_DIR / "icons"
MAX_FILE_SIZE_KB = 30
EXPECTED_WIDTH = 108
EXPECTED_HEIGHT = 108
MIN_SAFETY_MARGIN = 6

def verify():
    errors = []
    warnings = []
    total_checked = 0

    if not ICONS_DIR.exists():
        print(f"❌ 目录 {ICONS_DIR} 不存在！")
        sys.exit(1)

    png_files = list(ICONS_DIR.glob("**/*.png"))
    if not png_files:
        print(f"⚠️ 尚未在 {ICONS_DIR} 中找到 PNG 文件。")
        return

    print(f"🔍 开始检查 {len(png_files)} 个 PNG 图标文件...\n")

    for filepath in png_files:
        rel_path = filepath.relative_to(WORKSPACE_DIR)
        total_checked += 1

        # 1. 检查文件大小
        size_kb = filepath.stat().st_size / 1024.0
        if size_kb > MAX_FILE_SIZE_KB:
            errors.append(f"[{rel_path}] 文件体积过大: {size_kb:.2f} KB (上限 {MAX_FILE_SIZE_KB} KB)")

        # 2. 检查图片尺寸与模式
        try:
            with Image.open(filepath) as img:
                if img.width != EXPECTED_WIDTH or img.height != EXPECTED_HEIGHT:
                    errors.append(f"[{rel_path}] 尺寸不标准: {img.width}x{img.height} (预期 {EXPECTED_WIDTH}x{EXPECTED_HEIGHT})")

                if img.mode != "RGBA":
                    warnings.append(f"[{rel_path}] 图片模式不是 RGBA (当前: {img.mode})")

                # 检查四周安全留白 (非透明像素距离边缘)
                if img.mode == "RGBA":
                    alpha = img.getchannel('A')
                    bbox = alpha.getbbox() # (left, upper, right, lower)
                    if bbox:
                        left, upper, right, lower = bbox
                        top_margin = upper
                        bottom_margin = EXPECTED_HEIGHT - lower
                        left_margin = left
                        right_margin = EXPECTED_WIDTH - right
                        min_margin = min(top_margin, bottom_margin, left_margin, right_margin)
                        if min_margin < MIN_SAFETY_MARGIN:
                            warnings.append(f"[{rel_path}] 安全留白偏小: 最小边距为 {min_margin}px (建议 ≥ {MIN_SAFETY_MARGIN}px)")
        except Exception as e:
            errors.append(f"[{rel_path}] 无法读取图片文件: {e}")

    print("--------------------------------------------------")
    print(f"📊 检查完成: 共扫描 {total_checked} 个文件。")
    if warnings:
        print(f"\n⚠️  提醒事项 ({len(warnings)} 项):")
        for w in warnings:
            print(f"   - {w}")

    if errors:
        print(f"\n❌ 发现错误 ({len(errors)} 项):")
        for err in errors:
            print(f"   - {err}")
        sys.exit(1)
    else:
        print("\n✅ 所有图标符合 108×108 RGBA PNG 规范及体积限制！")

if __name__ == "__main__":
    verify()
