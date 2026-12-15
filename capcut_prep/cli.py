"""Command-line interface: capcut-prep <command> ..."""

import argparse
import sys

from . import __version__
from .caption import TEMPLATE_TYPES, make_caption
from .check import check_video
from .photos import prepare_folder
from .ratio import log_reading, save_ratio, verdict


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="capcut-prep",
        description="Prepare assets, captions and checks for CapCut "
                    "template creators. Works on your own files only.",
    )
    parser.add_argument("--version", action="version",
                        version=f"capcut-prep {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_photos = sub.add_parser(
        "photos", help="batch-crop photos to 1080x1920 as photo-01.jpg, ...")
    p_photos.add_argument("src", help="folder with your source photos")
    p_photos.add_argument("out", help="output folder for prepared photos")

    p_caption = sub.add_parser(
        "caption", help="generate a preview caption + hashtags")
    p_caption.add_argument("--type", required=True,
                           choices=sorted(TEMPLATE_TYPES),
                           help="template type")
    p_caption.add_argument("--name", required=True, help="template name")
    p_caption.add_argument("--tag", action="append", default=[],
                           help="extra niche hashtag (repeatable)")

    p_check = sub.add_parser(
        "check", help="check a preview video file before publishing")
    p_check.add_argument("video", help="path to the preview video")

    p_ratio = sub.add_parser(
        "ratio", help="save-ratio for a preview, optionally logged to CSV")
    p_ratio.add_argument("--likes", type=int, required=True)
    p_ratio.add_argument("--saves", type=int, required=True)
    p_ratio.add_argument("--shares", type=int)
    p_ratio.add_argument("--plays", type=int)
    p_ratio.add_argument("--template", help="template name (for --log)")
    p_ratio.add_argument("--log", help="CSV file to append this reading to")

    args = parser.parse_args(argv)

    try:
        return run(args, parser)
    except (FileNotFoundError, RuntimeError, ValueError) as exc:
        # A creator mistyping a path should get one clear line, not a
        # Python traceback.
        print(f"error: {exc}", file=sys.stderr)
        return 2


def run(args, parser) -> int:
    if args.command == "photos":
        done = prepare_folder(args.src, args.out)
        for path in done:
            print(path)
        print(f"{len(done)} photo(s) prepared at 1080x1920")
    elif args.command == "caption":
        print(make_caption(args.type, args.name, args.tag))
    elif args.command == "check":
        findings = check_video(args.video)
        if findings:
            for finding in findings:
                print(f"- {finding}")
            return 1
        print("all checks passed: 1080x1920, sane duration, audio present")
    elif args.command == "ratio":
        ratio = save_ratio(args.saves, args.likes)
        print(f"save ratio: {ratio:.1f}% - {verdict(ratio)}")
        if args.log:
            if not args.template:
                parser.error("--log needs --template so readings stay labelled")
            log_reading(args.log, args.template, args.likes, args.saves,
                        args.shares, args.plays)
            print(f"logged to {args.log}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
