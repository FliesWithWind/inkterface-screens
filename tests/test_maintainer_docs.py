"""The Kiro Crew review notes (CONTRIBUTING section, PR template, steering file) exist, are well formed and link to each other."""
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEERING = ROOT / ".kiro" / "steering" / "screen-review.md"


def test_steering_has_front_matter_and_the_review_rules():
    text = STEERING.read_text(encoding="utf-8")
    m = re.match(r"---\ninclusion: (manual|always)\n---\n", text)
    assert m, "front matter must be a bare inclusion line"
    for needle in ("Kiro Crew review", "Never approve or merge your own PR", "INKTERFACE_CATALOG_KEY", "trademarks",
                   "line by line", "render_preview.py"):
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
    # ask git itself, so any pattern shape (`*/.kiro`, `.k*`, a negation) is judged the way git judges it
    r = subprocess.run(["git", "check-ignore", "-q", ".kiro/steering/screen-review.md"], cwd=ROOT)
    assert r.returncode == 1, "the steering file must not be ignored (git check-ignore exit code)"


def test_docs_name_no_missing_tool_or_module():
    # the vendored plugin copy has no emulator: a doc that tells people to run it fails in a clean checkout
    for rel in (".kiro/steering/screen-review.md", "CONTRIBUTING.md", "README.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "screens.emulate" not in text, rel
        for tool in re.findall(r"python3? tools/(\w+)\.py", text):
            assert (ROOT / "tools" / f"{tool}.py").is_file(), (rel, tool)


def test_documented_render_command_runs_from_a_clean_checkout(tmp_path):
    # the exact command the review steering and CONTRIBUTING tell people to run, in a child process
    screen = next(p.name for p in sorted((ROOT / "screens").iterdir()) if (p / "screen.json").is_file())
    r = subprocess.run([sys.executable, "tools/render_preview.py", screen, "--out", str(tmp_path)],
                       cwd=ROOT, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    png = (tmp_path / f"{screen}.png").read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    assert struct.unpack(">II", png[16:24]) == (648, 480)
