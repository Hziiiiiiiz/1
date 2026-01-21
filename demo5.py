from manim import *
import argparse
import sys

class VerticalMultiplicationAnimation(Scene):
    def __init__(self, num1=123, num2=45, digit_width=0.8, **kwargs):
        super().__init__(**kwargs)
        self.num1 = num1
        self.num2 = num2
        self.digit_width = digit_width
        self.result_font_size = 36




    def construct(self):
        num1, num2 = self.num1, self.num2
        str_num1, str_num2 = str(num1), str(num2)

        # ------------------- 创建顶部被乘数行 -------------------
        digits1 = [Integer(int(d), color=WHITE, font_size=36) for d in str_num1]
        top_line = VGroup(*digits1)
        top_line.arrange(RIGHT, buff=self.digit_width)
        top_line.shift(UP * 1.0)

        # ------------------- 第二行：× 和乘数 -------------------
        second_line = VGroup(*[Integer(int(d), color=WHITE, font_size=36) for d in str_num2])
        second_line.arrange(RIGHT, buff=self.digit_width)
        second_line.next_to(top_line, DOWN, buff=0.6, aligned_edge=RIGHT)

        # × 符号放在第一行最左再往左一点
        leftmost_x = top_line.get_left()[0]
        times_symbol = MathTex("\\times", font_size=48).move_to(
            np.array([leftmost_x - 0.6, second_line.get_center()[1], 0])
        )

        # 第一条横线（在第二行下方）
        underline1 = Line(
            start=top_line.get_left() + LEFT * 0.5,
            end=top_line.get_right() + RIGHT * 0.5
        ).next_to(second_line, DOWN, buff=0.2)

        # 显示前两行和横线
        self.play(Write(top_line), Write(times_symbol), Write(second_line))
        self.play(Create(underline1))
        self.wait(0.5)

        # ------------------- 列对齐系统：基于“右对齐” -------------------
        rightmost_x = top_line[-1].get_center()[0]  # 被乘数个位的 x 坐标

        def get_column_x(col_index_from_right):
            """返回从右数第 col_index_from_right 列的中心 x 坐标"""
            return rightmost_x - col_index_from_right * self.digit_width

        max_cols = len(str_num1) + len(str_num2) + 1  # 最大列数（用于进位）

        # ------------------- 存储每一行中间结果 -------------------
        partial_rows = []

        # 从右到左遍历乘数的每一位
        for idx, d2_char in enumerate(reversed(str_num2)):
            d2 = int(d2_char)
            carry = 0
            current_row_digits = []  # 当前行生成的所有数字 Mobject
            row_y = underline1.get_bottom()[1] - 0.8 * (idx + 1)  # 向下堆叠

            # === 高亮当前乘数中的这一位 ===
            multiplier_digit = second_line[-(idx + 1)]
            self.play(multiplier_digit.animate.set_color(YELLOW), run_time=0.5)

            # --- 逐位与被乘数相乘 ---
            for j, d1_char in enumerate(reversed(str_num1)):
                d1 = int(d1_char)
                pos_j = len(str_num1) - 1 - j  # 对应 digits1 的索引
                product = d1 * d2 + carry
                digit_val = product % 10
                carry = product // 10

                # 定位列位置（右数第 j+idx 列）
                target_col = j + idx
                x_pos = get_column_x(target_col)
                digit_mob = Integer(digit_val, color=BLUE, font_size=32).move_to(
                    np.array([x_pos, row_y, 0])
                )

                # 高亮相乘的两个数字
                multiplicand_digit = digits1[pos_j]
                self.play(
                    multiplicand_digit.animate.set_color(YELLOW),
                    run_time=0.4
                )

                # 显示临时乘积
                temp_text = Integer(product, color=PURPLE, font_size=28).move_to(digit_mob.get_center())
                self.play(FadeIn(temp_text, scale=0.6), run_time=0.2)
                self.play(Transform(temp_text, digit_mob), run_time=0.3)
                self.remove(temp_text)
                self.add(digit_mob)
                current_row_digits.append(digit_mob)

                # 恢复颜色
                self.play(multiplicand_digit.animate.set_color(WHITE), run_time=0.2)

            # === 处理剩余进位（可能多于一位）===
            extra_col = len(str_num1) + idx
            while carry > 0:
                digit = carry % 10
                x_pos = get_column_x(extra_col)
                carry_mob = Integer(digit, color=BLUE, font_size=32).move_to(
                    np.array([x_pos, row_y, 0])
                )
                self.play(FadeIn(carry_mob), run_time=0.3)
                current_row_digits.append(carry_mob)
                carry //= 10
                extra_col += 1

            # 排序从左到右，并保存整行
            current_row_digits.sort(key=lambda m: m.get_center()[0])
            row_group = VGroup(*current_row_digits)
            partial_rows.append(row_group)

            # 恢复乘数位颜色
            self.play(multiplier_digit.animate.set_color(WHITE), run_time=0.3)
            self.wait(0.3)

        # ------------------- 添加第二条横线（在所有部分积之后）-------------------
        if partial_rows:
            last_row = partial_rows[-1]
            underline2 = Line(
                start=top_line.get_left() + LEFT * 1,
                end=top_line.get_right() + RIGHT * 1
            ).next_to(last_row, DOWN, buff=0.3)
            self.play(Create(underline2))
            self.wait(0.5)

        # ------------------- 计算最终结果 -------------------
        final_value = num1 * num2
        str_final = str(final_value)
        final_digits = []

        final_y = underline2.get_bottom()[1] - 0.6
        for i, d in enumerate(str_final):
            col_idx = len(str_final) - 1 - i  # 右数第几列
            x_pos = get_column_x(col_idx)
            digit = Integer(int(d), color=GREEN, font_size=self.result_font_size).move_to(
                np.array([x_pos, final_y, 0])
            )
            final_digits.append(digit)

        final_group = VGroup(*final_digits)

        # 显示最终结果
        self.play(FadeIn(final_group, shift=DOWN * 0.5), run_time=0.8)

        # 框出答案
        result_box = SurroundingRectangle(
            final_group,
            color=GREEN,
            buff=0.15,
            stroke_width=3
        )
        self.play(Create(result_box), run_time=0.8)
        self.wait(2)


# =============== 主程序入口：支持命令行参数 ===============
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Animate vertical multiplication of two numbers.")
    parser.add_argument("--num1", type=int, default=123, help="First number (default: 123)")
    parser.add_argument("--num2", type=int, default=45, help="Second number (default: 45)")
    parser.add_argument("--preview", action="store_true", help="Preview animation after rendering")
    parser.add_argument("--high_quality", action="store_true", help="Use high quality mode")
    parser.add_argument("--output_dir", type=str, default=None, help="Custom output directory")

    args = parser.parse_args()

    # 配置渲染选项
    config.preview = args.preview
    config.quality = "high" if args.high_quality else "low"
    config.output_file = f"vertical_mult_{args.num1}x{args.num2}.mp4"

    if args.output_dir:
        config.media_dir = args.output_dir

    print(f"\n🎬 Rendering {args.num1} × {args.num2} using vertical multiplication...")
    print(f"   Quality: {'High' if args.high_quality else 'Low'}")
    print(f"   Output: {config.output_file}")

    scene = VerticalMultiplicationAnimation(num1=args.num1, num2=args.num2)
    scene.render()

    print("✅ Animation completed successfully!")
