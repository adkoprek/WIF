from manim import *

from animations.config import *
from animations.components.bipartite_graph import BipartiteGraph
from animations.components.inequality_graph import InequalityGraph
from animations.components.title import Title
from animations.utils.animations import tanim
from animations.components.math_table import MathTable
from animations.scenes.video1.data import Example2Transport


class Example2(Scene):
    def construct(self):
        title = Title("Transportproblem")

        tanim(self, Create(title))
        network = self.show_transport_situation()
        table = self.show_variable_table()
        equations = self.define_equations(title, table, network)
        table = self.draw_diagram(equations)
        self.show_solution(table)

    def show_transport_situation(self):
        network = BipartiteGraph(
            Example2Transport.LEFT_NODES,
            Example2Transport.RIGHT_NODES,
        )
        network.scale(1.2)

        tanim(self, network.create_left_layer())
        tanim(self, network.create_right_layer())

        node_animations = []
        for i, prices in enumerate(zip(
            Example2Transport.PRICES_L1,
            Example2Transport.PRICES_L2,
        )):
            price1, price2 = prices
            node_animations.append(
                network.create_edge(
                    0, i, label=f"{price1:.2f}"
                ),
            )
            node_animations.append(
                network.create_edge(
                    1, i, label=f"{price2:.2f}"
                ),
            )

        tanim(self, *node_animations)
        edge = network.get_edge(0, 1)
        edge_label = network.get_edge_label(0, 1)
        tanim(self, edge.animate.set_color(YELLOW), edge_label.animate.set_color(YELLOW))
        tanim(self, edge.animate.set_color(WHITE), edge_label.animate.set_color(WHITE))
        tanim(self, network.animate.to_edge(LEFT, buff=0.8))

        return network

    def show_variable_table(self):
        table = MathTable(
            [["", "S_1", "S_2", "S_3", ""],
             ["L_1", "", "", "", ""],
             ["L_2", "", "", "", ""],
             ["", "", "", "", ""]],
            column_widths=[0.8, 2, 2, 2, 0.8]
        )
        table.to_edge(RIGHT, buff=0.8)
        self.add(table)

        tanim(self, Create(table))

        tanim(self, table.transform_cell(1, 4, "400"),
                    table.transform_cell(2, 4, "250"))

        tanim(self, table.transform_cell(3, 1, "100"),
                    table.transform_cell(3, 2, "300"),
                    table.transform_cell(3, 3, "250"))

        tanim(self, table.transform_cell(3, 4, "650"))

        tanim(self, table.transform_cell(1, 1, "x"),
                    table.transform_cell(1, 2, "y"),
                    table.transform_cell(1, 3, "r"))

        tanim(self, table.transform_cell(2, 1, "v"),
                    table.transform_cell(2, 2, "t"),
                    table.transform_cell(2, 3, "u"))

        tanim(self, table.transform_cell(1, 3, "400 - x - y"))
        tanim(self, table.transform_cell(2, 1, "100 - x"))
        tanim(self, table.transform_cell(2, 2, "300 - y"))
        tanim(self, table.transform_cell(2, 3, "x + y - 150"))

        return table

    def define_equations(self, title, table, network):
        tanim(self, table.animate.shift(UP * 1))

        eq1 = MathTex(r"x \leq 100", font_size=36, color=C1)
        eq2 = MathTex(r"y \leq 300", font_size=36, color=C2)
        eq3 = MathTex(r"x + y \leq 400", font_size=36, color=C3)
        eq4 = MathTex(r"x + y \geq 150", font_size=36, color=C4)

        equations_col1 = VGroup(eq1, eq2).arrange(DOWN, buff=0.5)
        equations_col2 = VGroup(eq3, eq4).arrange(DOWN, buff=0.5)
       
        equations = VGroup(equations_col1, equations_col2)
        equations.arrange(RIGHT, buff=1)
        equations.next_to(table, DOWN, buff=0.8)

        cell = table.get_cell(2, 1)
        tanim(self, cell.animate.set_color(C1), Write(eq1))

        cell = table.get_cell(2, 2)
        tanim(self, cell.animate.set_color(C2), Write(eq2))

        cell = table.get_cell(1, 3)
        tanim(self, cell.animate.set_color(C3), Write(eq3))

        cell = table.get_cell(2, 3)
        tanim(self, cell.animate.set_color(C4), Write(eq4))

        objective_term_data = [
            ("x", 1.5),
            ("y", 3.2),
            ("(400 - x - y)", 1.2),
            ("(100 - x)", 2.3),
            ("(300 - y)", 1.2),
            ("(x + y - 150)", 2.1),
        ]

        objective_header = MathTex(r"\min z =", font_size=26)
        objective_array = [objective_header]
        objective_animations = [Write(objective_header)]

        for i in range(0, len(objective_term_data)):
            amount_d, coeff_d = objective_term_data[i]
            coeff = MathTex(coeff_d, font_size=26)
            dot = MathTex(r"\cdot", font_size=26)
            amount = MathTex(amount_d, font_size=26)
            plus = MathTex(r"+", font_size=26)
            if (i != 0):
                objective_array.append(plus)
            objective_array.append(coeff)
            objective_array.append(dot)
            objective_array.append(amount)

            objective_animations.append(
                LaggedStart(
                    Write(plus) if (i != 0) else Wait(0),
                    TransformFromCopy(
                        network.get_edge_label(i // 3, i % 3).copy(),
                        coeff
                    ),
                    Write(dot),
                    TransformFromCopy(
                        table.get_cell(1 + (i // 3), 4).copy(),
                        amount
                    ),
                )
            )

        objective = VGroup(*objective_array).arrange(RIGHT, buff=0.1)
        objective.to_edge(DOWN, buff=0.8)

        tanim(
            self,
            LaggedStart(*objective_animations, lag_ratio=0.3),
        )

        objective_simplified = MathTex(r"\min z = 0.1 x + 3.2 y + 755", font_size=26)
        objective_simplified.to_edge(DOWN, buff=0.8)
        tanim(self, ReplacementTransform(objective, objective_simplified))

        objective_0 = MathTex(r"\min z = 0.1 x + 3.2 y", font_size=26)
        objective_0.to_edge(DOWN, buff=0.8)
        tanim(self, ReplacementTransform(objective_simplified, objective_0))

        tanim(self, FadeOut(table), FadeOut(network), FadeOut(title))

        eq_target = equations.copy().arrange(DOWN, buff=0.5)
        obj_target = objective_0.copy().set_color(ACCENT).set(font_size=36)
        obj_target.next_to(eq_target, DOWN, buff=0.5)

        VGroup(eq_target, obj_target).set_y(0).to_edge(LEFT, buff=0.8)

        tanim(self,
            Transform(equations, eq_target),
            Transform(objective_0, obj_target),
        )

        return VGroup(eq1, eq2, eq3, eq4, objective_0)

    def draw_diagram(self, equations):
        graph = InequalityGraph(
            Example2Transport.LINES,
            ticks=5,
        )
        graph.to_edge(RIGHT, buff=0.8)

        tanim(self, graph.create_coordinate_system())
        for index in range(len(Example2Transport.LINES)):
            tanim(
                self,
                graph.create_next_line(
                    Example2Transport.EQUATION_COLORS[index],
                    temp_shadow=True,
                ),
            )

        tanim(
            self,
            graph.highlight_feasible_region(
                Example2Transport.CORNERS
            ),
        )

        objective_a, objective_b = Example2Transport.OBJECTIVE_COEFFICIENTS
        tanim(
            self,
            graph.create_objective(
                objective_a,
                objective_b,
                Example2Transport.OBJECTIVE_START
                - Example2Transport.OBJECTIVE_CONSTANT,
                color=ACCENT,
            ),
        )
        tanim(
            self,
            graph.animate_objective(
                c=Example2Transport.OBJECTIVE_MIN
                - Example2Transport.OBJECTIVE_CONSTANT,
            ),
        )

        tanim(
            self, 
            graph.create_point(
                Example2Transport.OPTIMUM, 
                scale_factor=1.2, 
                color=WHITE
            )
        )

        tanim(self, *[FadeOut(equation) for equation in equations])
        tanim(self, graph.animate.to_edge(LEFT, buff=0.8))

        table = MathTable(
            [[r"\text{Ecke}", r"\text{Kosten}"],
             ["(100, 50)", r"910 \text{ CHF}"],
             ["(100, 300)", r"1635 \text{ CHF}"],
             ["(0, 300)", r"1625 \text{ CHF}"],
             ["(0, 150)", r"1190 \text{ CHF}"],],
        )
        table.to_edge(RIGHT, buff=1)

        tanim(self, table.create_next_row(), table.create_next_row())

        tanim(self,
            graph.create_point(
                (100, 300),
                scale_factor=1.5,
            ),
            table.create_next_row(),
        )

        tanim(self,
            graph.create_point(
                (0, 300),
                scale_factor=1.5,
            ),
            table.create_next_row(),
        )

        tanim(self,
            graph.create_point(
                (0, 150),
                scale_factor=1.5,
            ),
            table.create_next_row(),
        )

        tanim(self, table.get_row(1).animate.set_stroke(width=2))

        tanim(self, FadeOut(graph))

        return table

    def show_solution(self, table):
        network = BipartiteGraph(
            Example2Transport.LEFT_NODES,
            Example2Transport.RIGHT_NODES,
        )
        network.scale(1.2)
        network.to_edge(LEFT, buff=2)

        tanim(self, network.create_left_layer(), network.create_right_layer())

        tanim(self, 
            LaggedStart(
                network.create_edge(0, 0, label="100"),
                network.create_edge(0, 1, label="50"),
                network.create_edge(0, 2, label="250"),
                network.create_edge(1, 1, label="250"),
                lag_ratio=0.5,
            )
        )

        tanim(self, FadeOut(table), FadeOut(network))
