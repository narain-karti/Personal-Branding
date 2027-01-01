# Visual, Brand, Safe-Zone & Storyboard System (`@narain_karti` V11.5)

## 1. Locked Brand Palette — **Marble & Copper**

Extracted directly from `speaker_v6_graded.mp4` (`deep_shadows #17130C 31.9%`, `cool_slate_wall #586669 22.1%`, `wall_left_marble #6B7E81`, `skin_mid_cheek #BC713E`, `silver_neutral_vein #BEB5AE`, `turtleneck #1F1C14`). **Never mix random SaaS blue/purple palettes into a single reel.**

| Role | Hex | Usage |
| --- | --- | --- |
| **Espresso Ink** | `#1A1611` | Hard comic borders, shadows, dark monitor bezel, typography on parchment |
| **Deep Marble Slate** | `#1B2122` / `#1D2526` / `#252D2E` | Night dossier / blueprint / anime / desk surfaces |
| **Verdigris Petrol Teal** | `#3E7A82` / `#6DA1A7` / `#96C0C4` | Primary brand accent, cleared states, monitor rim, teal shadows |
| **Warm Parchment / Ivory** | `#EFE9DF` / `#F7F3EC` / `#E1D7C8` | Paper cards, comic plates, behind-head text, default captions |
| **Antique Brass** | `#D49642` | Secondary highlight, neural beams, key italic words, sunbursts |
| **Kiln Rust** | `#C25536` | Alerts, suspected states, rubber stamps, negative strike-throughs |

## 2. Typography Rules

Bundled fonts in `reel_04_project/assets/fonts/`: `Archivo.ttf`, `Fraunces.ttf`, `Geist.ttf`, `GeistMono.ttf`, `InstrumentSans.ttf`, `InstrumentSerif.ttf`, `Inter.ttf`.

- **Behind-head punch words (close-ups):** ONE formal bold modern sans (`Archivo 900`, uppercase, `#F7F3EC` ivory + `6px 6px 0 rgba(62,122,130,0.68)` petrol-teal shadow). Position at `top: 124–138 px`, sizes `132–188 px` so flanking letters stay legible around the curls.
- **Default centered lower captions:** Bold sans (`Archivo` / `Geist`) + italic serif punch accent (`InstrumentSerif` / `Fraunces`). **Never** place subtitles top-left, **never** rotate 4 fonts per phrase, **never** drop unread words below `0.78` opacity, and **never** show lower captions simultaneously with a behind-head hero headline.
- **On light split panels (e.g., white browser/Amazon UI):** Switch caption color to `#0F172A` bold, `filter: none`, zero hazy fade.
- **Monospace (`GeistMono`):** Used strictly for data chips, dossier IDs, URL bars, and stamp sub-labels — keep readable (`>= 16 px` on mobile).

## 3. Instagram Reels `3:4` Grid & UI Safe Zones (`1080×1920`)

| Zone | Coordinates (`px`) | Rule |
| --- | --- | --- |
| Full Canvas | `x: 0–1080`, `y: 0–1920` (`9:16`) | Backgrounds, borders, textures fill edge-to-edge. |
| **3:4 Profile Grid Crop** | **`y: 240–1680`** (`1080×1440`) | Target **`y: 256–1660`** for all chips, headers, badges, verdicts, bars, tickets, and CTA cards. |
| Side Gutters | `x: 0–55`, `x: 1015–1080` | Keep readable text and characters inside **`x: 64–1004`**. |
| **Bottom-Right UI Icon Rail** | **`x: 910–1080`, `y: 1170–1680`** | Heart / Comment / Share icons overlap here during playback. Keep all lower text, right-hand bots, bars, and plaques at **`x <= 905`**. |

*(Close-up behind-head words stay at `top: 124–138 px` for 9:16 playback; always select a full-screen graphic frame for the `3:4` profile grid cover thumbnail.)*

## 4. Layering, Clipping & Transition Laws

- **Hard stage clip inside framed scenes:** Static border frame (`.b5-frame`, `.bp-sheet-border`, `.hd-frame`) at `z-index: 28` **outside** an `overflow: hidden` stage box (`inset: 36–40px`) containing the GSAP-animated camera world (`inset: -36px` to `-40px`). Zero zoom, pan, sunburst, or robot ever crosses a border.
- **Transitions above captions:** `#transitions-layer` MUST be `z-index: 48` (above `#captions-layer` `z-index: 42`).
- **Transition palette rotation (never repeat back-to-back):**
  1. Swipe-down shutter + slam bar (`split_in`, `0.36–0.38 s`)
  2. Expanding iris circle clip-path + glowing rim ring (`0.42–0.44 s`)
  3. Twin split paper/teal curtains peeling open (`0.38–0.40 s`)
  4. Horizontal sweep bar (`0.32–0.34 s`)
  5. 3-blade skewed vertical shutter slam (`0.42 s`, `0.06 s` stagger)
  6. Portal zoom ring (`0.38–0.46 s`)
- **Boundary captions:** Trim exiting caption `0.03–0.05 s` BEFORE transition starts; delay entering caption until `>= 0.02 s` after curtain/slam clears; suppress micro-captions (`< 0.40 s`) stranded dead inside a transition window.
- **Video duration cushion:** Extend split-screen `<video data-duration>` by `+0.14–0.18 s` past the exit cut so no black frame flashes right before transitions.

## 5. Five Reusable Storyboard Blueprints (`lemo-opuscar` Styles)

Adapt labels/sprites to ANY topic — keep the exact composition grammar:

1. **Suspicion → X-Ray Shock Reveal (`cel-anime-80s × comic-history`, ~3.4 s):**
   - *Act I (0.0–0.88 s):* Halftone slate wall, desk lamp cone, sticky notes, dossier header (`CASE #01 · ...` / `● SUSPECTED`), suspicious character sprite slides left with magnifying glass + pulsing target device on right + speech bubble.
   - *Act II (0.88–1.96 s):* Camera push `1.06×`, paranoia radial speedlines, flickering VU/status indicator, rhythmic ticks.
   - *Act III (at exact reveal word, e.g. `1.96 s`):* `0.04 s` white flash + camera shake + dual shockwave rings + brass sunburst + shattering wave shards + **hard swap** to shocked character sprite & X-Ray cutaway prop (`SWITCH: OFF ✓`, `0 BYTES`) + rubber stamp slam + header flips to `● CLEARED`!
2. **Blueprint Cyanotype Vault (`blueprint`, ~4.3 s):**
   - Dark slate drafting grid, rotating dashed brass circles, swinging vault doors unveiling the core thesis word, 4 leader-line exhibit cards (`EXHIBIT 01–04`, aligned inside `x: 78–896 px`) popping on spoken triggers, bottom brass stamp + drafting footer (`bottom: 268 px`).
3. **Real UI Proof Split Screens (`y: 248–710 px` top / centered speaker bottom):**
   - Mobile app clips: matte dark iPhone bezel (`240×462 px`, centered above `730 px` captions).
   - Desktop/browser clips: **matte Espresso (`#1A1611`) desktop monitor** (`936×416 px`, `#3E7A82` teal rim, webcam dot, dark tab bar with 3 dots + **dynamic URL text swap** matching video page changes, neck, weighted stand base).
4. **Comic History 2-Panel Storytelling (`comic-history`, ~9.7 s):**
   - *Panel 01:* Action stored/packed (merchant/user sprite + dashed cut box + `PACKED!` shout + plaque).
   - *Panel 02:* Payoff/exchange (`KA-CHING!` + 32 radiating bills/coins rendered strictly **behind** both characters and key badges!) → smooth 2-panel pull-back showing both panels side by side.
5. **Halftone Dossier + 3-Factory Assembly-Line (`halftone-dossier` ~7.4 s & `assembly-line-diagram` ~4.6 s):**
   - *Halftone Dossier:* `4→5→4` firing neural matrix (soft pan `x: ±22` so nothing clips) + true alpha-cutout hero object chamber + 3 articulated SVG worker bots (`SCOUT`, `CHIEF`, `ANALYST` at `x: 204/500/796 px` clear of UI rail) + stamp sized neatly in the gap above `CHIEF` + confidence bar at `bottom: 254 px` exposing all 3 bot labels.
   - *Assembly-Line Diagram:* 3 sawtooth external-source factories on left with rotating gears/puffs/hydraulic press → cubic Bezier S-pipes carrying data packets along true paths → master hub/landlord + glowing brain machine on right → final settle `scale: 0.86` with floating work-ticket bar at `bottom: 270 px`.

## 6. Hard-Won GSAP & Compositing Rules

- Put `tl.set(revealEls, {opacity:0}, sceneStart)` AND `immediateRender: false` AND explicit `opacity: 1` in **both** `fromVars` and `toVars` of every reveal `fromTo`.
- Wrap GSAP-animated SVG groups inside immutable `<g transform="translate(x, y)"><g id="anim">...</g></g>` + `svgOrigin: "0 0"` so GSAP never resets SVG positions.
- Never place executable JS inside a `<script src="...">` tag (browsers ignore it).
- Always inspect chroma-keyed PNGs for green fringe/halos and verify cutout objects have true alpha (zero gray/white boxes).
