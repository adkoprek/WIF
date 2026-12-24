from manim import *

from animations.components.title import Title
from animations.scenes.video1.data import Example1Graph
from animations.utils.animations import tanim
from animations.utils.graphs import build_static_graph


class Exceptions(Scene):
    def construct(self):
        title = Title("Sonderfälle")
        graph = build_static_graph(
            Example1Graph.LINES,
            Example1Graph.EQUATION_COLORS,
            Example1Graph.CORNERS,
            (
                *Example1Graph.OBJECTIVE_COEFFICIENTS,
                Example1Graph.OBJECTIVE_MAX,
                Example1Graph.OBJECTIVE_COLOR,
            ),
            edge=RIGHT,
            buff=0.8,
        )

        self.add(graph)
        tanim(self, Create(title))
        self.wait(1)
