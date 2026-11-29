# AI Learning

My AI learning journey: practical experiments, session notes, and resources shared with friends and colleagues.

A compact homepage introduces the journey and makes room for future completed projects. The learning-circle plan and topic bank are starting ideas; no completed projects are listed yet. The full 14-session curriculum and 42 topic ideas remain available on a separate page.

## Website

GitHub Pages address: https://astromenic.github.io/ai-learning/

Changes are published after they are committed and pushed to the configured Pages branch.

Repository: https://github.com/AstroMenic/ai-learning

## Files

- `index.html`: the short introduction and collection of projects and ideas.
- `styles.css`: the responsive dark theme for the homepage.
- `learning-circle.html`: the full curriculum and browsable topic bank, linked from the homepage.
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

Add a linked entry to the project list in `index.html` when a real project is completed, and remove the empty state when the first one is published. Include a short description and a link to its write-up or repository. Update `learning-circle.html` to maintain the full curriculum. Update `TOPICS.md` as ideas progress from **Idea → Ready to try → Explored → Published**.

The topic cards in `learning-circle.html` and descriptions in `TOPICS.md` are maintained separately; changing one does not automatically update the other.

Keep the website, notes, resources, and small examples in this repository. Create a separate repository when an experiment grows into a standalone app, then link to it from the website. Keep private drafts and credentials outside the published site.

## Review local changes

```sh
git status --short
git diff -- README.md
```

New files appear in `git status` but do not appear in a normal `git diff` until staged. Review them directly in your editor or browser.
