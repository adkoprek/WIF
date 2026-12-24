from manim import *
 
class _OutlineIcon(VGroup):
    def __init__(self, color=BLUE, stroke_width=8, height=1.6, **kwargs):
        super().__init__(**kwargs)
        self.add(*self._build())
        self.set_fill(opacity=0)
        self.set_stroke(color, width=stroke_width, opacity=1)
        self.scale_to_fit_height(height)
 
    def _build(self):
        """Return the list of shapes. Each subclass defines this."""
        raise NotImplementedError
 
    @staticmethod
    def _path(*points, closed=False):
        pts = [np.array([x, y, 0]) for x, y in points]
        if closed:
            pts.append(pts[0])
        return VMobject().set_points_as_corners(pts)
 
    @staticmethod
    def _circle(r, x, y):
        return Circle(radius=r).move_to([x, y, 0])
 
    @staticmethod
    def _arc(r, x, y, start=0, angle=PI):
        return Arc(
            radius=r,
            start_angle=start,
            angle=angle,
            arc_center=[x, y, 0],
        )
 
 
class FactoryIcon(_OutlineIcon):
    def _build(self):
        return [
            self._path(
                (-1, -0.7),
                (-1, 0.8),
                (-0.65, 0.8),
                (-0.65, 0.1),
                (0.15, 0.55),
                (0.15, 0.1),
                (1, 0.55),
                (1, -0.7),
                closed=True,
            )
        ]
 
 
class TruckIcon(_OutlineIcon):
    def _build(self):
        cargo = self._path(
            (-0.83, -0.48),
            (-1.05, -0.48),
            (-1.05, 0.6),
            (0.3, 0.6),
            (0.3, -0.48),
            (-0.37, -0.48),
        )
        cab = self._path(
            (0.3, 0.35),
            (0.75, 0.35),
            (1.1, -0.05),
            (1.1, -0.48),
            (0.93, -0.48),
        )
        link = self._path((0.3, -0.48), (0.47, -0.48))
        return [cargo, cab, link,
                self._circle(0.23, -0.6, -0.48),
                self._circle(0.23, 0.7, -0.48)]
 
 
class FoodIcon(_OutlineIcon):
    """Fork and knife."""
 
    def _build(self):
        tines = [self._path((x, 0.9), (x, 0.3))
                 for x in (-0.75, -0.45, -0.15)]
        base = self._arc(0.3, -0.45, 0.3, start=PI)
        handle = self._path((-0.45, 0), (-0.45, -0.9))
        knife = VMobject()
        knife.start_new_path(np.array([0.55, -0.1, 0]))
        knife.add_line_to(np.array([0.3, -0.1, 0]))
        knife.add_cubic_bezier_curve_to(
            np.array([0.3, 0.4, 0]),
            np.array([0.4, 0.8, 0]),
            np.array([0.55, 0.9, 0]),
        )
        knife.add_line_to(np.array([0.55, -0.9, 0]))
        return [*tines, base, handle, knife]
 
 
class EmployeesIcon(_OutlineIcon):
    def _build(self):
        shapes = []
        # (x, head height, head radius, shoulder radius)
        for x, y, r, body in (
            (0, 0.45, 0.3, 0.55),
            (-0.9, 0.3, 0.2, 0.3),
            (0.9, 0.3, 0.2, 0.3),
        ):
            shapes += [self._circle(r, x, y), self._arc(body, x, -0.6)]
        return shapes


class CharProduct(VGroup):
    """A rounded product tile containing one character."""

    box: RoundedRectangle
    label: Text

    def __init__(
        self,
        label,
        color=BLUE,
        stroke_width=8,
        width=1.6,
        height=1.6,
        corner_radius=0.3,
        font_size=64,
        text_color=None,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.box = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=corner_radius,
            stroke_color=color,
            stroke_width=stroke_width,
            fill_opacity=0,
        )
        self.label = Text(
            label, font_size=font_size, color=text_color or color
        )
        self.add(self.box, self.label)
