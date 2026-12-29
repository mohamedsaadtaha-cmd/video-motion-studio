# Advanced Engines: Isometric 2.5D, True 3D (Three.js/WebGL) & 2D IK Characters

Three deterministic, 100% free & local-first production engines ready out of the box.

---

## 1. Isometric 2.5D (Zero Extra Installs)

Classic 30° isometric projection turns `(x, y, z)` world coordinates into screen `(px, py)`:

```swift
let ISO_COS: CGFloat = 0.8660254 // cos(30°)
let ISO_SIN: CGFloat = 0.5       // sin(30°)
func iso(_ x: CGFloat, _ y: CGFloat, _ z: CGFloat, cx: CGFloat, cy: CGFloat, s: CGFloat = 1.0) -> CGPoint {
    CGPoint(x: cx + (x - y) * ISO_COS * s, y: cy + (x + y) * ISO_SIN * s - z * s)
}
```

- **Lighting rule:** Shade 3 visible faces using one consistent directional light — top face brightest (`1.15–1.25×`), left face midtone (`0.82–0.90×`), right face shadow (`0.60–0.70×`).
- **Best engines:** Swift CoreGraphics/CoreText (fastest on macOS + native Arabic RTL ligatures), Python Pillow/OpenCV, or SVG/Canvas.
- **Depth ordering:** Always draw floor grids first, then back-to-front `(x + y)` painter's algorithm order, then floating icons/gems above pedestals.

---

## 2. True 3D WebGL (Three.js + Playwright-Core + System Chrome)

Setup once in any tools folder (reuses already-installed Chrome — no huge Chromium download):

```bash
npm install three playwright-core
```

Mandatory deterministic contract inside `scene.html`:
- Set `preserveDrawingBuffer: true` on `THREE.WebGLRenderer`.
- Drive **all** camera orbits, mesh transforms, shaders, and HTML/CSS overlays (including native browser RTL Arabic/Turkish/Latin typography!) strictly from **`window.seek(seconds)`**.
- Set `window.__READY__ = true` after the initial frame renders.
- Capture frame-by-frame with `playwright-core` using CDP `Page.captureScreenshot` piped into `ffmpeg -f image2pipe -vcodec png` + `master_audio.wav`.
- Chrome flags for reliable headless WebGL on macOS/Linux:
  `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`.

---

## 3. 2D Character Animation (Analytic 2-Bone IK + Real VO Lip-Sync)

Procedural explainer characters (Kurzgesagt / Vox / flat editorial style) feel alive when driven by real kinematics rather than rigid rotation:

```swift
// Analytic 2-bone IK (law of cosines): exact limb lengths, natural elbow/knee bend
func solveTwoBoneIK(root: CGPoint, target: CGPoint, len1: CGFloat, len2: CGFloat, bendSign: CGFloat) -> (mid: CGPoint, end: CGPoint)
```

Mandatory acting checklist:
1. **Breathing loop:** Subtle torso/shoulder rise (`sin(t * 2.4) * 4px`) so characters never freeze.
2. **Natural blinking:** Close eyes for `~0.14s` every `3.2–3.8s` (offset phases per character).
3. **Real VO lip-sync:** Drive mouth height directly from `assets/vo_envelope.json` exported by [scripts/build_audio_mix.py](../scripts/build_audio_mix.py) (30fps smoothed RMS amplitude of `vo_master.wav`).
4. **Focus & staging:** Slightly dim the non-speaking character (`alpha: 0.55–0.70`) while animating the speaker's gestures toward the relevant floating prop/card.
