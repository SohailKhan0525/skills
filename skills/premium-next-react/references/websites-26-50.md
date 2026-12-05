# Website studies 26–50

Observed 2026-12-05. This is an evidence-bounded comparative study, not a pixel-perfect reconstruction or an exhaustive usability audit. All 25 official sites were attempted in the cloud browser after primary-page research. Twenty-two produced at least a partial visible layout; Instacart, Amazon, and Warby Parker did not. Partial rendering and locale differences are recorded per entry.

**Evidence rules.** “Live cloud visual” means an actual rendered desktop screenshot was inspected, primarily the initial viewport and the next section when visible. “DOM/text” supports content and hierarchy, not visual claims. No exact CSS spacing, typeface identification, mobile layout, hover behavior, animation timing, GSAP usage, or full interaction coverage is inferred. A blocked record remains an attempted study and is not counted as a completed visual audit. Source pages change; the date identifies this pass.

**Transfer rules.** Recommendations below are original code-only adaptations, not descriptions of the source implementation. Use React/Next.js, DOM, SVG, Canvas, or procedural WebGL as appropriate. GSAP sequences must explain the actual product; keep genuine navigation and conversion controls outside decorative demos. Demos animate automatically and contain no buttons or fake button affordances. Do not copy photography, marks, proprietary product geometry, or exact compositions. No third-party assets are bundled here.

## 26. Airbnb

Source: [https://www.airbnb.com/](https://www.airbnb.com/) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** The page prioritizes the accommodation task through Homes, Hotels, Experiences, and Services navigation and a destination/date/guest search. The extracted content includes hosting and a long inspiration taxonomy. Browsing is organized as repeated destination-specific listing rows rather than one generic feature grid.

**Visual observation.** The cloud page used a white field, coral wordmark, centered illustrated category tabs, and a large segmented pill search. Rows of rounded listing images had compact captions below and favorite controls at their corners. A centered price-disclosure modal dimmed the page; its broad dark acknowledgment button dominated that temporary state. Consistent card baselines and repeated gutters make a dense catalogue scannable.

**Code-only transfer.** Borrow the task-first hierarchy and repeated card rhythm. For a code-only travel concept, use original SVG route or itinerary diagrams and truthful text-based listing summaries. A GSAP path-progress sequence can explain a journey; it must not counterfeit a property photograph or move the search controls.

**Limits.** Hero and initial listing rows visible; disclosure overlay partially obscured content. No search submission, mobile, hover, or motion-engine test.

## 27. Booking.com

Source: [https://www.booking.com/](https://www.booking.com/) · Evidence: Live cloud visual + cloud DOM; research reader blocked · Observed: 2026-12-05

**Content and UX.** The cloud DOM exposes a travel-mode navigation, destination/date/party search, booking benefits, offers, property types, destinations, accommodation deals, loyalty, and a substantial destination footer. A membership promotion appears above this task flow. The research reader encountered a JavaScript verification response; browser evidence is the source for the rendered design.

**Visual observation.** A saturated blue header and hero carry a large left-aligned white title. A yellow-edged segmented search overlaps the transition into the white body. Four equal bordered benefit cards sit below with aligned headings. A centered white membership modal uses a strong blue action and close control; the backdrop reduces contrast behind it. The search boundary is unusually emphatic relative to ordinary cards.

**Code-only transfer.** Use a distinct task surface and concise reassurance adjacent to a complex form. Animate an original calendar-to-itinerary diagram with GSAP, keeping the real booking form stable. Treat offers, benefits, and destinations as different content structures, not eight copies of the same card section.

**Limits.** Initial viewport and cloud DOM inspected; membership modal obscured part of the page. No purchase or search interaction.

## 28. Expedia

Source: [https://www.expedia.com/](https://www.expedia.com/) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** Travel-mode tabs distinguish stays, flights, cars, packages, activities, and cruises. The search groups destination, dates, and travelers, with a flight-bundling option. Further content provides a seasonal offer, vacation themes, and destination/editorial navigation. This is a conversion form followed by discovery, with the form retaining the highest functional priority.

**Visual observation.** The screenshot shows a narrow dark regional strip, a white navigation band, then a sea photograph with a large centered yellow headline. A rounded white booking panel overlaps the hero boundary. Mode icons and labels occupy one row above aligned search fields. Wide outer gutters continue into a large rounded promotional banner below. The elevated form separates interaction from the busy background.

**Code-only transfer.** Preserve clear mode selection and the overlap between storytelling and task entry. Replace scenic media with an original procedural destination network, using GSAP to connect itinerary stages. Keep form labels, dates, validation, and the search button fully functional outside the decorative diagram.

**Limits.** Hero, booking surface, and next promotion visible. Section taxonomy comes from extracted text; no precise layout measurements or motion test.

## 29. Tripadvisor

Source: [https://www.tripadvisor.com/](https://www.tripadvisor.com/) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** The main task is destination and activity discovery. Extracted sections group interests, experiences with ratings/review counts/prices, foundation messaging, editorial stories, seasonal collections, and destinations. The experience records put decision evidence near each choice rather than leaving all credibility to a separate testimonial section.

**Visual observation.** A white header, dark green identity, and heavy centered search heading establish a simple initial hierarchy. The broad rounded search has a vivid green pill action. Below, a large green split panel pairs photography with a compressed bold headline, a thin divider, and a dark pill CTA. Generous whitespace separates the search from the promotional block; the latter has a much denser visual mass.

**Code-only transfer.** Use evidence-rich cards for decisions and a different editorial composition for inspiration. A code-only version can animate an original route, attraction cluster, or recommendation sequence with GSAP. Ratings must come from real data or be clearly labeled illustrative; avoid fictional social proof.

**Limits.** Hero/search and first promotional section visible; later section order inspected through text. No interaction or mobile validation.

## 30. Uber

Source: [https://www.uber.com/](https://www.uber.com/) · Evidence: DOM/text + live cloud visual; locale variants · Observed: 2026-12-05

**Content and UX.** The inspected pages lead with a ride quote, then explain the process, planning and reservation, premium service, delivery, membership, earning, business travel, and app access. The primary task is entering pickup and destination; account access is secondary. The research reader localized to Switzerland while the cloud page localized to India, so regional copy is not treated as identical.

**Visual observation.** The cloud hero and navigation were black with a large white left-aligned heading. Two light input fields stack vertically and are joined by a small route indicator. A solid white pricing action sits beside an underlined account path. The opposite media area was not fully rendered in the capture. Dark cards begin below; strong contrast and aligned field edges make the form the visual anchor.

**Code-only transfer.** Translate the process into an original SVG route with GSAP-drawn progress and timed vehicle-state changes. Keep the actual pickup form outside the illustration. Use audience-specific ride, earn, and business sections with distinct evidence, rather than decorative repeated benefits.

**Limits.** Cloud hero partly rendered; right media not assessed. Process taxonomy came from primary text in another locale.

## 31. Lyft

Source: [https://www.lyft.com/](https://www.lyft.com/) · Evidence: Live cloud visual + cloud DOM; reader failed · Observed: 2026-12-05

**Content and UX.** The browser content separates riders, drivers, business travel, safety, community, accessible rides, and app acquisition. Rider signup is the first action; the next visible section pivots explicitly to driver earnings. This lets the homepage address a two-sided marketplace without making both audiences compete within one undifferentiated form.

**Visual observation.** The white navigation uses a magenta logo, visible vertical separators, and a compact rounded ride action. A spacious split hero places a broad rectangular human photograph on the left and a large bold heading, narrow paragraph, and purple pill signup on the right. The following driver section changes to an offwhite background and alternates the composition. Text blocks remain short relative to their surrounding negative space.

**Code-only transfer.** Borrow the audience separation, alternating compositions, and clear action hierarchy. A code-only mobility illustration can animate a route match and completed trip in GSAP without simulated buttons. Distinguish rider benefits from driver economics with real product-specific content.

**Limits.** Hero and beginning of driver section visually inspected; full section taxonomy from cloud DOM. No source motion implementation inferred.

## 32. DoorDash

Source: [https://www.doordash.com/](https://www.doordash.com/) · Evidence: DOM/text + partial cloud render · Observed: 2026-12-05

**Content and UX.** Primary content divides customer delivery, Dasher work, merchant growth, and app acquisition. Subsequent sections cover restaurants, membership, groceries, convenience, beauty, flowers, alcohol, pets, recruitment, and local directories. The page expands the meaning of delivery through concrete categories before returning to the supply-side audiences.

**Visual observation.** The cloud capture was incomplete: assets and much of the intended hero presentation were absent. A red sign-in pill and address-related utility controls were visible, followed by three audience columns. Broken images mean their intended composition, type scale, and whitespace cannot be reliably judged. The incomplete rendering is evidence of access limitations, not a minimal design to imitate.

**Code-only transfer.** Use the documented category and audience taxonomy to plan a delivery website. Build an original code-only packing-and-route illustration with a GSAP state sequence: items assemble, package seals, route progresses, arrival appears. Keep checkout and address entry as real external controls; never place clickable-looking buttons inside the decorative demo.

**Limits.** Partial visual only; intended hero colors, spacing, media, and animation unverified. Broader observations are text-grounded.

## 33. Instacart

Source: [https://www.instacart.com/](https://www.instacart.com/) · Evidence: DOM/text only; cloud 403 · Observed: 2026-12-05

**Content and UX.** The primary text describes delivery and pickup, localized stores, filters such as speed, offers, price, grocery, and pickup, a three-step shopping explanation, scale proof, and FAQs. It emphasizes both choosing a store and understanding shopper updates. This connects catalogue selection to the operational experience after ordering.

**Visual observation.** The cloud page returned a bare 403, so no intended layout, typography, spacing, colors, button shape, alignment, or animation was visually verified. A generic 403 does not establish a bot-specific cause. Only the semantic grouping and sequence available from the primary text are used here.

**Code-only transfer.** For a code-only grocery service, combine a clear store-selection task with an original SVG basket assembly and shopper-route timeline. GSAP can animate item grouping, substitution states, and delivery progress automatically. Place real filters and ordering controls outside the illustration; explain delivery constraints before conversion. These are proposed design directions, not claims about the blocked page.

**Limits.** Cloud visual access blocked by generic 403; no attempt to bypass. No current visual conclusions.

## 34. Amazon

Source: [https://www.amazon.com/](https://www.amazon.com/) · Evidence: Blocked primary reader and cloud navigation; no design evidence · Observed: 2026-12-05

**Content and UX.** The primary research reader returned a verification response instead of homepage content. Cloud navigation failed with an HTTP response error, and the resulting error-page context could not be inspected under browser policy. Therefore this record documents an attempted study, not a successful examination of the current storefront or its sections.

**Visual observation.** No current typography, spacing, color, grid, CTA, navigation hierarchy, alignment, or animation was verified. Familiarity with earlier Amazon pages is deliberately not substituted for evidence. The failure must remain visible in any count of researched versus visually studied sites.

**Code-only transfer.** Treat this entry as a deferred commerce audit. When access is available, inspect search prominence, category hierarchy, product comparison facts, delivery information, cart feedback, and narrow-screen density. For an independent code-only commerce build, an original specification diagram may supplement truthful product text, but cannot replace required product evidence. Any GSAP fulfillment illustration is a proposal and should leave purchase controls stable.

**Limits.** No usable visual or semantic homepage evidence; cannot support a source-derived design pattern. Browser and reader limitations retained.

## 35. Shopify

Source: [https://www.shopify.com/](https://www.shopify.com/) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** The primary content organizes commerce by merchant jobs: building, selling, marketing, running operations, getting paid, and customization. Merchant examples, checkout, and other platform capabilities extend the initial acquisition message. Self-service entry is prominent, while navigation supports different business stages and technical needs.

**Visual observation.** A darkened photographic hero fills the width behind a white overlaid navigation. A very large, relatively light left-aligned heading and short supporting copy occupy the lower-left area, with a white pill start action. A secondary outlined agent-related action appears farther right. The next dark rounded section begins at the bottom of the viewport. Large type and asymmetrical placement carry more identity than a dense collection of cards.

**Code-only transfer.** Use merchant jobs as the section architecture. Replace photography with an original procedural storefront-to-order-to-fulfillment scene; GSAP can expose each state as the story advances. Keep conversion actions outside that animated illustration, and avoid copying the source composition or brand assets.

**Limits.** Hero and next-section boundary visually inspected; broader taxonomy from text. No source animation library identified.

## 36. Etsy

Source: [https://www.etsy.com/](https://www.etsy.com/) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** Search, gifts, product categories, curated discoveries, featured interests, and product records drive the homepage. The primary content includes sale and original prices and favorite actions. Editorial discovery sits alongside an enormous marketplace taxonomy; gift intent supplies a useful route for visitors who do not know a specific product name.

**Visual observation.** The captured page has a warm offwhite field, orange serif wordmark, and very wide outlined pill search with a round orange action. Compact thematic navigation sits beneath. An asymmetric campaign row combines a wide split text/photo panel with a smaller image tile. The campaign heading uses a serif face while utility labels use sans typography; a white pill action sits inside the text half. Lower product media remained loading placeholders.

**Code-only transfer.** Borrow intent-based discovery and the contrast between editorial type and compact utility text. For code-only output, animate original SVG craft construction or gift grouping with GSAP; retain honest product information and real purchase controls separately.

**Limits.** Hero and navigation visually inspected; lower product grid incomplete. No exact typeface or spacing measurements.

## 37. eBay

Source: [https://www.ebay.com/](https://www.ebay.com/) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** The page exposes account, watchlist, selling, cart, category search, advanced search, and a substantial category taxonomy before promotional content. The current campaign includes live shopping, followed by seller-related education. Navigation density serves returning shoppers while campaign content offers a separate discovery path.

**Visual observation.** Three compact navigation levels sit above a wide search field, category selector, and large blue search pill. The hero is a broad rounded dark live-event promotion: bold left-aligned copy and bright green action balance right-side media and a QR element. The next pale split section begins below. The distinction between dense utility rows and a spacious promotional canvas creates hierarchy without hiding the catalogue.

**Code-only transfer.** Use a tightly organized utility header only when the product genuinely needs it. Translate seller or auction mechanics into an original GSAP timeline of listing, bidding, and completion states; do not invent live bid values or fabricate activity. Keep search, watchlist, and purchase interactions as real accessible controls.

**Limits.** Header, promotion, and next-section start visually inspected. Later taxonomy from primary text; no live purchase flow.

## 38. Nike

Source: [https://www.nike.com/](https://www.nike.com/) · Evidence: DOM/text + live cloud visual; localized content · Observed: 2026-12-05

**Content and UX.** The primary content is campaign-led retail with short shopping actions, product collections, Jordan selections, technical products, and sports fan gear. Audience and product categories support direct shopping, while the large campaign gives an emotional entry point. The cloud page localized regionally, so campaign details may differ from the text reader.

**Visual observation.** A compact white utility/header and centered categories sit above a thin promotion strip. Full-width athlete media dominates the hero. Heavy condensed uppercase white type sits low and centered, with concise support and paired white pill actions. Carousel dots and separate pause/arrows are visible near the lower edge. The hierarchy depends on the relationship between media, bold type, and sparse controls, not many simultaneous text blocks.

**Code-only transfer.** Adapt the disciplined short copy and product-specific technical sections. For a code-only sports brand, use original procedural geometry, material cross-sections, or motion trails with GSAP. Preserve a clear pause option for persistent movement; source controls do not justify adding buttons inside the requested decorative demo.

**Limits.** Hero and carousel controls visually observed; no claim about video playback timing, GSAP, or responsive behavior.

## 39. Adidas

Source: [https://www.adidas.com/us](https://www.adidas.com/us) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** The content combines audience/category navigation, new releases, college fan merchandise, and a gift guide. The extracted carousel guidance explicitly mentions keyboard arrow navigation, providing a useful accessibility clue. Different shopping intents remain explicit instead of being collapsed into a single generic shop action.

**Visual observation.** The screenshot has a black shipping strip, white header, prominent logo, uppercase categories, compact utility links, and search. A full-width campaign image carries a very large spaced serif heading near the center. Smaller white label strips and rectangular outlined audience actions with arrows sit lower-left. The next white section introduces a bold condensed heading and horizontal product collection. This contrast of serif campaign display, uppercase utility, and condensed section type is specific and deliberate.

**Code-only transfer.** Borrow intentional typographic roles and accessible collection navigation. Create original code-only material or performance diagrams, with GSAP revealing construction layers on scroll. Real audience/category links belong outside the animated demonstration. Preserve readable static text when motion is reduced.

**Limits.** Hero and beginning of collection section visually inspected. Keyboard support observed in text, not interactively tested.

## 40. IKEA

Source: [https://www.ikea.com/us/en/](https://www.ikea.com/us/en/) · Evidence: DOM/text + partial cloud visual · Observed: 2026-12-05

**Content and UX.** The primary content has extensive departments, membership offers, grouped deal tiles, terms adjacent to offers, and service information. Extracted controls include video pause/transcript and skip-list links. These semantic affordances matter for a visually busy catalogue: users can bypass repeated groups and access nonvisual explanations.

**Visual observation.** The partially rendered cloud page shows a black regional/store utility bar, white main navigation, long pale search pill, and a broad row of rounded category chips. The offer area uses an irregular grid of large and stacked rectangular tiles with white text overlays and directional arrows. Offer terms sit immediately below. Some logos, imagery, and controls were missing or degraded, so the intended media balance and complete styling were not verified.

**Code-only transfer.** Use grouped offers with nearby conditions and task-oriented category navigation. A code-only home concept can animate original parametric room layouts or assembly diagrams in GSAP. Keep pricing and availability truthful, and provide static alternatives to animated assembly steps.

**Limits.** Partial assets only; observed grid and control grouping are usable, final imagery and some styling are not.

## 41. Uniqlo

Source: [https://www.uniqlo.com/us/en/](https://www.uniqlo.com/us/en/) · Evidence: Sparse DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** The extracted page exposes the central women, men, kids, and baby routes, category navigation, and app access, but provides limited body text. The visual capture therefore contributes more to the hero study than the research reader. The homepage makes a seasonal promotion the dominant entry surface.

**Visual observation.** The hero is a full-width mosaic of product and lifestyle imagery. A red square brand mark sits top-left with white uppercase audience navigation across the image. A long white pill search and lightweight utility icons sit to the right. A large central red promotion block carries tall uppercase typography and date information; the next white category area begins below. No separate hero CTA was clearly visible in the inspected frame, so one is not invented.

**Code-only transfer.** Borrow clear audience routing and strong typographic campaign organization. For a code-only apparel concept, use original fabric-wave shaders or SVG construction diagrams with GSAP. Do not present procedural fabric as a real product photograph; maintain useful specifications and external shopping controls.

**Limits.** Initial viewport only; limited semantic body extraction. No lower-section layout, interaction, or motion implementation verified.

## 42. Patagonia

Source: [https://www.patagonia.com/](https://www.patagonia.com/) · Evidence: DOM/text + partial cloud visual; different locale · Observed: 2026-12-05

**Content and UX.** The primary reader redirected to the UK/Europe storefront, with commerce, sports, activism, repair and circularity, gift guidance, durability guarantees, and service links. This provides a broader product-and-values architecture than a simple catalogue. The cloud visit used the US domain, so offer copy and section order may differ.

**Visual observation.** The cloud screenshot shows a black utility strip and simple white header with wordmark and categories. In the large turquoise hero, a right-aligned white text group contains an eyebrow, title, short paragraph, and four white pill audience actions arranged in two rows. The intended background media was missing, so the flat turquoise area is not treated as an intentional final visual. Alignment and CTA grouping were still legible.

**Code-only transfer.** Use substantive repair, material, and responsibility content when supported by the product. A code-only illustration can animate an original repair or material-lifecycle diagram with GSAP. Keep environmental claims verifiable and distinguish functional audience links from the automatically animated visual.

**Limits.** Missing hero media; qualitative alignment only. Broader section observations come from a different locale.

## 43. Allbirds

Source: [https://www.allbirds.com/](https://www.allbirds.com/) · Evidence: DOM/text + live cloud visual with region modal · Observed: 2026-12-05

**Content and UX.** The primary content groups men and women, comfort messaging, new arrivals, best sellers, quick-add shopping, materials, everyday use, and newsletter entry. The content moves from product selection to the reasons behind comfort and material choices, offering specific explanation after the campaign.

**Visual observation.** The cloud page uses a warm beige field and narrow dark shipping strip. A white rounded navigation bar is inset from the edges above a very large rounded photographic hero. Relatively small campaign copy and paired white audience pills sit near the bottom-right of the visual. A centered white region-selection modal with a full-width dark confirmation action obscures part of the page. Its strong box contrasts with the intentionally quiet campaign typography.

**Code-only transfer.** Borrow restrained text over a large product-specific visual and explain materials in a separate section. Replace photography with original procedural sole, fiber, or cushioning geometry. GSAP can reveal layers and pressure states; keep genuine shopping actions outside the illustration and avoid invented material claims.

**Limits.** Hero partly covered by a normal region modal; later sections text-only. No source animation engine claim.

## 44. Warby Parker

Source: [https://www.warbyparker.com/](https://www.warbyparker.com/) · Evidence: DOM/text only; explicit cloud access block · Observed: 2026-12-05

**Content and UX.** The primary text combines eyewear categories with eye exams, insurance, a style quiz, new collections, color browsing, store discovery, insurance checking, app/virtual try-on, and social impact. These routes support both choosing a frame and arranging the service around it, with distinct tasks rather than one universal CTA.

**Visual observation.** The cloud page displayed an access restriction attributed to unusual device/network activity and automated activity. The block was reported and not bypassed. No current visual hierarchy, typeface, spacing, alignment, button styling, or animation was verified; earlier assumptions about the brand are not used as live evidence.

**Code-only transfer.** Use the semantic lesson of pairing product discovery with practical service support. An original code-only eyewear diagram can animate frame dimensions, hinge construction, and lens states with GSAP. It cannot stand in for an accurate medical assessment or a real virtual try-on. Keep appointment and shopping actions outside the demonstration.

**Limits.** Explicit cloud bot/activity block; visual study unavailable. This entry supports content architecture only.

## 45. Glossier

Source: [https://www.glossier.com/](https://www.glossier.com/) · Evidence: DOM/text + live cloud visual · Observed: 2026-12-05

**Content and UX.** The primary navigation separates fragrance, makeup, skincare, balms, body, goods, and sets, with shipping and promotion messaging. The initial page is campaign-led, followed by merchandise discovery. Category specificity prevents a strong visual identity from obscuring the actual shopping routes.

**Visual observation.** A compact white header uses small uppercase category labels. Full-width photography supports a small white rectangular information panel near the upper-left, including a restrained outlined rectangular shopping action. An enormous cropped italic white brand word stretches across the bottom of the hero. Below, a fine section label aligns left while a thin-outlined shopping action sits right. The dominant effect comes from extreme scale contrast between branding and utilitarian controls.

**Code-only transfer.** Borrow purposeful scale contrast and minimal utility styling, not the wordmark or photographic composition. For a code-only beauty concept, create original procedural product geometry, ingredient structures, or texture fields animated with GSAP. Use factual product properties and keep all real shopping controls separate from the automatic illustration.

**Limits.** Hero and next merchandising header visible. No motion, hover, or exact font identification performed.

## 46. Aesop

Source: [https://www.aesop.com/](https://www.aesop.com/) · Evidence: DOM/text + partial cloud visual · Observed: 2026-12-05

**Content and UX.** The primary navigation uses both product categories and decision factors such as concerns, skin types, ingredients, and fragrance. Gift and fragrance finders add guided discovery. This semantic depth is useful for products where the buyer may know a need but not the appropriate category name.

**Visual observation.** The partially rendered screenshot has a centered serif wordmark within layered navigation, a centered serif headline, restrained supporting copy, and a long narrow outlined action with an arrow. The next cream-colored region starts with a centered serif heading and three product positions. Much of the intended imagery was missing, so pale or gradient placeholder regions cannot establish the final palette, material texture, or media composition. The measured-looking restraint is qualitative, not a pixel audit.

**Code-only transfer.** Borrow the concern-to-product information architecture and restrained type hierarchy. Build original SVG ingredient relationships or procedural material studies animated in GSAP. Avoid unsubstantiated benefit claims; keep finder and purchase controls outside the decorative visual.

**Limits.** Partial media; usable typography/alignment observations limited to rendered elements. No complete intended hero verified.

## 47. Tesla

Source: [https://www.tesla.com/](https://www.tesla.com/) · Evidence: Live cloud visual; sparse primary reader · Observed: 2026-12-05

**Content and UX.** The primary reader exposed little usable body content, so the study relies on the rendered initial page. It presents a vehicle model and offer with immediate paired actions, plus a separate demo-driving route. The initial task is model consideration rather than a long explanatory form.

**Visual observation.** A shallow white header centers the principal navigation. A full-width vehicle photograph fills the hero. The model heading and underlined offer sit centered near the top, followed by equally sized blue primary and white secondary rectangular buttons. Carousel arrows occupy the sides of the visual. A cookie banner covers part of the lower area, and a small persistent demo-drive action appears near the bottom. The alignment is centered and the image carries most of the visual mass.

**Code-only transfer.** For code-only output, create an original vehicle or product schematic using procedural geometry, with GSAP revealing dimensions or energy flow. Avoid implying an invented render is an exact product. Preserve stable order/demo controls and concise offer conditions outside the animated scene.

**Limits.** Initial viewport only; no broader section taxonomy, purchase, carousel, or motion-engine test.

## 48. Rivian

Source: [https://rivian.com/](https://rivian.com/) · Evidence: Live cloud visual; sparse primary reader · Observed: 2026-12-05

**Content and UX.** The initial page presents a vehicle model with supporting offer copy, two conversion paths, and a prominent demo-drive entry in navigation. The research reader returned little body content, so lower-page sections are not inferred. The visual study concerns the homepage hero and its immediate transition.

**Visual observation.** A floating white rounded navigation bar is inset from the viewport edges. The dark wordmark anchors the left, categories sit centrally, and a yellow demo-drive action anchors the right. A landscape and vehicle photograph fills the hero. Large stacked white text occupies the left, with a narrow paragraph and paired solid-white/outlined rounded actions beneath. The vehicle occupies much of the right and lower field; edge carousel arrows and the next pale panel are visible.

**Code-only transfer.** Borrow clear separation between navigation, offer, and media. Replace photography with original terrain geometry or a product mechanism scene, animated through GSAP with restrained camera movement. Keep text readable and real conversion controls outside the visual; do not simulate actual driving performance.

**Limits.** Hero only plus next-panel boundary. No lower-page or actual animation behavior verified.

## 49. Porsche

Source: [https://www.porsche.com/](https://www.porsche.com/) · Evidence: DOM/text + live cloud visual; locale mismatch · Observed: 2026-12-05

**Content and UX.** The primary reader redirected to a German-language Swiss page with model discovery, energy types, specifications, available vehicles, and lifestyle/accessory routes. These semantic groups distinguish product selection from immediate inventory availability. The cloud hero was inspected separately and should not be assumed to have identical localized copy.

**Visual observation.** The initial cloud viewport is dominated by a dramatic blue vehicle image. Navigation is minimal and dark/translucent, with menu access on the left and a centered wordmark. No main heading or conversion action was clearly readable in the inspected hero frame, so their position, styling, and presence are not invented. The composition provides evidence of an image-first opening, but not of the complete conversion hierarchy or scroll choreography.

**Code-only transfer.** For an independent code-only automotive experience, pair an original procedural product scene with actual specifications and clear model-selection controls. GSAP can synchronize a restrained exploded-view or energy-path explanation. Do not imitate the car design or infer source motion technology from a still capture.

**Limits.** Initial image-led viewport only; section taxonomy from another locale. Exact CTA and scroll behavior unverified.

## 50. Mercedes-Benz

Source: [https://www.mercedes-benz.com/en/](https://www.mercedes-benz.com/en/) · Evidence: DOM/text + live cloud visual with missing brand asset · Observed: 2026-12-05

**Content and UX.** The primary page emphasizes brand experiences, heritage, innovation, museum, and community, while exposing routes to new cars, configuration, and test drives. This is a brand editorial destination as well as a path toward commerce, so its section architecture should not be copied into a product that needs immediate transactional utility.

**Visual observation.** The settled screenshot has a dark header with search at the right; the central brand asset did not render completely. A landscape image fills the hero. A left-positioned serif two-line headline sits above short sans supporting copy and a small white pill exploration action with an arrow. A strong dark gradient toward the bottom protects the text, while broad open space surrounds the headline block. The serif/sans contrast gives the campaign an editorial register.

**Code-only transfer.** Borrow the distinction between brand storytelling and product selection. Use original code-generated mechanism, light, or material studies, with GSAP transitions connecting meaningful story chapters. Keep configuration/test-drive actions real and outside the automatic illustration.

**Limits.** Hero visual usable except missing logo asset; broader sections text-grounded. No mobile, hover, or motion implementation test.

