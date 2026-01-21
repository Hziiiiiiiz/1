from manim import *

class DivisionDemo(Scene):
    def construct(self):
        # 1. 显示长除式（3 | 126）
        long_division = MathTex("3 \\overline{126}", font_size=48)
        self.play(Write(long_division))
        self.wait(1)

        # 2. 添加商的位置（42）
        quotient = MathTex("42", font_size=48)
        quotient.next_to(long_division, UP, buff=0.5)
        self.play(Write(quotient))
        self.wait(1)

        # 3. 标注前两位（12）
        step1 = MathTex("12", font_size=36)
        step1.next_to(long_division, DOWN, buff=0.5)
        self.play(Write(step1))
        self.wait(1)

        # 4. 显示 12 ÷ 3 = 4
        step2 = MathTex("12 \\div 3 = 4", font_size=36)
        step2.next_to(step1, DOWN, buff=0.5)
        self.play(Write(step2))
        self.wait(1)

        # 5. 显示 4 × 3 = 12
        step3 = MathTex("4 \\times 3 = 12", font_size=36)
        step3.next_to(step2, DOWN, buff=0.5)
        self.play(Write(step3))
        self.wait(1)

        # 6. 显示 12 - 12 = 0
        step4 = MathTex("12 - 12 = 0", font_size=36)
        step4.next_to(step3, DOWN, buff=0.5)
        self.play(Write(step4))
        self.wait(1)

        # 7. 带下个位数 6
        step5 = MathTex("6", font_size=36)
        step5.next_to(step4, DOWN, buff=0.5)
        self.play(Write(step5))
        self.wait(1)

        # 8. 显示 6 ÷ 3 = 2
        step6 = MathTex("6 \\div 3 = 2", font_size=36)
        step6.next_to(step5, DOWN, buff=0.5)
        self.play(Write(step6))
        self.wait(1)

        # 9. 显示 2 × 3 = 6
        step7 = MathTex("2 \\times 3 = 6", font_size=36)
        step7.next_to(step6, DOWN, buff=0.5)
        self.play(Write(step7))
        self.wait(1)

        # 10. 显示 6 - 6 = 0（结果）
        step8 = MathTex("6 - 6 = 0", font_size=36)
        step8.next_to(step7, DOWN, buff=0.5)
        self.play(Write(step8))
        self.wait(2)

        # 11. 高亮最终结果
        result = MathTex("126 \\div 3 = 42", font_size=48, color=GREEN)
        result.next_to(long_division, DOWN, buff=1.5)
        self.play(Write(result))
        self.wait(2)

