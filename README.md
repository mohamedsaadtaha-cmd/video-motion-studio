# 🎬 Video Motion Studio

> **Unified motion-graphics, animation, video production, and visual-QA master skill for AI coding agents** (Google Antigravity, Claude Code, Cursor, Codex, and Gemini CLI).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Release](https://img.shields.io/badge/Release-v1.2.0-f59e0b.svg)](https://github.com/mohamedsaadtaha-cmd/video-motion-studio/releases/tag/v1.2.0)
[![100% Free & Local](https://img.shields.io/badge/Rendering-100%25%20Free%20%26%20Local-10b981.svg)](#engine-routing-free--local-first)
[![Audio Spec](https://img.shields.io/badge/Audio--14%20LUFS%20%7C%20-1.0%20dBTP-6366f1.svg)](#phase-5-pre-export-visual--audio-qa)
[![Author](https://img.shields.io/badge/Author-Mohamed%20Saad%20Taha-0f172a.svg)](https://github.com/mohamedsaadtaha-cmd)

*Created & maintained by **[Mohamed Saad Taha](https://github.com/mohamedsaadtaha-cmd)** — Full-Stack Marketer, Video Creator & AI Video Pipeline Builder (CMO @ Mazad Global).*

**Video Motion Studio** turns your AI agent into a senior motion-graphics director, technical animation architect, and visual-QA critic. Instead of jumping straight into brittle code or generic templates, it enforces a **mandatory 3-parameter Intake Gate (`Type` + `Duration` + `Content`)**, film-grade motion direction, deterministic frame-exact rendering (`window.seek(t)` / `useCurrentFrame()`), and a **Visual Motion Critic** flipbook inspection loop before every export.

---

## ✨ Why This Skill Exists

This repository synthesizes the strongest architectural ideas from six open-source motion-design and animation agent skills into **one cohesive, modular, local-first studio**:

| Source Inspiration | Capabilities Synthesized |
| :--- | :--- |
| **`omnieditxstudio-IT/antigravity-animation-skill`** | Multi-style animation & 2.5D/Vox explainer pipelines, 2-bone IK character acting, word-synced VO timing, `-14 LUFS` audio mastering, and **Visual Motion Critic** flipbook QA |
| **`omer-metin/skills-for-antigravity`** (`motion-graphics`) | Purpose-driven movement, timing/spacing discipline, 12 Principles of Animation adapted for digital, and "invisible motion" restraint |
| **`charlie947/motion-graphics-skills`** | Code-first launch-grade motion graphics, deterministic **`window.seek(seconds)`** time contract, HyperFrames + headless Chrome/FFmpeg capture, and brand token enforcement |
| **`LottieFiles/motion-design-skill`** | Philosophy-first **8-Step Motion Checklist**, **4 Motion Personality Archetypes** (90% consistency rule), directional easing curves, and anti-cliché troubleshooting |
| **`iart-ai/motion-skills`** | Multi-domain routing (kinetic typography, data-viz/Manim, explainers, 9:16 social, 3D/WebGL, Lottie/SVG) and the **deliver-and-verify** inspection loop |
| **`akseolabs-seo/cinematic-ui`** | Film-production workflow: **Cast a Director → Choose a Medium → Write a Shot List → Shoot It → Screen Rendered Frames** with anti-template locking |

---

## 🧭 5-Phase Production Pipeline

```mermaid
flowchart LR
    P1["1. Intake Gate<br/>Type + Duration + Content + Narration"] --> P2["2. Motion Direction<br/>Medium + Archetype + 8-Step Check"]
    P2 --> P3["3. Storyboard<br/>Beat Budget + Safe Zones + VO Sync"]
    P3 --> P4A["4A. Voiceover & Ducking<br/>edge-tts / Piper / say + ffprobe"]
    P4A --> P4["4B. Local Render<br/>HyperFrames / Remotion / Manim / Kinocut"]
    P4 --> P5["5. Visual & Audio QA<br/>4x3 Flipbook + -14 LUFS Audit"]
    P5 -- "Issues Found" --> P4
    P5 -- "Verified Pass" --> OUT["Final Master Export"]
```

### Phase 1: Mandatory Intake Gate (`Type`, `Duration`, `Content`, `Narration`)
Before writing a single line of animation code, the agent confirms:
1. **Type:** Kinetic Typography / Lower-Thirds, Data-Viz / Infographic / Manim, Narrated Explainer / Vox-Style, Product / Launch Reel, Short-Form Social (`9:16` / `4:5` / `16:9`), or 3D / WebGL Showcase.
2. **Duration & Canvas:** Exact target runtime (`15s`, `30s`, `60s`, `90s`, `3m`), aspect ratio, and frame rate (`30` or `60 fps`).
3. **Content & Brand Kit:** Exact script/VO, verified facts/numbers/dates, brand colors, fonts, and verified local asset paths. **Zero Fabrication Rule:** the agent never invents unapproved statistics, quotes, or logos.
4. **Narration Mode:** `Music + SFX Only` | `User-Supplied VO` | `Generated TTS VO` (free `edge-tts` neural voices, offline Piper/Kokoro, or macOS `say`).

### Phase 2: Concept & Motion Direction
- **Cast a Medium:** Editorial Ink & Paper, Precision Instrument / HUD, Optical 3D / Macro Studio, 2.5D Documentary Collage, Swiss Poster, or Expressive 2D Character.
- **Lock 1 Motion Personality Archetype (90% Consistency):**
  - **Playful** (`150–300ms`, `ease-out-back`, `10–20%` overshoot)
  - **Premium / Luxury** (`350–600ms`, `cubic-bezier(0.4, 0, 0.2, 1)`, `0%` bounce)
  - **Corporate / Professional** (`200–400ms`, `cubic-bezier(0.2, 0, 0, 1)`, `0–3%` settle)
  - **Energetic / Dynamic** (`100–250ms`, `ease-out-expo`, `15–30%` snap)
- **3-Second Hook & Anti-Cliché Blacklist:** Rejects generic bounce-on-everything, unmotivated typewriter text, linear spatial slides, flat opacity-only fades, and neon glow soup.

### Phase 3: Storyboard & Timeline Architecture
Automatically budgets target duration into timed scenes (`templates/shotlist-template.json`), word-count limits (`~150 WPM`), reading hold guardrails, and platform safe margins (including `9:16` Reels/TikTok/Shorts UI dead zones).

### Phase 4A: Narration, Voiceover & Sidechain Ducking
When narration is enabled, the skill enforces **Audio-Drives-Picture**:
- Per-scene voiceover synthesis via bundled [generate_vo_edge.py](./skills/video-motion-studio/scripts/generate_vo_edge.py) (free neural `edge-tts` with retries, supporting Arabic, English, Turkish, and 100+ locales — plus offline Piper/Kokoro and macOS `say` fallbacks).
- Exact `ffprobe` duration measurement locks every scene boundary so zero spoken words are truncated.
- Smooth FFmpeg `sidechaincompress` ducking keeps background music `-18` to `-22 dB` under voiceover before mastering to `-14.0 LUFS`.

### Phase 4B: Engine Routing (100% Free & Local First)
| Video Type | Primary Local Engine | Contract / Stack |
| :--- | :--- | :--- |
| **Product / Launch / Promo Reel** | **HyperFrames** or **Remotion** | Deterministic `window.seek(t)` HTML/CSS/GSAP or React |
| **Kinetic Typography & Lower-Thirds** | **Remotion / Revideo** or **HyperFrames** | Vector typography + alpha-channel export (`ProRes 4444` / `WebM`) |
| **Data-Viz / Infographic / Math** | **Manim** (Python) or **HyperFrames + SVG/D3** | Exact verified data binding, crisp vector charts |
| **Narrated Explainer / Vox-Style** | **Remotion / HyperFrames + Kinocut** | Word-synced VO, 2.5D parallax, 2-bone IK rigs |
| **Short-Form Social (`9:16` / `4:5`)** | **Kinocut + Remotion / HyperFrames** | Vertical safe zones, kinetic captions, punch zooms |
| **3D / WebGL / Cinematic Showcase** | **Three.js / WebGL + HyperFrames** | Deterministic camera & shader time stepping |
| **Assembly, Audio Mix & Finishing** | **Kinocut MCP** + **FFmpeg** | Local ducking, `-14 LUFS` mastering, H.264 `+faststart` |

### Phase 5: Pre-Export Visual & Audio QA
Every render passes through the bundled local QA script ([qa_contact_sheet.sh](./skills/video-motion-studio/scripts/qa_contact_sheet.sh)):
- Generates a **4×3 timestamped flipbook contact sheet** (`contact_sheet.png`) plus 3 high-res checkpoint stills (`hook_still.png`, `mid_still.png`, `end_still.png`).
- Audits stream metadata (exact duration, resolution, CFR `fps`, `yuv420p`) and **EBU R128 loudness** (`-14.0 LUFS ± 1.0`, true peak `≤ -1.0 dBTP`).
- The agent visually inspects the contact sheet for text overlap, safe-margin violations, contrast, and factual accuracy before final delivery.

---

## 📦 Repository Structure

```text
video-motion-studio/
├── README.md
├── LICENSE
└── skills/
    └── video-motion-studio/
        ├── SKILL.md                             # Main agent skill entrypoint
        ├── references/
        │   ├── intake-and-brief.md              # 4-parameter Intake Gate & Zero Fabrication rules
        │   ├── motion-direction.md              # Mediums, 4 archetypes, 8-step checklist, anti-patterns
        │   ├── storyboard-and-pacing.md         # Duration budgets (15s–3m+), safe zones, audio sync
        │   ├── voiceover-and-audio.md           # TTS hierarchy, 16 Arabic & 14 English accents, ducking
        │   ├── engine-routing.md                # Local engine matrix, window.seek(t), Kinocut MCP map
        │   ├── isometric-3d-and-2d-ik.md        # Isometric 2.5D, Three.js WebGL & 2-bone IK lip-sync
        │   └── qa-and-export.md                 # Flipbook QA checklist, -14 LUFS & export presets
        ├── templates/
        │   ├── intake-prompt.md                 # Copy-paste project intake brief
        │   └── shotlist-template.json           # Timed scene & audio-sync JSON schema
        └── scripts/
            ├── generate_vo_edge.py              # Per-scene edge-tts VO generator & regional fallback
            ├── build_audio_mix.py               # Music bed, sidechain ducking, -14 LUFS & lip-sync env
            └── qa_contact_sheet.sh              # Local FFmpeg flipbook & loudness QA script
```

---

## 🚀 Installation

### Google Antigravity (Global — All Workspaces)
```bash
git clone https://github.com/mohamedsaadtaha-cmd/video-motion-studio.git /tmp/video-motion-studio
mkdir -p ~/.gemini/config/skills
cp -R /tmp/video-motion-studio/skills/video-motion-studio ~/.gemini/config/skills/
```

### Project-Local (Antigravity / Claude Code / Cursor / Codex)
Copy `skills/video-motion-studio` into your project's `.agents/skills/` (or `.claude/skills/`) directory:
```bash
mkdir -p .agents/skills
cp -R path/to/video-motion-studio/skills/video-motion-studio .agents/skills/
```

### Prerequisites for Local Rendering & QA
- **FFmpeg & ffprobe** (`brew install ffmpeg` on macOS) — required for `qa_contact_sheet.sh` and final encoding.
- **Optional Local Engines:** Node.js (for Remotion / Revideo / HyperFrames), Python + Manim (for math/data-viz), and Kinocut MCP (`kino --mcp`).

---

## 💬 Usage Example

Prompt your agent with your **Type + Duration + Content**:

```text
Use video-motion-studio to create a 30s Product Launch Reel (16:9, 60fps).

Content:
- Hook (0–3s): "Ship motion graphics in code. Zero keyframes."
- Features: Deterministic window.seek(t), local FFmpeg QA, -14 LUFS audio mastering.
- CTA: "Open-source on GitHub — MIT License"
- Brand Kit: Background #0B0F19, Accent #38BDF8, Text #F8FAFC, Fonts: Space Grotesk + Inter
- Personality: Premium / Luxury, Precision Instrument medium.
```

Or simply say *"Make me a launch video"* and the skill will automatically trigger its structured **Intake Gate** before building anything.

---

## 🛠️ Running the Standalone QA Script

```bash
bash skills/video-motion-studio/scripts/qa_contact_sheet.sh ./out/final.mp4 ./qa
```

Outputs `./qa/contact_sheet.png`, `./qa/hook_still.png`, `./qa/mid_still.png`, `./qa/end_still.png`, and `./qa/media_audit.txt`.

---

## 👤 Author & Maintainer

**Mohamed Saad Taha** — Full-Stack Marketer & Video Creator | CMO @ Mazad Global.
Building automated growth engines, SEO systems, motion-graphics workflows, and AI-powered video pipelines (**Python, FFmpeg, Remotion, Kinocut, n8n**).

- **GitHub:** [@mohamedsaadtaha-cmd](https://github.com/mohamedsaadtaha-cmd)
- **Contact:** [mohamed.saadtaha@gmail.com](mailto:mohamed.saadtaha@gmail.com)
- **Location:** Istanbul

---

## 📄 License

MIT License — Copyright © 2026 **Mohamed Saad Taha**. See [LICENSE](./LICENSE).
