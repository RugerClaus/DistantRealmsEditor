class WorldRenderer:

    def render_world(self):
        for map in self.editor_world.maps:
            x, y = self.world_to_canvas(map.world_x, map.world_y)
            width, height = self.world_size_to_canvas(map.map_width, map.map_height)
            self.render_map(map, x, y, width, height)

        self.render_grid()

    def render_grid(self):
        if not self.draw_grid:
            return

        width = self.canvas.get_width()
        height = self.canvas.get_height()

        for column in range(int(self.editor_world.view_width) + 1):
            world_x = self.editor_world.view_x + column
            x, _ = self.world_to_canvas(world_x, self.editor_world.view_y)
            self.distant_realms.system.window.draw_line(self.canvas, (x, 0), (x, height), self.grid_color, self.grid_line_width)

        for row in range(int(self.editor_world.view_height) + 1):
            world_y = self.editor_world.view_y + row
            _, y = self.world_to_canvas(self.editor_world.view_x, world_y)
            self.distant_realms.system.window.draw_line(self.canvas, (0, y), (width, y), self.grid_color, self.grid_line_width)
