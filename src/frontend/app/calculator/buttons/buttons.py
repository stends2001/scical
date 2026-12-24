from dataclasses import dataclass
from typing import List, Iterator, Optional, Literal, Dict, Any

ButtonType = Literal['input','system','notimplemented', 'ans','warning']

@dataclass 
class Button:
    """
    Simple Button-dataclass with:

    Parameters
    ----------
    label : str
        Text that appears on the button.
    type : ``ButtonType``
        Type of button.
    _value : str
        ???
    _representation: str
        ???
    _span : int | None
        Number of columns to span. Default is 1.
    col : int | None
        Column in which to put button. If not supplied,
        then what???

    Examples
    --------
    >>> button_power = Button(
    ...     'xⁿ',
    ...     'input',
    ...     '**', 
    ...     "^"
    ... )
    >>> button_log = Button(
    ...     'logₙ(x)',
    ...     'input',
    ...     'log(x, n)',
    ...     'log(x, n)'
    ... )

    """
    label:              str
    type:               ButtonType
    _value:             Optional[str] = None     
    _representation:    Optional[str] = None
    _span:              Optional[int] = None               
    col:                Optional[int] = None       

    @property 
    def span(self) -> int:
        if self._span:
            return self._span 
        return 1

    @property 
    def value(self) -> str:
        if self._value:
            return self._value
        else:
            return self.label

    @property 
    def representation(self) -> str:
        if self._representation:
            return self._representation
        else:
            return self.label

@dataclass 
class ButtonGrid:
    """
    simple grid of Buttons with 

    Parameters
    ----------
    buttons: List[List[Button]]
        a list of rows of buttons.
    nrow: int
        number of rows.
    ncol: int
        number of columns.

    Methods
    ------_
    `__iter__()` loops through the entire list (returns rows of buttons)
    """

    buttons: List[List[Button]]
    nrow:    int 
    ncol:    int 

    def __post_init__(self):
        if self.nrow != len(self.buttons):
            raise ValueError('nrows != number of rows in buttons')

        if self.ncol != len(self.buttons[0]):
            raise ValueError('ncols != number of cols in buttons')

    def __iter__(self) -> Iterator[List[Button]]:
        return iter(self.buttons)