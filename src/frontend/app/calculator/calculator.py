import tkinter as tk
# from tkinter import ttk

from .configmanager import ConfigManagerMixin 
from .geometrymanager import GeometryManagerMixin
from .makeupmanager import MakeupManagerMixin
from .buttons import ButtonGridManagerMixin
from .keyboard import KeyBoardManagerMixin

from ....backend import PathManager, CalculatorBackEnd


class Calculator(ConfigManagerMixin,
                 GeometryManagerMixin, 
                 MakeupManagerMixin, 
                 ButtonGridManagerMixin, 
                 KeyBoardManagerMixin):

    """
    Main calculator logic
    """
    cursor_freq : int
    def __init__(self):
        self.root       = tk.Tk()
        self.calculator = CalculatorBackEnd()

        self.pathmanager = PathManager()

        self.set_config()
        self.set_theme()
        self.set_geometry()
        self.set_makeup()
        self.set_grid()
        self.bind_keyboard()
        self._setup_keyboard_shortcuts()

        self.cursor_idx      = 0
        self._cursor_visible = False   # cursor starts invisible.
        self._cursor_job     = None    # handle to the pending after() call     
        
    def run(self):
        """Run application"""
        self.start_cursor_blink()
        self.root.mainloop()

    def refresh_display(self, cursor: bool = False):
        """Redraw display. Get expression with cursor (in)visible."""
        display_expr = self.calculator.get_display_expression(cursor)
        outcome_expr = self.calculator.result

        self.expression_var.set(display_expr)

        self.result_var.set(outcome_expr)

    def start_cursor_blink(self):
        """start cursor blinking"""

        # cancel any cursor job
        if self._cursor_job is not None:
            self.root.after_cancel(self._cursor_job)

        # make cursor visible
        self._cursor_visible = True
        self.refresh_display(cursor=self._cursor_visible)

        # push cursor blinking job in queue
        self._cursor_job = self.root.after(self.cursor_freq, self._blink)

    def _blink(self):
        """make cursor (in)visible"""

        # set blinked opposite of current state
        self._cursor_visible = not self._cursor_visible
        self.refresh_display(cursor=self._cursor_visible)

        # push cursor blinking job in queue
        self._cursor_job = self.root.after(self.cursor_freq, self._blink)
        
    def stop_cursor_blink(self):
        """stop blinking"""

        # stop blinking queue
        if self._cursor_job is not None:
            self.root.after_cancel(self._cursor_job)
            self._cursor_job = None
        
        # make cursor invisible
        self._cursor_visible = False       