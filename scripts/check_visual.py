"""Compare representative GIF frames with committed PNG baselines.

Baselines are generated from the repository's own sample GIFs with
``python scripts/check_visual.py --update``. Comparison tolerates tiny
palette/decode differences (a pixel counts as different only when a channel
changes by more than CHANNEL_TOLERANCE) and fails above MAX_DIFF_RATIO.
"""

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BASELINES = ROOT / "tests" / "baselines"
CHANNEL_TOLERANCE = 16
MAX_DIFF_RATIO = 0.005
TARGETS = ("cat-knead.gif", "cat-yarn.gif", "mouse-share.gif")
_CHANGED_LUT = [0] * (CHANNEL_TOLERANCE + 1) + [255] * (255 - CHANNEL_TOLERANCE)


def sample_indices(count):
    return sorted({0, count // 2, count - 1})


def frame_rgba(path, index):
    with Image.open(path) as image:
        image.seek(index)
        frame = image.convert("RGBA")
        return Image.alpha_composite(Image.new("RGBA", frame.size), frame)


def baseline_name(gif_name, index):
    return f"{Path(gif_name).stem}-f{index:02d}.png"


def diff_ratio(expected, actual):
    if expected.size != actual.size:
        return 1.0
    channels = ImageChops.difference(expected.convert("RGBA"), actual.convert("RGBA"))
    r, g, b, a = channels.split()
    biggest = ImageChops.lighter(ImageChops.lighter(r, g), ImageChops.lighter(b, a))
    # Pillow 的 LUT + histogram 在 C 层统计，避免逐像素 Python 循环，也避开
    # Pillow 14 将移除的 Image.getdata()。
    changed = biggest.point(_CHANGED_LUT).histogram()[255]
    return changed / (expected.width * expected.height)


def expected_samples():
    for name in TARGETS:
        path = ASSETS / name
        with Image.open(path) as image:
            count = image.n_frames
        for index in sample_indices(count):
            yield name, index, BASELINES / baseline_name(name, index)


def update_baselines():
    BASELINES.mkdir(parents=True, exist_ok=True)
    written = 0
    for name, index, target in expected_samples():
        frame_rgba(ASSETS / name, index).save(target, format="PNG", optimize=True)
        written += 1
    return written


def check():
    failures = []
    checked = 0
    for name, index, baseline in expected_samples():
        if not baseline.exists():
            failures.append(f"缺少基线 {baseline.relative_to(ROOT)}")
            continue
        actual = frame_rgba(ASSETS / name, index)
        with Image.open(baseline) as expected:
            ratio = diff_ratio(expected, actual)
        checked += 1
        status = "通过" if ratio <= MAX_DIFF_RATIO else "超阈值"
        print(f"{name} F{index:02d}  差异 {ratio:.4%}  [{status}]")
        if ratio > MAX_DIFF_RATIO:
            failures.append(f"{name} F{index:02d} 与基线差异 {ratio:.4%}")
    return checked, failures


def main(argv=None):
    parser = argparse.ArgumentParser(description="奶家族示例动图代表帧视觉回归")
    parser.add_argument("--update", action="store_true", help="用当前素材重写基线 PNG")
    args = parser.parse_args(argv)
    if args.update:
        count = update_baselines()
        print(f"已写入 {count} 张基线到 {BASELINES.relative_to(ROOT)}")
        return 0
    checked, failures = check()
    for item in failures:
        print("失败：" + item, file=sys.stderr)
    print(f"共核对 {checked} 帧，失败 {len(failures)} 项")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
