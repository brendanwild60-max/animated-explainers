"""Build subtitles (jupiter.srt) from vo-script.txt and the clip start times used in index.html."""
import re
import subprocess

STARTS = {"01": 0.8, "02": 13.0, "03": 17.6, "04": 29.6, "05": 45.8, "06": 68.6,
          "07": 85.0, "08": 98.0, "09": 119.2, "10": 137.4, "11": 157.0, "12": 173.2}


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout
    return float(out.strip())


def chunks(text, limit=84):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    out = []
    for p in parts:
        while len(p) > limit:
            cut = p.rfind(", ", 0, limit)
            cut = cut + 1 if cut > 20 else p.rfind(" ", 0, limit)
            out.append(p[:cut].strip())
            p = p[cut:].strip()
        if p:
            out.append(p)
    return out


def ts(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


cues = []
for line in open("vo-script.txt", encoding="utf-8"):
    cid, text = line.rstrip("\n").split("|", 1)
    start, dur = STARTS[cid], duration(f"vo/{cid}.mp3") - 0.3
    pieces = chunks(text)
    total = sum(len(p) for p in pieces)
    t = start
    for p in pieces:
        d = dur * len(p) / total
        cues.append((t, t + d, p))
        t += d

with open("jupiter.srt", "w", encoding="utf-8") as f:
    for i, (a, b, p) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{p}\n\n")
print(len(cues), "cues")
