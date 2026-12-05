# Original code-only animated illustrations

## Contents
- Storyboard contract
- Rendering choice
- Twelve visual grammars
- No-control rule
- Motion, accessibility, and performance

## Storyboard contract

Write the product verb first: classify, schedule, reconcile, route, compose, secure, coordinate, learn, measure, or deliver. Select entities the audience understands, then specify state transitions and a legible final outcome. Sketch a new composition using text and coordinates; do not copy an uploaded brand board.

Record subject, entity labels, initial state, transformation, result, timing, trigger, narrow layout, reduced-motion state, semantic description, and maximum primitives/draw calls. A viewer should understand the same result from a static reduced-motion composition with labels.

Code-only means geometry and drawing instructions are authored in the project. CSS gradients, procedural SVG filters, generated noise functions, Canvas paths, shader math, code-created meshes, and data-driven charts are allowed. Image elements, raster textures, screenshot planes, imported artwork disguised as SVG, remote model files, and base64 images are not. Do not generate an image and claim that putting it in JSX makes it code art.

## Rendering choice

| Need | Start with | Escalate only when |
|---|---|---|
| Cards, rows, type, numeric states | Semantic DOM + CSS + GSAP | Actual scene geometry is needed |
| Flows, paths, schematics, contours | Inline SVG + GSAP | Thousands of moving marks exceed practical DOM cost |
| Dense particles, generative fields | Canvas 2D + GSAP-controlled state | Depth/lighting materially explains the concept |
| Procedural solid objects | Three.js/R3F or suitable renderer | There is a supported fallback and performance budget |
| Data explanation | DOM/SVG scales and labels | Data volume justifies GPU rendering |

Use one animation owner per property. GSAP may animate a numeric scene-state object while the renderer reads it. Do not have both a spring library and GSAP write the same transform. Maintain an accessible DOM description outside canvas.

## Twelve visual grammars

These are original directions to adapt, not universal hero templates.

1. **Reconciliation loom:** colored ledger strands converge; unmatched strands remain labeled; matched strands settle into an aligned register. Demonstrates reconciliation without showing a fake banking screen.
2. **Scheduling intersection:** several labeled time intervals slide into alignment; one common window becomes prominent. Final labels remain readable; no pretend calendar controls.
3. **Compiler pipeline:** tokens move through parse, transform, and output stages; connectors draw in causal order. Use supplied code samples, not random terminal gibberish.
4. **Fulfillment topology:** packages represented by simple geometry take explicit routes through hubs, then settle at destination labels. Avoid implying real delivery coverage.
5. **Material assembly:** original procedural layers separate, reveal their role, then assemble into a product silhouette. Use factual dimensions only when supplied.
6. **Permission boundary:** labeled entities approach a geometric boundary; approved paths pass through while others route to a visible review state. Security should not be represented by an unexplained padlock alone.
7. **Learning progression:** a small set of marks develops into a more complex structure, with three static labels naming concepts. No invented proficiency percentages.
8. **Search organization:** documents become clusters, then a relevant group aligns with an explicit query label. Avoid a fake input field or search button; use a sentence label.
9. **Editorial constellation:** related topics connect and organize around a central question. Keep a linear list of the same topics in normal reading order.
10. **Energy balance:** code paths show supply and demand moving toward a balanced state. Illustrative values are visibly labeled; do not assert measured savings.
11. **Collaboration braid:** distinct contributions converge, preserve author/group identity, and resolve into a shared artifact. Do not copy a chat application's UI.
12. **Precision field:** noisy marks progressively align to an explicit tolerance band. Works for measurement, quality control, or editing when the metaphor matches the product.

## No-control rule

Mark the containing element `data-illustration` or `data-demo`. Its descendants must contain no `<button>`, `<a>`, inputs, selects, textarea, range controls, clickable tabs, interactive ARIA roles, positive/zero tab stops, or contenteditable nodes. Do not draw lookalike play buttons, CTAs, pill controls, or fake pointer-driven clicks. A rounded label is acceptable only if it clearly reads as a label and has no control affordance.

Move the real site CTA outside this wrapper. Provide normal navigation and buttons elsewhere on the page. If the user asks for an actually interactive product demo, clarify that this changes the automatic-illustration requirement; do not silently make an interactive widget and call it an illustration.

## Motion, accessibility, and performance

- Use a finite automatic sequence no longer than five seconds, then settle. Do not use an infinite yoyo just because it is easy. A longer explanation should follow scroll progress and remain understandable at every stop.
- Specify causality: prepare → transform → resolve. Reserve overlap for related actions; allow a readable beat between stages. Do not claim exact timing extracted from video unless measured.
- Reduced motion shows the final diagram plus textual stage descriptions. Decorative art can be hidden from assistive technology when a complete equivalent explanation is present. Meaningful SVG can use title/description; avoid duplicate readings.
- Pause GPU/Canvas work offscreen and when the document is hidden. Cap device-pixel ratio, particle count, textureless materials, and renderer size. Dispose GPU resources on unmount. Lazy-load below-fold rendering.
- Use seeded randomness or deterministic geometry to avoid hydration mismatches. Never call `Math.random()` during server-rendered markup generation without a stable strategy.
- Recompute positions on meaningful size changes, not every scroll event. Prefer transforms over layout animation. Blur, large SVG filters, and shadow animation need profiling.
- Keep a full static visible composition before JavaScript. Do not put `opacity:0` on all explanatory content in a global stylesheet.
