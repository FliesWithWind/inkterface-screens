"""The Kiro Crew review notes (CONTRIBUTING section, PR template, steering file) exist, are well formed and link to each other."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEERING = ROOT / ".kiro" / "steering" / "screen-review.md"


def test_steering_has_front_matter_and_the_review_rules():
    text = STEERING.read_text(encoding="utf-8")
    m = re.match(r"---\ninclusion: (manual|always)\n---\n", text)
    assert m, "front matter must be a bare inclusion line"
    for needle in ("Kiro Crew review", "Never approve or merge your own PR", "INKTERFACE_CATALOG_KEY", "trademarks",
                   "line by line", "emulate"):
        assert needle in text, needle
    refs = re.findall(r"#\[\[file:([^\]]+)\]\]", text)
    assert refs and all((ROOT / r).is_file() for r in refs), refs


def test_contributing_and_template_point_at_each_other_and_say_the_maintainer_decides():
    contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    template = (ROOT / ".github" / "pull_request_template.md").read_text(encoding="utf-8")
    assert "## Review: Kiro Crew, then the maintainer" in contributing
    assert ".kiro/steering/screen-review.md" in contributing and "final say" in contributing
    assert "INKTERFACE_CATALOG_KEY" in contributing
    # the template's anchor must match the CONTRIBUTING heading (GitHub slug)
    assert "CONTRIBUTING.md#review-kiro-crew-then-the-maintainer" in template and "Kiro Crew" in template
    assert "final say" in template


def test_kiro_dir_is_not_gitignored():
    ignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    assert not re.search(r"^\.?/?\.kiro", ignore, re.M)
