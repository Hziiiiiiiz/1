from manim import *

class HelloManim(Scene):
    def construct(self):
        # 创建文本对象
        text = Text("Hello, Manim!", font_size=60)
        # 添加动画：文字从左侧滑入
        self.play(Write(text))
        # 保持画面2秒
        self.wait(2)
