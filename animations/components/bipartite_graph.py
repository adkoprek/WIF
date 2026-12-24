from manim import *
 
from animations.config import ACCENT
 

class _LabelBackground(BackgroundRectangle):
    def __init__(self, mobject, **kwargs):
        super().__init__(mobject, **kwargs)
        self._color_locked = True

    def set_fill(self, color=None, opacity=None, family=True):
        if getattr(self, "_color_locked", False):
            color = None
        return super().set_fill(color=color, opacity=opacity, family=family)
 
class BipartiteGraph(VGroup):
    left_nodes: list[VGroup]
    right_nodes: list[VGroup]
 
    def __init__(
        self,
        left_nodes,
        right_nodes,
        color=ACCENT,
        layer_gap=2.5,
        node_gap=0.8,
        node_radius=0.36,
        edge_color=WHITE,
        label_font_size=22,
    ):
        super().__init__()
        self.node_radius = node_radius
        self.node_gap = node_gap
        self.edge_color = edge_color
        self.label_font_size = label_font_size
 
        self.edge_group = VGroup()
        self.edge_labels = []
        self._edges = {}
        self._edge_labels_by_indices = {}
        self.left_layer, self.left_nodes = self._create_layer(
            left_nodes, LEFT * layer_gap / 2, color
        )
        self.right_layer, self.right_nodes = self._create_layer(
            right_nodes, RIGHT * layer_gap / 2, color
        )
        self.add(self.edge_group, self.left_layer, self.right_layer)
 
    def get_edge(self, left_index, right_index):
        return self._edges[(left_index, right_index)]

    def get_edge_label(self, left_index, right_index):
        return self._edge_labels_by_indices[(left_index, right_index)]

    def _create_layer(self, names, position, color):
        nodes = []
        max_width = 1.6 * self.node_radius
        for name in names:
            circle = Circle(
                radius=self.node_radius,
                color=color,
                fill_color=color,
                fill_opacity=0.15,
            )
            label = MathTex(name, font_size=26, color=WHITE)
            if label.width > max_width:
                label.scale_to_fit_width(max_width)
            label.move_to(circle)
            nodes.append(VGroup(circle, label))
 
        layer = VGroup(*nodes).arrange(DOWN, buff=self.node_gap)
        layer.move_to(position)
        return layer, nodes
 
    def create_left_layer(self, **anim_kwargs):
        return Create(self.left_layer, **anim_kwargs)
 
    def create_right_layer(self, **anim_kwargs):
        return Create(self.right_layer, **anim_kwargs)
 
    def _place_label(self, edge_label, arrow):
        """Slide the label along its arrow to the least crowded position."""
        start, end = arrow.get_start(), arrow.get_end()
        # Points on every possible edge, so edges added later are avoided too.
        points = []
        for left in self.left_nodes:
            for right in self.right_nodes:
                a, b = left.get_center(), right.get_center()
                # Skip this edge's own line.
                own = np.linalg.norm(np.cross(end - start, a - start)) < 1e-3 and \
                    np.linalg.norm(np.cross(end - start, b - start)) < 1e-3
                if not own:
                    points += [a + t * (b - a) for t in np.linspace(0, 1, 120)]
        half = np.array([edge_label.width / 2, edge_label.height / 2])
 
        def cost(fraction):
            center = start + fraction * (end - start)
            total = 0.0
            for other in self.edge_labels:
                gap = np.abs(center - other.get_center())[:2]
                overlap = half + [other.width / 2 + 0.05, other.height / 2 + 0.05] - gap
                if np.all(overlap > 0):
                    total += 1000 + 1000 * overlap.prod()
            total += sum(np.all(np.abs(p - center)[:2] < half) for p in points)
            return total + min(abs(fraction - 0.25), abs(fraction - 0.75))
 
        best = min(np.linspace(0.15, 0.82, 68), key=cost)
        edge_label.move_to(start + best * (end - start))
        self.edge_labels.append(edge_label)
 
    def create_edge(
        self,
        left_index,
        right_index,
        label,
        color=None,
        font_size=None,
        stroke_width=3,
        **anim_kwargs,
    ):
        color = color or self.edge_color
        font_size = font_size or self.label_font_size
        start = self.left_nodes[left_index][0]
        end = self.right_nodes[right_index][0]
        direction = end.get_center() - start.get_center()
        direction /= np.linalg.norm(direction)
 
        arrow = Arrow(
            start.get_center() + direction * start.width / 2,
            end.get_center() - direction * end.width / 2,
            buff=0,
            color=color,
            stroke_width=stroke_width,
            max_tip_length_to_length_ratio=0.07,
        )
        edge_label = MathTex(label, font_size=font_size, color=color)
        # Hide the line behind the text, and keep labels above all arrows.
        edge_label.add_to_back(
            _LabelBackground(edge_label, fill_opacity=1, buff=0.04)
        )
        edge_label.set_z_index(2)
        self._place_label(edge_label, arrow)
 
        edge = VGroup(arrow, edge_label)
        self.edge_group.add(edge)
        self._edges[(left_index, right_index)] = arrow
        self._edge_labels_by_indices[(left_index, right_index)] = edge_label
        return AnimationGroup(Create(arrow), FadeIn(edge_label), **anim_kwargs)
 