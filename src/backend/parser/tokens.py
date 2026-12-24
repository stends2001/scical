from typing import Literal
from dataclasses import dataclass

TokenTypes = Literal['numerical','operator','skip','constant','parenthL','parenthR', 'function','comma']

@dataclass
class Token:
    """
    Simple class with type of token and the value thereof.
    The final output of the parser is al ist of these tokens. 
    """
    type:   TokenTypes
    value:  str