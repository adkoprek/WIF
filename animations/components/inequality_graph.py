
from manim import *

from animations.components.graph import Graph
from animations.components.fade_out_remove import FadeOutRemove


class InequalityGraph(Graph):
    """Graph for visualizing linear inequalities and their feasible region."""

    lines: list[VMobject]
    objective_line: VMobject | None
    shades: list[Polygon]
    feasible_region: Polygon | None

    def __init__(
        self, inequalities, radius=0.1, ticks=4, x_range=None, y_range=None,
        **kwargs
    ):
        self._inequalities = list(inequalities)
        self._radius = radius
        self._next_index = 0
        self._objective_parameters = None

        points = [p for item in self._inequalities for p in item[:2]]
        graph_x_range = (
            list(x_range)
            if x_range is not None
            else self._range([p[0] for p in points], ticks)
        )
        graph_y_range = (
            list(y_range)
            if y_range is not None
            else self._range([p[1] for p in points], ticks)
        )
        super().__init__(
            x_range=graph_x_range,
            y_range=graph_y_range,
            **kwargs,
        )
        self.objective_line = None
        self.lines = []
        self.shades = []
        self.feasible_region = None

    def create_next_line(self, color=WHITE, temp_shadow=False):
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

        target = shade.get_fill_opacity()
        shade.set_fill(opacity=0)  # must happen before play() adds it to the scene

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
                UpdateFromAlphaFunc(
                    shade, lambda m, a: m.set_fill(opacity=a * target)
                ),
            ),
            *(
                [
                    Wait(0.5),
                    UpdateFromAlphaFunc(
                        shade, lambda m, a: m.set_fill(opacity=(1 - a) * target)
                    ),
                ]
                if temp_shadow
                else []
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

    def highlight_feasible_region(
        self, vertices, color=WHITE, opacity=0.4
    ):
        """Return an animation highlighting the feasible polygon."""
        animation = self.highlight_shape(vertices, color, opacity)
        self.feasible_region = self.shapes[-1]
        return animation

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
