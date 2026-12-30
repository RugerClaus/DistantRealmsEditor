from core.state.ApplicationLayer.Editor.WorldEditor.Toolbar.state import TOOLBAR_DROPDOWN_DISPLAY_STATE
from core.state.ApplicationLayer.Editor.WorldEditor.state import WORLD_EDITOR_STATE
from core.state.ApplicationLayer.Editor.SelectionMode.state import SELECTION_MODE_STATE
from core.ui.type import WIDGET


class EventHandler:

    def toggle_canvas_size(self):
        self.canvas_fullscreen = not self.canvas_fullscreen
        if self.canvas_fullscreen:
            self.distant_realms.ui_controller.show_ui("world_editor_controls_fs")
            self.load_canvas_full()
            self.cell_picker.visible = False
            self.reset_world_canvas() 
            self.update_ui()
            self.scale()
        else:
            self.distant_realms.ui_controller.show_ui("world_editor_controls_fs")
            self.load_canvas()
            self.cell_picker.visible = False
            self.distant_realms.ui_controller.show_ui("world_editor_controls")
            self.reset_world_canvas() 
            self.update_ui()
            self.scale()

    def handle_event(self, event, command):

        self.distant_realms.ui_controller.handle_event(event)

        if self.map_creator.visible:

            if event.type == self.system.input.keydown():

                if event.key == self.system.input.keys.escape_key():
                    self.map_creator.hide()

            if command == "reload_map_creator":
                print("Reloading map creator modal...")
                self.initialize_map_creator()
                self.map_creator.visible = True

            self.map_creator.handle_event(event, command)

            return

        # The properties UI is NOT modal.
        # It receives its own events, but the rest of the editor
        # should continue receiving events as well.
        if self.map_properties and self.map_properties.visible:
            self.map_properties.handle_event(event, command)

        mouse_pos = self.system.input.get_mouse_pos()

        # Update canvas-relative mouse state.
        if self.canvas_rect.collidepoint(mouse_pos):

            self.canvas_position = self.get_canvas_position(mouse_pos)
            self.world_position = self.get_world_position(mouse_pos)
            self.map_position = self.get_world_cell(mouse_pos)

        else:

            self.canvas_position = None
            self.world_position = None
            self.map_position = None

        # Global editor commands.
        if command == "save_project":
            self.save()
            self.map_properties.submit()
            return
        if command == "maximize_canvas" and not self.canvas_fullscreen:
            self.canvas_fullscreen = True
            self.distant_realms.ui_controller.show_ui("world_editor_controls_fs")
            self.reset_world_canvas()
            self.cell_picker.visible = False
            self.load_canvas_full()
            self.update_ui()
            self.scale()
            print("maximizing canvas")
            return

        if command == "normal_canvas" and self.canvas_fullscreen:
            self.canvas_fullscreen = False
            self.distant_realms.ui_controller.show_ui("world_editor_controls")
            self.cell_picker.visible = True
            self.reset_world_canvas()
            self.load_canvas()
            self.update_ui()
            self.scale()
            print("minimizing canvas")
            return

        # Cell picker remains independently interactive.
        if self.cell_picker and self.cell_picker.visible:
            self.cell_picker.handle_event(event,command)

        # Map selector remains independently interactive.
        if self.state.is_state(WORLD_EDITOR_STATE.MAP) and self.toolbar_dropdown_state.is_state(TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE):

            if event.type == self.system.input.keydown():

                if event.key == self.system.input.keys.escape_key():
                    self.reset_world_canvas()
                    return

            self.map_selector.handle_event(event, command)

        # World/canvas mouse interaction.
        
        if event.type == self.system.input.mouse_button_down():
            
            if event.button != 1:
                return

            # DROPDOWN HANDLING
            if self.toolbar_dropdown_state.is_state(
                TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE
            ):
                
                dropdown_ui = self.dropdown_ui_controller.get_active_ui()

                if dropdown_ui:

                    # Check whether the click is inside the dropdown.
                    inside_dropdown = any(
                        child.rect.collidepoint(event.pos)
                        for child in dropdown_ui.children
                    )

                    if inside_dropdown:

                        # Let the dropdown process its own button click.
                        self.dropdown_ui_controller.handle_event(event)

                        return

                    # Click wasn't inside the dropdown.
                    self.toolbar_dropdown_state.set_state(
                        TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE
                    )

                    self.dropdown_ui_controller.clear()

                    return
                    

            # MAIN TOOLBAR HANDLING
            active_ui = self.distant_realms.ui_controller.get_active_ui()
            dropdown_ui = self.dropdown_ui_controller.get_active_ui()


            for child in active_ui.children:

                if child.rect.collidepoint(event.pos):

                    if self.toolbar_dropdown_state.is_state(TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE):

                        if child.id == "file_button":

                            self.toolbar_dropdown_state.set_state(
                                TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE
                            )

                            self.dropdown_ui_controller.show_ui("file_dropdown")

                            return
                        elif child.id == "edit_button":

                            self.toolbar_dropdown_state.set_state(
                                TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE
                            )

                            self.dropdown_ui_controller.show_ui("edit_dropdown")

                            return
                        elif child.id == "world_button":
                            
                            self.toolbar_dropdown_state.set_state(
                                TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE
                            )

                            self.dropdown_ui_controller.show_ui("world_dropdown")

                            return

                        elif child.id == "view_button":
                            self.toolbar_dropdown_state.set_state(TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE)
                            self.dropdown_ui_controller.show_ui("view_dropdown")
                            
                            return
                        
                        elif child.id == "tools_button":
                            self.toolbar_dropdown_state.set_state(TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE)
                            self.dropdown_ui_controller.show_ui("tools_dropdown")

                            return

                        elif child.id == "help_button":
                            self.toolbar_dropdown_state.set_state(TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE)
                            self.dropdown_ui_controller.show_ui("help_dropdown")

                            return

            # CANVAS HANDLING
            if self.toolbar_dropdown_state.is_state(TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE) and self.dropdown_ui_controller.get_active_ui() is None:
                if not self.canvas_rect.collidepoint(event.pos):
                    self.clear_selection()
                    return

                if self.state.is_state(WORLD_EDITOR_STATE.MAP):

                    if self.cell_position is not None:

                        if self.is_selection_mode():

                            self.select_cell(self.cell_position)

                        else:

                            self.clear_selection()

                            self.dragging = True
                            self.last_painted_cell = None

                            self.set_cell(self.cell_position)

                            self.last_painted_cell = self.cell_position

                elif self.state.is_state(WORLD_EDITOR_STATE.WORLD):

                    world_x, world_y = self.get_world_position(event.pos)

                    self.select_world_position(
                        int(world_x),
                        int(world_y)
                    )
            else:
                return


        elif event.type == self.system.input.mouse_button_up():

            if event.button == 1:

                self.dragging = False
                self.drag_offset = None
                self.last_painted_cell = None

        elif event.type == self.system.input.mouse_motion():

            if self.toolbar_dropdown_state.is_state(
                TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE
            ):

                # Get the MAIN toolbar UI.
                active_ui = self.distant_realms.ui_controller.get_active_ui()

                for child in active_ui.children:

                    if child.rect.collidepoint(event.pos):

                        if child.id == "file_button":
                            self.dropdown_ui_controller.show_ui("file_dropdown")

                        elif child.id == "edit_button":
                            self.dropdown_ui_controller.show_ui("edit_dropdown")

                        elif child.id == "world_button":
                            self.dropdown_ui_controller.show_ui("world_dropdown")
                        
                        elif child.id == "view_button":
                            self.dropdown_ui_controller.show_ui("view_dropdown")
                        
                        elif child.id == "tools_button":
                            self.dropdown_ui_controller.show_ui("tools_dropdown")

                        elif child.id == "help_button":
                            self.dropdown_ui_controller.show_ui("help_dropdown")

                        break

                return

            # Normal canvas mouse movement.
            if self.canvas_position is None:
                return

            if not self.dragging:
                return

            if not self.state.is_state(WORLD_EDITOR_STATE.MAP):
                return

            if self.cell_position is None:
                return

            if self.cell_position == self.last_painted_cell:
                return

            self.set_cell(self.cell_position)
            self.last_painted_cell = self.cell_position


        elif event.type == self.system.input.keydown():

                if self.toolbar_dropdown_state.is_state(
                    TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE
                ):
                    if event.key == self.system.input.keys.escape_key():
                        self.toolbar_dropdown_state.set_state(
                            TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE
                        )
                        self.dropdown_ui_controller.clear()