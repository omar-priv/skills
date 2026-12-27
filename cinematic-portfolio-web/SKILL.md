---
name: cinematic-portfolio-web
description: >-
  Build, refine, or critique cinematic, scroll-driven portfolio and showcase websites inspired by the Makarios Faiz visual language: dimensional logo walls, cutout portrait reveals, animated topographic scenery, scroll-linked text and layer unfolding, zoom transitions, and stacking project cards. Use when the user requests this particular motion-rich editorial style or a high-end interactive portfolio; do not apply it to unrelated dashboards, ordinary business sites, or tasks without a visual frontend.
---

# Cinematic Portfolio Web

Create a real interactive website, not a recording or a generic page with fade-in cards. The signature experience is one connected visual world: a physical-looking opening wall yields to a bold human-centered hero; walking the page changes its scenery; content moves with the reader; projects become large tangible surfaces; the final contact is simple and actionable. The subject, branding, writing, project proofs, and image assets must be the user's own. Do not impersonate the reference creator or reproduce their proprietary code or identity.

## Select the scope

- For a complete cinematic portfolio, read all three implementation references below, then use the build and acceptance checklist.
- For a redesign, identify existing features and preserve them; apply only the requested motifs. Do not replace an existing working site or add a backend unless the user asks.
- For a single effect, load only its chapter in the motion reference plus the performance requirements. Integrate it with the site's existing stack.
- For a review, use the acceptance checklist and actual screenshots; do not claim motion is working from static markup alone.
- For a prompt-only request, use [the standalone Codex build brief](references/codex-build-brief.md), substitute the user's real name, work and constraints, and deliver it without building.
- Quality first: aim for the full premium desktop production, at least the reference's sophistication. Never replace true WebGL with a CSS approximation merely because a weak device exists. Reserve fallback for accessibility, actual capability loss or explicit requests. Ask only for inputs that cannot reasonably be obtained (for example, the user's own portrait). Do not invent client results, testimonials, projects, or links.

## Inputs and creative direction

Identify the product/owner, audience and primary action, exact sections, target devices, deployment and available assets. Use the user's provided reference video as evidence, not as a stock media asset. Use original monogram geometry and properly licensed imagery/fonts. If a real portrait is missing, use a clean neutral placeholder and label it, rather than generating a person and presenting them as the owner. Do not use another creator's photo or contact details.

Use [visual specification](references/visual-spec.md) to define the brand tokens, section order, video timeline, composition, typography, positioning, and different light/dark palettes. Preserve the reference's balance of dense visual craft and sparse, meaningful copy, yet adapt to the user's name length, language, and actual project assets. When Arabic is required, use semantic RTL and an appropriate Arabic font; avoid treating left/right coordinates as universal.

## Architecture and build order

1. Build semantic HTML and all content, responsive layout, actions, and static visual fallback first. Every link and primary CTA must work without the animation engine. No fake stats or dead demo cards.
2. Establish a single token/theme system and one shared scroll/animation lifecycle. Use the existing stack when possible. React + Vite + TypeScript is suitable for a static showcase; Next.js is suitable for case study routing and media optimization; HTML/CSS/JS is valid for lightweight use. Do not migrate just to use this style.
3. Build the continuous topographic ground, then the opening monogram and hero as a coordinated sequence. Have one timeline, one readiness handshake, a hard exit, and a skip path.
4. Implement readable scroll-linked About text, sticky skill layers, the full-screen word transition, and the sticky project stack one at a time. Read [motion recipes](references/motion-recipes.md). Verify each in both scroll directions before adding another.
5. Complete the supporting work list, experience/education, sentence-style contact, and typography footer. Contact should prepare a message the visitor consciously submits, not silently send or collect data.
6. Compose transitions and test scroll position restore, deep links, resize, focus, and theme changes. Load heavier graphics after main content is available; use visibility and reduced-motion fallbacks.
7. Read [engineering and acceptance](references/engineering-acceptance.md), run the build, check the real website in a browser across viewport and interaction cases, fix issues and report only verified results.

## Non-negotiable quality bar

- Keep a continuous semantic document and natural browser scrolling. Do not hijack the wheel or force users through a decorative sequence; intro is skippable and only once per session.
- A real ScrollTrigger timeline (or equivalent measured normalized scroll progress) drives the selected kinetic effects. Simple IntersectionObserver fade-ups alone are not a substitute.
- Prefer one purposeful visual device per section. Do not add generic gradient hero badges, empty icons, identical grids, floating glows everywhere or decorative copy. The full experience should feel deliberately art-directed.
- Use actual project artwork with distinct colors and concise original copy. Do not include the reference's personal photos, biography, proprietary source or project screenshots as the user's own.
- Reduced motion, touch, keyboard, WebGL loss and blocked scripts must never strand the visitor; these are reliability paths, not a mandate to downgrade the default visual quality. Keep content visible, stable and navigable.
- Test vertical layout and text at small widths, not just a desktop screenshot. A passing build is not evidence that the choreography is correct.
- Prefer a static, free-to-host build if the requested features need no server. Do not publish or provision paid services without appropriate authorization.

## References and provenance

- [Visual specification and timeline](references/visual-spec.md)
- [Detailed animation recipes](references/motion-recipes.md)
- [Engineering architecture, testing and acceptance](references/engineering-acceptance.md)
- [Standalone Codex build brief](references/codex-build-brief.md)

The reference mechanics were independently inspected from the supplied ~59-second screen recording and the public portfolio source at [Makarios Faiz](https://makariosfaiz.vercel.app/) and [its repository](https://github.com/makariosfaiz123/portfolio). The reference is for visual and engineering analysis. All reusable instructions here are independently written; do not assume public source means permission to copy its design assets or implementation verbatim.
