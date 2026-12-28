#!/usr/bin/env python3
"""配音工具（G3 闸门）：narration.json -> audio/segNN.mp3 + segments.json
音色/语速锁定见 STYLE.md（音色1 温暖女声，语速85）。
用法: python3 tools/make_voice.py episodes/HS-021-平抛运动"""
import json, pathlib, subprocess, sys
VOICE="avocado_v2:MAI_01_zh_cn_2dcea7d1"; SPEED="85"
FORBIDDEN="ΩμθΔ∝₀²½√"  # 旁白文本禁用符号，须按术语读音表改写
ep=pathlib.Path(sys.argv[1])
nar=json.loads((ep/"narration.json").read_text(encoding="utf-8"))
for seg in nar:
    bad=[c for c in FORBIDDEN if c in seg["text"]]
    assert not bad,f"段{seg['id']} 旁白含禁用符号 {bad}，按术语读音表改写"
(ep/"audio").mkdir(exist_ok=True); out=[]
for seg in nar:
    f=ep/"audio"/f"seg{seg['id']:02d}.mp3"
    subprocess.run(["/opt/hatch/bin/tts","speak","--voice",VOICE,"--language","zh",
                    "--speed",SPEED,"--output",str(f.resolve()),"--text-stdin"],
                   input=seg["text"],text=True,check=True,capture_output=True)
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries",
        "format=duration","-of","csv=p=0",str(f)]))
    out.append({**seg,"duration":round(dur,3)})
    print(seg["id"],seg["title"],f"{dur:.1f}s")
(ep/"segments.json").write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
print("总旁白",round(sum(s["duration"] for s in out),1),"s")
