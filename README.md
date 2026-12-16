# capcut-prep

Asset-preparation tools for CapCut template creators. Prepare your photos,
captions, preview checks and save-ratio stats from the terminal — then do the
creative work in CapCut itself.

> Independent community project. Not affiliated with, sponsored by, or
> endorsed by CapCut, JianYing, or ByteDance Ltd. This tool only processes
> your own local files. It never logs into, scrapes, or automates CapCut or
> TikTok, and it never publishes anything for you.

## Why

Template income follows exports, and exports follow saves. The templates that
win share a formula: trivial input (2 photos, 1 clip), 15–19 seconds, one
visual trick, a minimal caption. The boring preparation around that formula —
cropping photos to the exact canvas, naming placeholders, writing captions,
checking the preview file, tracking save ratios — is what this tool removes.

## Demo

A real session, preparing assets for a 2-photo beat template and checking
how a published template is performing:

```console
$ capcut-prep photos ./my-photos ./prepared
prepared/photo-01.jpg
prepared/photo-02.jpg
prepared/photo-03.jpg
3 photo(s) prepared at 1080x1920

$ capcut-prep caption --type beat --name "2 Photo Beat"
2 Photo Beat | Try this template
#CapCut #pioneertemplate #capcutpioneer #beat #fyp

$ capcut-prep ratio --likes 141800 --saves 36517 --template "BEAT 2 ANH CUON"
save ratio: 25.8% - strong - in the band of proven template winners
```

## Install

```bash
pip install capcut-prep
```

Requires Python 3.10+. The `check` command also uses `ffprobe` from
[FFmpeg](https://ffmpeg.org/) (macOS: `brew install ffmpeg`,
Windows: `winget install ffmpeg`).

## Usage

Prepare a folder of photos for a 9:16 template (center-crop to 1080×1920,
renamed `photo-01.jpg`, `photo-02.jpg`, ... in filename order):

```bash
capcut-prep photos ./my-photos ./prepared
capcut-prep photos ./my-photos ./prepared --label   # burn in "Photo 1", "Photo 2", ...
```

iPhone HEIC photos work with the optional extra:
`pip install "capcut-prep[heic]"`. Without it, HEIC files are reported
with a warning instead of being silently skipped.

Prepare a year-end recap: one photo per calendar month (by capture date),
named `month-01.jpg` ... `month-12.jpg`, missing months reported:

```bash
capcut-prep recap ./camera-roll ./recap --label
```

Generate a preview caption with hashtags:

```bash
capcut-prep caption --type recap --name "2026 Is Over"
# Try this template | 2026 Is Over
# #CapCut #capcutpioneer #pioneertemplate #2026recap #fyp
```

Template types: `recap`, `beat`, `velocity`, `entrance`, `year`.
Add niche tags with `--tag`. Vietnamese presets: `--lang vi`.

Check a preview video before publishing (resolution, duration, audio):

```bash
capcut-prep check preview.mp4
```

Track the number that actually matters — saves ÷ likes — and log readings
over time:

```bash
capcut-prep ratio --likes 7813 --saves 3461 --shares 620 \
  --template "2026 recap" --log stats.csv
# save ratio: 44.3% - strong - in the band of proven template winners
```

## Roadmap

- [x] Placeholder label overlays ("Photo 1", "Photo 2") burned into prepared photos
- [x] Month-by-month recap photo sorter (12 slots, calendar order)
- [x] Vietnamese caption presets (`--lang vi`)
- [x] HEIC/HEIF support via `pip install "capcut-prep[heic]"`
- [ ] Loudness check for preview audio

## Tiếng Việt

capcut-prep giúp creator template CapCut chuẩn bị asset nhanh hơn: cắt ảnh
hàng loạt về đúng khổ 1080×1920 và đổi tên photo-01, photo-02...; tạo caption
+ hashtag theo loại template; kiểm tra file preview trước khi đăng; theo dõi
tỉ lệ save/like — chỉ số quyết định template có được dùng lại hay không.
Tool chỉ xử lý file của chính bạn, không đăng nhập hay tự động hoá CapCut/TikTok.

## License

MIT — see [LICENSE](LICENSE).
