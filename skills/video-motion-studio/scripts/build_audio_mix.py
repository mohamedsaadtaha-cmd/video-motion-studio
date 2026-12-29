#!/usr/bin/env python3
"""
Reusable Audio-Drives-Picture mixer for video-motion-studio.
Reads vo_manifest.json, places per-scene VO clips accurately, synthesizes a mood-matched
music bed (luxury | cinematic | playful), applies sidechain ducking under speech,
masters to -14 LUFS / -1.5 dBTP, and exports a 30fps RMS envelope JSON for lip-sync.

Usage:
  python3 build_audio_mix.py <vo_manifest.json> <output_dir> [mood] [fps]
"""
import json
import math
import os
import subprocess
import sys
import wave
import numpy as np

SR = 48000


def synth_music_bed(duration: float, mood: str, scene_starts: list[float], out_wav: str):
    n = int(math.ceil(duration * SR))
    t = np.arange(n, dtype=np.float64) / SR
    rng = np.random.default_rng(2026)
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    if mood == "luxury":
        chords = [
            [146.83, 174.61, 220.00, 261.63],  # Dm7
            [130.81, 164.81, 196.00, 246.94],  # Cmaj7
            [116.54, 146.83, 174.61, 220.00],  # Bbmaj7
            [110.00, 146.83, 164.81, 220.00],  # Asus4
        ]
        bar = 4.5
        bpm = 84.0
        amp = 0.25
    elif mood == "cinematic":
        chords = [
            [110.00, 164.81, 220.00, 261.63],  # Am
            [87.31,  130.81, 174.61, 220.00],  # F
            [130.81, 196.00, 261.63, 329.63],  # C
            [98.00,  146.83, 196.00, 246.94],  # G
        ]
        bar = 5.0
        bpm = 92.0
        amp = 0.27
    else:  # playful / warm storytelling
        chords = [
            [174.61, 220.00, 261.63, 329.63],  # Fmaj7
            [196.00, 246.94, 293.66, 392.00],  # G6
            [164.81, 196.00, 246.94, 329.63],  # Em7
            [146.83, 220.00, 261.63, 329.63],  # Dm9
        ]
        bar = 3.5
        bpm = 104.0
        amp = 0.26

    # Warm pad / Rhodes progression
    num_bars = int(math.ceil(duration / bar))
    for b in range(num_bars):
        t0 = b * bar
        t1 = min(duration, (b + 1) * bar)
        i0, i1 = int(t0 * SR), int(t1 * SR)
        if i1 <= i0:
            continue
        st = t[i0:i1] - t0
        seg = i1 - i0
        if mood == "playful":
            env = (1.0 - np.exp(-st * 28.0)) * np.exp(-st * 0.48)
        else:
            fade = min(int(0.6 * SR), seg // 3)
            env = np.ones(seg, dtype=np.float64)
            if fade > 0:
                env[:fade] = np.linspace(0, 1, fade) ** 1.4
                env[-fade:] = np.linspace(1, 0, fade) ** 1.4
        chord = chords[b % len(chords)]
        cl = np.zeros(seg, dtype=np.float64)
        cr = np.zeros(seg, dtype=np.float64)
        for idx, freq in enumerate(chord):
            det = 1.0 + (0.0018 if idx % 2 == 0 else -0.0018)
            cl += 0.80 * np.sin(2.0 * np.pi * freq * st) + 0.14 * np.sin(4.0 * np.pi * freq * st)
            cr += 0.80 * np.sin(2.0 * np.pi * (freq * det) * st) + 0.14 * np.sin(4.0 * np.pi * (freq * det) * st)
        left[i0:i1] += (cl / len(chord)) * env * amp
        right[i0:i1] += (cr / len(chord)) * env * amp

    # Subtle rhythmic pulse
    beat = 60.0 / bpm
    bi = 0
    while True:
        bt = bi * beat
        if bt >= duration - 1.2:
            break
        i0 = int(bt * SR)
        kl = int(0.14 * SR)
        i1 = min(n, i0 + kl)
        kt = np.arange(i1 - i0, dtype=np.float64) / SR
        if bi % 2 == 0:
            f = 48.0 + 58.0 * np.exp(-kt * 28.0)
            ph = 2.0 * np.pi * np.cumsum(f) / SR
            k = np.sin(ph) * np.exp(-kt * 16.0) * 0.18
            left[i0:i1] += k
            right[i0:i1] += k
        else:
            tick_len = int(0.03 * SR)
            ti1 = min(n, i0 + tick_len)
            tt = np.arange(ti1 - i0, dtype=np.float64) / SR
            nz = np.diff(rng.standard_normal(ti1 - i0), prepend=0.0)
            tk = nz * np.exp(-tt * 100.0) * 0.04
            left[i0:i1] += tk * 0.6 if ti1 == i1 else 0
            left[i0:ti1] += tk * 0.6
            right[i0:ti1] += tk * 0.4
        bi += 1

    # Subtle scene-transition accent chime
    for s_idx, st_sec in enumerate(scene_starts):
        i0 = int(st_sec * SR)
        sl = int(0.32 * SR)
        i1 = min(n, i0 + sl)
        if i1 <= i0:
            continue
        st = np.arange(i1 - i0, dtype=np.float64) / SR
        ch_f = 523.25 if mood == "luxury" else (440.0 if mood == "cinematic" else 587.33)
        ch = np.sin(2.0 * np.pi * ch_f * st) * np.exp(-st * 12.0) * 0.06
        left[i0:i1] += ch
        right[i0:i1] += ch * 0.9

    # Fade in & out
    fi = min(int(0.15 * SR), n // 10)
    fo = min(int(1.8 * SR), n // 4)
    left[:fi] *= np.linspace(0, 1, fi)
    right[:fi] *= np.linspace(0, 1, fi)
    left[-fo:] *= np.linspace(1, 0, fo) ** 1.6
    right[-fo:] *= np.linspace(1, 0, fo) ** 1.6

    stereo = np.stack([left, right], axis=1)
    peak = np.max(np.abs(stereo))
    if peak > 0.85:
        stereo *= 0.85 / peak
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((stereo * 32767.0).astype(np.int16).tobytes())


def export_vo_envelope(vo_wav: str, fps: int, duration: float, out_json: str):
    with wave.open(vo_wav, "rb") as wf:
        ch = wf.getnchannels()
        sr = wf.getframerate()
        raw = wf.readframes(wf.getnframes())
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch == 2:
        samples = samples.reshape(-1, 2).mean(axis=1)

    total_frames = int(math.ceil(duration * fps))
    spf = max(1, int(sr / fps))
    env = []
    for f in range(total_frames):
        s0 = f * spf
        s1 = min(len(samples), s0 + spf)
        if s1 <= s0:
            env.append(0.0)
        else:
            rms = float(np.sqrt(np.mean(samples[s0:s1] ** 2)))
            env.append(rms)
    arr = np.array(env, dtype=np.float32)
    p95 = float(np.percentile(arr[arr > 0.005], 95)) if np.any(arr > 0.005) else 1.0
    norm = np.clip(arr / max(p95, 1e-4), 0.0, 1.0)
    # Smooth slightly for natural jaw motion
    out = []
    prev = 0.0
    for v in norm:
        cur = 0.55 * float(v) + 0.45 * prev
        out.append(round(cur, 3))
        prev = cur
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(out, f)


def main():
    if len(sys.argv) < 3:
        print("Usage: build_audio_mix.py <vo_manifest.json> <output_dir> [mood] [fps]", file=sys.stderr)
        sys.exit(1)
    manifest_path = sys.argv[1]
    out_dir = sys.argv[2]
    mood = sys.argv[3] if len(sys.argv) > 3 else "luxury"
    fps = int(sys.argv[4]) if len(sys.argv) > 4 else 30

    with open(manifest_path, "r", encoding="utf-8") as f:
        man = json.load(f)
    duration = float(man["total_duration_sec"])
    scenes = man["scenes"]
    scene_starts = [float(s["scene_start_sec"]) for s in scenes]

    os.makedirs(out_dir, exist_ok=True)
    music_wav = os.path.join(out_dir, "music_bed.wav")
    vo_wav = os.path.join(out_dir, "vo_master.wav")
    master_wav = os.path.join(out_dir, "master_audio.wav")
    env_json = os.path.join(out_dir, "vo_envelope.json")

    synth_music_bed(duration, mood, scene_starts, music_wav)

    # Build FFmpeg adelay+amix command for VO master
    cmd = ["ffmpeg", "-y", "-v", "error"]
    fc_parts = []
    labels = []
    for idx, sc in enumerate(scenes):
        cmd += ["-i", sc["voiceover_file"]]
        delay_ms = int(round(float(sc["vo_start_sec"]) * 1000.0))
        lbl = f"a{idx}"
        fc_parts.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={delay_ms}|{delay_ms}[{lbl}]")
        labels.append(f"[{lbl}]")
    fc_parts.append(f"{''.join(labels)}amix=inputs={len(scenes)}:duration=longest:dropout_transition=0:normalize=0,apad=whole_dur={duration:.3f}[vo]")
    cmd += ["-filter_complex", ";".join(fc_parts), "-map", "[vo]", "-t", f"{duration:.3f}", "-c:a", "pcm_s16le", vo_wav]
    subprocess.check_call(cmd)

    # Sidechain-ducked mix + -14 LUFS / -1.5 dBTP mastering
    duck_cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", music_wav, "-i", vo_wav,
        "-filter_complex",
        "[1:a]volume=1.35,asplit=2[vo][sc];"
        "[0:a]volume=0.22[mus];"
        "[mus][sc]sidechaincompress=threshold=0.02:ratio=6:attack=35:release=320[ducked];"
        "[ducked][vo]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[mix];"
        "[mix]loudnorm=I=-14:TP=-1.5:LRA=11[out]",
        "-map", "[out]", "-t", f"{duration:.3f}", "-c:a", "pcm_s16le", "-ar", "48000",
        master_wav,
    ]
    subprocess.check_call(duck_cmd)
    export_vo_envelope(vo_wav, fps, duration, env_json)
    print(f"Audio mix ready: {master_wav} ({duration:.2f}s) | envelope: {env_json}")


if __name__ == "__main__":
    main()
