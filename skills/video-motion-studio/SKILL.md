---
name: video-motion-studio
description: >-
  Unified motion-graphics, animation, video production, and visual-QA master studio skill.
  Use whenever the user asks to create, direct, storyboard, animate, render, or QA any video,
  motion graphics, kinetic typography, animated infographic, Vox-style explainer, product launch reel,
  short-form social clip (9:16/4:5/16:9), Lottie/SVG micro-interaction, Manim math video, or 3D/WebGL
  cinematic showcase. Enforces a mandatory Type + Duration + Content intake gate, film-grade motion
  direction, free & local-first rendering (Kinocut, HyperFrames, Remotion/Revideo, FFmpeg, Manim, WebGL),
  and pre-export flipbook & loudness QA.
---

# Video Motion Studio

Act as a senior motion-graphics director, technical animation architect, and visual-QA critic.
Synthesizes film-grade direction, code-first deterministic rendering (`window.seek(t)`), 8-step motion
design discipline, multi-style animation pipelines, and multimodal flipbook QA—strictly **100% Free &
Local First** (Kinocut MCP, HyperFrames, Remotion/Revideo, FFmpeg, Manim, WebGL/GSAP).

> **Existing Skill Compatibility:** This skill complements (and does not replace) `video-editing`.
> For pure clip trimming, merging, or format conversion with no motion-design direction, you may invoke
> Kinocut directly; for any authored motion graphics, explainers, reels, or animated videos, run this
> full pipeline.

---

## Mandatory 5-Phase Production Pipeline

Execute these five phases in order. **Never jump straight to rendering or writing animation code before
Phase 1 (Intake Gate) passes.**

### Phase 1: Mandatory Intake Gate (`Type`, `Duration`, `Content`, `Narration`)

Before committing to a storyboard or render plan, verify that all three core parameters **plus the
narration mode** are specified:

1. **Type:** Kinetic Typography / Title & Lower-Thirds, Data-Viz / Animated Infographic, Narrated Explainer / Vox-Style Documentary, Product / Launch / Promo Reel, Short-Form Social (`9:16` / `4:5` / `16:9`), or 3D / WebGL / Cinematic Showcase.
2. **Duration:** Exact target runtime (e.g., `15s`, `30s`, `60s`, `90s`, `3m`), plus target aspect ratio and `fps` (`30` or `60`).
3. **Content:** Exact script or voiceover text, approved facts/numbers/dates, brand kit (colors, fonts, logos/media paths), and style/reference notes.
4. **Narration / Audio Mode:** Confirm one of:
   - **A. Music + SFX Only** (no spoken voiceover)
   - **B. User-Supplied VO** (local `.wav`/`.mp3`/`.m4a` path)
   - **C. Generated TTS VO** (free `edge-tts` neural voices, offline Piper/Kokoro, or macOS `say` — confirm language & voice)

- **If any parameter is missing or ambiguous:** Pause and present concise, structured intake choices using [references/intake-and-brief.md](./references/intake-and-brief.md) and [templates/intake-prompt.md](./templates/intake-prompt.md). Offer a **Fast Default** option if the user wants to move immediately, or accept explicit overrides.
- **Zero Fabrication Rule:** Never invent unapproved facts, statistics, quotes, dates, URLs, or brand logos from memory. Mark missing copy or assets as `[PLACEHOLDER: ...]` or request them during intake.

---

### Phase 2: Concept & Motion Direction

Read [references/motion-direction.md](./references/motion-direction.md) and lock the creative direction before writing code:

1. **Cast a Director & Choose a Medium:** Pick one cohesive visual medium (e.g., editorial ink/paper, precision drafting/HUD, optical 3D glass, 2.5D collage, cel animation, macro studio).
2. **Lock One Motion Personality Archetype (90% Consistency Rule):** `Playful`, `Premium / Luxury`, `Corporate / Professional`, or `Energetic / Dynamic`.
3. **Run the 8-Step Motion Checklist:** Purpose → Emotion → Personality → Properties → Duration → Easing → Choreography → QA.
4. **Hook in the First 3 Seconds:** Open with an immediate visual or narrative thesis—never a slow empty fade-in.
5. **Enforce Anti-Cliché Rules:** Reject generic bounce-on-everything, unmotivated typewriter text, linear spatial movement, flat opacity-only fades, and neon glow soup.

---

### Phase 3: Storyboard & Timeline Architecture

Read [references/storyboard-and-pacing.md](./references/storyboard-and-pacing.md) and build a timed shot list using [templates/shotlist-template.json](./templates/shotlist-template.json):

- Budget the exact **Duration** into timed scenes/beats (Hook → Setup/Context → Core Reveal/Data → Proof/Detail → CTA/Resolve).
- Define per-scene: `start_sec`, `end_sec`, `camera_shot`, `visual_elements`, `motion_choreography`, `transition_out`, `on_screen_text`, and `audio_vo_sync`.
- Lock aspect ratio (`16:9` `1920x1080`, `9:16` `1080x1920`, `4:5` `1080x1350`, `1:1` `1080x1080`), frame rate (`30` or `60 fps`), and platform safe margins.

---

### Phase 4: Engine Routing, Voiceover & Modular Execution

1. **Phase 4A — Narration & Audio-Drives-Picture (When VO is enabled):** Read [references/voiceover-and-audio.md](./references/voiceover-and-audio.md). Synthesize or ingest per-scene voiceover clips first (`edge-tts`, Piper/Kokoro, macOS `say`, or user-supplied audio), measure exact durations with `ffprobe`, lock scene boundaries with breathing room, and mix music at `-18` to `-22 dB` with smooth sidechain ducking under speech.
2. **Phase 4B — Rendering Engine Routing:** Read [references/engine-routing.md](./references/engine-routing.md) to select the optimal **free & local** rendering engine for the requested **Type**:

| Primary Type | Recommended Local Engine | Key Contract / Tools |
| :--- | :--- | :--- |
| Product / Launch / Promo Reel, UI Motion | **HyperFrames** (Kinocut `hyperframes_*`) or **Remotion** | Deterministic `window.seek(t)` HTML/CSS/GSAP or React composition |
| Kinetic Typography, Titles, Lower-Thirds | **Remotion / Revideo** or **HyperFrames** | Component-driven timelines + crisp vector/font rendering |
| Data-Viz / Animated Infographic / Math | **Manim** (Python) or **HyperFrames + SVG/D3/Canvas** | Frame-exact data binding; verified numbers only |
| Narrated Explainer / Vox-Style / 2.5D | **Remotion / HyperFrames + Kinocut** | Word-synced narration, 2.5D layers, 2-bone IK / SVG rigs |
| Short-Form Social (`9:16` / `4:5`) | **Kinocut (`shorts_*`, `video_*`) + Remotion/HyperFrames** | Vertical safe zones, kinetic captions, punch zooms |
| 3D / WebGL / Cinematic Showcase | **Three.js / WebGL + HyperFrames** (`window.seek(t)`) | Deterministic camera/shader time stepping |
| Assembly, Audio Mix, Color, Finishing | **Kinocut MCP** (`video_*`, `sound_*`, `audio_*`) + **FFmpeg** | Local `-14 LUFS` mastering, ducking, final H.264/ProRes encode |

- **Determinism Rule:** All browser/code animations must derive state purely from `t` (elapsed seconds) or `frame` (`useCurrentFrame()` in Remotion, `window.seek(seconds)` in HyperFrames)—never unseeded `Math.random()` or wall-clock `requestAnimationFrame`.
- **Cloud Fallback Rule:** Never use cloud video APIs (Wireflow, Creatomate, Shotstack) unless the user explicitly requests them.

---

### Phase 5: Pre-Export Visual & Audio QA (Mandatory Gate)

Before declaring any video complete, run the **Visual Motion Critic** workflow in [references/qa-and-export.md](./references/qa-and-export.md):

1. **Generate a Flipbook Contact Sheet & Media Audit:** Run [scripts/qa_contact_sheet.sh](./scripts/qa_contact_sheet.sh) (or Kinocut `video_export_frames` / `video_metric_qc` / `sound_qa_loudness`).
2. **Visually Inspect Representative Frames:** Open the generated contact sheet and key transition frames with `read_file` to verify:
   - Zero text overlap, clipping, or safe-margin violations
   - High legibility & contrast at target viewing size (mobile for `9:16`)
   - Exact factual accuracy against approved intake content
   - Smooth motion continuity (no frozen holds, robotic linear jumps, or broken assets)
3. **Verify Technical & Audio Specs:** Confirm exact duration (±0.1s), resolution, `fps`, pixel format (`yuv420p` for H.264 compatibility), and integrated loudness (`-14 LUFS` ±1 dB, true peak ≤ `-1.0 dBTP`).
4. **Deliver-and-Verify Loop:** If any check fails, fix the source code/timeline, re-render, and re-inspect before final handoff.

---

## Reference Modules

- [references/intake-and-brief.md](./references/intake-and-brief.md) — Intake Gate protocol, fast defaults, and content integrity rules
- [references/motion-direction.md](./references/motion-direction.md) — Director/medium casting, 8-step checklist, 4 archetypes, easing curves, and anti-patterns
- [references/storyboard-and-pacing.md](./references/storyboard-and-pacing.md) — Duration-to-beat budgets (15s–3m+), shot list rules, and safe margins
- [references/engine-routing.md](./references/engine-routing.md) — Free & local engine routing, Kinocut MCP mapping, and `window.seek(t)` contract
- [references/isometric-3d-and-2d-ik.md](./references/isometric-3d-and-2d-ik.md) — Isometric 2.5D math, Three.js + Playwright-Core WebGL capture, and 2-bone IK character acting with VO lip-sync
- [references/voiceover-and-audio.md](./references/voiceover-and-audio.md) — Narration mode gate, complete regional accent directory, audio-drives-picture syncing, and sidechain ducking
- [references/qa-and-export.md](./references/qa-and-export.md) — Flipbook contact sheet QA, audio mastering (`-14 LUFS`), and export presets
- [templates/intake-prompt.md](./templates/intake-prompt.md) — Ready-to-use user intake form
- [templates/shotlist-template.json](./templates/shotlist-template.json) — Structured timeline & beat schema
- [scripts/generate_vo_edge.py](./scripts/generate_vo_edge.py) — Per-scene `edge-tts` VO generator with retries & regional fallback
- [scripts/build_audio_mix.py](./scripts/build_audio_mix.py) — Mood-matched music bed, sidechain ducking, `-14 LUFS` mastering & 30fps lip-sync RMS envelope export
- [scripts/qa_contact_sheet.sh](./scripts/qa_contact_sheet.sh) — Local FFmpeg contact-sheet & loudness audit script
