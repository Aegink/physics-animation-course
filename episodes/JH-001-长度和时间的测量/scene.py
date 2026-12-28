import json, math, pathlib, sys
sys.path.insert(0,str(pathlib.Path(__file__).parents[2]/"lib"))
from manim import *
from physics_lib import *
config.pixel_width,config.pixel_height=1280,720
EP=pathlib.Path(__file__).parent
SEGS=json.loads((EP/"segments.json").read_text(encoding="utf-8"))

def ruler(y=0.2):
    g=VGroup()
    g.add(Rectangle(width=9,height=1.1,fill_color="#1E293B",fill_opacity=1,stroke_color=MUTED).move_to(UP*y))
    for i in range(41):
        x=-4.5+i*0.225; h=0.55 if i%10==0 else (0.38 if i%5==0 else 0.24)
        g.add(Line([x,y+0.55,0],[x,y+0.55-h,0],color=INK,stroke_width=3))
        if i%10==0: g.add(T(str(i//10),30,INK).move_to([x,y-0.25,0]))
    g.add(T("cm",30,MUTED).move_to([4.9,y-0.25,0]))
    return g

class JH001(Scene):
    def seg(self,i,objs):
        d=SEGS[i]["duration"]+0.6
        self.play(FadeIn(objs,shift=UP*0.15),run_time=min(1.2,d*0.25))
        self.wait(max(0.1,d-min(1.2,d*0.25)-0.5))
        self.play(FadeOut(objs),run_time=0.5)
    def construct(self):
        self.camera.background_color=BG
        head=title_bar("JH-001","长度和时间的测量","初中 · 八年级上 · 机械运动")
        self.add(head)
        #0 导入
        self.seg(0,VGroup(T("物理全程动画课",54,YELLOW),T("初中物理 · 第一集",36,MUTED),
            T("同一支铅笔，为什么量出 2.7 cm 和 2.77 cm？",38)).arrange(DOWN,buff=0.45))
        #1 钩子
        self.seg(1,VGroup(T("物理是实验的科学",46),T("测量，是实验的第一步",40,BLUE),
            T("单位选对 · 读数读对",36,YELLOW)).arrange(DOWN,buff=0.5))
        #2 单位阶梯
        units=[("千米 km","=1000 m"),("米 m","国际单位"),("分米 dm",""),("厘米 cm","1 m = 100 cm"),
               ("毫米 mm","1 m = 1000 mm"),("微米 μm",""),("纳米 nm","")]
        rows=VGroup(*[VGroup(T(a,36,BLUE if "米 m"==a else INK),T(b,30,YELLOW)).arrange(RIGHT,buff=0.6)
                      for a,b in units]).arrange(DOWN,aligned_edge=LEFT,buff=0.22)
        self.seg(2,VGroup(T("长度单位阶梯",42),rows).arrange(DOWN,buff=0.4))
        #3 认识刻度尺
        r=ruler(0.6)
        labels=VGroup(T("零刻度线",32,YELLOW).move_to([-4.5,-0.7,0]),
                      T("量程 0~4 cm",32,BLUE).move_to([0,-0.7,0]),
                      T("分度值 1 mm",32,GREEN).move_to([3.6,-0.7,0]),
                      T("分度值决定精确程度",36,YELLOW).move_to([0,-1.6,0]))
        self.seg(3,VGroup(r,labels))
        #4 放和看
        r=ruler(0.4)
        pencil=Rectangle(width=6.24,height=0.42,fill_color=ORANGE,fill_opacity=0.9,stroke_width=0).move_to([-4.5+3.12,1.25,0])
        eye=VGroup(T("视线与尺面垂直",36,YELLOW).move_to([1.7,2.3,0]),
                   Arrow([1.7,2.0,0],[1.7,1.0,0],buff=0,color=YELLOW,stroke_width=6))
        self.seg(4,VGroup(pencil,r,eye,T("零刻线对准一端 · 紧贴 · 平行",34,BLUE).move_to([0,-1.3,0])))
        #5 读和记 2.77
        r=ruler(0.4)
        pencil=Rectangle(width=6.24,height=0.42,fill_color=ORANGE,fill_opacity=0.9,stroke_width=0).move_to([-4.5+3.12,1.25,0])
        mark=DashedLine([1.74,1.5,0],[1.74,-0.3,0],color=GREEN,stroke_width=5)
        self.seg(5,VGroup(pencil,r,mark,
            formula_card(["准确值 2.7 cm + 估读 0.07 cm","记录：2.77 cm（必须带单位）"]).move_to([0,-1.7,0]).scale(0.85)))
        #6 时间
        clock=VGroup(Circle(radius=1.25,color=INK,stroke_width=5),
                     Line(ORIGIN,UP*0.95,color=BLUE,stroke_width=7),
                     Line(ORIGIN,RIGHT*0.7,color=ORANGE,stroke_width=7)).shift(LEFT*2.6+UP*0.2)
        self.seg(6,VGroup(clock,VGroup(T("时间国际单位：秒 s",40),T("1 min = 60 s",36,BLUE),
            T("1 h = 3600 s",36,BLUE),T("停表：先读小盘分钟，再读大盘秒",32,YELLOW)).arrange(DOWN,aligned_edge=LEFT,buff=0.35).shift(RIGHT*1.8)))
        #7 误差
        self.seg(7,VGroup(T("误差 = 测量值 − 真实值",46,YELLOW),
            VGroup(T("不可避免，但可以减小",38),T("多次测量求平均值",34,GREEN),
                   T("选用更精密的工具",34,GREEN),T("改进测量方法",34,GREEN)).arrange(DOWN,buff=0.35)).arrange(DOWN,buff=0.6))
        #8 易错点
        self.seg(8,VGroup(
            VGroup(T("误差",40,ORANGE),T("不可避免",34)).arrange(DOWN,buff=0.3).shift(LEFT*2.8),
            VGroup(T("错误",40,PINK),T("读错记错，可以避免",34)).arrange(DOWN,buff=0.3).shift(RIGHT*2.8),
            warning_card("3.50 cm 末尾的 0 不能省").move_to([0,-1.8,0])))
        #9 总结自测
        self.seg(9,VGroup(T("认清分度值 · 估读下一位 · 记录带单位",42,GREEN),
            T("自测：分度值 1 mm，估读到哪一位？",38,YELLOW)).arrange(DOWN,buff=0.6))
