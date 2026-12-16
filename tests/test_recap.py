import os
import time
from pathlib import Path

from PIL import Image

from capcut_prep.caption import make_caption
from capcut_prep.photos import burn_label, prepare_folder
from capcut_prep.recap import photo_month, sort_recap


def _photo(path: Path, color=(200, 80, 80), month: int | None = None):
    Image.new("RGB", (400, 600), color).save(path, "JPEG")
    if month is not None:
        stamp = time.mktime((2026, month, 15, 12, 0, 0, 0, 0, -1))
        os.utime(path, (stamp, stamp))
    return path


def test_recap_picks_one_photo_per_month(tmp_path):
    src, out = tmp_path / "in", tmp_path / "out"
    src.mkdir()
    _photo(src / "jan.jpg", month=1)
    _photo(src / "jan2.jpg", month=1)  # same month: first one wins
    _photo(src / "dec.jpg", month=12)
    done = sort_recap(src, out)
    assert sorted(done) == [1, 12]
    assert done[1].name == "month-01.jpg"
    assert done[12].name == "month-12.jpg"
    with Image.open(done[1]) as img:
        assert img.size == (1080, 1920)


def test_photo_month_falls_back_to_mtime(tmp_path):
    path = _photo(tmp_path / "x.jpg", month=7)
    assert photo_month(path) == 7


def test_label_overlay_changes_bottom_band(tmp_path):
    src, out = tmp_path / "in", tmp_path / "out"
    src.mkdir()
    _photo(src / "a.jpg")
    plain = prepare_folder(src, out / "plain")[0]
    labelled = prepare_folder(src, out / "labelled", label=True)[0]
    with Image.open(plain) as a, Image.open(labelled) as b:
        assert a.size == b.size == (1080, 1920)
        # The label band darkens the bottom rows.
        assert b.convert("L").getpixel((540, 1900)) < \
            a.convert("L").getpixel((540, 1900))


def test_burn_label_keeps_size():
    img = Image.new("RGB", (1080, 1920), (255, 255, 255))
    assert burn_label(img, "Photo 1").size == (1080, 1920)


def test_vietnamese_caption_preset():
    caption = make_caption("recap", "2026 sắp hết", lang="vi")
    assert caption.splitlines()[0] == "Thử template này | 2026 sắp hết"
    assert "#tongket2026" in caption
