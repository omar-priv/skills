# Visual specification and shot-by-shot storyboard

Use this when creating a page layout, defining design tokens or auditing against the supplied Makarios-style video. The visual target is a cinematic developer portfolio: crisp editorial typography, a recognizable cutout portrait, dark and pale topographic surfaces, a precise metallic monogram, clear real work, and sparse navigation. The timing marks below are observations from the supplied recording of approximately 59 seconds, not playback durations to impose on the website.

## 1. Shot-by-shot reference: what should actually happen

| Video time (approx.) | Observable sequence | Implementation intent |
|---|---|---|
| 0–2s | Browser navigates from its home screen; this is outside the portfolio | Do not recreate the browser UI or wallpaper. Start the actual site with its wall. |
| 3–5s | Dark graphite rectangular grid fills the viewport, inclined slightly in perspective; purple light behind it | Physical-looking tile wall, edge lighting, a camera move; keep the skip control visible. |
| 5–7s | Small metallic blocks protrude to form the monogram, appearing in a directional wave | Align a custom logo to a grid; face normals, shadows and depth sell the effect, not a simple typography fade. |
| 7–9s | Wall opens and the underlying portrait/title appears | Coordinate intro and hero on one clock; reveal physically through gaps, not a blank frame or reload. |
| 9–15s | Huge name, centered cutout on pale terrain, bottom corner copy and buttons; a glowing metallic reveal follows the pointer | Layer a plain portrait and aligned alternate texture. Text and image respond to the same eased pointer; preserve contrast. |
| 15–24s | User changes theme from silver/paper to violet/night; the luminous effect moves across face, arm and letters | Distinguish theme from scroll tone; use a circular color transition from the button. Theme does not alter the document geometry. |
| 24–28s | Hero scrolls away to dark About surface; large paragraph gradually lights up | Word-by-word luminance linked to actual document position, not new-sentence typing. |
| 28–34s | Skills move down on left, right stage stays in view. A web interface, API panel and data panel separate, tilt and recombine | CSS perspective and sticky stage with state from active skill; useful content, not floating arbitrary cubes. |
| 34–38s | A large word fills view and transitions into pale project section | A pinned/sticky transition zooms into solid glyph area until the new section tone takes over. |
| 39–41s | LEX card on lavender scenery with its actual interactive example | One large near-full-view project surface, title prominent, media mostly on right. |
| 42–44s | Turquoise Hoodis3D card rises above the first; previous card remains visible as a top edge | Scroll-coupled sticky deck; predecessor shrinks, tilts, shades. |
| 45–47s | Dark MakBook card takes over; visual is a real project recording | Each project has its own palette and large meaningful media. |
| 48–50s | Green e-commerce card; project stack yields naturally to secondary list | Release sticky state cleanly; no awkward blank viewport or clipped buttons. |
| 51–54s | Secondary work as restrained text rows and thumbnails, then Education cards | Reduce decoration after main work. Clear typography, meaningful timeline blocks. |
| 55–59s | Dark contact region, sentence-like form and link rows; giant violet name at the footer, integrated into terrain | Actionable contact, concise options, striking closing type that belongs to the same visual world. |

The supplied recording includes actual mouse gestures and scrolling, not a sequence of forced scenes. Preserve reverse scrolling and direct navigation. The user should control the pace.

## 2. Design tokens

Reference palette families (observed from code and video). Treat these as a starting calibration rather than brand requirements; use the user's palette if provided. Adjust contrast and the alternate global theme consistently.

| Role | Pale terrain | Night terrain | Global dark (pale-band alternative) |
|---|---|---|---|
| Surface | #E6E3F0 | #0F0C1B | #1A1430 |
| Main text | #17141F | #F3F1FA | #F3F1FA |
| Muted text | #4F495F | #B3ADC6 | #BBB4D1 |
| Hairline | #B9B3CD | #3A3450 | #463C69 |
| Accent | #5A2FD8 | #B59DFF | #B59DFF |
| Readable panel | #F6F4FB | #1C1730 | #251C42 |

Color logic: global light/dark is a user preference; *paper/night* is a page-section tone. Under light mode the page moves pale → night → pale → night. In dark mode, the "paper" band becomes a richer purple, not blinding white. Keep all component colors derived from section tokens. Hero has a centered studio light and terrain beneath it. Projects temporarily tint the scenery, rather than swapping the entire body to random colors. Buildable assets should employ subtle local material highlights and avoid the neon-everywhere cliché.

Typography: original site reports Hubot Sans for display and DINish for body, with SIL OFL fonts. Select an appropriate licensed geometric display font with generous width (e.g. Hubot Sans) and a restrained everyday body font (e.g. DIN-inspired). For Arabic use an actual Arabic family like IBM Plex Sans Arabic or Noto Sans Arabic; match perceived weight, do not apply English tight letter-spacing blindly to connected Arabic characters. Verify licenses before bundling. Avoid generic Inter-only look if it fails the reference. A real H1 exists independent of animated visual duplicates; decorative repetitions aria-hidden.

Suggested reference scale at 1440px: display hero ~100–150px depending viewport and name, section headings ~50–72px, project names ~76–96px, body 17–18px, role/metadata 14–16px, lead statements 20–22px or larger About. Use responsive clamp and measured long names, not a fixed 160px that clips. Display line-height close to 1, letter spacing approximately -0.04em to -0.055em for Latin, medium-heavy display weight. Comfortable paragraph line-height ~1.5–1.65. Keep story statements 30–65 characters per line where practical.

Gutters ~20px mobile to 70–80px wide desktop, a wide content max around 1280–1300px. Major section spacing 90–180px, scaled by viewport. Tight vertical relationships inside sections, generous separation between them. Buttons deliberately use two styles: primary solid pill and quiet outlined secondary; ~48–54px tall on desktop and at least 44px useful touch height, with accessible focus. The highlight can rise from below like filling a material; no incessant bouncing.

## 3. Page composition

### Navigation (persistent visual anchor)
- At top of Hero, restrained logo left, centered short section anchors, theme button and project CTA right. Logo is an original monogram (the same geometry as intro if feasible) with small brand name.
- During scrolling, compact floating centered capsule; translucent tinted material with subtle border/backdrop blur, no giant opaque header.
- Active anchor highlights with small violet pill/indicator; update according to actual anchor visibility and soft tone. Maintain contrast in both backgrounds and project palettes. Align top padding and scroll margin so anchor jump doesn't hide headings. Mobile: use compact clear navigation or accessible menu, not tiny squeezed links.
- Logo home/Top, About, Skills, Work, Education/Experience, Contact. Build with actual anchor targets and unique accessible names. Don't hide contact CTA on hover.

### Hero (viewport composition)
Height approximately one viewport, minimum enough for actual content. Center a transparent upper-body portrait, bottom anchored, around 75–86% of viewport height on desktop. Name to both sides near eye/upper head line, in large bold letterforms, not in a conventional boxed hero. The name partly sits behind the silhouette; avoid letting letters cover the eyes. Role label near surname; short 1–3 sentence pitch in bottom left, two actions bottom right. CSS Grid or calibrated absolute positioning may achieve it, but measure longest text and available head clearance. Use overflow clipping locally, not globally hiding layout errors.

Schematic (wide):
```
  logo                  About Skills Work Education           theme  [Start]
        FIRST NAME        [head overlaps]      LAST NAME
                               face
                             / torso \
  short factual pitch       /         \        [See work]
                                                 Download CV
```
On mobile, shift layout to a readable stacked arrangement: title above or partially behind portrait, portrait stable and clear, role and CTA immediately below; avoid clipping the name or fitting into two narrow strips. Use 100svh with ordinary min-height fallback. All meaningful text remains real HTML.

### About
Start as a deep-purple region with terrain visible. A big editorial statement reveals by word as user scrolls. Place factual details below in a low-key two/four-column or responsive list with small labels. Use exactly the user’s meaningful facts (e.g. role, education, languages, what they want to build). Include a relevant action, not generic marketing. Do not claim qualifications beyond supplied evidence.

### Skills
Large heading, columns roughly 5:7 with gap ~32–80px; list of skill categories in left column, each with brief explanation and compact badges, right sticky isometric layered illustration. Each category occupies enough scroll distance for the visual move. Use actual stages: front-end UI, API, storage and tools. If site is for a photographer or shop, adapt layers to meaningful subject, not arbitrary developer skill tags. See motion reference for state table.
On mobile use the diagram once and plain readable categories underneath, or a small in-flow animated visual; sticky full-screen and 3D rotations should relax.

### Work turn and featured deck
The word WORK or a brand-specific short word is an independent big typographic pause that zooms into its filled stroke. The next surface inherits the final color. Project cards are not thumb grids. A typical desktop card uses horizontal header (large project title and category), lower 4:9 information/media split, rounded ~20–26px edges, browser/product image fills the media column. It should look like a large presentation surface, not a generic pricing card. Set each card's CSS custom properties for background, ink, muted text, accent, scene tint. Dark plum for one, attainable pale aqua/blue for another, black for a device project, green for a storefront, subject to real artwork. Every project has a title, honest one-sentence problem/result, technologies if relevant, primary details/demo link and legitimate code link if public.

Images or silent short clips need matching poster images, lazy loading, real accessible alt. Do not embed the supplied reference video as the website itself. Use the user's own project recordings. A dashboard preview can be a real miniature interaction if the user requests it; do not show fake live metrics. Additional work: understated text rows with title, short description and small preview; no extra stacked motion that exhausts the reader.

### Education/experience and real proof
Use a few wide cards or rows with concise dates, title, place, verified accomplishment. Segment timeline into meaningful years or learning stages if known. Avoid decorative timeline bars that pretend to quantify skill. Certificates only if actually held, linked to proof only if allowed. Keep visual movement calmer than hero/project section.

### Contact and footer
Return to night terrain. Large "Start a project" (or localized equivalent), left sentence form with inline accessible name field, service and timeframe selects, optional note; right real contact channels. Main button opens prefilled WhatsApp or the chosen communication method with user consent, secondary mail link if available, optional copy contact. No fake submissions or hidden tracking. If contact fields unavailable, use a neutral placeholder label and avoid claiming it sends.
End with oversized user name/brand near full width in violet/metallic gradient integrated into terrain; keep legal/footer links above or accessible. Avoid letting decorative type spill off-screen on phone. The final result should feel like a single series of crafted scenes, not a bundle of unrelated templates.

## 4. Original source notes

The reference repository describes Next.js, TypeScript, GSAP and custom WebGL2, not necessarily Three.js for the portfolio itself. Its project demos may separately use Three.js. The visible portfolio's own source uses explicit component boundaries: Loader, Hero, About, Skills, WorkTurn, Projects, Education, Contact. Use these architectural concepts without copying implementation, assets or identity.
- [Reference repository](https://github.com/makariosfaiz123/portfolio)
- [Design tokens](https://github.com/makariosfaiz123/portfolio/blob/main/app/globals.css)
- [Hero styles](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/Hero.module.css)
- [Project styles](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/Projects.module.css)
- [Skills styles](https://github.com/makariosfaiz123/portfolio/blob/main/components/home/Skills.module.css)

A public repo is evidence of how the author built the page, not by itself authorization for redistribution. Confirm license for any component you intend to copy; this skill deliberately teaches fresh implementations.
