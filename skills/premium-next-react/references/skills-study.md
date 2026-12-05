# Study of 23 design, UX and frontend agent skills

Reviewed on 2026-12-05. This is an original comparative study, not a bundle of third-party skills. The 23 entries are distinct upstream manifests from seven repositories maintained by six author groups. They cover visual design, UX, implementation, motion and verification; they are not 23 independent endorsements of “elite” quality or popularity. No star ranking was used.

## Contents

- [Method and boundaries](#method-and-boundaries)
- [Disciplines covered](#disciplines-covered)
- [Skill studies](#skill-studies)
- [Synthesis](#synthesis)

## Method and boundaries

Fetch canonical raw manifests, read the stated sections, compare decisions with this project’s constraints, and record what to adopt or reject. Full dependency trees were not audited or executed. A manifest SHA-256 is recorded in `skills-study.json` so a later researcher can distinguish the observed text from changed upstream content. Links point to the moving upstream branch; hashes identify the exact manifest bytes observed here.

Canonical taste-skill is [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill); older style variants were read from that author’s separate [taste-skill-classics](https://github.com/Leonxlnx/taste-skill-classics) repository. Impeccable is counted once, not once per subcommand. Failed raw URLs for older ibelick/ui-skills paths were excluded from the count, even though indexed search copies existed.

No upstream prose, scripts, templates, assets or databases are redistributed. The notes are original summaries. Upstream license observations below are metadata observations, not a claim that this package’s license covers third-party material. Check each upstream license and notices before importing any code. The GSAP skill repository’s MIT license is separate from the GSAP runtime’s license.

## Disciplines covered

| Discipline | Sources studied | Applied requirement |
|---|---|---|
| Brief discovery and UX strategy | frontend-design, impeccable | Identify the product, audience and primary action before layout |
| Information architecture | taste, writing-guidelines | Give every section a distinct product question to answer |
| Typography | frontend-design, minimalist-ui | Define hierarchy, width, leading and fallback behavior |
| Spacing, alignment and grids | taste, high-end-visual-design | Use shared edges and deliberate responsive rearrangement |
| Color and token design | theme-factory, brand-guidelines | Give tokens semantic roles; invent this brand’s system |
| Component design | composition-patterns | Compose explicit variants; separate artwork and real controls |
| Accessibility and forms | web-design-guidelines, ui-ux-pro-max | Preserve semantics, keyboard access, focus and error feedback |
| Responsive interaction | ui-ux-pro-max, classic style skills | Design touch behavior and small-screen reading order explicitly |
| Motion choreography | gsap-core, gsap-timeline, gsap-scrolltrigger | Plan and verify meaningful GSAP behavior in each section |
| Procedural illustration | algorithmic-art, canvas-design | Create original deterministic geometry and visual narratives |
| UX writing | writing-guidelines | Use precise labels and grounded claims |
| Frontend performance | react-best-practices, vercel-optimize | Measure costs and keep large graphics out of the critical path |
| Lifecycle correctness | gsap-react | Scope and clean animations through navigation/remounts |
| Testing and critique | webapp-testing, impeccable | Inspect the actual result and record limits honestly |

## Skill studies

### 01. design-taste-frontend

Source: [taste manifest](https://github.com/Leonxlnx/taste-skill/blob/main/skills/taste-skill/SKILL.md).

**Studied:** Manifest: house rules, business classification, page plans, workflow and reference map.

**Transfer:** Start from the actual business, give content consistent edges, stage a small number of signature moments, and inspect rendered breakpoints. Its current primary manifest is design-taste-frontend in Leonxlnx/taste-skill.

**Reject or adapt:** Reject its compulsory photographs, fixed viewport-sized sections, and tech-only permission for code art: those conflict with this package. Transfer reasoning, not the same visual formula.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 02. impeccable

Source: [impeccable manifest](https://github.com/pbakaus/impeccable/blob/main/plugin/skills/impeccable/SKILL.md).

**Studied:** Manifest: setup, modes, commands, routing and preservation rules.

**Transfer:** Decide whether the surface persuades, supports a task, teaches, or exhibits work; scale visual expression to that purpose. Separate design critique from implementation, accessibility and performance auditing.

**Reject or adapt:** Do not count its many verbs as separately researched skills. Do not import its binary launcher or assume its screenshot tests ran here.

**License observation:** Apache 2.0. No upstream files copied into this package.

### 03. frontend-design

Source: [frontend-design manifest](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md).

**Studied:** Manifest: subject grounding, design principles and planning process.

**Transfer:** Let subject matter determine type, color, composition and the hero. Record a compact design direction before implementation; critique the actual render for habitual layouts and boilerplate copy.

**Reject or adapt:** Reject blanket font bans and inherited anti-pattern lists as substitutes for judgment. The source favors sparse passive motion; this package instead requires purposeful GSAP per section, with controlled intensity.

**License observation:** Complete terms in LICENSE.txt. No upstream files copied into this package.

### 04. web-artifacts-builder

Source: [web-artifacts-builder manifest](https://github.com/anthropics/skills/blob/main/skills/web-artifacts-builder/SKILL.md).

**Studied:** Full SKILL.md.

**Transfer:** Organize substantial interactive work as React components, preserve routing and state boundaries, then produce a runnable deliverable. Its distinction between an elaborate app and a single-file artifact is useful.

**Reject or adapt:** Do not copy its historical React/Tailwind pins into every project. Do not make visual testing optional for this package or bundle a production Next.js app as one HTML file.

**License observation:** Complete terms in LICENSE.txt. No upstream files copied into this package.

### 05. webapp-testing

Source: [webapp-testing manifest](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md).

**Studied:** Full SKILL.md.

**Transfer:** Inspect rendered state before selecting controls; run the app, exercise real interactions, collect screenshots and inspect logs. Keep server lifecycle separate from test actions.

**Reject or adapt:** Do not blindly wait for networkidle on apps with persistent connections. Use the host-authorized browser and observable readiness; tool availability does not prove tests passed.

**License observation:** Complete terms in LICENSE.txt. No upstream files copied into this package.

### 06. brand-guidelines

Source: [brand-guidelines manifest](https://github.com/anthropics/skills/blob/main/skills/brand-guidelines/SKILL.md).

**Studied:** Full SKILL.md.

**Transfer:** Use explicit color roles and typography roles with dependable fallbacks. A brand system is a repeatable mapping from purpose to visual treatment, not a mood adjective.

**Reject or adapt:** The source is specifically Anthropic branding. Do not import its palette, fonts or identity as a universal premium website style.

**License observation:** Complete terms in LICENSE.txt. No upstream files copied into this package.

### 07. theme-factory

Source: [theme-factory manifest](https://github.com/anthropics/skills/blob/main/skills/theme-factory/SKILL.md).

**Studied:** Full SKILL.md.

**Transfer:** Define a coherent palette and font pairing, then apply it consistently. A theme should be inspectable and may be created specifically for a brief.

**Reject or adapt:** Do not force the visitor into a preset aesthetic or force the builder to stop for a theme choice when the brief already supplies direction. Do not reuse its showcase assets.

**License observation:** Complete terms in LICENSE.txt. No upstream files copied into this package.

### 08. canvas-design

Source: [canvas-design manifest](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md).

**Studied:** Manifest: philosophy creation and composition principles.

**Transfer:** Translate a clear visual premise into form, scale, rhythm and negative space. For web, use CSS layout and authored SVG geometry to make the composition responsive.

**Reject or adapt:** Its output is static PNG/PDF and it is not a web implementation skill. Transfer composition lessons only; do not produce image-based website sections or copy an artist.

**License observation:** Complete terms in LICENSE.txt. No upstream files copied into this package.

### 09. algorithmic-art

Source: [algorithmic-art manifest](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md).

**Studied:** Manifest: philosophy and generative-process guidance.

**Transfer:** Build original forms from seeded noise, fields, particles and constrained randomness. Deterministic seeds make screenshots, reduced-motion states and bug reproduction repeatable.

**Reject or adapt:** Do not ship the source’s interactive parameter viewer in the product illustration. This package requires autonomous, button-free artwork, appropriate semantic explanation and bounded work per frame.

**License observation:** Complete terms in LICENSE.txt. No upstream files copied into this package.

### 10. vercel-composition-patterns

Source: [composition-patterns manifest](https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md).

**Studied:** Full SKILL.md.

**Transfer:** Prefer explicit variants and composition over components with many unrelated boolean switches. Keep animation structure separate from product data and interactive state.

**Reject or adapt:** Do not force compound context components onto a trivial static section. Apply React-version-specific API advice only after checking the installed version.

**License observation:** MIT. No upstream files copied into this package.

### 11. vercel-react-best-practices

Source: [react-best-practices manifest](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md).

**Studied:** Manifest: priority matrix and rule summaries.

**Transfer:** Address loading waterfalls and large client bundles before micro-optimizing. Defer heavy graphics, keep server data close to server components, and avoid React state updates for every animation frame.

**Reject or adapt:** Do not interpret a checklist as proof of good Core Web Vitals. Measure the built route; investigate real bottlenecks and retain accessible server-rendered content.

**License observation:** MIT. No upstream files copied into this package.

### 12. vercel-react-view-transitions

Source: [react-view-transitions manifest](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-view-transitions/SKILL.md).

**Studied:** Manifest: purpose, pattern ordering, availability and core concepts.

**Transfer:** A transition should explain identity, hierarchy or state change. Forward/back movement should mean navigation depth, while unordered tabs should avoid false directional meaning.

**Reject or adapt:** View Transitions do not satisfy the mandatory GSAP layer. Verify framework/browser support; never let two animation systems write the same transform at once.

**License observation:** MIT. No upstream files copied into this package.

### 13. vercel-optimize

Source: [vercel-optimize manifest](https://github.com/vercel-labs/agent-skills/blob/main/skills/vercel-optimize/SKILL.md).

**Studied:** Manifest: doctrine, prerequisites, support table and collection pipeline.

**Transfer:** Rank performance work from measurements and route-specific evidence. Distinguish candidate improvements from confirmed results; use version-matched framework documentation.

**Reject or adapt:** This is deployment optimization, not visual design. Do not require Vercel, account access, paid observability or production data for a local website build.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 14. web-design-guidelines

Source: [web-design-guidelines manifest](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md).

**Studied:** Full manifest plus bundled references/command.md.

**Transfer:** Audit semantics, keyboard focus, form labels/errors, reduced motion, text overflow, deep links and layout stability. Pin the review rules so an audit can be reproduced.

**Reject or adapt:** Do not copy every house style as universal UX law. In particular, a button-free illustration must be finite or scroll-driven; endless autoplay requires an accessible pause strategy outside the artwork.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 15. writing-guidelines

Source: [writing-guidelines manifest](https://github.com/vercel-labs/agent-skills/blob/main/skills/writing-guidelines/SKILL.md).

**Studied:** Full manifest plus upstream command.md.

**Transfer:** Give each page a reader goal and content plan, use concrete action labels, and remove vague claims. Explain the next step in errors and adapt voice to the type of page.

**Reject or adapt:** Do not mechanically impose another company’s punctuation or heading capitalization. Product facts, prices, testimonials and quantified outcomes need real supplied evidence.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 16. ui-ux-pro-max

Source: [ui-ux-pro-max manifest](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md).

**Studied:** Manifest: priority rules, search workflow and domain routing.

**Transfer:** Search narrowly for the product, audience and technology stack; select a compatible system from the results. Accessibility, touch behavior and performance should outrank ornamental style.

**Reject or adapt:** Its corpus counts are upstream claims, not our independent quality benchmark. Do not mix unrelated palettes from repeated searches, copy databases, or install its CLI automatically.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 17. high-end-visual-design

Source: [soft-skill manifest](https://github.com/Leonxlnx/taste-skill-classics/blob/main/skills/soft-skill/SKILL.md).

**Studied:** Classic manifest: core directive, archetypes, mobile overrides and component guidance.

**Transfer:** Depth and spatial rhythm can help distinguish hierarchy; asymmetric compositions need explicit small-screen rearrangement. Study this as an opt-in aesthetic case, not a default.

**Reject or adapt:** Reject exaggerated price/quality claims, assumed premium font availability, dice-roll style selection, compulsory blur and blanket bans on easing or fonts. This is an archived classic variant.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 18. minimalist-ui

Source: [minimalist-skill manifest](https://github.com/Leonxlnx/taste-skill-classics/blob/main/skills/minimalist-skill/SKILL.md).

**Studied:** Classic manifest: constraints, typography, palette and component specifications.

**Transfer:** A limited palette and contrast in typographic roles can make dense product content legible. Consistent internal spacing and restrained decoration help content lead.

**Reject or adapt:** Reject a compulsory warm palette, universal bento layouts, exact inherited radii and brand-independent font bans. Minimalism does not justify short, incomplete product pages.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 19. industrial-brutalist-ui

Source: [brutalist-skill manifest](https://github.com/Leonxlnx/taste-skill-classics/blob/main/skills/brutalist-skill/SKILL.md).

**Studied:** Classic manifest: archetypes, typography, color and layout sections.

**Transfer:** Study how strong type and visible structure establish a visual premise. Select a coherent grid and distinguish macro headings from data labels.

**Reject or adapt:** Do not default to tiny all-caps telemetry, military ornament, gratuitous scanlines or excessive negative tracking. Keep readable body sizes and choose a subject-appropriate original style.

**License observation:** No license field in manifest; inspect repository license before reuse. No upstream files copied into this package.

### 20. gsap-core

Source: [gsap-core manifest](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-core/SKILL.md).

**Studied:** Manifest: methods, vars, targets, easing, responsive/reduced-motion sections.

**Transfer:** Choose to/from/fromTo deliberately, scope targets, reuse easing tokens, and branch with matchMedia. A motion system needs stable start/end states and a meaningful reduced-motion variant.

**Reject or adapt:** Do not let a library recommendation override user constraints. Do not hide all content in CSS awaiting JavaScript or apply long stagger chains to essential text.

**License observation:** MIT. No upstream files copied into this package.

### 21. gsap-timeline

Source: [gsap-timeline manifest](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-timeline/SKILL.md).

**Studied:** Full SKILL.md.

**Transfer:** Use labeled timelines and position parameters to express causality and overlap. Put ScrollTrigger on the owning timeline; nested segments should have one source of playhead control.

**Reject or adapt:** Reject setTimeout chains, hundreds of unrelated delays and child tweens competing with a scroll-controlled parent. Keep the storyboard understandable without watching it.

**License observation:** MIT. No upstream files copied into this package.

### 22. gsap-scrolltrigger

Source: [gsap-scrolltrigger manifest](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-scrolltrigger/SKILL.md).

**Studied:** Manifest: registration, trigger options, horizontal scroll, refresh and cleanup.

**Transfer:** Distinguish scroll-scrubbed progression from enter/leave playback. Pin a stable parent, animate its children, use linear mapping for horizontal container animations, and refresh when geometry changes.

**Reject or adapt:** Do not copy the current malformed horizontal example (Max.max and pixel distance passed to xPercent). Measure x distance, check primary API docs, and clean only this component’s triggers rather than globally killing all triggers.

**License observation:** MIT. No upstream files copied into this package.

### 23. gsap-react

Source: [gsap-react manifest](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-react/SKILL.md).

**Studied:** Full SKILL.md.

**Transfer:** Use useGSAP with a component scope, register the hook, revert owned animation state, and wrap deferred animation creation in contextSafe. Keep browser-only work out of server rendering.

**Reject or adapt:** contextSafe does not remove your event listeners or cancel your external async tasks. Clean those separately; do not assume Strict Mode remounts and route changes are safe without testing.

**License observation:** MIT. No upstream files copied into this package.

## Synthesis

Do not concatenate every skill into one giant prompt. Their directions conflict: some prescribe photography, some ban motion unless requested, some impose one palette, and some use other animation engines. This package keeps the user’s React/Next.js, code-only visuals, GSAP and button-free illustration requirements as the controlling brief.

The resulting workflow is: clarify missing product facts; write the page and motion plan; establish this project’s tokens; build complete product-specific sections; implement GSAP with lifecycle ownership; render original code illustrations; verify responsive behavior, accessibility and performance; then critique the rendered result. Being distinctive is a result to inspect, not a word to repeat in instructions.
