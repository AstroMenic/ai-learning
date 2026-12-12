# AI Learning

My AI learning journey: practical experiments, session notes, and resources shared with friends and colleagues.

A compact homepage introduces the journey and makes room for future completed projects. The learning-circle plan and topic bank are starting ideas; no completed projects are listed yet. The full 14-session curriculum and 43 topic ideas remain available on a separate page.

## Website

GitHub Pages address: https://astromenic.github.io/ai-learning/

Changes are published when a reviewed pull request is merged into `main`. GitHub Pages serves the repository root directly; there is no website build step.

Repository: https://github.com/AstroMenic/ai-learning

## Reference notes

The first guide is [AI, LLMs, and agents](notes/ai-llms-and-agents.html). It covers the fundamentals in plain language, with nine original SVG diagrams, a glossary, and linked research and technical references. It is a standalone article rather than a session handout.

The companion guide is [Getting useful answers from AI](notes/getting-useful-answers.html). It gives equal attention to everyday work and coding, with source-based comparisons, five original responsive diagrams, reusable prompts, and guidance on verification, context, and permissions. All response examples are illustrative. Native expandable sections work without JavaScript; the optional script copies prompts and selects their text if clipboard access is unavailable.

## Chatbot build

[Building a chatbot](notes/building-a-chatbot.html) starts with one message and adds a [terminal loop in Step 2.1](notes/building-a-chatbot.html#terminal-loop). It then adds [conversation history in Step 2.2](notes/building-a-chatbot.html#conversation-history). Step 2.3 adds [a local reset with /new](notes/building-a-chatbot.html#new-conversation). The guide grows alongside the application.

The runnable code, pinned SDK dependency, setup instructions, and offline checks live in [examples/chatbot](examples/chatbot/README.md). The website remains static and needs no installation. Running the Python example locally requires Python 3.10+, its SDK dependency, and an OpenAI API account/key with available credits for live requests. Local settings load from examples/chatbot/.env; the shareable .env.example documents the fields. GitHub Pages publishes the documentation; it does not run Python or host the chatbot backend.

The conversation-history and reset increment passes twenty offline tests with simulated API responses. The guide includes workplace and coding exercises for readers to run and evaluate. The application is in progress and is not listed as a completed project.

## Embeddings, search, and RAG build

[Embeddings, search, and RAG · Step 2](notes/embeddings-search-and-rag.html) starts with a keyword-search baseline over nine selected paragraphs from our existing guides. The [runnable example](examples/rag/README.md) uses only Python's standard library; it needs no API key, installation, or network connection.

The example includes a fixed corpus, nine labeled questions, and an evaluation command. Its first recorded run retrieves supporting passages for 6 of 7 answerable questions and exposes a paraphrase miss and an unrelated match. Step 2 adds embedding search, a local document-vector cache, and a comparison over the same questions. It requires the pinned SDK dependencies and an OpenAI API key. Eighteen offline checks pass; live embedding quality remains unmeasured. Grounded answer generation is a later increment. This is an in-progress learning example.

## Files

- `index.html`: the short introduction and collection of projects and ideas.
- `styles.css`: the responsive dark theme for the homepage.
- `learning-circle.html`: the full curriculum and browsable topic bank, linked from the homepage.
- `notes/ai-llms-and-agents.html`: the illustrated reference article.
- `notes/getting-useful-answers.html`: the researched practical guide with workplace and coding examples.
- `notes/useful-answers.css`: prompt cards, annotated examples, and code formatting for the practical guide.
- `notes/useful-answers.js`: optional copy buttons; no model calls or data transmission.
- `assets/useful-answers/`: five original diagrams with mobile variants.
- `notes/notes.css`: article layout, typography, navigation, and mobile/print styles.
- `assets/ai-fundamentals/`: original diagrams used in the article.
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

## Publish through a pull request

1. Make changes on a feature branch and run the relevant checks below.
2. Review the changes, commit them, and push the feature branch.
3. Open a pull request against `main`. The repository owner reviews and merges it on GitHub.
4. Wait for GitHub Pages to deploy, then check the changed pages on the website.

Pages is configured to serve `main` at `/(root)`. Preserve `.nojekyll`, branch protection, and owner review controls. Keep local credentials out of tracked files; the repository and website are public.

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


## Project skill

The [ai-learning-guide skill](.agents/skills/ai-learning-guide/SKILL.md) provides the research, writing, illustration, verification, and review workflow for new guides. [AGENTS.md](AGENTS.md) records stable project facts and commands. Both are versioned here; no global configuration is changed.

Open this repository as your Codex workspace and invoke the skill, for example:

> Use $ai-learning-guide to research context engineering for the next guide. Start with findings and a proposed direction before building the page.

The skill follows the requested phase and existing authorization. It does not treat a writing request as permission to commit or publish. Its references describe the existing page style and relevant browser checks.

The dependency-free, read-only site checker can run from the repository root:

~~~sh
python3 .agents/skills/ai-learning-guide/scripts/validate_site.py --root .
python3 .agents/skills/ai-learning-guide/scripts/test_validate_site.py
~~~

The checker validates local references, HTML metadata, and SVG syntax. Source accuracy, external links, JavaScript behavior, and visual layout need separate checks. New skills may require starting a new Codex conversation in this workspace before they appear in the skill list.

## Maintain reference articles

Keep factual claims connected to their sources, distinguish illustrative examples from measured results, and update the reviewed date when the sources are checked again. Use relative links so articles work both locally and under the GitHub Pages project path. New notes belong in the homepage Notes list; they do not count as completed software projects.
