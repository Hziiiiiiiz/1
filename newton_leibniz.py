from manim import *

class NewtonLeibnizTheorem(Scene):
    def construct(self):
        # 1. 定义函数与原函数
        f = lambda x: 2 * x  # 被积函数 f(x)=2x
        F = lambda x: x**2   # 原函数 F(x)=x²（满足F’(x)=f(x)）
        a, b = 1, 3          # 积分区间 [1,3]
        
        # 2. 绘制坐标轴与函数曲线（去除label参数）
        axes = Axes(
            x_range=[0, 4], y_range=[0, 10],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": [a, b]},
            y_axis_config={"numbers_to_include": [f(a), f(b), F(a), F(b)]}
        )
        curve_f = axes.plot(f, x_range=[a, b], color=RED)  # 移除label参数
        curve_g = axes.plot(F, x_range=[a, b], color=GREEN)# 移除label参数
        
        # 3. 动画：显示坐标轴与函数
        self.play(Create(axes), run_time=1.5)
        self.play(Create(curve_f), Create(curve_g), run_time=2)
        
        # 4. 手动添加函数标签（替代原label参数）
        label_f = MathTex("f(x)=2x").next_to(curve_f, RIGHT)
        label_g = MathTex("F(x)=x^2").next_to(curve_g, RIGHT)
        self.play(Write(label_f), Write(label_g), run_time=1.5)
        
        # 5. 标记积分区间与面积
        area = axes.get_area(curve_f, x_range=[a, b], color=YELLOW, opacity=0.5)
        area_label = MathTex(r"\int_{1}^{3} 2x \, dx").next_to(area, UP)
        self.play(Create(area), Write(area_label), run_time=2)
        
        # 6. 标记原函数端点值
        dot_Fa = Dot(axes.c2p(a, F(a)), color=PURPLE)
        dot_Fb = Dot(axes.c2p(b, F(b)), color=PURPLE)
        label_Fa = MathTex(f"F(1)={F(a)}").next_to(dot_Fa, LEFT)
        label_Fb = MathTex(f"F(3)={F(b)}").next_to(dot_Fb, RIGHT)
        self.play(Create(dot_Fa), Create(dot_Fb), Write(label_Fa), Write(label_Fb), run_time=1.5)
        
        # 7. 动画：原函数增量与定积分相等
        delta_F = Line(axes.c2p(a, F(a)), axes.c2p(b, F(a)), color=ORANGE, stroke_width=3)
        delta_F_label = MathTex(r"F(3)-F(1)").next_to(delta_F, DOWN)
        self.play(Create(delta_F), Write(delta_F_label), run_time=1.5)
        
        # 8. 总结公式
        conclusion = MathTex(
            r"\int_{a}^{b} f(x)dx = F(b)-F(a)",
            color=BLUE
        ).to_corner(DR)
        self.play(Write(conclusion), run_time=2)
        self.wait(3)

