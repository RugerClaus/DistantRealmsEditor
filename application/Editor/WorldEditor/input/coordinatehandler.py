class CoordinateHandler:

    def get_canvas_position(self, mouse_pos):
        mouse_x, mouse_y = mouse_pos
        local_x = mouse_x - self.canvas_rect.left
        local_y = mouse_y - self.canvas_rect.top
        return local_x, local_y

    def get_world_position(self, mouse_pos):
        local_x, local_y = self.get_canvas_position(mouse_pos)
        width = self.canvas.get_width()
        height = self.canvas.get_height()
        return (
            self.editor_world.view_x + local_x / width * self.editor_world.view_width,
            self.editor_world.view_y + local_y / height * self.editor_world.view_height
        )

    def get_world_cell(self, mouse_pos):
        if self.selected_map is None:
            return None
        local_x, local_y = self.get_canvas_position(mouse_pos)
        map_x, map_y = self.world_to_canvas(self.selected_map.world_x,self.selected_map.world_y)
        map_width, map_height = self.world_size_to_canvas(self.selected_map.map_width,self.selected_map.map_height)
        relative_x = local_x - map_x
        relative_y = local_y - map_y
        if relative_x < 0 or relative_y < 0:
            return None
        if relative_x >= map_width or relative_y >= map_height:
            return None
        column = int(relative_x / map_width * self.selected_map.columns)
        row = int(relative_y / map_height * self.selected_map.rows)
        return column, row


    def world_to_canvas(self, world_x, world_y):
        x = (world_x - self.canvas_view_x) / self.canvas_view_width * self.canvas.get_width()
        y = (world_y - self.canvas_view_y) / self.canvas_view_height * self.canvas.get_height()
        return round(x), round(y)

    def world_size_to_canvas(self, width, height):
        return round(width / self.canvas_view_width * self.canvas.get_width()), round(height / self.canvas_view_height * self.canvas.get_height())

    def update_mouse_coordinates(self):

        mouse_pos = self.system.input.get_mouse_pos()

        if not self.canvas_rect.collidepoint(mouse_pos):
            self.canvas_position = None
            self.world_position = None
            self.map_position = None
            self.cell_position = None
            return

        self.canvas_position = self.get_canvas_position(mouse_pos)
        self.world_position = self.get_world_position(mouse_pos)
        self.map_position = self.get_world_cell(mouse_pos)
        self.cell_position = self.map_position