# Phase 5: Pre-Export Visual & Audio QA (Visual Motion Critic)

Never declare a video finished simply because the render command exited with code `0`.
Run this mandatory **deliver-and-verify** inspection loop on every render.

---

## 1. Automated Flipbook Contact Sheet & Media Probe

Run the bundled local QA script on the rendered video:
```bash
bash /Users/ubc_group/.gemini/config/skills/video-motion-studio/scripts/qa_contact_sheet.sh \
  <path/to/render.mp4> <path/to/qa_dir>
```

This generates:
1. `contact_sheet.png` — A 4×3 (12-frame) timestamped flipbook spanning the full runtime.
2. `hook_01s.png`, `mid_50pct.png`, `end_last.png` — High-resolution stills at key checkpoints.
3. `media_audit.txt` — Exact duration, resolution, `fps`, codec, pixel format, and EBU R128 integrated loudness (`LUFS`) + true peak (`dBTP`).

Alternatively, use Kinocut MCP tools: `video_export_frames`, `video_metric_qc`, `video_validate_text_layout`, and `sound_qa_loudness`.

---

## 2. Multimodal Visual Inspection Checklist

Open `contact_sheet.png` (and any complex transition stills) using `read_file` and inspect against every criterion:

- [ ] **3-Second Hook:** Frame 1–2 (`0.5s–2.5s`) immediately communicates the topic/visual hook (no blank black/white void).
- [ ] **Zero Text Overlap or Clipping:** No colliding headlines, subtitles, labels, or cropped ascenders/descenders.
- [ ] **Safe Margins:** All critical text, logos, and captions stay inside Title Safe boundaries (especially `9:16` social top/bottom/right UI zones).
- [ ] **Legibility & Contrast:** Text meets ≥ 4.5:1 contrast against its background (use subtle scrim/backing if over busy footage).
- [ ] **Factual & Brand Accuracy:** Every number, date, spelling, color hex, and logo matches the approved intake brief verbatim.
- [ ] **Motion Continuity:** No accidental frozen sections, broken image icons, missing fonts (fallback Times/Arial), or misaligned transitions.
- [ ] **Aspect Ratio & Framing:** No stretched/squashed media (`SAR 1:1`), no unintended black letterboxing/pillarboxing.

---

## 3. Technical & Audio Mastering Checklist

Verify in `media_audit.txt` (or `sound_qa_loudness`):

| Metric | Target Standard | Fix If Out of Spec |
| :--- | :--- | :--- |
| **Duration** | Exact target ± `0.1s` | Adjust last scene hold or trim tail cleanly |
| **Video Codec** | H.264 (`libx264`), `yuv420p`, `+faststart` | Re-encode with `-c:v libx264 -pix_fmt yuv420p -movflags +faststart -crf 18` |
| **Frame Rate** | Constant (`CFR`) `30` or `60 fps` | Enforce `-r 30` or `-r 60` and `-vsync cfr` |
| **Audio Loudness** | `-14.0 LUFS` (± `1.0 LU`) for YouTube/Social/Web | Run Kinocut `video_normalize_audio` / `sound_master_render` or FFmpeg `loudnorm=I=-14:TP=-1.0:LRA=11` |
| **True Peak** | `≤ -1.0 dBTP` (zero clipping) | Apply limiter / `loudnorm` `TP=-1.0` |
| **VO Sync & Headroom** | Zero clipped syllables; music `-18` to `-22 dB` under speech | Re-time scene tail or tighten `sidechaincompress` ducking |
| **Audio Codec** | AAC `48 kHz`, Stereo, `192–320 kbps` | `-c:a aac -ar 48000 -b:a 256k` |
| **Alpha Overlay (if requested)** | ProRes 4444 (`.mov`) or VP9 (`yuva420p` `.webm`) | `-c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le` |

---

## 4. Fix-and-Reverify Rule

If **any** visual or technical check fails:
1. Log the exact failure (e.g., *"Frame 4 @ 00:08.5: subhead overlaps chart axis; integrated loudness is -21.4 LUFS"*).
2. Fix the root cause in source code or audio mix.
3. Re-render and re-run `qa_contact_sheet.sh`, then inspect the updated contact sheet before presenting the final export to the user.
