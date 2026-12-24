"""List functions recognized by calculator, and their math - equivalent."""

import math

def root(x: float, n: float):
    return x ** (1/n)

FUNCTIONS = {
    'ln'    : math.log,
    'sqrt'  : math.sqrt,
    'exp'   : math.exp,
    'asin'  : math.asin,
    'acos'  : math.acos,
    'atan'  : math.atan,
    'sin'   : math.sin,
    'cos'   : math.cos,
    'tan'   : math.tan,
    'fac'   : math.factorial,
    'abs'   : abs,
    'int'   : int,
    'round' : round,
    'log'   : math.log,
    'root'  : root,
    'nPr'   : math.perm,
    'nCr'   : math.comb 
} 