# AI Learning Circle

My AI learning journey: practical experiments, session notes, and resources shared with friends and colleagues.

This static website contains a 14-session learning path and a growing bank of 42 topic ideas. It is a place to document what I learn, collect experiments, and share useful results.

## Website

Planned GitHub Pages address: https://astromenic.github.io/ai-learning/

The site will become available after the files are committed, pushed, and GitHub Pages is enabled.

Repository: https://github.com/AstroMenic/ai-learning

## Files

- `index.html`: the website, including its styles and browsable topic cards.
- `TOPICS.md`: the editable topic bank, displayed as formatted Markdown on GitHub.
- `.nojekyll`: tells GitHub Pages to serve the static files without Jekyll processing.
- `README.md`: project overview and publishing instructions.

No package installation or build command is needed.

## Preview locally

Open `index.html` in your browser. On macOS, from this repository folder:

```sh
open index.html
```

The topic-list link points to `TOPICS.md` on GitHub. Local edits to that file appear there only after they are committed and pushed.

## Enable GitHub Pages after review

1. Review the local changes, then commit and push the approved files to `main`.
2. Open the repository on GitHub and go to **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**.
4. Select branch **main** and folder **/(root)**, then click **Save**.
5. Wait for deployment to finish and use the website link shown on that screen.

On GitHub Free, this repository must be public to use GitHub Pages. A published Pages website is normally public, even when a paid plan allows a private source repository.

## Keep the journey growing

For each experiment or session, record:

- The date and question being explored.
- What was tried and which tools were used.
- Results, examples, and lessons learned.
- Useful resources and the next question to investigate.

Update `index.html` to share new material on the website. Update `TOPICS.md` as ideas progress from **Idea → Ready to try → Explored → Published**.

The topic cards in `index.html` and descriptions in `TOPICS.md` are maintained separately; changing one does not automatically update the other.

Keep the website, notes, resources, and small examples in this repository. Create a separate repository when an experiment grows into a standalone app, then link to it from the website. Keep private drafts and credentials outside the published site.

## Review local changes

```sh
git status --short
git diff -- README.md
```

New files appear in `git status` but do not appear in a normal `git diff` until staged. Review them directly in your editor or browser.
