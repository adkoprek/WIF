from manim import *

from animations.scenes.video1.data import Example1Graph
from animations.utils.animations import tanim
from animations.utils.graphs import build_static_graph


class Theorems(Scene):
    def construct(self):
        graph = build_static_graph(
            Example1Graph.LINES,
            Example1Graph.EQUATION_COLORS,
            Example1Graph.CORNERS,
            (
                *Example1Graph.OBJECTIVE_COEFFICIENTS,
                Example1Graph.OBJECTIVE_MAX,
                Example1Graph.OBJECTIVE_COLOR,
            ),
            edge=LEFT,
            buff=1,
        )
        theorem = self.create_theorem()
        min_max_theorem = self.create_min_max_theorem(theorem)

        self.add(graph)
        tanim(self, *[graph.create_point(corner) for corner in Example1Graph.CORNERS])
        tanim(self, Create(theorem))
        tanim(self, Create(min_max_theorem))
        tanim(self, FadeOut(theorem), FadeOut(min_max_theorem))

    def create_theorem(self):
        return MathTex(
            r"\text{Existiert eine optimale Lösung } \\ \implies "
            r"\text{ befindet sich in einer Ecke}",
            font_size=36,
        ).to_edge(RIGHT, buff=2).to_edge(UP, buff=1)

    def create_min_max_theorem(self, anchor):
        return MathTex(
            r"\min f = - \max -f",
            font_size=36,
        ).next_to(anchor, DOWN, buff=1)
