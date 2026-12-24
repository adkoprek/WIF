from manim import *


class Graph(VGroup):
    """Base graph with coordinate-aware drawing helpers."""

    point: list[Dot]
    shapes: list[Polygon]
    segments: list[Line]
    arrows: list[Arrow]

    def __init__(
        self, x_range=(0, 10, 1), y_range=(0, 10, 1), **kwargs
    ):
        super().__init__(**kwargs)
        self._x_range = list(x_range)
        self._y_range = list(y_range)
        self.point = []
        self.shapes = []
        self.segments = []
        self.arrows = []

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

    def create_point(self, point, color=WHITE, radius=0.15, scale_factor=1):
        """Return an animation highlighting a point with a brief pulse."""
        dot = Dot(
            self._axes.c2p(*point),
            color=color,
            radius=radius,
        ).set_z_index(5)
        self.point.append(dot)
        self.add(dot)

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

    def animate_point(self, index, point):
        """Return an animation moving a previously created point."""
        dot = self.point[index]
        return dot.animate.move_to(self._axes.c2p(*point))

    def highlight_shape(self, vertices, color=WHITE, opacity=0.4):
        """Return an animation highlighting a polygon in graph coordinates."""
        shape = Polygon(
            *[self._axes.c2p(*point) for point in vertices],
            stroke_color=color,
            stroke_width=4,
            fill_color=color,
            fill_opacity=opacity,
        ).set_z_index(4)
        self.shapes.append(shape)
        self.add(shape)
        return FadeIn(shape, run_time=1)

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
