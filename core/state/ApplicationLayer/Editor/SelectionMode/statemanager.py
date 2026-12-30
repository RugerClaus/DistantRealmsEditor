from systemlogging import log_state_transition
from core.state.ApplicationLayer.Editor.SelectionMode.state import SELECTION_MODE_STATE
from core.state.basestatemanager import BaseStateManager

class SelectionModeStateManager(BaseStateManager):
    def __init__(self):
        allowed_transitions = {
            SELECTION_MODE_STATE.OFF: [SELECTION_MODE_STATE.ON],
            SELECTION_MODE_STATE.ON: [SELECTION_MODE_STATE.OFF]
        }
        super().__init__(
            initial_state=SELECTION_MODE_STATE.OFF,
            allowed_transitions=allowed_transitions,
            log_fn=lambda old, new, state_type: log_state_transition(old, new, state_type),
            state_name="SELECTION_MODE_STATE",
            type="APPLICATION"
        )
