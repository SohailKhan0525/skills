# React / Next.js implementation and verification

## Contents
- Lifecycle and rendering
- Motion acceptance
- Browser verification
- Audit limitations

## Lifecycle and rendering

Use GSAP and its React hook with a component ref as scope. Register required plugins deliberately. In Next.js keep browser-dependent animation in a client component; keep data and static content on the server where suitable. Do not move the entire application into a client bundle to animate one section.

Use `gsap.matchMedia()` for desktop/mobile variants if needed and revert it on cleanup. Use `useGSAP` dependencies/revert behavior deliberately when props change. Event callbacks that create animations need appropriate context ownership or explicit cleanup. Repeated route mounts must not multiply timelines, listeners, observers, or ScrollTriggers.

Measure after layout is ready. Refresh ScrollTrigger after relevant asynchronous content or font layout changes; do not call refresh on every scroll frame. Use function-based geometry and refresh invalidation when measurements depend on viewport size. Avoid pinning an element whose ancestor transform changes its containing behavior. Pin stable wrappers and animate inner content. Keep pinned story length bounded; mobile normally uses natural document flow.

Do not mix CSS and JS ownership of the same transform. Do not animate layout properties across hundreds of nodes. Batch simple entrances, use transform/opacity when suitable, and profile masks/filters before relying on them. Mark content visible by default; animations should progressively enhance that state.

Keep requestAnimationFrame loops separate from React render state. Update refs or renderer values per frame instead of calling React setState sixty times per second. Canvas scenes need cleanup, resize handling, visibility handling, context-loss/fallback handling where relevant, and device constraints. Render a stable equivalent explanation if GPU support fails.

## Motion acceptance

| Gate | Passing evidence | Failing shortcut |
|---|---|---|
| GSAP installed and used | Actual scoped timeline/tween runs in the page | Package entry or unused import |
| Section coverage | Every meaningful section has a selector, recipe and visible treatment | Animated hero with static remaining page |
| Diversity | At least four motion families on an eight-section marketing page | Same fade-up copied eight times |
| Scroll storytelling | At least two appropriate scroll-linked sequences on a full marketing page | Merely triggering the same reveal on entry |
| Illustration behavior | Original code art, finite/scroll-driven, no controls | Screenshot, imported model, play button, fake dashboard controls |
| Accessibility | Persistent equivalent content and keyboard focus | Hiding information while art moves |
| Lifecycle | Route away/back and resize leave one active instance | Duplicate triggers after navigation |
| Visual quality | Readable hierarchy, intentional alignment, responsive composition | Animation masking weak layout/content |

These defaults apply to full builds. For a small bug fix do not rewrite unrelated sections, but do not describe a partially upgraded site as satisfying the complete contract.

## Browser verification

Record tool, route, viewport, date, action, expected state, observed state, and evidence location. Use representative widths such as 390, 768 and 1440 CSS pixels, plus actual target devices when specified. A viewport setting is a test condition, not proof of device performance.

1. Load the top of every route. Check hero copy, real CTA, fonts, no hydration/runtime errors and no horizontal overflow.
2. Scroll through the whole page slowly and rapidly. Observe each section's timeline, scrub start/end, reverse scroll, and reading order. Capture time-separated frames or a recording for motion evidence.
3. Stop at intermediate scroll positions. Text must remain readable; controls must remain usable; no essential content may require finishing an animation.
4. Resize after scrolling. Check pin spacing, overflow, wrapped headings and illustration sizing.
5. Inspect the narrow layout. Confirm motion still runs without obstructing native scrolling or inputs; keep the explanation and actions usable.
6. Navigate away and back in the client router. Check cleanup and a single correct animation instance.
7. Use keyboard only. Check focus order, navigation, forms, disclosure controls, Escape behavior and visible indicators.
8. Check no-JavaScript or failed-animation state where practical. Essential copy and links should remain accessible.
9. Inspect all `[data-illustration]` / `[data-demo]` descendants for buttons, anchors, form controls, interactive roles, tab stops and contenteditable nodes. Visually inspect for fake controls as well.
10. Profile the signature sequence on a realistic slow device or throttled approximation. Record the device/tool. Check long tasks, frames, memory growth, layout shifts, and unnecessary offscreen rendering. Do not invent performance numbers.

The following browser-console expression is a **manual review aid** for a running page. It cannot identify visual fake buttons or controls hidden behind custom-component implementations that have not rendered:

```js
[...document.querySelectorAll('[data-illustration], [data-demo]')].map(root => ({
  id: root.id,
  controls: [...root.querySelectorAll('button,a,input,select,textarea,[role="button"],[role="slider"],[role="tab"],[role="link"],[contenteditable="true"],[tabindex]')]
    .filter(el => !el.hasAttribute('tabindex') || el.tabIndex >= 0 || el.matches('button,a,input,select,textarea,[role="button"],[role="slider"],[role="tab"],[role="link"],[contenteditable="true"]'))
    .map(el => el.outerHTML.slice(0,180))
}))
```

Use the browser tool's supported inspection API instead when arbitrary console evaluation is unavailable. Do not bypass browser access restrictions.

## Audit limitations

`audit_project.py` validates the manifest, section counts, source paths, and declared GSAP calls. It uses static text signals and cannot evaluate design, prove motion is visible, or guarantee every interactive element was found. A passing audit is necessary documentation support, not browser acceptance. Browser evidence must describe actual observations. Keep unknowns as unknowns.

Run the project's existing type/build/lint checks. Test meaningful behavior changes and lifecycle risks; do not create superficial tests that only assert source strings exist and call that runtime validation. Never claim that a successful build proves visual quality.
