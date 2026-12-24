import tkinter as tk

from typing import Dict, Callable, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from .....backend import CalculatorBackEnd
from .keyspressfunctions import KEYBOARD_SHORTCUTS
class KeyBoardManagerMixin:
    """
    Calculator Mixin-class KeyBoard - manager
    """
    root:           tk.Tk
    calculator:     'CalculatorBackEnd'

    def bind_keyboard(self):
        """Attach keyboard to class."""
        self.root.bind("<Key>", self.on_key_press)
        self.root.bind_all("<ButtonRelease>", lambda e: self.refresh_display())        

    def on_key_press(self, event: tk.Event):
        """
        Deal with incoming key-presses
        """

        # if keypress supported, call the respective function.
        if event.keysym in self.keyboard_shortcuts:
            func = self.keyboard_shortcuts[event.keysym]
            func()

        # else, append key to expression
        else:
            self.calculator.append_input(event.char)    

        self.refresh_display()

    # add function here, parent function in ``calculator.py``.
    def refresh_display(self, cursor: bool = False) -> None:
        raise NotImplementedError
    
    def _setup_keyboard_shortcuts(self):
        
        self.keyboard_shortcuts = {
            key: (
                getattr(self.calculator, action)
                if hasattr(self.calculator, action)
                else lambda action=action: self.calculator.resolve_system_input(action)
            )
            for key, action in KEYBOARD_SHORTCUTS.items()
        }