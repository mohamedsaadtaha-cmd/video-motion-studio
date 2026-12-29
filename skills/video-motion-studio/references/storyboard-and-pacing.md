# Phase 3: Storyboard & Timeline Architecture

Every video must be budgeted mathematically to its exact target **Duration** before writing scene code.

---

## 1. Duration-to-Beat Budgeting

Use these pacing budgets as defaults and scale proportionally for custom runtimes:

| Target Duration | Scene / Beat Count | Avg Beat Length | Narrative Arc Breakdown | Word Budget (VO @ ~150 WPM) |
| :--- | :--- | :--- | :--- | :--- |
| **15s** | 3–5 beats | `2.5–4.0s` | Hook (0–2.5s) → Core Value (2.5–10s) → Proof/Visual (10–12.5s) → CTA (12.5–15s) | `30–40 words` |
| **30s** | 5–8 beats | `3.5–5.5s` | Hook (0–3s) → Problem/Context (3–8s) → Solution Reveal (8–18s) → Key Proof (18–25s) → CTA (25–30s) | `65–80 words` |
| **60s** | 8–12 beats | `4.5–7.0s` | Hook (0–3s) → Setup (3–12s) → 3 Core Pillars/Data Beats (12–45s) → Payoff (45–53s) → CTA (53–60s) | `135–160 words` |
| **90s** | 12–16 beats | `5.0–7.5s` | Hook (0–3s) → Act I Context (3–22s) → Act II Deep-Dive/Demo (22–68s) → Act III Synthesis & CTA (68–90s) | `205–235 words` |
| **3m (180s)** | 18–26 beats | `6.0–9.0s` | Cold Open Hook (0–5s) → Chapter 1 (5–55s) → Chapter 2 (55–120s) → Chapter 3 (120–160s) → Outro (160–180s) | `410–460 words` |

### Reading-Time Guardrail (On-Screen Text Without VO)
- Minimum hold time per title card: `max(1.5s, word_count × 0.35s + 0.5s)`.
- Never flash a multi-line sentence for `< 2.0s`.

---

## 2. Aspect Ratios, Resolutions & Safe Margins

Always keep critical text, logos, captions, and charts inside the **Title Safe Zone**:

| Format | Resolution | Primary Use | Safe Margin Guidelines |
| :--- | :--- | :--- | :--- |
| **16:9 Landscape** | `1920×1080` (or `3840×2160`) | YouTube, web hero, launch films, explainers | `5%` horizontal (`96px`), `5%` vertical (`54px`) |
| **9:16 Vertical** | `1080×1920` | Reels, TikTok, Shorts | Top `220px` (status/header), Bottom `360px` (caption/UI), Right `140px` (action buttons), Left `60px` |
| **4:5 Portrait** | `1080×1350` | Instagram/LinkedIn feed | `6%` horizontal (`65px`), `8%` vertical (`108px`) |
| **1:1 Square** | `1080×1080` | Social cards, embedded promos | `6%` all sides (`65px`) |

---

## 3. Shot List & Timeline Schema

Populate `templates/shotlist-template.json` before coding. Every scene entry must define:
- `scene_id` and `title`
- `start_sec` and `end_sec` (contiguous, summing to exact `duration_sec`)
- `shot_type` (e.g., `wide_establish`, `macro_detail`, `ui_focus`, `split_compare`, `data_reveal`, `title_card`)
- `camera_motion` (e.g., `slow_push_in_3pct`, `lateral_pan_left`, `locked_grid`, `orbit_15deg`)
- `on_screen_text` (exact approved copy—never ad-libbed later)
- `visual_elements` (assets, charts, shapes, typography hierarchy)
- `choreography` (entry order, stagger ms, easing curve, hold micro-motion)
- `transition_out` (`hard_cut`, `match_cut`, `mask_wipe`, `whip_pan`, `cross_dissolve`)
- `audio_sync` (VO line or timestamp range, SFX hit point, music energy level)

---

## 4. Audio & Voiceover Sync Rules

- **Audio Drives Picture** for narrated explainers and music-driven reels: lock VO timestamps or music BPM downbeats *first*, then snap scene transitions to those exact timestamps.
- **Word-Synced Captions / Highlights:** Use Kinocut `video_ai_transcribe` or `hyperframes_transcribe` to extract word-level timestamps so kinetic captions and visual callouts land on the exact spoken word.
- **Audio Bed & Ducking:** Keep background music `-18` to `-22 dB` under voiceover (or duck smoothly with Kinocut `video_duck_audio`).
