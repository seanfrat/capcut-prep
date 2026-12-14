"""Batch-prepare photos for vertical (9:16) templates.

Template users supply 2-12 photos. Preparing your own test assets at the
exact canvas size (1080x1920) with clean placeholder names ("photo-01",
"photo-02", ...) removes a whole class of layout surprises in the editor.
"""

from pathlib import Path

from PIL import Image, ImageOps

CANVAS = (1080, 1920)
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".webp"}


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

    Files are processed in filename order so the sequence you see in your
    file manager is the sequence the template receives.
    """
    src = Path(src_dir)
    out = Path(out_dir)
    images = sorted(p for p in src.iterdir()
                    if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES)
    if not images:
        raise FileNotFoundError(f"no images found in {src}")
    results = []
    for index, image in enumerate(images, start=1):
        results.append(prepare_photo(image, out / f"photo-{index:02d}.jpg", size))
    return results
