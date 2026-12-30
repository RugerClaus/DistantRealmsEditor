from core.state.ApplicationLayer.Editor.SelectionMode.state import SELECTION_MODE_STATE

class SelectionHandler:

    def enter_selection_mode(self):

        self.selection_mode_state.set_state(SELECTION_MODE_STATE.ON)

    def exit_selection_mode(self):
        self.selection_mode_state.set_state(SELECTION_MODE_STATE.OFF)

    def select_cell(self, cell_position):

        if cell_position in self.selected_cells:
            self.selected_cells.remove(cell_position)

        else:
            self.selected_cells.add(cell_position)

    def clear_selection(self):
        self.selected_cells.clear()

    def is_selection_mode(self):
        return self.selection_mode_state.is_state(SELECTION_MODE_STATE.ON)


    def update_selection_mode(self):

        ctrl_keys = (
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.right_ctrl_key()
        )

        if any(self.system.input.is_pressed(key) for key in ctrl_keys):
            self.enter_selection_mode()

        else:
            self.exit_selection_mode()
