from manim import *
import builtins

from animations.config import ACCENT


class MathTable(VGroup):
    """Table whose entries are all MathTex.

    entries -- 2D list (rows of cells); wrap words in \\text{...}
    Rows and columns are counted from 0.
    """

    cells: list[list[Mobject]]
    rows: list[VGroup]

    def __init__(self, entries, font_size=32, h_pad=0.6, row_height=0.65,
                 line_color=ACCENT, stroke_width=2, column_widths=None, **kwargs):
        super().__init__(**kwargs)
        if len({len(row) for row in entries}) != 1:
            raise ValueError("All rows need the same number of entries")

        self.font_size = font_size
        self.cells = [[self._cell(e, font_size) for e in row]
                      for row in entries]
        n_rows, n_cols = len(self.cells), len(self.cells[0])

        if column_widths is None:
            widths = [max(row[c].width for row in self.cells) + h_pad
                      for c in range(n_cols)]
        else:
            if len(column_widths) != n_cols:
                raise ValueError("column_widths must match the number of columns")
            if any(width <= 0 for width in column_widths):
                raise ValueError("Column widths must be positive")
            widths = list(column_widths)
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
        self._created_rows = set()
        self._created_cells = set()

    @staticmethod
    def _cell(entry, font_size):
        if str(entry) == "":
            return VectorizedPoint()  # empty cell
        return MathTex(str(entry), font_size=font_size)

    def get_cell(self, row, col):
        return self.cells[row][col]

    def get_row(self, row):
        return self.rows[row][1]

    def get_column(self, col):
        return VGroup(*[row[col] for row in self.cells])

    def create_cell(self, row, column):
        """Animation that writes one cell."""
        cell = self.cells[row][column]
        cell_key = (row, column)
        if isinstance(cell, VectorizedPoint) or cell_key in self._created_cells:
            return Wait(0)
        self._created_cells.add(cell_key)
        return Write(cell)

    def transform_cell(self, row, column, target):
        cell = self.cells[row][column]
        target_cell = (
            self._cell(target, self.font_size)
            if isinstance(target, str)
            else target.copy()
        )
        target_cell.move_to(cell.get_center())
        self._created_cells.add((row, column))
        return Transform(cell, target_cell)

    def create_row(self, row, range=None):
        """Draw a row and write all cells, or selected columns when given."""
        lines, cells = self.rows[row]
        columns = (
            builtins.range(len(cells))
            if range is None
            else dict.fromkeys(range)
        )
        animations = []
        if row not in self._created_rows:
            self._created_rows.add(row)
            animations.append(Create(lines))
        animations.extend(self.create_cell(row, column) for column in columns)
        return AnimationGroup(*animations) if animations else Wait(0)

    def create_next_row(self, range=None):
        if self._next_row >= len(self.rows):
            raise IndexError("All rows are already shown")
        self._next_row += 1
        return self.create_row(self._next_row - 1, range=range)