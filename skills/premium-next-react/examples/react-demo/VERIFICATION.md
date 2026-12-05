# Runtime verification

2026-12-05: production Vite build and four Playwright tests passed on headless Chromium 158.0.8127.0. At 390, 768 and 1440 CSS px, actual computed visual attributes changed in all eight sections, the two scrubbed timelines reversed, art had no interactive descendants, and the page had no horizontal overflow or uncaught page error. A fourth Chromium test verified that the hero draws and settles under the alternate browser preference signal and that the keyboard-operated CTA reaches its destination.

This is a Chromium viewport test, not a physical mobile device or a multi-browser certification. The example is React/Vite, not a Next.js test build. The static audit only checks declarations and source indicators; the separate runtime tests are why the example's motion can be called verified. See [test source](tests/motion.spec.js).
