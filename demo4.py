from manim import *

class MultiplicationAnimation(Scene):
    def construct(self):
        # 设置数字
        num1 = 123
        num2 = 45

        str_num1 = str(num1)
        str_num2 = str(num2)

        # 所有数字宽度统一（假设每个数字占 0.6 单位宽）
        digit_width = 0.8

        # 创建数字对象（从左到右创建，但按字符串顺序）
        digits1 = [Integer(int(d), color=WHITE, font_size=36) for d in str_num1]
        digits2 = [Integer(int(d), color=WHITE, font_size=36) for d in str_num2]

        # 使用 VGroup 排列第一行（右对齐）
        top_line = VGroup(*digits1)
        top_line.arrange(RIGHT, buff=digit_width).shift(UP * 1)  # 整体上移 UP*1

        # 第二行：× 符号和第二数字
        times_symbol = MathTex("\\times", font_size=36).next_to(top_line, LEFT, buff=0.5).align_to(top_line, DOWN)
        second_line = VGroup(*digits2)
        second_line.arrange(RIGHT, buff=digit_width)
        second_line.next_to(top_line, DOWN, buff=0.7, aligned_edge=RIGHT)

        # 组合 × 和 second_line
        lower_group = VGroup(times_symbol, second_line)

        # 横线 1：在第二行下方
        underline1_start = top_line.get_left() + LEFT * 0.2
        underline1_end = top_line.get_right() + RIGHT * 0.2
        underline1 = Line(underline1_start, underline1_end).next_to(second_line, DOWN, buff=0.2)

        # 显示前两行
        self.play(
            Write(top_line),
            Write(second_line),
            Write(times_symbol)
        )
        self.play(Create(underline1))
        self.wait(0.5)

        # 存储中间结果行
        partial_results = []
        all_carry_texts = []

        # 第二个数的每一位（从右到左处理）
        for idx, d2_char in enumerate(reversed(str_num2)):
            d2 = int(d2_char)
            carry = 0
            result_digits_mobs = []  # 当前行的结果数字
            current_row_position = len(partial_results)  # 当前是第几行结果（0起）

            # === 高亮当前正在乘的这一位（d2）===
            col_idx = -(idx + 1)  # 右数第 idx+1 位
            digit_to_highlight = digits2[col_idx]
            self.play(digit_to_highlight.animate.set_color(YELLOW), run_time=0.5)

            # 逐位相乘（从右到左）
            for j, d1_char in enumerate(reversed(str_num1)):
                d1 = int(d1_char)
                pos_j = len(str_num1) - 1 - j  # 左数索引

                # 计算
                product = d1 * d2 + carry
                digit_val = product % 10
                carry = product // 10

                # 定位：基于 top_line 的位置 + 向下偏移 + 左移（用于十位、百位等）
                target_pos = top_line[pos_j].get_center()
                vertical_offset = DOWN * (1.5 + current_row_position * 0.8)
                horizontal_shift = LEFT * idx  # 十位开始要左移一位
                final_pos = target_pos + np.array([horizontal_shift[0], 0, 0]) + vertical_offset

                # 创建结果数字
                result_digit = Integer(digit_val, color=BLUE, font_size=32).move_to(final_pos)

                # === 高亮相乘的两个数字 ===
                d1_digit = digits1[pos_j]
                self.play(d1_digit.animate.set_color(YELLOW), run_time=0.2)

                # 临时显示乘积
                temp = Integer(product, color=PURPLE, font_size=28).move_to(result_digit.get_center())
                self.play(FadeIn(temp), run_time=0.2)
                self.play(Transform(temp, result_digit), run_time=0.3)
                self.remove(temp)
                self.add(result_digit)
                result_digits_mobs.append(result_digit)

                # 恢复颜色
                self.play(d1_digit.animate.set_color(WHITE), run_time=0.2)

            # === 处理最后的进位 ===
            if carry > 0:
                # 进位放在最左边
                leftmost_x = top_line[0].get_center()[0] - digit_width * (idx + 1)
                y_pos = result_digits_mobs[-1].get_center()[1]
                carry_digit = Integer(carry, color=BLUE, font_size=32).move_to([leftmost_x, y_pos, 0])
                self.play(FadeIn(carry_digit), run_time=0.3)
                result_digits_mobs.insert(0, carry_digit)

            # 按位置排序并创建组
            result_digits_mobs.sort(key=lambda m: m.get_center()[0])  # 从左到右排
            result_row = VGroup(*result_digits_mobs)
            partial_results.append(result_row)
            self.wait(0.3)

            # 恢复乘数颜色
            self.play(digit_to_highlight.animate.set_color(WHITE), run_time=0.3)

        # === 添加第二条横线（在所有部分积之后）===
        last_result = partial_results[-1]
        underline2 = Line(underline1_start, underline1_end).next_to(last_result, DOWN, buff=0.2)
        self.play(Create(underline2))
        self.wait(0.5)

        # === 显示最终结果：num1 × num2 ===
        final_value = num1 * num2
        str_final = str(final_value)
        final_digits = [Integer(int(d), color=GREEN, font_size=36) for d in str_final]

        # 定位：右对齐到最后一个部分积的位置
        for i, digit in enumerate(final_digits):
            aligned_index = len(str_num1) - len(str_final) + i
            if 0 <= aligned_index < len(top_line):
                target_pos = top_line[aligned_index].get_center()
            else:
                shift_dir = LEFT if aligned_index < 0 else RIGHT
                extra_shift = abs(aligned_index) * digit_width
                target_pos = top_line[0].get_center() + shift_dir * extra_shift
            digit.move_to(target_pos + DOWN * (1.5 + len(partial_results) * 0.8))

        final_group = VGroup(*final_digits)

        # 显示最终结果
        self.play(FadeIn(final_group))
        self.wait(0.5)

        # 框出最终答案
        final_box = SurroundingRectangle(final_group, color=GREEN, buff=0.1, stroke_width=3)
        self.play(Create(final_box))
        self.wait(2)
