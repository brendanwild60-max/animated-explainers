# Animated explainers

Short 3D explainer videos made as web pages. Each page animates a
scene in the browser and is exported frame by frame into a video with voiceover and captions.

| Folder | Video | Made with |
|---|---|---|
| `jupiter` | What If You Fell Into Jupiter? | Three.js, voiceover, generated captions (`make_srt.py`) |
| `trebuchet` | How a Medieval Trebuchet Actually Threw a 100 kg Stone | Three.js, voiceover, generated captions |
| `pirate-treasure` | Captain Barnacle and the Buried Gold | Three.js, two Kokoro voices (narrator and pirate) generated offline (`kokoro_say.py`) |
| `water-cycle-3d` | The Water Cycle | A single interactive Three.js page |

## Run one

```powershell
cd jupiter
python server.py        # serves the page at http://127.0.0.1:8765
```

`server.py` also accepts the frames and audio the page sends while it records, so ffmpeg can
turn them into an MP4. `vo-script.txt` is the narration and `youtube-upload.md` holds the
title, description and tags.

Rendered videos, voice files and models are not in the repo.

Built by directing Claude Code, an AI coding assistant.
