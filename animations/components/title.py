from manim import *


class Title(Text):
    """Text title positioned at the top edge of the scene."""

    def __init__(self, text, font_size=36, color=WHITE, **kwargs):
        super().__init__(text, font_size=font_size, color=color, **kwargs)
        self.to_edge(UP, buff=0.5)
