#!/usr/bin/env python3
"""
Reusable per-scene voiceover generator for video-motion-studio (free edge-tts + regional fallback).
Reads a JSON list of {"scene_id", "text"} entries, synthesizes MP3 clips with retries and
optional automatic fallback voices, measures exact durations via ffprobe, and writes vo_manifest.json.

Usage:
  python3 generate_vo_edge.py <scenes_vo.json> <output_dir> [voice] [rate] [fallback_voices_csv]

Example:
  python3 generate_vo_edge.py vo_script.json assets/vo ar-EG-ShakirNeural "+10%" "ar-AE-HamdanNeural,ar-SA-HamedNeural,ar-JO-TaimNeural"
"""
import asyncio
import json
import os
import subprocess
import sys

import edge_tts

DEFAULT_FALLBACKS = {
    "ar": [
        "ar-AE-HamdanNeural",
        "ar-SA-HamedNeural",
        "ar-JO-TaimNeural",
        "ar-EG-ShakirNeural",
        "ar-KW-FahedNeural",
        "ar-QA-MoazNeural",
    ],
    "en": [
        "en-US-AndrewMultilingualNeural",
        "en-GB-OliverNeural",
        "en-US-GuyNeural",
        "en-AU-WilliamMultilingualNeural",
    ],
    "tr": [
        "tr-TR-AhmetNeural",
        "tr-TR-EmelNeural",
    ],
}


def probe_duration(path: str) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "csv=p=0",
            path,
        ],
        text=True,
    ).strip()
    return float(out)


def build_voice_chain(primary: str, extra_csv: str = "") -> list[str]:
    chain = [primary]
    if extra_csv:
        chain.extend([v.strip() for v in extra_csv.split(",") if v.strip()])
    lang = primary.split("-", 1)[0].lower()
    chain.extend(DEFAULT_FALLBACKS.get(lang, []))
    # Deduplicate while preserving order
    seen = set()
    return [v for v in chain if not (v in seen or seen.add(v))]


async def synth_one_with_fallback(text: str, voice_chain: list[str], rate: str, out_mp3: str, retries_per_voice: int = 2) -> str:
    last_err = None
    for v in voice_chain:
        for attempt in range(1, retries_per_voice + 1):
            try:
                comm = edge_tts.Communicate(text=text, voice=v, rate=rate)
                await comm.save(out_mp3)
                if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 512:
                    return v
            except Exception as e:
                last_err = e
                await asyncio.sleep(0.8 * attempt)
        print(f"  [fallback] voice {v} unavailable, trying next...", file=sys.stderr, flush=True)
    raise last_err if last_err else RuntimeError(f"All voices failed for {out_mp3}")


async def synthesize_all(scenes, out_dir: str, voice_chain: list[str], rate: str, lead_in: float = 0.35, tail: float = 0.55, final_tail: float = 2.0):
    os.makedirs(out_dir, exist_ok=True)
    manifest = []
    cursor = 0.0
    active_chain = list(voice_chain)

    for idx, sc in enumerate(scenes):
        sid = sc["scene_id"]
        text = sc["text"]
        out_mp3 = os.path.join(out_dir, f"{sid}.mp3")
        used_voice = await synth_one_with_fallback(text, active_chain, rate, out_mp3)
        # Keep voice consistent across remaining scenes if a fallback kicked in
        if used_voice != active_chain[0]:
            print(f"  [locked fallback voice] {used_voice} for remaining scenes", flush=True)
            active_chain = [used_voice] + [v for v in active_chain if v != used_voice]

        dur = probe_duration(out_mp3)
        scene_lead = sc.get("lead_in", lead_in)
        scene_tail = sc.get("tail", final_tail if idx == len(scenes) - 1 else tail)
        vo_start = round(cursor + scene_lead, 3)
        scene_end = round(vo_start + dur + scene_tail, 3)

        manifest.append({
            "scene_id": sid,
            "voiceover_file": out_mp3,
            "voice_used": used_voice,
            "text": text,
            "scene_start_sec": round(cursor, 3),
            "vo_start_sec": vo_start,
            "vo_duration_sec": round(dur, 3),
            "scene_end_sec": scene_end,
            "scene_duration_sec": round(scene_end - cursor, 3),
        })
        print(f"{sid}: voice={used_voice} | vo={dur:.2f}s | scene=[{cursor:.2f}s -> {scene_end:.2f}s] (vo_start={vo_start:.2f}s)", flush=True)
        cursor = scene_end

    manifest_path = os.path.join(out_dir, "vo_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump({
            "requested_voice": voice_chain[0],
            "voice_used": active_chain[0],
            "rate": rate,
            "total_duration_sec": round(cursor, 3),
            "scenes": manifest,
        }, f, ensure_ascii=False, indent=2)
    print(f"Total narration-driven duration: {cursor:.2f}s -> {manifest_path}", flush=True)


def main():
    if len(sys.argv) < 3:
        print("Usage: generate_vo_edge.py <scenes_vo.json> <output_dir> [voice] [rate] [fallback_voices_csv]", file=sys.stderr)
        sys.exit(1)
    scenes_path = sys.argv[1]
    out_dir = sys.argv[2]
    voice = sys.argv[3] if len(sys.argv) > 3 else "en-US-AndrewMultilingualNeural"
    rate = sys.argv[4] if len(sys.argv) > 4 else "+0%"
    fallback_csv = sys.argv[5] if len(sys.argv) > 5 else ""

    with open(scenes_path, "r", encoding="utf-8") as f:
        scenes = json.load(f)
    chain = build_voice_chain(voice, fallback_csv)
    asyncio.run(synthesize_all(scenes, out_dir, chain, rate))


if __name__ == "__main__":
    main()
