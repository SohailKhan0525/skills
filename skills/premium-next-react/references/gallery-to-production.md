# From gallery reference to original motion direction

A screenshot or short preview can show composition and timing. It cannot establish the renderer, assets, interaction, performance, mobile behavior, or implementation quality. A detailed prompt specifies a target; it does not prove that its code does what it says. Keep these evidence types separate.

## Study a small, intentional sample

1. Pick references for **jobs**, not a shared visual style: depth hierarchy, a one-input transformation, a visual transition into the next chapter, and a phone layout. Record date, first-party link, which appearance is selected, and whether you saw a preview, read a prompt, inspected inline code, or ran the implementation.
2. Write the transferable abstraction without its original words or coordinates: what stays stable, what moves, what leads, when it stops, and what the movement lets the visitor understand. Ask whether it would still have a purpose if the decoration were removed.
3. Audit the asset story before selecting the renderer. A photo or composited transparent image can look convincingly 3D. Never infer a mesh from shading. Choose CSS planes or authored SVG for a single object and simple parallax; use a renderer only for real camera, lighting, or scene depth that simpler code cannot deliver.
4. State the forbidden carryovers explicitly: no borrowed scene composition, mascot, asset URLs, palette as a set, headline, typography lockup, source code, or trace. Do not embed gallery footage. Do not mass extract a library or work around gated source.
5. Design one new silhouette and two real page compositions on paper or in code before selecting effects. Then write short scene contracts and build the strongest scene first. A useful style does not have to look like any single reference.

## Scene contract

For every substantial section, write: visitor question; real CTA or none; canonical still; subject and fixed reading rail; moving planes; layer order and occlusion zone; trigger; before/mid/end states; phone reflow; cleanup; exact evidence to capture. Keep the meaning and all genuine controls available in HTML. Keep illustrations passive, automatically animated, and without buttons, fake tabs, or fake inputs.

| Motion lesson | Best use | Build choice | Reject it when |
| --- | --- | --- | --- |
| Reading plane stays fixed while foreground changes depth | An object is the clearest introduction to the idea | Separate headline and CTA rail from the scene; use transform-only presentation, static baseline and bounded travel | The foreground competes with text or requires pointer input |
| One state drives multiple layer changes | A before/after or collection switches what a visitor sees | Drive an ID or timeline progress once, then map it to type, geometry, and accent; keep semantic controls outside art | Changes are independent decoration or automatic transitions erase real user input |
| Match one feature across depth transitions | Two consecutive chapters explain the same object at different scales | Match the crossing at each endpoint, crossfade only accent/geometry, preserve reading order, verify forward/reverse | A giant pinned section is needed to read basic information, or touch loses its place |
| Change editorial scale at a section boundary | Proof/use example or a workbench follows an atmospheric hero | Vary grids and density within one token system; a calm break can beat repeated entrance effects | It's just another copy/art row or the interface becomes a poster with false affordances |
| Phone art-direction is a distinct composition | The desktop frame relies on overlap or wide scenery | Reposition the object below or behind a contrast-safe area, constrain depth/spacing, keep the CTA target familiar | It collapses into tiny typography, overflows, or relies on hover |

## Original implementation brief: a paper idea press

A student makes a one-sentence idea, a limit, and a test. Give the page a single original object: three colored engravings converging in a mechanical drawing bed and settling into one card. On the first screen, draw an input route as two scraps align under a registration plate. Animate those layers with one finite GSAP timeline, not a pointer chase. Reuse the registration mark in two short scroll-linked chapters with different meanings (recombine and test), neither pinned. Shift into a bright, typeset practice room for the real form; the diagram is not a form. It still works with JSX, SVG, scoped GSAP, route-scoped CSS, and no new runtime dependency. Keep a geometric baseline in the server HTML so the art has a legible resting frame.

At 390, 768, and 1440 CSS pixels, read the first headline and CTA, inspect both scroll directions, and confirm the rendered artwork reaches at least a start, midpoint, and settled pose. Check real CTA, focus, and complete artifact export separately from motion. On long pages, sample a middle section and closing action too. Check any clip is intentional and no part of the reading rail can disappear under the scene. Compare source, prompt, observed preview, and independently verified implementation as four separate claims.

See the [MotionSites research ledger](motionsites-study.md) for the sample and its access limits.

For a larger **curated** comparison, use [the fourteen handpicked references](motionsites-handpicked.md). When a page needs a before/after or a memorable close, specify both the evidence window's stationary labels and the footer's settled state before implementing effects. Verify changed runtime attributes and working navigation, not just a screenshot or an imported library.
