from core.util.colors import *
class MapRenderer:

    def render_selected_world_position(self):
        if not hasattr(self, "selected_world_position"):
            return

        world_x, world_y = self.selected_world_position
        maps = self.editor_world.get_maps_at(world_x, world_y)

        if not maps:
            return

        maps.sort(key=lambda map: map.z_index)

        for map in maps:
            width, height = self.world_size_to_canvas(map.map_width, map.map_height)
            x, y = self.world_to_canvas(map.world_x, map.world_y)
            self.render_map(map, x, y, width, height)

            if map is self.selected_map:
                self.render_map_grid(map, x, y, width, height)

    def render_hovered_cell(self):
        if self.canvas_position is None:
            return

        if self.selected_map is None:
            return

        map = self.selected_map
        map_x, map_y = self.world_to_canvas(map.world_x, map.world_y)
        map_width, map_height = self.world_size_to_canvas(map.map_width, map.map_height)
        mouse_x, mouse_y = self.canvas_position

        if mouse_x < map_x or mouse_x >= map_x + map_width or mouse_y < map_y or mouse_y >= map_y + map_height:
            return

        cell_width = map_width / map.columns
        cell_height = map_height / map.rows
        column = int((mouse_x - map_x) / cell_width)
        row = int((mouse_y - map_y) / cell_height)
        self.cell_position = (column, row)

        cell_x = round(map_x + column * cell_width)
        cell_y = round(map_y + row * cell_height)
        cell_width = round(cell_width)
        cell_height = round(cell_height)

        overlay = self.distant_realms.system.window.make_surface(cell_width, cell_height, True)
        overlay.fill((255, 255, 255, 80))
        self.canvas.blit(overlay, (cell_x, cell_y))

    def render_map_grid(self, map, x, y, width, height):
        if not self.draw_grid:
            return

        for column in range(map.columns + 1):
            cell_x = round(x + column * width / map.columns)
            self.distant_realms.system.window.draw_line(self.canvas, (cell_x, y), (cell_x, y + height), self.grid_color, self.grid_line_width)

        for row in range(map.rows + 1):
            cell_y = round(y + row * height / map.rows)
            self.distant_realms.system.window.draw_line(self.canvas, (x, cell_y), (x + width, cell_y), self.grid_color, self.grid_line_width)

    def render_map(self, map, x, y, width, height):
        map.render_layer()
        layer = map.layer_surface

        if layer.get_width() != width or layer.get_height() != height:
            layer = self.distant_realms.system.window.transform_scale(layer, width, height)

        self.canvas.blit(layer, (x, y))

    def render_cell_palette(self):
        if not self.editor_world.cell_palette:
            return

        padding = 10
        cell_size = 64
        x = padding
        y = padding

        for cell_id, cell in self.editor_world.cell_palette.items():
            color = cell.get("color")

            if color is None:
                color = black

            rect = self.distant_realms.system.window.Rect(x, y, cell_size, cell_size)
            self.distant_realms.system.window.draw_rect(self.cell_palette, color, rect)
            self.distant_realms.system.window.draw_rect(self.cell_palette, white, rect, 1)
            x += cell_size + padding

            if x + cell_size > self.cell_palette.get_width():
                x = padding
                y += cell_size + padding

    def render_selected_cells(self):

        if not self.selected_cells:
            return

        if self.selected_map is None:
            return

        map = self.selected_map

        map_x, map_y = self.world_to_canvas(map.world_x, map.world_y)

        map_width, map_height = self.world_size_to_canvas(
            map.map_width,
            map.map_height
        )

        cell_width = map_width / map.columns
        cell_height = map_height / map.rows

        inset = 2
        border_width = 2

        for column, row in self.selected_cells:

            cell_x = round(map_x + column * cell_width)
            cell_y = round(map_y + row * cell_height)

            cell_right = round(map_x + (column + 1) * cell_width)
            cell_bottom = round(map_y + (row + 1) * cell_height)

            width = cell_right - cell_x
            height = cell_bottom - cell_y

            selection_rect = self.system.window.Rect(
                cell_x + inset,
                cell_y + inset,
                width - inset * 2,
                height - inset * 2
            )

            self.system.window.draw_rect(
                self.canvas,
                white,
                selection_rect,
                border_width
            )
