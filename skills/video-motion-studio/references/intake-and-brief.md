# Phase 1: Mandatory Intake Gate (`Type`, `Duration`, `Content`)

Never commit to a storyboard, write animation code, or trigger a final render until the three core
parameters are resolved.

## The Three Required Parameters

### 1. Type (Format & Visual Genre)
Ask the user to pick one (or combine a primary + secondary):
- **A. Kinetic Typography / Title & Lower-Thirds** — Editorial type, openers, broadcast lower-thirds, quote cards.
- **B. Data-Viz / Animated Infographic** — Charts, maps, timelines, financial/metric callouts, Manim mathematical explanations.
- **C. Narrated Explainer / Vox-Style Documentary** — Voiceover-driven story with 2.5D collage, editorial motion graphics, callouts, or 2D character acting.
- **D. Product / Launch / Promo Reel** — SaaS/app showcase, UI choreography, feature reveals, high-impact launch trailer.
- **E. Short-Form Social (`9:16` / `4:5` / `16:9`)** — Reels, TikTok, YouTube Shorts with fast 3-second hook and kinetic captions.
- **F. 3D / WebGL / Cinematic Showcase** — Shaders, camera flythroughs, optical glass/studio lighting, Three.js / WebGL scenes.

### 2. Duration & Technical Canvas
Confirm:
- **Exact Target Duration:** e.g., `15s`, `30s`, `60s`, `90s`, `2m`, `3m` (or exact seconds).
- **Aspect Ratio:** `16:9` (1920×1080), `9:16` (1080×1920), `4:5` (1080×1350), or `1:1` (1080×1080).
- **Frame Rate (`fps`):** `30 fps` (standard editorial/explainer/social) or `60 fps` (crisp UI/product/kinetic motion).

### 3. Content, Brand Kit & Narration Mode
Collect:
- **Exact Script / Voiceover / On-Screen Copy:** Word-for-word narration or bullet points to appear on screen.
- **Approved Facts / Numbers / Dates:** Verified figures, metrics, labels, and citations.
- **Brand Kit & Assets:** Brand colors (hex), font families, logo paths, screenshots, footage, or audio files.
- **Style / Reference Notes:** Desired mood, motion personality (`Playful`, `Premium`, `Corporate`, `Energetic`), or reference links.
- **Narration / Audio Mode:** Confirm one explicitly before rendering:
  - **Music + SFX Only** (no voiceover)
  - **User-Supplied VO** (provide path to recorded audio file)
  - **Generated TTS VO** (free `edge-tts` neural voice, offline Piper/Kokoro, or macOS `say` — specify language & voice gender/accent)

---

## Gate Behavior Rules

1. **All 3 Present:** Confirm the locked brief in 4–6 lines (Type, Duration/Canvas, Content summary, chosen Engine & Personality) and proceed immediately to Phase 2.
2. **1–2 Missing or Ambiguous:** Ask **only** for the missing items using concise multiple-choice or fill-in-the-blank prompts (see `templates/intake-prompt.md`).
3. **Fast Default / Override:** If the user says *"use defaults"*, *"surprise me"*, or explicitly overrides the gate:
   - State the exact defaults you are locking (e.g., `Product Launch Reel`, `30s`, `16:9 1080p @ 30fps`, `Premium / Luxury` archetype).
   - Still obey the **Zero Fabrication Rule** below.

## Zero Fabrication & Asset Integrity Rules

- **Never invent facts, metrics, dates, customer logos, testimonials, or quotes.** If the user has not supplied real numbers or copy, either ask for them or use clearly labeled placeholders (`[METRIC: +XX%]`, `[BRAND LOGO]`) and flag them in the brief.
- **Never pretend a local asset exists.** Verify every logo, font, image, video, and audio file path on disk before referencing it in code.
- **Never hallucinate pronunciation or VO timing.** When voiceover audio is supplied, measure its exact duration (`ffprobe`) and word timestamps (e.g., Kinocut `video_ai_transcribe` or `hyperframes_transcribe`) before locking scene durations.
