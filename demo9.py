from manim import *

class FractionsIntro(Scene):
    def construct(self):
        # 标题
        title = Text("分数的初步认识", font_size=48, color=BLUE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))

        self.show_one_half()
        self.show_one_third_and_two_fifths()
        self.compare_fractions()
        self.add_subtract_fractions()

        # 结束语
        end_text = Text("分数真有趣！", font_size=48, color=GREEN)
        self.play(FadeIn(end_text, scale=1.5))
        self.wait(2)

    def show_one_half(self):
        subtitle = Text("认识几分之一：1/2", font_size=36).to_edge(UP)
        self.play(Write(subtitle))

        # 整体圆（披萨）
        circle = Circle(radius=1.5, color=WHITE).shift(DOWN)
        self.play(Create(circle))

        # 左半圆扇形
        left_half = Sector(
            outer_radius=1.5,
            angle=PI,
            start_angle=PI / 2,  # 从正上方开始逆时针画 π 弧度
            color=RED,
            fill_opacity=0.6
        ).shift(DOWN)

        # 右半圆扇形
        right_half = Sector(
            outer_radius=1.5,
            angle=PI,
            start_angle=-PI / 2,  # 从正下方开始顺时针画 π 弧度
            color=GREEN,
            fill_opacity=0.6
        ).shift(DOWN)

        self.play(FadeIn(left_half), FadeIn(right_half))
        self.wait(0.5)

        # 高亮左边表示 1/2
        self.play(left_half.animate.set_color(YELLOW))
        fraction = MathTex(r"\frac{1}{2}", font_size=48).next_to(circle, RIGHT, buff=1)
        self.play(Write(fraction))
        self.wait(2)

        self.play(FadeOut(subtitle, circle, left_half, right_half, fraction))

    def show_one_third_and_two_fifths(self):
        subtitle = Text("认识几分之几", font_size=36).to_edge(UP)
        self.play(Write(subtitle))

        # 示例1: 1/3 —— 矩形三等分
        rect1 = Rectangle(width=3, height=1, color=WHITE).shift(LEFT * 3 + DOWN)
        thirds = VGroup(*[
            Rectangle(width=1, height=1, color=BLUE, fill_opacity=0.5)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0).move_to(rect1)

        self.play(Create(rect1))
        self.play(DrawBorderThenFill(thirds))
        self.play(thirds[0].animate.set_color(YELLOW))
        frac1 = MathTex(r"\frac{1}{3}").next_to(rect1, UP)
        self.play(Write(frac1))
        self.wait(1)

        # 示例2: 2/5 —— 五等分取两份
        rect2 = Rectangle(width=5, height=1, color=WHITE).shift(RIGHT * 3 + DOWN)
        fifths = VGroup(*[
            Rectangle(width=1, height=1, color=PURPLE, fill_opacity=0.5)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0).move_to(rect2)

        self.play(Create(rect2))
        self.play(DrawBorderThenFill(fifths))
        self.play(fifths[0].animate.set_color(RED), fifths[1].animate.set_color(RED))
        frac2 = MathTex(r"\frac{2}{5}").next_to(rect2, UP)
        self.play(Write(frac2))
        self.wait(2)

        self.play(FadeOut(subtitle, rect1, rect2, thirds, fifths, frac1, frac2))

    def compare_fractions(self):
        subtitle = Text("比较同分母分数大小", font_size=36).to_edge(UP)
        self.play(Write(subtitle))

        # 比较 2/5 和 3/5
        base_rect = Rectangle(width=5, height=1, color=WHITE)

        # 2/5
        rect_a = base_rect.copy().shift(LEFT * 3 + DOWN)
        parts_a = VGroup(*[
            Rectangle(width=1, height=1, color=GRAY, fill_opacity=0.5)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0).move_to(rect_a)
        parts_a[0].set_color(GREEN); parts_a[1].set_color(GREEN)
        label_a = MathTex(r"\frac{2}{5}").next_to(rect_a, UP)

        # 3/5
        rect_b = base_rect.copy().shift(RIGHT * 3 + DOWN)
        parts_b = VGroup(*[
            Rectangle(width=1, height=1, color=GRAY, fill_opacity=0.5)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0).move_to(rect_b)
        for i in range(3):
            parts_b[i].set_color(RED)
        label_b = MathTex(r"\frac{3}{5}").next_to(rect_b, UP)

        # 显示图形
        self.play(Create(rect_a), DrawBorderThenFill(parts_a), Write(label_a))
        self.play(Create(rect_b), DrawBorderThenFill(parts_b), Write(label_b))
        self.wait(1)

        # 结论：2/5 < 3/5
        conclusion = MathTex(r"\frac{2}{5} < \frac{3}{5}", color=YELLOW, font_size=48).to_edge(DOWN)
        self.play(Write(conclusion))
        self.wait(2)

        self.play(FadeOut(subtitle, rect_a, rect_b, parts_a, parts_b, label_a, label_b, conclusion))

    def add_subtract_fractions(self):
        subtitle = Text("简单分数加减（同分母）", font_size=36).to_edge(UP)
        self.play(Write(subtitle))

        # 主图形：四等分矩形
        rect = Rectangle(width=4, height=1, color=WHITE).shift(DOWN)
        parts = VGroup(*[
            Rectangle(width=1, height=1, color=GRAY, fill_opacity=0.3)
            for _ in range(4)
        ]).arrange(RIGHT, buff=0).move_to(rect)

        self.play(Create(rect), DrawBorderThenFill(parts))
        self.wait(0.5)

        # 数学表达式水平排列
        equation = MathTex(
            r"\frac{1}{4}", "+", r"\frac{2}{4}", "=", r"\frac{3}{4}"
        ).scale(1.2).to_edge(UP)

        self.play(Write(equation[0]))  # 写 1/4
        self.play(parts[0].animate.set_color(BLUE))  # 高亮第一块

        self.play(Write(equation[1]))  # 加号
        self.play(Write(equation[2]))  # 写 2/4
        self.play(parts[1].animate.set_color(RED), parts[2].animate.set_color(RED))  # 第2、3块

        self.play(Write(equation[3]), Write(equation[4]))  # 等于和结果

        # 合并高亮前三块为紫色
        self.play(
            parts[0].animate.set_color(PURPLE),
            parts[1].animate.set_color(PURPLE),
            parts[2].animate.set_color(PURPLE)
        )
        self.wait(2)

        # 清场
        self.play(FadeOut(subtitle, rect, parts, equation))
