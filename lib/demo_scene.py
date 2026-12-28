from manim import *
import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from physics_lib import *
config.pixel_width,config.pixel_height=1280,720
class LibDemo(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(title_bar("模板库","组件总览","physics_lib v1"))
        o=LEFT*5.2+UP*0.2
        self.add(axes(o+UP*1.9,xlen=4.2,ylen=1.9,note="y 向下为正",y_down=True))
        self.add(projectile_curve(o+UP*1.9,scale=0.095))
        self.add(force_diagram(RIGHT*0.2+UP*1.2,[(1.6,0,"F",BLUE),(0,-1.4,"mg",ORANGE),(-1.1,0,"f",PINK)]))
        self.add(resistor(RIGHT*3.4+UP*1.6),battery(RIGHT*3.4+UP*0.6),
                 T("电路",28,MUTED).move_to(RIGHT*3.4+UP*2.2))
        self.add(field_lines(RIGHT*5.2+UP*1.2,n=8,r2=1.1))
        self.add(wave(LEFT*5.4+DOWN*1.9,length=5.2,amp=0.45))
        self.add(energy_bars([("动能",3,BLUE),("势能",2,ORANGE),("总",5,GREEN)]).shift(RIGHT*0.4+DOWN*2.7).scale(0.55))
        self.add(formula_card(["x = v₀·t","y = ½·g·t²"]).shift(RIGHT*4.6+DOWN*1.9).scale(0.8))
        self.wait(0.5)
