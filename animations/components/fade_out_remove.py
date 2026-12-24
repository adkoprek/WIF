from manim import *


class FadeOutRemove(FadeOut):
    def __init__(self, mobject, parent, **kwargs):
        super().__init__(mobject, **kwargs)
        self._parent = parent

    def finish(self):
        super().finish()
        self._parent.remove(self.mobject)
