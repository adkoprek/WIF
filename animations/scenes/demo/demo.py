from manim import *
from matplotlib import colors
from animations.utils.animations import tanim


_CORDINATE_SYSTEM = {
    "x_range": (0, 8, 1),
    "y_range": (0, 8, 1),
    "x_length": 6,
    "y_length": 6
}

_CONSTRAINTS = [
    {
        "func": lambda x: 6 - x,
        "inv_func": lambda y: 6 - y,
        "color": BLUE,
        "label": r"x+y\leq 6",
    },
    {
        "func": lambda x: 8 - 2 * x,
        "inv_func": lambda y: (8 - y) / 2,
        "color": GREEN,
        "label": r"2x+y\leq 8",
    }
]

class Demo(Scene):

    labels = VGroup()

    def construct(self):
        positivity_labels = self.positivity_labels()
        constraint_labels = self.constraint_labels()
        objective_label = self.objective_label()
        self.arrange_labels()

        axes = self.draw_cordinate_system()
        self.wait(2)

        tanim(self, Write(positivity_labels))
        self.wait(2)

        constrains = self.draw_constraints(axes, constraint_labels)
        self.wait(2)

        self.draw_polygon(axes)
        self.wait(2)

        self.remove_constraains(constrains)
        self.wait(2)

        objective_line = self.construct_objective_line(axes)
        max_objective_line = self.construct_max_objective_line(axes)
        tanim(self, Write(objective_label), Create(objective_line))
        self.wait(2)

        tanim(self, Transform(objective_line, max_objective_line), speed=4)
        self.wait(2)

        self.construct_max_label(axes)
        self.wait(2)

    def arrange_labels(self):
        self.labels.arrange(DOWN, buff=0.6)
        self.labels.scale(0.8)
        self.labels.move_to(ORIGIN).to_edge(RIGHT, buff=2)

    def positivity_labels(self):
        positivity_labels = VGroup()

        positivity_labels.add(MathTex(r"x\geq 0", color=WHITE))
        positivity_labels.add(MathTex(r"y\geq 0", color=WHITE))

        positivity_labels.arrange(DOWN, buff=0.6)
        self.labels.add(positivity_labels)

        return positivity_labels

    def constraint_labels(self):
        constraint_labels = VGroup()

        for constraint in _CONSTRAINTS:
            _, _, color, label = constraint.values()

            constraint_labels.add(MathTex(label, color=color))

        constraint_labels.arrange(DOWN, buff=0.6)
        constraint_labels.move_to(ORIGIN).to_edge(RIGHT, buff=2)
        self.labels.add(constraint_labels)

        return constraint_labels

    def objective_label(self):
        objective_label = MathTex(r"3x+2y=0", color=YELLOW)
        self.labels.add(objective_label)
        return objective_label

    def draw_cordinate_system(self):
        axes = Axes(
            **_CORDINATE_SYSTEM,
            axis_config={
                "numbers_to_include": np.arange(0, 8 + 1, 1),
                "font_size": 24
            },
            tips=False
        ).shift(LEFT * 2.5 + UP * 0.2)

        grid = NumberPlane(
            **_CORDINATE_SYSTEM,
            background_line_style={
                "stroke_color": GREY,
                "stroke_opacity": 0.25,
                "stroke_width": 2,
            },
            axis_config={"stroke_opacity": 0},
        ).shift(LEFT * 2.5 + UP * 0.2)

        tanim(self, Create(grid), Create(axes))
        return axes

    def draw_constraints(self, axes, constraint_labels):
        constraints = VGroup()

        for (label, constraint) in zip(constraint_labels, _CONSTRAINTS):
            func, inv_func, color, _ = constraint.values()

            region = Polygon(
                axes.c2p(0, 0),
                axes.c2p(inv_func(0), 0),
                axes.c2p(0, func(0)),
                color=color,
                fill_color=color,
                fill_opacity=0.15,
                stroke_opacity=0,
            )

            line = axes.plot(
                func,
                x_range=[0, inv_func(0)],
                color=color,
                stroke_width=3,
            )

            constraints.add(region, line)
            tanim(self, FadeIn(region), Create(line), Write(label))
            self.wait(2)

        return constraints

    def draw_polygon(self, axes):
        polygon = Polygon(
            axes.c2p(0, 0),
            axes.c2p(0, 6),
            axes.c2p(2, 4),
            axes.c2p(4, 0),
            color=RED,
            fill_color=RED,
            fill_opacity=0.15,
            stroke_opacity=1,
            z_index=1
        )

        tanim(self, FadeIn(polygon))
        self.wait(2)

    def remove_constraains(self, constraints):
        tanim(self, FadeOut(constraints))

    def construct_objective_line(self, axes):
        line = axes.plot(
            lambda x: - (3 / 2) * x,
            x_range=[-1, 1],
            color=YELLOW,
            stroke_width=3
        )

        return line

    def construct_max_objective_line(self, axes):
        return axes.plot(
            lambda x: -(3 / 2) * x + 7,
            x_range=[0, 14/3],
            color=YELLOW,
            stroke_width=3
        )

    def construct_max_label(self, axes):
        point = Dot(
            axes.c2p(2, 4),
            color=YELLOW,
        )
        label = MathTex(
            "(2, 4)",
            color=YELLOW
        ).scale(0.8).next_to(point, UR)
        tanim(self, Create(point), Write(label))