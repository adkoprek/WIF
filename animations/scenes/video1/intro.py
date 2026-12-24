from manim import *

from animations.config import *
from animations.components.title import Title
from animations.components.slider import Slider
from animations.components.timeline import Timeline
from animations.components.icons import (FactoryIcon, TruckIcon, FoodIcon, EmployeesIcon, CharProduct)
from animations.utils.animations import tanim


slider_keyframes = [
    [(0, 12), (0.46, 52), (0.62, 52), (1, 100)],
    [(0, 27), (0.3, 48), (0.45, 48), (1, 100)],
    [(0, 41), (0.58, 73), (0.76, 73), (1, 100)],
]

events = [
    ("1826", "Joseph Fourier"),
    ("1932", "Leonid Kantorowitsch"),
    ("1947", "George Dantzig"),
    ("1975", "Kantorowitsch und\nKoopmans")
]

class Intro(Scene):
    def construct(self):
        icons = self.construct_iconts()
        products = self.constuct_products(icons[0])
        sliders = self.construct_sliders(products)
        timeline = Timeline(events, color=ACCENT)
        title = Title("Lineare Optimierung")

        tanim(self, LaggedStart(*[Create(icon) for icon in icons], lag_ratio=1.5))
        self.wait(1)
        tanim(self, FadeOut(icons[1:4]))
        self.wait(1)
        tanim(self, *[Create(product) for product in products])
        self.wait(1)
        tanim(self, *[Create(slider) for slider in sliders])
        self.wait(1)
        tanim(
            self,
            sliders[0].animate_keyframes(slider_keyframes[0]),
            sliders[1].animate_keyframes(slider_keyframes[1]),
            sliders[2].animate_keyframes(slider_keyframes[2]),
            run_time=2,
        )
        self.wait(1)
        tanim(self, FadeOut(icons[0]), FadeOut(sliders), FadeOut(products))
        self.wait(1)
        for _ in range(len(events)):
            tanim(self, timeline.show_next())
            self.wait(1)
        tanim(self, Create(title))
        self.wait(1)

    def construct_iconts(self):
        icons = VGroup(
            FactoryIcon(color=C1),
            TruckIcon(color=C2),
            FoodIcon(color=C3),
            EmployeesIcon(color=C4)
        )

        icons.arrange(RIGHT, buff=1.4)
        icons.scale(0.8)

        return icons

    def constuct_products(self, anchor):
        products = VGroup(
            CharProduct("A", color=C1),
            CharProduct("B", color=C2),
        )

        products.arrange(DOWN, buff=1)
        products.scale(0.8)
        products.next_to(anchor, direction=RIGHT, buff=1.4)

        return products

    def construct_sliders(self, anchor):
        sliders = VGroup(
            Slider(label="Rohstoffe", value=12, color=C3, stroke_width=8),
            Slider(label="Maschinen", value=27, color=C3, stroke_width=8),
            Slider(label="Arbeitszeit", value=41, color=C3, stroke_width=8),
        )

        sliders.arrange(DOWN, buff=1, aligned_edge=RIGHT)
        sliders.scale(0.8)
        sliders.next_to(anchor, direction=RIGHT, buff=1.4)

        return sliders
