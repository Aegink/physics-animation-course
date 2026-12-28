#!/usr/bin/env python3
"""物理校验工具（G1 闸门）：量纲检查 + 数值断言 + 极限情况。
每集在 episodes/<集>/check.py 里 import 本模块写断言，跑通才渲染。
量纲用 (M,L,T,I,Θ) 五元组：质量/长度/时间/电流/温度。"""
import math
DIM = {"m":(0,1,0,0,0),"s":(0,0,1,0,0),"kg":(1,0,0,0,0),"A":(0,0,0,1,0),"K":(0,0,0,0,1),
       "m/s":(0,1,-1,0,0),"m/s^2":(0,1,-2,0,0),"N":(1,1,-2,0,0),"J":(1,2,-2,0,0),
       "W":(1,2,-3,0,0),"Pa":(1,-1,-2,0,0),"V":(1,2,-3,-1,0),"Ω":(1,2,-3,-2,0),
       "C":(0,0,1,1,0),"Hz":(0,0,-1,0,0),"T":(1,0,-2,-1,0),"1":(0,0,0,0,0)}
def mul(*units):
    r=[0]*5
    for u in units:
        for i in range(5): r[i]+=DIM[u][i]
    return tuple(r)
def div(a,b): return tuple(DIM[a][i]-DIM[b][i] for i in range(5))
def check_dim(name,lhs,rhs_dim):
    ok=DIM[lhs]==rhs_dim
    print(("PASS" if ok else "FAIL"),f"量纲 {name}: {lhs}={DIM[lhs]} vs {rhs_dim}")
    assert ok,name
def approx(name,got,want,tol=1e-6):
    ok=abs(got-want)<=tol*max(1,abs(want))
    print(("PASS" if ok else "FAIL"),f"数值 {name}: 得 {got} 期望 {want}")
    assert ok,name
def projectile(v0,h,g=10.0):
    t=math.sqrt(2*h/g); return {"t":t,"x":v0*t,"vy":g*t,"v":math.hypot(v0,g*t)}
if __name__=="__main__":
    check_dim("x=v0*t","m",mul("m/s","s"))
    check_dim("y=1/2*g*t^2","m",mul("m/s^2","s","s"))
    check_dim("F=ma","N",mul("kg","m/s^2"))
    check_dim("P=UI","W",mul("V","A"))
    check_dim("U=IR","V",mul("A","Ω"))
    r=projectile(10,20); approx("平抛t",r["t"],2); approx("平抛x",r["x"],20)
    approx("平抛vy",r["vy"],20); approx("平抛v",r["v"],22.3607,1e-3)
    print("物理校验工具自测全部通过 ✅")
