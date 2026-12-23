
from manim import *

from animations.components.fade_out_remove import FadeOutRemove


class InequalityGraph(VGroup):
    """Graph for visualizing linear inequalities and their feasible region."""

    def __init__(self, inequalities, radius=0.1, ticks=4, **kwargs):
        super().__init__(**kwargs)
        self.inequalities = list(inequalities)
        self.radius = radius
        self.next_index = 0
        self.objective = None
        self.constraint_lines = []

        points = [p for item in self.inequalities for p in item[:2]]
        self.x_range = self._range([p[0] for p in points], ticks)
        self.y_range = self._range([p[1] for p in points], ticks)

        self.axes = Axes(
            x_range=self.x_range,
            y_range=self.y_range,
            x_length=6.5,
            y_length=5.8,
            tips=False,
            axis_config={"include_numbers": True, "font_size": 24},
        )

        x_label = MathTex("x")
        x_label.next_to(self.axes.x_axis.get_right(), RIGHT, buff=0.25)
        x_label.shift(x_label.height / 2 * UP)

        y_label = MathTex("y")
        y_label.next_to(self.axes.y_axis.get_top(), UP, buff=0.25)
        y_label.shift(y_label.width * RIGHT)

        self.labels = VGroup(x_label, y_label)
        self.add(self.axes, self.labels)

    @staticmethod
    def _range(points, ticks):
        maxp = max(points)
        return [0, maxp, round(maxp / (ticks - 1))]

    def add_next_line(self, color=WHITE):
        """Return the animation for drawing the next inequality."""
        if self.next_index >= len(self.inequalities):
            return None

        p1, p2, op, *rest = self.inequalities[self.next_index]
        self.next_index += 1

        color = rest[0] if rest else color

        side = 0 if op.startswith("<") else 1

        if p1[0] == p2[0]:
            edge = self.x_range[side]
            corners = [p1, p2, (edge, p2[1]), (edge, p1[1])]
        else:
            edge = self.y_range[side]
            corners = [p1, p2, (p2[0], edge), (p1[0], edge)]

        c1 = self.axes.c2p(*p1)
        c2 = self.axes.c2p(*p2)

        d1 = Dot(c1, color=color, radius=self.radius).set_z_index(2)
        d2 = Dot(c2, color=color, radius=self.radius).set_z_index(2)

        kind = Line if "=" in op else DashedLine
        line = kind(c1, c2, color=color, stroke_width=5).set_z_index(1)

        shade = Polygon(
            *[self.axes.c2p(*p) for p in corners],
            stroke_width=0,
            fill_color=color,
            fill_opacity=0.2,
        )

        segment = VGroup(shade, line)
        self.add(segment, d1, d2)

        # Keep references to the constraint lines.
        self.constraint_lines.append(line)

        return Succession(
            AnimationGroup(
                Create(d1),
                Create(line),
                Create(d2),
                lag_ratio=0.3,
            ),
            AnimationGroup(
                FadeOutRemove(d1, self),
                FadeOutRemove(d2, self),
                FadeIn(shade),
            ),
        )

    def highlight_line(self, i):
        """Highlight constraint line in its corresponding equation color."""
        line = self.constraint_lines[i]
        return Indicate(
                line,
                color=line.color,
                scale_factor=1.2,
                run_time=1,
            )


    def highlight_feasible_region(
        self, vertices, color=WHITE, opacity=0.4
    ):
        """Return an animation highlighting the feasible polygon."""
        polygon = Polygon(
            *[self.axes.c2p(*p) for p in vertices],
            stroke_color=color,
            stroke_width=4,
            fill_color=color,
            fill_opacity=opacity,
        ).set_z_index(4)

        self.add(polygon)
        return FadeIn(polygon, run_time=1)

    def construct_point(self, point, color=WHITE, radius=0.2, scale_factor=1):
        """Return an animation highlighting a point with a brief pulse."""
        dot = Dot(
            self.axes.c2p(*point),
            color=color,
            radius=radius,
        ).set_z_index(5)

        if scale_factor != 1:
            return dot, Succession(
                Create(dot),
                dot.animate.scale(scale_factor),
                dot.animate.scale(1 / scale_factor),
            )

        return dot, Create(dot)

    def add_objective(self, a, b, c=0, color=RED):
        """Return an animation drawing the objective function."""
        line = self._level_line(a, b, c, color).set_z_index(3)
        self.add(line)

        self.objective = [a, b, c, color, line]

        return Create(line)

    def animate_c(self, c, run_time=3):
        """Return an animation moving the objective line."""
        if self.objective is None:
            raise ValueError("Call add_objective first")

        a, b, start, color, line = self.objective

        def move(_, alpha):
            now = interpolate(start, c, alpha)
            line.become(
                self._level_line(a, b, now, color).set_z_index(3)
            )

        self.objective[2] = c

        return UpdateFromAlphaFunc(
            line,
            move,
            run_time=run_time,
            rate_func=linear,
        )

    def _level_line(self, a, b, c, color):
        """The part of a*x + b*y = c lying inside the axes."""
        x0, x1 = self.x_range[:2]
        y0, y1 = self.y_range[:2]

        hits = []

        if b:
            hits += [(x, (c - a * x) / b) for x in (x0, x1)]

        if a:
            hits += [((c - b * y) / a, y) for y in (y0, y1)]

        ex = 1e-9 * (x1 - x0)
        ey = 1e-9 * (y1 - y0)

        inside = sorted(
            (x, y) for x, y in hits
            if x0 - ex <= x <= x1 + ex
            and y0 - ey <= y <= y1 + ey
        )

        if len(inside) < 2:
            return VMobject()

        return Line(
            self.axes.c2p(*inside[0]),
            self.axes.c2p(*inside[-1]),
            color=color,
            stroke_width=6,
        ).set_z_index(3)
