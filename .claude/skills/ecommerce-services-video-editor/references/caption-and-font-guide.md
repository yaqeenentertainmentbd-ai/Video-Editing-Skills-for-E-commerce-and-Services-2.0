# Bangla & English Typography, Caption Rules & Safe Zones

## 1. Verified Font Palette

### Bangla Fonts (Unicode / Conjunct-Safe)
| Font | Personality | Best Style Match |
| :--- | :--- | :--- |
| **Hind Siliguri** | Crisp, modern, super readable at small sizes | Alpona, Crimson Studio, Pastel Beauty, UI Cards |
| **Anek Bangla** | Bold geometric display, punchy weights | Dark Lime Authority, Product Proof, Hero Words |
| **Baloo Da 2** | Friendly rounded warmth | Toys, family e-commerce, consumer goods |
| **Noto Sans Bengali** | Neutral clean universal fallback | Long sub-captions, checklists, 16:9 corporate |
| **Noto Serif Bengali** | Formal editorial gravitas | News, real estate, authoritative quotes |
| **Tiro Bangla** | Literary traditional serif | Cultural stories, emotional poetry, brand heritage |
| **Galada** | Expressive brush / handwriting | `Stage` accents, warm personal sign-offs |
| **Mina / Atma** | Playful / expressive | Kids brands, festive promos, lyric reels |

### English Fonts
| Font | Personality | Best Style Match |
| :--- | :--- | :--- |
| **Inter / Geist** | Ultra-clean modern UI & captions | UI mockups, podcasts, supporting lines, corporate |
| **Anton / Bebas Neue** | Tall impact condensed display | Behind-head words (`REAL ESTATE`, `INDUSTRY`) |
| **Unbounded** | Wide bold futuristic authority | SaaS, agency, Dark Lime hooks |
| **Playfair Display** *(especially Italic)* | High-contrast luxury editorial | Luxury real estate, beauty, pairing with `Inter Light` |

---

## 2. Two-Tier Caption Hierarchy

Never render every spoken word at identical giant size—contrast directs the viewer's eye:
1. **Supporting line:** Small-to-medium (`34–46px` at 1080x1920), clean white (`#FFFFFF`) or dark charcoal (`#181A1F`), subtle shadow (`opacity 45%, blur 12px`).
2. **Hero / Power word (1–2 words per phrase):** `1.6×–3.2×` larger (`78–220px` depending on behind-head placement), heavier weight, **brand accent color** (yellow-gold, lime, emerald, crimson, or italic serif).
3. **Chunk length:** Max **2–4 words per frame** in fast reels (`<= 6` words for calm emotional/educational captions). Break lines at natural semantic pauses—never orphan a single connector word (`এর`, `ও`, `and`, `the`).

---

## 3. Bangla & Banglish Rendering Rules

- **Verify glyph shaping:** Use a HarfBuzz/Pango/browser/After Effects complex-script engine (not basic PIL/FFmpeg `drawtext` without HarfBuzz!) so যুক্তবর্ণ (`ক্ষ`, `জ্ঞ`, `স্ট`, `প্র`, `ত্ত`) and `ি`/`ে`/`ো` vowel signs never reorder or detach.
- **Code-switching (Banglish):** Keep commonly spoken English terms (`strategy`, `personalization`, `email address`, `SaaS`, `calculator`, `ROI`) in English **Latin font** paired visually at matching x-height alongside Bangla text—never awkwardly transliterate modern tech terms unless the user prefers pure Bangla.
- **Numerals:** Match user audience—use Bangla digits (`৮০ কেজি`, `৬`, `৫,০০০ টাকা`) for local retail/consultancy reels, or Western digits (`$5,650`, `30 seconds`, `99%`) for SaaS, tech, and global audiences. Be consistent inside the same video!

---

## 4. Platform Dimensions & Safe Zones

| Format | Pixels | Safe Zone Guidelines |
| :--- | :--- | :--- |
| **9:16 Reels / Shorts / TikTok** | `1080 x 1920` | Keep essential text/CTAs out of **top `270px` (14%)**, **bottom `420px` (22%)**, and **right `140px`** icon column. Place standard captions around `y = 1180–1420px`. |
| **16:9 YouTube / Web Demo** | `1920 x 1080` | `5%` title-safe margin (`96px` sides, `54px` top/bottom). Keep lower-third captions inside `y = 820–990px`. |
| **4:5 Feed Post** | `1080 x 1350` | `60px` outer padding on all sides. |
| **3:4 Feed Post** | `1080 x 1440` | `64px` outer padding on all sides. |

---

## 5. Transcription Accuracy Tip

For Bangla speech-to-text, free local Whisper models often miss local idioms, brand names, and Banglish terms. Always verify the transcript manually before burning captions in. If accuracy is poor and the user wants automated higher-accuracy Bangla transcription, ask before routing audio through their own ElevenLabs (or equivalent) account.
