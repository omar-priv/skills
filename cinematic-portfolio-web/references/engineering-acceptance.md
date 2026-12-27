# Engineering and acceptance: quality-first build

## Architecture
Do not change a working stack solely for style. For new projects use Next.js + React + TypeScript when pages have case-study routing, metadata and media optimization; or React + Vite + TypeScript for static hosting. Raw WebGL2 or Three.js for actual dimensional opening and high-quality terrain/portrait; GSAP with ScrollTrigger for document choreography; CSS modules or purpose-built CSS for layout and 3D transforms. Native Canvas 2D for word transition. The source reference uses raw WebGL2, not Three.js for its main portfolio. Choose tools intentionally rather than loading every effect library. Keep dependency versions compatible and pin lockfile. Use officially documented install/build instructions for selected stack.

Suggested boundaries (use stack equivalents, not mandatory filenames):
- page/app + sections: nav, Hero, About, Skills, WorkTurn, Projects, MoreWork, Education/Experience, Contact/Footer.
- design tokens: typography, spacing, semantic palettes, paper/night and global theme, project-specific looks.
- animation controller: intro state/time, pointer, scroll boundaries and active palette/tint; pass references cleanly.
- render modules: wall renderer/geometry/material, portrait texture/shader, topographic terrain, typography zoom.
- data: strongly typed owner profile, nav sections, skill groups, projects, actual CV/contact links; no invented data. A project includes title, summary, kind, technologies, route/demo link and optional repo link, verified image or loop/poster and palette.
- media: user-owned or licensed assets under local static paths; include alt and intrinsic dimensions. Don't fetch arbitrary live images in runtime or expose tokens. 
- tests: visual and real interaction tests; don't launch paid services/public deployment without requested authorization.

No excessive full-page animation initialization before content. Server-render or static build meaningful HTML if stack allows. For React, isolate client effects from server nodes and clean hooks, GSAP contexts, media-query handlers, ResizeObserver/IntersectionObserver, GPU textures/buffers, RAF and event listeners. Lazy load heavy scenes while preserving first-paint layout. Recalculate ScrollTrigger after fonts/images and layout change. Native anchors and history must still work.

## Premium quality targets
- Preserve high-detail 3D tile geometry, metal specular shading, soft shadow and accurate clipped letter edges. Main scene should have high-resolution canvas texture and rich rendering when capable; do not deliberately degrade to low quality.
- Seamless terrain: contour bands clean, shadow coherent, no jagged seam, scroll palette smoothly coordinated. Portrait and text pointer follow smoothly, sharp at rest and visually aligned.
- Smooth motion target ~60 fps on capable desktop; measure frame budget rather than promise. Inspect real profiles, dropped frames and long tasks. Improve shader/geometry/render architecture first; quality is a real requirement, not an excuse for excessive CPU/GPU usage. Retain high-quality default and use optional or capability-triggered alternatives only. No arbitrary low-resolution cap on capable devices.
- Rendering economy: instancing, shared geometry and texture atlas where useful; avoid per-frame object allocations/layout reads on thousands of tiles, calculate pointer geometry on scheduled frame, batch DOM reads/writes and update uniforms. Do not use many backdrop-finishing layers or expensive giant filters.
- Stop animation loops when hidden or not in view; active video only. This doesn't reduce default visible quality. Keep context-loss fallback; restore valid page. Use high-quality optimized WebP/AVIF with dimensions, avoid visible block artifacts or mismatched alternate crops. If clipping required, enforce same alpha and subject geometry.
- No video masquerading as interactive website; no static screenshots pretending to be working UI. Decorative effects must be real runtime interactions.
- Accessibility: meaningful one H1, semantic headings and sections, focus-visible, buttons with labels, no disabled skip, reduced-motion support, contrast, natural scroll, touch. Don't force animation for users with motion preference. Fallback only on actual need; the premium normal experience is still required.
- No generic AI-template copy/layout. Aesthetic must resemble art direction in storyboard: visual consistency, one memorable physical stage per section, meaningful project examples, not random status badges or repeated generic cards.
- Privacy: WhatsApp/mail direct links prepare user text; no auto-send, no data stored if no backend. Never put API secrets into public JavaScript. No fake "success" when form only opens another app.

## Build order and milestone gates
1. Content + static responsive layout: correct real data, all sections, palette, nav, contact and fallback. Verify no horizontal overflow except local decorative clipping.
2. WebGL wall + hero: independently test skip and full play, same session navigate/reload, visibility, resize, asset timeout and disabled WebGL; test static assets alignment and pointer trail. Ensure settled hero exists before overlay closes.
3. Terrain + themes: verify stationary, scrolling, pointer, palette boundaries, theme toggle both directions and shader context recovery. Test deep link into night or project without intro.
4. About + skills: real scroll-linked interpolation, reverse scroll, state categories, sticky layout, no chopped content.
5. Work word transition + project stack: full fill at peak, no hole/gap/frame flash, no clipped actions, correct tints, reverse scroll and clean release. User sees true interaction and no overlapping weirdness.
6. Education, contact, footer: genuine CTA, form encoding, no external send during test, aesthetic finish.
7. Full site verification: production build, lint/typecheck (when relevant), browser actual rendered result. Fix major issues and retest; otherwise report unverified constraints honestly. Do not report "done" simply because a terminal build exits zero.

## Browser verification protocol

Use browser automation (Playwright or existing browser tools) and screenshots. Test the actual URL served by development/production build, not a design image. Test both 1440×900 and 1920×1080 plus 1024×768, 768×1024 and 360×800/390×844; choose extra dimensions for actual user target. Test touch and desktop pointers. Use fresh browser context and same-session reload, plus system reduced-motion, theme preference, and deliberate graphics/asset failure.

At minimum record screenshots or video of these states:
- initial wall; mark fully formed, middle of physical reveal; settled Hero light;
- cursor near face, under title, at boundary and leaving; portrait reveal alignment; theme dark;
- About at early, middle, fully lit and reverse position;
- all skills layer states (front, back, database, complete; reverse as needed);
- before, mid, full coverage and after WORK transition;
- first and second/third stacked cards, end release, project media playing, more work;
- education/experience; contact and final name/footer; mobile full height.

Assertions from visible geometry and real actions:
- no horizontal page overflow or clipped meaningful labels at tested viewports;
- all anchor links navigate correctly; fixed nav does not cover target headings or contact;
- opening finishes/skip, scroll restores; no repeat on same session except requested replay;
- content is readable and accessible in both themes, active nav matches section;
- pointer moves produce visible local changes (capture before/after), cursor outside removes the effect; no false claims if only CSS fallback ran;
- programmatic scroll along checkpoints, then reverse: visual progress differs appropriately, not one-shot fade;
- active project changes its tint/card state; sticky predecessor transitions only in supported viewports; buttons remain clickable and keyboard usable; last card releases;
- contact fields encode spaces/Arabic correctly and destination is user-approved. Do not actually send messages while testing. CV download links to the real file or label as unavailable;
- mobile contact, menu, touch and fallback all usable; no layout shifts during assets load; reduced-motion no forced pin/intro.
- Inspect dev console for uncaught errors, hydration mismatches, WebGL shader compile/link errors, unhandled rejected promises, memory/resource growth after repeated navigation.

Capture actual measured performance where possible: initial asset transfer size, time-to-content, frame rate/long tasks during each cinematic scene, GPU canvas resolution, whether premium path active. Don't invent metrics. Improvements target avoiding jank while retaining visual sharpness. Compare shot against its expected state, not just generic Lighthouse scores. If a test cannot run, name it and leave that piece unverified.

## Final acceptance matrix (100 points; quality floor not a marketing score)
Score only verified behavior. A required signature effect that isn't implemented cannot be hidden by other points.
- 15 dimensional monogram: depth, lighting, custom mark, opening and skip.
- 20 hero and portrait: composition, typography, aligned local metallic reveal, smooth pointer and theme.
- 15 continuous terrain: quality, organic contours, scroll/pointer/tone and tint coupling.
- 10 About/skill layers: readable scroll illumination, sticky 3D state progression.
- 10 word transition: genuinely zoomed glyph fills viewport and hands off tone.
- 15 projects: unique palette, real work/media, coherent stack, legible content and reverse scroll.
- 5 secondary sections/contact/footer: complete actual content and actions.
- 10 build, responsive, accessibility, motion/performance and reliability.
Acceptance: all requested signature effects must pass their observable checks, no major interaction/console/overflow issue, full-quality main version, complete meaningful content. Raise quality by refining visual details instead of inflating score. If a motif is intentionally omitted at user direction, mark it N/A and do not score as failure; re-normalize explicitly.

## Deployment handoff
Default static deliverable: runnable source, documented local command, production build and source/compiled artifact or actual authorized hosting link. Next.js static export only when features support it; if dynamic routes/forms needed, use chosen supported hosting; do not invent a backend. Keep owner data/secret config separate. Check publicly published version if publishing is requested. State verified source revision, tests and limitations. Do not say published or installed unless that action actually succeeded.
