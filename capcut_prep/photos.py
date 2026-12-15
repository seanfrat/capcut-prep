"""Batch-prepare photos for vertical (9:16) templates.

Template users supply 2-12 photos. Preparing your own test assets at the
exact canvas size (1080x1920) with clean placeholder names ("photo-01",
"photo-02", ...) removes a whole class of layout surprises in the editor.
"""

import re
import sys
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError

CANVAS = (1080, 1920)
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".webp"}
# Image formats creators actually have on their phones that Pillow cannot
# open out of the box. Files like these must never vanish silently: a
# missing photo in a beat template is a broken template.
UNSUPPORTED_IMAGE_SUFFIXES = {".heic", ".heif", ".avif", ".tif", ".tiff",
                              ".bmp", ".gif"}


def natural_key(path: Path) -> list:
    """Sort key where IMG_2 comes before IMG_10, like a file manager.

    Plain alphabetical sorting puts IMG_10 between IMG_1 and IMG_2, which
    silently scrambles the photo order of a beat template.
    """
    return [int(part) if part.isdigit() else part.lower()
            for part in re.split(r"(\d+)", path.name)]


def prepare_photo(src: Path, dst: Path, size: tuple[int, int] = CANVAS) -> Path:
    """Center-crop one image to the canvas aspect and resize to fit."""
    with Image.open(src) as img:
        img = ImageOps.exif_transpose(img).convert("RGB")
        fitted = ImageOps.fit(img, size, method=Image.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        fitted.save(dst, "JPEG", quality=92)
    return dst


def prepare_folder(src_dir: str | Path, out_dir: str | Path,
                   size: tuple[int, int] = CANVAS) -> list[Path]:
    """Prepare every image in a folder, renamed photo-01.jpg, photo-02.jpg...

    Files are processed in natural filename order (IMG_2 before IMG_10) so
    the sequence you see in your file manager is the sequence the template
    receives. Unsupported image files (e.g. iPhone HEIC) and unreadable
    files are reported on stderr and skipped instead of silently dropped
    or crashing the whole batch.
    """
    src = Path(src_dir)
    out = Path(out_dir)
    if not src.is_dir():
        raise FileNotFoundError(f"folder not found: {src}")
    files = sorted((p for p in src.iterdir() if p.is_file()), key=natural_key)
    images = [p for p in files if p.suffix.lower() in IMAGE_SUFFIXES]
    for skipped in files:
        if skipped.suffix.lower() in UNSUPPORTED_IMAGE_SUFFIXES:
            print(f"warning: skipping {skipped.name} - "
                  f"{skipped.suffix.lower()} is not supported yet; "
                  "convert it to JPG/PNG first", file=sys.stderr)
    if not images:
        raise FileNotFoundError(f"no supported images found in {src}")
    results = []
    for image in images:
        dst = out / f"photo-{len(results) + 1:02d}.jpg"
        try:
            results.append(prepare_photo(image, dst, size))
        except (UnidentifiedImageError, OSError) as exc:
            print(f"warning: skipping {image.name} - cannot read it ({exc})",
                  file=sys.stderr)
    if not results:
        raise FileNotFoundError(
            f"no readable images in {src} - every file failed to open")
    return results
