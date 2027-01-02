from core.state.ApplicationLayer.Editor.EditorTool.state import EDITOR_TOOL

class SelectionHandler:

    def select_cell(self, cell_id, cell_position):

        if cell_position in self.selected_cells:

            del self.selected_cells[cell_position]

        else:

            self.selected_cells[cell_position] = {
                "id": cell_id,
                "position": cell_position
            }

    def clear_selection(self):
        self.selected_cells.clear()

    def copy_cells(self):

        self.copied_cells = {
            position: {
                "id": data["id"],
                "position": position
            }
            for position, data in self.selected_cells.items()
        }


    def delete_selected_cells(self):

        if not self.selected_cells:
            return

        if self.selected_map is None:
            return

        for cell_position in self.selected_cells:

            column, row = cell_position

            self.selected_map.set_cell(column, row, 0)

        self.clear_selection()
        self.dirty = True

    def paste_cells(self, target_position):

        if not self.copied_cells:
            return

        if self.selected_map is None:
            return

        positions = [
            data["position"]
            for data in self.copied_cells.values()
        ]

        min_column = min(pos[0] for pos in positions)
        min_row = min(pos[1] for pos in positions)

        target_column, target_row = target_position

        self.selected_cells.clear()

        changes = []

        for cell_data in self.copied_cells.values():

            original_column, original_row = cell_data["position"]

            new_column = target_column + (original_column - min_column)
            new_row = target_row + (original_row - min_row)

            if not (
                0 <= new_column < self.selected_map.columns and
                0 <= new_row < self.selected_map.rows
            ):
                continue

            cell_id = cell_data["id"]

            changes.append((
                new_column,
                new_row,
                cell_id
            ))

            self.selected_cells[(new_column, new_row)] = {
                "id": cell_id,
                "position": (new_column, new_row)
            }

        self.selected_map.set_cells(changes)

        self.dirty = True


    def cut_cells(self):

        if not self.selected_cells:
            return

        if self.selected_map is None:
            return

        self.copy_cells()

        changes = [
            (column, row, 0)
            for column, row in self.selected_cells
        ]

        self.selected_map.set_cells(changes)

        self.clear_selection()

        self.dirty = True



    def begin_drag_selection(self, position):
        self.drag_select_candidate = True
        self.drag_selecting = False

        self.drag_select_start = position
        self.drag_select_end = position


    def update_drag_selection(self, position):

        if not self.drag_select_candidate:
            return

        if position is None:
            return

        if position != self.drag_select_start:
            self.drag_selecting = True

        if self.drag_selecting:
            self.drag_select_end = position


    def finish_drag_selection(self):

        if not self.drag_select_candidate:
            return

        if self.drag_selecting:

            start_x, start_y = self.drag_select_start
            end_x, end_y = self.drag_select_end

            min_x = min(start_x, end_x)
            max_x = max(start_x, end_x)

            min_y = min(start_y, end_y)
            max_y = max(start_y, end_y)

            self.selected_cells.clear()

            for row in range(min_y, max_y + 1):
                for column in range(min_x, max_x + 1):

                    cell_id = self.get_cell_id((column, row))

                    if cell_id is not None:
                        self.selected_cells[(column, row)] = {
                            "id": cell_id,
                            "position": (column, row)
                        }

        self.drag_select_candidate = False
        self.drag_selecting = False
        self.drag_select_start = None
        self.drag_select_end = None

    def render_drag_selection(self):

        if not self.drag_selecting:
            return

        if self.drag_select_start is None or self.drag_select_end is None:
            return

        start_x, start_y = self.drag_select_start
        end_x, end_y = self.drag_select_end

        left = min(start_x, end_x)
        top = min(start_y, end_y)

        right = max(start_x, end_x) + 1
        bottom = max(start_y, end_y) + 1

        cell_width = self.canvas.get_width() / self.selected_map.columns
        cell_height = self.canvas.get_height() / self.selected_map.rows

        rect = self.system.window.Rect(
            round(left * cell_width),
            round(top * cell_height),
            round((right - left) * cell_width),
            round((bottom - top) * cell_height)
        )

        self.selection_overlay.fill((0, 0, 0, 128))

        self.system.window.draw_rect(
            self.selection_overlay,
            (70, 140, 255, 50),
            rect
        )

        self.system.window.blit(
            self.selection_overlay,
            (0, 0)
        )

        self.system.window.draw_rect(
            self.canvas,
            (70, 140, 255),
            rect,
            2
        )
