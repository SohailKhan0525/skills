# Motion that explains and responds

Read before implementing animation. Applies to portfolios, editorial sites, shops,
product websites, services, and web apps. Research checked **2026-10-31**.

Contents: [engine](#choose-the-installed-engine) · [motion contract](#write-a-motion-contract) · [accessibility](#accessibility-and-initial-rendering) · [state-change recipe](#recipe-finite-state-change-with-a-visible-first-render) · [performance](#performance-and-scroll) · [sources](#official-sources).

## Choose the installed engine

1. Inspect `package.json`, the lockfile, existing imports, React version, and router.
2. For a new compatible React project, install `motion` with its package manager;
   import from `motion/react`. Motion is the current continuation of Framer Motion.
3. If the project already uses `framer-motion`, keep its conventions or perform an
   intentional migration. Do not install both to satisfy “Motion + Framer Motion.”
4. Check official documentation against the installed version before using an API.
   Do not assume paid examples, new APIs, or third-party wrappers are available.
5. In Next.js, put hooks, state, and event handlers in small `"use client"` islands.
   Declarative elements can use `import * as motion from "motion/react-client"`.
   Keep the surrounding page and content server-rendered where appropriate.

## Write a motion contract

For each effect specify **purpose → trigger → changing property → resting state →
reduced-motion behavior**. Remove effects whose only purpose is looking expensive.

| Purpose | Preferred tool | Constraint |
| --- | --- | --- |
| Confirm a press | CSS or `whileTap` | Immediate; preserve focus and native semantics |
| Show selection moving | `layoutId`, scoped `LayoutGroup` | Selection must also have a static visual state |
| Explain reordering | `layout` or `layout="position"` | Stable keys; check text and child distortion |
| Replace a small view | `AnimatePresence` | Keep the boundary mounted; keep focus sensible |
| Introduce supporting artwork | `whileInView` | Usually once; never hide the whole page |
| Tie a story to position | `useScroll` + `useTransform` | Native scrolling; readable static alternative |
| Show an illustrated process | SVG + Motion | Clear cause and result; finite sequence |

Use a small vocabulary. Suggested starting ranges, not standards: 120–180 ms for
feedback, 180–320 ms for state changes, 350–650 ms for a deliberate reveal. Tune to
distance, context, and brand. One signature sequence is usually enough per page.
Avoid long delays on headings or calls to action, repeated stagger on every grid,
constant floating objects, and generic scroll-triggered movement on every section.

## Accessibility and initial rendering

Use a shared policy inside the relevant client subtree:

```tsx
"use client";

import type { ReactNode } from "react";
import { MotionConfig } from "motion/react";

export function MotionPolicy({ children }: { children: ReactNode }) {
  return (
    <MotionConfig
      reducedMotion="user"
      transition={{ duration: 0.22, ease: [0.22, 1, 0.36, 1] }}
    >
      {children}
    </MotionConfig>
  );
}
```

`reducedMotion="user"` disables transform and layout animations; opacity and color
can still animate. It does **not** stop custom SVG drawing, video, CSS keyframes,
or canvas loops. Handle these explicitly with `useReducedMotion` and targeted
`prefers-reduced-motion` CSS. Prefer a complete still frame or immediate update.
Keep useful state feedback and all controls operable.

Render the headline, navigation, primary media, and CTA visibly in the initial HTML.
Do not wrap essential sections in `initial={{ opacity: 0 }}`. Use `initial={false}`
where the first render should be settled. Optional entrance effects need a visible
no-JavaScript fallback, without hiding content before hydration or causing a flash.
Avoid mount-time random values, viewport reads, and timestamps that mismatch SSR.

## Recipe: finite state change with a visible first render

This small independent client component shows state feedback; adapt its content to
the actual website. `initial={false}` on the presence boundary skips the first
entrance. The button keeps focus while the caption changes.

```tsx
"use client";

import { useState } from "react";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";

export function ImageCaption() {
  const [detail, setDetail] = useState(false);
  const reduce = useReducedMotion() !== false;
  return (
    <div>
      <button
        type="button"
        aria-pressed={detail}
        onClick={() => setDetail((value) => !value)}
      >
        Show material detail
      </button>
      <div aria-live="polite">
        <AnimatePresence initial={false} mode="wait">
          <motion.p
            key={detail ? "detail" : "overview"}
            initial={{ opacity: 0, y: reduce ? 0 : 6 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: reduce ? 0 : -4 }}
            transition={{ duration: reduce ? 0 : 0.18 }}
          >
            {detail ? "Hand-finished oak, with a visible grain." : "The oak collection."}
          </motion.p>
        </AnimatePresence>
      </div>
    </div>
  );
}
```

`mode="wait"` supports one child at a time. For list exits, consider `popLayout`;
custom immediate children must forward their DOM ref. Use stable data keys.
Layout animation inside scroll containers needs `layoutScroll`; fixed containers
may need `layoutRoot`. Scope repeated shared-element IDs with `LayoutGroup`.
Motion does not implement dialog focus management, tab keyboard behavior, or
accessible menus for you; preserve the underlying primitive's behavior.

## Performance and scroll

- Prefer transforms and opacity for repeated movement. Profile real frames; do not
  promise a frame rate from the library name. Large filters and paint-heavy effects
  can be costly even when the animation code is short.
- Use MotionValues for scroll/pointer-driven visuals rather than React `setState`
  every frame. Keep hooks unconditional; select the static value when motion is reduced.
- Keep native wheel, touch, and keyboard scrolling. Avoid mandatory pinned sequences,
  scroll hijacking, and custom cursors. Provide touch/keyboard equivalents to hover.
- Stop decorative sequences offscreen and when the document is hidden. Provide a
  pause/stop control for ongoing nonessential motion; prefer finite sequences.
- Measure bundle cost before optimizing. `LazyMotion` plus `m` from `motion/react-m`
  can limit loaded features: `domAnimation` covers ordinary animation/exits/gestures;
  `domMax` adds layout and drag/pan. Use `strict` to catch full `motion` components
  inside that lazy region. Do not claim savings without checking the output bundle.
- Test rapid repeated input, interruption, back/forward navigation, mobile resizing,
  reduced motion, and slow loading. Inspect settled and in-progress frames.

## Official sources

- [Installation and Next.js](https://motion.dev/docs/react-installation)
- [Framer Motion migration](https://motion.dev/docs/react-upgrade-guide)
- [MotionConfig](https://motion.dev/docs/react-motion-config)
- [Accessibility](https://motion.dev/docs/react-accessibility)
- [AnimatePresence](https://motion.dev/docs/react-animate-presence)
- [Layout](https://motion.dev/docs/react-layout-animations)
- [Scroll](https://motion.dev/docs/react-scroll-animations)
- [Bundle size](https://motion.dev/docs/react-reduce-bundle-size)
- [Animation performance](https://motion.dev/docs/performance)
