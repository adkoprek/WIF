from animations.config import C1, C2, C3, C4


class Example1Graph:
    EQUATION_COLORS = [C1, C2, C3, C4]

    LINES = [
        ((0, 200), (200, 0), "<="),
        ((0, 300), (150, 0), "<="),
        ((0, 150), (300, 50), "<="),
    ]

    CORNERS = [(0, 0), (150, 0), (100, 100), (75, 125), (0, 150)]

    OBJECTIVE_COEFFICIENTS = (15, 25)
    OBJECTIVE_START = 1500
    OBJECTIVE_MAX = 4250
    OBJECTIVE_COLOR = EQUATION_COLORS[3]
