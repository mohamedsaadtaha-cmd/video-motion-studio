#!/usr/bin/env python3
"""
Reusable per-scene voiceover generator for video-motion-studio (free edge-tts + offline fallback).
Reads a JSON list of {"scene_id", "text"} entries, synthesizes MP3 clips with retries,
measures exact durations via ffprobe, and writes vo_manifest.json.

Usage:
  python3 generate_vo_edge.py <scenes_vo.json> <output_dir> [voice] [rate]
"""
import asyncio
import json
import os
import subprocess
import sys

import edge_tts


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


async def synth_one_with_retry(text: str, voice: str, rate: str, out_mp3: str, retries: int = 3):
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
            await comm.save(out_mp3)
            if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 512:
                return
        except Exception as e:
            last_err = e
            await asyncio.sleep(1.2 * attempt)
    raise last_err if last_err else RuntimeError(f"Failed to synthesize {out_mp3}")


async def synthesize_all(scenes, out_dir: str, voice: str, rate: str, lead_in: float = 0.35, tail: float = 0.55, final_tail: float = 2.0):
    os.makedirs(out_dir, exist_ok=True)
    manifest = []
    cursor = 0.0

    for idx, sc in enumerate(scenes):
        sid = sc["scene_id"]
        text = sc["text"]
        out_mp3 = os.path.join(out_dir, f"{sid}.mp3")
        await synth_one_with_retry(text, voice, rate, out_mp3)
        dur = probe_duration(out_mp3)

        scene_lead = sc.get("lead_in", lead_in)
        scene_tail = sc.get("tail", final_tail if idx == len(scenes) - 1 else tail)
        vo_start = round(cursor + scene_lead, 3)
        scene_end = round(vo_start + dur + scene_tail, 3)

        manifest.append({
            "scene_id": sid,
            "voiceover_file": out_mp3,
            "text": text,
            "scene_start_sec": round(cursor, 3),
            "vo_start_sec": vo_start,
            "vo_duration_sec": round(dur, 3),
            "scene_end_sec": scene_end,
            "scene_duration_sec": round(scene_end - cursor, 3),
        })
        print(f"{sid}: vo={dur:.2f}s | scene=[{cursor:.2f}s -> {scene_end:.2f}s] (vo_start={vo_start:.2f}s)", flush=True)
        cursor = scene_end

    manifest_path = os.path.join(out_dir, "vo_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump({
            "voice": voice,
            "rate": rate,
            "total_duration_sec": round(cursor, 3),
            "scenes": manifest,
        }, f, ensure_ascii=False, indent=2)
    print(f"Total narration-driven duration: {cursor:.2f}s -> {manifest_path}", flush=True)


def main():
    if len(sys.argv) < 3:
        print("Usage: generate_vo_edge.py <scenes_vo.json> <output_dir> [voice] [rate]", file=sys.stderr)
        sys.exit(1)
    scenes_path = sys.argv[1]
    out_dir = sys.argv[2]
    voice = sys.argv[3] if len(sys.argv) > 3 else "en-US-AndrewMultilingualNeural"
    rate = sys.argv[4] if len(sys.argv) > 4 else "+0%"

    with open(scenes_path, "r", encoding="utf-8") as f:
        scenes = json.load(f)
    asyncio.run(synthesize_all(scenes, out_dir, voice, rate))


if __name__ == "__main__":
    main()
