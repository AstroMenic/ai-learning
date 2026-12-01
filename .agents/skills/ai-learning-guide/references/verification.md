# Verify the actual deliverable

Read this when completing a guide or changing its layout, assets, or interactions. Scale checks to the change. A source correction does not require rebuilding the site or writing a test that matches the new sentence.

## Static checks

Run from the repository root:

~~~sh
python3 .agents/skills/ai-learning-guide/scripts/validate_site.py --root .
git diff --check
~~~

The validator is dependency-free and read-only. It reports invalid local targets and HTML anchors, duplicate IDs, unresolved ARIA references, missing titles or language metadata, missing image alt attributes, malformed SVG files, and local links escaping the site root. It accepts relative URLs and absolute paths within the configured Pages prefix. Use --help for targeted pages and a different prefix.

It does not fetch external links, verify citations against source text, inspect CSS url() references, execute JavaScript, check text contrast, or prove that diagrams fit their cards. Check those where relevant. Untracked files need direct review; git diff alone excludes them.

For changes to the validator itself, run:

~~~sh
python3 .agents/skills/ai-learning-guide/scripts/test_validate_site.py
~~~

The tests use disposable directories to verify valid sites and concrete failure cases. They must not create artifacts in the published site or write outside their temporary directories.

## Browser checks

Use available browser tooling; do not assume a particular installed browser binary or package. For new pages or substantive layout changes, inspect a desktop layout, a tablet-sized layout, and phone widths including a narrow phone. The earlier guides were checked at 1440, 1024, 390, and 320 pixels; those are useful reference sizes, not mandatory product breakpoints.

Confirm that:

- The page and long headings fit without page-wide horizontal overflow.
- Images load and diagram labels fit their canvas and cards.
- The contents links reach the intended sections.
- Expandable explanations, keyboard navigation, and any copy buttons work.
- Clipboard rejection or unavailable JavaScript leaves usable content.
- Homepage → guide → anchored topic → collection works under /ai-learning/.

Check a local-file preview if the page is intended to support opening HTML directly. Review print behavior when changing print styles or when export is part of the task. Inspect screenshots rather than relying only on DOM measurements. Stop temporary servers and browser processes you started when finished, unless the user needs the preview kept available.

If a browser check is unavailable, report that limitation. Do not substitute successful HTML parsing for a claim that the visual layout was checked.

## Executable examples and factual review

For code shown in an article, run the exact relevant example with its actual runtime. If the article compares implementations, verify that the checks distinguish the working version from the illustrated failures. Keep temporary test fixtures outside the repository unless maintaining them is part of the deliverable.

For substantive factual claims, check supporting sources and preserve the limits of their evidence. Historical papers, provider recommendations, and current observations serve different purposes. An externally linked URL is not evidence that its contents were read or support the nearby claim.

## Git actions

The user controls whether local work is committed or published. When those actions are already authorized, complete them without repeating confirmation. Inspect existing changes before staging and select only the intended files. Use a feature branch for a PR against main. Preserve existing protection rules and do not force-push to resolve an ordinary rejection.

Write the PR description around the final change and its relevant evidence. Use a body file or structured argument to preserve multiline text. Verify the pushed commit, clean local state, PR base/head, and URL. Leave the PR for the user's merge unless merging is explicitly requested.
