from core.util.colors import *


class CoordinateRenderer:

    def render_coordinate_display(self, canvas_position=None, world_position=None, map_position=None, cell_position=None):
        self.coordinate_display.fill(light_gray)
        

        canvas_text = "---"
        world_text = "---"
        map_text = "---"
        cell_text = "---"

        if canvas_position is not None:
            canvas_x = int(canvas_position[0] / 16)
            canvas_y = int(canvas_position[1] / 9)
            canvas_text = f"({canvas_x}, {canvas_y})"

        if world_position is not None:
            world_x = int(world_position[0] * 10)
            world_y = int(world_position[1] * 10)
            world_text = f"({world_x}, {world_y})"

        if map_position is not None:
            map_x = int(map_position[0] + 1)
            map_y = int(map_position[1] + 1)
            map_text = f"({map_x}, {map_y})"

        if cell_position is not None:
            cell_x = int(cell_position[0])
            cell_y = int(cell_position[1])
            cell_text = f"({cell_x}, {cell_y})"

        text = f"Canvas: {canvas_text}    World: {world_text}    Map: {map_text}    Cell: {cell_text}"
        surface = self.system.font.get_font(self.coordinate_font).render(text, True, black)
        text_rect = surface.get_rect(center=(self.coordinate_display.get_width() // 2, self.coordinate_display.get_height() // 2))
        self.coordinate_display.blit(surface, text_rect)
        self.system.window.mark_surface_dirty(self.coordinate_display)