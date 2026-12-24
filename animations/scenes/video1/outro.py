from manim import *

from animations.config import ACCENT
from animations.components.inequality_graph import InequalityGraph
from animations.components.title import Title
from animations.scenes.video1.data import Example1Graph
from animations.utils.animations import tanim


class Outro(Scene):
    def construct(self):
        title = Title("Zusammenfassung")

        tanim(self, Write(title))
        self.show_summary()
        self.show_corner_explosion()
        self.show_teaser(title)

    def show_summary(self):
        blocks = VGroup(
            self.create_summary_block(
                "Variablen", r"x_1, x_2"
            ),
            self.create_summary_block(
                "Zielfunktion", r"\max/\min\ f(x)"
            ),
            self.create_summary_block(
                "Nebenbedingungen", r"a_1 x_1 + a_2 x_2 \leq b"
            ),
        )
        blocks.arrange(RIGHT, buff=0.35)
        blocks.shift(UP * 0.8)

        theorem = MathTex(
            r"\text{Existiert eine optimale Lösung } \\ \implies "
            r"\text{ befindet sich in einer Ecke}",
            font_size=36,
        ).next_to(blocks, DOWN, buff=0.8)

        tanim(
            self,
            LaggedStart(
                *[FadeIn(block, shift=UP * 0.2) for block in blocks],
                lag_ratio=0.25,
            ),
        )
        tanim(self, Write(theorem))
        tanim(
            self,
            FadeOut(blocks),
            FadeOut(theorem),
        )

    def show_corner_explosion(self):
        square = Square(1.8, color=ACCENT)
        front = Square(1.4, color=ACCENT)
        back = front.copy().shift(UR * 0.6)
        links = VGroup(*[
            Line(a, b, color=ACCENT)
            for a, b in zip(front.get_vertices(), back.get_vertices())
        ])
        cube = VGroup(front, back, links)
        question = Text("?", font_size=96, color=ACCENT)
        shapes = VGroup(square, cube, question).arrange(RIGHT, buff=1.8).shift(UP * 0.4)
 
        captions = VGroup(*[
            Text(text, font_size=24).move_to([shape.get_x(), -1.4, 0])
            for shape, text in zip(shapes, ["2 Variablen", "3 Variablen", "4+ Variablen"])
        ])
 
        for shape, caption in zip(shapes, captions):
            tanim(self, Create(shape), FadeIn(caption))
 
        tanim(self, FadeOut(shapes), FadeOut(captions))
 
    def show_teaser(self, title):
        teaser = VGroup(
            Text("Video 2", font_size=48, color=ACCENT),
            Text("Der Simplex-Algorithmus", font_size=36),
        ).arrange(DOWN, buff=0.4)
        tanim(self, FadeOut(title), FadeIn(teaser, scale=0.8))

    @staticmethod
    def create_summary_block(label, expression, height=1.2):
        content = VGroup(
            Text(label, font_size=24, color=ACCENT),
            MathTex(expression, font_size=30),
        ).arrange(DOWN, buff=0.25)
        frame = Rectangle(width=content.width + 0.6, height=height, color=ACCENT)
        frame.move_to(content)
        return VGroup(frame, content)
