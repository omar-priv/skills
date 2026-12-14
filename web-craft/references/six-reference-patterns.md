# Six supplied frontend references — pattern study

This is a synthesis of the six supplied examples, not a claim that each was executed in a browser. Four source files were inspected directly and two full HTML samples were supplied inline in the conversation. The notes below describe implementation patterns visible in source.

## 1. KILBURN — technology reviews / editorial publication

**Identity:** high-contrast dark editorial technology magazine, section-dependent accent colors, monospace microcopy, strong display type, video-first storytelling.

**Patterns worth reusing selectively:**
- A long-form editorial hierarchy with hero, review article, reading/video companion, recommendation area, newsletter, and author perspective.
- Accent color that changes with the active section, scroll progress, back-to-top control, and intersection observers.
- Price-range filtering, content cards, image crops, and deliberate image/typography contrast.

**Risks observed in source:** the newsletter handler validates the address and changes the status text to a subscribed confirmation, but does not submit to a server/API. Some links use `href="#"`; the imagery is sourced from Picsum placeholders. Any displayed audience counts or product claims need provenance before production.

## 2. Calculus — visual field guide

**Identity:** educational editorial page that turns abstract mathematics into manipulable visual explanations.

**Patterns worth reusing selectively:**
- KaTeX rendering for formulas plus Canvas/SVG-style diagrams for visual reasoning.
- Interactive function selection, input sliders, drag/wheel/mouse interactions, and worked examples.
- A narrative sequence that moves from concept explanation to visual experiment to practice.

**Risks / implementation notes:** mathematical correctness is a separate acceptance criterion from visual behavior. Test edge cases, units, bounds, precision, and resize behavior; do not infer correctness merely because a curve renders. The source relies on externally loaded Tailwind and KaTeX CDN assets.

## 3. /dev/log — programmer's desk / personal publication

**Identity:** developer editorial blog with a code-literacy aesthetic, dark/light/cyber themes, a deliberate serif + sans + mono type pairing, and subtle CRT/grid effects.

**Patterns worth reusing selectively:**
- Theme tokens switched through a root data attribute and persisted in localStorage.
- IntersectionObserver reveal, typewriter cursor, copy affordance, marquee, scroll progress, and keyboard theme shortcut.
- Code samples and article content treated as first-class content rather than generic cards.

**Risks observed in source:** the newsletter submit handler only shows a toast, clears the field, and changes the placeholder; no subscription service is called. Theme persistence has defensive handling, but keyboard shortcuts should avoid stealing keys from inputs and other interactive widgets. A GitHub API fetch used for dynamic information should handle rate limits, failure, and stale data.

## 4. AXIOMA — living mathematics

**Identity:** interactive mathematical playground. The strongest design idea is that the visual itself is the lesson.

**Patterns worth reusing selectively:**
- SVG geometric objects with draggable points and live derived values.
- Function plotting with sliders, roots/critical points, and direct manipulation.
- Short MCQ feedback and step-by-step equation solving.

**Quality gates:** validate the maths against known values and boundary cases; make drag interactions keyboard-accessible alternatives; debounce or throttle expensive drawing where necessary; redraw correctly on resize and device-pixel-ratio changes; include text equivalents for visual-only information.

## 5. IRONFORGE — strength and conditioning studio

**Identity:** high-energy industrial fitness brand using black/amber contrast, strong condensed display type, photography, bold CTAs, trainer/program cards, and social proof.

**Patterns worth reusing selectively:**
- Ken Burns-like hero photography, count-up statistics, marquee, testimonial carousel with drag/touch support, and structured program/coach sections.
- A booking path with clear offer and fields; motion helps establish energy rather than decorating every element equally.

**Risks observed in source:** the booking form intercepts submission, displays a "request received" toast, and resets the form without a visible network/API submission. Treat it as a prototype until connected to a real booking endpoint. Many images use Picsum seed URLs; replace them with approved, stable assets. Touch/mouse carousel logic needs checks for pointer cancellation, resize, and reduced-motion behavior.

## 6. Stillwater — quiet yoga studio

**Identity:** warm, quiet editorial studio with a sand/cream/sage/terracotta palette, Fraunces + Inter typography, linen-grain texture, restrained parallax, and slow breathing cues.

**Patterns worth reusing selectively:**
- A deliberate contrast to high-energy templates: low motion amplitude, large whitespace, soft image treatment, and an emotional tone aligned with the service.
- Teacher cards with progressive quote reveal, expandable schedule rows, optional sound opt-in, and a persistent breath guide.
- CSS custom properties and easing tokens make the visual language coherent.

**Risks observed in source:** the signup form only prevents submission and changes the button label; it does not send the booking request. Schedule rows are clickable `div` elements without the semantic keyboard behavior and expanded-state announcement a button/disclosure needs. The breath guide runs a perpetual `requestAnimationFrame` loop while motion is enabled; a time-based update or visibility-aware loop may be lighter. The sound toggle has a static `aria-label` even as its visible state changes.

## Cross-example patterns to extract

### Shared strengths

- Distinct art direction instead of one uniform template: editorial, education, developer publishing, math playground, fitness, and wellness each use different emotional and visual cues.
- Custom CSS variables/tokens, carefully chosen font pairings, expressive typography, image treatment, and section-specific rhythms.
- Motion used as storytelling: reveals, parallax/Ken Burns, typewriter, theme transitions, carousels, progress, and breathing rhythms.
- Interactive elements beyond static landing pages: sliders, filters, accordions, quizzes, geometry/function manipulation, forms, and theme controls.
- Responsive breakpoints and at least some reduced-motion handling.

### Common implementation shape

Most examples are standalone HTML with inline CSS/JavaScript, custom styling, and CDN dependencies such as Tailwind, fonts, and icon libraries. This is quick for prototypes and demos, but a production implementation should assess dependency availability, CSP, caching, asset reliability, code splitting, maintainability, and whether the project already has a framework/build system.

### Shared quality risks

- A UI confirmation is not proof of backend success. Several signup/booking forms only simulate the success state.
- Placeholder media and sample metrics can create false impressions if shipped unchanged.
- Some click/hover-only interactions are not equivalent for keyboard, touch, and assistive technology.
- `prefers-reduced-motion` is inconsistent across examples; it must cover custom JS-driven motion as well as CSS animation.
- Visual test coverage is not the same as semantic, functional, mathematical, or backend correctness.

## Reusable design lesson

The objective is not to clone one of the six styles. The transferable pattern is: select a visual language that fits the product, make typography/layout/motion reinforce the content, design real interaction states, and verify the behavior independently from the appearance.