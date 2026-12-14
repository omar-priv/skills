# Web motion and animation playbook

An animation is part of the interface contract. It should explain, respond, or reinforce the product's identity—not merely fill empty space.

## 1. Motion brief

Before implementation, define:
- Personality: quiet, crisp, playful, expressive, industrial, cinematic, or another direction grounded in the brand.
- Intensity: subtle, balanced, or expressive.
- Signature moment: one hero, scroll, diagram, or interaction moment worth remembering.
- Functional feedback: hover/focus/pressed, open/close, loading, success, error, selected, and disabled states required by the product.
- Reduced-motion alternative: what remains when non-essential movement is reduced.

If the user has not specified a visual direction or motion intensity, ask one concise question as described in SKILL.md. Do not make an ordinary website static by default, but do not interpret "must have animation" as "animate everything."

## 2. Five tests for every animation

1. Meaning: does it explain hierarchy, confirm an action, guide attention, preserve spatial continuity, or create a fitting emotional tone?
2. Trigger: is it user initiated, state driven, scroll driven, or decorative? Decorative loops need a strong reason.
3. Direction: does movement correspond to the semantic action (open, close, select, remove, reorder, submit)?
4. Intensity: is the visual intensity proportionate to the importance of the action?
5. Control: can the user use the same feature by keyboard/touch, avoid unnecessary motion, and understand the result?

Delete animations that fail the meaning test.

## 3. Motion tokens

Define a small system and tune it to the brand. These are starting bands, not universal laws:

| Tier | Typical use | Starting duration |
| --- | --- | ---: |
| Micro | hover, focus, pressed, icon feedback | 100–180 ms |
| UI transition | menu, tab, accordion, disclosure | 160–260 ms |
| Emphasis | card expansion, important confirmation | 220–380 ms |
| Scene / hero | choreographed entry or scroll sequence | 450–900 ms per beat |

Use named easing: ease-out for entering/settling, ease-in for leaving, ease-in-out for reversible spatial transitions, and a deliberate cubic-bezier or spring only when it adds a clear feel. Avoid linear easing for ordinary interface movement. Use one coherent direction and purposeful stagger; don't assign random delays to every child.

## 4. Choose the simplest implementation

1. CSS transitions — hover, focus, press, and toggled states.
2. CSS keyframes — declarative loops and sequences.
3. Modern CSS — progressively use @starting-style, transition-behavior, interpolate-size, scroll/view timelines, and View Transitions when support and fallback are suitable.
4. Web Animations API — when code must pause, reverse, cancel, or scrub an effect.
5. Motion for React — spring physics, gestures, shared layout, and state choreography in React. Use the current `motion` package for new work rather than the legacy `framer-motion` package.
6. GSAP + ScrollTrigger — genuinely complex, timeline-driven or scroll-driven scenes where sequencing, pinning, scrubbing, or precise orchestration justifies the dependency.
7. Canvas / WebGL / Three.js — only when the visual concept is intrinsically generative, spatial, or 3D.

Check current versions and docs before adding packages. Preserve the existing stack when a smaller implementation satisfies the brief. Never install a library just because it is available.

## 5. Performance

- Prefer `transform` and `opacity` for frequent movement. Use filters, shadows, and backdrop blur sparingly; large blur regions can be expensive.
- Avoid continuously animating layout properties such as width, height, top, left, margin, and padding. If essential, choose a supported layout primitive and measure it.
- Avoid `transition: all`; list properties explicitly.
- Apply `will-change` only immediately before an observed need, then remove it. Do not blanket cards or idle elements.
- Avoid React state updates on every animation frame; use refs, MotionValues, or animation APIs where appropriate.
- Pause offscreen loops and pause motion when the tab is hidden. Avoid perpetual requestAnimationFrame loops when CSS or a time-based update is enough.
- Lazy-load heavyweight effects and video. Do not use a large library for a few hover states.

## 6. Accessibility

- Include and test `prefers-reduced-motion: reduce` for CSS and JavaScript motion.
- Reduce or remove non-essential parallax, continuous movement, large zooms, and autoplay; preserve state feedback with brief fades or instant changes.
- Never flash or strobe the screen. Do not hide important content until an animation completes.
- Keep focus visible and manage focus correctly in dialogs, menus, and route transitions.
- Touch users must not need hover to reveal important content or actions.
- Keyboard users must have an equivalent way to trigger the same interactions.

## 7. Interaction recipes

| Interaction | Recommended behavior | Verify |
| --- | --- | --- |
| Button | Small press feedback and clear resulting state | No content shift; keyboard equivalent |
| Menu | Opens from trigger, closes in reverse, clear active/focus state | Escape, focus, outside click when suitable |
| Accordion | Reveal content from its row; state indicator tracks expansion | Button semantics and aria-expanded |
| Dialog | Coherent enter/exit; focus enters and returns to trigger | Escape and focus management |
| Tabs/filter | Active indicator tracks selected state | Keyboard navigation |
| Form submit | Immediate pressed/disabled feedback, then real result state | Errors, retry, duplicate submission |
| Drag | Smooth pointer feedback and clear affordance | Keyboard/button alternative |
| Scroll story | One choreography sequence that explains content | Reduced-motion path; no scroll trapping |

## 8. Verification

- Test at target desktop and narrow mobile widths.
- Exercise each animated state with keyboard and touch, not only mouse hover.
- Turn on OS/browser reduced-motion and test the alternate path.
- Inspect console errors, failed requests, lifecycle cleanup, and offscreen CPU usage.
- Use DevTools Performance recordings to check dropped frames and Layout/Paint work. Do not claim 60 FPS unless measured.
- Report whether each check was measured, visually inspected, or unavailable.

## 9. Motion slop to reject

- Every section fades upward by the same amount.
- Random stagger values on every element without hierarchy.
- Cursor-following glow, tilt, particles, or blobs added to unrelated products.
- A long intro that delays the primary task.
- Scroll hijacking or forced smooth scrolling that makes reading harder.
- Hover-only information.
- Reduced-motion CSS that leaves JavaScript animation loops running.
- A spinner that flashes briefly on a fast request.
- Motion that looks impressive in a desktop screenshot but stutters on mobile.

## Further reading

- https://github.com/mthines/agent-skills/tree/main/skills/design/animations
- https://github.com/vercel-labs/open-agents/blob/main/.agents/skills/web-animation-design/SKILL.md
- https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- https://motion.dev/docs
- https://gsap.com/docs/v3/
