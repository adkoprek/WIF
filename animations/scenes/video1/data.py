from animations.config import C1, C2, C3, C4


class BasicsGraph:
    EQUATION_COLORS = [C1, C2]

    LINES = [
        ((0, 4), (8, 0), "<="),
        ((0, 6), (4, 0), "<="),
    ]

    CORNERS = [(0, 0), (4, 0), (2, 3), (0, 4)]
    START_POINT = (1, 1)
    OPTIMUM = (2, 3)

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

class InfeasibleGraph:
    LINES = [
        ((0, 2), (2, 0), "<="),
        ((0, 5), (5, 0), ">="),
    ]

class UnboundedGraph:
    LINES = [((0, 0), (5, 5), "<=")]
    OBJECTIVE_DIRECTION = (3, 1)

class Example2Transport:
    LEFT_NODES = ["L_1", "L_2"]
    RIGHT_NODES = ["S_1", "S_2", "S_3"]
    PRICES_L1 = [1.50, 3.20, 1.20]
    PRICES_L2 = [2.30, 1.20, 2.10]
    EQUATION_COLORS = [C1, C2, C3, C4]

    LINES = [
        ((100, 0), (100, 400), "<="),
        ((0, 300), (100, 300), "<="),
        ((0, 400), (100, 300), "<="),
        ((0, 150), (100, 50), ">="),
    ]

    CORNERS = [(0, 150), (100, 50), (100, 300), (0, 300), (0, 150)]

    OBJECTIVE_COEFFICIENTS = (0.1, 2.9)
    OBJECTIVE_CONSTANT = 755
    OBJECTIVE_START = 1500
    OBJECTIVE_MIN = 910
    OPTIMUM = (100, 50)
