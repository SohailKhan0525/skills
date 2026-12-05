# React and Next.js tracks

## Next.js

Keep the existing router. In App Router, place the smallest possible animated subtree behind a `'use client'` boundary. Keep copy, headings, route data and static illustration geometry server-rendered. The client enhancement must not be the only way the visitor sees a meaningful state. Use normal links and browser navigation; avoid a global transition that eats click, back or focus. In Pages Router, preserve data-loading strategy and initialize animation only after mount. Use the correct Next.js version and avoid changing deployment architecture just to animate a page.

Keep the viewport, title, metadata and genuine canonical URL correct. Use code-authored SVG marks only where useful; never pull a raster file into the visible layout. Prevent layout shifts by reserving the final size for art before creating its timeline. Reserve space for fallback fonts, and await relevant font geometry at intentional ScrollTrigger refresh points. Lazy-load optional heavy renderer islands, not core copy.

## React

Preserve the existing router and render/build tooling. For Vite, build the production app and use the existing static host rules for deep links. For meaningful content without JS, choose a prerendered or server-rendering track; a plain SPA cannot promise no-JS output. Do not add Next.js just because the skill supports it. Scope selectors with refs and `useGSAP`; kill external observers and dispose graphics resources on cleanup. Test React Strict Mode, resize, reverse scrolling, and route away/back to catch doubled triggers.

## Shared

Read [implementation and QA](implementation-and-qa.md) and use the [runnable React proof](../examples/react-demo/README.md) for sample timeline and reduced-motion behavior. Keep a raster-free network audit separate from static inspection. Real navigation, controls, forms, error and loading states belong outside passive illustrations.

Sources: [Next.js server/client components](https://nextjs.org/docs/app/getting-started/server-and-client-components), [Next.js static exports](https://nextjs.org/docs/app/guides/static-exports), [GSAP for React](https://gsap.com/resources/React/), [Vite static deployment](https://vite.dev/guide/static-deploy).
