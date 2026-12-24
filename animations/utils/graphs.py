from manim import RIGHT, WHITE

from animations.components.InequalityGraph import InequalityGraph


def build_static_graph(
    inequalities,
    line_colors,
    feasible_vertices,
    objective,
    *,
    edge=RIGHT,
    buff=0.8,
):
    """Build a graph with its persistent objects, without playing animations."""
    inequalities = list(inequalities)
    line_colors = list(line_colors)
    graph = InequalityGraph(inequalities).to_edge(edge, buff=buff)

    for i in range(len(inequalities)):
        color = line_colors[i] if i < len(line_colors) else WHITE
        graph.create_next_line(color)

    graph.create_feasible_region(feasible_vertices)
    a, b, c, color = objective
    graph.create_objective(a, b, c, color=color)

    return graph
