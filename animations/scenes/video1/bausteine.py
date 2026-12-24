from manim import *

from animations.config import *
from animations.components.title import Title
from animations.utils.animations import tanim


class Card(VGroup):
    """A titled, outlined card containing a Manim object."""

    box: RoundedRectangle
    title: Text
    content: Mobject

    def __init__(
        self,
        title,
        content,
        width=3.25,
        height=2.4,
        color=ACCENT,
        stroke_width=2,
        corner_radius=0.1,
        title_font_size=22,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.box = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=corner_radius,
            color=color,
            stroke_width=stroke_width,
        )
        self.title = Text(title, font_size=title_font_size)
        self.content = content

        title_width = width - 0.3
        if self.title.width > title_width:
            self.title.scale_to_fit_width(title_width)

        self.title.move_to(self.box).shift(UP * 0.5)
        self.content.move_to(self.box).shift(DOWN * 0.4)
        self.add(self.box, self.title, self.content)


class Bausteine(Scene):
    def construct(self):
        title = Title("Lineare Optimierung")
        title2 = Title("Linearität")
        cards = self.create_cards(title)

        term_x = self.construct_validated_term("x_1^2", correct=False)
        term_xx = self.construct_validated_term("x_1 x_2", correct=False)
        term_c = self.construct_validated_term("3x_1+4x_2", correct=True)
        group = VGroup(term_x, term_xx).arrange(RIGHT, buff=1).next_to(title2, DOWN, buff=2)
        term_c.next_to(group, DOWN, buff=1)


        self.add(title)
        tanim(self, LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=1.5))
        self.wait(1)
        tanim(self, FadeOut(cards), Transform(title, title2))
        self.wait(1)
        tanim(self, Create(term_x), Create(term_xx))
        self.wait(1)
        tanim(self, Create(term_c))
        self.wait(1)

        return


        self.general_form()
        self.feasible()

    def create_cards(self, anchor):
        cards = VGroup(
            Card("Variablen", MathTex("x_1, \\dots, x_n")),
            Card("Zielfunktion", MathTex("\\text{max} \\; / \\text{min}")),
            Card("Nebenbedingungen", MathTex("\\leq \\; \\geq \\; =")),
            Card("Nichtnegativität", MathTex("x \\geq 0")),
        )
        cards.arrange_in_grid(rows=2, cols=2, buff=(0.45, 0.45))
        cards.next_to(anchor, DOWN, buff=0.8)
        return cards

    def construct_validated_term(self, term, correct=True):
        return MathTex(term, font_size=48, color = GREEN if correct else RED)

 
    def general_form(self):
        rows = [
            ("Zielfunktion", "max  c₁x₁ + … + cₙxₙ"),
            ("Nebenbedingungen", "a₁₁x₁ + … + a₁ₙxₙ ≤ b₁"),
            ("", "⋮"),
            ("", "aₘ₁x₁ + … + aₘₙxₙ ≤ bₘ"),
            ("Nichtnegativität", "x₁, …, xₙ ≥ 0"),
        ]
        tanim(self, Write(Title("Die allgemeine Form")))
        for i, (name, formula) in enumerate(rows):
            y = 1.5 - i * 0.9
            label = Text(name or " ", font_size=26, color=ACCENT    )
            label.move_to([-2.6, y, 0], aligned_edge=RIGHT)
            term = Text(formula, font_size=32)
            term.move_to([-1.8, y, 0], aligned_edge=LEFT)
            if name:
                tanim(self, FadeIn(label), Write(term), run_time=1.5)
                self.wait(1.5)
            else:
                tanim(self, Write(term), run_time=0.8)
        self.wait(2)
        self.clear_all()
 
    def feasible(self):
        corners = [[-3, -2.5, 0], [2, -2.5, 0], [3, -0.5, 0],
                   [0.5, 1.5, 0], [-3, 0.5, 0]]
        region = Polygon(*corners, color=ACCENT, stroke_width=2)
        region_label = Text("zulässiger Bereich", font_size=28, color=ACCENT)
        region_label.move_to([-0.5, -1.7, 0])
        point = Circle(radius=0.15, color=WHITE, stroke_width=2)
        point.move_to([-1, -0.2, 0])
        point_label = Text("zulässig", font_size=28, color=ACCENT)
        point_label.next_to(point, RIGHT)
 
        tanim(self, Write(Title("Zulässig und optimal")))
        tanim(self, FadeIn(point, scale=2), FadeIn(point_label))
        self.wait(3)
        tanim(self, Create(region), run_time=2)
        tanim(self, FadeIn(region_label))
        self.wait(3)
        tanim(self, FadeOut(point_label))
        tanim(self, point.animate.move_to(corners[3]), run_time=2)
        best = Text("optimale Lösung", font_size=28, color=YELLOW)
        best.next_to(point, RIGHT, buff=0.4)
        tanim(self, point.animate.set_color(YELLOW), FadeIn(best))
        tanim(self, Indicate(point, scale_factor=2, color=YELLOW))
        self.wait(3)
 