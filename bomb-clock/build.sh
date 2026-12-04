#!/usr/bin/env bash
# One command, the whole film: re-times everything from the voiceover and rebuilds every plate, the print and the mix.
#
#   ./build.sh            uses audio/vo_raw.wav if it exists (your recording), else the scratch read in audio/vo.wav
#   ./build.sh --mix      audio only: SFX, VO clean-up, duck, master, SRT and the MP4 from the existing master frames
#
# Needs: python3 (librosa, faster-whisper), lemo-opuscar in $LIB with its .venv, Blender 4 + xvfb-run, Manim 0.22,
# Node 22 with the physics/ and remotion/ installs, Chromium for Playwright, tools/ffmpeg7. About 2.5 h on 4 CPU cores.
set -euo pipefail
cd "$(dirname "$0")"
export LIB="${LIB:-/root/lemo-opuscar}"
FF=tools/ffmpeg7/ffmpeg
PY_LEMO="$LIB/.venv/bin/python"

step() { printf '\n== %s\n' "$*"; }
serve() {   # the local file server every renderer reads plates from (127.0.0.1:8787)
  curl -s -o /dev/null http://127.0.0.1:8787/analysis/cues.json || { nohup node tools/serve.mjs "$PWD" 8787 > tools/serve.log 2>&1 & sleep 1; }
}

mix_and_encode() {
  step "sound design, VO clean-up, sidechain duck, master (-14 LUFS, <= -1 dBTP)"
  "$PY_LEMO" audio/mix.py
  step "captions file"
  python3 tools/srt.py
  step "encode the delivery MP4 (and a no-VO version for the voice session)"
  "$FF" -y -v error -framerate 30 -i out/master/%05d.png -i audio/mix.wav -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p \
    -c:a aac -b:a 320k -movflags +faststart -shortest out/bomb-clock-final.mp4
  # share copy (about 10 Mbps, grain-tuned: the CRF 16 file is ~88 Mbps because the riso grain changes every frame)
  "$FF" -y -v error -framerate 30 -i out/master/%05d.png -i audio/mix.wav -c:v libx264 -preset slow -tune grain -b:v 10M -maxrate 14M \
    -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart -shortest out/bomb-clock-share.mp4
  "$FF" -y -v error -framerate 30 -i out/master/%05d.png -i audio/mix_novo.wav -c:v libx264 -preset slow -tune grain -b:v 10M -maxrate 14M \
    -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart -shortest out/bomb-clock-novo.mp4
  cp audio/mix.wav remotion/public/audio/mix.wav
  "$FF" -y -v error -i out/master/01334.png -frames:v 1 out/cover.png
}
if [[ "${1:-}" == "--mix" ]]; then mix_and_encode; exit 0; fi

serve
if [[ -f audio/vo_raw.wav ]]; then
  step "your VO: audio/vo_raw.wav -> audio/vo.wav (48 kHz mono, untouched otherwise; clean-up happens in the mix)"
  "$FF" -y -v error -i audio/vo_raw.wav -ac 1 -ar 48000 audio/vo.wav
fi

step "timing brain, VO stage (Whisper words, phrase plan)"
python3 analysis/analyze_audio.py vo
step "score from the plan (86 BPM, D minor, silence and sections keyed to the voice)"
"$PY_LEMO" music/score.py
step "timing brain, cues stage (beats, onsets, heartbeat kicks, cut snapping) -> analysis/cues.json"
python3 analysis/analyze_audio.py cues

step "Manim plates"
( cd manim && rm -rf media/images/scenes \
  && manim --config_file config_wide.cfg -o BombCurve scenes.py BombCurve \
  && manim --config_file config.cfg -o RingClock scenes.py RingClock \
  && manim --config_file config.cfg -o CellToDNA scenes.py CellToDNA )

step "Blender: eye.blend, then S01 / S14 plates and the face-on stills (EEVEE, background mode)"
xvfb-run -a blender -b -P blender/build_eye.py
rm -rf blender/renders/S01 blender/renders/S14
for m in s01 s14 stills; do xvfb-run -a blender -b blender/eye.blend -P blender/render_eye.py -- "$m"; done

step "react-three-rapier captures (deterministic, SwiftShader)"
( cd physics && npx vite build && (nohup npx vite preview --port 5174 --host 127.0.0.1 > preview.log 2>&1 &) && sleep 3 \
  && for s in s04 s07 s08 s11; do rm -rf "renders/${s^^}"; node capture.mjs "$s"; done )

step "Remotion pass 1 (tone | solid | objects) and pass 2 (the riso print = the master PNG sequence)"
node tools/render_pass.mjs Layers out/pass1 0 '' 3
node tools/render_pass.mjs BombClock out/master --stale 2

mix_and_encode
step "done: out/bomb-clock-final.mp4"
