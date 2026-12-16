# Changelog

## 0.2.0 — 2026-12-16

- `photos --label`: burn placeholder labels ("Photo 1", "Photo 2", ...)
  into prepared photos so template slots are obvious in previews.
- New `recap` command: pick one photo per calendar month by capture date
  (EXIF, falling back to file time), prepared as `month-01.jpg` ...
  `month-12.jpg` for year-end recap templates; missing months are
  reported, never silently duplicated. Supports `--label` ("Month 1"...).
- `caption --lang vi`: Vietnamese caption presets for all template types.
- HEIC/HEIF photos (the iPhone default) now work with the optional extra
  `pip install "capcut-prep[heic]"`; without it they are warned about
  with the install hint instead of a generic message. Closes #2.
- 5 new tests (18 total).

## 0.1.0 — 2026-12-15

- First release: `photos` (batch-crop to 1080x1920, natural filename
  order, loud warnings for unsupported/corrupt files), `caption`,
  `check`, and `ratio` with CSV logging.
