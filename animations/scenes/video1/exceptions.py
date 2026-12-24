from manim import *

from animations.config import *
from animations.components.title import Title
from animations.scenes.video1.data import Example1Graph, InfeasibleGraph, UnboundedGraph
from animations.utils.animations import tanim
from animations.utils.graphs import build_static_graph


class Exceptions(Scene):
    def construct(self):
        title = Title("Sonderfälle")

        tanim(self, Create(title))
        self.show_parallel()
        self.show_errors()

    def show_parallel(self):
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
            buff=0.8,
        )

        self.add(graph)
        tanim(self, graph.animate_objective(a=21.25, b=21.25))
        tanim(
            self,
            graph.create_segment(
                (100, 100),
                (75, 125),
                color=ACCENT,
                stroke_width=10,
            ),
        )
        tanim(self, graph.highlight_segment(0))

        tanim(self, FadeOut(graph))

    def show_errors(self):
        unbounded_graph = build_static_graph(UnboundedGraph.LINES)
        infeasible_graph = build_static_graph(InfeasibleGraph.LINES)
        unbounded_graph.scale(0.5)
        infeasible_graph.scale(0.5)

        graphs = VGroup(unbounded_graph, infeasible_graph).arrange(
            RIGHT, buff=0.5
        ).move_to(DOWN * 0.3)

        unbounded_label = MathTex(
            r"\text{Unbeschränkt}",
            font_size=32,
        ).next_to(unbounded_graph, DOWN, buff=0.5)
        infeasible_label = MathTex(
            r"\text{Unzulässig}",
            font_size=32,
        ).next_to(infeasible_graph, DOWN, buff=0.5)

        tanim(
            self,
            Create(unbounded_graph),
            FadeIn(unbounded_label),
        )
        tanim(
            self,
            unbounded_graph.create_arrow(
                ORIGIN,
                UnboundedGraph.OBJECTIVE_DIRECTION,
                color=ACCENT,
                stroke_width=6,
            ),
        )

        tanim(
            self,
            Create(infeasible_graph),
            FadeIn(infeasible_label),
        )
