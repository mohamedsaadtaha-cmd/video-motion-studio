# Phase 4: Engine Routing & Free Local-First Execution

Strictly **100% Free & Local First**. Never route to paid cloud video APIs (Wireflow, Creatomate,
Shotstack) unless the user explicitly asks for them.

---

## 1. Engine Selection Matrix

| Video Type | Primary Local Engine | Secondary / Companion Tools | Why This Engine |
| :--- | :--- | :--- | :--- |
| **Product / Launch / Promo Reel** | **HyperFrames** (Kinocut `hyperframes_*`) or **Remotion** | Kinocut (`sound_mix_render`, `video_add_audio`), FFmpeg | Pixel-sharp UI/web primitives, CSS/GSAP/SVG typography, deterministic frame capture |
| **Kinetic Typography / Titles / Lower-Thirds** | **Remotion / Revideo** or **HyperFrames** | Kinocut (`revideo_render`, `video_overlay`) | Reusable React/HTML templates, exact kerning, transparent alpha export (`ProRes 4444` / `WebM VP9`) |
| **Data-Viz / Animated Infographic** | **HyperFrames + SVG/Canvas/D3** or **Manim** (Python) | Python (`matplotlib`/`cairo`), FFmpeg | Crisp vector charts, exact data binding, mathematical precision |
| **Narrated Explainer / Vox-Style Documentary** | **Remotion / HyperFrames** + **Kinocut** | 2-bone IK SVG/Canvas rigs, Kinocut `video_ai_transcribe`, `sound_mix_render` | Word-synced narration, 2.5D parallax layers, editorial collage & callouts |
| **Short-Form Social (`9:16` / `4:5`)** | **Kinocut** (`shorts_*`, `video_subtitles_styled`, `video_punch_zoom_plan`) + **Remotion/HyperFrames** | FFmpeg | Fast vertical framing, styled kinetic captions, safe-zone templates |
| **3D / WebGL / Cinematic Showcase** | **Three.js / WebGL inside HyperFrames** | Blender CLI (if installed), Kinocut color grade | Deterministic camera/shader stepping via `window.seek(t)` |
| **UI Micro-Interactions / Lottie** | **HTML/CSS/GSAP/SVG** or **Lottie JSON** | `@remotion/lottie` for video baking | Framework-agnostic motion tokens, lightweight vector export |
| **Narration / Voiceover (TTS)** | **`edge-tts`** (free neural) / **Piper / Kokoro** (offline) / **macOS `say`** | Kinocut (`hyperframes_tts`, `sound_voice_batch`, `video_duck_audio`) | Per-scene VO synthesis + `ffprobe` timing lock + sidechain ducking (see `voiceover-and-audio.md`) |
| **Editing, Assembly, Audio & Finishing** | **Kinocut MCP** + **FFmpeg** | `ffprobe`, `loudnorm` | Local trimming, compositing, loudness mastering, final encoding |

---

## 2. The Deterministic Time Contract (Mandatory for Code-Driven Video)

Every frame must be a pure function of time so renders are 100% reproducible and frame-exact:

### Pattern A: HyperFrames / HTML + GSAP / WebGL (`window.seek(seconds)`)
- Pause all GSAP timelines (`gsap.timeline({ paused: true })`).
- Expose a global deterministic scrubber:
  ```js
  window.seek = (seconds) => {
    masterTimeline.seek(seconds, false);
    // For Canvas/WebGL: update uniforms/camera from `seconds` and call renderer.render(scene, camera)
  };
  ```
- Never drive animations with un-synced `setInterval`, `setTimeout`, CSS real-time wall-clock loops, or unseeded `Math.random()`.
- Use Kinocut's built-in HyperFrames MCP tools when available:
  - `hyperframes_init` → `hyperframes_validate` → `hyperframes_snapshot` / `hyperframes_still` → `hyperframes_render`.

### Pattern B: Remotion / Revideo (`useCurrentFrame()`)
- Derive all animation progress from `const frame = useCurrentFrame(); const { fps } = useVideoConfig();`.
- Use `interpolate()` with explicit `extrapolateLeft: 'clamp', extrapolateRight: 'clamp'` and `spring()` tuned to the locked Motion Personality Archetype.
- Consult the `remotion-documentation` MCP tool when verifying Remotion APIs, or Kinocut's `revideo_materialize` / `revideo_render` bridge.

### Pattern C: Manim (Python)
- Keep each scene class modular (`Scene01Hook`, `Scene02Chart`, etc.) with shared `BRAND` palette/font constants in a `theme.py` module.
- Render at exact target resolution and `fps` (`-r 1920,1080 --fps 30`), then assemble and master audio locally with Kinocut/FFmpeg.

---

## 3. Kinocut MCP Quick Mapping

Leverage the local `kinocut` MCP server for production & post-production:
- **Project & Planning:** `video_info_detailed`, `video_storyboard`, `video_composition_plan`, `shorts_plan_show`
- **HyperFrames & Revideo:** `hyperframes_init`, `hyperframes_validate`, `hyperframes_snapshot`, `hyperframes_render`, `revideo_materialize`, `revideo_render`
- **Editing & Compositing:** `video_trim`, `video_merge`, `video_composite_layers`, `video_overlay`, `video_resize`, `video_crop`, `video_subtitles_styled`
- **Audio & Mastering:** `video_ai_transcribe`, `video_duck_audio`, `video_mix_audio`, `video_normalize_audio`, `sound_mix_render`, `sound_master_render`, `sound_qa_loudness`
- **Visual & Technical QA:** `video_export_frames`, `video_metric_qc`, `video_validate_text_layout`, `video_quality_check`, `video_publish_gate`

---

## 4. Modular Project Layout

Keep generated video projects cleanly organized inside the active workspace:
```text
<project-name>/
├── brief.json            # Locked Type, Duration, Content, Brand Kit, Archetype
├── shotlist.json         # Timed scenes & audio sync points
├── src/                  # Modular scene code (theme/tokens + per-scene components)
├── assets/               # Verified local logos, fonts, images, VO, SFX, music
├── qa/                   # Flipbook contact sheets, hero stills, loudness logs
└── out/                  # Final mastered video exports
```
