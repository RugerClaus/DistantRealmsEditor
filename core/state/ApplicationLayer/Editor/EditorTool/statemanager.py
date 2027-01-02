from systemlogging import log_state_transition
from core.state.ApplicationLayer.Editor.EditorTool.state import EDITOR_TOOL
from core.state.basestatemanager import BaseStateManager

class EditorToolStateManager(BaseStateManager):
    def __init__(self):
        allowed_transitions = {
            EDITOR_TOOL.DRAW: [EDITOR_TOOL.SELECT,EDITOR_TOOL.MOVE,EDITOR_TOOL.ERASE],
            EDITOR_TOOL.SELECT: [EDITOR_TOOL.DRAW,EDITOR_TOOL.MOVE,EDITOR_TOOL.ERASE],
            EDITOR_TOOL.MOVE: [EDITOR_TOOL.DRAW,EDITOR_TOOL.SELECT,EDITOR_TOOL.ERASE],
            EDITOR_TOOL.ERASE: [EDITOR_TOOL.DRAW,EDITOR_TOOL.SELECT,EDITOR_TOOL.MOVE]
        }
        super().__init__(
            initial_state=EDITOR_TOOL.SELECT,
            allowed_transitions=allowed_transitions,
            log_fn=lambda old, new, state_type: log_state_transition(old, new, state_type),
            state_name="EDITOR_TOOL",
            type="APPLICATION"
        )
