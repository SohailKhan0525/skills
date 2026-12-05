# React lifecycle examples

The [runnable React proof](../../examples/react-demo/README.md) has a scoped useGSAP, a client-side matchMedia lifetime, decorative SVG and a Playwright test. For Next.js App Router, copy the animated component into a file with `'use client'`, keep the surrounding route a server component, keep headings/copy in the HTML first paint, and test client route away/back. Do not move everything to a client component merely to run GSAP.

If JS fails in a static Vite SPA, the entire SPA may not render; use SSG or SSR if no-JS content is required. The Vite example is a motion harness, not the deployable Next.js architecture.
