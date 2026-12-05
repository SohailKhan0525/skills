# Library study — 22 rendering and animation tools

Primary pages opened and reviewed on 2026-12-05. This is an API/documentation comparison, not a hands-on benchmark or a claim that all 22 are equally popular. The catalogue deliberately separates true 3D alternatives from 2D renderers, React wrappers and physics/animation companions. Recommendations below are original engineering judgments derived from the documented scope; verify current versions and their licenses before adding a dependency.

## Contents

- [Selection ladder](#selection-ladder)
- [Comparison](#comparison)
- [Detailed study](#detailed-study)
- [Common integration contract](#common-integration-contract)

## Selection ladder

1. Start with semantic React DOM, CSS and original inline SVG plus GSAP. Most product explanations do not need WebGL.
2. Choose Zdog for intentionally flat pseudo-3D; Two.js or Paper.js for vector geometry; PixiJS/Konva for dense 2D scenes.
3. Choose Three.js with optional Fiber/Drei when genuine spatial explanation earns the GPU cost. OGL suits a narrowly scoped procedural shader.
4. Choose Babylon.js or PlayCanvas for a scene that benefits from engine systems. Choose deck.gl/Cesium only for meaningful data/geospatial requirements.
5. Add physics only when collisions or material behavior clarify the product. Prefer authored finite poses for deterministic scroll stories.
6. GSAP remains mandatory for section motion. Motion/Anime are studied for compatibility, not permission to silently replace it. Never install all catalogue entries.

## Comparison

| ID | Library | Role | Best fit in a code-only website |
|---|---|---|---|
| L01 | [Three.js](https://threejs.org/manual/pages/fundamentals.html) | General 3D renderer | Procedural product anatomy, custom meshes, original lit geometric illustrations. |
| L02 | [Babylon.js](https://doc.babylonjs.com/) | Full 3D engine; alternative | A procedural environment or product simulation that benefits from an integrated engine. |
| L03 | [PlayCanvas](https://developer.playcanvas.com/user-manual/engine/) | Full 3D engine; alternative | Procedural spatial scenes with entities, lights and authored state transitions. |
| L04 | [OGL](https://github.com/oframe/ogl) | Minimal WebGL renderer; alternative | A single procedural shader, restrained field distortion or compact custom geometry. |
| L05 | [regl](https://github.com/regl-project/regl) | Functional low-level WebGL abstraction | Data-shaped procedural marks and repeated GPU geometry with explicit drawing control. |
| L06 | [TWGL.js](https://twgljs.org/) | Low-level WebGL helper | An original shader or custom geometry where raw WebGL boilerplate is the main obstacle. |
| L07 | [luma.gl](https://luma.gl/docs) | GPU rendering and compute toolkit | Large procedural fields or a data-driven branded visualization with custom GPU logic. |
| L08 | [deck.gl](https://deck.gl/docs) | GPU data visualization framework | Code-generated arcs, spatial distributions or large point/line datasets with a truthful data story. |
| L09 | [CesiumJS](https://cesium.com/learn/cesiumjs-learn/cesiumjs-quickstart/) | Geospatial 3D engine; specialist alternative | Only choose for a genuine globe/geospatial requirement; use code-built geometry and disable imagery for this constraint. |
| L10 | [A-Frame](https://aframe.io/docs/1.8.0/introduction/) | WebXR framework built on Three.js | A procedural XR or spatial experience only when the product actually needs it. |
| L11 | [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/introduction) | React renderer for Three.js; companion | Reusable React components for procedural scenes and product-specific geometric narratives. |
| L12 | [Drei](https://drei.docs.pmnd.rs/getting-started/introduction) | React Three Fiber helper collection; companion | Original lines, rounded geometry, text and staging helpers where they reduce implementation work. |
| L13 | [PixiJS](https://pixijs.com/8.x/guides/getting-started/intro) | 2D GPU renderer; dimensional alternative | Many moving code-built 2D shapes, compact signal fields or a rich flat storyboard. |
| L14 | [Two.js](https://two.js.org/) | 2D vector scene graph; renderer-agnostic | Original flat vector illustration with grouped transforms and a modest number of shapes. |
| L15 | [Paper.js](https://paperjs.org/features/) | 2D vector geometry framework | Procedural curves, geometric construction and original path-based illustrations. |
| L16 | [p5.js](https://p5js.org/reference/) | Creative coding library for 2D/3D | Seeded generative systems, scientific sketches or a carefully art-directed procedural motif. |
| L17 | [Konva / react-konva](https://konvajs.org/docs/react/) | 2D canvas scene graph and React binding | A code-built diagram with many objects or a real canvas editing feature outside passive demos. |
| L18 | [Zdog](https://zzz.dog/) | Pseudo-3D vector engine | Small original isometric objects and tactile flat illustrations without complex lighting. |
| L19 | [Rapier](https://rapier.rs/docs/user_guides/javascript/getting_started_js/) | 2D/3D physics engine; companion, not renderer | A finite physical assembly or settling scene when collisions carry actual explanatory value. |
| L20 | [Matter.js](https://brm.io/matter-js/) | 2D physics engine; companion, not renderer | A bounded 2D sorting/settling illustration in which motion communicates material or spatial behavior. |
| L21 | [Motion for React](https://motion.dev/docs/react) | React UI animation library; optional companion | Use only for existing app components that already depend on it, with clear ownership boundaries. |
| L22 | [Anime.js](https://animejs.com/documentation/) | General animation engine; studied alternative | An alternative to know for migrations or an existing codebase; not the default engine in this skill. |

## Detailed study

### L01 — Three.js

**Evidence:** The fundamentals describe scene graphs, camera/renderer roles, shared geometry/materials and primitive geometry. [Primary source](https://threejs.org/manual/pages/fundamentals.html).

**Code-only application:** Procedural product anatomy, custom meshes, original lit geometric illustrations.

**React / Next.js approach:** Own the canvas in a client component; initialize in an effect or use R3F; keep semantic content server rendered. Dispose resources on unmount.

**GSAP connection:** Animate object transforms or uniforms from one GSAP timeline; request a frame on update.

**Performance tradeoff:** Reuse geometry/materials, limit lights and shadows, stop rendering when static; cap pixel ratio after profiling.

**Avoid when:** Avoid for a diagram that inline SVG can express more clearly and cheaply.

### L02 — Babylon.js

**Evidence:** The documentation presents a web rendering engine with feature, workflow, API and scene-learning tracks. [Primary source](https://doc.babylonjs.com/).

**Code-only application:** A procedural environment or product simulation that benefits from an integrated engine.

**React / Next.js approach:** Initialize engine/scene against a client canvas; keep DOM UI separate and tear down scene/engine with the component.

**GSAP connection:** Tween camera/mesh or application-owned numeric state; let the engine draw the resulting scene.

**Performance tradeoff:** Import only needed modules and audit engine features; a feature-rich engine is not automatically economical for one hero.

**Avoid when:** Avoid adding a full engine merely to render a spinning decorative object.

### L03 — PlayCanvas

**Evidence:** The engine page documents WebGPU/WebGL 2 rendering, standalone initialization, entity/component systems and a React integration. [Primary source](https://developer.playcanvas.com/user-manual/engine/).

**Code-only application:** Procedural spatial scenes with entities, lights and authored state transitions.

**React / Next.js approach:** Use the documented React layer or an effect-owned standalone canvas; renderer initialization remains client-side.

**GSAP connection:** GSAP owns story state and transforms; PlayCanvas owns rendering; do not run two writers on one transform.

**Performance tradeoff:** Select component systems, cap pixel ratio and inspect shadows and scene cost.

**Avoid when:** Avoid cloud-editor or asset-dependent workflows for this code-only package unless all geometry is generated in code.

### L04 — OGL

**Evidence:** The README shows Renderer, Geometry, Program and Mesh; a full-screen shader can omit camera/scene abstractions. [Primary source](https://github.com/oframe/ogl).

**Code-only application:** A single procedural shader, restrained field distortion or compact custom geometry.

**React / Next.js approach:** Use a client canvas ref; set up programs/buffers in an effect and remove the animation loop/resources on cleanup.

**GSAP connection:** Tween uniform objects and render on demand; keep shader time paused offscreen.

**Performance tradeoff:** Small abstraction surface transfers more shader and resource responsibility to the author.

**Avoid when:** Avoid when the team needs mature scene tooling, loaders and high-level materials.

### L05 — regl

**Evidence:** The README separates GPU resources from draw commands and permits static/dynamic values in command definitions. [Primary source](https://github.com/regl-project/regl).

**Code-only application:** Data-shaped procedural marks and repeated GPU geometry with explicit drawing control.

**React / Next.js approach:** Create a regl context after mount; keep React responsible for ownership, not every draw call.

**GSAP connection:** GSAP changes a small application state object consumed by dynamic uniforms.

**Performance tradeoff:** Reuse commands/buffers; avoid rebuilding draw commands every render; inspect context and resource cleanup.

**Avoid when:** Avoid for simple DOM animation or when low-level shader expertise is unavailable.

### L06 — TWGL.js

**Evidence:** The primary page documents helpers for programs, buffers, uniforms, textures and framebuffers rather than a complete scene engine. [Primary source](https://twgljs.org/).

**Code-only application:** An original shader or custom geometry where raw WebGL boilerplate is the main obstacle.

**React / Next.js approach:** Effect-owned client canvas; author camera math/render lifecycle explicitly; no window access during server render.

**GSAP connection:** Tween uniform values and draw once per changed state; keep the scheduling owner explicit.

**Performance tradeoff:** Low abstraction does not eliminate GPU cost; batch buffers and avoid unnecessary framebuffer passes.

**Avoid when:** Avoid if a scene graph and material system are needed; use a higher-level renderer.

### L07 — luma.gl

**Evidence:** The introduction documents a TypeScript API with WebGPU/WebGL2 backends, shader composition and GPU data processing. [Primary source](https://luma.gl/docs).

**Code-only application:** Large procedural fields or a data-driven branded visualization with custom GPU logic.

**React / Next.js approach:** Create a client-side device and renderer; isolate browser capabilities from server content and supply fallback UI.

**GSAP connection:** GSAP drives bounded uniforms or camera state; the luma renderer processes them.

**Performance tradeoff:** Useful for GPU-scale work, but pipelines and buffer lifecycle increase implementation complexity.

**Avoid when:** Avoid for decorative effects that do not need GPU data processing.

### L08 — deck.gl

**Evidence:** The introduction maps data into composable visual layers and documents views, picking and React support. [Primary source](https://deck.gl/docs).

**Code-only application:** Code-generated arcs, spatial distributions or large point/line datasets with a truthful data story.

**React / Next.js approach:** Use the documented React interface in a client boundary; serve the explanatory text/table separately.

**GSAP connection:** Animate view state or layer parameters with GSAP; do not also activate conflicting layer transitions.

**Performance tradeoff:** Prefer existing layers and stable data references; avoid re-uploading large arrays each frame.

**Avoid when:** Avoid fetching image basemaps or treating the framework as a general product illustration engine.

### L09 — CesiumJS

**Evidence:** Quickstart centers on real-world terrain/buildings and hosted content; the documentation also exposes entities, geometry and camera APIs. [Primary source](https://cesium.com/learn/cesiumjs-learn/cesiumjs-quickstart/).

**Code-only application:** Only choose for a genuine globe/geospatial requirement; use code-built geometry and disable imagery for this constraint.

**React / Next.js approach:** Mount the viewer client-side, manage its lifecycle and keep location summaries in DOM.

**GSAP connection:** GSAP may animate an owned camera path; keep coordinate conversion and engine updates explicit.

**Performance tradeoff:** Globe rendering and geospatial data can be expensive; constrain scope and avoid unused streaming layers.

**Avoid when:** Avoid by default for no-images landing pages: the common terrain/imagery workflow conflicts with the brief.

### L10 — A-Frame

**Evidence:** The introduction defines a declarative entity/component framework over Three.js for VR, with HTML primitive examples. [Primary source](https://aframe.io/docs/1.8.0/introduction/).

**Code-only application:** A procedural XR or spatial experience only when the product actually needs it.

**React / Next.js approach:** Register browser components client-side and isolate custom elements from server assumptions; preserve a conventional DOM route.

**GSAP connection:** Tween entity object3D state or authored component values; keep default animation components from competing.

**Performance tradeoff:** XR interaction and rendering are a larger commitment than a landing-page illustration.

**Avoid when:** Avoid default XR entry controls inside passive demos; do not add an immersive runtime for ordinary product marketing.

### L11 — React Three Fiber

**Evidence:** The introduction describes JSX-based scene construction and React-major compatibility; performance docs explain demand rendering. [Primary source](https://r3f.docs.pmnd.rs/getting-started/introduction).

**Code-only application:** Reusable React components for procedural scenes and product-specific geometric narratives.

**React / Next.js approach:** Use a client Canvas; match React and Fiber versions. Keep DOM semantics outside Canvas and use refs for frame updates.

**GSAP connection:** GSAP writes refs/uniforms; invalidate requests the frame. Coordinate start timing to avoid a first-frame jump.

**Performance tradeoff:** Use frameloop=demand when scenes can settle; invalidate after GSAP mutations because React cannot detect imperative changes.

**Avoid when:** Avoid assuming JSX eliminates GPU costs or calling React setState on each animation tick.

### L12 — Drei

**Evidence:** The docs catalogue cameras, shapes, staging, shader and performance helpers for Fiber. [Primary source](https://drei.docs.pmnd.rs/getting-started/introduction).

**Code-only application:** Original lines, rounded geometry, text and staging helpers where they reduce implementation work.

**React / Next.js approach:** Use only within the correct Fiber context; inspect each helper and its peer requirements.

**GSAP connection:** GSAP can animate refs exposed by selected helpers; do not run helper auto-motion on the same property.

**Performance tradeoff:** Import deliberately and inspect hidden asset loads, continuous updates and expensive reflection/shadow helpers.

**Avoid when:** Avoid Image, remote Environment presets, Splat/model loaders or controls inside passive demos; these violate the brief or add unnecessary interaction.

### L13 — PixiJS

**Evidence:** The guide describes a 2D scene graph, primitive/SVG drawing, text, masks and WebGL/WebGPU renderer choices. [Primary source](https://pixijs.com/8.x/guides/getting-started/intro).

**Code-only application:** Many moving code-built 2D shapes, compact signal fields or a rich flat storyboard.

**React / Next.js approach:** Create the application after mount or use a compatible React binding; keep textual explanation in DOM.

**GSAP connection:** Tween Pixi object properties through refs or the documented GSAP Pixi plugin when versions match.

**Performance tradeoff:** Share graphics where feasible, manage ticker lifetime and minimize filters/overdraw.

**Avoid when:** Avoid loading sprites or image textures; SVG/DOM may be simpler for a few labelled shapes.

### L14 — Two.js

**Evidence:** The page documents one drawing API for SVG, Canvas and WebGL, with stored path/group objects and an animation loop. [Primary source](https://two.js.org/).

**Code-only application:** Original flat vector illustration with grouped transforms and a modest number of shapes.

**React / Next.js approach:** Initialize inside a client effect; select the renderer intentionally; preserve a static semantic companion.

**GSAP connection:** GSAP animates path/group numeric properties; update the scene only when needed.

**Performance tradeoff:** SVG yields inspectable vectors; canvas/GPU rendering changes debugging and accessibility tradeoffs.

**Avoid when:** Avoid bitmap/sprite features; do not choose a renderer only by its novelty.

### L15 — Paper.js

**Evidence:** Features include scene graphs, editable path segments/Bezier handles and SVG import/export. [Primary source](https://paperjs.org/features/).

**Code-only application:** Procedural curves, geometric construction and original path-based illustrations.

**React / Next.js approach:** Use a scoped Paper project owned by a client canvas; remove project and handlers at unmount.

**GSAP connection:** Animate a small set of control values and update the authored paths; keep geometry deterministic.

**Performance tradeoff:** Useful geometry tools may save authoring code; avoid recomputing complex path operations every frame.

**Avoid when:** Avoid importing third-party SVG illustrations; use plain inline SVG for simple path drawing.

### L16 — p5.js

**Evidence:** The reference lists 2D/3D primitives, geometry construction, rendering and accessibility-related API groups. [Primary source](https://p5js.org/reference/).

**Code-only application:** Seeded generative systems, scientific sketches or a carefully art-directed procedural motif.

**React / Next.js approach:** Use instance mode mounted after the client effect starts; remove the sketch on cleanup and keep content outside canvas.

**GSAP connection:** GSAP drives explicit sketch parameters; draw from those values without a competing animation clock.

**Performance tradeoff:** Pause draw loops when static/offscreen and avoid per-frame object allocation.

**Avoid when:** Avoid default sketch aesthetics unrelated to the product, global mode collisions and image loading.

### L17 — Konva / react-konva

**Evidence:** The guide exposes React components for Konva shapes with refs, state and event support; it distinguishes the framework from its binding. [Primary source](https://konvajs.org/docs/react/).

**Code-only application:** A code-built diagram with many objects or a real canvas editing feature outside passive demos.

**React / Next.js approach:** Mount Stage in a client component; size from the actual container; keep the static semantic description outside.

**GSAP connection:** Tween application numbers, then apply node values and batchDraw; do not fight a Konva-owned tween on the same node.

**Performance tradeoff:** Manage layers and redraw frequency; avoid React state updates per frame by using refs responsibly.

**Avoid when:** Avoid using canvas for normal text/forms; no drag handles or editor buttons in illustrative scenes.

### L18 — Zdog

**Evidence:** The primary page describes 3D coordinates rendered as flat rounded shapes in Canvas or SVG, with a declarative geometry API. [Primary source](https://zzz.dog/).

**Code-only application:** Small original isometric objects and tactile flat illustrations without complex lighting.

**React / Next.js approach:** Create an Illustration after mount; turn off dragRotate for passive scenes and clean up the render loop.

**GSAP connection:** GSAP animates rotate/translate/scale values, followed by updateRenderGraph.

**Performance tradeoff:** Good for limited geometry; not physically based rendering and not a substitute for complex 3D scenes.

**Avoid when:** Avoid expecting realistic materials or copying its rounded visual style of its example indiscriminately.

### L19 — Rapier

**Evidence:** JavaScript setup loads a WebAssembly module asynchronously, creates worlds/bodies/colliders and steps the simulation. [Primary source](https://rapier.rs/docs/user_guides/javascript/getting_started_js/).

**Code-only application:** A finite physical assembly or settling scene when collisions carry actual explanatory value.

**React / Next.js approach:** Initialize asynchronously in the client scene lifecycle; pair with a renderer; cancel/clean up if unmounted before loading.

**GSAP connection:** GSAP can drive kinematic targets or blend authored poses; never overwrite dynamic bodies while the solver also owns them.

**Performance tradeoff:** Use a fixed simulation timestep and modest body counts; allow bodies to sleep; physics plus rendering compounds cost.

**Avoid when:** Avoid for deterministic scroll scrubbing unless using authored key poses; physics is not naturally reversible.

### L20 — Matter.js

**Evidence:** The primary page lists rigid/compound bodies, constraints, collisions, stacking and sleeping. [Primary source](https://brm.io/matter-js/).

**Code-only application:** A bounded 2D sorting/settling illustration in which motion communicates material or spatial behavior.

**React / Next.js approach:** Own the engine/runner in a client effect; stop it after the finite story and remove event handlers.

**GSAP connection:** Use GSAP to sequence initialization, kinematic targets and a final hold; select one authority for body positions.

**Performance tradeoff:** Keep body counts and collision complexity low; do not leave a decorative simulation running forever.

**Avoid when:** Avoid unpredictable physics for precise layout, critical charts or scrubbing a process backward.

### L21 — Motion for React

**Evidence:** The guide provides layout, scroll, gesture and presence primitives for React. [Primary source](https://motion.dev/docs/react).

**Code-only application:** Use only for existing app components that already depend on it, with clear ownership boundaries.

**React / Next.js approach:** Use its documented React/client integration and reduced-motion facilities; leave primary section choreography to GSAP.

**GSAP connection:** Assign separate elements/properties to each engine; GSAP remains the page-story orchestrator.

**Performance tradeoff:** A second animation engine increases bundle and coordination cost; justify each retained use.

**Avoid when:** Do not substitute Motion for mandatory GSAP section coverage or animate the same transform in both systems.

### L22 — Anime.js

**Evidence:** The docs enumerate DOM/object/SVG targets, timelines, scroll functionality, React integration and a Three.js adapter. [Primary source](https://animejs.com/documentation/).

**Code-only application:** An alternative to know for migrations or an existing codebase; not the default engine in this skill.

**React / Next.js approach:** Use documented scopes/cleanup if retaining existing Anime code; keep client-only DOM access controlled.

**GSAP connection:** Keep non-overlapping ownership or migrate the needed sequence to GSAP.

**Performance tradeoff:** Two timeline systems complicate ownership and debugging; migration may be cheaper than coexistence.

**Avoid when:** Do not install solely to duplicate GSAP, and do not count Anime effects as satisfying GSAP requirements.

## Common integration contract

All canvas/WebGL examples need a readable DOM explanation or data equivalent, not only a canvas aria-label. Mark purely decorative artwork aria-hidden. Passive scenes must have no focusable controls, fake buttons or clickable hotspots. A real interactive product feature is a separate, explicitly scoped component with its own accessible interaction design.

Use procedural geometry, authored mathematical curves, original inline SVG and code-generated materials. Do not load image textures, HDRI environments, screenshots, stock vectors, video textures or exported illustration assets. A library's support for such assets is not permission to use them. Fonts and dependencies are not illustration images, but their licensing and loading still require care.

Client rendering must tolerate unavailable graphics capabilities: keep a code-built static SVG/DOM fallback. In Next.js, a client directive does not mean arbitrary module-level window/document access is safe. Move browser-only initialization to a client lifecycle; dynamically import incompatible modules inside an appropriate client boundary when necessary. Keep a stable size placeholder to avoid layout shift.

Choose one render scheduler per scene. Drive GSAP-owned values without React setState every frame. For demand-rendered Fiber scenes, call invalidate when GSAP changes refs; a mutation alone does not schedule a frame. Dispose geometries/materials/buffers, stop tickers, remove listeners and cancel asynchronous work on route unmount. Test development remount behavior as well as production.

This research did not benchmark bundle sizes, frame rates or power usage. Do not repeat vendor performance superlatives as measured facts. Profile the actual composition on a narrow mobile viewport, with reduced motion, background tab changes, slow devices and unavailable WebGL. Cap pixel ratio and scene complexity according to that evidence.

Additional primary implementation reference: [React Three Fiber performance and demand rendering](https://r3f.docs.pmnd.rs/advanced/scaling-performance). Each library remains under its own license; this skill's open-source license covers only its original instructions and examples.
