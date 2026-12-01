---
inclusion: manual
---

# Screen review rules

How Kiro Crew reviews screen pull requests here. Manual inclusion: only a review session needs it, so it is included by name.
The contributor side: #[[file:CONTRIBUTING.md]]. Security model: #[[file:SECURITY.md]].

1. **Run what CI runs**, on the PR head: `python tools/check_vendor.py`, `python tools/validate.py --base origin/main`,
   `python -m pytest tests -q -p no:cacheprovider` (Python 3.14, Pillow 13.0.0). Quote the result lines.
2. **Render it and look.** `python tools/render_preview.py <id> --out out` writes `out/<id>.png` with the plugin's own renderer
   (code screens run through its guarded `run_code`, so there is no `--allow-code` step; the vendored copy needs no setup). Open the PNG
   and compare it with the committed `screens/<id>/preview.png`. Text must fit, nothing may be cut off, and sample data must make sense.
3. **Read the whole diff**, including `README.md` and `sample-data.json`. The folder name equals the `id`; `version` is bumped when
   packaged files changed.
4. **No trademarks or copyrighted art:** no logos, no real game titles, no franchise characters or fonts without a licence. Sample data
   uses made-up titles. The contributor must have the right to share every file, under MIT.
5. **Code screens (`screen.py`):** read every line. Standard library and Pillow only; it does nothing beyond drawing; the README's
   `## What the code does` matches the code. Say in the review that it was read line by line. The maintainer still reads it too (CODEOWNERS).
6. **Hygiene:** no secrets, local paths, Steam usernames or avatars, Wi-Fi names, or files over the limits.
7. **Post a GitHub review** (comment type) whose body starts with `Kiro Crew review`: what was run and the result, findings (blocking
   first), and a verdict: `ready for the maintainer`, `changes requested`, or `needs the maintainer`.
8. **Never approve or merge your own PR**, and never merge a screen PR at all: the maintainer's code-owner review is required and the final say is theirs.
9. **Never touch signing:** the `INKTERFACE_CATALOG_KEY` secret, `catalog-pubkey.txt`, `tools/sign_index.py` and the publish workflow change only
   by the maintainer's hand. A PR that edits them gets `needs the maintainer` and a line-by-line read.
10. **Security reports** do not belong in public issues: point to a private security advisory (see SECURITY.md).
