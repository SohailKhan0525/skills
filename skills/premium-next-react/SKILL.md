---
name: premium-next-react
description: Design, build, and refine distinctive websites with Next.js or React, Motion (formerly Framer Motion), original art direction, animated illustrations, and optional Three.js. Use for portfolios, studios, agencies, brands, services, editorial sites, product launches, and website redesigns, especially requests for premium, polished, Awwwards-inspired, non-generic, or non-AI-looking results. Covers responsive composition, typography, real content, purposeful animation, accessibility, performance, and working website interactions. Not a SaaS starter or a requirement to add accounts, billing, or dashboards.
---

# Premium Next.js & React

Build a website with a recognizable point of view and a complete visitor journey. Treat “premium” as a standard of composition, detail, behavior, and speed. Do not equate it with dark mode, expensive libraries, spectacle, or an award claim.

## Read only what the task needs

| Task | Resource |
| --- | --- |
| Choose concept, composition, typography, copy, and responsive behavior | [Art direction](references/art-direction.md) |
| Turn the concept into reusable tokens, component states, and finished routes | [Design system and states](references/design-system-and-states.md) |
| Learn from the supplied references without copying their identity | [Research notes](references/research-notes.md) |
| Implement in Next.js or an existing React project | [Framework tracks](references/frameworks.md) |
| Build animation with Motion or an installed Framer Motion version | [Motion](references/motion.md) |
| Create original illustrations or justify optional WebGL | [Illustration and 3D](references/illustration-and-3d.md) |
| Review before delivery | [Quality gates](references/quality-gates.md) |
| Record decisions for a substantial build | [Design brief template](assets/design-brief.md) |

For a small correction, read the affected reference and make the correction. Do not turn every task into a redesign. For a new site or substantial redesign, follow the sequence below.

## 1. Establish the website's job

Inspect repository instructions, package manifest, lockfile, router, existing components, assets, fonts, and content before choosing tools. Preserve working behavior and the user's existing brand unless asked to change it. This skill targets Next.js and React; do not silently migrate a different framework.

Identify the audience, subject, primary visitor action, required pages, available evidence/assets, and constraints. Distinguish a portfolio, editorial publication, service business, brand site, and product launch. A SaaS reference does not make the requested website a SaaS application. Do not add authentication, billing, subscriptions, or dashboards unless requested separately.

Identify each page's role and how visitors arrive. A campaign can focus on one offer; a homepage, archive, or publication may support several legitimate intentions. Record what visitors already know and what they still need to understand, trust, compare, or do. Use those unanswered questions to select content and emphasis.

Ask only for information that blocks a correct result. Otherwise state brief assumptions and build. When assets are missing, choose an original typographic/SVG treatment or licensed/generated imagery where available. Do not use empty image placeholders as the final design.

Define the visitor journey in one line, such as “inspect selected work → understand the studio's approach → send a project enquiry.” Map every primary action to an implemented route, real destination, or honest unavailable state. Do not promise business results, award wins, or revenue timelines.

## 2. Choose an art direction before components

Read the art-direction reference. Form two materially different concepts internally, then choose the better fit and explain it in two or three sentences. Do not ask the user to choose unless they requested options or a material brand decision is unresolved.

Record:

- A specific idea rooted in the site's subject and audience.
- A composition strategy, type hierarchy, palette logic, density, and image treatment.
- One recognizable visual motif and, where useful, one signature interaction.
- What the site will deliberately leave out.

Make the concepts differ in composition and visual language, not just accent color. Use the brief template for larger work; keep small-task notes in the conversation. A provided design system overrides speculative restyling.

Apply the substitution test: if another brand name and generic photographs can replace the current ones without changing the design, make the concept more specific. Learn hierarchy and craft from Linear and Raycast; do not reproduce their layouts, copy, logos, assets, or presumed stack.

## 3. Write the page before decorating it

Choose sections by visitor questions, not a preset landing-page sequence. A photographer may need selected projects and credits; a restaurant may need atmosphere, menu, location, hours, and reservations; a launch may need a tangible demonstration and specifications. Include only sections with a clear purpose.

Write concise, domain-specific headings and copy. Show useful detail: material, process, place, project role, availability, dimensions, or a real result as appropriate. Never invent testimonials, awards, customer logos, client work, ratings, availability, or statistics. Distinguish sample content from real claims.

Design with believable content lengths and actual image proportions. Create at least three distinct section compositions on a long page when its content warrants them. Do not manufacture sections to meet a quota. Alternate emphasis and density intentionally; avoid a page composed entirely of identical rounded cards.

## 4. Build the static composition first

Read the matching framework track. Implement semantic landmarks, navigation, real content, responsive layout, and the complete main action before adding spectacle. Keep the primary heading, value, navigation, and action available in initial HTML where the framework supports it.

Create semantic design tokens for surfaces, text, accents, spacing, type, borders, radii, and motion. Derive them from this concept rather than importing a universal “premium palette.” Use a small, coherent font set with lawful assets and readable fallbacks. Use fluid typography with sensible maximums and text measures. Keep component primitives accessible while giving their styling a deliberate identity.

For substantial builds, read the design-system reference and define a compact token contract before repeating components. Name text and layout roles, specify responsive behavior, and implement shared variables/classes. Inspect optical alignment and closely nested geometry; consistency should support this concept rather than force every website into the same values.

Compose mobile intentionally. Reflow layouts, select useful image crops, simplify decorative density, and preserve reading order; do not merely shrink the desktop canvas. Verify long headings, wrapped navigation, touch controls, zoom, and content overflow. Preserve a normal cursor and native scrolling by default.

## 5. Add purposeful motion and illustration

Read the motion reference. Use the installed animation library when sound. For a new Motion implementation, use the `motion` package and its React entry points; modern Motion continues Framer Motion. Do not install both engines to satisfy two names. Consult current official docs for the installed version before changing APIs.

Write a short motion plan: trigger, object, purpose, duration/response, interruption behavior, mobile behavior, and reduced-motion alternative. Animate hierarchy, causality, spatial continuity, or a meaningful brand idea. Keep one dominant animated focal point per viewport. Use restrained hover/focus feedback and a single authored visual moment where it earns its place.

Keep core text and actions immediately readable. Do not hide an entire page behind entrance animations or JS hydration. Avoid scroll hijacking, forced preloaders, blanket stagger on every element, trailing custom cursors, and perpetual decorative movement by default. Preserve keyboard and touch equivalents to hover interactions.

Use an original SVG or DOM illustration when it explains the subject or strengthens the identity. Give it a readable static state. Use Three.js/React Three Fiber only when depth, lighting, or spatial interaction materially improves the idea and the performance budget supports it. Provide a usable fallback and load it independently of essential content. See the illustration reference for the decision and failure paths.

Respect reduced motion explicitly, including SVG drawing, parallax, video, and canvas loops; a single global option does not cover every effect. Pause optional activity offscreen and in hidden tabs. Remove an effect when it harms readability, responsiveness, or the main action.

## 6. Complete website behavior

Make navigation, mobile menus, anchors, galleries, accordions, filters, and forms work wherever included. Use semantic links for navigation and buttons for actions. Prefer the project's accessible primitives for dialogs and menus; preserve focus, Escape handling, and return focus.

For contact, booking, newsletter, or commerce links, use the agreed destination/service. Never simulate a successful submission as if something was sent. If no endpoint is provided, complete the UI and validation, clearly expose the integration boundary, and state the limitation. Do not invent a database or service requirement for a simple site.

Include relevant pending, empty, invalid, error, success, and offline/failure behavior. A static presentation needs fewer states than an interactive gallery; scope them to actual functionality. Keep secrets out of client bundles and validate real form submissions server-side at their service boundary.

Map included components to their actual states and input methods. Make confirmations specific and errors actionable; preserve user input and focus through recovery. Finish the surrounding routes too: current navigation state, direct URLs, unknown-route recovery, favicon, metadata, and real footer destinations. Include legal or consent material only when applicable and supplied or verified.

## 7. Inspect and revise the rendered result

Use [quality gates](references/quality-gates.md). Run the repository's relevant lint, type, build, and existing interaction checks. Inspect the site in an available browser at mobile and desktop widths, including a full page and close views of the hero, middle, and footer. Check keyboard interaction, reduced motion, image loading, overflow, and the primary action.

Perform an authorship pass: remove ornamental chrome, repetitive cards, generic filler, arbitrary gradients, and effects that lack a clear role. Improve typography, crops, alignments, and composition before adding more decoration. Run a motion pass with animation disabled; the static site must still make sense.

Fix the largest observed defects and recheck the affected flow. Do not declare accessibility, performance, browser behavior, or an award-level result based only on reading code. If a tool or service is unavailable, record the exact unverified part instead of inventing a passing result.

## 8. Deliver the implemented website

Briefly report the chosen direction, implemented pages/interactions, checks actually run, and any genuine integration or verification gaps. Link the working preview or files when available. Include relevant asset attribution. Follow the user's existing authorization for publishing or pushing changes; this skill does not grant new permission to deploy, purchase assets, or send messages.
