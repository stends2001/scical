from dataclasses import dataclass
from typing import Iterator
from .buttons import Button

@dataclass 
class ButtonGrid:
    """
    simple grid of Buttons with 

    Parameters
    ----------
    buttons: list[list[Button]]
        a list of rows of buttons.
    nrow: int
        number of rows.
    ncol: int
        number of columns.

    Methods
    ------_
    `__iter__()` loops through the entire list (returns rows of buttons)
    """

    buttons: list[list[Button]]
    nrow:    int 
    ncol:    int 

    def __post_init__(self):
        if self.nrow != len(self.buttons):
            raise ValueError('nrows != number of rows in buttons')

        if self.ncol != len(self.buttons[0]):
            raise ValueError('ncols != number of cols in buttons')

    def __iter__(self) -> Iterator[list[Button]]:
        return iter(self.buttons)