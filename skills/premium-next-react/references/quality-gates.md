# Quality gates for a finished website

Use the checks relevant to the actual site. Treat these as acceptance criteria, not a claim that automated tools can judge taste. Do not add a test framework to a tiny styling change solely to satisfy this list.

## 1. Authorship and content

- State a design idea specific to this subject. Identify the composition and detail that make it visible.
- Inspect the hero, a middle section, and the closing action together. Check a coherent type system, deliberate whitespace, aligned edges, consistent image treatment, and varied section silhouettes.
- Replace generic headings with useful information. Remove sections without a visitor question to answer.
- Trace factual claims to supplied content or a verifiable source. Label sample content. Remove fabricated proof and unlicensed reference assets.
- Check the logo-swap test: changing only the name should not turn the site into another brand's finished site.
- Keep the design convincing with motion disabled. Do not score it by the number of effects or libraries.
- Confirm the page's emphasis fits its arrival context and role. A campaign, homepage, archive, and article should not all inherit the same structure or action hierarchy.
- Check shared type, spacing, color, and shape roles across varied real content. Fix accidental inconsistencies and optical misalignment without flattening purposeful differences.

## 2. Responsive composition

Inspect representative narrow mobile (about 360px), larger mobile, tablet, desktop, and a wide desktop where relevant. Choose exact breakpoints from content behavior, not this list.

- No accidental horizontal page scrolling; inspect menus, long URLs, oversized type, SVGs, and translated strings.
- Preserve reading order, sensible crops, readable labels, and useful margins. Ensure sticky elements do not cover anchors, focused controls, or the main action.
- Verify 200% text zoom and reflow at a narrow effective viewport. Avoid fixed-height text containers that clip content.
- Test touch behavior and pointer-independent alternatives. Avoid hover-only content or essential drag-only controls.
- Reserve media dimensions to prevent layout shifts. Keep dense horizontal galleries optional, labelled, and operable without trapping page navigation.

## 3. Interaction and accessibility

- Follow every navigation and CTA destination. Test the actual submission or clearly label the unavailable integration. A toast alone is not evidence of delivery.
- Walk the page with Tab/Shift+Tab/Enter/Space/Escape. Focus must be visible, ordered, and restored after a modal closes. Test a skip link where navigation warrants it.
- Use a logical heading hierarchy, page title, landmark structure, accessible names, labels, appropriate alt text, and meaningful link text.
- Check text contrast (normally 4.5:1; large text 3:1) and relevant non-text contrast (3:1). Treat WCAG 2.2 AA target-size criteria as a floor; aim for comfortable touch targets around 44 CSS px where layout permits. Check the actual criterion and exceptions before claiming conformance.
- Use established accessible components for modal/menu/accordion complexity. Validate behavior, not just ARIA attributes.
- Honour reduced motion for transforms, layout motion, parallax, SVG animation, video, and WebGL. Ensure auto-running movement meets pause/stop/hide requirements; avoid flashing effects.
- Test form validation, a pending request, failure, and success. Announce significant status changes without repeatedly interrupting the screen reader.
- Review the component state inventory. Test only relevant states, but do not omit current/selected, unavailable-service, or recovery behavior when those can occur. Preserve entered values after failed submissions.

## 4. Performance and resilience

Measure a production build when possible. Record environment, viewport, tool, throttling, and page rather than reporting an unexplained score.

| Check | Evidence to seek | First response to failure |
| --- | --- | --- |
| LCP | Important heading/hero renders promptly; field target ≤2.5s | Stop delaying hero; resize assets; remove blocking work |
| INP | Real actions remain responsive; field target ≤200ms | Reduce main-thread work and event/render churn |
| CLS | Stable content positions; field target ≤0.1 | Reserve media/font space; fix late insertion |
| JavaScript | Compare route payload before/after effects | Isolate Motion islands; defer optional canvas/video |
| Motion | Scroll/tap remain responsive on a weaker device | Reduce layers, blur, particles, loops, and canvas resolution |
| Failure | Main content/action survives optional-effect failure | Retain static poster/HTML and a real destination |

Core Web Vitals thresholds apply to the 75th percentile of field visits. A lab run is diagnostic and cannot prove a field pass. Avoid promising performance numbers without measurements. Use project-specific byte budgets; no fixed bundle size is universally “premium.”

Test slow loading and unavailable optional assets. Check console/hydration errors. Test a WebGL-unavailable state if 3D exists. Test initial HTML/JS-disabled behavior where the chosen rendering architecture supports it. For a client-rendered React SPA, record its dependency on JavaScript instead of claiming no-JS parity.

## 5. Routes and final details

- Open included routes directly and refresh them. Check nested URLs, anchors, selected navigation, back/forward, and a useful unknown-route recovery path.
- Inspect page title, description, favicon, and share assets; confirm canonical/indexing decisions against the actual deployment. Do not invent the production domain.
- Follow footer/contact destinations. Include only applicable, supplied or verified policy/consent material; do not create empty legal links for appearance.
- Confirm each detail view, viewer, and isolated page offers a useful way to return or continue.

## 6. Delivery evidence

Keep a short record:

```text
Implemented: routes, sections, primary action, interactions
Visual review: viewport(s), observations, corrections
Behavior review: keyboard, touch, reduced motion, request states
Checks run: exact commands/tools and results
Performance: measured evidence, or explicitly not measured
External dependencies: configured service or precise missing integration
Remaining limitations: only actual unresolved items
```

Stop and fix blockers: broken primary action, hidden essential content, inaccessible control, unreadable text, severe overflow, fabricated proof, leaked secret, or a build failure caused by the change. Do not conceal these behind a subjective design score.

## Primary references

Checked 2026-10-31; consult current guidance when implementing.

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [WAI ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)
- [Core Web Vitals](https://web.dev/articles/vitals)
- [Motion accessibility](https://motion.dev/docs/react-accessibility)
