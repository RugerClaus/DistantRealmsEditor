from core.state.ApplicationLayer.Editor.WorldEditor.state import WORLD_EDITOR_STATE


class EventHandler:

    def handle_event(self, event, command):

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
        if self.state.is_state(WORLD_EDITOR_STATE.MAP):

            if event.type == self.system.input.keydown():

                if event.key == self.system.input.keys.escape_key():
                    self.reset_world_canvas()
                    return

            self.map_selector.handle_event(event, command)

        # World/canvas mouse interaction.
        if event.type == self.system.input.mouse_button_down():

            if event.button != 1:
                return

            if not self.canvas_rect.collidepoint(event.pos):
                return

            if self.state.is_state(WORLD_EDITOR_STATE.MAP):

                if self.cell_position is not None:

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

        elif event.type == self.system.input.mouse_button_up():

            if event.button == 1:

                self.dragging = False
                self.drag_offset = None
                self.last_painted_cell = None

        elif event.type == self.system.input.mouse_motion():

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
