from core.state.ApplicationLayer.Editor.WorldEditor.state import WORLD_EDITOR_STATE


class MapManager:

    def select_world_position(self, world_x, world_y):
        maps = self.editor_world.get_maps_at(world_x, world_y)

        if not maps:
            return

        maps.sort(key=lambda map: map.z_index)
        self.selected_world_position = (world_x, world_y)
        self.selected_map = maps[0]
        self.map_selector.set_maps(maps)

        self.canvas_view_x = self.selected_map.world_x
        self.canvas_view_y = self.selected_map.world_y
        self.canvas_view_width = self.selected_map.map_width
        self.canvas_view_height = self.selected_map.map_height

        self.state.set_state(WORLD_EDITOR_STATE.MAP)

        if not self.map_properties:
            self.initialize_map_properties()

        self.map_properties.show()

    def select_map_layer(self, selected_map):

        if selected_map is None:
            return

        self.selected_map = selected_map

        self.canvas_view_x = selected_map.world_x
        self.canvas_view_y = selected_map.world_y
        self.canvas_view_width = selected_map.map_width
        self.canvas_view_height = selected_map.map_height

        if self.map_properties:
            self.map_properties.load_map_properties()

    def set_cell(self, cell_position):
        if self.selected_map is None:
            return
        if self.selected_cell is None:
            return
        if cell_position is None:
            return

        column, row = cell_position
        self.selected_map.set_cell(column, row, self.selected_cell)
        self.dirty = True

    def reset_world_canvas(self):
        self.state.set_state(WORLD_EDITOR_STATE.WORLD)

        self.selected_world_position = None
        self.selected_map = None

        self.canvas_view_x = self.editor_world.view_x
        self.canvas_view_y = self.editor_world.view_y
        self.canvas_view_width = self.editor_world.view_width
        self.canvas_view_height = self.editor_world.view_height

        if self.map_properties:
            self.map_properties.hide()

    def get_cell_id(self, cell_position):

        if self.selected_map is None:
            return None

        if cell_position is None:
            return None

        column, row = cell_position

        return self.selected_map.get_cell(column, row)
