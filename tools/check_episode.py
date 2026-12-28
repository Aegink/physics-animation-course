#!/usr/bin/env python3
"""G4 自动质检：python3 tools/check_episode.py episodes/HS-021-平抛运动 成片.mp4"""
import json, pathlib, re, subprocess, sys

ep = pathlib.Path(sys.argv[1]); video = pathlib.Path(sys.argv[2])
fails, warns = [], []
def check(name, ok, detail=""):
    print(("PASS" if ok else "FAIL"), name, detail)
    if not ok: fails.append(name)

nar = json.loads((ep/"narration.json").read_text(encoding="utf-8"))
check("导入段存在", nar[0]["title"] == "导入")
check("段号连续", [s["id"] for s in nar] == list(range(len(nar))), f"共{len(nar)}段")
audit = ep/"知识点核查.md"
rows = len(re.findall(r"^\| \d+", audit.read_text(encoding="utf-8"), re.M)) if audit.exists() else 0
check("核查表存在且有数据行", rows >= 5, f"{rows}条结论")
check("字幕文件存在", (ep/"subtitles.srt").exists())
bad=[c for seg in nar for c in "ΩμθΔ∝₀²½√" if c in seg["text"]]
check("旁白无禁用符号(术语读音)", not bad, str(set(bad)) if bad else "")
check("物理校验脚本存在", (ep/"check.py").exists())
check("对抗审查表存在", (ep/"claims.json").exists())
check("发布文案存在", (ep/"发布文案.md").exists())
curr=json.loads((ep.parents[1]/"curriculum.json").read_text(encoding="utf-8"))
me=[e for e in curr if ep.name.startswith(e["id"])]
check("集号在知识地图中", bool(me), me[0]["id"]+" 前置:"+",".join(me[0].get("prerequisites",[])) if me else "")

probe = subprocess.check_output(["ffprobe","-v","error","-show_entries",
    "format=duration","-show_entries","stream=codec_name,width,height",
    "-of","json",str(video)]).decode()
info = json.loads(probe); dur = float(info["format"]["duration"])
v = next(s for s in info["streams"] if s["codec_name"]=="h264")
a = [s for s in info["streams"] if s["codec_name"]=="aac"]
check("分辨率1280x720", (v["width"],v["height"])==(1280,720), f"{v['width']}x{v['height']}")
check("有AAC音轨", bool(a))
segs = json.loads((ep/"segments.json").read_text(encoding="utf-8"))
expect = sum(s["duration"] for s in segs) + 0.6*len(segs)
check("时长与旁白对齐", abs(dur-expect) < 1.5, f"成片{dur:.1f}s 预期{expect:.1f}s")
vol = subprocess.run(["ffmpeg","-i",str(video),"-af","volumedetect","-f","null","-"],
                     capture_output=True, text=True).stderr
mean = float(re.search(r"mean_volume: (-[\d.]+)", vol).group(1))
peak = float(re.search(r"max_volume: (-[\d.]+)", vol).group(1))
check("音量正常", mean > -30 and peak < -1, f"均值{mean}dB 峰值{peak}dB")
print("\n结果:", "全部通过 ✅ 可以发布" if not fails else f"未通过: {fails}")
sys.exit(1 if fails else 0)
