"""Pre-publish checks for a template preview video file.

Reads container metadata with ffprobe (part of FFmpeg) and flags the
mistakes that quietly kill template previews: wrong aspect, odd duration,
missing audio. It only reads your local file; nothing is uploaded.
"""

import json
import shutil
import subprocess
from pathlib import Path


def probe(path: str | Path) -> dict:
    """Return ffprobe metadata for a media file as a dict."""
    if not Path(path).is_file():
        raise FileNotFoundError(f"video file not found: {path}")
    if shutil.which("ffprobe") is None:
        raise RuntimeError(
            "ffprobe not found - install FFmpeg first "
            "(macOS: brew install ffmpeg; Windows: winget install ffmpeg)"
        )
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", str(path)],
        capture_output=True, text=True, check=True,
    )
    return json.loads(result.stdout)


def check_video(path: str | Path) -> list[str]:
    """Return a list of human-readable findings; empty means all good."""
    meta = probe(path)
    findings: list[str] = []
    streams = meta.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    duration = float(meta.get("format", {}).get("duration", 0) or 0)

    if video is None:
        return ["no video stream found - is this really a video file?"]

    width, height = int(video["width"]), int(video["height"])
    if (width, height) != (1080, 1920):
        findings.append(
            f"resolution is {width}x{height}, template canvas is 1080x1920 (9:16)"
        )
    if duration and not (10 <= duration <= 40):
        findings.append(
            f"duration is {duration:.1f}s - proven template previews sit "
            "around 15-19s (year recaps may run ~35s)"
        )
    if audio is None:
        findings.append("no audio stream - templates live or die by the beat")
    return findings
