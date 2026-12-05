# Research method and index

Study date: 2026-12-05. The research set contains **75 curated public websites**, **23 distinct upstream skill manifests**, **22 graphics/animation-related libraries**, **88 original GSAP recipes (48 scroll-linked)**, and **four user-supplied video studies**. This is a broad design reference set, not a traffic-ranked list of the world's 75 most popular websites, an exhaustive audit of every page, or a benchmark of every library.

## What was actually examined

The website study opened primary public pages for semantic content and attempted visual inspection in the cloud browser for all 75. Researchers inspected rendered screenshots where available, including partial pages, missing-media states, access errors, and authenticated-state differences. They recorded evidence boundaries per site. Some sites blocked access; some visual evidence covers only the initial viewport. Do not infer complete responsive behavior, unseen sections, exact computed spacing, source code, or animation engines from those views.

Some entries also contain historical screenshot comparisons. These are clearly separated from current cloud-browser findings. Do not use an old image as proof of today's live design. Exact pixel/token measurements are not asserted unless measured; spacing descriptions are qualitative. Motion catalog recipes are **original proposals**, not claims that the studied sites use GSAP or those effects.

The skill research read actual upstream `SKILL.md` manifests, records the scope examined, and stores source hashes where available. It does not claim that every supporting file in every source repository was reviewed. The library study examined official documentation/canonical repositories; it did not benchmark or implement all libraries. Cross-client instructions were verified from documentation, not tested by installing every client.

The video study inspected sampled decoded frames across all four supplied clips and temporal differences between them. This reveals composition and changing states; it does not identify the original renderer or prove that the source videos were produced entirely in code. See [video-study.md](video-study.md) for timestamps and translations.

## Read by task

| Need | Read |
|---|---|
| SaaS/developer/tool interfaces | [Websites 01–25](websites-01-25.md) |
| Commerce/travel/product/service journeys | [Websites 26–50](websites-26-50.md) |
| Education/editorial/culture/nonprofit/studio work | [Websites 51–75](websites-51-75.md) |
| Product-specific direction | [Design system](design-system.md), [page archetypes](page-archetypes.md) |
| Animated code illustration | [Video study](video-study.md), [illustration playbook](illustration-playbook.md) |
| GSAP section treatment | [Motion catalog](motion-catalog.md) |
| Renderer choice | [Libraries](libraries.md) |
| Other skill lessons | [Skill study](skills-study.md) |
| Client install behavior | [Platforms](platforms.md) |

The corresponding JSON files are searchable indexes, not full website snapshots. Select a few relevant references and derive a new composition. Do not paste 75 references into every website prompt.

## Evidence vocabulary

- **Current cloud visual:** a rendered page or partial viewport was actually inspected. Scope and missing assets matter.
- **DOM/text:** extracted semantic order, links, headings and content. Does not establish color, spacing or animation.
- **Historical visual:** a screenshot from a separate time/source was inspected. Does not establish current appearance.
- **Blocked/limited:** a navigation error, verification wall, authenticated state or incomplete rendering prevented the intended inspection. It is not a successful visual review.
- **Transfer/recommendation:** an original design proposal derived from the lesson, not an observed fact about the source.

## Reuse and freshness

All included writing, recipes and example code are original. Third-party websites, names and skills are referenced for study; their text, source files, logos, videos and images are not relicensed or redistributed. MIT covers this repository's original material only. Runtime dependencies retain their own licenses, including GSAP. Recheck changed products and APIs before using a reference in a new project.

For future refreshes record date, URL, inspection method, observed state, viewport if known, and the exact limit. Preserve the distinction between observation and recommendation. Never upgrade an evidence label because an inferred design sounds plausible.

For the December refresh, see the [cloud-browser supplement](browser-supplement.md), [24-skill comparison](design-skills-update.md), and [all-frame numeric archive with visual beat map](video-frame-analysis.md).

Read the [live 75-site audit](live-audit-75.md) for the December 5 refresh: 150 desktop/mobile attempts, live measured coverage, and explicit fallback or access gaps. The [CSV](live-audit-metrics.csv) preserves the measurements; these are not claims of GSAP use by the reference sites.
