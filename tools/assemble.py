#!/usr/bin/env python3
"""合成工具：无声动画 + 分段配音(0.6s间隔) + 字幕(白字半透明黑底) -> 成片
用法: python3 tools/assemble.py <episode目录> <无声动画.mp4> <输出.mp4>"""
import json, pathlib, subprocess, sys
ep, silent, out = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
segs=json.loads((ep/"segments.json").read_text(encoding="utf-8"))
inputs=[]; filt=[]
for i,s in enumerate(segs):
    inputs+=["-i",str(ep/"audio"/f"seg{s['id']:02d}.mp3")]
    filt.append(f"[{i}:a]apad=pad_dur=0.6[a{i}]")
filt.append("".join(f"[a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1[aout]")
sub=str((ep/"subtitles.srt").resolve()).replace(":","\\:")
style=("FontName=Noto Sans CJK SC,FontSize=15,PrimaryColour=&HFFFFFF,"
       "BorderStyle=3,BackColour=&H80000000,Outline=1,Shadow=0,MarginV=18,Alignment=2")
subprocess.run(["ffmpeg","-y","-v","error",*inputs,"-i",silent,
  "-filter_complex",";".join(filt)+f";[{len(segs)}:v]subtitles='{sub}':force_style='{style}'[vout]",
  "-map","[vout]","-map","[aout]","-c:v","libx264","-pix_fmt","yuv420p","-r","30",
  "-c:a","aac","-shortest",out],check=True)
print("成片:",out)
