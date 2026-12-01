# AI Learning project

This is AstroMenic's public AI learning website: standalone reference guides, practical experiments, and ideas shared with friends and colleagues. Guides should stand on their own, in human language, with enough depth and evidence to be useful.

## Repository and publishing

- Repository: git@github.com:AstroMenic/ai-learning.git
- Website: https://astromenic.github.io/ai-learning/
- GitHub Pages serves static files from main at the repository root. There is no package installation or build step.
- Treat tracked content as public. Keep private drafts, credentials, personal data, and local machine configuration outside the repository.
- The .nojekyll marker supports direct static-file publishing. Preserve it.
- Main has protection rules and owner review controls. Keep them intact. The usual publishing workflow is a feature branch and PR, with the user merging on GitHub.

## Site structure

- index.html: short introduction, Notes list, completed-project state, and ideas.
- styles.css: shared dark theme and homepage styling.
- learning-circle.html: original curriculum and browsable topic bank; guides link from relevant entries.
- notes/: standalone guide HTML, shared notes.css, and any necessary page-specific CSS or JavaScript.
- assets/: original diagrams and other public page assets, organized by topic.
- TOPICS.md: editable topic bank. Its content and the HTML topic cards are maintained separately.
- README.md: project overview, preview, and publishing instructions.

A guide belongs in Notes. Add a completed software project only when one actually exists. Keep small examples here; standalone applications can use separate repositories linked from the website.

## Working on guides

Use the ai-learning-guide skill at .agents/skills/ai-learning-guide/SKILL.md for substantive guide work. Follow current user instructions for research, design, implementation, and Git actions. Save changes in this repository and make temporary artifact locations explicit when needed.

Use relative URLs that work both from local files and under /ai-learning/. Reuse the existing article layout, dark palette, mobile contents, and readable diagrams. Copy buttons and other enhancements should preserve reading when JavaScript is unavailable.

## Useful commands

Run these from the repository root:

~~~sh
git status --short --branch
git diff --check
python3 .agents/skills/ai-learning-guide/scripts/validate_site.py --root .
python3 .agents/skills/ai-learning-guide/scripts/test_validate_site.py
~~~

For a changed JavaScript file, use node --check followed by relevant interaction checks. Validate executable examples with their actual runtime. Review new files directly; unstaged new files are absent from a normal git diff.

Open index.html directly for a local preview, or serve the repository root with python3 -m http.server bound to 127.0.0.1. When checking Pages path behavior, use a preview that mounts the site under /ai-learning/; serving only at / does not verify the project prefix.
