

from core.util.colors import *

from core.state.SystemLayer.UI.Button.state import BUTTON_STATE
from core.state.ApplicationLayer.Editor.WorldEditor.state import WORLD_EDITOR_STATE
from core.state.ApplicationLayer.Editor.WorldEditor.Toolbar.state import TOOLBAR_DROPDOWN_DISPLAY_STATE
from core.state.ApplicationLayer.Editor.EditorTool.state import EDITOR_TOOL
from core.state.ApplicationLayer.Editor.WorldEditor.statemanager import WorldEditorStateManager
from core.state.ApplicationLayer.Editor.WorldEditor.Toolbar.statemanager import ToolbarDropdownDisplayStateManager
from core.state.ApplicationLayer.Editor.EditorTool.statemanager import EditorToolStateManager

from core.ui.uicontroller import UIController

from application.Editor.WorldEditor.editorworld import EditorWorld
from application.Editor.WorldEditor.mapselector import MapSelector
from application.Editor.WorldEditor.cellpalette import CellPalette

from application.Editor.WorldEditor.core.worldmanager import WorldManager
from application.Editor.WorldEditor.core.mapmanager import MapManager
from application.Editor.WorldEditor.core.initialization import WorldEditorInitialization

from application.Editor.WorldEditor.rendering.worldrenderer import WorldRenderer
from application.Editor.WorldEditor.rendering.maprenderer import MapRenderer
from application.Editor.WorldEditor.rendering.coordinaterenderer import CoordinateRenderer

from application.Editor.WorldEditor.input.selectionhandler import SelectionHandler
from application.Editor.WorldEditor.input.eventhandler import EventHandler
from application.Editor.WorldEditor.input.coordinatehandler import CoordinateHandler

from application.Editor.WorldEditor.input.editortoolbarhandler import EditorToolbarHandler
from application.Editor.WorldEditor.ui.layout import EditorLayout

class WorldEditor(
    WorldManager,
    MapManager,
    WorldEditorInitialization,
    WorldRenderer,
    MapRenderer,
    CoordinateRenderer,
    SelectionHandler,
    EventHandler,
    CoordinateHandler,
    EditorToolbarHandler,
    EditorLayout
):

    # CTRL+S to save
    # CTRL+G to reload the map creator
    # CTRL+M to make the canvas fullscreen
    # CTRL+N to return the canvas to normal width

    def __init__(self, distant_realms):
        self.distant_realms = distant_realms
        self.system = distant_realms.system
        self.state = WorldEditorStateManager()
        self.dropdown_ui_controller = UIController(self.system, self.distant_realms.ui)
        self.editor_tool_ui_controller = UIController(self.system,self.distant_realms.ui)
        self.toolbar_dropdown_state = ToolbarDropdownDisplayStateManager()
        self.editor_tool_state = EditorToolStateManager()

        self.system.input.CommandModule.sequences["save_project"] = [
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.s_key()
        ]

        self.system.input.CommandModule.sequences["reload_map_creator"] = [
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.g_key()
        ]

        self.system.input.CommandModule.sequences["maximize_canvas"] = [
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.m_key()
        ]

        self.system.input.CommandModule.sequences["normal_canvas"] = [
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.n_key()
        ]

        self.system.input.CommandModule.sequences["copy_selected_cells"] = [
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.c_key()
        ]

        self.system.input.CommandModule.sequences["paste_selected_cells"] = [
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.v_key()
        ]

        self.system.input.CommandModule.sequences["cut_selected_cells"] = [
            self.system.input.keys.l_ctrl_key(),
            self.system.input.keys.x_key()
        ]


        self.canvas_fullscreen = False

        self.active_file = None
        self.active_filename = None
        self.selected_map = None
        self.selected_layer = None
        self.selected_cell = 0

        self.dragging = False
        self.last_painted_cell = None
        self.drag_offset = None

        self.maps = []

        self.editor_world = EditorWorld(self.system)
        self.map_selector = MapSelector(self.distant_realms.application, self)

        self.map_properties = None
        self.cell_picker = None
        self.cell_palette_file = None

        self.world_width = self.editor_world.view_width
        self.world_height = self.editor_world.view_height

        self.draw_grid = True
        self.grid_color = gray
        self.grid_line_width = 1

        self.dirty = False

        self.selected_cells = {}
        self.copied_cells = {}

        self.drag_selecting = False
        self.drag_select_candidate = False

        self.drag_select_start = None
        self.drag_select_end = None

        self.drag_select_time = 0.0
        self.drag_select_threshold = 0.25


        self.distant_realms.ui_controller.show_ui("world_editor_controls")
        self.editor_tool_ui_controller.show_ui("editor_toolbar")
        self.update_editor_toolbar()

        self.coordinate_font = 20

        self.canvas_position = None
        self.world_position = None
        self.map_position = None
        self.cell_position = None

        self.load_canvas()
        self.load_cell_palette()
        self.load_options()
        self.load_coordinate_display()

        self.initialize_map_creator()

        self.scale()

        self.ui_updated = False

        self.selection_overlay = self.system.window.make_surface(
            self.canvas.get_width(),
            self.canvas.get_height(),
            alpha=True
        )


    def update_ui(self):
        active_ui = self.distant_realms.ui_controller.get_active_ui()

        if active_ui is None:
            return

        if self.active_file is None:
            return

        world_name = str(self.active_file.get("name", ""))

        for element in active_ui.children:
            if element.id == "world_name":
                element.set_text(world_name,black)

        self.ui_updated = True

    def update(self):
        
        self.update_mouse_coordinates()

        if self.map_creator.visible:
            self.map_creator.update()

        if self.map_properties:
            if self.map_properties.visible:
                self.map_properties.update()

        if self.active_file and self.active_filename:
            if not self.ui_updated:
                self.update_ui()

            cell_palette_file = self.system.os.path.join(
                self.system.os.path.dirname(self.active_filename),
                self.active_file.get("cell_palette", "cells.json")
            )

            if self.cell_picker is None or self.cell_palette_file != cell_palette_file:
                self.cell_picker = CellPalette(self, cell_palette_file)
                self.cell_palette_file = cell_palette_file

        if self.state.is_state(WORLD_EDITOR_STATE.MAP):
            self.map_selector.update()

            if self.map_properties:
                if self.map_properties.visible:
                    self.map_properties.update()
                    
        self.dropdown_ui_controller.update()
        self.editor_tool_ui_controller.update()

    def draw(self):
        self.distant_realms.system.window.fill(white)
        
        if self.canvas:
            self.canvas.fill(black)

            if self.state.is_state(WORLD_EDITOR_STATE.WORLD):
                self.render_world()

            elif self.state.is_state(WORLD_EDITOR_STATE.MAP):
                
                self.render_selected_world_position()
                self.render_hovered_cell()
                self.render_selected_cells()
                self.render_drag_selection()
                self.editor_tool_ui_controller.draw()

            self.distant_realms.system.window.blit(self.canvas, self.canvas_rect)

        if self.options and not self.canvas_fullscreen:
            self.options.fill(light_gray)
            self.distant_realms.system.window.blit(self.options, self.options_rect)

        if self.state.is_state(WORLD_EDITOR_STATE.MAP):
            self.map_selector.draw()

        if self.cell_palette:
            if self.editor_tool_state.is_state(EDITOR_TOOL.DRAW):
                if self.cell_picker:
                    self.cell_palette.fill(beige)
                    self.cell_picker.draw()

                    self.distant_realms.system.window.blit(
                        self.cell_palette,
                        self.cell_palette_rect
                    )

                if self.cell_picker is not None:
                    self.cell_picker.tooltip.draw()

        if self.map_creator.visible:
            self.map_creator.draw()

        if self.coordinate_display and not self.canvas_fullscreen:

            self.render_coordinate_display(
                self.canvas_position,
                self.world_position,
                self.map_position,
                self.cell_position
            )

            self.distant_realms.system.window.blit(
                self.coordinate_display,
                self.coordinate_display_rect
            )

        if self.map_properties:
            if self.map_properties.visible:
                self.map_properties.draw()

        self.dropdown_ui_controller.draw()

    def clean_up_states(self):
        pass
