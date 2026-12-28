#!/usr/bin/env python3
"""字幕生成：segments.json -> subtitles.srt（逐句拆分，按字数比例分配时长，段间0.6s）"""
import json, pathlib, re, sys
ep=pathlib.Path(sys.argv[1])
segs=json.loads((ep/"segments.json").read_text(encoding="utf-8"))
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".",",")
out=[]; t=0.0; idx=1
for seg in segs:
    parts=[p for p in re.split(r"(?<=[。！？；])",seg["text"]) if p.strip()]
    total=sum(len(p) for p in parts)
    for p in parts:
        d=seg["duration"]*len(p)/total
        out.append(f"{idx}\n{ts(t)} --> {ts(t+d)}\n{p}\n"); idx+=1; t+=d
    t+=0.6
(ep/"subtitles.srt").write_text("\n".join(out),encoding="utf-8")
print("subtitles",idx-1,"条")
