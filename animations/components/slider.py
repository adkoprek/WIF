from manim import *


class Slider(VGroup):
    """A labeled slider whose knob and progress track follow a numeric value."""

    track: Line
    progress: Line
    knob: Circle
    label: Text

    def __init__(
        self,
        label="Value",
        min_value=0,
        max_value=100,
        value=0,
        length=4,
        color=BLUE,
        stroke_width=8,
        knob_radius=0.18,
        font_size=32,
        knob_fill="#111827",
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.min_value, self.max_value = min_value, max_value
        self._tracker = ValueTracker(value)

        self.track = Line(
            ORIGIN, RIGHT * length, color=GREY_D, stroke_width=stroke_width
        )
        self.progress = Line(
            ORIGIN, RIGHT * length, color=color, stroke_width=stroke_width
        )
        self.knob = Circle(
            radius=knob_radius,
            color=color,
            stroke_width=stroke_width,
            fill_color=knob_fill,
            fill_opacity=1,
        )
        self.label = Text(label, font_size=font_size)
        self.label.next_to(self.track, LEFT, buff=0.5)

        self.add(self.label, self.track, self.progress, self.knob)

        self.progress.add_updater(self._update_progress)
        self.knob.add_updater(self._update_knob)
        self.update()

    def get_value(self):
        """Return the tracker's value clamped to the slider's range."""
        return float(
            np.clip(self._tracker.get_value(), self.min_value, self.max_value)
        )

    def set_value(self, value):
        """Set the value immediately and refresh the slider."""
        self._tracker.set_value(value)
        self.update()
        return self

    def animate_to(self, value):
        """Return a Manim animation that moves the slider to a value."""
        return self._tracker.animate.set_value(value)

    def animate_keyframes(self, keyframes):
        """Animate through (normalized_time, value) keyframes with easing.

        Equal consecutive values hold the slider still for that part of the
        timeline. All three sliders can use this method in the same Scene.play.
        """
        def update_value(tracker, alpha):
            for (start_time, start_value), (end_time, end_value) in zip(
                keyframes, keyframes[1:]
            ):
                if alpha <= end_time:
                    if start_value == end_value:
                        # Equal values encode a pause between keyframe times.
                        value = start_value
                    else:
                        segment_alpha = np.clip(
                            (alpha - start_time) / (end_time - start_time),
                            0,
                            1,
                        )
                        eased_alpha = smooth(segment_alpha)
                        value = start_value + (
                            end_value - start_value
                        ) * eased_alpha
                    tracker.set_value(value)
                    return

            tracker.set_value(keyframes[-1][1])

        return UpdateFromAlphaFunc(
            self._tracker,
            update_value,
            rate_func=linear,
        )

    def _point(self):
        alpha = (self.get_value() - self.min_value) / (
            self.max_value - self.min_value
        )
        return self.track.point_from_proportion(alpha)

    def _update_progress(self, line):
        start, end = self.track.get_start(), self._point()

        if np.linalg.norm(end - start) < 1e-3:
            end = start + RIGHT * 1e-3
        line.put_start_and_end_on(start, end)

    def _update_knob(self, knob):
        knob.move_to(self._point())
