from capcut_prep.ratio import log_reading, save_ratio, verdict


def test_save_ratio():
    assert abs(save_ratio(3461, 7813) - 44.3) < 0.05


def test_verdict_bands():
    assert verdict(57.9).startswith("exceptional")
    assert verdict(25.8).startswith("strong")
    assert verdict(5.0).startswith("weak")


def test_log_reading(tmp_path):
    csv_file = tmp_path / "stats.csv"
    ratio = log_reading(csv_file, "2026 recap", 7813, 3461, shares=620)
    assert abs(ratio - 44.3) < 0.05
    lines = csv_file.read_text(encoding="utf-8").strip().splitlines()
    assert lines[0].startswith("date,template")
    assert "2026 recap" in lines[1]
