from manim import *
import numpy as np

class CosmicGalaxy(ThreeDScene):
    def construct(self):
        # 深空背景
        self.camera.background_color = BLACK

        # === 1. 背景恒星（静态）===
        stars = VGroup()
        for _ in range(800):
            x = np.random.uniform(-8, 8)
            y = np.random.uniform(-5, 5)
            z = np.random.uniform(-2, 2)
            opacity = np.random.uniform(0.1, 0.6)
            size = np.random.uniform(0.02, 0.08)
            star = Dot(
                point=[x, y, z],
                color=WHITE,
                radius=size,
                fill_opacity=opacity
            )
            stars.add(star)
        self.add(stars)

        # === 2. 银河螺旋臂（参数化螺旋）===
        def spiral_arm(t, arm_offset=0, scale=1.0):
            # 对数螺旋：r = a * exp(b * theta)
            a = 0.3
            b = 0.2
            theta = t + arm_offset
            r = a * np.exp(b * theta) * scale
            x = r * np.cos(theta)
            y = r * np.sin(theta)
            z = 0.1 * np.sin(0.5 * theta)  # 微微起伏
            return np.array([x, y, z])

        arms = VGroup()
        num_arms = 4
        for i in range(num_arms):
            arm = ParametricFunction(
                lambda t, offset=i * TAU / num_arms: spiral_arm(t, arm_offset=offset, scale=3),
                t_range=[0, 6],  # 控制螺旋长度
                color=interpolate_color(PURPLE, BLUE, i / num_arms),
                stroke_width=8,
                stroke_opacity=0.9
            ).set_sheen_direction(RIGHT).set_sheen(0.5)
            arms.add(arm)

        # 添加发光效果：通过多层半透明复制实现
        glow_group = VGroup()
        for i in range(4):
            glow = arms.copy()
            glow.set_stroke(opacity=0.2 - i*0.04, width=12 - i*2)
            glow_group.add(glow)

        galaxy = VGroup(glow_group, arms).scale(1.2)

        self.play(FadeIn(galaxy, run_time=2))
        self.wait(0.5)

        # === 3. 缓慢旋转银河 ===
        self.play(
            Rotate(galaxy, angle=TAU, about_point=ORIGIN, run_time=20, rate_func=linear),
            run_time=20
        )

        # === 4. 前景漂浮星尘（增强纵深感）===
        dust = VGroup()
        for _ in range(100):
            point = np.random.uniform(-3, 3, 3)
            d = Dot(
                point=point,
                color=interpolate_color(BLUE_A, PURPLE_A, np.random.random()),
                radius=np.random.uniform(0.03, 0.07),
                fill_opacity=np.random.uniform(0.3, 0.7)
            )
            dust.add(d)

        self.add(dust)
        # 让星尘缓慢向镜头飘动（z 增加）
        self.play(
            dust.animate.shift(IN * 2).set_opacity(0),
            run_time=8,
            rate_func=smooth
        )

        self.wait(2)