from manim import *
class Tem(Scene):
    def construct(self):
        s=Square(color=RED,fill_opacity=0.5)
        c1=Circle(color=RED,fill_opacity=0.5).move_to(s.get_top())
        c2=c1.copy().move_to(s.get_right())
        group1=VGroup(s,c1,c2).rotate(45*DEGREES)
        self.play(Create(s),Create(c1),Create(c2))
        self.wait()
        self.play(group1.animate.set_opacity(1))
        self.wait(3)