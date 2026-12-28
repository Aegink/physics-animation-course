#!/usr/bin/env python3
"""JH-001 物理校验（G1）"""
import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[2]/"tools"))
from validate_physics import approx
approx("1km=1000m",1000,1000); approx("1m=100cm",100,100); approx("1m=1000mm",1000,1000)
approx("例题2.7+0.07",2.7+0.07,2.77,1e-9)
approx("1h=3600s",60*60,3600)
approx("多次平均示例",(2.76+2.78+2.77)/3,2.77,1e-9)
print("JH-001 物理校验全部通过 ✅")
