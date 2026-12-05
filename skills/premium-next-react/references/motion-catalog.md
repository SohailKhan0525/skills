# GSAP motion catalog — 88 original recipes

Reviewed against primary GSAP documentation on 2026-12-05. This is a selection catalog, not a requirement to run 88 effects on one page. Recipes are original implementation proposals informed by the APIs; they are not claimed to be observed animations from the 75 websites. M001–M048 are explicitly scroll-linked. M049–M088 supply 40 further entrance, autonomous, state and interaction recipes. No earlier package was available for a literal before/after diff.

## Contents

- [Mandatory contract](#mandatory-contract)
- [Implementation rules](#implementation-rules)
- [Scroll-linked recipes](#scroll-linked-recipes)
- [Further recipes](#further-recipes)
- [Primary API references](#primary-api-references)

## Mandatory contract

GSAP is required, not a suggestion. Every substantial page section must have an intentional, implemented GSAP motion role, recorded in a motion map with a recipe ID, target, trigger, and reduced-motion state. A package import, an unused timeline, or one hero animation does not satisfy section coverage. Verify motion in a running browser. Keep meaningful hierarchy: one signature sequence, several supporting sequences and quiet transitions. Do not turn every section into a pin, spectacle or perpetual loop. Functional utility pages still need proportionate state/transition motion, not filler sections.

Passive product demonstrations and illustrations contain **no buttons, links, tabs, toggles, sliders, play/replay controls, fake clicking cursors, drag handles or focusable elements**. Tell their story automatically on entry or through ordinary page scrolling. Real navigation, forms and CTAs remain outside illustrations. Use original DOM/CSS, inline SVG, Canvas or procedural geometry/shaders. No photos, screenshots, image textures, videos, downloaded illustrations or copied demo layouts.

Use finite autonomous sequences of at most five seconds, then hold a useful final state without immediately restarting. Longer explanations must use ordinary page scrolling and persistent labels. Do not introduce continuous autoplay, even with a page-level pause setting, unless the user explicitly changes this requirement. If the user authorizes that change, any necessary pause/stop control must remain outside all illustration containers. Respect system reduced motion and stop rendering offscreen/in background tabs. Never make a demo require interaction to expose its meaning.

## Implementation rules

1. Render readable semantic content in the server/initial HTML. Apply hidden start states only after animation setup succeeds. An import failure or JavaScript-disabled page must retain content and real actions.
2. In React use scoped `useGSAP` from `@gsap/react`; delayed/event-created animations use `contextSafe`. Clean up custom listeners, observers, rendering loops and graphics resources too. In Next.js keep animation code in client components and leave content/server work outside the client boundary when possible.
3. Use `gsap.matchMedia()` for desktop/mobile/reduced-motion branches, with a complete static state for reduced motion. Clean up the matchMedia instance. Recheck when the preference changes.
4. For scrub sequences use a stable trigger/pin wrapper and animate its children. One master timeline owns a sequence. Do not attach competing ScrollTriggers to children inside a parent-controlled timeline. Do not invoke layout reads or state updates every animation frame.
5. Build horizontal motion only where its sequence communicates something. Provide a normal vertical mobile/reduced-motion layout. `containerAnimation` requires linear movement; its nested triggers do not support pinning or snapping. Native page scrolling remains available. Do not globally prevent wheel/touch defaults or install scroll hijacking with Observer.
6. Measure after layout/fonts settle. Refresh after genuine layout changes such as disclosure expansion. Use function-based dimensions and rebuild responsive sequences when needed. Do not call refresh on every frame.
7. Animate transform/opacity first. Clipping, SVG strokes and shaders require profiling. Cap decorative geometry, draw calls, shader complexity and device-pixel ratio based on measured mobile behavior. Use demand rendering where possible. Do not install multiple scroll-smoothing systems.
8. Keep screen-reader semantics, keyboard focus, anchor links, text selection and browser find intact. SplitText's automatic labeling does not make nested links safe automatically; avoid splitting interactive content. Keep a stable text equivalent for counters, charts and canvas.
9. Treat suggested durations, travel distances and budgets as design starting points, not measured universal thresholds. Verify desktop, narrow mobile, touch, keyboard, reduced motion, resize, route remount and fast-scroll behavior. Record failures honestly.

## Scroll-linked recipes

Each of M001–M048 uses scroll progress as the sequence clock. Start/end ranges must be selected from the section's real content height and tested, not copied as arbitrary multi-screen distances.

### M001 — Reading rail

**Role / trigger:** Long explanation, research or case study. Type: scroll-linked.

**Choreography:** As the article crosses the viewport, extend a thin rail from its beginning to its end; keep chapter labels stationary.

**GSAP mechanism:** ScrollTrigger scrub; scaleY with a top transform origin.

**Mobile / reduced motion:** Use a small top-edge rail on mobile; reduced motion shows static chapter positions.

**Budget / failure to avoid:** One transform; do not imply time remaining or use the rail as the sole navigation. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M002 — Chapter underline handoff

**Role / trigger:** Multi-chapter product narrative. Type: scroll-linked.

**Choreography:** Transfer an underline from the current chapter label to the next at chapter boundaries; fade the previous accent.

**GSAP mechanism:** ScrollTrigger progress drives a premeasured x/scaleX timeline.

**Mobile / reduced motion:** Wrap labels normally on mobile; reduced motion uses an immediate aria-current update.

**Budget / failure to avoid:** Measure once after fonts/layout settle; never move labels or keyboard targets. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M003 — Headline curtain

**Role / trigger:** A short section headline requiring dramatic emphasis. Type: scroll-linked.

**Choreography:** Uncover each line from a shallow mask as the section enters; finish before the paragraph reaches its reading position.

**GSAP mechanism:** SplitText lines with masks; one scrubbed timeline for line yPercent.

**Mobile / reduced motion:** Use words or whole-heading motion at narrow widths; reduced motion leaves text unmasked.

**Budget / failure to avoid:** Re-split after line changes; do not split links or long paragraphs. [API basis](https://gsap.com/docs/v3/Plugins/SplitText/).

### M004 — Phrase emphasis sweep

**Role / trigger:** Explain a three-part value proposition. Type: scroll-linked.

**Choreography:** Sweep a restrained highlight under three important phrases in reading order while the full sentence remains readable.

**GSAP mechanism:** Scrub timeline animates pseudo-element scaleX via CSS variables.

**Mobile / reduced motion:** Stack naturally without changing reading order; reduced motion renders final emphasis.

**Budget / failure to avoid:** No low-contrast inactive text; one highlighted thought at a time. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M005 — Margin annotation connector

**Role / trigger:** Technical editorial explanation. Type: scroll-linked.

**Choreography:** Draw a short connector from a visible sentence to its margin note, then settle the note on the shared baseline.

**GSAP mechanism:** DrawSVG plus a scrubbed y/opacity tween.

**Mobile / reduced motion:** Move notes below paragraphs on mobile; reduced motion shows the connector and note.

**Budget / failure to avoid:** Connector must be decorative; labels retain their complete meaning without it. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M006 — Process spine

**Role / trigger:** How-it-works section with ordered steps. Type: scroll-linked.

**Choreography:** Extend a vertical spine and fill each node only as its related step comes into view.

**GSAP mechanism:** ScrollTrigger scrub on spine scaleY; labelled node tweens.

**Mobile / reduced motion:** Keep the same vertical sequence on mobile; reduced motion shows all nodes.

**Budget / failure to avoid:** Use a semantic ordered list; never keep later steps inaccessible until scrolling. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M007 — Horizontal chapter track

**Role / trigger:** Short portfolio or feature comparison with strong visual progression. Type: scroll-linked.

**Choreography:** A single pinned frame translates a wide track across three or four chapters; internal detail appears when each chapter enters.

**GSAP mechanism:** ScrollTrigger pin and scrub; linear containerAnimation for internal triggers.

**Mobile / reduced motion:** Replace with a vertical stack on small screens or reduced motion.

**Budget / failure to avoid:** No nested pins/snaps in containerAnimation; measure actual overflow; keep a bypass link. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M008 — Stacked evidence cards

**Role / trigger:** A small sequence of distinct proof points. Type: scroll-linked.

**Choreography:** Successive cards rise onto a stack; earlier cards recede slightly while every card gets a readable dwell.

**GSAP mechanism:** Scrub timeline on child yPercent/scale; one stable pin wrapper.

**Mobile / reduced motion:** Normal card stack on mobile and reduced motion.

**Budget / failure to avoid:** Cap the stack at four; do not animate the pinned wrapper or hide focusable content. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M009 — Exploded component anatomy

**Role / trigger:** Hardware, infrastructure or layered service explanation. Type: scroll-linked.

**Choreography:** Separate a code-built object into three named layers and return to a cohesive silhouette at the end.

**GSAP mechanism:** Scrub numeric positions on DOM/SVG groups or Three object refs.

**Mobile / reduced motion:** Use a flat labelled diagram on mobile; reduced motion shows exploded final state.

**Budget / failure to avoid:** Three to five layers; avoid full-screen camera motion and invented product internals. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M010 — Assembly from primitives

**Role / trigger:** Show how independent product components form one result. Type: scroll-linked.

**Choreography:** Parts move from distinct staging positions into a shared frame; the final aligned composition carries the benefit.

**GSAP mechanism:** One scrub timeline with staggered translation and rotation.

**Mobile / reduced motion:** Reduce travel on mobile; reduced motion shows assembled state.

**Budget / failure to avoid:** Keep parts legible; use real product entities instead of anonymous floating cubes. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M011 — Journey route tracing

**Role / trigger:** Logistics, travel or workflow narrative. Type: scroll-linked.

**Choreography:** Draw a route while a marker advances past named stops, with no clickable controls in the illustration.

**GSAP mechanism:** DrawSVG and MotionPath in the same scrubbed timeline.

**Mobile / reduced motion:** Simplify the route on mobile; reduced motion shows the entire route and stops.

**Budget / failure to avoid:** Inline original SVG only; route geometry is illustrative unless real data is supplied. [API basis](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/).

### M012 — Branched packet delivery

**Role / trigger:** Explain one input reaching several systems. Type: scroll-linked.

**Choreography:** A packet reaches a junction, splits into three tokens, then docks in labelled destinations.

**GSAP mechanism:** Scrubbed MotionPath segments with stagger and endpoint scale settle.

**Mobile / reduced motion:** Use one vertical branch tree on mobile; reduced motion shows completed routes.

**Budget / failure to avoid:** Keep token count low; no fake interface buttons or simulated clicks. [API basis](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/).

### M013 — Before-and-after wipe

**Role / trigger:** Demonstrate a tangible transformation. Type: scroll-linked.

**Choreography:** A clipped improved state gradually replaces the earlier state while both captions remain visible.

**GSAP mechanism:** ScrollTrigger scrub animates clipPath inset on a decorative layer.

**Mobile / reduced motion:** Use vertically paired states on mobile and reduced motion.

**Budget / failure to avoid:** Do not imply actual measurements from decorative mock data; profile clipping paint cost. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M014 — Title docking

**Role / trigger:** Transition from bold hero statement to detailed reading. Type: scroll-linked.

**Choreography:** A decorative duplicate of the title shrinks into a reserved eyebrow area while the real heading stays in document flow.

**GSAP mechanism:** Scrub timeline changes transform and opacity on an aria-hidden duplicate.

**Mobile / reduced motion:** Skip docking at narrow widths; reduced motion shows the normal heading.

**Budget / failure to avoid:** One duplicate only; never visually hide the only accessible heading. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M015 — Pinned feature narrative

**Role / trigger:** Explain several facets of one complex product. Type: scroll-linked.

**Choreography:** Keep one illustrative stage stable while adjacent text sections advance the stage through named states.

**GSAP mechanism:** One master scrub timeline on inner artwork; text remains normal document flow.

**Mobile / reduced motion:** Unpin and repeat static stage snapshots as code compositions on mobile; reduced motion shows summary state.

**Budget / failure to avoid:** Bound the pinned distance; avoid nested pinning and inaccessible overlapping captions. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M016 — Schematic drafting

**Role / trigger:** Architecture or engineering feature. Type: scroll-linked.

**Choreography:** Build an original diagram from outer boundary, internal divisions, then connection strokes as the reader proceeds.

**GSAP mechanism:** DrawSVG ranges sequenced on a scrub timeline.

**Mobile / reduced motion:** Reduce line density on mobile; reduced motion shows the completed schematic.

**Budget / failure to avoid:** Limit path complexity; do not draw essential labels one character at a time. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M017 — Measured bar comparison

**Role / trigger:** Evidence section with supplied values. Type: scroll-linked.

**Choreography:** Grow bars from a common baseline as their labels enter; numeric labels already state final values.

**GSAP mechanism:** Scrub scaleX/scaleY on SVG rectangles or DOM bars.

**Mobile / reduced motion:** Switch horizontal bars on mobile; reduced motion uses final lengths.

**Budget / failure to avoid:** Preserve a shared zero baseline; never animate invented performance claims. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M018 — Segmented ring breakdown

**Role / trigger:** Show composition of a meaningful total. Type: scroll-linked.

**Choreography:** Complete ring segments in order and connect each to a persistent legend.

**GSAP mechanism:** Scrub DrawSVG ranges on separate arc paths.

**Mobile / reduced motion:** Use a compact legend list on mobile; reduced motion shows all segments.

**Budget / failure to avoid:** Avoid 3D distortion; totals and labels must remain available as text. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M019 — Historical sparkline

**Role / trigger:** Case study with a small real time series. Type: scroll-linked.

**Choreography:** Trace the line from oldest to newest, followed by a fixed endpoint annotation.

**GSAP mechanism:** Scrub DrawSVG plus endpoint opacity.

**Mobile / reduced motion:** Keep the x-axis meaningful on mobile; reduced motion shows the full chart.

**Budget / failure to avoid:** No noisy smoothing that changes data; include values or a table outside the art. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M020 — Data constellation resolution

**Role / trigger:** Explain organization from scattered information. Type: scroll-linked.

**Choreography:** A deterministic set of nodes converges from loose positions into labelled groups.

**GSAP mechanism:** Scrub object coordinates; render DOM/SVG transforms or a single canvas.

**Mobile / reduced motion:** Reduce node count on mobile; reduced motion shows grouped nodes.

**Budget / failure to avoid:** Use seeded positions to avoid hydration mismatch; never overlap important labels. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M021 — Single metric interpolation

**Role / trigger:** A verified metric with context. Type: scroll-linked.

**Choreography:** A visible number progresses once toward its known final value over a short section range.

**GSAP mechanism:** Scrub a numeric object; format in onUpdate without React state each frame.

**Mobile / reduced motion:** Immediate final value for reduced motion; same text layout on mobile.

**Budget / failure to avoid:** Keep a static accessible value and avoid aria-live announcements every frame. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M022 — Code execution sweep

**Role / trigger:** Developer product explanation. Type: scroll-linked.

**Choreography:** A restrained line indicator traverses a short real code example while corresponding result rows appear.

**GSAP mechanism:** Scrub timeline moves a highlight layer and reveals result groups.

**Mobile / reduced motion:** Use a readable wrapping example on mobile; reduced motion shows the complete result.

**Budget / failure to avoid:** No fake terminal command execution; preserve selectable code and horizontal overflow affordance. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M023 — Diagram depth separation

**Role / trigger:** Clarify foreground and background responsibilities. Type: scroll-linked.

**Choreography:** Three diagram planes shift at subtly different rates, exposing labels without moving body copy.

**GSAP mechanism:** Scrub y transforms with small unequal ranges.

**Mobile / reduced motion:** Flatten layers on mobile and reduced motion.

**Budget / failure to avoid:** Parallax belongs to decoration only; avoid large opposing motion. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M024 — Chapter palette crossfade

**Role / trigger:** Differentiate major narrative acts. Type: scroll-linked.

**Choreography:** Crossfade two solid background layers around a section boundary while foreground contrast stays valid.

**GSAP mechanism:** Scrub opacity between fixed color layers; text palette changes only at tested states.

**Mobile / reduced motion:** Use abrupt accessible palette changes for reduced motion; same static colors on mobile.

**Budget / failure to avoid:** Test all intermediate contrast; do not animate expensive full-screen filters. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M025 — Product quarter orbit

**Role / trigger:** Show spatial structure of original procedural geometry. Type: scroll-linked.

**Choreography:** Rotate an object through a bounded quarter turn as its feature labels advance.

**GSAP mechanism:** Scrub Three group rotation with a demand-render invalidation callback.

**Mobile / reduced motion:** Use a fixed isometric angle on mobile and reduced motion.

**Budget / failure to avoid:** Keep camera stable; do not use uncontrolled 360-degree spins behind text. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M026 — Camera inspection rail

**Role / trigger:** A spatial product whose depth carries meaning. Type: scroll-linked.

**Choreography:** Move the camera slowly between two authored views with a stable horizon and clear endpoint labels.

**GSAP mechanism:** Scrub camera position and a separate look-at target object.

**Mobile / reduced motion:** Use two static views on mobile/reduced motion.

**Budget / failure to avoid:** One camera transition per page by default; clamp near/far and avoid clipping geometry. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M027 — Procedural material dissolve

**Role / trigger:** Reveal a code-generated surface or topology. Type: scroll-linked.

**Choreography:** Advance a shader threshold to expose a surface, then hold a clean final state.

**GSAP mechanism:** Scrub a shader uniform through GSAP; render only while active.

**Mobile / reduced motion:** Use an SVG outline or flat fill on mobile/reduced motion.

**Budget / failure to avoid:** No bitmap noise texture; profile fill rate and prevent flashing edges. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M028 — Wireframe to solid

**Role / trigger:** Explain structural precision before finished appearance. Type: scroll-linked.

**Choreography:** Reveal edges, crossfade to a solid material, then preserve the silhouette.

**GSAP mechanism:** Scrub material opacity on two procedural meshes or SVG layers.

**Mobile / reduced motion:** Single solid diagram on mobile/reduced motion.

**Budget / failure to avoid:** Do not enable heavyweight postprocessing for this effect; handle transparent depth ordering. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M029 — Cross-section reveal

**Role / trigger:** Explain the inside of a layered object. Type: scroll-linked.

**Choreography:** Move a clipping plane through the object while external labels show what each revealed layer does.

**GSAP mechanism:** Scrub a clipping-plane constant or a flat SVG mask.

**Mobile / reduced motion:** Use a labelled cutaway on mobile/reduced motion.

**Budget / failure to avoid:** Avoid implying manufacturing accuracy; one clipping surface and low geometry count. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M030 — Surface property transition

**Role / trigger:** Demonstrate a real material or product property. Type: scroll-linked.

**Choreography:** Move from matte to reflective or flexible to rigid while a caption explains the property change.

**GSAP mechanism:** Scrub procedural material parameters or controlled geometry values.

**Mobile / reduced motion:** Use labelled side-by-side states on mobile/reduced motion.

**Budget / failure to avoid:** No image environment maps; use code lights and procedural shading, test extreme values. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M031 — Ordered lattice compression

**Role / trigger:** Communicate efficiency or compactness. Type: scroll-linked.

**Choreography:** A grid compresses along one axis while preserving row/column alignment and readable group labels.

**GSAP mechanism:** Scrub transform coordinates from a deterministic grid map.

**Mobile / reduced motion:** Smaller grid on mobile; reduced motion shows the compact layout.

**Budget / failure to avoid:** Do not animate layout width per cell; use transforms and avoid implied numerical gains. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M032 — Split composition convergence

**Role / trigger:** Show two inputs becoming one outcome. Type: scroll-linked.

**Choreography:** Left and right conceptual diagrams meet at a common axis and expose a shared result.

**GSAP mechanism:** Scrub group x transforms and center-result opacity.

**Mobile / reduced motion:** Stack inputs vertically on mobile; reduced motion shows the final relationship.

**Budget / failure to avoid:** Keep prose outside translating groups; preserve reading order. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M033 — Grid-to-list continuity

**Role / trigger:** Show reorganizing information without losing identity. Type: scroll-linked.

**Choreography:** Stable objects interpolate between authored grid and list coordinates across the section.

**GSAP mechanism:** Measure both layouts once and scrub transforms; optionally use a paused Flip transition after React commits.

**Mobile / reduced motion:** Use the list on mobile/reduced motion.

**Budget / failure to avoid:** Do not invoke Flip in every onUpdate; rebuild after resize and retain stable keys. [API basis](https://gsap.com/docs/v3/Plugins/Flip/).

### M034 — Comparison row spotlight

**Role / trigger:** Help readers follow a dense comparison. Type: scroll-linked.

**Choreography:** A background band follows the currently read row without altering row positions or hiding other rows.

**GSAP mechanism:** Scrub premeasured band y/scaleY; keep table semantic.

**Mobile / reduced motion:** Turn table into labelled row groups on mobile; reduced motion has static alternating bands.

**Budget / failure to avoid:** Do not rely on color alone; avoid replacing table cells with canvas. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M035 — Testimonial evidence handoff

**Role / trigger:** Several quotes with distinct verified claims. Type: scroll-linked.

**Choreography:** As each complete quote enters, its source label and small code-built evidence motif align beside it.

**GSAP mechanism:** Scrub shared motif positions while each quote stays normal flow.

**Mobile / reduced motion:** Stack all quotes on mobile/reduced motion.

**Budget / failure to avoid:** No autoplay carousel that hides quotes; no fabricated people or logos. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M036 — Pricing feature scan

**Role / trigger:** Explain differences between actual plans. Type: scroll-linked.

**Choreography:** A narrow accent progresses through feature rows; the recommended column gains a subtle border only once.

**GSAP mechanism:** Scrub a scanline and border-overlay opacity.

**Mobile / reduced motion:** Use accessible plan cards on mobile; reduced motion keeps the final outline.

**Budget / failure to avoid:** Keep prices and purchase actions fixed and usable; never move button targets. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M037 — Roadmap milestone advance

**Role / trigger:** Communicate a supplied staged rollout. Type: scroll-linked.

**Choreography:** A progress marker travels through dated milestones, pausing visually on current scope.

**GSAP mechanism:** Scrub MotionPath or axis translation; timeline labels correspond to milestones.

**Mobile / reduced motion:** Vertical milestones on mobile; reduced motion shows the full roadmap.

**Budget / failure to avoid:** Clearly distinguish planned from shipped; motion must not invent completion. [API basis](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/).

### M038 — Radial workflow arc

**Role / trigger:** A cyclical process with a finite explanation. Type: scroll-linked.

**Choreography:** Advance an indicator around a ring while persistent labels clarify the order and return to origin.

**GSAP mechanism:** Scrub MotionPath on an original SVG arc plus segment emphasis.

**Mobile / reduced motion:** Linear ordered list on mobile/reduced motion.

**Budget / failure to avoid:** Do not use a continuous spin; keep clockwise direction semantically consistent. [API basis](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/).

### M039 — Funnel consolidation

**Role / trigger:** Show many requests becoming a smaller organized result. Type: scroll-linked.

**Choreography:** Tokens enter a funnel, form groups, and exit into named lanes while counts remain static text.

**GSAP mechanism:** Scrub deterministic point paths and group transforms.

**Mobile / reduced motion:** Reduce tokens on mobile; reduced motion displays an input-output diagram.

**Budget / failure to avoid:** Treat token counts as illustrative unless exact; avoid particle noise without explanation. [API basis](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/).

### M040 — Queue prioritization

**Role / trigger:** Explain sorting, scheduling or triage. Type: scroll-linked.

**Choreography:** Rows reorder into priority lanes; the identity of each row remains traceable through the movement.

**GSAP mechanism:** Scrub precomputed row y positions; an optional prepared Flip timeline handles final rearrangement.

**Mobile / reduced motion:** Use final ordered list on mobile/reduced motion.

**Budget / failure to avoid:** No per-frame React state changes; never rearrange an active real form beneath the user. [API basis](https://gsap.com/docs/v3/Plugins/Flip/).

### M041 — Validation repair

**Role / trigger:** Show a product catching and resolving a problem. Type: scroll-linked.

**Choreography:** An erroneous connection dims, a corrected route draws, and the result settles into a valid state.

**GSAP mechanism:** Scrub DrawSVG and opacity with named detect/repair/resolve stages.

**Mobile / reduced motion:** Static annotated before/after on mobile/reduced motion.

**Budget / failure to avoid:** No simulated buttons or fake click cursor; captions explain the automated operation. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M042 — Typographic alignment proof

**Role / trigger:** Typography, publishing or layout product. Type: scroll-linked.

**Choreography:** A deliberately uneven decorative specimen resolves onto a baseline grid and correct spacing.

**GSAP mechanism:** Scrub transforms on aria-hidden letter groups; retain a normal text equivalent.

**Mobile / reduced motion:** Use one short specimen on mobile; reduced motion shows aligned final typography.

**Budget / failure to avoid:** Never apply this to the only readable heading; avoid excessive character nodes. [API basis](https://gsap.com/docs/v3/Plugins/SplitText/).

### M043 — Synchronized side note

**Role / trigger:** Long-form product or service explanation. Type: scroll-linked.

**Choreography:** A compact note marker follows the current paragraph range while notes remain listed in the margin.

**GSAP mechanism:** Scrub indicator translateY using measured paragraph anchors.

**Mobile / reduced motion:** Notes become inline on mobile; reduced motion uses numbered references.

**Budget / failure to avoid:** Only the indicator moves; not the note text or its links. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M044 — Distribution build

**Role / trigger:** Show the shape of supplied data. Type: scroll-linked.

**Choreography:** Histogram bins rise together from a common baseline as the explanatory paragraph enters.

**GSAP mechanism:** Scrub staggered scaleY with normalized, data-derived heights.

**Mobile / reduced motion:** Use fewer bins on mobile if aggregation is honest; reduced motion shows final bins.

**Budget / failure to avoid:** Include units and a text/table alternative; never massage the distribution for visual drama. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M045 — Pattern density gradient

**Role / trigger:** Explain concentration, coverage or clustering. Type: scroll-linked.

**Choreography:** A sparse procedural dot field becomes locally denser toward a clearly labelled region.

**GSAP mechanism:** Scrub deterministic instance positions/opacity; one canvas or a modest SVG group.

**Mobile / reduced motion:** Reduce dots on mobile; reduced motion shows the final density map.

**Budget / failure to avoid:** No random layout each render; disclose when the pattern is conceptual, not measured. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M046 — Connection recovery

**Role / trigger:** Reliability or resilience section. Type: scroll-linked.

**Choreography:** A connection pauses, the alternate route activates, and the initial path returns as a secondary lane.

**GSAP mechanism:** Scrub DrawSVG and MotionPath over three labelled route states.

**Mobile / reduced motion:** Use a simple redundant-path diagram on mobile/reduced motion.

**Budget / failure to avoid:** Do not claim actual failover latency; avoid flashing outage indicators. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M047 — Footer signature reveal

**Role / trigger:** Close a branded editorial journey. Type: scroll-linked.

**Choreography:** An original typographic mark expands within its reserved footer area as the footer enters view.

**GSAP mechanism:** Scrub scale/translation inside a stable overflow boundary.

**Mobile / reduced motion:** Static fitted wordmark on mobile/reduced motion.

**Budget / failure to avoid:** Do not displace legal links or make the footer taller solely for animation. [API basis](https://gsap.com/docs/v3/Plugins/ScrollTrigger/).

### M048 — Final action framing

**Role / trigger:** Bring attention to a real final CTA. Type: scroll-linked.

**Choreography:** A decorative outline completes around the action group while the actual button stays stationary.

**GSAP mechanism:** Scrub DrawSVG or border-layer scaleX/scaleY.

**Mobile / reduced motion:** Simple static outline for reduced motion; short motion range on mobile.

**Budget / failure to avoid:** No forced pause before clicking; never replace the real focus ring. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).


## Further recipes

These 40 recipes cover entrance, passive product storytelling and real application state. Interaction recipes are for actual page controls outside illustration containers.
### M049 — Hero editorial entrance

**Role / trigger:** Introduce the main claim. Type: entrance.

**Choreography:** Reveal eyebrow, short heading and supporting line in a restrained overlapping sequence; keep CTA instantly usable.

**GSAP mechanism:** Core timeline on y/opacity, total 0.7-1.2 seconds.

**Mobile / reduced motion:** Reduce travel on mobile; reduced motion uses the final state.

**Budget / failure to avoid:** Do not wait for fonts or scene loading to show primary content. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M050 — Geometric brand assembly

**Role / trigger:** Original brand identity accent. Type: autonomous.

**Choreography:** Separate strokes converge into an original mark, hold, then stop.

**GSAP mechanism:** Timeline on SVG groups with a small DrawSVG finishing stroke.

**Mobile / reduced motion:** Flat mark for reduced motion; fewer parts on mobile.

**Budget / failure to avoid:** Finish within five seconds; do not use a fake loading gate. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M051 — Input-to-output storyboard

**Role / trigger:** Explain the product without a fake interactive app. Type: autonomous.

**Choreography:** A labelled input enters, passes two processing stages, and becomes a visible output.

**GSAP mechanism:** Finite labelled timeline; MotionPath for tokens, transforms for output.

**Mobile / reduced motion:** Show final input/process/output diagram for reduced motion.

**Budget / failure to avoid:** No buttons, tabs, toggles, play icons or fake cursor in the demo. [API basis](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/).

### M052 — Auto-classification scene

**Role / trigger:** Search, knowledge or automation feature. Type: autonomous.

**Choreography:** Three example records arrive, receive categories, then move to matching stacks.

**GSAP mechanism:** Finite timeline with deterministic paths and text labels.

**Mobile / reduced motion:** Use fewer records on mobile; reduced motion shows categorized result.

**Budget / failure to avoid:** Use neutral example data; show no invented live customer activity. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M053 — Document annotation pass

**Role / trigger:** Editing, review or education product. Type: autonomous.

**Choreography:** A highlight crosses one sentence, a margin annotation appears, then a corrected passage settles.

**GSAP mechanism:** Timeline on highlight scaleX and annotation translation.

**Mobile / reduced motion:** Static annotated paragraph for reduced motion.

**Budget / failure to avoid:** Keep copy readable; no fake text input or submit button. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M054 — Search result synthesis

**Role / trigger:** Explain retrieval or research functionality. Type: autonomous.

**Choreography:** Source cards align into a small stack, relevant snippets emphasize, and a summary block appears.

**GSAP mechanism:** Timeline with short stagger, masks and final group settle.

**Mobile / reduced motion:** Static source-to-summary composition for reduced motion.

**Budget / failure to avoid:** Label sample sources as examples; never invent citations or claims. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M055 — Security envelope

**Role / trigger:** Security or privacy explanation. Type: autonomous.

**Choreography:** Data lines fold into an envelope, seal with an original geometric mark, and travel to a destination.

**GSAP mechanism:** MorphSVG for envelope shape and MotionPath for transit.

**Mobile / reduced motion:** A closed envelope with explicit caption for reduced motion.

**Budget / failure to avoid:** Do not make security guarantees beyond supplied facts; no alarm flashing. [API basis](https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/).

### M056 — Network handshake

**Role / trigger:** Integration or API feature. Type: autonomous.

**Choreography:** Two endpoints exchange a short request/response path; a shared connection remains.

**GSAP mechanism:** DrawSVG and token translation in a finite timeline.

**Mobile / reduced motion:** Static bidirectional path for reduced motion.

**Budget / failure to avoid:** No infinite ping loop; end with a meaningful connection state. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M057 — Schedule optimization

**Role / trigger:** Planning or scheduling product. Type: autonomous.

**Choreography:** Overlapping time blocks slide into a non-overlapping arrangement with a visible saved gap.

**GSAP mechanism:** Timeline on block transforms inside a fixed timeline grid.

**Mobile / reduced motion:** Final arranged schedule for reduced motion.

**Budget / failure to avoid:** Keep times illustrative unless supplied; no functioning date controls inside the illustration. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M058 — Finance reconciliation

**Role / trigger:** Accounting feature. Type: autonomous.

**Choreography:** Matching ledger entries join; an unmatched item remains clearly labelled for review.

**GSAP mechanism:** Timeline group translation and matching-line draw.

**Mobile / reduced motion:** Static matched/unmatched grouping for reduced motion.

**Budget / failure to avoid:** Do not fabricate revenue or hide exceptions for a cleaner visual. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M059 — Inventory routing

**Role / trigger:** Commerce or operations explanation. Type: autonomous.

**Choreography:** Items move from incoming lanes into labelled shelves, and one outgoing order assembles.

**GSAP mechanism:** MotionPath plus a short assembly timeline.

**Mobile / reduced motion:** Simple incoming/shelf/outgoing diagram for reduced motion.

**Budget / failure to avoid:** Keep token quantities symbolic; no fake purchase controls. [API basis](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/).

### M060 — Deployment pipeline

**Role / trigger:** Developer platform feature. Type: autonomous.

**Choreography:** A commit token traverses build, check and release stages; each stage resolves before the next begins.

**GSAP mechanism:** Timeline labels and DrawSVG connectors.

**Mobile / reduced motion:** Complete pipeline state for reduced motion.

**Budget / failure to avoid:** No real command execution; label the demo illustrative and retain failure semantics in copy. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M061 — Version merge

**Role / trigger:** Collaboration feature. Type: autonomous.

**Choreography:** Two content branches form, diverge briefly, then rejoin into one clean artifact.

**GSAP mechanism:** MotionPath branches and MorphSVG artifact transition.

**Mobile / reduced motion:** Static branch graph for reduced motion.

**Budget / failure to avoid:** No fake accept/reject buttons; do not imply every conflict resolves automatically. [API basis](https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/).

### M062 — Language transformation

**Role / trigger:** Translation or localization product. Type: autonomous.

**Choreography:** A short phrase remains in one panel while a translated counterpart resolves in an adjacent panel.

**GSAP mechanism:** Timeline clip reveal on full text blocks; optional short ScrambleText only for decorative interim glyphs.

**Mobile / reduced motion:** Show both complete phrases immediately for reduced motion.

**Budget / failure to avoid:** Use a verified translation; keep a static accessible text equivalent. [API basis](https://gsap.com/docs/v3/Plugins/ScrambleTextPlugin/).

### M063 — Audio signal visualization

**Role / trigger:** Audio product with no autoplay audio. Type: autonomous.

**Choreography:** A code-generated waveform gently resolves from noise to an organized envelope, then stops.

**GSAP mechanism:** Timeline drives a numeric envelope used to draw SVG/canvas.

**Mobile / reduced motion:** Static waveform for reduced motion.

**Budget / failure to avoid:** Do not imply a real recording; no sound or playback button in the demo. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M064 — Learning progression

**Role / trigger:** Education feature. Type: autonomous.

**Choreography:** Concept nodes connect in prerequisite order; a final understanding map remains visible.

**GSAP mechanism:** DrawSVG connectors and node scale settle.

**Mobile / reduced motion:** Static concept map for reduced motion.

**Budget / failure to avoid:** Do not add fake quiz choices or achievement claims. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M065 — Shape grammar morph

**Role / trigger:** Brand or creative tool illustration. Type: autonomous.

**Choreography:** An original shape transforms through three related semantic states, ending in the product-specific form.

**GSAP mechanism:** MorphSVG sequence with explicit hold times.

**Mobile / reduced motion:** One representative final shape for reduced motion.

**Budget / failure to avoid:** Test path correspondence; avoid unrelated blob animation. [API basis](https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/).

### M066 — Procedural cloth settle

**Role / trigger:** Material or design capability. Type: autonomous.

**Choreography:** A low-detail procedural surface relaxes into a composed final pose.

**GSAP mechanism:** GSAP interpolates authored deformation weights; renderer draws the mesh.

**Mobile / reduced motion:** Static contour illustration for reduced motion.

**Budget / failure to avoid:** Prefer authored key poses over expensive continuous physics; no image textures. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M067 — Isometric workstation build

**Role / trigger:** Explain a workspace concept. Type: autonomous.

**Choreography:** Code-built planes, tools and information groups enter in dependency order to form one scene.

**GSAP mechanism:** Timeline on grouped pseudo-3D transforms or procedural mesh refs.

**Mobile / reduced motion:** Simpler orthographic scene for mobile/reduced motion.

**Budget / failure to avoid:** No decorative button-like controls; keep all elements noninteractive. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M068 — Seed-to-system growth

**Role / trigger:** Sustainability or ecosystem product. Type: autonomous.

**Choreography:** A central node grows a small set of branches, each ending in a labelled capability.

**GSAP mechanism:** DrawSVG paths with a finite branching timeline.

**Mobile / reduced motion:** Complete tree diagram for reduced motion.

**Budget / failure to avoid:** Use a product-specific metaphor; no endless organic motion behind body text. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M069 — CTA directional nudge

**Role / trigger:** A real page action outside every illustration. Type: interaction.

**Choreography:** On hover or keyboard focus, an arrow shifts a few pixels while the label and target stay still.

**GSAP mechanism:** Context-safe GSAP tween; reverse on leave/blur.

**Mobile / reduced motion:** Focus styling on touch; reduced motion retains instant arrow state.

**Budget / failure to avoid:** Do not move the hit area; keep visible focus independent of animation. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M070 — Navigation active pill

**Role / trigger:** Indicate the actual active destination. Type: interaction.

**Choreography:** A background pill moves under the selected navigation item after route or anchor state changes.

**GSAP mechanism:** Measure target bounds and tween x/width or scaleX.

**Mobile / reduced motion:** Use an immediate underline on mobile/reduced motion.

**Budget / failure to avoid:** Ensure active state uses aria-current and does not depend on hover. [API basis](https://gsap.com/docs/v3/GSAP/gsap.quickTo()/).

### M071 — Menu panel choreography

**Role / trigger:** Real site navigation. Type: interaction.

**Choreography:** Open the menu panel, reveal its grouped links, then place focus according to accessible dialog/menu behavior.

**GSAP mechanism:** Timeline transform/opacity; reverse on close with state coordination.

**Mobile / reduced motion:** Shorter translation on mobile; instant open/close for reduced motion.

**Budget / failure to avoid:** Escape, focus return, scroll lock cleanup and inert background are app responsibilities. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M072 — Accordion height transition

**Role / trigger:** Real FAQ or disclosure outside demos. Type: interaction.

**Choreography:** Animate between measured closed/open panel sizes while keeping the summary trigger stable.

**GSAP mechanism:** GSAP height tween after state change; clear inline height after completion.

**Mobile / reduced motion:** Same disclosure on mobile; instant state for reduced motion.

**Budget / failure to avoid:** Maintain aria-expanded; refresh scroll measurements after layout settles. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M073 — Filter result rearrangement

**Role / trigger:** A real listing page. Type: interaction.

**Choreography:** Existing items move to their new positions; removed results fade out and incoming items enter without losing identity.

**GSAP mechanism:** Flip capture before state change, animate after React commit with stable keys.

**Mobile / reduced motion:** Instant final layout for reduced motion.

**Budget / failure to avoid:** Do not imperatively reparent React-owned nodes; announce result counts once. [API basis](https://gsap.com/docs/v3/Plugins/Flip/).

### M074 — Tab-panel continuity

**Role / trigger:** Real product navigation, never a decorative demo. Type: interaction.

**Choreography:** The active panel fades between complete states while its container height adapts.

**GSAP mechanism:** Scoped timeline on panels and measured height.

**Mobile / reduced motion:** Immediate switch for reduced motion.

**Budget / failure to avoid:** Use proper tab semantics, arrow keys and hidden/inert inactive content. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M075 — Validation feedback

**Role / trigger:** A real form. Type: interaction.

**Choreography:** A field message enters below the field; its border updates and the error summary receives focus when appropriate.

**GSAP mechanism:** Short GSAP opacity/y tween on the message.

**Mobile / reduced motion:** Instant message for reduced motion.

**Budget / failure to avoid:** Never shake the whole form; associate errors via aria-describedby. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M076 — Submission completion

**Role / trigger:** A real successful action. Type: interaction.

**Choreography:** The existing status region transforms from pending to success without displacing the user.

**GSAP mechanism:** DrawSVG check and brief panel opacity transition.

**Mobile / reduced motion:** Immediate success state for reduced motion.

**Budget / failure to avoid:** Only animate after actual success; no confetti by default and no fake completion. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M077 — Toast stack continuity

**Role / trigger:** Real transient notifications. Type: interaction.

**Choreography:** A new notice enters the stack and existing notices shift smoothly, preserving reading order.

**GSAP mechanism:** Flip or measured y tweens coordinated with application state.

**Mobile / reduced motion:** Instant stacking for reduced motion.

**Budget / failure to avoid:** Accessible announcement and dismissal timing matter more than flourish. [API basis](https://gsap.com/docs/v3/Plugins/Flip/).

### M078 — Dialog shared-element transition

**Role / trigger:** A real item detail view. Type: interaction.

**Choreography:** An item expands into a detail surface while the backdrop appears; closing returns it to context.

**GSAP mechanism:** Flip state transition plus backdrop timeline.

**Mobile / reduced motion:** Simple dialog transition on mobile; instant for reduced motion.

**Budget / failure to avoid:** Focus trap, Escape, return focus and route history must work; do not delay them. [API basis](https://gsap.com/docs/v3/Plugins/Flip/).

### M079 — Table sort continuity

**Role / trigger:** Real data tables. Type: interaction.

**Choreography:** Rows transition to their new positions after a sort selection while column labels remain fixed.

**GSAP mechanism:** Flip with stable row IDs after the DOM commits.

**Mobile / reduced motion:** Immediate reorder for reduced motion.

**Budget / failure to avoid:** Preserve semantic table and announce sort direction; no per-frame data mutation. [API basis](https://gsap.com/docs/v3/Plugins/Flip/).

### M080 — Cart quantity acknowledgement

**Role / trigger:** Real commerce action. Type: interaction.

**Choreography:** The quantity value updates and a brief highlight marks the changed line item.

**GSAP mechanism:** Small opacity/scale tween on a decorative value wrapper.

**Mobile / reduced motion:** Instant value plus persistent confirmation for reduced motion.

**Budget / failure to avoid:** Do not obscure subtotal changes or invent successful inventory updates. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M081 — Section divider drafting

**Role / trigger:** A quiet section boundary. Type: scroll-triggered.

**Choreography:** A thin rule draws from a meaningful alignment anchor as its section enters, then stops.

**GSAP mechanism:** ScrollTrigger once with scaleX, or DrawSVG for an original curved divider.

**Mobile / reduced motion:** Static rule for reduced motion.

**Budget / failure to avoid:** One rule; avoid drawing every border on the page. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M082 — Proof cluster stagger

**Role / trigger:** A small group of supplied logos as text or verified evidence labels. Type: scroll-triggered.

**Choreography:** Reveal the group along its reading order with slight offsets and a short total duration.

**GSAP mechanism:** ScrollTrigger once with a core stagger.

**Mobile / reduced motion:** Reduce stagger on mobile; static cluster for reduced motion.

**Budget / failure to avoid:** No fabricated clients; do not embed logo images in a code-only project. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M083 — Metric dial settlement

**Role / trigger:** A single supplied percentage. Type: scroll-triggered.

**Choreography:** A needle makes one bounded movement to a fixed value while the number is already visible.

**GSAP mechanism:** ScrollTrigger once and core rotation tween around an SVG pivot.

**Mobile / reduced motion:** Static final needle for reduced motion.

**Budget / failure to avoid:** Avoid overshoot that implies values outside the scale; include units. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M084 — Footnote relation highlight

**Role / trigger:** Connect a real note to its reference. Type: interaction.

**Choreography:** On reference focus/hover, a restrained highlight marks both reference and note.

**GSAP mechanism:** Context-safe timeline on background-overlay opacity.

**Mobile / reduced motion:** Tap/focus state on mobile; instant highlight for reduced motion.

**Budget / failure to avoid:** Never move focus on hover; maintain normal anchor navigation. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

### M085 — Code copy confirmation

**Role / trigger:** Real code block action outside illustrative scenes. Type: interaction.

**Choreography:** After clipboard success, a small check draws beside the unchanged action label.

**GSAP mechanism:** DrawSVG tween in response to resolved clipboard request.

**Mobile / reduced motion:** Immediate status for reduced motion.

**Budget / failure to avoid:** Handle clipboard failure honestly; keep button label understandable. [API basis](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/).

### M086 — Reduced-motion state transition

**Role / trigger:** A real global preference outside all demos. Type: state.

**Choreography:** When motion preference changes, cancel ongoing decoration and settle every scene into a readable end state.

**GSAP mechanism:** gsap.matchMedia cleanup plus immediate gsap.set final-state application.

**Mobile / reduced motion:** Same behavior on mobile; system preference is respected by default.

**Budget / failure to avoid:** Never override system reduced motion with a default-on app setting. [API basis](https://gsap.com/docs/v3/GSAP/gsap.matchMedia()/).

### M087 — Pointer lighting accent

**Role / trigger:** Optional desktop page-background detail outside passive illustration/demo containers. Type: interaction.

**Choreography:** A broad low-contrast procedural light follows the pointer within a small bounded region; content remains fixed.

**GSAP mechanism:** Two quickTo setters drive x/y or shader uniform values.

**Mobile / reduced motion:** Disable for touch and reduced motion.

**Budget / failure to avoid:** No custom cursor replacement; stop updates outside the section and remove listeners. [API basis](https://gsap.com/docs/v3/GSAP/gsap.quickTo()/).

### M088 — Empty-to-populated explanation

**Role / trigger:** A finite passive illustration of product value. Type: autonomous.

**Choreography:** An empty structure fills with a few relevant objects, groups them, and settles into a complete result.

**GSAP mechanism:** Finite core timeline with labelled collect/organize/resolve phases.

**Mobile / reduced motion:** Final organized diagram for reduced motion.

**Budget / failure to avoid:** Do not use a fake empty-state button, drag handle or clicking cursor. [API basis](https://gsap.com/docs/v3/GSAP/Timeline/).

## Primary API references

The linked documentation was opened and relevant API examples/caveats inspected. This catalog does not bundle GSAP or grant a license to any third-party package; inspect the installed package's current terms before distributing it.

- [ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/): scroll progress, pinning, measurement and horizontal-container limits.
- [React integration](https://gsap.com/resources/React/): scoped setup and cleanup; context-safe callbacks.
- [matchMedia](https://gsap.com/docs/v3/GSAP/gsap.matchMedia()/): responsive and reduced-motion lifecycles.
- [Timeline](https://gsap.com/docs/v3/GSAP/Timeline/): ordered and overlapping stages.
- [SplitText](https://gsap.com/docs/v3/Plugins/SplitText/): splitting, masks, autoSplit and accessibility behavior.
- [Flip](https://gsap.com/docs/v3/Plugins/Flip/): capture, apply layout, animate continuity.
- [DrawSVG](https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/): stroke-range animation.
- [MorphSVG](https://gsap.com/docs/v3/Plugins/MorphSVGPlugin/): shape interpolation.
- [MotionPath](https://gsap.com/docs/v3/Plugins/MotionPathPlugin/): route alignment and progress.
- [quickTo](https://gsap.com/docs/v3/GSAP/gsap.quickTo()/): repeated numeric targeting.
- [ScrambleText](https://gsap.com/docs/v3/Plugins/ScrambleTextPlugin/): limited decorative text effects.
- [Observer](https://gsap.com/docs/v3/Plugins/Observer/): input observation; deliberately not required for scroll hijacking.

Register only the plugins actually used. Pin installed versions and verify imports against the package. Do not assume that older Club GSAP tutorials describe current distribution or that this open-source skill's license covers GSAP itself.

Continue with [M089–M132](motion-addendum.md): 44 additional recipes, including 26 scroll-linked treatments.
