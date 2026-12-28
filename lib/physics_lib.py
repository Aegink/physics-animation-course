"""物理模板库 v1：193 集共用组件。配色/字体锁定见 STYLE.md。
组件：标题栏、公式卡、矢量箭头、坐标轴、抛体轨迹、受力图、电路元件、波形、场线、能量条、易错点卡。
新集只填参数，不从零画；新组件先加进本库并跑 demo 场景验证，再用于正式集。"""
import math
from manim import *

BG="#0B1220"; INK="#E8EEF7"; MUTED="#94A3B8"
BLUE="#38BDF8"; ORANGE="#FB923C"; GREEN="#4ADE80"; YELLOW="#FACC15"; PINK="#F472B6"
FONT="Noto Sans CJK SC"
def T(text,size=36,color=INK,**kw): return Text(text,font=FONT,font_size=size,color=color,**kw)
def title_bar(ep_id,title,chapter=""):
    bar=VGroup(T(f"{ep_id}  {title}",40),T(chapter,26,MUTED))
    bar.arrange(RIGHT,buff=0.5).to_edge(UP,buff=0.35).to_edge(LEFT,buff=0.6)
    line=Line(LEFT*6.4,RIGHT*6.4,color=MUTED,stroke_width=2).next_to(bar,DOWN,buff=0.18)
    return VGroup(bar,line)
def formula_card(lines,accent=YELLOW):
    texts=VGroup(*[T(s,38) for s in lines]).arrange(DOWN,aligned_edge=LEFT,buff=0.22)
    box=RoundedRectangle(corner_radius=0.12,width=texts.width+0.7,height=texts.height+0.55,
                         stroke_color=accent,stroke_width=3,fill_color="#111A2E",fill_opacity=1)
    texts.move_to(box); return VGroup(box,texts)
def vector(start,end,label="",color=BLUE,label_size=30):
    a=Arrow(start,end,buff=0,color=color,stroke_width=7,max_tip_length_to_length_ratio=0.18)
    g=VGroup(a)
    if label: g.add(T(label,label_size,color).next_to(a.get_end(),UP,buff=0.12))
    return g
def axes(origin=LEFT*4+DOWN*1.6,xlen=7,ylen=4.2,xlabel="x",ylabel="y",note="",y_down=False):
    o=origin; xend=o+RIGHT*xlen; yend=o+(DOWN if y_down else UP)*ylen
    g=VGroup(Arrow(o,xend,buff=0,color=MUTED,stroke_width=4),
             Arrow(o,yend,buff=0,color=MUTED,stroke_width=4),
             T(xlabel,30,MUTED).next_to(xend,RIGHT,buff=0.1),
             T(ylabel,30,MUTED).next_to(yend,DOWN if y_down else UP,buff=0.1))
    if note: g.add(T(note,26,YELLOW).next_to(o,DOWN,buff=0.25))
    return g
def projectile_curve(origin,scale=0.22,v0=10,g=10,h=20,color=GREEN):
    t_end=math.sqrt(2*h/g)
    pts=[origin+RIGHT*(v0*t*scale)+DOWN*(0.5*g*t*t*scale) for t in
         [t_end*i/60 for i in range(61)]]
    return VMobject().set_points_smoothly(pts).set_stroke(color,6)
def force_diagram(center,forces,body_r=0.45):
    """forces: [(dx,dy,label,color),...] 从物体中心出发"""
    g=VGroup(Circle(radius=body_r,color=INK,stroke_width=4,fill_color="#1E293B",fill_opacity=1).move_to(center))
    for dx,dy,label,color in forces:
        g.add(vector(center,center+RIGHT*dx+UP*dy,label,color))
    return g
def resistor(pos,angle=0):
    pts=[(-0.6,0),(-0.45,0),(-0.35,0.18),(-0.15,-0.18),(0.05,0.18),(0.25,-0.18),(0.45,0),(0.6,0)]
    line=VMobject().set_points_as_corners([RIGHT*x+UP*y for x,y in pts]).set_stroke(INK,5)
    line.rotate(angle).move_to(pos); return line
def battery(pos,angle=0):
    g=VGroup(Line(UP*0.35,DOWN*0.35,color=INK,stroke_width=8),
             Line(UP*0.18,DOWN*0.18,color=INK,stroke_width=4).shift(RIGHT*0.22))
    g.rotate(angle).move_to(pos); return g
def wave(origin,length=8,amp=0.7,wavelength=2.4,color=BLUE,phase=0):
    pts=[origin+RIGHT*x+UP*(amp*math.sin(2*math.pi*x/wavelength+phase))
         for x in [length*i/120 for i in range(121)]]
    return VMobject().set_points_smoothly(pts).set_stroke(color,6)
def field_lines(center,n=8,r1=0.5,r2=1.6,color=YELLOW,sign="+"):
    g=VGroup(T(sign,44,color).move_to(center))
    for i in range(n):
        a=2*math.pi*i/n; d=RIGHT*math.cos(a)+UP*math.sin(a)
        g.add(Arrow(center+d*r1,center+d*r2,buff=0,color=color,stroke_width=4,
                    max_tip_length_to_length_ratio=0.25))
    return g
def energy_bars(items,max_h=2.6):
    """items: [(label,value,color)]"""
    mx=max(v for _,v,_ in items) or 1; g=VGroup()
    for i,(label,v,color) in enumerate(items):
        h=max_h*v/mx
        bar=Rectangle(width=0.9,height=h,fill_color=color,fill_opacity=0.9,stroke_width=0)
        bar.move_to(RIGHT*(i*1.5)+UP*(h/2))
        g.add(bar,T(label,28,color).next_to(bar,DOWN,buff=0.15),
              T(f"{v:g}",28,INK).next_to(bar,UP,buff=0.12))
    return g
def warning_card(text):
    t=T("易错点："+text,34,YELLOW)
    box=RoundedRectangle(corner_radius=0.12,width=t.width+0.7,height=t.height+0.5,
                         stroke_color=YELLOW,stroke_width=3,fill_color="#2A2105",fill_opacity=1)
    t.move_to(box); return VGroup(box,t)
