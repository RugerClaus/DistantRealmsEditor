class WorldEditorInitialization:

    def initialize_map_creator(self):
        import importlib
        from application.Editor.modals import map_creator

        importlib.reload(map_creator)

        self.map_creator = map_creator.MapCreator(
            self.distant_realms,
            self
        )

    def initialize_map_properties(self):
        import importlib
        from application.Editor.WorldEditor import mapproperties

        importlib.reload(mapproperties)

        self.map_properties = mapproperties.MapProperties(
            self.distant_realms,
            self
        )
