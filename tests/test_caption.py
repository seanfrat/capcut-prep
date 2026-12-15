from capcut_prep.caption import make_caption


def test_recap_caption():
    out = make_caption("recap", "2026 Is Over")
    assert out.splitlines()[0] == "Try this template | 2026 Is Over"
    assert "#capcutpioneer" in out


def test_extra_tag_normalised_and_deduped():
    out = make_caption("beat", "BEAT 2 ANH", ["nhachay", "#capcut"])
    assert "#nhachay" in out
    assert out.lower().split().count("#capcut") == 1


def test_unknown_type_raises():
    try:
        make_caption("nope", "X")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_no_case_insensitive_duplicate_hashtags():
    for template_type in ("recap", "beat", "velocity", "entrance", "year"):
        out = make_caption(template_type, "X", ["#CAPCUT"])
        tags = [tag.lower() for tag in out.splitlines()[1].split()]
        assert len(tags) == len(set(tags)), (template_type, out)
