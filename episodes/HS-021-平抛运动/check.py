#!/usr/bin/env python3
"""HS-021《平抛运动》物理校验（G1）：跑通才渲染。"""
import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[2]/"tools"))
from validate_physics import *
check_dim("x=v0*t","m",mul("m/s","s"))
check_dim("y=1/2*g*t^2","m",mul("m/s^2","s","s"))
check_dim("vy=g*t","m/s",mul("m/s^2","s"))
r=projectile(v0=10,h=20,g=10)
approx("落地时间t",r["t"],2); approx("水平位移x",r["x"],20)
approx("竖直速度vy",r["vy"],20); approx("合速度v",r["v"],22.3607,1e-3)
# 极限情况：h翻4倍，t翻2倍（t与sqrt(h)成正比）
approx("极限 h*4->t*2",projectile(10,80)["t"]/r["t"],2)
print("HS-021 物理校验全部通过 ✅")
