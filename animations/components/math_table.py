from manim import *


class MathTable(VGroup):
    """Table whose entries are all MathTex.

    entries -- 2D list (rows of cells); wrap words in \\text{...}
    Rows and columns are counted from 0.
    """

    cells: list[list[Mobject]]
    rows: list[VGroup]

    def __init__(self, entries, font_size=32, h_pad=0.6, row_height=0.65,
                 line_color=BLUE, stroke_width=2, **kwargs):
        super().__init__(**kwargs)
        if len({len(row) for row in entries}) != 1:
            raise ValueError("All rows need the same number of entries")

        self.cells = [[self._cell(e, font_size) for e in row]
                      for row in entries]
        n_rows, n_cols = len(self.cells), len(self.cells[0])

        widths = [max(row[c].width for row in self.cells) + h_pad
                  for c in range(n_cols)]
        # x positions of the column borders, centered on the origin
        xs = np.cumsum([0, *widths]) - sum(widths) / 2
        top = n_rows * row_height / 2

        self.rows = []
        for r, row in enumerate(self.cells):
            y = top - (r + 0.5) * row_height
            for c, cell in enumerate(row):
                cell.move_to([(xs[c] + xs[c + 1]) / 2, y, 0])

            lines = VGroup()
            style = dict(color=line_color, stroke_width=stroke_width)
            for x in xs[1:-1]:  # vertical separators of this row
                lines.add(Line([x, y + row_height / 2, 0],
                               [x, y - row_height / 2, 0], **style))
            if r > 0:           # horizontal line above this row
                lines.add(Line([xs[0], y + row_height / 2, 0],
                               [xs[-1], y + row_height / 2, 0], **style))

            group = VGroup(lines, VGroup(*row))
            self.rows.append(group)
            self.add(group)

        self._next_row = 0

    @staticmethod
    def _cell(entry, font_size):
        if str(entry) == "":
            return VectorizedPoint()  # empty cell
        return MathTex(str(entry), font_size=font_size)

    # ---- access to the objects ----
    def get_cell(self, row, col):
        return self.cells[row][col]

    def get_row(self, row):
        return self.rows[row][1]

    def get_column(self, col):
        return VGroup(*[row[col] for row in self.cells])

    # ---- animations ----
    def create_row(self, row):
        """Animation that draws the lines and writes one row."""
        lines, cells = self.rows[row]
        visible = [Write(c) for c in cells if not isinstance(c, VectorizedPoint)]
        return AnimationGroup(Create(lines), *visible)

    def create_next_row(self):
        if self._next_row >= len(self.rows):
            raise IndexError("All rows are already shown")
        self._next_row += 1
        return self.create_row(self._next_row - 1)