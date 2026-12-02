class ProgramModule:
    """Common interface for programs available from the main menu."""

    def __init__(self, name):
        self.name = name

    def run(self):
        raise NotImplementedError("Subclasses must implement run().")
