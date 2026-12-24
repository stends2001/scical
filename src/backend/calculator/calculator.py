from typing import Optional, assert_never, Any
import re
from ..parser import InputParser, CONSTANTS, FUNCTIONS, OPERATORS

class CalculatorBackEnd(InputParser):
    """
    Main backend class to the Calculator.

    Methods
    -------
    ``evaluate()``
        Makes the final computation based on ``tokenized_expression``.
    ``resolve_system_input()``
        Translates system input into action (deleting, moving cursor).
        These specific actions are the next functions.
    ``delete()``
    
    ``backspace()``
    
    ``ans()``
    
    ``reset_memory()``

    ``update_cursor()``

    ``is_evaluable``
        Whether the expression is evaluable or not.
    ``result``
        The computed output.
    ``bracket_depth``
        Number of brackets in expression.
    ``get_display_expression()``
        Expression with cursor.
    """
    expression_str:         str
    last_input_is_number:   bool
    cursor_idx:             int

    def __init__(self):
        self.reset_memory()       

    def evaluate(self) -> Any:
        """
        Compute the answer to ``self.tokenized_expression``.
        """

        # get list of tokens
        tokens = self.tokenized_expression

        out = ""

        for t in tokens:

            match t.type:

                case "numerical":
                    out += t.value

                case "operator":
                    out += str(OPERATORS[t.value])

                case "constant":
                    out += str(CONSTANTS[t.value])

                case 'parenthL':
                    out += t.value 

                case "function":
                    out += f"FUNCTIONS['{t.value}']"

                case 'parenthR':
                    out += t.value
                
                case 'comma':
                    out += t.value

                case "skip":
                    continue 

                case _:
                    assert_never(t.type)

        return eval(out, {"__builtins__": {}, 
                          'FUNCTIONS' : FUNCTIONS}, {})
    
    def resolve_system_input(self, input: str):
        """
        Translates pushed button into action.
        This only goes for non - math buttons. i.e. buttons
        of types 'system'.
        """

        # move cursor
        if input == ">":
            self.cursor_idx  = min(len(self.expression_str), self.cursor_idx+1)

        elif input == "<":
            self.cursor_idx  = max(0, self.cursor_idx-1)

        elif input == 'home':
            self.cursor_idx  = 0

        elif input == 'end':
            self.cursor_idx  = len(self.expression_str)           

        elif input == 'clear':
            self.reset_memory()

        elif input == 'ans':
            self.ans()

        # delete
        elif input == 'del':
            self.delete()
            
        elif input == 'backspace':
            self.backspace()

    def delete(self):
        """delete token at current position"""
        idx = self.cursor_idx

        if idx < len(self.expression_str):
            self.expression_str = (
                self.expression_str[:idx] + 
                self.expression_str[idx+1:]
                )
            self.update_cursor(0)

    def backspace(self):
        """delete token at previous position"""
        idx = self.cursor_idx

        if idx > 0:
            self.expression_str = (
                self.expression_str[:idx - 1] +
                self.expression_str[idx:]
            )
            self.update_cursor(-1)
            
    def ans(self):
        result                      = str(self.evaluate())

        if re.search(r'\.0+$', result):
            result = result.split(".0")[0]

        self.expression_str         = result
        self.last_input_is_number   = True
        self.update_cursor()
        
    def reset_memory(self) -> None:
        """reset all attributes to initial state"""
        self.expression_str         = ''    
        self.last_input_is_number   = False
        self.cursor_idx             = 0

    def update_cursor(self, step: Optional[int] = None) -> None:
        if step is None:
            idx = len(self.expression_str)

        else:
            idx = self.cursor_idx + step 
            if idx < 0:
                idx = 0
            elif idx >= len(self.expression_str):
                idx = len(self.expression_str)
        
        self.cursor_idx = idx

    @property
    def is_evaluable(self)->bool:
        """
        Expression is not evaluable if either an exception is raised,
        or if the output is some 'built-in function'. Else, the expression
        is evaluable.
        """
        
        try:
            output = str(self.evaluate())
            
            if 'built-in function' in output:
                return False

            return True
        
        except Exception:
            return False

    @property
    def result(self)->str:
        """
        The computed output from ``evaluate()``.
        """

        if self.is_evaluable:
            return str(self.evaluate()) 
        
        elif len(self.expression_str) == 0:
            return ''

        else:
            return 'NaN'

    @property
    def bracket_depth(self) -> tuple[int, int]:
        """
        Bracket depth, tuple number of left and right brackets.
        """
        left = self.expression_str.count("(")
        right = self.expression_str.count(")")
        return (left, right)

    def get_display_expression(self, cursor: bool = False) -> str:
        """Expression with cursor (cursor = True) or space (cursor = False)."""
        if cursor:
            sep = "|"
        else:
            sep = " "

        expression = self.expression_str[:self.cursor_idx] + sep + self.expression_str[self.cursor_idx:] 
        return expression     

    def __repr__(self):
        representation = f'<{self.__class__.__name__}(expression: {self.expression_str}, result: {self.result})>'
        return representation