# Writing and design for this site

Read this when drafting a new article or substantially revising one. For a small correction, consult only the relevant guidance and inspect the existing page.

## A useful article

Start with the reader's question and a concrete situation. Explain why the topic matters, then build the necessary concepts in a sensible order. A reader should be able to follow the explanation without knowing the learning-circle curriculum.

The established article layout provides:

- A clear title, short description, author, estimated reading time, and reviewed date.
- An opening that explains what the reader will understand and an optional short reading route.
- Meaningful sections with descriptive headings and stable anchors.
- Concrete examples, diagrams, and expandable explanations where they help.
- Linked sources, related reading, and navigation back to the collection.

Choose the number of sections, illustrations, glossary terms, and sources according to the topic. The existing guides are examples of the style, not length or content quotas. A small topic can be a short guide.

Use familiar words and explain technical terms when first needed. Connect mechanisms to observable behavior. Use paragraphs for explanation, lists for parallel or sequential information, and tables for comparisons. Keep caveats next to the claims they qualify. Avoid invented personal experience, claims of expertise, and unverified reports of model behavior.

Prefer distinctions that change what the reader understands or does: instructions versus source material, model output versus tool execution, a fluent explanation versus evidence, and a suggested patch versus a tested change. Explain limits through examples rather than generic warning paragraphs.

## Research and sources

Build the explanation from material actually inspected. Prefer original papers for experimental claims and current provider documentation for product behavior. Secondary explanations can help readers, but identify their role.

Record the extent reviewed: full article, selected sections, abstract, or unavailable content. Check source dates and important follow-ups when claiming current practice. Describe recommendations as recommendations. Keep measured results scoped to the studied models, task, sample, and period. Explain disagreements rather than averaging incompatible recommendations into a universal rule.

Connect important factual claims to source anchors using the existing citation pattern. Include enough context in the source list for the reader to know what each reference supports. A citation does not repair an unsupported claim. The reviewed date reflects the actual check date, using the user's current date context. Reading time is an estimate based on the final content.

Research notes should retain useful evidence and disagreements without copying whole manuals into the skill or website. Material committed here is public; use an external local location for private or raw working material and tell the user where it is.

## Examples that teach

Choose a concrete task that reveals the topic's mechanism and limitations. When workplace and coding perspectives both apply, give each enough substance to stand on its own. For a different topic, choose the most appropriate examples instead of forcing both categories.

Show the relevant input, expected outcome, a plausible failure, and the evidence used to judge the result. Distinguish missing information from a negative answer. Preserve uncertainty where sources or observations cannot resolve it.

For coding examples, identify the contract and relevant environment. Checks should distinguish the intended behavior from plausible incorrect implementations. Run the code shown on the page. Explain the practical limits of the checks; do not claim an entire system is correct because a small sample passes.

Illustrative responses, probabilities, forecasts, and traces need visible labels. Real model comparisons need actual prompts, identifiers, run dates, relevant settings, and transparent sample selection. Editing a collected answer for readability changes the artifact; disclose that editing or label the result illustrative.

## Reuse the page system

Inspect notes/ai-llms-and-agents.html, notes/getting-useful-answers.html, notes/notes.css, and styles.css before implementing. Reuse structure and classes without copying another article's text or metadata. Shared style changes need checks on existing consumers. Page-specific CSS belongs with the page when only that guide needs it.

Useful existing classes include note-hero, note-layout, note-content, note-section, note-toc, mobile-toc, deep-dive, note-callout, comparison-pair, note-figure, diagram-scroll, source-list, and glossary. The practical guide's useful-answers.css and useful-answers.js show an optional copy-button pattern; reuse it only if the new page benefits from it.

Provide relative links to the collection and related guides. Link the guide from the homepage Notes list and the relevant curriculum item. Update README for new files or changed preview instructions. Treat topic status as evidence of work reached, and keep TOPICS.md and corresponding HTML consistent when editing both.

## Diagrams and spacing

Use original SVG or HTML/CSS diagrams for relationships, flows, state, and comparisons. Choose raster imagery only when the content actually benefits from it. Diagrams should explain something more clearly than the nearby text.

Give images meaningful alternative text and captions that explain simplifications. Label illustrative data. Keep text within its canvas and cards, and make arrows or grouping match the intended relationships. Distinguish a sequence from a set of independent inputs.

Use readable mobile layouts or vertical variants when desktop diagrams become too dense. Reserve appropriate image dimensions. Avoid shrinking text into illegibility or causing page-wide horizontal overflow. Wide data tables can have a clearly bounded, keyboard-accessible scrolling region.

Keep paragraphs and examples comfortably spaced. Let long code lines wrap where that preserves understanding, or provide a bounded scroll region. Use native details/summary for optional depth. Interactive features should have visible keyboard focus, accessible labels, and useful fallback behavior. Reading and core comparisons should remain available without JavaScript.
