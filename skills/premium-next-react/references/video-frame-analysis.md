# Reference motion: four recordings, 1,525 frames

Input: user-supplied archive, reviewed December 5, 2026. No video, source frame, traced geometry, audio, branding, or screenshot is redistributed. The only included evidence is derived numeric frame-to-frame motion and original prose. The recordings do not prove how the source was built, its responsiveness, production interactions, playback triggers, or licensing.

Decoded every frame in display order using FFmpeg. The [frame ledger](frame-ledger/clip3-frames.csv) records zero-based index, nominal timestamp from each verified constant frame rate, and mean absolute RGB difference at 192 × 120 compared with the previous frame, for the whole frame and each half. Frame 0 uses zero as a sentinel. Checked visual contact sheets at 0.5 s across the four clips, plus every fifth frame (approximately 167 ms) and transitions in clip 3. This distinguishes **all-frame numerical analysis** from **visual keyframe review**. Compression, capture, cuts, and pointer movement can contribute to changes; the numbers do not identify causes or reconstruct exact eases.

| Ledger | Recording | Frames · FPS · duration | Observable idea to transfer, not a design to copy |
| --- | --- | --- | --- |
| 1 | Damir Sokolovsky, Brands should feel alive | 364 · 60 · 6.07 s | The board resolves by ~1 s, while repeated eyes and an edge sweep animate on distinct rhythms. Establish a shared alignment first; choose one live focal region rather than moving all tiles. |
| 2 | Damir Sokolovsky, Rejected design | 442 · 60 · 7.37 s | Palette and shapes emerge during the first second; after they settle, lower-right changes move from question to processing to result. Animate causality, not mock input controls, buttons or fake clicks. |
| 3 | Elaya, Relay illustrated hero | 279 · 30 · 9.30 s | The base silhouette and reading column stay fixed; the masks, material accents and diagonal field change independently. Full beat map below. |
| 4 | Lucas, landing-page montage | 440 · 30 · 14.67 s | A footer, layouts for several offers, a 404, and a configuration view assign different space to reading and art. Treat the montage cuts as edits, not verified page transitions. |

## Third recording: Relay, visual beat map

These are visual state brackets from the decoded recording, not original keyframes or trigger times.

| Observed frames | Nominal time | What differs | What holds |
| --- | --- | --- | --- |
| 0–5 | 0.00–0.17 s | Dotted head covering resolves to a bright solid plane. | Title, proof row, figure stance. |
| 5–20 | 0.17–0.67 s | Bright shape holds. | Copy and art alignment. |
| 20–30 | 0.67–1.00 s | Shoulder material shows; bright head plane returns to patterned state. | Base outline. |
| 30–60 | 1.00–2.00 s | Warm moving accent detaches and travels through the lower diagonal; shadow edge follows. | Layout, head position, text contrast. |
| 60–80 | 2.00–2.67 s | Material accumulates around torso before the bright head state returns. | Figure root and background field. |
| 80–105 | 2.67–3.50 s | Bright state holds before localized armor/shoulder changes. | Reading column. |
| 105–150 | 3.50–5.00 s | Patterned head returns; accent opens down the diagonal and then darkens below. | Large silhouette and grid. |
| 150–190 | 5.00–6.33 s | Body material builds in separate regions, ending on a bright head state. | Figure origin and stable left reserve. |
| 190–220 | 6.33–7.33 s | Brief hold; thin diagonal marker and shoulder begin changing. | Text and primary figure. |
| 220–250 | 7.33–8.33 s | Shoulder and torso accents advance; dark material falls away below. | Main pose and framing. |
| 250–278 | 8.33–9.27 s | Local layers recur and bright plane reappears by f275. | Baseline palette field and product copy. |

### Implement the principle, not the reference

The [original field-receiver example](../examples/react-demo/README.md) uses a different subject, geometry and palette. Lock an asymmetrical housing to a product-specific anchor; keep front/rear shapes authored in SVG; use one layer to communicate a moving sweep, a second to indicate signal acquisition, and a complete still as fallback. Choreograph lead → response → rest. A static audience should get the same answer without motion. Make the art passive: no buttons, mock controls, keyboard stops, pointer-triggered scene, autoplay footage, copied palette, copied framing, or reference assets. A real site's CTA can sit next to the illustration, outside its subtree.
