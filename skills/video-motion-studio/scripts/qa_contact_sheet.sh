#!/usr/bin/env bash
# qa_contact_sheet.sh — Local Visual Motion Critic & Audio Loudness QA helper
# Usage: bash qa_contact_sheet.sh <input_video> [output_qa_dir]

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <input_video> [output_qa_dir]" >&2
  exit 1
fi

INPUT_VIDEO="$1"
QA_DIR="${2:-./qa}"

if [[ ! -f "$INPUT_VIDEO" ]]; then
  echo "Error: Input video not found: $INPUT_VIDEO" >&2
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1 || ! command -v ffprobe >/dev/null 2>&1; then
  echo "Error: ffmpeg and ffprobe are required for local QA." >&2
  exit 1
fi

mkdir -p "$QA_DIR"

AUDIT_FILE="$QA_DIR/media_audit.txt"
CONTACT_SHEET="$QA_DIR/contact_sheet.png"

# 1. Probe video & audio stream metadata
DURATION=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$INPUT_VIDEO")
{
  echo "=== VIDEO MOTION STUDIO — TECHNICAL & AUDIO QA AUDIT ==="
  echo "File: $INPUT_VIDEO"
  echo "Timestamp: $(date -u +"%Y-%m-%dT%H:%M:%SZ")"
  echo ""
  echo "--- Stream Metadata ---"
  ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate,avg_frame_rate,sample_rate,channels,bit_rate -of default=noprint_wrappers=1 "$INPUT_VIDEO"
} > "$AUDIT_FILE"

# 2. Generate 4x3 (12-frame) timestamped flipbook contact sheet
SAMPLE_FPS=$(awk -v d="$DURATION" 'BEGIN { if (d <= 0) d = 1; printf "%.6f", 12.0 / d }')

ffmpeg -y -v error -i "$INPUT_VIDEO" \
  -vf "fps=${SAMPLE_FPS},scale=480:-2,drawtext=text='%{pts\:hms}':x=10:y=10:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.65,tile=4x3:padding=8:margin=8:color=0x111111" \
  -frames:v 1 "$CONTACT_SHEET"

# 3. Extract 3 key checkpoint stills (Hook ~1s, Midpoint 50%, End ~95%)
HOOK_TS=$(awk -v d="$DURATION" 'BEGIN { t = (d > 1.5) ? 1.0 : d * 0.2; printf "%.3f", t }')
MID_TS=$(awk -v d="$DURATION" 'BEGIN { printf "%.3f", d * 0.5 }')
END_TS=$(awk -v d="$DURATION" 'BEGIN { t = (d > 0.5) ? d - 0.4 : d * 0.9; if (t < 0) t = 0; printf "%.3f", t }')

ffmpeg -y -v error -ss "$HOOK_TS" -i "$INPUT_VIDEO" -frames:v 1 "$QA_DIR/hook_still.png"
ffmpeg -y -v error -ss "$MID_TS"  -i "$INPUT_VIDEO" -frames:v 1 "$QA_DIR/mid_still.png"
ffmpeg -y -v error -ss "$END_TS"  -i "$INPUT_VIDEO" -frames:v 1 "$QA_DIR/end_still.png"

# 4. Measure EBU R128 loudness if an audio stream is present
HAS_AUDIO=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$INPUT_VIDEO" | head -n 1 || true)
{
  echo ""
  echo "--- Audio Loudness (Target: -14.0 LUFS +/- 1.0, True Peak <= -1.0 dBTP) ---"
  if [[ -n "$HAS_AUDIO" ]]; then
    ffmpeg -hide_banner -i "$INPUT_VIDEO" -af "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=summary" -f null - 2>&1 | grep -E "Input Integrated|Input True Peak|Input LRA|Input Threshold" || echo "Loudness summary unavailable"
  else
    echo "No audio stream detected."
  fi
} >> "$AUDIT_FILE"

echo "QA complete:"
echo "  Contact sheet: $CONTACT_SHEET"
echo "  Key stills:    $QA_DIR/hook_still.png, $QA_DIR/mid_still.png, $QA_DIR/end_still.png"
echo "  Media audit:   $AUDIT_FILE"
