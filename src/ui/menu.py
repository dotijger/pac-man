from .button import ButtonObject
from src.graphics.display import Display


class ButtonRow:
    """A class for a row of buttons.
    Can also just hold one button."""

    def __init__(self, buttons: list[ButtonObject], label: str | None = None) -> None:
        self.buttons = buttons
        self.label = label

    def draw(self, screen: Display) -> None:
        for button in self.buttons:
            button.draw(screen)


        
