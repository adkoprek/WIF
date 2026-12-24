from manim import *

from animations.components.line_text import LineText
from animations.utils.animations import tanim


class Timeline(VGroup):
    """Timeline that reveals event markers and labels one at a time."""

    steps: list[VGroup]

    def __init__(
        self,
        events,
        length=9,
        color=BLUE,
        stroke_width=8,
        dot_radius=0.16,
        font_size=28,
        **kwargs,
    ):
        super().__init__(**kwargs)
        n = len(events)
        spacing = length / max(n - 1, 1)
        self.steps = []
        self._current = 0

        for i, (date, title) in enumerate(events):
            x = -length / 2 + i * spacing if n > 1 else 0
            side = UP if i % 2 == 0 else DOWN

            dot = Circle(
                radius=dot_radius, color=color, stroke_width=stroke_width
            ).shift(RIGHT * x)
            stem = Line(
                dot.get_edge_center(side),
                dot.get_edge_center(side) + side * 0.6,
                color=color,
                stroke_width=stroke_width / 2,
            )
            text = VGroup(
                Text(date, font_size=font_size, color=color),
                LineText(title, font_size=font_size),
            ).arrange(DOWN, buff=0.15)
            if text.width > spacing * 1.6:
                text.scale_to_fit_width(spacing * 1.6)
            text.next_to(stem, side, buff=0.15)

            line = VGroup()
            if i > 0:
                line.add(
                    Line(
                        self.steps[-1][1].get_right(),
                        dot.get_left(),
                        color=color,
                        stroke_width=stroke_width,
                    )
                )

            step = VGroup(line, dot, stem, text)
            self.steps.append(step)
            self.add(step)

    def show_next(self):
        if self._current >= len(self.steps):
            raise IndexError("All events are already shown")
        line, dot, stem, text = self.steps[self._current]
        self._current += 1
        anims = [Create(line[0])] if len(line) else []
        anims.extend([Create(dot), Create(stem), FadeIn(text)])
        return LaggedStart(*anims, lag_ratio=0.5)

    def play_all(self, scene, run_time=1.2, pause=0.5):
        while self._current < len(self.steps):
            tanim(scene, self.show_next(), wait_time=pause, run_time=run_time)