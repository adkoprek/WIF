
from manim import *

from animations.components.fade_out_remove import FadeOutRemove


class InequalityGraph(VGroup):
    """Graph for visualizing linear inequalities and their feasible region."""

    lines: list[VMobject]
    objective_line: VMobject | None
    shades: list[Polygon]
    feasible_region: Polygon | None
    point: list[Dot]
    segments: list[Line]
    arrows: list[Arrow]

    def __init__(
        self, inequalities, radius=0.1, ticks=4, x_range=None, y_range=None,
        **kwargs
    ):
        super().__init__(**kwargs)
        self._inequalities = list(inequalities)
        self._radius = radius
        self._next_index = 0
        self._objective_parameters = None
        self.objective_line = None
        self.lines = []
        self.shades = []
        self.point = []
        self.segments = []
        self.arrows = []
        self.feasible_region = None

        points = [p for item in self._inequalities for p in item[:2]]
        self._x_range = (
            list(x_range)
            if x_range is not None
            else self._range([p[0] for p in points], ticks)
        )
        self._y_range = (
            list(y_range)
            if y_range is not None
            else self._range([p[1] for p in points], ticks)
        )

        self._axes = Axes(
            x_range=self._x_range,
            y_range=self._y_range,
            x_length=6.5,
            y_length=5.8,
            tips=False,
            axis_config={"include_numbers": True, "font_size": 24},
        )

        self._x_label = MathTex("x")
        self._x_label.next_to(self._axes.x_axis.get_right(), RIGHT, buff=0.25)
        self._x_label.shift(self._x_label.height / 2 * UP)

        self._y_label = MathTex("y")
        self._y_label.next_to(self._axes.y_axis.get_top(), UP, buff=0.25)
        self._y_label.shift(self._y_label.width * RIGHT)

        self._labels = VGroup(self._x_label, self._y_label)
        self.add(self._axes, self._labels)

    def create_coordinate_system(self):
        """Return the animation for drawing the axes and their labels."""
        return AnimationGroup(
            Create(self._axes),
            Create(self._labels),
        )

    def create_next_line(self, color=WHITE):
        """Return the animation for drawing the next inequality."""
        if self._next_index >= len(self._inequalities):
            return AnimationGroup()

        p1, p2, op, *rest = self._inequalities[self._next_index]
        self._next_index += 1

        color = rest[0] if rest else color

        side = 0 if op.startswith("<") else 1

        if p1[0] == p2[0]:
            edge = self._x_range[side]
            corners = [p1, p2, (edge, p2[1]), (edge, p1[1])]
        else:
            edge = self._y_range[side]
            corners = [p1, p2, (p2[0], edge), (p1[0], edge)]

        c1 = self._axes.c2p(*p1)
        c2 = self._axes.c2p(*p2)

        d1 = Dot(c1, color=color, radius=self._radius).set_z_index(2)
        d2 = Dot(c2, color=color, radius=self._radius).set_z_index(2)

        kind = Line if "=" in op else DashedLine
        line = kind(c1, c2, color=color, stroke_width=5).set_z_index(1)
        self.lines.append(line)

        shade = Polygon(
            *[self._axes.c2p(*p) for p in corners],
            stroke_width=0,
            fill_color=color,
            fill_opacity=0.2,
        )
        self.shades.append(shade)

        segment = VGroup(shade, line)
        self.add(segment)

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
        line = self.lines[i]
        return Indicate(
                line,
                color=line.color,
                scale_factor=1.2,
                run_time=1,
            )

    def create_feasible_region(
        self, vertices, color=WHITE, opacity=0.4
    ):
        """Return an animation highlighting the feasible polygon."""
        self.feasible_region = Polygon(
            *[self._axes.c2p(*p) for p in vertices],
            stroke_color=color,
            stroke_width=4,
            fill_color=color,
            fill_opacity=opacity,
        ).set_z_index(4)

        self.add(self.feasible_region)
        return FadeIn(self.feasible_region, run_time=1)

    def create_objective(self, a, b, c=0, color=RED):
        """Return an animation drawing the objective function."""
        self.objective_line = self._level_line(a, b, c, color).set_z_index(3)
        self.add(self.objective_line)

        self._objective_parameters = [a, b, c, color]

        return Create(self.objective_line)

    def animate_objective(self, a=None, b=None, c=None, run_time=3):
        """Animate only the objective values supplied as non-None targets."""
        if self._objective_parameters is None:
            raise ValueError("Call create_objective first")

        start_a, start_b, start_c, color = self._objective_parameters
        target_a = start_a if a is None else a
        target_b = start_b if b is None else b
        target_c = start_c if c is None else c

        if a is None and b is None and c is None:
            return AnimationGroup()

        def move(_, alpha):
            now_a = interpolate(start_a, target_a, alpha)
            now_b = interpolate(start_b, target_b, alpha)
            now_c = interpolate(start_c, target_c, alpha)
            self.objective_line.become(
                self._level_line(now_a, now_b, now_c, color).set_z_index(3)
            )

        self._objective_parameters[:3] = [target_a, target_b, target_c]

        return UpdateFromAlphaFunc(
            self.objective_line,
            move,
            run_time=run_time,
            rate_func=linear,
        )

    def create_point(self, point, color=WHITE, radius=0.15, scale_factor=1):
        """Return an animation highlighting a point with a brief pulse."""
        dot = Dot(
            self._axes.c2p(*point),
            color=color,
            radius=radius,
        ).set_z_index(5)
        self.point.append(dot)

        if scale_factor != 1:
            base_dot = dot.copy()

            def pulse(mobject, alpha):
                progress = 2 * alpha if alpha <= 0.5 else 2 * (1 - alpha)
                factor = 1 + (scale_factor - 1) * progress
                mobject.become(base_dot.copy().scale(factor))

            return Succession(
                Create(dot),
                UpdateFromAlphaFunc(dot, pulse, run_time=2),
            )

        return Create(dot)

    def create_segment(self, start, end, color=WHITE, stroke_width=6):
        """Return an animation drawing a segment between two graph points."""
        segment = Line(
            self._axes.c2p(*start),
            self._axes.c2p(*end),
            color=color,
            stroke_width=stroke_width,
        ).set_z_index(6)
        self.segments.append(segment)
        self.add(segment)
        return Create(segment)

    def create_arrow(
        self, start, direction, scale=1, color=YELLOW, stroke_width=6
    ):
        """Return an animation drawing a direction arrow in graph coordinates."""
        end = (
            start[0] + direction[0] * scale,
            start[1] + direction[1] * scale,
        )
        arrow = Arrow(
            self._axes.c2p(*start),
            self._axes.c2p(*end),
            color=color,
            stroke_width=stroke_width,
        ).set_z_index(7)
        self.arrows.append(arrow)
        self.add(arrow)
        return Create(arrow)

    def highlight_segment(self, i):
        """Return an animation highlighting a previously created segment."""
        segment = self.segments[i]
        return Indicate(
            segment,
            color=segment.color,
            scale_factor=1.2,
            run_time=1,
        )

    @staticmethod
    def _range(points, ticks):
        maxp = max(points)
        return [0, maxp, round(maxp / (ticks - 1))]

    def _level_line(self, a, b, c, color):
        """The part of a*x + b*y = c lying inside the axes."""
        x0, x1 = self._x_range[:2]
        y0, y1 = self._y_range[:2]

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
            self._axes.c2p(*inside[0]),
            self._axes.c2p(*inside[-1]),
            color=color,
            stroke_width=6,
        ).set_z_index(3)
