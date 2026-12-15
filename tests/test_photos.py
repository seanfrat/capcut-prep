"""Regression tests from real-folder dogfooding (2026-12-15).

A realistic creator folder - iPhone-style names IMG_1/IMG_2/IMG_10, an
HEIC photo, one corrupt file - exposed three bugs: alphabetical sorting
scrambled the order, HEIC files vanished silently, and one unreadable
file crashed the whole batch.
"""

from PIL import Image

from capcut_prep.cli import main
from capcut_prep.photos import natural_key, prepare_folder


def _photo(path, color):
    Image.new("RGB", (600, 900), color).save(path)


def test_natural_order_img2_before_img10(tmp_path):
    src, out = tmp_path / "in", tmp_path / "out"
    src.mkdir()
    _photo(src / "IMG_1.jpg", "red")
    _photo(src / "IMG_10.jpg", "blue")
    _photo(src / "IMG_2.jpg", "green")
    done = prepare_folder(src, out)
    colors = [Image.open(p).getpixel((5, 5)) for p in done]
    # photo-01=IMG_1 (red), photo-02=IMG_2 (green), photo-03=IMG_10 (blue)
    assert colors[0][0] > 200 and colors[1][1] > 100 and colors[2][2] > 200


def test_heic_is_warned_not_silently_skipped(tmp_path, capsys):
    src, out = tmp_path / "in", tmp_path / "out"
    src.mkdir()
    _photo(src / "IMG_1.jpg", "red")
    (src / "IMG_2.HEIC").write_bytes(b"not-really-heic")
    done = prepare_folder(src, out)
    assert len(done) == 1
    assert "IMG_2.HEIC" in capsys.readouterr().err


def test_corrupt_file_skipped_batch_continues(tmp_path, capsys):
    src, out = tmp_path / "in", tmp_path / "out"
    src.mkdir()
    _photo(src / "IMG_1.jpg", "red")
    (src / "IMG_2.jpg").write_bytes(b"notajpeg")
    _photo(src / "IMG_3.jpg", "blue")
    done = prepare_folder(src, out)
    assert [p.name for p in done] == ["photo-01.jpg", "photo-02.jpg"]
    assert "IMG_2.jpg" in capsys.readouterr().err


def test_missing_folder_is_a_clean_cli_error(tmp_path, capsys):
    code = main(["photos", str(tmp_path / "nope"), str(tmp_path / "out")])
    assert code == 2
    assert "folder not found" in capsys.readouterr().err


def test_missing_video_is_a_clean_cli_error(tmp_path, capsys):
    code = main(["check", str(tmp_path / "nope.mp4")])
    assert code == 2
    assert "not found" in capsys.readouterr().err


def test_natural_key_plain_names():
    from pathlib import Path
    names = [Path(n) for n in ("b2.jpg", "b10.jpg", "a1.jpg")]
    assert [p.name for p in sorted(names, key=natural_key)] == [
        "a1.jpg", "b2.jpg", "b10.jpg"]
