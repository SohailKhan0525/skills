# Original illustrations and optional 3D

Read when a website needs custom visual evidence or spatial interaction. Research
checked **2026-10-31**. Use the project's existing animation package consistently.

Contents: [asset direction](#art-direction-before-assets) · [SVG recipe](#recipe-complete-svg-with-user-initiated-replay) · [3D decision](#decide-whether-3d-earns-its-cost) · [sources](#official-sources).

## Art direction before assets

Define the subject, meaning, palette, geometry, texture, and placement before making
an asset. Show a real material, object, process, place, or transformation associated
with the website. Avoid unrelated glowing orbs, generic dashboards, and copied hero
art. Use original or appropriately licensed assets; retain provenance and required
credits. Never invent customer screenshots, endorsements, or product capabilities.

Choose the lightest medium that communicates the idea: photography for material and
place; HTML/SVG for precise diagrams and interactive composition; generated or drawn
illustration for an original visual world; video for recorded action; 3D for spatial
understanding. A premium result does not require WebGL.

Keep meaningful information in text as well as imagery. Decorative SVGs use
`aria-hidden="true"`; meaningful SVGs need an accessible name and nearby explanation.
Raster images need appropriate alt text and dimensions. Preserve aspect ratio and
reserve space before assets load. Match crop and composition at mobile sizes.

## Recipe: complete SVG with user-initiated replay

This structural example draws the connection between two stages. Replace its forms
and labels with an original composition for the project. The initial and reduced-
motion states remain complete; drawing occurs only after a replay request.

```tsx
"use client";

import { useId, useState } from "react";
import { motion, useReducedMotion } from "motion/react";

export function ProcessIllustration() {
  const titleId = useId();
  const [replay, setReplay] = useState(0);
  const reduce = useReducedMotion() !== false;
  const draw = replay > 0 && !reduce;
  return (
    <figure>
      <svg viewBox="0 0 320 112" role="img" aria-labelledby={titleId}>
        <title id={titleId}>A draft develops into a finished form</title>
        <rect x="20" y="24" width="56" height="56" rx="4"
          fill="none" stroke="currentColor" strokeDasharray="4 4" />
        <motion.path
          key={replay}
          d="M88 52 H232"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          initial={{ pathLength: draw ? 0 : 1 }}
          animate={{ pathLength: 1 }}
          transition={{ duration: reduce ? 0 : 0.65, ease: "easeOut" }}
        />
        <rect x="244" y="24" width="56" height="56" rx="12"
          fill="currentColor" />
      </svg>
      <figcaption>From rough structure to a resolved form.</figcaption>
      <button type="button" onClick={() => setReplay((value) => value + 1)}>
        Replay drawing
      </button>
    </figure>
  );
}
```

Do not animate every illustration layer. Use one clear action, a short response,
then rest. If a loop is essential to the concept, add pause controls and stop it
offscreen. SVG drawing and attribute animation need explicit reduced-motion handling;
the global Motion transform policy alone does not cover them.

## Decide whether 3D earns its cost

Use Three.js/R3F when rotation, lighting, volume, or depth helps someone understand
the subject. Define the static fallback and loading budget before installing it.

1. Keep a real poster/illustration, dimensions, copy, and CTA outside the canvas.
   The page must convey its message before WebGL loads and when it fails.
2. Load the scene in a small client island. In Next.js, place `next/dynamic` with
   `ssr: false` inside a Client Component, never a Server Component. In other React
   apps, use `React.lazy` and a stable `Suspense` fallback where appropriate.
3. Gate actual loading/rendering on visibility or explicit interaction. CSS hiding
   alone does not stop a canvas. Reduced-motion mode should receive a still view.
4. Use `<Canvas fallback={...}>` for missing GL support and an error boundary for
   initialization/render failures. Handle context loss with a usable fallback.
5. For scenes that can rest, use `frameloop="demand"`. Imperative changes require
   `invalidate()`; continuous motion still requires continued frames. Suspend work
   while offscreen/hidden without repeatedly rebuilding expensive scene resources.
6. Start with a conservative DPR cap, simple lighting, and modest textures. Reuse
   geometries/materials and instance repeated objects. Avoid unnecessary postprocessing.
7. Use delta-based `useFrame` updates through refs; avoid React state updates per
   frame. Clean up custom listeners and resources according to ownership.
8. Test touch, reduced motion, unavailable WebGL, slow loading, and a modest mobile
   device. Remove 3D when its measured cost outweighs its communication value.

## Official sources

- [Motion SVG](https://motion.dev/docs/react-svg-animation)
- [Motion accessibility](https://motion.dev/docs/react-accessibility)
- [Next.js lazy loading](https://nextjs.org/docs/app/guides/lazy-loading)
- [R3F Canvas and fallback](https://r3f.docs.pmnd.rs/api/canvas)
- [R3F performance scaling](https://r3f.docs.pmnd.rs/advanced/scaling-performance)
- [R3F performance pitfalls](https://r3f.docs.pmnd.rs/advanced/pitfalls)
