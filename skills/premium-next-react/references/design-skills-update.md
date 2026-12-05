# Design and motion skill research

Source review, 2026-12-05. These are 24 distinct public agent skills, not endorsements or required dependencies. Multiple skills from one publisher are separate instructions, not duplicate installations. Use the lessons, not their text, visuals, assets, or exact style.

## UI, UX, and art direction

| # | Primary source | Transferable lesson |
| --- | --- | --- |
| 1 | [Design Taste Frontend](https://github.com/Leonxlnx/taste-skill/blob/main/skills/taste-skill/SKILL.md) | Compare genuinely different design directions and require a browser critique. Retain this process, not its reliance on reference photos. |
| 2 | [Anthropic Frontend Design](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md) | Derive the hero and typography from the subject matter. Confirm an unclear brief before design decisions become code. |
| 3 | [Impeccable](https://github.com/pbakaus/impeccable/blob/main/plugin/skills/impeccable/SKILL.md) | Separate shaping, critique, accessibility, and final polish. Store product and visual context so they don't drift. |
| 4 | [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md) | Reason from product type to palette, typography, and interaction requirements before styling components. |
| 5 | [Vercel Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | Audit focus, hit targets, form behavior, and reduced motion independently of aesthetics. Make defects actionable with file and line references. |
| 6 | [UI Design](https://raw.githubusercontent.com/mblode/agent-skills/main/skills/ui-design/SKILL.md) | Write a visual thesis and a short list of motifs to avoid. Keep direction, implementation, and stress testing distinct. |
| 7 | [Product Design](https://raw.githubusercontent.com/mblode/agent-skills/main/skills/product-design/SKILL.md) | Before choosing controls, define action scope, reversibility, and all reachable states, including errors and recovery. |
| 8 | [Typography Audit](https://raw.githubusercontent.com/mblode/agent-skills/main/skills/typography-audit/SKILL.md) | Inspect actual wrapping, line length, font loading, and optical spacing with real content instead of ideal placeholders. |
| 9 | [Figma Generate Design](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generate-design/SKILL.md) | Compose screens from shared tokens and variants rather than hard-coded copies. Transfer the principle to CSS; Figma is not required. |
| 10 | [Figma Generate Library](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generate-library/SKILL.md) | Define theme variables and reusable component states before screens. Distinguish raw values from semantic tokens. |
| 11 | [Figma Implement Design](https://github.com/openai/skills/blob/main/skills/.curated/figma-implement-design/SKILL.md) | Compare the implemented interface against the design in a real render. Reuse the project's components instead of redrawing them. |
| 12 | [Emil Learn Taste](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/learn-taste/SKILL.md) | Preserve the user's design corrections with their reasons in the project brief. Don't promote guesses to permanent rules. |

## Motion and verification

| # | Primary source | Transferable lesson |
| --- | --- | --- |
| 13 | [UI Verification](https://raw.githubusercontent.com/mblode/agent-skills/main/skills/ui-verification/SKILL.md) | Inspect computed bounds, do a keyboard walk, exercise real tasks, and re-run after fixes. A source review isn't a browser pass. |
| 14 | [UI Animation](https://raw.githubusercontent.com/mblode/agent-skills/main/skills/ui-animation/SKILL.md) | Measure timestamps and visible trajectories from recordings. Pixel motion doesn't identify the source library or exact curve. |
| 15 | [Emil Animate](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/animate/SKILL.md) | Establish purpose, easing, duration, interruption, and exit before building a tween. |
| 16 | [Emil Choreograph](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/choreograph/SKILL.md) | Pick a lead, followers, overlap, and stationary anchors instead of applying a blanket stagger. |
| 17 | [Emil Remove Animations](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/remove-animations/SKILL.md) | Keep frequent actions and keyboard paths quick. Make section GSAP explanatory or quiet rather than animating every control. |
| 18 | [Emil Animation Performance](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/animation-performance/SKILL.md) | Profile a real sequence under constrained conditions. A compositor-friendly property alone doesn't prove smoothness. |
| 19 | [Emil Mobile Native](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/mobile-native/SKILL.md) | Test hover sticking, browser chrome, safe areas, and keyboard behavior on physical hardware when available. |
| 20 | [Emil Break UI](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/break-ui/SKILL.md) | Test empty, missing, extreme, translated, and unusually long content using development fixtures. Don't add controls inside illustrations. |
| 21 | [Emil Fix Layout Shift](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/fix-layout-shift/SKILL.md) | Check font swaps and post-interaction shifts with a cold cache and slow connection, then fix the cause. |
| 22 | [Official GSAP React](https://raw.githubusercontent.com/greensock/gsap-skills/main/skills/gsap-react/SKILL.md) | Scope useGSAP to a component ref, register deferred work correctly, and verify cleanup by remounting or navigating away and back. |
| 23 | [Official GSAP ScrollTrigger](https://raw.githubusercontent.com/greensock/gsap-skills/main/skills/gsap-scrolltrigger/SKILL.md) | Specify start/end, reverse scroll behavior, and responsive pin cleanup. Refresh after meaningful layout changes. |
| 24 | [Official GSAP Timeline](https://raw.githubusercontent.com/greensock/gsap-skills/main/skills/gsap-timeline/SKILL.md) | Name timeline beats by purpose. Where actions overlap, make the sequence convey cause and effect. |

## How to apply the findings

- **Brief → plan → design → code → verify.** Ask about missing audience, product, or primary action. Map the visitor's questions to unique sections; give each a factual purpose rather than filling a template.
- **One signature sequence plus supporting motion.** Mandatory GSAP does not mean identical reveals, oversized motion, or blocking the task. Use GSAP to make each substantial section's role visible and provide an equally legible reduced-motion state.
- **Evidence over adjectives.** Pair implementation source with browser observations, and separate visible motion from inferred implementation. Report any browser test that could not run.
- **Original code illustrations.** Borrow motion principles only. A finite, automatic reveal or scroll-controlled causal sequence can demonstrate what a product does without fake buttons, copied assets, or interactive mock chrome.
