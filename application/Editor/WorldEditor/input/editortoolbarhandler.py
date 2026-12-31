from core.state.SystemLayer.UI.Button.state import BUTTON_STATE
from core.state.ApplicationLayer.Editor.EditorTool.state import EDITOR_TOOL

class EditorToolbarHandler:

    def set_draw_mode(self):
        print("DRAW BUTTON CLICKED")
        self.editor_tool_state.set_state(EDITOR_TOOL.DRAW)
        print(self.editor_tool_state.get_state())
        self.update_editor_toolbar()

    
    def set_select_mode(self):
        print("SELECT CLICKED")
        self.editor_tool_state.set_state(EDITOR_TOOL.SELECT)
        print(self.editor_tool_state.get_state())
        self.update_editor_toolbar()

    def set_erase_mode(self):
        print("ERASE CLICKED")
        self.editor_tool_state.set_state(EDITOR_TOOL.ERASE)
        print(self.editor_tool_state.get_state())
        self.update_editor_toolbar()

    def set_move_mode(self):
        print("MOVE CLICKED")
        self.editor_tool_state.set_state(EDITOR_TOOL.MOVE)
        print(self.editor_tool_state.get_state())
        self.update_editor_toolbar()

    def update_editor_toolbar(self):

        if self.editor_tool_state.is_state(EDITOR_TOOL.DRAW):
            for element in self.editor_tool_ui_controller.get_active_ui().children:
                if element.id == "draw_mode_button":
                    element.styles[BUTTON_STATE.IDLE].background = (60,60,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (255,255,255)
                elif element.id == "editor_toolbar_label":
                    pass
                else:
                    element.styles[BUTTON_STATE.IDLE].background = (255,255,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (60,60,60)
                    element.scale(preserve_position=True)
        elif self.editor_tool_state.is_state(EDITOR_TOOL.SELECT):
            for element in self.editor_tool_ui_controller.get_active_ui().children:
                if element.id == "select_mode_button":
                    element.styles[BUTTON_STATE.IDLE].background = (60,60,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (255,255,255)
                elif element.id == "editor_toolbar_label":
                    pass
                else:
                    element.styles[BUTTON_STATE.IDLE].background = (255,255,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (60,60,60)
                    element.scale(preserve_position=True)
        elif self.editor_tool_state.is_state(EDITOR_TOOL.ERASE):
            for element in self.editor_tool_ui_controller.get_active_ui().children:
                if element.id == "erase_mode_button":
                    element.styles[BUTTON_STATE.IDLE].background = (60,60,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (255,255,255)
                elif element.id == "editor_toolbar_label":
                    pass
                else:
                    element.styles[BUTTON_STATE.IDLE].background = (255,255,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (60,60,60)
                    element.scale(preserve_position=True)
        elif self.editor_tool_state.is_state(EDITOR_TOOL.MOVE):
            for element in self.editor_tool_ui_controller.get_active_ui().children:
                if element.id == "move_mode_button":
                    element.styles[BUTTON_STATE.IDLE].background = (60,60,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (255,255,255)
                elif element.id == "editor_toolbar_label":
                    pass
                else:
                    element.styles[BUTTON_STATE.IDLE].background = (255,255,255)
                    element.styles[BUTTON_STATE.IDLE].text_color = (60,60,60)
                    element.scale(preserve_position=True)