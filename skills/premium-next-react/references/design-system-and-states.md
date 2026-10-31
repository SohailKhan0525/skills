# From a visual concept to a finished interface

Read after choosing the art direction and before repeating components. Define a small system specific to the website, then use it to make details consistent. These are decisions and review methods, not prescribed colors, fonts, dimensions, or page sections.

## Give each page a role

Record how someone reaches the page, what they know, and what they need next. A visitor arriving through a particular project has different needs from someone entering a studio homepage. An event invitation may need a focused reservation path; a journal needs browsing and reading paths.

Choose a primary emphasis without suppressing useful navigation. Do not impose a single conversion action on a multi-purpose homepage, nor make every link equally prominent on a focused campaign. If the arrival context is unknown, state a reasonable assumption and continue.

For each proposed section, finish this sentence: **After this section, the visitor can understand, trust, compare, or do ____ because ____ is visible.** Remove or combine sections that answer nothing. Place relevant evidence near the claim. Do not add unsupported statistics, testimonials, guarantees, or FAQs just to complete a template.

## Create a project-specific token contract

Define tokens in the existing styling system: CSS variables and classes, theme configuration, or the project's equivalent. Prefer semantic names over copied values scattered through components. Keep the contract small enough to explain and use.

| Family | Decisions to record | Inspect with real content |
| --- | --- | --- |
| Text roles | Display, heading, reading, label, caption; font, weight, size range, line height, tracking, measure | Long titles, numerals, multi-line labels, captions, accented characters |
| Color roles | Canvas, raised surface, strong/quiet text, action, focus, feedback | Actual foreground/background pairs and all interactive states |
| Layout roles | Content width, reading width, gutters, section gaps, component insets | Narrow screens, wide screens, short viewports, zoom |
| Shape and detail | Corner families, borders, elevation, icon treatment | Repeated components, image crops, close nested edges |
| Motion roles | Immediate feedback, state transition, authored sequence | Rapid input, interruption, reduced motion, touch |

Set a readable minimum and a deliberate maximum for fluid display type; tune line height and measure with it. Define body text for sustained reading. Do not require every type role to scale, every site to use two fonts, or every value to fit one framework's default scale. Retain supplied brand typography when available.

Use role names that match this project, such as `type-display`, `type-reading`, or `space-section`, rather than a large universal taxonomy. Add a role only when repeated content needs it. Consolidate accidental near-duplicates; retain purposeful differences between, for example, an editorial heading and a form label.

Build one representative composition and one small control group before propagating the system. Check a heading, paragraph, image, caption, link, button, and relevant input together. This exposes disagreements between tokens that a hero alone will conceal.

## Refine optical relationships

- Align visible edges and text baselines, not merely component bounding boxes. Check icons and images whose internal whitespace makes mathematical alignment look wrong.
- When rounded surfaces sit close inside one another, use `inner radius ≈ max(0, outer radius − inset)` as a starting construction aid. Judge the result at actual size; different shapes or uneven insets may need a different treatment.
- Give radius, border, and shadow a role. A photograph, button, and callout do not automatically need identical corners or containers.
- Check where long text wraps instead of inserting permanent line breaks to rescue one screenshot. Use balanced wrapping where supported and appropriate; verify fallback behavior.
- Inspect captions, punctuation, icon weight, hover/focus edges, and section transitions at the same care level as the headline. Remove extra visual treatment when it competes with content.

## Map states to actual functionality

Create a short inventory before calling an interactive component complete. Include only states the component can enter; a plain link does not need a fabricated loading screen.

| Component | Likely states to consider | Input and recovery |
| --- | --- | --- |
| Navigation link | Rest, hover, focus, current destination | Keyboard activation; direct URL and return route |
| Menu or dialog | Closed, opening, open, closing | Touch/keyboard; Escape; focus entry and return |
| Filter or gallery | Selected, results, no matches, media unavailable | Visible controls; reset; useful image fallback |
| Form | Editing, invalid, sending, accepted, failed, unavailable service | Labels; retained values; retry; specific status announcement |
| Optional media scene | Poster, requested, loading, ready, unsupported, failed | Static content remains useful; stop/pause or fallback |

Use visible focus even when there is no hover effect. Active feedback can use color, border, or restrained movement according to the concept; it need not always shrink the control. Do not use motion as the only signal of selection or success.

Choose loading feedback from the operation. Reserve space when the destination layout is known; use concise progress or a status indicator when it is not. Avoid simulated waits or loading placeholders on already available content.

Write feedback in the vocabulary of the task. A confirmation should identify the accepted action; a failure should identify the obstacle and available recovery. Do not tell a visitor that an enquiry was sent when only client validation finished. Keep entered text after network failures and restore a sensible focus location after views close.

## Finish the routes and surrounding details

Inspect each included route as a direct destination, not only as a click from the homepage:

- Confirm browser refresh, nested paths, anchors, selected navigation state, and back/forward behavior.
- Give unknown routes a useful recovery path appropriate to the router/host. Avoid a blank page or an unrelated default error screen.
- Set a deliberate title, description, favicon, and share image where available. Use a real canonical domain only when known; decide indexing from the actual publishing intent.
- Check footer links and contact destinations. Omit invented legal pages and dead links. Use supplied policies or flag the specific content dependency where applicable.
- Ensure an image viewer, project page, or isolated campaign has a clear way to close, return, or continue.
- Preserve disabled/unavailable explanations, including missing services, without exposing implementation jargon in normal visitor flows.

Run the skill's quality gates on the result. A token table and state inventory support review; they do not prove that the rendered website is polished or accessible.
