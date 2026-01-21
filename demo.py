from manim import *
class Tem(Scene):
    def construct(self):
        s=Square(color=RED,fill_opacity=0.5)
        c1=Circle(color=RED,fill_opacity=0.5).move_to(s.get_top())
        c2=c1.copy().move_to(s.get_right())
        group1=VGroup(s,c1,c2).rotate(45*DEGREES)
        self.play(Create(s),Create(c1),Create(c2))
        self.wait()
        self.play(group1.animate.to_edge(LEFT,buff=1))
        self.wait()
        
        r1=Rectangle(color=RED,height=4,width=4/5,fill_opacity=0.5).rotate(45*DEGREES)
        r2=r1.copy().rotate(90*DEGREES)
        group2=VGroup(r1,r2)
        self.play(Create(group2))
        self.wait()
        
        sbig=Square(color=RED,fill_opacity=0.5,side_length=(4+4/5)/(2**0.5))
        csma111=Circle(color=BLACK,fill_opacity=0.5,radius=0.5).move_to(LEFT*0.7+UP*0.5)
        csma112=csma111.copy().move_to(RIGHT*0.7+UP*0.5)
        group3=VGroup(sbig,csma111,csma112).to_edge(RIGHT,buff=1)
        self.play(Create(group3))
        self.wait()
        
        biggroup=VGroup(group1,group2,group3)
        self.play(biggroup.animate.set_opacity(1))
        self.wait(3)