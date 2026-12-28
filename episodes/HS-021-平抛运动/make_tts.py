import json, subprocess, pathlib

ROOT = pathlib.Path(__file__).parent
# edge-tts 在本机网络超时（speech.platform.bing.com 连不上），改用 Muse 内置 TTS。
# 中文女声、温暖友好；换音色改这里即可。
VOICE = "avocado_v2:MAI_01_zh_cn_2dcea7d1"

segs = json.loads((ROOT / "narration.json").read_text(encoding="utf-8"))
outdir = ROOT / "audio"; outdir.mkdir(exist_ok=True)
meta = []
for s in segs:
    mp3 = outdir / f"seg{s['id']:02d}.mp3"
    subprocess.run(["/opt/hatch/bin/tts", "speak", "--voice", VOICE,
                    "--language", "zh", "--speed", "85",
                    "--output", str(mp3), "--text-stdin"],
                   input=s["text"].encode(), check=True, capture_output=True)
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(mp3)]).decode().strip())
    meta.append({**s, "file": str(mp3), "duration": dur})
    print(s["id"], s["title"], round(dur, 2), "s")
(ROOT / "segments.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print("total", round(sum(m["duration"] for m in meta), 2), "s")
