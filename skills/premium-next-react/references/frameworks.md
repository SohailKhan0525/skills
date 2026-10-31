# Next.js and React website implementation

Use this reference for portfolios, studios, editorial sites, brands, services, and other public websites. Add infrastructure only when the requested experience needs it.

Contents: inspect first · Next.js track · React/Vite track · content and forms · incremental delivery · official sources.

## Inspect before choosing a track

1. Read repository instructions, `package.json`, the lockfile, router files, styling configuration, and deployment configuration.
2. Record installed React, Next.js/Vite, TypeScript, CSS tooling, and Motion versions. Use that package manager and its existing scripts.
3. Identify App Router, Pages Router, client-side routing, or a framework using Vite. Preserve the router and build system unless migration is explicitly in scope.
4. Inspect existing components, tokens, content sources, assets, and tests before adding equivalents. Reuse behavior and improve presentation.
5. Decide whether the site requires generated HTML per URL, request-time data, or a simple client application. Confirm the host supports the selected mode.

For a new content-led site with several indexable pages, prefer Next.js with pre-rendered public content. For an existing React/Vite site, retain its stack and improve the requested pages incrementally. Do not rebuild a working site merely to standardize on a preferred framework.

## Next.js track

### Rendering and boundaries

- In App Router, keep pages and layouts as Server Components where practical. Isolate interactive menus, filters, galleries, and Motion hooks in small client components.
- A client component can still be pre-rendered. Access browser APIs in effects or event handlers; avoid time, randomness, or viewport checks that make server and first client render disagree.
- Keep headline, body copy, navigation links, and essential imagery available before animation initializes. A page must not depend on a loading animation to reveal its purpose.
- Pass serializable data to interactive components. Keep content fetching and private credentials out of client bundles.
- Use the existing caching and content refresh model. Check version-specific documentation before adding cache directives or assuming fetch defaults.
- In a Pages Router project, retain its page/data conventions and `next/head`; do not insert App Router APIs into it.

### Public routes and search previews

- Give every meaningful page a stable URL, descriptive title, useful description, and one clear main heading. Preserve existing URLs or provide deliberate redirects when changing them.
- In App Router, use `metadata` for static values or `generateMetadata` for content-derived values. These exports belong in Server Components.
- Supply an actual favicon, share image, canonical URL, and site URL when known. Do not ship a guessed domain or generic framework title.
- Include intended public routes in the sitemap and appropriate robots configuration. Confirm previews do not become accidental public canonical pages.
- Render editorial/project content into HTML. Verify a direct request to a case-study or article URL, not only navigation from the homepage.
- Add structured data only for facts present on the page and genuinely applicable to the business or content.

### Images and fonts

- Use `next/image` where the deployment supports it. Provide intrinsic dimensions or a sized, positioned parent with `fill`; use `sizes` that matches the real layout.
- Give informative images useful alt text and decorative images empty alt text. A caption and alt text have different jobs; avoid repeating both verbatim.
- Configure only required remote image patterns. Prefer reliable local or owned asset URLs over fragile hotlinks.
- Make the actual above-the-fold LCP image discoverable and avoid lazy-loading it. Check the installed version's `preload`, `loading`, and `fetchPriority` behavior before choosing one; do not prioritize every image.
- Use `next/font/local` for supplied licensed fonts or the established font pipeline. Limit weights and subsets. If font downloads are unavailable during builds, use available local files or a deliberate fallback.
- Reserve image, video, and font space so the composition does not shift as assets load.

### Static hosting constraint

If `output: "export"` is required, verify all routes can be generated at build time. Runtime Server Actions and request-dependent server handlers cannot run on a static host. The default Next.js image optimizer also needs an alternative, such as a compatible image loader or pre-optimized assets. Keep contact delivery in an explicitly configured external endpoint when no server runtime exists.

## React / Vite track

### Structure and routing

- Keep the installed router. Use its links for internal navigation and anchors for external URLs, downloads, mail links, or section navigation.
- A one-page portfolio may need only meaningful anchors. Do not add a routing library for decorative section changes.
- Separate content records, shared site chrome, page compositions, and interactive components. Extract reusable behavior without turning every layout into a universal component with dozens of flags.
- Use CSS for layout and simple states. Keep animation state local; do not introduce global state or a query library for static content.
- Model forms and async interactions with explicit states; avoid contradictory `isLoading`, `isDone`, and `isError` combinations.

### Rendering and metadata

- Vite is a build tool; a basic client-rendered build does not automatically create content-rich HTML for every route.
- Preserve an existing SSR or prerender pipeline. If search previews or editorial discovery require route-specific HTML, choose a supported rendering approach before promising those results.
- Set the base document title, description, favicon, language, and social metadata. Use the project's compatible per-route metadata approach where needed.
- Updating `document.title` after navigation does not by itself provide route-specific initial HTML or social previews. Inspect the built output and direct URL responses.
- Verify host fallback rules for client routes and a deliberate unknown-route experience. Test refresh and direct entry at nested URLs.

### Assets and hosting

- Import assets from source when bundling and hashed URLs are useful. Use `public` for files that need stable names, such as `robots.txt`; reference them according to the configured base path.
- Vite asset imports do not automatically create responsive image variants. Provide optimized dimensions and `srcSet`/`sizes` or use the existing image service.
- Use licensed local WOFF2 fonts when available, restrained subsets/weights, and a considered fallback. Load only what the page needs.
- Build with the existing production script and inspect its output. Check `base` for subdirectory hosting and test asset URLs there.
- `vite preview` is a local production-build check, not a production server.
- Treat `VITE_*` values as public bundle content. Keep mail-provider secrets and other privileged credentials behind a server endpoint.

## Content and contact forms

Keep content editable through the existing CMS, MDX, JSON, or typed records. A small studio site does not need a new CMS. Model real project titles, credits, dates, captions, and image crops; avoid anonymous arrays of interchangeable feature cards. Do not inject untrusted HTML or execute untrusted MDX.

For contact, enquiry, booking, and newsletter actions:

1. Implement the actual destination: a verified booking URL, explicit mail link, existing endpoint, or configured form service.
2. Use native form semantics, persistent labels, appropriate input types, autocomplete, and keyboard-operable controls.
3. Validate on the receiving server as well as in the browser. Keep service credentials server-side; use the endpoint's appropriate abuse protection and size limits.
4. Show pending, field-error, service-error, and successful-submission states. Preserve entered text after failure and allow retry.
5. Confirm success only after the endpoint accepts the request. If the endpoint is unavailable, say so and provide an honest alternative; never simulate delivery with a timeout.
6. Avoid collecting fields that serve no purpose. Keep analytics and embedded services consistent with the site's actual privacy choices.

For Next.js with a server runtime, an existing Server Action or Route Handler can own submission. For a static export or React SPA, call the configured endpoint. Match the project's installed React version before adopting form APIs such as `useActionState`.

## Deliver incrementally

1. Establish one complete route with real content, responsive layout, and working navigation.
2. Implement the site's main action and its failure path before adding elaborate effects.
3. Extend the visual system across secondary routes; retain their distinct content hierarchy.
4. Add motion and optional 3D as progressive enhancements. Lazy-load heavy, nonessential experiences; keep a useful static fallback.
5. Run existing type, lint, and build checks. Test the changed user journey, direct nested URLs, keyboard use, small screens, reduced motion, and production asset loading.
6. Inspect the rendered page and browser console. Check slow-load behavior and prevent layout shifts. Measure before adding optimization complexity.
7. Report precisely what works, what was verified, and any service or content dependency still missing. Do not label a screenshot-only implementation as a finished website.

## Official sources

Checked 2026-10-31. These links explain APIs; workflow and design choices above are synthesis. Recheck the relevant version when implementing.

- [Next.js server and client components](https://nextjs.org/docs/app/getting-started/server-and-client-components)
- [Next.js metadata and share images](https://nextjs.org/docs/app/getting-started/metadata-and-og-images)
- [Next.js Pages Router Head](https://nextjs.org/docs/pages/api-reference/components/head)
- [Next.js Image reference](https://nextjs.org/docs/app/api-reference/components/image)
- [Next.js font optimization](https://nextjs.org/docs/app/getting-started/fonts)
- [Next.js static exports and limitations](https://nextjs.org/docs/app/guides/static-exports)
- [Next.js forms](https://nextjs.org/docs/app/guides/forms)
- [React: building from scratch and framework tradeoffs](https://react.dev/learn/build-a-react-app-from-scratch)
- [React: choosing state structure](https://react.dev/learn/choosing-the-state-structure)
- [Vite asset handling](https://vite.dev/guide/assets)
- [Vite environment variables](https://vite.dev/guide/env-and-mode)
- [Vite static deployment](https://vite.dev/guide/static-deploy)
