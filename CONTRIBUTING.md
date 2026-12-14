# Contributing to capcut-prep

Thanks for helping make template preparation faster for creators.

## Ground rules

- This tool only processes the user's own local files. Contributions must
  never add login, scraping, automation, or publishing against CapCut,
  TikTok, or any other platform.
- Keep the CLI dependency-light: Pillow is the only runtime dependency.
  The `check` command shells out to `ffprobe` instead of bundling media code.
- Every behavior change needs a test.

## Development setup

```bash
git clone https://github.com/seanfrat/capcut-prep
cd capcut-prep
pip install -e .
python -m pytest tests/ -q
```

## Good first contributions

- Caption presets for more template types or languages (Vietnamese presets
  are on the roadmap).
- Placeholder label overlays ("Photo 1", "Photo 2") for prepared photos.
- Month-by-month recap photo sorting.
- Loudness check for preview audio.

Open an issue first for anything larger than a small fix, so we can agree on
the shape of the change before you write code.
