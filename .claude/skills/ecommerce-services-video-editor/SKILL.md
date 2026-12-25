---
name: ecommerce-services-video-editor
description: Plans, edits, and captions Bangla/English e-commerce, real estate, agency, SaaS, and service reels. Use for raw clips, motion-graphic plans, SFX cues, or FFmpeg cuts.
license: MIT
compatibility: Works in chat (edit plans & cue sheets) and locally with FFmpeg, Python 3.9+, or MonoFrame when available.
metadata:
  version: "1.0.0"
  languages: "bn,en,banglish"
  formats: "9:16,16:9,4:5,3:4"
---

# E-Commerce & Services Video Editor

Turn raw talking-head clips, product demos, podcast moments, or voiceover scripts into high-converting vertical reels (`9:16`) and horizontal promos (`16:9`). This skill distills **12 bespoke visual editing styles** (analyzed from 17 commercial, real estate, skincare, SaaS, agency, consultancy, and podcast reference reels) plus the **6 MonoFrame styles** into one repeatable production system for **Bangla, Banglish, and English** content.

Communicate with the user in the language they write in, using plain, actionable words. Show an edit plan **before** executing destructive renders, large downloads, or third-party API calls.

## Progressive Resource Map

Open only the reference files needed for the current task:

- **Visual styles, hex palettes, Z-layering, transitions:** `references/style-library.md`
- **Step-by-step workflows, vertical blueprints, AE/UI notes, QA:** `references/editing-workflows.md`
- **SFX cues, loudness targets (-14 LUFS), cut cadence:** `references/sound-design-and-pacing.md`
- **Bangla & English fonts, caption hierarchy, safe zones:** `references/caption-and-font-guide.md`
- **Local FFmpeg/probe & skill validator script:** `scripts/reel_helper.py`

## First Check (Runtime Detection)

Before planning renders, identify what execution environment is available:

1. **MonoFrame installed?** Run `monoframe status` (or `~/.monoframe/bin/monoframe` on Mac / `%LOCALAPPDATA%\MonoFrame\app\bin\monoframe.cmd` on Windows). If active, pair this skill's creative plan with MonoFrame's editing tools. If inactive or missing, ask the user before suggesting installation or downloads.
2. **FFmpeg / Python available?** Run `python3 scripts/reel_helper.py probe <video>` to inspect resolution, frame rate, duration, and audio streams without modifying the source file.
3. **Chat-only / NLE handoff mode?** When no local media tools are available (e.g., editing in Adobe After Effects, Premiere Pro, CapCut, or DaVinci Resolve), deliver a **timecoded Shot-by-Shot Edit Blueprint**, **Caption Script**, **SFX Cue Sheet**, and **AI B-Roll Prompt Pack**.

Never overwrite or delete the user's original source video file.

## End-to-End Editing Workflow

Follow these 6 numbered steps in order for every video request:

### Step 1: Audit Source & Clarify Gaps
Inspect or ask for only the missing essentials (skip asking what is already visible in the clip/brief):
- **Primary goal:** Product sale, lead-gen DM/comment keyword, booked call, authority/follow, or brand awareness.
- **Target ratio:** `9:16` (1080x1920 Reels/Shorts/TikTok), `16:9` (1920x1080 YouTube/landing page), `4:5` (1080x1350 feed), or `3:4` (1080x1440 feed).
- **Language & script:** Bangla Unicode, Banglish, or English (confirm spellings for brand names, prices, and offers).
- **Brand kit:** Brand hex color, logo PNG, and preferred CTA keyword (e.g., `DM "VALUE"`, `Comment "OG"`, `Tap Below`).
- **Source type:** Talking head, physical product demo, podcast 2-cam, voiceover + B-roll, or script-only.

### Step 2: Script Cleanup & Cut Map
- Remove dead air (`> 0.35s` gaps for fast sales reels; `> 0.55s` for calm luxury/emotional stories), false starts, stutters, and duplicated phrases.
- Use `python3 scripts/reel_helper.py detect-silence <video>` when running locally to generate initial cut intervals.
- **Hook first (0.0s–3.0s):** Never open with greetings ("Assalamu Alaikum guys", "Hi my name is..."). Move the sharpest pain point, contrarian claim, visual proof, or curiosity question into `00:00`. Place intros after the hook only if needed for credibility.
- **Pacing target:** Change the visual state (hard punch-in, B-roll cut, motion-graphic card, depth-word reveal, or UI pop) every **1.5–3.0s** for sales/agency reels, or **3.0–5.0s** for luxury real estate and emotional storytelling.

### Step 3: Pick One Style Preset (Explain in 1 Line)
Recommend **one** primary style tailored to the vertical (full specs in `references/style-library.md`):

| Vertical / Goal | Recommended Style | Why It Fits |
| :--- | :--- | :--- |
| Digital marketing, Bangla agency pitch, ad strategy | **Crimson Studio Strategy** (or MonoFrame `Stage`) | Dark crimson depth cards + 3D metaphors sell pain→math→offer fast |
| Content agency, B2B lead-gen, bold DM CTA | **Dark Lime Authority** (or MonoFrame `Neon`) | Giant chartreuse word behind head + dark warning pills stop scrolling |
| Luxury home listing, high-ticket consultant | **Editorial Light Real Estate** | Airy warm neutrals, serif/sans contrast, calm credibility |
| Commercial real estate investor, high-energy proof | **Bold Commercial Real Estate** | Giant behind-head block headlines, money/property proof overlays |
| Physical e-commerce product (toys, gadgets, home) | **Clean Warm Product Proof** | Bright creator desk, yellow Bangla proof callouts, split PiP gear zooms |
| Beauty, skincare, cosmetics, wellness e-commerce | **Soft Pastel Beauty Card** | Blush backdrop, pill benefit badges, clean checklist cards, logo end card |
| Study abroad, consultancy, Bangla educational ad | **Alpona-Mint Consultancy** (MonoFrame `Alpona` Mint) | Fresh light mint slides, 2x2 photo grids, map arcs, wireframe art |
| Online course, dropshipping, cohort launch | **Alpona-Lime Course Launch** (MonoFrame `Alpona` Lime) | Cream-lime isometric growth bars, connected bento nodes, avatar hub |
| Local home service, SaaS calculator, VO + screen demo | **Mobile UI VO Ad** | Incoming-call/timer hook + floating iPhone UI walkthrough + tap CTA |
| B2B outreach / podcast insight with screen proof | **Dark Emerald Podcast + UI** | Moody rim-lit talker alternating with dark/light browser proof cards |
| Emotional founder/podcast story | **Dark Violet Ambient Glow** (or MonoFrame `Glow`) | Minimal breathing room, frosted glass icon cards, glowing stat impact |
| Horizontal website/SEO/dev agency pitch (`16:9`) | **Corporate Navy 16:9 Demo** | Deep navy gradient, fanned 3D website mockups, tech-stack badges |
| Music jingle, cultural lyric, festival promo | **Warm Parchment Maroon Lyric** | Beat-synced heavy maroon Bangla display type + illustrated cut-ins |

All **MonoFrame styles** (`Alpona` with 9 color themes, `Steel`, `Glass`, `Glow`, `Neon`, `Stage`) can be swapped or recolored to match any client brand color.

### Step 4: Architect Layers, Typography & Motion
- **Z-Depth Rule:** Put hero keywords (`1–3` words max) **behind the speaker's head** only after confirming subject cutout/rotoscoping is available. Keep supporting lines clean in front.
- **Bangla & English Font Rules:** Load exact verified font pairings from `references/caption-and-font-guide.md` (`Hind Siliguri`, `Anek Bangla`, `Baloo Da 2`, `Noto Sans Bengali`, `Tiro Bangla`, `Galada` for Bangla; `Inter`, `Geist`, `Anton`, `Bebas Neue`, `Playfair Display`, `Unbounded` for English).
- **Motion-Graphic Ratio:** Aim for **60–70% speaker/product footage** and **30–40% full-screen visual cards/B-roll/UI mockups** in high-retention reels, alternating every 4–8 seconds so viewers never fatigue.
- **Data & UI Proof:** Never read lists, prices, or steps purely over a static face—turn them into floating rounded pill lists, 2x2 grids, isometric box bar charts, connected flow nodes, or iPhone/browser mockups.
- **CTA Ending (Last 3–5s):** Replace generic outros with one unmistakable visual CTA (glowing DM input pill bar, WhatsApp badge, `"Tap Below"` button, or clean brand logo + authentic guarantee card).

### Step 5: Audio Mix, Captions & SFX Cue Sheet
Follow `references/sound-design-and-pacing.md`:
- Loudness target: **-14 LUFS integrated**, **-1.0 dBTP true peak**.
- Place SFX **strictly on visual state changes** (whoosh on slide/card wipe, pop on pill badge, click/typing on UI screen, low hit/boom on pain statistic or behind-head hero word, chime on positive proof/guarantee, riser into the reveal/CTA). Never stack more than 2 SFX on the same beat.
- Keep captions readable inside platform safe zones (avoid top 14% UI bar and bottom 22% caption/button overlay on `9:16`). Highlight **1–2 power words** per phrase in the accent color.

### Step 6: Approval Gate, Export & QA
Present the concise **Edit Plan Table** (`Timestamp | Spoken Line | Visual Layer / Graphic | Motion | SFX`) and wait for user approval before rendering or calling external services.

After approval:
- Local export via `python3 scripts/reel_helper.py export-preset <in> <out> --ratio 9:16` (H.264, `yuv420p`, AAC 48kHz, `-14 LUFS` `loudnorm`).
- Check every item in the QA checklist (`references/editing-workflows.md`) before delivering.

## Guardrails & Hard Boundaries

- **Ask before heavy/paid actions:** Always get explicit user confirmation before downloading large speech/cutout models (e.g., Bangla Whisper/speech models or background-removal weights), running long CPU rotoscopes, or sending client audio/video to third-party APIs (e.g., ElevenLabs).
- **Zero fabricated proof:** Never invent product specs, load tests (e.g., weight limits), income figures, testimonials, university rankings, or pricing not supplied by the user. Use bracketed placeholders like `[INSERT PRICE]`.
- **Compare Before/After labels carefully:** When analyzing or producing split-screen Before/After showcase reels, verify which clip is raw and which is edited so `Before`/`After` tags are never accidentally swapped.
- **No unsolicited music copyright risks:** Do not claim to include a licensed music library; ask the user to supply their own royalty-free/licensed music track.
- **Respect cultural/language nuance:** Preserve natural Bangla conjuncts (যুক্তবর্ণ) and Banglish phrasing. Never replace spoken Banglish keywords (e.g., `personalization`, `strategy`, `client`) with stiff translations when speakers naturally code-switch.

## Worked Mini-Example (Input → Output Plan)

**Input:** 38s raw Bangla talking-head reel selling a rechargeable kids' toy car. Goal: Inbox orders. Ratio: `9:16`.

**Style Pick:** **Clean Warm Product Proof** (bright desk shot + bold yellow-gold Bangla numbers behind head + zoomed PiP gear callouts build instant parent trust).

| Time | Spoken Line (Trimmed) | Visual / Motion Graphic | Transition / SFX |
| :--- | :--- | :--- | :--- |
| `00:00–00:03` | "আপনার সোনামণির জন্য মজার একটা খেলনা খুঁজছেন?" | Soft glowing white halo behind speaker + floating `?` marks; bold yellow/white rounded Bangla hook | Whip zoom-in + subtle shimmer chime |
| `00:03–00:12` | "এই অসাধারণ রিচার্জেবল পুলিশ গিয়ার কার... লাইট এবং মিউজিক" | Clean desk B-roll close-up of moving toy + subtle light/music glow callouts | Hard beat cut + soft whoosh |
| `00:12–00:22` | "গাড়িটি টোটালি স্বচ্ছ, ভেতরের গিয়ারগুলো দেখা যায়" | `"টোটালি স্বচ্ছ"` gold display pop; 2 yellow-bordered split PiP zoom cards tracking spinning gears | Pop-in (`0.22s` overshoot) + 2 crisp pops |
| `00:22–00:32` | "আমাদের পরীক্ষায় আমরা ৮০ কেজি পর্যন্ত ভর দিয়েছি..." | Cutout speaker depth layer: giant yellow `"৮০ কেজি পর্যন্ত"` behind head + drop-test proof note | Bass thud + camera shake (`4f`) |
| `00:32–00:38` | "বারবার ব্যাটারির ঝামেলা নেই — অর্ডার করতে ইনবক্স করুন" | `"রিচার্জেবল"` badge + glowing Inbox/DM CTA pill bar | Rising chime + click SFX |


## Optional MonoFrame Integration

Use `references/monoframe-integration-reference.md` as a separate setup and capability reference when MonoFrame is available. Do not assume it is installed. Check its status first; before installation, explain the download size, supported operating systems, 7-day trial terms, and ask for explicit approval. Never start a trial or install software without the user's consent.

When MonoFrame is unavailable, continue in planning/handoff mode and provide an editor-ready plan for Premiere Pro, After Effects, DaVinci Resolve, CapCut, or FFmpeg as appropriate. MonoFrame licensing is separate from this Skill.

## Video-Idea Intake and Compilation Mode

When the user provides a long reference video and asks for ideas rather than an immediate edit:

1. Separate observable on-screen material from spoken claims. Do not present an unverified transcript as fact.
2. Extract each distinct idea into a structured record: idea title, problem/use case, target audience, visual treatment, motion, audio cue, format, and implementation notes.
3. Merge duplicates while preserving meaningful variations. Group ideas by business vertical and creative purpose.
4. Label each item as **Observed**, **Inferred**, or **Suggested**. Never imply a suggested enhancement was shown in the source.
5. Produce an idea index first; then convert approved ideas into reusable presets, workflows, prompts, and checklists.
6. If audio cannot be transcribed reliably, state that the spoken content remains unverified and request a transcript or clearer audio before claiming complete coverage.

## Project Safety and Delivery

- Keep the source media unchanged; write exports to a new output path.
- Do not upload private client media to third-party services without explicit permission.
- Before any render, paid service, large model download, or software installation, show the plan and wait for approval.
- Validate Bangla captions for conjuncts, vowel marks, names, numbers, and brand spellings before final export.
- Deliver the project with a clear folder structure, a README, the main `SKILL.md`, reference guides, and helper scripts.
