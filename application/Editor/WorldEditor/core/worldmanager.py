from core.util.colors import *
from core.state.ApplicationLayer.Editor.WorldEditor.state import WORLD_EDITOR_STATE
from core.state.ApplicationLayer.Editor.WorldEditor.Toolbar.state import TOOLBAR_DROPDOWN_DISPLAY_STATE


class WorldManager:

    def map_created(self, world_map):
        if world_map is None:
            return
        
        self.toolbar_dropdown_state.set_state(TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE)

        in_map_mode = self.state.is_state(WORLD_EDITOR_STATE.MAP)

        previous_selection = self.selected_map

        self.load_world()
        map_world_x = world_map.get("world_x", 0)
        map_world_y = world_map.get("world_y", 0)

        same_position = hasattr(self, "selected_world_position") and self.selected_world_position == (map_world_x, map_world_y)


        if in_map_mode:
            if same_position:
                maps = self.editor_world.get_maps_at(map_world_x, map_world_y)

                if maps:
                    maps.sort(key=lambda map: map.z_index)
                    self.map_selector.set_maps(maps)

                    for map in maps:
                        if map.z_index == world_map["z"] and map.world_x == world_map["world_x"] and map.world_y == world_map["world_y"]:
                            self.selected_map = map
                            break

                    if self.selected_map is not None:
                        self.canvas_view_x = self.selected_map.world_x
                        self.canvas_view_y = self.selected_map.world_y
                        self.canvas_view_width = self.selected_map.map_width
                        self.canvas_view_height = self.selected_map.map_height
        else:
            self.canvas_view_x = self.editor_world.view_x
            self.canvas_view_y = self.editor_world.view_y
            self.canvas_view_width = self.editor_world.view_width
            self.canvas_view_height = self.editor_world.view_height
            self.selected_map = None

        self.cell_position = None
        self.canvas.fill(black)

        if self.state.is_state(WORLD_EDITOR_STATE.WORLD):
            self.render_world()
        elif self.state.is_state(WORLD_EDITOR_STATE.MAP):
            self.render_selected_world_position()

            if self.selected_map is not None:
                self.render_hovered_cell()

    def map_deleted(self, world_map):
        if world_map is None:
            return

        deleted_file = getattr(world_map, "filename", None)

        if self.selected_map is world_map:
            self.selected_map = None
        elif self.selected_map is not None:
            selected_file = getattr(self.selected_map, "filename", None)

            if selected_file == deleted_file:
                self.selected_map = None

        self.load_world()

        if self.state.is_state(WORLD_EDITOR_STATE.MAP):
            if hasattr(self, "selected_world_position"):
                world_x, world_y = self.selected_world_position
                maps = self.editor_world.get_maps_at(world_x, world_y)
                maps.sort(key=lambda map: map.z_index)
                self.map_selector.set_maps(maps)

                if maps:
                    self.selected_map = maps[0]
                    self.canvas_view_x = self.selected_map.world_x
                    self.canvas_view_y = self.selected_map.world_y
                    self.canvas_view_width = self.selected_map.map_width
                    self.canvas_view_height = self.selected_map.map_height
                else:
                    self.selected_map = None
                    self.canvas_view_x = self.editor_world.view_x
                    self.canvas_view_y = self.editor_world.view_y
                    self.canvas_view_width = self.editor_world.view_width
                    self.canvas_view_height = self.editor_world.view_height

            self.canvas.fill(black)

            if hasattr(self, "selected_world_position"):
                self.render_selected_world_position()
            else:
                self.render_world()

            if self.selected_map is not None:
                self.render_hovered_cell()

        elif self.state.is_state(WORLD_EDITOR_STATE.WORLD):
            self.selected_map = None
            self.canvas_view_x = self.editor_world.view_x
            self.canvas_view_y = self.editor_world.view_y
            self.canvas_view_width = self.editor_world.view_width
            self.canvas_view_height = self.editor_world.view_height
            self.canvas.fill(black)
            self.render_world()

        self.cell_position = None
        self.reset_world_canvas()

    def create_map(self, data):
        if self.active_file is None:
            return
        if self.active_filename is None:
            return

        map_filename = data["filename"]
        world_directory = self.system.os.path.dirname(self.active_filename)
        map_filename = self.system.os.path.join(world_directory, map_filename)

        map_data = {
            "width": data["width"],
            "height": data["height"],
            "cells": [[0 for _ in range(data["width"])] for _ in range(data["height"])]
        }

        with open(map_filename, "w") as file:
            self.system.json.dump(map_data, file, indent=4)

        self.active_file.setdefault("maps", []).append({
            "file": data["filename"],
            "z": data["z"],
            "velocity": data["velocity"],
            "width": data["width"],
            "height": data["height"],
            "camera_follow_x": data["camera_follow_x"],
            "camera_follow_y": data["camera_follow_y"],
            "wrap_x": data["wrap_x"],
            "wrap_y": data["wrap_y"],
            "world_x": data["world_x"],
            "world_y": data["world_y"]
        })

        self.save()
        self.load_world()

    def load_world(self):
        if self.active_filename is None:
            return

        self.editor_world.load(self.active_filename)
        self.world_width = self.editor_world.view_width
        self.world_height = self.editor_world.view_height

    def save(self):
        if self.active_filename is None:
            return

        self.editor_world.save()
        self.distant_realms.application.util.save_project_file(self.active_filename, self.active_file)
        self.dirty = False
        print(f"Saved project file: {self.active_filename}")
        if self.map_properties:
            self.map_properties.submit()

    def reload_selected_map(self, filename=None):

        if self.active_filename is None:
            return

        if filename is None:

            if self.selected_map is None:
                return

            filename = getattr(
                self.selected_map,
                "filename",
                None
            )

        if filename is None:
            return

        was_map_mode = self.state.is_state(
            WORLD_EDITOR_STATE.MAP
        )

        selected_world_position = getattr(
            self,
            "selected_world_position",
            None
        )

        self.load_world()

        if not was_map_mode:
            return

        if selected_world_position is None:
            return

        world_x, world_y = selected_world_position

        maps = self.editor_world.get_maps_at(
            world_x,
            world_y
        )

        if not maps:
            self.selected_map = None
            self.map_selector.set_maps([])
            return

        maps.sort(
            key=lambda map: map.z_index
        )

        self.map_selector.set_maps(maps)

        self.selected_map = None

        for map in maps:

            if getattr(
                map,
                "filename",
                None
            ) == filename:

                self.selected_map = map
                break

        if self.selected_map is None:
            self.selected_map = maps[0]

        self.canvas_view_x = (
            self.selected_map.world_x
        )

        self.canvas_view_y = (
            self.selected_map.world_y
        )

        self.canvas_view_width = (
            self.selected_map.map_width
        )

        self.canvas_view_height = (
            self.selected_map.map_height
        )

        self.state.set_state(
            WORLD_EDITOR_STATE.MAP
        )

        self.cell_position = None

        self.canvas.fill(black)

        self.render_selected_world_position()

        self.render_hovered_cell()
