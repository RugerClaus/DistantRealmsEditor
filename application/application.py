# core.application
from helper import sine
from core.state.SystemLayer.DevTools.DeveloperMode.state import DEVELOPER_MODE

from core.util.colors import *
from core.state.ApplicationLayer.Editor.statemanager import EditorStateManager
from core.state.ApplicationLayer.Editor.state import EDITOR_STATE
from application.Editor.editorutility import EditorUtility
from application.Editor.navigation import Navigation

class Application:
    def __init__(self,distant_realms):
        self.distant_realms = distant_realms
        self.system = distant_realms.system
        self.state = EditorStateManager()
        self.util = EditorUtility(distant_realms)
        self.editor = None
        self.ProjectBrowser = None
        self.navigation = Navigation(distant_realms)
        
        self.init()

    def handle_event(self,event,command):
        if self.state.is_state(EDITOR_STATE.NONE):
            if self.ProjectBrowser:
                self.ProjectBrowser.handle_event(event,command)
            return
        
        if self.editor:
            self.editor.handle_event(event,command)

        

        if self.system.control_state.is_state(DEVELOPER_MODE.ON):

            if command == "reload_menu_editor":
                self.initialize_menu_editor()
                print("Reloading Menu Editor...")
            elif command == "reload_form_editor":
                self.initialize_form_editor()
                print("Reloading Form Editor...")

    def update(self):
        
        if self.state.is_state(EDITOR_STATE.NONE):

            pulse = sine(self.system.time.get_current_time())
            fade_color = (
                int(50 * pulse), 
                int(50 * pulse), 
                int(50 * pulse)
            )
            self.system.window.fill((fade_color))
            self.clean_up_states()


            if self.ProjectBrowser:
                self.ProjectBrowser.update()

            self.util.display_volume(self.distant_realms.ui_controller.get_active_ui())

        else:
            if self.editor:
                self.editor.update()
                self.system.app_inspector["Editor"] = self.state.state

    def draw(self):
        
        if self.editor:
            self.editor.draw()

        if self.ProjectBrowser:
            self.ProjectBrowser.draw()

    def scale(self):
        if self.editor:
            self.editor.scale()

    def clean_up_states(self):
        self.system.app_inspector.clear()
        self.system.clean_up_states([self.state.state])

    def register_debug_telemetry(self):
        # exmaple:
        # self.system.app_inspector["seed"] = self.world.seed
        pass

    def reset(self):
        pass

    def init(self):
        self.distant_realms.ui_controller.show_ui("editor_main_menu")

    def initialize_ui_project_browser(self):
        import importlib
        from application.Editor.UIEditor import uiprojectbrowser
        importlib.reload(uiprojectbrowser)
        self.ProjectBrowser = uiprojectbrowser.UIProjectBrowser(self)
        self.distant_realms.ui_controller.clear()
        self.distant_realms.ui_controller.show_ui("editor_project_browser")

    def initialize_cellmap_project_browser(self):
        import importlib
        from application.Editor.UIEditor import cellmapprojectbrowser
        importlib.reload(cellmapprojectbrowser)
        self.ProjectBrowser = cellmapprojectbrowser.CellMapProjectBrowser(self)
        self.distant_realms.ui_controller.clear()
        self.distant_realms.ui_controller.show_ui("editor_project_browser")

    def initialize_world_project_browser(self):
        import importlib
        from application.Editor.WorldEditor import worldprojectbrowser
        importlib.reload(worldprojectbrowser)
        self.ProjectBrowser = worldprojectbrowser.WorldProjectBrowser(self)
        self.distant_realms.ui_controller.clear()
        self.distant_realms.ui_controller.show_ui("editor_project_browser")

    def initialize_menu_editor(self):
        import importlib
        from application.Editor.UIEditor.Menu import menueditor
        importlib.reload(menueditor)
        self.editor = menueditor.MenuEditor(self.distant_realms)
        self.distant_realms.ui_controller.clear()
        self.distant_realms.ui_controller.show_ui("editor_noprops")

    def initialize_form_editor(self):
        import importlib
        from application.Editor.UIEditor.Form import formeditor
        importlib.reload(formeditor)
        self.editor = formeditor.FormEditor(self.distant_realms)
        self.distant_realms.ui_controller.clear()
        self.distant_realms.ui_controller.show_ui("form_editor_noprops")

    def initialize_cellmap_editor(self):
        import importlib
        from application.UIEditor.Editor import cellmap_editor
        importlib.reload(cellmap_editor)
        self.editor = cellmap_editor.CMEditor(self.distant_realms)

    def initialize_world_editor(self):
        import importlib

        from application.Editor.WorldEditor.core import worldmanager
        from application.Editor.WorldEditor.core import mapmanager
        from application.Editor.WorldEditor.core import initialization

        from application.Editor.WorldEditor.rendering import worldrenderer
        from application.Editor.WorldEditor.rendering import maprenderer
        from application.Editor.WorldEditor.rendering import coordinaterenderer

        from application.Editor.WorldEditor.input import eventhandler
        from application.Editor.WorldEditor.input import coordinatehandler

        from application.Editor.WorldEditor.ui import layout

        from application.Editor.WorldEditor import worldeditor

        importlib.reload(worldmanager)
        importlib.reload(mapmanager)
        importlib.reload(initialization)

        importlib.reload(worldrenderer)
        importlib.reload(maprenderer)
        importlib.reload(coordinaterenderer)

        importlib.reload(eventhandler)
        importlib.reload(coordinatehandler)

        importlib.reload(layout)

        importlib.reload(worldeditor)

        self.editor = worldeditor.WorldEditor(self.distant_realms)
