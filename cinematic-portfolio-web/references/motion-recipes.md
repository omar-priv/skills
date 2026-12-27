# Cinematic motion engineering

Implement original equivalents with full premium quality as the default. Real depth, coherent lighting, smooth tracking and integrated motion are required. CSS-only approximations are reliability paths, not acceptance for the requested full WebGL effects.

## 1. Shared choreography and timing

Create a controller for theme, section tone, scroll progress, pointer, intro elapsed time and active project tint. Intro and hero use a shared clock, not competing timeouts. Use GSAP for DOM tracks and a requestAnimationFrame dispatcher or explicitly owned canvas loops. Prefer natural scrolling: ScrollTrigger scrub drives effects with normalized document progress, without intercepting wheel/touch. Do not stack scroll libraries.

Proposed sequence relative to the animation start, not video time:
- 0–1.1s: establish graphite tiled wall in darkness, softly angled camera.
- 0.6–3.0s: identity wave; cells inside custom brand mark rise out of wall, catch silver/violet light.
- 3.0–4.2s: wall begins to move away from center, physically uncovering real page.
- 3.6–5.0s: name halves enter from opposite directions; portrait eases from subtle zoom to resting pose, metal alternate blends toward natural portrait.
- 4.6–5.5s: support copy and actions settle, remove overlay, restore scroll. Reference has a shared clock with open at ~3s, end ~5.44s; calibrate rather than blindly copy.

Show intro once per session with sessionStorage (handle failures), not on deep link/reload if already seen. Skip must be visible and usable by keyboard, touch, pointer; force hero final state, restore focus/scroll. Race imagery readiness with finite timeout; asset or graphics failure must never lock site. No wheel capture or unnecessary loading spinner.

## 2. Dimensional monogram wall (premium feature)

Not just text over CSS grid. Use actual cuboids with depth, dark grout, metallic edge lighting, disciplined camera animation.

1. Author the user's own geometric mark from initial(s) as SVG or polygons; use deliberate cut corners/negative spaces. Rasterize to coverage mask, roughly 32–48 cols by 16–24 rows in letter bounds. Surrounding wall extends beyond mark and viewport/camera path. Where diagonals cross the grid, clip partial cells or use shaped geometry so lettering is clean, not a staircase.
2. Precompute each tile center, mask membership, distance to mark/center, deterministic random seed/phase, orientation and dimensions. Use raw WebGL2 instanced draw or Three.js InstancedMesh with original material. Batch hundreds/thousands of pieces; never render thousands of independent DOM nodes.
3. Correct mesh face normals, physically plausible directional shadows, graphite gray slate base, brighter silver top, purple rim from side, subtle ambient fill. Use real shadow map or artistically controlled depth shading; restrained bloom on highlights. Keep material crisp, not flat white cubes. Beveled-feeling edges and small gaps are essential.
4. Animate local extrusion/Z and minor rotation: mark cells lift by horizontal wave; neighbor cells respond subtly. Camera starts angled then moves gently to front.
5. As exit begins, split/drop wall from center, stagger rows by distance; leave transparent holes showing actual DOM hero. Maintain continuity between wall's exit and portrait's arrival, no blank frame.
6. Resize projection precisely; render at high quality on capable displays; scale expensive resources only after profiling a real bottleneck. Handle context loss, dispose buffers/shaders/mesh. Do not use video, GIF, or CSS fake 3D instead of premium renderer.

Original pseudocode: for each frame compute normalized formation and exit progress from shared timeline minus per-tile phase. Extrude mask tiles by eased formation; compose exit rotation/translation based on distance from center. Write per-instance matrices, update lighting and camera, draw batched geometry. Mark silhouette and light are art direction; do not copy someone else's geometry or shader code.

## 3. Portrait and typography pointer reveal

Use an owner-provided/licensed cutout portrait and alternate original texture (chrome, cybernetic, stone or brand-specific). Both must share crop, size, eyes, pose, alpha and exact alignment. Preserve facial likeness. Do not reuse the author's imagery or invent a real-person identity.

Premium path:
- HTML portrait remains visible until drawing ready; canvas overlays its exact bounds. Two aligned image textures sampled via normalized UV.
- Aspect-correct pointer distance controls smoothly feathered circular reveal. Add coherent noise to edge plus restrained violet/white glow rim, subtle interference lines if meaningful. Mix base/alternate by mask with preserved alpha. A small low-resolution history texture can store a fading pointer trail; no constant full-screen expensive post-processing.
- Initial blend driven by intro timeline; later local reveal by pointer. Track eased pointer coords: convert client positions using element rect, use same source for portrait and text. Radius roughly 15–25% viewport height as calibration, 0.3–0.6s entrance and 0.5–0.8s exit. Fine trail fades to natural portrait.
- Heading duplicate in CSS with metallic gradient/hard highlight and radial mask local to each text item. Accessible real heading remains underneath, visual duplicate hidden from AT. Match metallic highlight on portrait and typography. Preserve readability in all palette states.
- Coarse pointer/touch: polished intro state plus optional touch reveal; no content requires hover. Keyboard sees stable hero. Reduced motion shows settled state. If graphics fail, standard high-res image has same composition.
 
Shader formula concept: pixel-correct radial distance + coherent noise, smoothstep mask, mix two RGBA texture samples, compute rim at mask's transition band, add brand-controlled light only locally. No global full-page filters or permanent cartoon effect.

## 4. Topographic ground (signature premium Canvas)
One continuous fixed canvas behind content, not unrelated background images. Sections have CSS backgrounds until GPU ready, then expose one scene. Design a custom shader:
- Full-screen quad, pixel/aspect-correct coordinates. Multi-frequency procedural coherent noise produces smooth height field; time evolves slowly, Y offset follows a fraction of scroll, giving parallax.
- Quantize height into bands, contour lines at thresholds, derive gradients/approximate normals and shade consistently from upper-left lamp. Use soft band shadows to look like layered paper, fine linework and restrained grain. Hero adds centered studio illumination behind portrait. No repeating bland blob wallpaper.
- Pointer produces subtle Gaussian-like uplift near cursor, eased position and strength, not uncontrolled morphing.
- Pass actual section boundaries and two tone palettes to shader; transitions follow elevation irregularly. Global theme changes palettes independently of section tone. Do not show sharp mismatched seams as sections scroll through viewport.
- Active project supplies scene tint and glow position; blend softly with terrain and release outside work. For closing typography, an original brand name mask texture can become part of terrain height and color, making letters feel extruded instead of painted over it.
- Avoid allocations inside render loop; animate uniforms. Preserve visual richness, antialias and crisp resolution on capable devices; adapt only when actual rendering is unstable. Pause hidden/offscreen loops; graceful context loss.
Only for explicit lighter variant or unsupported graphics: original SVG contour fallback plus gradient, subtle parallax. It is not equivalent to full shader.

## 5. Theme and nav
Apply theme preference before first paint when possible. Global light/dark and section paper/night are separate state. On theme toggle use View Transition API + radial reveal growing from actual button; calculate farthest-corner radius. Change colors in DOM and shader consistently, preserve scroll and layout. Use elegant short fallback when API absent. Toggle accessible real button; twice and reverse test.

Nav changes from spare hero nav to floating centered capsule on scroll. Translucent material with controlled blur/border, consistent anchors, active indicator and contrast adaptive to section/project. Determine active anchor through IntersectionObserver or measured section position; update on resize/deep link. No fake progress timer. Anchor jumps must not hide section heading. Mobile accessible menu, tap targets and visible focus.

## 6. About text: readable luminance progress
Split big statement into visual words/phrases preserving spacing and one accessible sentence; no splitting Arabic into letters. Begin in dim-but-readable palette then gradually light each word. Bind ordered stagger to actual scroll start around top 75–80% viewport and end around bottom mid-viewport; calibrate to text/section geometry. Ease none with moderate scrub smoothing; no forced time. Reverse scroll restores earlier states. Reduced motion/static all fully lit. Follow with quiet facts and CTAs, not random cards.

## 7. Skills: exploded isometric layers
Left content skill groups, right sticky stage (~5:7 columns). Use CSS perspective 1200–1800px as starting range, rotateX around 50–58° and rotateZ -25 to -40°, custom depth shadows, visible plate thickness, clean same rectangular aspect. Top plate actual UI project mockup, middle API panel, bottom storage diagram. Each category triggers ~0.7–1.1s eased transformation of translateZ and lateral offsets. State machine:
- before first: assembled stack;
- front-end: top visual raised, other planes recede;
- back-end: middle API emphasized, UI splits up, data below;
- database: bottom plane moves clear;
- tools/end: stack reassembles while showing full system.
Determine current group from last heading entering read line ~60% viewport, not autoplay. Reverse scroll matches states. Use original educational content; no private API data. Mobile can use in-flow illustration with grouped content, no occlusion.

## 8. Work transition: zoom into a real glyph
Dedicated tall transition (~180–230vh combined stage and travel initially) with sticky viewport stage. A massive short word WORK (or user-specific word) appears on deep ground. As user scrolls, exponentially scale and translate around a point *inside a solid glyph stroke*, so the stroke covers the entire viewport. Smoothly swap underlying scene tone only when front is fully covered, then release to first work card.
- Wait for correct font metrics to measure. Canvas 2D fillText with controlled transform or SVG path can do this. Inspect sample location inside original typography; no holes in final frame.
- Map progress p to scale exp(log(finalScale) * p^power), position selected interior point towards viewport center. The reference zoom targets inside K, around 46×; calculate for actual word and size, don't hardcode blind values.
- Coordinate nav tone near coverage; release overlay after new section visible. Resize recomputes geometry. Reverse scroll should return without white flash.
- Reduced-motion branch normal large section heading, no empty scrolling distance. Verify at mobile, tablet, wide desktop. This is not ordinary fade or a pre-rendered video.

## 9. Project card stack: physical sheets
CSS sticky top offsets yield thin old-card edges. Desktop space allows cards approx 75–85vh or natural height when longer. Keep actions and text visible. Each project card old-to-next scroll tween: scale around .93, rotateX modest -5°, shade old card 0.35–0.42, transform-origin top center; incoming card rises over it. Reference offsets ~98px + 13px/index are calibration only. Perspective container; assign project colors and active scene tint. Old cards must not intercept clicks from beneath new cards; preserve logical document and keyboard path.
Card structure: large title/category top; information and action left, actual project visual right. Choose distinct matching palettes. Media: optimized own screenshot, muted short clip with poster/play control, or genuine functional mini-demo. Never autoplay audio; only active media plays; image strip motion stops offscreen. Support detail links and actual content. Keep lower secondary work list restrained. Reverse scroll restores angles; last card releases smoothly. On mobile/short viewport normal vertical cards, no sticky clipping. Reduced-motion switch disables tilting and animation but content remains.

## 10. Secondary moments and finish
More work rows: hover/focus thumbnail or gentle slide only, labels/URLs real. Education/experience: modest hierarchy, logically meaningful years, no fictitious claims. Contact uses real accessible sentence inputs/selects and optional note; CTA constructs encoded message for visitor to choose/send. Add meaningful button fill from bottom and small focus/active feedback. Footer oversized name/brand violet-metal gradient grows from terrain; optional word mask in shader lifts letters. Keep links above legible and don't clip content. Entire choreography must feel connected: one transition climax at a time.

## 11. Source and documentation
Observed mechanisms: [wall](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/loader-scene.ts), [shared timing](https://github.com/makariosfaiz123/portfolio/blob/main/lib/stage.ts), [portrait](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/portrait.ts), [Hero](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/Hero.tsx), [terrain](https://github.com/makariosfaiz123/portfolio/blob/main/components/land.ts), [lighting text](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/LitText.tsx), [skills state](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/Layers.tsx), [Work transition](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/WorkTurn.tsx), [card stack](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/Stack.tsx).
Primary documentation: [GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/), [WebGL2](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext), [IntersectionObserver](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API). Inspect mechanism, independently implement original equivalents. The reference code/assets are not bundled.
