# MetaBox: Zoho Books user-guide videos

Animated screen-walkthrough videos with voiceover, built from the "Master User Guide: Zoho Books + Inventory add-on".
Each video is about 1 to 2 minutes. Topic list and status: [TOPICS.md](TOPICS.md).

## How a video is made
1. **Capture** real Zoho screens (demo org only) in Chrome, 4 zoom quadrants stitched to 1920x945 PNGs, saved to `videos/NN-slug/shots/`.
2. **Script** the narration in `script.json` (one voice, tone through pitch/pace/gain only, `*word*` for emphasis, `[p:0.2]` for pauses).
3. **Voice**: free local TTS (Kokoro-onnx, voice `af_heart`), no ElevenLabs. `shared/build_audio.py` writes the wavs and `timeline.json`.
4. **Animate**: `film.html` is a canvas engine driven by `timeline.json` (camera moves, cursor, click ripples, highlights, typing).
5. **Render**: `shared/render.py` (Playwright + ffmpeg) then `shared/mix.py` (voice + click/key sounds, loudnorm -16 LUFS), then mux with `-c:v copy`.
6. **Check**: `shared/chk.py` reports late clicks and clicks that move while scrolling.

Start a new video by copying `videos/02-item-categories/` (the newest engine) and editing the scene data in `film.html`.
See [STYLE.md](STYLE.md) for the rules every video must follow, and [CLAUDE.md](CLAUDE.md) for how two people (and two Claude accounts) work here at the same time.

## Setup (once per machine)
- Python 3, ffmpeg, Playwright (`pip install playwright soundfile numpy pillow kokoro-onnx`, then `playwright install chromium`).
- Kokoro model files are not in git. Download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the kokoro-onnx GitHub release into `shared/` (they are git-ignored).
- Paths inside the scripts point at `/home/claude/...`. Run from the video folder and adjust the paths at the top of `render.py`, `build_audio.py` and `mix.py` if your layout differs.

## What is not in git
Rendered `.mp4` files, generated `.wav` audio and model files are git-ignored. Share finished videos through the Drive/Project folder instead, and note the file name in TOPICS.md.
