from typing import Optional, List
import re 

from .tokens import TokenTypes, Token

from .regex import TOKEN_REGEX

class InputParser:
    """
    Deals with expresion and tokenizes it.
    """

    expression_str:         str 
    cursor_idx:             int

    def append_input(self, input: str) -> None:
        """
        Append new string into expression.
        """

        # current cursor is where input is appended
        idx = self.cursor_idx

        # new expression:
        #   old expression until idx
        #   string to be appended
        #   old expressin from idx
        self.expression_str = self.expression_str[:idx] + input + self.expression_str[idx:]

        self.update_cursor(len(input))

    @property
    def tokenized_expression(self)-> List[Token]:
        """
        Return expression in tokens.
        """

        tokens: List[Token] = []  

        for match in re.finditer(TOKEN_REGEX, self.expression_str):

            # tokentype
            kind: TokenTypes = match.lastgroup      # type: ignore

            # the actual text that was matched
            value            = match.group()

            # ignore whitespace
            if kind == "skip":
                continue

            # turn match into a Token object
            tokens.append(Token(kind, value))

        return tokens
    
    def update_cursor(self, step: Optional[int]) -> None:
        pass    