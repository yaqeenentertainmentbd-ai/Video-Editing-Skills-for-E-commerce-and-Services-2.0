# Editing Workflows, Blueprints & QA Checklist

## 1. Universal Cut & Retention Pipeline

1. **Audio-first rough cut:** Cut dead air (`> 0.35s` fast reels / `> 0.55s` emotional/luxury), breaths that break momentum, false starts, throat clears, and "uh / um / mane / আসলে মানে" filler loops. Never chop mid-syllable on Bangla words—leave a `60–90ms` tail cushion around soft endings.
2. **J-cuts & L-cuts:** Lead B-roll audio or riser SFX **4–8 frames before** the visual cut (`J-cut`) so transitions feel seamless instead of robotic.
3. **Hook engineering (00:00–00:03):** Test the opening 3 seconds with the sound muted—a viewer must instantly understand *who this is for* and *what is at stake* from the frame + 2–5 bold headline words alone.
4. **Punch-in reframing:** On talking-head stretches longer than `4s`, alternate between `100%` (medium) and `112–118%` (tight crop, eyes on upper-third line) on sentence boundaries. Never slow-zoom past `125%` on 1080p footage without upscaling.
5. **Visual pattern interrupt every 2–4 seconds:** Rotate between: (a) talking head, (b) full-screen graphic/data card, (c) literal B-roll/product close-up, (d) behind-head hero word, (e) UI/phone mockup.

---

## 2. Vertical-Specific Storyboard Blueprints

### A. E-Commerce Physical Product Ad (`35–50s`, `9:16`)
1. `00:00–00:03` — **Problem/Curiosity Hook** (halo/glow + question + product visible in hand).
2. `00:03–00:12` — **Demo & Desirable Feature** (close-up B-roll showing lights/texture/result in action).
3. `00:12–00:24` — **Mechanism Zoom** (split 2-card PiP close-ups pointing at internal quality/ingredients + checklist card).
4. `00:24–00:36` — **Extreme Proof Test** (durability, load test, authentic seal, before/after—*only verified client claims*).
5. `00:36–00:45` — **Friction Removal + Offer CTA** (rechargeable/warranty/cod note + brand end card + `Inbox / Order Now`).

### B. Service / Agency Lead-Gen Ad (`20–60s`, `9:16`)
1. `00:00–00:04` — **Pain / Myth Callout** ("Good product alone ≠ sales" or "If prospects must meet you to get your value...").
2. `00:04–00:14` — **Why Common Approach Fails** (red warning pills, boosted-post mockup, wasted-cash visual metaphor).
3. `00:14–00:28` — **Your System / 3 Pillars** (glassmorphic 3-row card or connected flow nodes showing *exactly* how you deliver).
4. `00:28–00:40` — **Result / Math Shift** (isometric bar chart, real screenshot proof, or clean comparison).
5. `00:40–00:50` — **Single Frictionless CTA** (avatar DM pill `Comment "KEYWORD"` or WhatsApp badge—never give 3 competing CTAs).

### C. Local Home Services / SaaS Calculator VO Ad (`18–30s`, `9:16`)
1. `00:00–00:03` — **Geographic + Role Callout** (`"[City] homeowners, before you call a [service]..."`) over incoming phone-call screen.
2. `00:03–00:07` — **Wait-Time Friction** (real property B-roll + digital timer `01:00:00`).
3. `00:07–00:16` — **3-Step Interactive UI Walkthrough** (floating phone screen: Type → Option → Instant Price Card).
4. `00:16–00:20` — **Outcome B-Roll + Action Pill** (finished patio/job + `"Tap Below"`).

### D. Study Abroad / Consultancy / Course Launch (`35–50s`, `9:16`)
1. `00:00–00:04` — **Big Stat / Fear Hook** (`"99% choose the wrong..."` + 2x2 photo grid).
2. `00:04–00:14` — **Stakes Visual** (map route animation + fanned currency/wasted-tuition visual).
3. `00:14–00:28` — **2–3 Common Mistakes** (floating price-tag badge, icon pills, short clean phrases).
4. `00:28–00:38` — **Aspirational Future + Support** (architectural wireframe / avatar support hub / blueprint node card).
5. `00:38–00:45` — **Comment/Inbox CTA** (`Comment "OG"` or `"Inbox us"`).

### E. Real Estate Listing / Investor (`20–40s`, `9:16`)
- **Luxury Listing:** Airy room-by-room walk-and-talk, editorial serif/sans captions, floating photo cards, calm close (`"Let's talk"`).
- **Investor Authority:** Bold blueprint hook → behind-head volume proof (`50+ properties`) → team/deal B-roll → `"Follow for more free game"`.

### F. Horizontal Agency Pitch (`16:9`, `45–60s`)
- Keep speaker positioned left-of-center or bottom-center during UI reveals so fanned 3D website mockups have generous breathing room.
- Anchor tech-stack badges (`WordPress`, `Elementor`, `SEO`) in clean evenly spaced horizontal rows rather than vertical stacks.

---

## 3. After Effects & NLE Motion Conventions

Reference tooling patterns observed in professional Bangla commercial workflows:
- **Motion easing:** Never leave keyframes Linear! Use strong `Easy Ease` / Graph Editor deceleration (`Speed: 0% → 80–90% Influence` on arrival) so cards feel snappy and expensive, never floaty.
- **Pop-in preset (`BOUNC'R` / expression feel):** Scale `0% → 108% → 100%` over `6–9` frames at `30fps` for small badges and PiP zoom cards.
- **Transition pack discipline:** Stick to 2–3 signature transitions per reel (e.g., directional motion-blur whip, radial zoom-blur cut, smooth matte wipe). Avoid random spinning/star wipes.
- **Pre-comp hygiene:** Separate `[BG]`, `[Subject Cutout]`, `[Behind-Head Hero Text]`, `[B-Roll / UI Cards]`, `[Front Captions]`, and `[Adjustment / Color Grade]` into clearly labeled layers.
- **Motion Blur:** Enable shutter blur (`180°`) on fast whips, flying cash/objects, and kinetic headline pushes.

---

## 4. Subject Cutout ("Words Behind Head") Checklist

Ask the user before running local background-removal downloads or heavy rotoscoping:
1. Ensure strong edge separation (contrast between hair/shoulders and background).
2. Stack layers strictly: `Original Video` → `Giant Hero Word (1–3 words)` → `Subject Cutout Layer`.
3. Keep `25–45%` of the hero word readable—never bury an entire word behind the torso!
4. Feather mask edge by `0.5–1.5px` + subtle edge decontamination so hair doesn't halo on dark crimson/black or bright mint backdrops.

---

## 5. AI Image Prompt Formula (When B-Roll / 3D Metaphors Are Missing)

Write crisp copy-paste prompts for Gemini or ChatGPT image generation so the user can drop results straight into their editor:

> `[Subject/3D metaphor], [material & finish], isolated on [solid background matching style palette OR matching studio lighting], [camera angle & lens], clean commercial ad aesthetic, high detail, NO text, NO letters, NO watermarks, aspect ratio [9:16 or 1:1].`

*Example (Crimson Studio Strategy):*
`Minimal matte black chess king piece glowing subtly with deep crimson rim light from behind, centered on a smooth radial dark burgundy-to-black studio background (#3D0508 to #0A0203), macro commercial product shot, dramatic shadow, NO text, 9:16.`

---

## 6. Final Pre-Delivery QA Checklist

- [ ] **Aspect & Resolution:** Matches target (`1080x1920`, `1920x1080`, `1080x1350`, or `1080x1440`), `30fps` or `60fps` consistent, `yuv420p` H.264 MP4.
- [ ] **Safe Zones:** Zero hero text, logos, or CTAs blocked by Reels/TikTok/Shorts top icons or bottom caption/share bar.
- [ ] **Bangla Spelling & Conjuncts:** Manually verified every যুক্তবর্ণ (no broken glyphs/detached kar signs from unsupported renderers!).
- [ ] **Proof Accuracy:** Prices, phone numbers, URLs, guarantees, and test stats match user-supplied facts verbatim.
- [ ] **Before/After Tag Check:** If making a split comparison reel, double-check that `Before` sits over the raw clip and `After` sits over the edited clip.
- [ ] **Audio Check:** Integrated loudness ~`-14 LUFS`, peak `<= -1.0 dBTP`, zero clipping, dialogue crisp over SFX/music.
- [ ] **First 3 Seconds Test:** Muted autoplay test confirms instant visual hook + readable headline.
- [ ] **Original Untouched:** Raw source file remains unmodified on disk.
