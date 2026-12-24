from manim import *

from animations.config import ACCENT
from animations.components.bipartite_graph import BipartiteGraph
from animations.components.title import Title
from animations.utils.animations import tanim
from animations.components.math_table import MathTable
from animations.scenes.video1.data import Example2Transport


class Example2(Scene):
    def construct(self):
        title = Title("Transportproblem")

        tanim(self, Create(title))
        self.show_transport_situation()
        self.show_variable_table()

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
