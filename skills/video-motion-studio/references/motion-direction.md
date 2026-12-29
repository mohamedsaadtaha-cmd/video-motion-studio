# Phase 2: Concept & Motion Direction

Synthesizes film-production direction (`cinematic-ui`), veteran motion-designer restraint (`skills-for-antigravity`),
and philosophy-first UI/motion engineering (`LottieFiles/motion-design-skill`).

---

## 1. Cast a Director & Choose a Medium

Before picking colors or components, establish a coherent physical/visual **Medium** so the video never
looks like a generic template:

- **Editorial Ink & Paper** — Matte off-white stock, razor typography, highlight markers, halftone/paper grain, Vox-style cutouts.
- **Precision Instrument / Drafting HUD** — Architectural grids, hairline rules, tabular numerals, crisp micro-detents, zero fluff.
- **Optical 3D / Macro Studio** — Softbox specular highlights, depth-of-field parallax, glass/anodized surfaces, slow deliberate camera moves.
- **2.5D Collage & Documentary** — Layered archival imagery, subtle parallax depth, masked reveals, taped/pinned callouts.
- **Kinetic Bold / Swiss Poster** — High-contrast typographic blocks, asymmetric grids, rhythmic hard cuts and snap eases.
- **Expressive 2D / Character Acting** — 2-bone IK limb rigs, squash-and-stretch anticipation, overlapping follow-through (no stiff puppet rotation).

---

## 2. Lock One Motion Personality Archetype (90% Consistency Rule)

Choose **one** primary archetype and enforce it across at least 90% of scenes and transitions:

| Archetype | Element Duration | Signature Easing | Overshoot / Physics | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Playful** | `150–300ms` | `ease-out-back` / bouncy spring | `10–20%` (squash & stretch allowed) | Consumer apps, onboarding, upbeat social, character explainers |
| **Premium / Luxury** | `350–600ms` | `cubic-bezier(0.4, 0, 0.2, 1)` | `0%` (silky, zero bounce) | Luxury brands, flagship product launches, editorial films |
| **Corporate / Professional** | `200–400ms` | `cubic-bezier(0.2, 0, 0, 1)` | `0–3%` (decisive, clean settle) | B2B SaaS, data-viz, investor decks, fintech, healthcare |
| **Energetic / Dynamic** | `100–250ms` | `ease-out-expo` (`cubic-bezier(0.16, 1, 0.3, 1)`) | `15–30%` (bold snaps, whip transitions) | Sports, promos, trailers, short-form social hooks |

---

## 3. The 8-Step Motion Checklist

Run every major scene or hero element through these 8 checks before coding:

1. **Purpose:** Why does this move? (Guide eye, reveal hierarchy, show cause-and-effect, or shift emotion.) If there is no answer, keep it still.
2. **Emotion:** What should the viewer feel in this beat? (Clarity, tension, awe, urgency, relief.)
3. **Personality:** Does this match our locked archetype?
4. **Properties:** Prefer GPU-friendly, crisp transforms (`translate`, `scale`, `rotate`, `clip-path`, `opacity`). Combine at least two (e.g., subtle `translateY(18px)` + `opacity` or masked `clip-path` wipe) instead of flat fades.
5. **Duration:** Match travel distance and mass—larger objects move slower; micro-elements snap faster.
6. **Easing:**
   - **Entrances:** Decelerate (`ease-out`) so elements arrive responsively and settle with weight.
   - **Exits:** Accelerate (`ease-in`) so departing elements clear the stage cleanly.
   - **State/Camera Shifts:** Asymmetric `ease-in-out` (`cubic-bezier(0.65, 0, 0.35, 1)`).
   - **Spatial Movement:** **Never use `linear`** for spatial motion (reserve `linear` only for continuous opacity dissolves, progress bars, or constant ambient texture loops).
7. **Choreography:** Stagger sibling elements by `40–120ms`; give secondary/child elements `50–150ms` follow-through; never animate 10 unrelated things simultaneously.
8. **QA:** Verify readability during motion, hold time for reading (`≥ 180–220 WPM` or ~0.35s per word minimum), and zero dead freezes.

---

## 4. The 3-Second Hook Rule

The first `0.0s–3.0s` must earn attention immediately:
- Start **in motion** or on a high-contrast visual question/claim (never a 2-second fade from black into a tiny centered logo).
- Put the core visual subject or boldest stat/hook on screen within `0.5s–1.5s`.

---

## 5. Anti-Patterns & Cliché Blacklist

Explicitly avoid these lazy defaults:

| Cliché / Anti-Pattern | Why It Fails | Professional Replacement |
| :--- | :--- | :--- |
| **Generic bounce on everything** | Destroys credibility and clashes with brand tone | Match overshoot strictly to the chosen Archetype (`0%` for Premium/Corporate) |
| **Unmotivated typewriter text** | Slow, tiring to read, looks like a default template | Masked line/word reveal (`clip-path` + `translateY`) with `ease-out-expo` |
| **Linear spatial slides** | Looks robotic and cheap | `ease-out` / `ease-in-out` with subtle arc or parallax depth |
| **Flat opacity-only fades** | Feels like a PowerPoint slideshow | Pair opacity with directional mask, scale (`0.96 → 1.0`), or focal blur |
| **Neon glow / particle soup** | Reduces text legibility and screams AI-generated | Clean typographic hierarchy, controlled contrast, subtle film grain (2–4%) |
| **Dead static holds (>3s)** | Viewer assumes the video froze | Keep subtle micro-motion (camera drift 1–2%, ambient parallax, highlight sweep) |
| **Mixed personalities** | Chaotic, unprofessional brand feel | Lock one easing/duration palette across 90%+ of shots |
