"""Generate speech with Kokoro (offline neural TTS).

Single line:  python kokoro_say.py VOICE SPEED "text" out.wav
Whole script: python kokoro_say.py --script vo-script.txt NARRATOR_VOICE PIRATE_VOICE OUT_DIR
  (script lines look like  id|N|text  or  id|P|text)
"""
import os
import sys

import soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__))
kokoro = Kokoro(os.path.join(HERE, "models", "kokoro-v1.0.onnx"), os.path.join(HERE, "models", "voices-v1.0.bin"))


def say(voice, speed, text, out):
    lang = "en-gb" if voice.startswith("b") else "en-us"
    samples, sr = kokoro.create(text, voice=voice, speed=float(speed), lang=lang)
    sf.write(out, samples, sr)
    print(f"{out}  {len(samples) / sr:.2f}s")


if __name__ == "__main__":
    if sys.argv[1] == "--script":
        script, narrator, pirate, out_dir = sys.argv[2:6]
        os.makedirs(out_dir, exist_ok=True)
        for line in open(script, encoding="utf-8"):
            if not line.strip():
                continue
            vid, who, text = line.rstrip("\n").split("|", 2)
            voice, speed = (narrator, 0.95) if who == "N" else (pirate, 0.92)
            say(voice, speed, text, os.path.join(out_dir, f"{vid}.wav"))
    else:
        say(*sys.argv[1:5])
