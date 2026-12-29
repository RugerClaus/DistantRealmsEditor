from systemlogging import log_state_transition
from core.state.ApplicationLayer.Editor.WorldEditor.Toolbar.state import TOOLBAR_DROPDOWN_DISPLAY_STATE
from core.state.basestatemanager import BaseStateManager

class ToolbarDropdownDisplayStateManager(BaseStateManager):
    def __init__(self):
        allowed_transitions = {
            TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE: [TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE],
            TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE: [TOOLBAR_DROPDOWN_DISPLAY_STATE.ACTIVE],
        }
        super().__init__(
            initial_state=TOOLBAR_DROPDOWN_DISPLAY_STATE.INACTIVE,
            allowed_transitions=allowed_transitions,
            log_fn=lambda old, new, state_type: log_state_transition(old, new, state_type),
            state_name="TOOLBAR_DROPDOWN_DISPLAY_STATE",
            type="APPLICATION"
        )
