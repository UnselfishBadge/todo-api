from manim import *

class LaraExplosion(Scene):
    def construct(self):
        # 1. Cenário: Guarujá (simplificado)
        bg = Rectangle(width=16, height=9, fill_opacity=1, color=BLUE)
        beach_text = Text("Praia de Guarujá", font_size=30).to_corner(UP + LEFT)

        # Lara: Cabeça e Corpo (Círculos/Elipses para representação 2D)
        lara = VGroup(
            Circle(radius=0.5, color=WHITE, fill_opacity=1).shift(UP*0.5), # Cabeça
            Ellipse(width=0.8, height=1.5, color=RED, fill_opacity=1).shift(DOWN*0.5), # Corpo
            # Cabelos cacheados (círculos amarelos)
            *[Circle(radius=0.15, color=YELLOW, fill_opacity=1).shift(UP*1.1 + RIGHT*0.2 * i) for i in range(-2, 3)]
        )

        # Adicionar ao cenário
        self.add(bg, beach_text, lara)

        # Subtitle 1
        subtitle = Text("Ai... minha barriga...", font_size=40).to_edge(DOWN)
        self.play(Write(subtitle))
        self.wait(2)

        # 2. Dor de barriga
        subtitle2 = Text("Eu não... aguento... mais!", font_size=40).to_edge(DOWN)
        self.play(Transform(subtitle, subtitle2))

        # Animação de dor (ela balança)
        self.play(Wiggle(lara, scale_value=1.05, rotation_angle=0.08), run_time=1)
        self.wait(1)

        # 3. O Pum
        subtitle3 = Text("PUUUUUUUUM!", font_size=100, color=GREEN).center()
        self.play(FadeOut(subtitle), Write(subtitle3))
        self.play(Indicate(lara), run_time=0.5)
        self.wait(1)

        # 4. A Explosão
        self.play(FadeOut(lara, bg, subtitle3))
        explosion = Circle(radius=0.1, color=ORANGE, fill_opacity=1)
        self.play(explosion.animate.scale(100), run_time=1)

        final_text = Text("KABOOOOOM!", font_size=100, color=RED).center()
        self.play(Write(final_text))
        self.wait(2)
