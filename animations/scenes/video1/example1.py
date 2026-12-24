
from manim import *

from animations.config import *
from animations.components.title import Title
from animations.components.InequalityGraph import InequalityGraph
from animations.components.math_table import MathTable


COLUMN_COLORS = {
    1: C1,
    2: C2,
    3: C3
}

EQUATION_COLORS = [C1, C2, C3, C4]

LINES = [
    ((0, 200), (200, 0), "<="),
    ((0, 300), (150, 0), "<="),
    ((0, 150), (300, 50), "<=")
]

CORNERS = [(0, 0), (150, 0), (100, 100), (75, 125), (0, 150)]


class Example1(Scene):
    def construct(self):
        title = Title("Daten der Textilfirma")
        con_table = self.create_con_table()
        x = self.create_variable("x", con_table.get_cell(0, 1))
        y = self.create_variable("y", con_table.get_cell(0, 2))
        eqs = VGroup()
        graph = InequalityGraph(LINES).to_edge(RIGHT, buff=0.8)
        sol_table = self.create_sol_table()

        self.add(title)

        for _ in range(5):
            self.wait(1)
            self.play(con_table.create_next_row())

        self.wait(1)
        self.play(Write(x), Write(y))
        self.wait(1)

        for i in range(1, 4):
            eqs.add(self.morph_into_constraint(
                con_table.get_cell(i, 1),
                con_table.get_cell(i, 2),
                con_table.get_cell(i, 3),
                con_table
            ))
            self.wait(1)

        eqs.add(self.morph_into_objective(
            con_table.get_cell(4, 1),
            con_table.get_cell(4, 2),
            con_table
        ))

        self.wait(1)

        self.play(
            FadeOut(title),
            FadeOut(con_table),
            FadeOut(x),
            FadeOut(y)
        )
        self.play(eqs.animate.to_edge(LEFT, buff=1))
        self.wait(1)

        self.play(*[
            eq.animate.set_color(color)
            for eq, color in zip(eqs, EQUATION_COLORS)
        ])
        self.wait(1)

        self.play(Create(graph.axes), Create(graph.labels))

        for i in range(len(LINES)):
            self.wait(1)
            self.play(graph.add_next_line(EQUATION_COLORS[i]))

        self.wait(1)
        self.play(graph.highlight_feasible_region(CORNERS))
        self.wait(1)

        self.play(graph.add_objective(
            15, 25, 1500, color=EQUATION_COLORS[3]
        ))
        self.wait(1)

        self.play(graph.animate_c(4250))
        self.wait(1)

        self.play(FadeOut(eqs))
        self.play(graph.animate.to_edge(LEFT, buff=1))
        self.wait(1)

        self.play(sol_table.create_next_row())
        self.wait(1)

        d1, ad1 = graph.construct_point((0, 0), scale_factor=1.5)
        self.play(ad1, sol_table.create_next_row())
        self.wait(1)

        d2, ad2 = graph.construct_point((150, 0), scale_factor=1.5)
        self.play(ad2, sol_table.create_next_row())
        self.wait(1)

        d3, ad3 = graph.construct_point((0, 150), scale_factor=1.5)
        self.play(ad3, sol_table.create_next_row())
        self.wait(1)

        d4, ad4 = graph.construct_point((100, 100), scale_factor=1.5)
        self.play(ad4, sol_table.create_next_row())
        self.wait(1)

        d5, ad5 = graph.construct_point((75, 125), scale_factor=1.5)
        self.play(ad5, sol_table.create_next_row())
        self.wait(1)

        self.play(
            sol_table.get_row(5).animate.set_stroke(width=2),
            FadeOut(d1),
            FadeOut(d2),
            FadeOut(d3),
            FadeOut(d4),
        )
        self.wait(1)

        self.play(graph.highlight_line(0))
        self.wait(1)

        self.play(graph.highlight_line(2))
        self.wait(1)

        self.play(graph.highlight_line(1))
        self.wait(1)

        self.play(FadeOut(sol_table))
        self.wait(1)

        self.play(ad1, ad2, ad3, ad4, ad5)
        self.wait(1)

        theorem = self.create_theorem()
        self.play(Create(theorem))
        self.wait(1)

        min_max_theorem = self.create_min_max_theorem(theorem)
        self.play(Create(min_max_theorem))
        self.wait(1)

        self.play(FadeOut(theorem), FadeOut(min_max_theorem), FadeOut(graph), FadeOut(d1), FadeOut(d2), FadeOut(d3), FadeOut(d4), FadeOut(d5))
        self.wait(1)

    def create_con_table(self):
        table = MathTable([
            [r"\text{Ressource}", r"\text{Pro Hemd}", r"\text{Pro Hose}", r"\text{Verfügbar}"],
            [r"\text{Näherei } (h)", 1, 1, 200],
            [r"\text{Färberei } (h)", 2, 1, 300],
            [r"\text{Stoff } (m^2)", 1, 3, 450],
            [r"\text{Gewinn } (\text{CHF})", 15, 25, ""]
        ],
            line_color=ACCENT
        )

        for col, color in COLUMN_COLORS.items():
            table.get_column(col).set_color(color)

        table.to_edge(LEFT, buff=0.8)
        return table

    def create_sol_table(self):
        table = MathTable([
            [r"\text{Ecke}", r"\text{Hemd}", r"\text{Hose}", r"\text{Gewinn}"],
            [r"(0,0)", 0, 0, r"0 \text{ CHF}"],
            [r"(150,0)", 150, 0, r"2 \, 250 \text{ CHF}"],
            [r"(0,150)", 0, 150, r"3 \, 750 \text{ CHF}"],
            [r"(100,100)", 100, 100, r"4 \, 000 \text{ CHF}"],
            [r"(75,125)", 75, 125, r"4 \, 250 \text{ CHF}"]
        ],
            line_color=ACCENT
        )

        table.to_edge(RIGHT, buff=0.8).to_edge(UP, buff=0.8)
        return table

    def create_variable(self, name, anchor):
        variable = MathTex(name, font_size=46, color=anchor.get_color())
        variable.next_to(anchor, direction=UP, buff=0.3)
        return variable

    def morph_into_constraint(self, a1, a2, b1, anchor):
        constraint = MathTex(
            a1.tex_string, r"\cdot x", "+", a2.tex_string,
            r"\cdot y", r"\leq", b1.tex_string,
            font_size=36
        )

        constraint.next_to(anchor, RIGHT, buff=.8)
        constraint.set_y(b1.get_y())

        constraint[0:2].set_color(a1.get_color())
        constraint[3:5].set_color(a2.get_color())
        constraint[6].set_color(b1.get_color())

        self.play(
            TransformFromCopy(a1, constraint[0]),
            TransformFromCopy(a2, constraint[3]),
            TransformFromCopy(b1, constraint[6]),
            run_time=1.5
        )

        self.play(*[
            FadeIn(constraint[i]) for i in (1, 2, 4, 5)
        ])

        return constraint

    def morph_into_objective(self, c1, c2, anchor):
        objective = MathTex(
            r"\max\ z =", c1.tex_string, "x", "+",
            c2.tex_string, "y",
            font_size=36
        )

        objective.next_to(anchor, RIGHT, buff=0.8)
        objective.set_y(c1.get_y())

        objective[1:3].set_color(c1.get_color())
        objective[4:6].set_color(c2.get_color())

        self.play(
            TransformFromCopy(c1, objective[1]),
            TransformFromCopy(c2, objective[4]),
            run_time=1.5
        )

        self.play(*[
            FadeIn(objective[i]) for i in (0, 2, 3, 5)
        ])

        return objective

    def create_theorem(self):
        return MathTex(
            r"\text{Existiert eine optimale Lösung } \\ \implies \text{ befindet sich in einer Ecke}",
            font_size=36
        ).to_edge(RIGHT, buff=2).to_edge(UP, buff=1)

    def create_min_max_theorem(self, anchor):
        return MathTex(
            r"\min f = - \max -f",
            font_size=36
        ).next_to(anchor, DOWN, buff=1)
