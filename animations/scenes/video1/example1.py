
from manim import *

from animations.config import *
from animations.components.title import Title
from animations.components.inequality_graph import InequalityGraph
from animations.components.math_table import MathTable
from animations.scenes.video1.data import Example1Graph
from animations.utils.animations import tanim


COLUMN_COLORS = {
    1: C1,
    2: C2,
    3: C3
}

class Example1(Scene):
    def construct(self):
        self.title = Title("Daten der Textilfirma")
        self.con_table = self.create_con_table()
        self.x = self.create_variable("x", self.con_table.get_cell(0, 1))
        self.y = self.create_variable("y", self.con_table.get_cell(0, 2))
        self.eqs = VGroup()
        self.graph = InequalityGraph(
            Example1Graph.LINES
        ).to_edge(RIGHT, buff=0.8)
        self.sol_table = self.create_sol_table()

        self.add(self.title)
        self.create_constraint_table()
        self.create_equations()
        self.show_graph()
        self.show_solution_table()

    def create_constraint_table(self):
        for _ in range(5):
            self.wait(1)
            tanim(self, self.con_table.create_next_row())

        self.wait(1)
        tanim(self, Write(self.x), Write(self.y))
        self.wait(1)

    def create_equations(self):
        for i in range(1, 4):
            self.eqs.add(self.morph_into_constraint(
                self.con_table.get_cell(i, 1),
                self.con_table.get_cell(i, 2),
                self.con_table.get_cell(i, 3),
                self.con_table
            ))
            self.wait(1)

        self.eqs.add(self.morph_into_objective(
            self.con_table.get_cell(4, 1),
            self.con_table.get_cell(4, 2),
            self.con_table
        ))
        self.wait(1)

    def show_graph(self):
        tanim(
            self,
            FadeOut(self.title),
            FadeOut(self.con_table),
            FadeOut(self.x),
            FadeOut(self.y)
        )
        tanim(self, self.eqs.animate.to_edge(LEFT, buff=1))
        self.wait(1)

        tanim(self, *[
            eq.animate.set_color(color)
            for eq, color in zip(self.eqs, Example1Graph.EQUATION_COLORS)
        ])
        self.wait(1)

        tanim(self, self.graph.create_coordinate_system())
        self.wait(1)

        for i in range(len(Example1Graph.LINES)):
            tanim(
                self,
                self.graph.create_next_line(
                    Example1Graph.EQUATION_COLORS[i]
                ),
            )
            self.wait(1)

        tanim(
            self,
            self.graph.highlight_feasible_region(Example1Graph.CORNERS),
        )
        self.wait(1)

        tanim(self, self.graph.create_objective(
            *Example1Graph.OBJECTIVE_COEFFICIENTS,
            Example1Graph.OBJECTIVE_START,
            color=Example1Graph.OBJECTIVE_COLOR,
        ))
        self.wait(1)

        tanim(
            self,
            self.graph.animate_objective(c=Example1Graph.OBJECTIVE_MAX),
        )
        self.wait(1)

    def show_solution_table(self):
        tanim(self, FadeOut(self.eqs))
        tanim(self, self.graph.animate.to_edge(LEFT, buff=1))
        self.wait(1)

        tanim(self, self.sol_table.create_next_row())
        self.wait(1)

        ad1 = self.graph.create_point(
            Example1Graph.CORNERS[0],
            scale_factor=1.5,
        )
        d1 = self.graph.point[-1]
        tanim(self, ad1, self.sol_table.create_next_row())
        self.wait(1)

        ad2 = self.graph.create_point(
            Example1Graph.CORNERS[1],
            scale_factor=1.5,
        )
        d2 = self.graph.point[-1]
        tanim(self, ad2, self.sol_table.create_next_row())
        self.wait(1)

        ad3 = self.graph.create_point(
            Example1Graph.CORNERS[4],
            scale_factor=1.5,
        )
        d3 = self.graph.point[-1]
        tanim(self, ad3, self.sol_table.create_next_row())
        self.wait(1)

        ad4 = self.graph.create_point(
            Example1Graph.CORNERS[2],
            scale_factor=1.5,
        )
        d4 = self.graph.point[-1]
        tanim(self, ad4, self.sol_table.create_next_row())
        self.wait(1)

        ad5 = self.graph.create_point(
            Example1Graph.CORNERS[3],
            scale_factor=1.5,
        )
        d5 = self.graph.point[-1]
        tanim(self, ad5, self.sol_table.create_next_row())
        self.wait(1)

        tanim(
            self,
            self.sol_table.get_row(5).animate.set_stroke(width=2),
            FadeOut(d1),
            FadeOut(d2),
            FadeOut(d3),
            FadeOut(d4),
        )
        self.wait(1)

        tanim(self, self.graph.highlight_line(0))
        self.wait(1)

        tanim(self, self.graph.highlight_line(2))
        self.wait(1)

        tanim(self, self.graph.highlight_line(1))
        self.wait(1)

        tanim(self, FadeOut(self.sol_table), FadeOut(d5))
        self.wait(1)

    def fade_out_graph(self):
        d5 = self.graph.point[-1]
        tanim(self, FadeOut(self.graph), FadeOut(d5))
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

        tanim(
            self,
            TransformFromCopy(a1, constraint[0]),
            TransformFromCopy(a2, constraint[3]),
            TransformFromCopy(b1, constraint[6]),
            run_time=1.5
        )

        tanim(self, *[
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

        tanim(
            self,
            TransformFromCopy(c1, objective[1]),
            TransformFromCopy(c2, objective[4]),
            run_time=1.5
        )

        tanim(self, *[
            FadeIn(objective[i]) for i in (0, 2, 3, 5)
        ])

        return objective

