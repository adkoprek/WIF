from manim import *


class LineText(Paragraph):
    """Paragraph helper that accepts newline-separated text."""

    def __init__(self, text, align="center", **kwargs):
        super().__init__(*text.split("\n"), **kwargs, alignment=align)
