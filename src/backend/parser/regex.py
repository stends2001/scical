import re 

from .constants import CONSTANTS
from .functions import FUNCTIONS
from .operators import OPERATORS

TOKEN_SPEC = [

    ("numerical", r"\d+(?:\.\d+)?"),

    ("operator",  r"(?:" + "|".join(
        re.escape(name)
        for name in sorted(OPERATORS, key=len, reverse=True)
    ) + r")"),


    ("function",  r"(?:" + "|".join(
        re.escape(name)
        for name in sorted(FUNCTIONS, key=len, reverse=True)
    ) + r")"),

    ("constant",  r"(?:" + "|".join(
        re.escape(name)
        for name in sorted(CONSTANTS, key=len, reverse=True)
    ) + r")"),

    ("parenthL",  r"\("),

    ("parenthR",  r"\)"),

    ("comma",     r","),

    ("skip",      r"\s+"),    
]

TOKEN_REGEX = re.compile(
    "|".join(
        f"(?P<{name}>{pattern})"
        for name, pattern in TOKEN_SPEC
    )
)