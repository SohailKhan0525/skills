# Premium Next.js & React

A reusable skill for building websites with a point of view: portfolios, creative studios, brands, publications, services, and product launches.

It guides an AI coding agent from the subject and content to an original visual direction, responsive implementation, purposeful motion, and a finished visitor journey. It is a website design and development skill, not a SaaS starter kit.

## Install

From your project:

```bash
npx skills add SohailKhan0525/skills --skill premium-next-react
```

Choose your supported coding agent in the installer. See the [Skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for agent selection and installation options. For manual installation, copy the complete `skills/premium-next-react` folder into your agent's documented skills directory; keep its reference and asset folders together.

## Use

```text
Use $premium-next-react to build a Next.js portfolio for a ceramic artist.
Create an original editorial direction, a memorable animated illustration,
selected work, and a working enquiry path. Make mobile feel intentional.
```

```text
Use $premium-next-react to redesign my React studio website.
Preserve the router and content. Replace the generic layout with a distinct
identity, improve the project gallery, and add purposeful Motion animations.
```

```text
Use $premium-next-react to create a premium website for a neighborhood
restaurant. Prioritize the menu, atmosphere, hours, location, and reservations.
Use the supplied photography and brand; do not invent reviews or awards.
```

Explicit skill-invocation syntax varies by agent. You can also ask the agent to use the installed `premium-next-react` skill by name.

## What it includes

| Resource | Purpose |
| --- | --- |
| [SKILL.md](skills/premium-next-react/SKILL.md) | The complete build/refine workflow and resource routing |
| [Art direction](skills/premium-next-react/references/art-direction.md) | Content-led composition, typography, imagery, mobile, and originality checks |
| [Design system and states](skills/premium-next-react/references/design-system-and-states.md) | Page intent, project-specific tokens, optical detail, component states, and finished routes |
| [Framework tracks](skills/premium-next-react/references/frameworks.md) | Separate Next.js and React/Vite implementation guidance |
| [Motion](skills/premium-next-react/references/motion.md) | Motion/Framer Motion APIs, recipes, accessibility, and performance |
| [Illustration and 3D](skills/premium-next-react/references/illustration-and-3d.md) | Original animated SVG and optional Three.js/React Three Fiber |
| [Quality gates](skills/premium-next-react/references/quality-gates.md) | Visual, responsive, interaction, accessibility, and performance review |
| [Design brief](skills/premium-next-react/assets/design-brief.md) | A reusable concept, page, and motion planning template |
| [Research notes](skills/premium-next-react/references/research-notes.md) | Dated first-party references and what transfers from them |

The skill asks the agent to make the static composition convincing before adding animation, choose sections from visitor needs and arrival context, turn the concept into reusable tokens, use real destinations and honest form states, and inspect the rendered result. It avoids a fixed palette, repeated card-grid formula, fabricated social proof, and mandatory 3D.

Modern Motion continues Framer Motion. The skill uses `motion` for new implementations and respects an existing `framer-motion` setup; it does not install both to satisfy two names.

## Research and scope

Researched on **31 October 2026** using official pages and documentation: Linear, Raycast, Pentagram, Instrument, Stripe, Supastarter, Next.js, React, Vite, Motion, React Three Fiber, W3C, and web.dev. Source links and evidence limits are included in the references. Supastarter informs reusable code organization only; its commercial code and skills are not included.

The same-day update also studied [Elaya Design's AI Design Skills](https://github.com/elayadesign/ai-design-skills) at a pinned commit. Our research notes explain the useful principles, the fixed visual rules we chose not to adopt, and the source's license boundaries. The new guidance is independently written for broad website work.

These are original instructions and small implementation examples, not copies of reference websites or a bundled website theme. The skill aims for careful, ambitious work; it cannot guarantee design awards, revenue, or a particular performance score. Image, font, and service licenses remain the responsibility of each website project.

## Validate repository structure

```bash
python3 scripts/check_skills.py
```

This checks this repository's metadata format, bundled links, resource paths, and unfinished template markers. It does not render a website or certify design quality. The skill itself tells the implementing agent which browser and project checks to run.

Released under the [MIT License](LICENSE).
