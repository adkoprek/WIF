from manim import *

from animations.config import *
from animations.utils.animations import tanim
from animations.components.title import Title
from animations.scenes.video1.data import BasicsGraph
from animations.components.inequality_graph import InequalityGraph


class Basics(Scene):
    def construct(self):
        title = Title("Lineare Optimierung")

        self.add(title)
        problem = self.show_example_problem()
        self.show_linearity(problem)
        graph = self.show_feasible_region(problem)
        tanim(self, FadeOut(problem), FadeOut(title), FadeOut(graph))

    def show_example_problem(self):
        variables = MathTex(r"x_1,x_2\in\mathbb{R}", font_size=34)
        nonnegativity = MathTex(r"x_1\geq 0,\quad x_2\geq 0", font_size=34)
        constraint1 = MathTex(r"x_1+2x_2\leq 8", font_size=34)
        constraint2 = MathTex(r"3x_1+2x_2\leq 12", font_size=34)
        constraints = VGroup(constraint1, constraint2)
        constraints.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        objective = MathTex(r"\max\ z=3x_1+4x_2", font_size=34)

        constraints_title = Text("Nebenbedingungen", font_size=20)

        problem = VGroup(
            Text("Variablen", font_size=20), variables,
            Text("Nichtnegativität", font_size=20), nonnegativity,
            constraints_title, constraints,
            Text("Zielfunktion", font_size=20), objective,
        )
        problem.arrange_in_grid(
            rows=4,
            cols=2,
            buff=(0.8, 0.5),
            col_alignments="ll",
        )
        problem.to_edge(LEFT, buff=0.8)

        constraints_title.match_y(constraint1)

        for i in range(0, len(problem), 2):
            tanim(self, Write(problem[i]), Write(problem[i + 1]))
            self.wait(0.5)

        return problem

    def show_linearity(self, anchor):
        nonlinear_terms = VGroup(
            MathTex(r"x_1^2", font_size=48),
            MathTex(r"x_1x_2", font_size=48),
        )
        nonlinear_terms.arrange(RIGHT, buff=1.5)
        nonlinear_terms.next_to(anchor, RIGHT, buff=1.8)

        tanim(self, *[Write(term) for term in nonlinear_terms])
        tanim(self, *[term.animate.set_color(RED) for term in nonlinear_terms])
        tanim(self, FadeOut(nonlinear_terms))

    def show_feasible_region(self, anchor):
        graph = InequalityGraph(BasicsGraph.LINES, ticks=0)
        graph.scale(0.65)
        graph.next_to(anchor, RIGHT, buff=1.5)

        for color in (BasicsGraph.EQUATION_COLORS):
            graph.create_next_line(color)

        tanim(self, FadeIn(graph))
        tanim(self, graph.highlight_feasible_region(BasicsGraph.CORNERS))
        tanim(self, graph.create_point(BasicsGraph.START_POINT, color=YELLOW))
        tanim(self, graph.animate_point(0, BasicsGraph.OPTIMUM), run_time=2)

        return graph
