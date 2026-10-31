# Art direction for distinctive websites

Use this when establishing or revising a site's visual concept. These are design decisions to make, not a visual template to reproduce. The scope includes portfolios, studios, editorial sites, brands, local services, and product websites. Do not infer a SaaS business model from the framework or reference sites.

## Contents

- [Find the site's premise](#find-the-sites-premise)
- [Choose a direction](#choose-a-direction)
- [Compose around content](#compose-around-content)
- [Build a visual language](#build-a-visual-language)
- [Make it work across screens](#make-it-work-across-screens)
- [Evaluate originality and craft](#evaluate-originality-and-craft)

## Find the site's premise

Before styling, read the supplied content, assets, existing components, and constraints. Identify:

1. Who visits, what they need to understand, and what they should be able to do.
2. The site's strongest real material: work, writing, photography, craft, location, expertise, physical objects, or a useful interaction.
3. The reason someone would choose this person, place, publication, or product.
4. Available proof and missing information. Never invent credentials, clients, reviews, awards, results, availability, or prices.
5. The practical action: view work, read, explore a collection, enquire, book, visit, download, or buy.

Write a brief design thesis: **For [audience], make [subject] feel [specific qualities] through [composition], [type behavior], [image language], and [one meaningful interaction].** Tie each choice to the subject. "Premium, modern, clean" alone is not a thesis.

For an existing brand, evolve its recognizable elements. For a new brief, make reasonable assumptions and state material ones briefly. Ask only for missing information that would change the result substantially; do not make the user choose every font or spacing value.

## Choose a direction

Consider two genuinely different compositions internally, then select the one best supported by the material. A palette swap is not a second direction. Vary hierarchy, image treatment, density, typography, and interaction together.

| Site context | Useful starting premise | Content and behavior to prioritize |
| --- | --- | --- |
| Personal portfolio | An authored index, visual journal, or focused collection | The person's role, selected work, contribution, project detail, and a reachable contact route. Let the work determine image scale. |
| Creative studio | A confident body of work with a clear point of view | Case studies, capabilities grounded in those projects, process where useful, and an enquiry path. Distinguish studio work from generic agency claims. |
| Editorial or publication | A recognizable reading and browsing experience | Story hierarchy, author/date/context, categories, article typography, captions, and related reading. Reading remains comfortable without animation. |
| Brand or collection | A coherent material and cultural world | Product or collection imagery, provenance, details, variants where real, and a clear exploration or purchase path. Build around actual materials and objects. |
| Local or professional service | Trust rooted in a real place and useful answers | Service area, people, process, verified proof, hours/contact details when supplied, and an enquiry or booking flow. Make practical details easy to find. |
| Product website | An understandable object or useful capability | What it does, how it works, relevant specifications, a credible demonstration, evidence, and the next action. A product need not be software. |

These are possible organizing ideas, not required section orders. A photographer may need an almost wordless gallery; a consultant may need a precise argument; a journal may begin with several stories. Do not force all three into one landing-page formula.

## Compose around content

- Outline the information journey in plain language before naming components. Each section needs a purpose: orient, reveal, explain, substantiate, navigate, or enable an action.
- Establish one clear visual priority per composition. Supporting labels, navigation, and decoration should not compete equally with its subject.
- Give adjacent sections different jobs and appropriate spatial rhythms. Change scale or arrangement when the content changes, not just to manufacture novelty.
- Use cards when items genuinely form a collection. Use editorial rows, open grids, full-width media, captions, lists, tables, or direct text where those fit better.
- Keep meaningful content in the first viewport. Do not hide the site's purpose behind a loading performance, a vague slogan, or a mandatory interaction.
- Let projects and stories have individual detail pages when the material warrants it. A visually attractive thumbnail with nowhere useful to go is incomplete.
- Keep navigation and primary actions understandable. An unusual composition should not require guessing what is clickable.

### Write specific copy

Use the subject's nouns, verbs, constraints, and details. Replace interchangeable claims with information the visitor can use. A studio might state its discipline and the work it takes on; a service page might explain the first appointment; an editorial deck should establish the story's tension.

Write action labels that describe their destination or result. Preserve a supplied brand voice; do not automatically impose terse startup copy on an arts publication or a local business. Avoid fabricated urgency, filler FAQs, unsupported superlatives, and promises of quick income. Mark draft content and sample data honestly during review; remove unresolved placeholders before claiming completion.

## Build a visual language

### Typography

Choose type for its relationship to the subject and the content's reading needs. A distinctive sans, a serif, an expressive display face, or a system stack can each be appropriate. Verify font availability and licensing; retain a deliberate fallback.

Define roles rather than isolated sizes: display, section heading, reading text, caption, navigation, and metadata where needed. Check actual words at each role. Tune weight, line height, measure, and tracking together. Oversized display text must still wrap naturally on small screens; do not repair desktop compositions with permanent line breaks that fail elsewhere.

Use restraint in the number of competing type voices. Numerals, dates, multilingual content, long titles, and form labels must look intentional too. Do not render essential copy as an image or split accessible text into unreadable letter fragments for animation.

### Color and surfaces

Choose light, dark, colorful, muted, or mixed surfaces from the concept and assets. Neither dark mode nor beige editorial styling is a universal premium default. Establish semantic color roles and verify readable contrast in actual combinations.

Use borders, shadows, radius, texture, blur, and gradients only when they reinforce the chosen material language or hierarchy. Different component roles may need different geometry. Remove redundant containers and separators before adding effects. Avoid styling every section as the same rounded panel.

### Images and illustrations

Use supplied or properly licensed assets when they express the subject best. Do not substitute random stock photographs for a person's work, a venue, a product, or a team. If an asset is missing, use an honest temporary treatment and identify the need.

Brief original illustrations with a subject, purpose, composition, palette relationship, material, and responsive crop. Illustrate a real idea: a musician's layered tracks, a conservation story's changing habitat, a maker's assembly sequence. A floating object with no relation to the content is decoration, not an explanation.

Keep a family resemblance across imagery through framing, light, perspective, stroke, or texture. Set image focal points deliberately; do not crop faces, objects, or project details accidentally. Use real semantic HTML for text and controls over an illustration.

### Motion as part of the concept

Name the meaning of a motion before implementing it: reveal a collection, connect an image to its detail view, show a material transformation, explain a process, or confirm an interaction. Use the motion reference for implementation and reduced-motion behavior.

Reserve expressive choreography for a few moments that earn attention. Keep ordinary navigation and controls responsive. Every animated composition needs an understandable static state; galleries and stories must remain accessible without hover, scroll choreography, or WebGL. Do not make custom cursors, smooth-scroll interception, 3D, or endless loops default requirements.

## Make it work across screens

Design a mobile composition, not a scaled screenshot of the desktop. Preserve content priority, reading order, and the main action while reconsidering columns, image crops, type size, and sticky behavior.

- Choose breakpoints where the content stops working. Inspect intermediate widths, not only named device presets.
- Test long headings, uneven descriptions, unusually wide media, and empty or unavailable content.
- Preserve meaningful DOM order when using asymmetric grids; visual reordering must not confuse keyboard or screen-reader navigation.
- Give controls visible focus and comfortable touch use. Supply a tap/keyboard equivalent for hover-only reveals.
- Keep captions and important image details legible. A dense desktop composition may need a simpler diagram or alternate crop on mobile.
- Confirm navigation, forms, dialogs, galleries, and sticky elements do not cover content at short viewport heights or enlarged text.
- Keep first content and essential actions available while heavier imagery or decorative scenes load. Reserve media dimensions to prevent jumping layouts.

## Evaluate originality and craft

Inspect rendered screenshots at a narrow mobile width, a medium width, and a desktop width; also operate the page. Use these tests before calling it finished:

1. **Substitution:** could a different person's or company's name replace this one without changing the design? Strengthen the connection to the actual subject if so.
2. **Silhouette:** do the major sections have a deliberate rhythm, or are they the same card grid repeated? Change structure only where content benefits.
3. **Hierarchy:** can a visitor identify the subject, the important content, and the next action quickly? Reduce competing emphasis.
4. **Evidence:** does every claim have supplied facts, actual work, a credible demonstration, or clearly marked sample content? Remove invented proof.
5. **Static state:** does the page still communicate when motion is reduced, media loads slowly, or an optional visual feature fails?
6. **Detail:** inspect alignment, text wrapping, image crops, icon consistency, focus, hover, active and error states, and the footer with the same care as the hero.
7. **Reference distance:** can the inspiration be explained as a principle rather than a copied layout, asset, phrase, or brand effect?

Fix the most visible weaknesses and inspect again. A visual score or the word "premium" is not evidence of quality; show the resulting pages and report the checks actually performed.
