# Art direction and layout system

## Contents
- Brief to direction
- Typography and spacing
- Layout and alignment
- Controls and states
- Distinctiveness critique

## Brief to direction

Write one sentence that connects the product to a visual behavior: “This scheduling product turns conflicting availability into one agreed interval.” That suggests converging timelines, not an unrelated floating orb. Produce three short directions privately, choose one using audience trust, content density, brand character, and feasibility, and record the decision in the plan. Do not use “premium” as the entire design brief.

Define five constraints: a type personality, a dominant surface, an accent role, an underlying grid, and a visual metaphor. Vary those constraints between projects. A museum, logistics company, local clinic, gaming platform, and tax tool should not share the same hero composition simply because their code uses React.

Build a composition before decorating it. Read the page with color removed: heading hierarchy, text measure, CTA priority, and content grouping should remain clear. Add detail only when it clarifies function or expresses a deliberate brand choice.

## Typography and spacing

The following are **starting design tokens**, not measurements copied from the studied sites and not universal requirements. Adjust with real text and browser inspection.

| Token | Narrow starting point | Wide starting point | Decision |
|---|---:|---:|---|
| Body | 16–18px | 17–20px | Reading density and audience |
| Supporting label | 13–14px | 13–15px | Never use faint microtext for essential information |
| Section heading | 28–38px | 40–64px | Length and neighboring illustration |
| Hero heading | 40–56px | 64–104px | Brand character; fit 2–4 intentional lines |
| Body measure | 28–38ch | 45–70ch | Long prose usually needs narrower columns than feature lists |
| Page gutter | 20–24px | 32–80px | Preserve comfortable edges, not hard-coded viewport assumptions |
| Section block padding | 48–80px | 80–144px | Content and motion density; avoid empty full-screen panels |
| Related-item gap | 8–16px | 12–24px | Closer than separation between unrelated groups |
| Layout gap | 24–32px | 32–64px | Shared grid rhythm |

Use a restrained spacing scale such as 4, 8, 12, 16, 24, 32, 48, 64, 96; introduce optical adjustments deliberately. Use `clamp()` with rem-based bounds for responsive type; test zoom and enlarged default text. Avoid fixed-height text containers. Set heading leading according to the actual font, not a global negative-tracking recipe. Body leading normally needs more room than display text.

Select one primary family; add a display or mono family only for a clear role. Define fallbacks, font loading strategy, weight range, and license. Keep data numerals stable with `font-variant-numeric: tabular-nums` when comparisons or counters benefit. Do not animate essential prose letter by letter while users try to read it.

## Layout and alignment

Use a shared content container and named grid lines. Desktop may use 12 columns, tablet 6–8, mobile 4; choose based on content. Align headlines, illustrations, evidence, and CTAs to visible anchors. A thin divider should end at the same logical boundary as its content. Match button text baselines and icon optical weight.

Vary composition by narrative role: an editorial split, a wide process diagram, an asymmetric evidence column, a dense comparison, a full-width statement, and a compact FAQ can share one system. Do not alternate left/right illustrations mechanically eight times. Do not pack unrelated topics into equal cards because a grid is easy to code.

Use CSS layout for reflow and GSAP transforms for motion. Reserve media/canvas aspect ratios before hydration. Pin a wrapper, animate an inner element, and keep text in DOM order. Avoid overlapping foreground art on body text. Design mobile independently: change the arrangement, simplify depth, reduce ornament, and keep the explanation complete.

Use borders and surface contrast to express grouping before adding blur or shadow. Limit accent colors to meaningful roles. Explain any deliberate repetition in the plan. A card needs a grouping reason, not just a radius.

## Controls and states

| Element | Required design/behavior |
|---|---|
| Main CTA | Verb + outcome, strongest contrast, working destination/action |
| Secondary CTA | Distinct lower emphasis; do not compete with the main action |
| Navigation | Real routes, active state, keyboard access, mobile open/close, Escape where applicable |
| Form | Persistent labels, helpful validation, associated errors, loading/success, no invented submission success |
| Card link | One clear interaction boundary; avoid nested conflicting links |
| Accordion | Button with expanded state, keyboard behavior, visible focus; real page UI only |
| Price/comparison | Explicit units, period, conditions, and actual supplied values |
| Focus | Visible indicator with enough contrast; never remove outlines without replacement |
| Touch target | Aim for comfortable 44px targets; verify spacing and applicable accessibility criteria |
| Disabled state | Explain unavailable actions; don't rely on color alone |

Buttons belong to the real site. Illustration/demo regions must contain no buttons, links, inputs, sliders, tabs, or decorative controls pretending to be usable. A visual progress marker is fine if it does not resemble a control and is not focusable.

## Distinctiveness critique

Score each criterion 0 (missing), 1 (partly resolved), or 2 (specific and verified):

1. Product specificity: could this exact page sell an unrelated product after changing its logo?
2. Content: does each section answer a different real visitor question?
3. Typography: does scale, measure, wrapping, and font character serve the content?
4. Composition: do section arrangements vary meaningfully within one alignment system?
5. Illustration: can the user explain what the code artwork demonstrates?
6. Motion: does animation reveal sequence, relationship, hierarchy, or state?
7. Interactions: do real controls work and communicate state?
8. Mobile: is the layout recomposed rather than merely shrunk?
9. Accessibility: can a keyboard/reduced-motion user complete the same task?
10. Restraint: are visual effects competing with the primary task?

Target at least 16/20 with no zero in content, interactions, mobile, or accessibility. This is an editorial review aid, not an objective certification. Show evidence, not just a self-assigned score. A high score never excuses a missing GSAP section or a broken route.
