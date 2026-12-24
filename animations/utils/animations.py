from manim import *


def tanim(parent: Scene, *animations: Animation, wait_time: float = 1, **kwargs):
    """Adds timer after animation"""
    parent.play(*animations, **kwargs)
    parent.wait(wait_time)
