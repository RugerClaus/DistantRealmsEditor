class EditorLayout:

    def load_canvas(self):
        self.canvas_x = 0.0
        self.canvas_y = 0.03
        self.canvas_w = 0.75
        self.canvas_h = 9 / 16
        self.canvas_view_x = 0
        self.canvas_view_y = 0
        self.canvas_view_width = self.editor_world.view_width
        self.canvas_view_height = self.editor_world.view_height

    def load_canvas_full(self):
        self.canvas_x = 0.0
        self.canvas_y = 0.03
        self.canvas_w = 0.9
        self.canvas_h = 0.6
        self.canvas_view_x = 0
        self.canvas_view_y = 0
        self.canvas_view_width = self.editor_world.view_width
        self.canvas_view_height = self.editor_world.view_height

    def load_cell_palette(self):
        self.palette_x = 0.75
        self.palette_y = 0.03
        self.palette_w = 0.25
        self.palette_h = 0.5
    
    def load_cell_palette_full(self):
        self.palette_x = 0.98
        self.palette_y = 0.03
        self.palette_w = 0.02
        self.palette_h = 0.5

    def load_options(self):
        self.options_x = 0.75
        self.options_y = 0.5
        self.options_w = 0.25
        self.options_h = 0.5

    def load_coordinate_display(self):
        self.coordinate_display_x = self.canvas_x
        self.coordinate_display_centerx = self.canvas_w / 2
        self.coordinate_display_y = self.canvas_y
        self.coordinate_display_centery = self.canvas_h / 2
        self.coordinate_display_w = self.canvas_w / 2
        self.coordinate_display_h = 0.02

    def scale(self):
        ww = self.distant_realms.system.window.get_width()
        wh = self.distant_realms.system.window.get_height()

        x = int(ww * self.canvas_x)
        y = int(wh * self.canvas_y)
        width = int(ww * self.canvas_w)
        height = int(width * self.canvas_h)
        self.canvas = self.distant_realms.system.window.make_surface(width, height)
        self.canvas_rect = self.canvas.get_rect(topleft=(x, y))

        x = int(ww * self.palette_x)
        y = int(wh * self.palette_y)
        width = int(ww * self.palette_w)
        height = int(wh * self.palette_h)
        self.cell_palette = self.distant_realms.system.window.make_surface(width, height,True)
        self.cell_palette_rect = self.cell_palette.get_rect(topleft=(x, y))

        x = int(ww * self.options_x)
        y = int(wh * self.options_y)
        width = int(ww * self.options_w)
        height = int(wh * self.options_h)
        self.options = self.distant_realms.system.window.make_surface(width, height)
        self.options_rect = self.options.get_rect(topleft=(x, y))

        coordinate_gap = 6
        coordinate_height = int(wh * self.coordinate_display_h)

        x = self.canvas_rect.left
        y = self.canvas_rect.bottom + coordinate_gap
        width = self.canvas_rect.width
        height = coordinate_height

        self.coordinate_display = self.distant_realms.system.window.make_surface(width, height)
        self.coordinate_display_rect = self.coordinate_display.get_rect(
            topleft=(x, y)
        )

        self.map_creator.scale()
        self.map_selector.scale()

        if self.cell_picker:
            self.cell_picker.scale()

        if self.map_properties:
            self.map_properties.scale()