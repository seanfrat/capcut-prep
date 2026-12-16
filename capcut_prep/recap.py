"""Month-by-month recap sorter: one photo per calendar month.

Year-end recap templates ask the user for 12 photos, January to December.
Creators preparing their own recap preview usually have a camera-roll dump
instead. This module picks the first readable photo of each month (by EXIF
capture date, falling back to file modification time), prepares it at the
template canvas, and names it month-01.jpg ... month-12.jpg. Months with no
photo are reported, never silently filled with a duplicate.
"""

import sys
from datetime import datetime
from pathlib import Path

from PIL import Image, UnidentifiedImageError

from .photos import CANVAS, IMAGE_SUFFIXES, natural_key, prepare_photo

# EXIF tag ids: DateTimeOriginal, DateTimeDigitized, DateTime.
_EXIF_DATE_TAGS = (36867, 36868, 306)


def photo_month(path: Path) -> int | None:
    """Return the capture month (1-12) of a photo, or None if unreadable."""
    try:
        with Image.open(path) as img:
            exif = img.getexif()
            for tag in _EXIF_DATE_TAGS:
                raw = exif.get(tag)
                if raw:
                    try:
                        return datetime.strptime(
                            str(raw).strip(), "%Y:%m:%d %H:%M:%S").month
                    except ValueError:
                        continue
    except (UnidentifiedImageError, OSError):
        return None
    # No usable EXIF date: fall back to when the file last changed.
    return datetime.fromtimestamp(path.stat().st_mtime).month


def sort_recap(src_dir: str | Path, out_dir: str | Path,
               size: tuple[int, int] = CANVAS,
               label: bool = False) -> dict[int, Path]:
    """Prepare one photo per month into out_dir as month-01.jpg etc.

    Returns {month: prepared_path}. Missing months are warned about on
    stderr and simply absent from the result.
    """
    src = Path(src_dir)
    out = Path(out_dir)
    if not src.is_dir():
        raise FileNotFoundError(f"folder not found: {src}")
    files = sorted(
        (p for p in src.iterdir()
         if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES),
        key=natural_key)
    if not files:
        raise FileNotFoundError(f"no supported images found in {src}")

    chosen: dict[int, Path] = {}
    for path in files:
        month = photo_month(path)
        if month is not None and month not in chosen:
            chosen[month] = path

    results: dict[int, Path] = {}
    for month in range(1, 13):
        src_photo = chosen.get(month)
        if src_photo is None:
            print(f"warning: no photo found for month {month:02d}",
                  file=sys.stderr)
            continue
        dst = out / f"month-{month:02d}.jpg"
        text = f"Month {month}" if label else None
        try:
            results[month] = prepare_photo(src_photo, dst, size, label=text)
        except (UnidentifiedImageError, OSError) as exc:
            print(f"warning: skipping {src_photo.name} - "
                  f"cannot read it ({exc})", file=sys.stderr)
    if not results:
        raise FileNotFoundError(
            f"no readable images in {src} - every file failed to open")
    return results
