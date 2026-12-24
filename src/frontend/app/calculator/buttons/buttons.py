from dataclasses import dataclass
from typing import Optional, Literal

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
        Text/math to append to expression.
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
    ...     '**'
    ... )
    >>> button_log = Button(
    ...     'logₙ(x)',
    ...     'input',
    ...     'log(x, n)'
    ... )

    """
    label:              str
    type:               ButtonType
    _value:             Optional[str] = None    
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