import json, pathlib
import numpy as np
from manim import *

ROOT = pathlib.Path(__file__).parent
SEGS = {s["id"]: s["duration"] for s in json.loads((ROOT / "segments.json").read_text(encoding="utf-8"))}

FONT = "Noto Sans CJK SC"
BG = "#0B1220"
INK = "#E8EEF7"
MUTED = "#94A3B8"
BLUE = "#38BDF8"
ORANGE = "#FB923C"
GREEN = "#4ADE80"
YELLOW = "#FACC15"
PINK = "#F472B6"
config.background_color = BG


def T(s, size=36, color=INK, weight=NORMAL):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


def fit(mob, max_w=12.4):
    if mob.width > max_w:
        mob.scale(max_w / mob.width)
    return mob


def parabola_points(x0, y0, w, h, n=60):
    return [np.array([x0 + w * t, y0 - h * t * t, 0]) for t in np.linspace(0, 1, n)]


def curve(points, color=BLUE, width=5):
    vm = VMobject(stroke_color=color, stroke_width=width)
    vm.set_points_smoothly(points)
    return vm


def ball(pos, color=YELLOW, r=0.16):
    return Dot(point=pos, radius=r, color=color).set_stroke(WHITE, 2)


def arrow(start, end, color, width=6):
    return Arrow(start, end, buff=0, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=0.18)


def ground(y=-2.6, x0=-6.2, x1=6.2):
    line = Line([x0, y, 0], [x1, y, 0], color=MUTED, stroke_width=4)
    ticks = VGroup(*[Line([x, y, 0], [x - 0.22, y - 0.28, 0], color=MUTED, stroke_width=2)
                     for x in np.arange(x0 + 0.4, x1, 0.8)])
    return VGroup(line, ticks)


def cliff(x=-4.6, top=1.7, bottom=-2.6):
    return VGroup(
        Line([x - 1.6, top, 0], [x, top, 0], color=MUTED, stroke_width=6),
        Line([x, top, 0], [x, bottom, 0], color=MUTED, stroke_width=4),
        Rectangle(width=1.6, height=top - bottom, fill_color="#1E293B",
                  fill_opacity=0.55, stroke_width=0).move_to([x - 0.8, (top + bottom) / 2, 0]),
    )


class ProjectilePilot(Scene):
    def budget(self, seg_id):
        return max(SEGS[seg_id], 2.0)  # 动画填满旁白时长，转场 0.35s 对应音频段间停顿

    def clear(self, rt=0.6):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=rt)

    def tag(self, s):
        t = T(s, 26, MUTED).to_corner(UL, buff=0.45)
        return t

    def construct(self):
        self.seg0(); self.seg1(); self.seg2(); self.seg3(); self.seg4(); self.seg5()
        self.seg6(); self.seg7(); self.seg8(); self.seg9()

    # 0 导入语
    def seg0(self):
        d = self.budget(0)
        series = T("《物理全程动画课》", 34, BLUE, BOLD).move_to([0, 2.85, 0])
        title = fit(T("平抛运动", 84, INK, BOLD)).move_to([0, 1.75, 0])
        q1 = T("小球为什么走抛物线？", 40, GREEN, BOLD).move_to([0, 0.35, 0])
        q2 = T("落地时间，又由谁决定？", 40, YELLOW, BOLD).move_to([0, -0.55, 0])
        pts = parabola_points(-4.4, -1.55, 8.8, 1.55)
        traj = curve(pts, BLUE, 5)
        b = ball(pts[0])
        self.play(FadeIn(series, shift=DOWN * 0.3), run_time=d * 0.2)
        self.play(FadeIn(title, scale=0.85), run_time=d * 0.25)
        self.play(FadeIn(q1, shift=UP * 0.3), FadeIn(q2, shift=UP * 0.3), run_time=d * 0.3)
        self.play(Create(traj), MoveAlongPath(b, traj), run_time=d * 0.25, rate_func=linear)
        self.clear()

    # 1 钩子
    def seg1(self):
        d = self.budget(1)
        title = fit(T("平抛运动", 72, INK, BOLD)).move_to([0, 2.9, 0])
        sub = T("水平抛出之后，发生了什么？", 34, BLUE).next_to(title, DOWN, buff=0.25)
        pts = parabola_points(-4.6, 1.7, 8.6, 4.3)
        traj = curve(pts, BLUE, 5)
        b = ball(pts[0])
        scene = VGroup(cliff(), ground())
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(sub), run_time=d * 0.25)
        self.play(FadeIn(scene), run_time=d * 0.15)
        self.play(Create(traj), MoveAlongPath(b, traj), run_time=d * 0.5, rate_func=linear)
        self.wait(max(d * 0.1, 0.3))
        self.clear()

    # 2 定义
    def seg2(self):
        d = self.budget(2)
        head = T("什么是平抛运动？", 48, INK, BOLD).move_to([0, 3.0, 0])
        b = ball([-3.4, 0.9, 0], r=0.22)
        v0 = arrow(b.get_center(), b.get_center() + RIGHT * 2.4, BLUE)
        v0lab = T("初速度 v₀（水平）", 34, BLUE).next_to(v0, UP, buff=0.2)
        g = arrow(b.get_center(), b.get_center() + DOWN * 2.2, ORANGE)
        glab = T("重力 → a = g（竖直向下）", 34, ORANGE).next_to(g, RIGHT, buff=0.25)
        note = T("忽略空气阻力", 30, MUTED).move_to([0, -2.9, 0])
        self.play(FadeIn(head), FadeIn(b, scale=0.5), run_time=d * 0.2)
        self.play(GrowArrow(v0), FadeIn(v0lab), run_time=d * 0.3)
        self.play(GrowArrow(g), FadeIn(glab), run_time=d * 0.3)
        self.play(FadeIn(note), run_time=d * 0.2)
        self.clear()

    # 3 分解
    def seg3(self):
        d = self.budget(3)
        head = T("关键：把运动分解", 48, INK, BOLD).move_to([0, 3.1, 0])
        # 左：水平匀速，等间距
        lh = T("水平方向", 38, BLUE, BOLD).move_to([-3.3, 2.1, 0])
        lsub = T("不受力 → 匀速直线", 32, INK).move_to([-3.3, 1.45, 0])
        ldots = VGroup(*[ball([-5.6 + i * 1.15, 0.2, 0], BLUE, 0.13) for i in range(5)])
        larr = arrow([-5.6, -0.55, 0], [-1.0, -0.55, 0], BLUE)
        leq = T("间距相等", 30, MUTED).move_to([-3.3, -1.25, 0])
        div = DashedLine([0, 2.3, 0], [0, -2.2, 0], color=MUTED)
        # 右：竖直自由落体，间距渐大
        rh = T("竖直方向", 38, ORANGE, BOLD).move_to([3.3, 2.1, 0])
        rsub = T("初速度为 0 → 自由落体", 32, INK).move_to([3.3, 1.45, 0])
        ys = [0.7, 0.55, 0.1, -0.65, -1.7]
        rdots = VGroup(*[ball([3.3, y, 0], ORANGE, 0.13) for y in ys])
        rarr = arrow([4.3, 0.7, 0], [4.3, -1.7, 0], ORANGE)
        req = T("间距越来越大", 30, MUTED).move_to([3.3, -2.45, 0])
        self.play(FadeIn(head), Create(div), run_time=d * 0.15)
        self.play(FadeIn(lh), FadeIn(lsub), LaggedStart(*[FadeIn(x, scale=0.4) for x in ldots], lag_ratio=0.25),
                  GrowArrow(larr), FadeIn(leq), run_time=d * 0.4)
        self.play(FadeIn(rh), FadeIn(rsub), LaggedStart(*[FadeIn(x, scale=0.4) for x in rdots], lag_ratio=0.25),
                  GrowArrow(rarr), FadeIn(req), run_time=d * 0.45)
        self.clear()

    # 4 位移公式
    def seg4(self):
        d = self.budget(4)
        head = T("两个方向，两条公式", 48, INK, BOLD).move_to([0, 3.0, 0])
        f1 = fit(T("水平： x = v₀ · t", 54, BLUE, BOLD)).move_to([0, 1.35, 0])
        f2 = fit(T("竖直： y = ½ · g · t²", 54, ORANGE, BOLD)).move_to([0, 0.15, 0])
        box = RoundedRectangle(corner_radius=0.25, width=8.6, height=1.15,
                               stroke_color=YELLOW, stroke_width=4).move_to([0, -1.55, 0])
        key = T("同一个时间 t，是连接两个方向的桥梁", 36, YELLOW, BOLD).move_to(box.get_center())
        self.play(FadeIn(head), run_time=d * 0.15)
        self.play(FadeIn(f1, shift=RIGHT * 0.4), run_time=d * 0.3)
        self.play(FadeIn(f2, shift=RIGHT * 0.4), run_time=d * 0.3)
        self.play(Create(box), FadeIn(key), run_time=d * 0.25)
        self.clear()

    # 5 轨迹
    def seg5(self):
        d = self.budget(5)
        head = T("轨迹为什么是抛物线？", 46, INK, BOLD).move_to([0, 3.15, 0])
        origin = np.array([-4.8, 1.9, 0])
        ax = arrow(origin, origin + RIGHT * 9.6, MUTED, 4)
        ay = arrow(origin, origin + DOWN * 4.4, MUTED, 4)
        xlab = T("x", 36, MUTED).next_to(ax, RIGHT, buff=0.15)
        ylab = T("y", 36, MUTED).next_to(ay, DOWN, buff=0.15)
        pts = parabola_points(origin[0], origin[1], 8.8, 4.0)
        traj = curve(pts, GREEN, 6)
        b = ball(pts[0])
        eq = fit(T("消去 t：  y = [ g / (2v₀²) ] · x²", 42, GREEN, BOLD)).move_to([0, -2.78, 0])
        note = T("原点 = 抛出点，y 向下为正", 28, MUTED).move_to([2.6, 2.5, 0])
        self.play(FadeIn(head), GrowArrow(ax), GrowArrow(ay), FadeIn(xlab), FadeIn(ylab), FadeIn(note), run_time=d * 0.25)
        self.play(Create(traj), MoveAlongPath(b, traj), run_time=d * 0.45, rate_func=linear)
        self.play(FadeIn(eq, shift=UP * 0.3), run_time=d * 0.3)
        self.clear()

    # 6 速度分解
    def seg6(self):
        d = self.budget(6)
        head = T("速度也在分解", 48, INK, BOLD).move_to([0, 3.15, 0])
        pts = parabola_points(-5.2, 1.8, 9.4, 4.2)
        traj = curve(pts, MUTED, 3)
        tracker = ValueTracker(0.02)

        def pos():
            t = tracker.get_value()
            return np.array([-5.2 + 9.4 * t, 1.8 - 4.2 * t * t, 0])

        b = always_redraw(lambda: ball(pos(), r=0.17))
        vx = always_redraw(lambda: arrow(pos(), pos() + RIGHT * 1.7, BLUE))
        vy = always_redraw(lambda: arrow(pos(), pos() + DOWN * (0.25 + 1.6 * tracker.get_value()), ORANGE))
        v = always_redraw(lambda: arrow(pos(), pos() + RIGHT * 1.7 + DOWN * (0.25 + 1.6 * tracker.get_value()), PINK))
        legend = VGroup(
            T("vₓ = v₀（不变）", 34, BLUE, BOLD),
            T("vy = g·t（变大）", 34, ORANGE, BOLD),
            T("合速度 v（方向下偏）", 34, PINK, BOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_corner(UR, buff=0.55).shift(DOWN * 0.9)
        self.play(FadeIn(head), Create(traj), FadeIn(legend), run_time=d * 0.25)
        self.add(b, vx, vy, v)
        self.play(tracker.animate.set_value(0.85), run_time=d * 0.65, rate_func=linear)
        self.wait(max(d * 0.1, 0.3))
        self.clear()

    # 7 例题
    def seg7(self):
        d = self.budget(7)
        head = T("例题：h = 20 m，v₀ = 10 m/s，g = 10 m/s²", 42, INK, BOLD).move_to([0, 3.15, 0])
        fit(head)
        pts = parabola_points(-5.4, 1.6, 6.4, 4.2)
        traj = curve(pts, BLUE, 5)
        b = ball(pts[0])
        hline = DashedLine([-5.4, 1.6, 0], [-5.4, -2.6, 0], color=ORANGE)
        hlab = T("h=20m", 30, ORANGE).next_to(hline, LEFT, buff=0.15)
        steps = VGroup(
            T("① 20 = ½×10×t²  →  t = 2 s", 38, ORANGE, BOLD),
            T("② x = v₀t = 10×2 = 20 m", 38, BLUE, BOLD),
            T("③ vy = gt = 20 m/s", 38, GREEN, BOLD),
            T("④ v = √(10²+20²) ≈ 22.4 m/s", 38, PINK, BOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([2.9, -0.1, 0])
        self.play(FadeIn(head), FadeIn(cliff(x=-5.4, top=1.6)), FadeIn(ground()),
                  Create(hline), FadeIn(hlab), run_time=d * 0.18)
        self.play(Create(traj), MoveAlongPath(b, traj), run_time=d * 0.27, rate_func=linear)
        for s in steps:
            self.play(FadeIn(s, shift=RIGHT * 0.35), run_time=d * 0.13)
        self.wait(max(d * 0.03, 0.2))
        self.clear()

    # 8 易错点
    def seg8(self):
        d = self.budget(8)
        head = T("易错点：谁决定落地时间？", 48, INK, BOLD).move_to([0, 3.15, 0])
        self.play(FadeIn(head), FadeIn(cliff(x=-5.6, top=1.7)), FadeIn(ground()), run_time=d * 0.15)
        slow_pts = parabola_points(-5.6, 1.7, 4.2, 4.3)
        fast_pts = parabola_points(-5.6, 1.7, 9.8, 4.3)
        slow = curve(slow_pts, BLUE, 5); fast = curve(fast_pts, PINK, 5)
        b1, b2 = ball(slow_pts[0], BLUE), ball(fast_pts[0], PINK)
        l1 = T("v₀ 小", 32, BLUE, BOLD).move_to([-1.4, -3.15, 0])
        l2 = T("v₀ 大", 32, PINK, BOLD).move_to([4.2, -3.15, 0])
        same = fit(T("同一高度同时落地！时间只由高度决定", 42, YELLOW, BOLD)).move_to([0.6, 2.25, 0])
        self.play(Create(slow), Create(fast),
                  MoveAlongPath(b1, slow), MoveAlongPath(b2, fast),
                  run_time=d * 0.55, rate_func=linear)
        self.play(FadeIn(l1), FadeIn(l2), FadeIn(same, scale=0.85), run_time=d * 0.3)
        self.clear()

    # 9 总结自测
    def seg9(self):
        d = self.budget(9)
        head = T("一句话记住平抛", 50, INK, BOLD).move_to([0, 3.0, 0])
        boxes = VGroup()
        for txt, col in [("水平\n匀速", BLUE), ("竖直\n自由落体", ORANGE), ("时间 t\n是桥梁", YELLOW)]:
            box = RoundedRectangle(corner_radius=0.25, width=3.5, height=1.9,
                                   stroke_color=col, stroke_width=4,
                                   fill_color="#1E293B", fill_opacity=0.6)
            label = T(txt, 40, col, BOLD).move_to(box.get_center())
            boxes.add(VGroup(box, label))
        boxes.arrange(RIGHT, buff=0.55).move_to([0, 1.15, 0])
        q = fit(T("想一想：高度不变、初速度加倍，落地时间和水平距离怎样变？", 36, GREEN, BOLD)).move_to([0, -1.15, 0])
        hint = T("答案藏在刚才的易错点里，评论区见", 30, MUTED).move_to([0, -2.05, 0])
        end = T("《物理全程动画课》样片 · 平抛运动", 26, MUTED).move_to([0, -2.72, 0])
        self.play(FadeIn(head), run_time=d * 0.15)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.4) for b in boxes], lag_ratio=0.3), run_time=d * 0.35)
        self.play(FadeIn(q), FadeIn(hint), run_time=d * 0.35)
        self.play(FadeIn(end), run_time=d * 0.15)
        self.wait(0.4)
