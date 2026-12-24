from manim import WHITE

from animations.components.inequality_graph import InequalityGraph


def build_static_graph(
    inequalities,
    line_colors=None,
    feasible_vertices=None,
    objective=None,
    edge=None,
    buff=0.8,
    x_range=None,
    y_range=None,
    **kwargs
):
    """Build a graph with its persistent objects, without playing animations."""
    inequalities = list(inequalities)
    line_colors = list(line_colors) if line_colors is not None else []
    graph = InequalityGraph(
        inequalities,
        x_range=x_range,
        y_range=y_range,
        **kwargs
    )
    if edge is not None:
        graph.to_edge(edge, buff=buff)

    for i in range(len(inequalities)):
        color = line_colors[i] if i < len(line_colors) else WHITE
        graph.create_next_line(color)

    if feasible_vertices is not None:
        graph.highlight_feasible_region(feasible_vertices)
    if objective is not None:
        a, b, c, color = objective
        graph.create_objective(a, b, c, color=color)

    return graph
