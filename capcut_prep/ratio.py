"""Save-ratio tracking for template preview videos.

Template income follows exports/uses, and saves are the clearest public
signal of intent to use. Judge previews by saves / likes, not by likes.
"""

import csv
import datetime
from pathlib import Path


def save_ratio(saves: int, likes: int) -> float:
    """Return saves as a percentage of likes."""
    if likes <= 0:
        raise ValueError("likes must be positive")
    if saves < 0:
        raise ValueError("saves cannot be negative")
    return saves / likes * 100


def verdict(ratio_percent: float) -> str:
    """Plain-language read of a save ratio, from observed winner bands."""
    if ratio_percent >= 45:
        return "exceptional - people save this to use it later"
    if ratio_percent >= 25:
        return "strong - in the band of proven template winners"
    if ratio_percent >= 15:
        return "decent - usable, but the hook or input friction can improve"
    return "weak - people applaud but do not save; rethink hook/input"


def log_reading(csv_path: str | Path, template: str, likes: int, saves: int,
                shares: int | None = None, plays: int | None = None) -> float:
    """Append one dated reading to a CSV log; returns the save ratio %."""
    ratio = save_ratio(saves, likes)
    path = Path(csv_path)
    new_file = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        if new_file:
            writer.writerow(["date", "template", "likes", "saves", "shares",
                             "plays", "save_ratio_percent"])
        writer.writerow([
            datetime.date.today().isoformat(), template, likes, saves,
            shares if shares is not None else "",
            plays if plays is not None else "",
            f"{ratio:.1f}",
        ])
    return ratio
