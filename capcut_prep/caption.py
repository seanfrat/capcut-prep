"""Caption + hashtag generator for template preview videos.

Winners keep captions minimal: template name, a short "try this template"
call to action, and 3-5 hashtags. This module builds that pattern per
template type so creators stop writing captions from scratch.
"""

TEMPLATE_TYPES = {
    "recap": {
        "cta": "Try this template | {name}",
        "hashtags": ["#CapCut", "#capcutpioneer", "#pioneertemplate",
                     "#2026recap", "#fyp"],
    },
    "beat": {
        "cta": "{name} | Try this template",
        "hashtags": ["#CapCut", "#pioneertemplate",
                     "#capcutpioneer", "#beat", "#fyp"],
    },
    "velocity": {
        "cta": "{name}",
        "hashtags": ["#CapCut", "#trending", "#template", "#viral",
                     "#velocity"],
    },
    "entrance": {
        "cta": "{name}! Try this CapCut template for this iconic effect. "
               "Tap the template button below",
        "hashtags": ["#capcuttemplate", "#maincharacter", "#viraltrend",
                     "#capcut", "#capcutpioneer"],
    },
    "year": {
        "cta": "Try this template | {name}",
        "hashtags": ["#CapCut", "#capcutpioneer", "#pioneertemplate",
                     "#newyear", "#2027"],
    },
}


def make_caption(template_type: str, name: str, extra_tags: list[str] | None = None) -> str:
    """Build a preview caption for a template.

    Args:
        template_type: one of recap, beat, velocity, entrance, year.
        name: the template's public name, e.g. "2026 Is Over".
        extra_tags: optional niche hashtags appended after the defaults.

    Returns:
        Two lines: the caption line, then the hashtag line.
    """
    if template_type not in TEMPLATE_TYPES:
        known = ", ".join(sorted(TEMPLATE_TYPES))
        raise ValueError(f"unknown template type {template_type!r}; known: {known}")
    spec = TEMPLATE_TYPES[template_type]
    line = spec["cta"].format(name=name.strip())
    tags = list(spec["hashtags"])
    seen = {tag.lower() for tag in tags}
    for tag in extra_tags or []:
        tag = tag if tag.startswith("#") else f"#{tag}"
        if tag.lower() not in seen:
            tags.append(tag)
            seen.add(tag.lower())
    return f"{line}\n{' '.join(tags)}"
