import json, pathlib, subprocess

ROOT = pathlib.Path(__file__).parent
segs = json.loads((ROOT / "segments.json").read_text(encoding="utf-8"))
GAP = 0.6  # 段间停顿，与 scene.budget 的余量对应

def ts(sec):
    h, rem = divmod(sec, 3600); m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")

# 字幕 SRT：段内按句拆分，时长按字数比例分配，避免整段字幕糊成一坨
import re
lines, t, idx = [], 0.0, 1
for s in segs:
    parts = [p for p in re.split(r"(?<=[。？；])", s["text"]) if p.strip()]
    total_chars = sum(len(p) for p in parts)
    cur = t
    for p in parts:
        dur = s["duration"] * len(p) / total_chars
        lines += [str(idx), f"{ts(cur)} --> {ts(cur + dur)}", p.strip(), ""]
        idx += 1; cur += dur
    t += s["duration"] + GAP
(ROOT / "subtitles.srt").write_text("\n".join(lines), encoding="utf-8")

# 音频拼接：每段后补 GAP 静音
inputs, filters = [], []
for i, s in enumerate(segs):
    inputs += ["-i", s["file"]]
    filters.append(f"[{i}:a]apad=pad_dur={GAP}[a{i}]")
filters.append("".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1[aout]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                "-filter_complex", ";".join(filters), "-map", "[aout]",
                str(ROOT / "narration.mp3")], check=True)

video = ROOT / "media/videos/scene/720p30/ProjectilePilot.mp4"
out = ROOT / "平抛运动-样片v2-慢速版.mp4"
style = ("FontName=Noto Sans CJK SC,FontSize=15,Bold=1,PrimaryColour=&HFFFFFF,"
         "OutlineColour=&H80000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=28,Alignment=2")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(ROOT / "narration.mp3"),
                "-vf", f"subtitles={ROOT}/subtitles.srt:force_style='{style}'",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                "-shortest", str(out)], check=True)
print(out)
