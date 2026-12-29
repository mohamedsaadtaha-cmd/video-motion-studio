# Phase 4A: Narration, Voiceover Generation & Audio Mixing

Every video with spoken narration follows the **Audio-Drives-Picture** workflow: lock the voiceover
audio and measure exact per-scene durations *before* rendering video frames so typography, callouts,
and transitions land on the spoken word—never clipped or rushed.

---

## 1. Mandatory Narration Mode (Decided in Phase 1 Intake)

Always confirm one of these three modes before building the timeline:

| Mode | Description | When to Use |
| :--- | :--- | :--- |
| **A. Music + SFX Only** | Instrumental bed + scene-synced transition hits | Silent social loops, bold visual teasers, ambient backgrounds |
| **B. User-Supplied VO** | User provides recorded audio (`.wav`, `.mp3`, `.m4a`) | Brand spokespeople, founder videos, studio voiceovers |
| **C. Generated TTS VO** | Synthesize narration locally/free per scene, measure durations, sync visuals | Explainers, narrated reels, multilingual promos, rapid drafts |

---

## 2. Free & Local-First TTS Engine Hierarchy

Never call paid cloud TTS APIs unless the user explicitly opts in. Use this free hierarchy:

1. **`edge-tts` (Recommended Free Neural TTS — High Quality, Multilingual)**
   - Install once: `python3 -m pip install --user edge-tts`
   - Natural neural voices for Arabic, English, Turkish, and 100+ locales:
     - **Arabic (Egypt — warm & authoritative):** `ar-EG-ShakirNeural` (male), `ar-EG-SalmaNeural` (female)
     - **Arabic (Saudi / Gulf):** `ar-SA-HamedNeural` (male), `ar-SA-ZariyahNeural` (female)
     - **Arabic (UAE / Levant):** `ar-AE-HamdanNeural`, `ar-JO-TaimNeural`, `ar-LB-RamiNeural`
     - **English (US / UK):** `en-US-AndrewMultilingualNeural`, `en-US-GuyNeural`, `en-US-AriaNeural`, `en-GB-RyanNeural`
     - **Turkish:** `tr-TR-AhmetNeural`, `tr-TR-EmelNeural`
   - List all voices: `python3 -m edge_tts --list-voices`
   - Note: Requires internet access to the free Edge Read-Aloud endpoint; if offline, fall back to Tier 2.

2. **Offline Neural TTS (Piper / Kokoro)**
   - Best when running 100% air-gapped with high quality once local voice weights are downloaded.

3. **macOS Built-In `say` (100% Offline Fallback — Zero Install)**
   - Arabic: `say -v Majed -r 165 -o out.aiff "..."` (convert to 48 kHz WAV via FFmpeg)
   - English: `say -v Daniel` / `Samantha` / `Rishi`
   - Use when offline or for rapid scratch timing tracks.

4. **Kinocut MCP Tools**
   - `hyperframes_tts` (local Hyperframes TTS when installed)
   - `sound_voice_batch` (local caption speech batch helper)
   - `video_ai_transcribe` / `hyperframes_transcribe` (extract exact word-level timestamps from any VO file)

5. **Explicit User Opt-In Only (Cloud TTS)**
   - Only use cloud/API voices (e.g., Gemini TTS, ElevenLabs) when explicitly requested by the user.

---

## 3. Per-Scene "Audio-Drives-Picture" Pipeline

Never generate one giant rushed blob of speech and hope it fits hardcoded timestamps. Instead:

1. **Write Clean Spoken Script (`vo_script` per scene):**
   - Short, punchy spoken sentences matching `~130–150 WPM` (Arabic slightly slower: `~115–135 WPM` for clear articulation).
   - Spell out awkward abbreviations if a TTS engine mispronounces them (or test with a quick `ffprobe` listen).
2. **Synthesize Per-Scene Clips (`assets/vo/S01.mp3`, `S02.mp3`, ...):**
   - Example with `edge-tts`:
     ```bash
     python3 -m edge_tts --voice ar-EG-ShakirNeural --rate="+0%" --text "..." --write-media assets/vo/S01.mp3
     ```
3. **Measure Exact Duration of Every Clip (`ffprobe`):**
   ```bash
   ffprobe -v error -show_entries format=duration -of csv=p=0 assets/vo/S01.mp3
   ```
4. **Lock Scene Start/End Times With Breathing Room:**
   - Add `0.25s–0.45s` lead-in pause before speech starts on a new visual cut.
   - Add `0.40s–0.80s` tail hold after the final word (and `1.5s–2.5s` on the CTA end-card).
   - Update `shotlist.json` and renderer `SCENES` array to match the measured audio timeline so **no spoken word is ever truncated**.
5. **Place Clips on a Master 48 kHz Stereo VO Track:**
   - Position each clip at its exact `vo_start_sec` using FFmpeg `adelay` + `amix` (or Kinocut `audio_compose`).

---

## 4. Music Bed, Sidechain Ducking & Mastering

- **Voice First:** VO should sit clearly above music with zero masking.
- **Music Bed Level:** Keep background music at **`-18 dB` to `-22 dB`** relative to VO during speech (or use smooth sidechain ducking via FFmpeg `sidechaincompress` / Kinocut `video_duck_audio`).
  ```bash
  # Example sidechain ducking: music gently dips when VO speaks
  ffmpeg -y -i music.wav -i vo_master.wav -filter_complex \
    "[1:a]asplit=2[vo][sc]; \
     [0:a]volume=0.22[mus]; \
     [mus][sc]sidechaincompress=threshold=0.025:ratio=6:attack=40:release=320[ducked]; \
     [ducked][vo]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[mix]; \
     [mix]loudnorm=I=-14:TP=-1.5:LRA=11[out]" \
    -map "[out]" -c:a aac -ar 48000 -b:a 256k master_audio.m4a
  ```
- **Target Loudness:** **`-14.0 LUFS ± 1.0 LU`**, True Peak **`≤ -1.0 dBTP`**, `48 kHz` Stereo AAC.
- **Silence Check:** Always inspect the resulting master duration with `ffprobe` to ensure the final spoken syllable finishes cleanly before the fade-out.
