# Study of the four supplied videos

Observed 2026-12-05. Method: decoded local video metadata and extracted twelve evenly spaced frames per clip, then inspected the contact sheets and temporal differences. These are sampled frame studies, not source-code inspection or a frame-by-frame runtime trace. Durations are container-reported. The clips do not establish which rendering engine or animation library produced them.

The user's **third attachment** is `Damir_Sokolovsky_-_Rejected_design____oHlUVp.mp4`. Attachment order differs from alphabetical file order. All four were inspected. No source videos, extracted frames, logos, or copied artwork are distributed in the open-source package; only original analysis and code are included.

| Attachment | Duration / frame rate | Observed composition | Sampled temporal evidence |
|---|---|---|---|
| Lucas — Todas estas landing pages… | 14.667s / 30fps | Montage of varied hero and footer layouts; mostly strong type beside dominant art, with changing palette and density | 0–1.2s architectural footer; ~2.4s blue finance scene; ~3.7s maritime scene; ~4.9s light cooking metaphor; ~6.1s red sleep scene; ~7.3s Relay scene; ~8.6s puppet scene; ~11s travel cockpit; ~12.2s astronaut 404; ~13.4s pricing calculator |
| Damir — Brands should feel alive | 6.067s / 60fps | Dark brand board, repeated rounded-square character, blue light fields, swatch grid, dot typography and device crop | Initial reveal resolves over early samples; eyes change between open and curved forms; light/character treatments vary while the grid remains stable |
| Damir — Rejected design | 7.367s / 60fps | Dark board with swatches, a pastel ghost-like identity, two text/field panels, dock crop, and a small conversational demonstration | ~0.6–1.2s panels reveal; ~1.8–3.1s text develops in the lower-right demonstration; ~3.7–4.9s response states appear; character and background details change while the larger alignment remains stable |
| Elaya — Built this hero section… | 9.344s / 30fps | Red hero; left-aligned serif headline and short copy; two real page CTAs; bottom proof row; a large figure on the right | Across samples the figure/garment alternates between states and dissolves through a dotted field; text and CTA position stay stable |

## What to transfer

**Stable layout, animated internal story.** In both Damir clips, movement occurs inside clearly bounded regions without the overall information architecture continually moving. Use one shared art-direction system and give each region a specific job. The transferable insight is coordinated motion within stable geometry, not the exact bento arrangement.

**Material and identity continuity.** Repeated color relationships, dot patterns, soft light and silhouette treatments make separate panels feel related. Translate this into a new product's own procedural language: a logistics site might use routing pulses; a planning tool aligned intervals; an audio tool waveform geometry. Do not reuse the ghost, device face, same palette or panel positions.

**State changes communicate function.** The “Rejected design” lower-right scene progresses through information states. Implement an original input → processing → output story with passive labels and animated shapes. Remove input/button affordances in this package's illustrations, even if the source scene contains them. The user's latest no-control requirement takes priority over imitation.

**Text anchors the experience.** The Elaya scene changes while headline, copy and actions remain stable. Keep semantic text outside the animated canvas and motion away from real controls. Its figure looks image-like in the samples; this does not prove it was procedural. Translate only the reveal/transition principle using authored geometry.

**Art direction varies by product.** The Lucas montage changes palettes, image roles, density, typography and composition. Do not interpret it as one layout to repeat. Some scenes rely on rich imagery; this package deliberately reinterprets their hierarchy with code art, not a claim that those source scenes were code-only.

## Original implementation directions

| Observed principle | New implementation option | Constraint |
|---|---|---|
| Character microstates within fixed bounds | A product-specific geometric status object changes internal paths | No copied mascot or face design |
| Waves/light within a stable grid | Procedural SVG contours move once into a final organized state | No raster noise textures; stop within five seconds |
| Sequential demo information | DOM labels and SVG connectors appear in causal sequence | No input, button, pointer simulation or replay control |
| Dissolve between visual states | Seeded geometry changes arrangement with a GSAP-driven state value | Original shape; readable static fallback |
| Multiple visual panels share a language | Two or three relevant diagrams share line weight, palette and timing | Do not force every project into a brand-board format |

The sample spacing limits precise conclusions about easing, velocity, exact overlap, and loop boundaries. Use the catalog's proposed timing as original design guidance, not as measured values from these videos.
