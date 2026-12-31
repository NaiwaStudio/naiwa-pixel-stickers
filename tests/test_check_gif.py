import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SCRIPTS = ROOT / "scripts"


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check_gif = load_script("check_gif")
check_visual = load_script("check_visual")


def make_gif(path, frames, size=(240, 240), duration=100):
    images = [Image.new("RGBA", size, (0, 0, 0, 0)) for _ in frames]
    for image, frame in zip(images, frames, strict=True):
        for x, y in frame:
            image.putpixel((x % size[0], y % size[1]), (255, 120, 40, 255))
    images[0].save(path, save_all=True, append_images=images[1:], duration=duration, loop=0, disposal=2)
    return path


def test_repository_sample_gifs_pass():
    for name, hold in (("cat-knead.gif", None), ("cat-yarn.gif", None), ("mouse-share.gif", 140)):
        path = ASSETS / name
        info, errors, _ = check_gif.inspect_gif(path, hold, False)
        assert errors == [], (name, info, errors)
        assert "240×240" in info and "循环 无限" in info


def test_wrong_size_is_rejected(tmp_path):
    path = make_gif(tmp_path / "small.gif", [[(10, 10), (20, 20)]], size=(120, 120))
    info, errors, _ = check_gif.inspect_gif(path, None, False)
    assert "120×120" in info
    assert any("240×240" in e for e in errors)


def test_static_and_blank_frames_are_rejected(tmp_path):
    path = make_gif(tmp_path / "static.gif", [[(50, 50)], [(50, 50)]])
    _, errors, _ = check_gif.inspect_gif(path, None, False)
    assert "画面没有可见的动画" in errors


def test_opaque_border_and_missing_delay_are_rejected(tmp_path):
    path = tmp_path / "opaque.gif"
    frame = Image.new("RGBA", (240, 240), (200, 30, 30, 255))
    frame2 = frame.copy()
    frame2.putpixel((120, 120), (20, 200, 20, 255))
    frame.save(path, save_all=True, append_images=[frame2], duration=0, loop=0)
    _, errors, _ = check_gif.inspect_gif(path, None, False)
    assert "有帧的外缘整圈不透明，请检查导出底色" in errors
    assert "有帧未设有效时长" in errors


def test_hold_duration_threshold(tmp_path):
    path = make_gif(tmp_path / "short-hold.gif", [[(10, 10)], [(90, 90)], [(10, 10)]], duration=130)
    _, errors, _ = check_gif.inspect_gif(path, 200, False)
    assert any("终姿停留不足 200 ms" in e for e in errors)


def test_preview_writes_png(tmp_path):
    target = tmp_path / "preview.png"
    code = subprocess.run(
        [sys.executable, str(SCRIPTS / "check_gif.py"), str(ASSETS / "cat-knead.gif"), "--preview", str(target)],
        cwd=ROOT, capture_output=True, text=True)
    assert code.returncode == 0, code.stdout + code.stderr
    assert target.exists()
    with Image.open(target) as sheet:
        assert sheet.format == "PNG" and sheet.width == 6 * 90 and sheet.height == 108


def test_album_detects_duplicate_animation(tmp_path):
    album = tmp_path / "album"
    album.mkdir()
    for index in range(8):
        source = ASSETS / ("cat-knead.gif" if index in (0, 3) else "cat-yarn.gif")
        (album / f"{index:02d}.gif").write_bytes(source.read_bytes())
    code = subprocess.run(
        [sys.executable, str(SCRIPTS / "check_gif.py"), str(album), "--album"],
        cwd=ROOT, capture_output=True, text=True)
    assert code.returncode == 1
    assert "画面和停顿完全相同" in code.stdout


def test_frame_regions_match_assets():
    regions = json.loads((ASSETS / "frame-regions.json").read_text(encoding="utf-8"))
    pixel = regions["naiwa-pixel-v2.png"]
    with Image.open(ASSETS / "naiwa-pixel-v2.png") as image:
        assert list(image.size) == pixel["canvas"]
    assert len(pixel["rects_xywh"]) == 16
    width, height = pixel["canvas"]
    for x, y, w, h in pixel["rects_xywh"]:
        assert x >= 0 and y >= 0 and w > 0 and h > 0 and x + w <= width and y + h <= height
    family = regions["followers-family-v2.png"]
    with Image.open(ASSETS / "followers-family-v2.png") as image:
        assert list(image.size) == family["canvas"]
    assert len(family["row_order"]) == len(family["y_edges"]) - 1 == 5
    assert len(family["x_edges"]) == 5
    assert family["x_edges"][0] == 0 and family["x_edges"][-1] == family["canvas"][0]
    assert family["y_edges"][0] == 0 and family["y_edges"][-1] == family["canvas"][1]


def test_visual_baselines_exist_for_every_sample():
    samples = list(check_visual.expected_samples())
    assert len(samples) == 9
    for name, index, baseline in samples:
        assert baseline.exists(), f"{name} frame {index}: {baseline}"
        with Image.open(baseline) as image:
            assert image.size == (240, 240)
            assert image.convert("RGBA").getchannel("A").getbbox() is not None


def test_visual_regression_matches_baselines(capsys):
    assert check_visual.main([]) == 0
    assert "失败 0 项" in capsys.readouterr().out


def test_visual_diff_detects_changed_frame():
    actual = check_visual.frame_rgba(ASSETS / "cat-knead.gif", 0)
    changed = actual.copy()
    for x in range(40):
        for y in range(40):
            changed.putpixel((x, y), (0, 255, 0, 255))
    assert check_visual.diff_ratio(actual, actual) == 0
    assert check_visual.diff_ratio(actual, changed) > check_visual.MAX_DIFF_RATIO


def test_visual_diff_tolerates_small_channel_drift_and_counts_big_changes():
    base = Image.new("RGBA", (10, 10), (100, 100, 100, 255))
    assert check_visual.diff_ratio(base, base) == 0
    within = base.copy()
    within.putpixel((0, 0), (100 + check_visual.CHANNEL_TOLERANCE, 100, 100, 255))
    assert check_visual.diff_ratio(base, within) == 0
    changed = base.copy()
    changed.putpixel((0, 0), (100 + check_visual.CHANNEL_TOLERANCE + 1, 100, 100, 255))
    assert check_visual.diff_ratio(base, changed) == pytest.approx(0.01)
    other_size = Image.new("RGBA", (9, 10), (100, 100, 100, 255))
    assert check_visual.diff_ratio(base, other_size) == 1.0
