---
name: ai-learning-guide
description: "Use when researching, writing, illustrating, or updating standalone AI guides and their collection entries in AstroMenic's ai-learning project."
---

# AI Learning Guide

Turn an AI topic into a useful, source-supported guide that fits this website. Follow the user's requested phase: discussion, research, implementation, or publication. Read the repository's AGENTS.md for project facts and commands.

## Establish the task and workspace

- Confirm the actual repository root, current branch, working-tree changes, and relevant existing pages before editing. Use the repository named by the user; a session's working directory may belong to another project.
- State where deliverables will be saved. Save reviewable work in the repository as it develops. If permissions or tooling require temporary artifacts, explain their location and synchronize reviewable files promptly. Research notes intended for the repository must be suitable for its public audience.
- Use the current conversation to determine the topic, audience, depth, and action boundaries. Resolve ordinary editorial choices yourself. Ask only for missing information that materially changes the result, while continuing independent work.
- A research-only request ends with findings and a proposed direction. A request to build an already-discussed guide authorizes local implementation without repeating design approval. Small edits need only the relevant parts of this workflow.

## Research and shape the guide

For new substantive claims, consult current primary research and official technical documentation. Read the relevant material rather than collecting links. Record source identity, publication/update date when available, access date, and extent reviewed. Distinguish provider recommendations, experimental findings, and editorial explanations. Keep model, task, and historical limits attached to research claims. If retrieval fails, report the gap and omit unsupported claims.

Read [writing and design guidance](references/writing-and-design.md) when drafting or substantially revising an article. Choose examples that explain the topic. Give workplace and coding examples balanced attention when both fit; choose depth and illustration count according to the material. Keep a useful guide independent of sessions unless the user requests a session format.

Label illustrative responses, numbers, traces, and diagrams. For real model runs, preserve the actual prompt, model/product identifier, run date, relevant settings, and selection method. Do not describe an edited or invented response as a collected result.

## Build a reviewable page

Reuse the existing article layout and shared styles. Add page-specific assets only where needed. Keep relative links compatible with the GitHub Pages project path, mobile reading, accessible diagrams, and useful reading without JavaScript. Add interactions when they improve understanding; use native expandable sections where sufficient.

Link published guides from the homepage Notes list and the relevant learning-circle entry. Update README when files or usage change. Preserve the honest completed-project state: an article is not a completed software project. Inspect topic-bank relevance before changing TOPICS.md; its Markdown and HTML representations are maintained separately.

## Verify and report

Run the read-only [site validator](scripts/validate_site.py) with an explicit repository root. It checks local links, anchors, IDs, HTML metadata, image descriptions, and SVG syntax; it does not check source accuracy, external URLs, CSS assets, or browser layout. Read [verification guidance](references/verification.md) for the relevant browser and executable-example checks.

Review the final diff and new files. Report the page path, meaningful changes, checks actually run, limitations, and Git state. During longer work, give concise progress updates about completed artifacts and remaining work.

Commit, push, and open PRs when authorized by the current task or existing conversation. Preserve the user's review boundary; do not infer publication from a request to write. When publication is requested, use a feature branch and a PR against main, honor existing branch protection, and verify the resulting URL and commit. Leave merging to the user unless explicitly requested. A prior authorization does not need another confirmation.
