from manim import *

class DrawCone(ThreeDScene):
    def construct(self):
        # 设置相机视角
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        
        # 定义圆锥参数
        resolution_fa = 24
        radius = 1
        height = 2
        
        # 使用参数方程来定义圆锥的表面
        def surface_function(u, v):
            x = u * np.cos(v)
            y = u * np.sin(v)
            z = height * (1 - u / radius) if u != 0 else 0
            return np.array([x, y, z])
        
        # 创建圆锥对象
        cone = Surface(
            surface_function,
            resolution=(resolution_fa, resolution_fa),
            u_range=[0, radius],
            v_range=[0, TAU]
        )
        
        # 给圆锥添加颜色，并设置其为阴影接收者
        cone.set_style(fill_opacity=0.7, stroke_width=0.5)
        cone.set_color(BLUE_D)
        
        # 添加圆锥到场景中
        self.add(cone)
        
        # 可选：添加一些动画来旋转视角展示3D效果
        self.begin_ambient_camera_rotation(rate=0.1)
        self.wait(5)
        self.stop_ambient_camera_rotation()