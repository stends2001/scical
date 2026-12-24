from .buttons import Button
from .buttongrid import ButtonGrid

buttons_grid2 = [
    [
        Button('xⁿ',        'input', '**'),
        Button('ⁿ√x',       'input', 'root(x, n)'),
        Button('logₙ(x)',    'input', 'log(x, n)'),
        Button('ln(x)',     'input',  'ln'),
    ],

    [
        Button('sin(x)',    'input',    'sin'),
        Button('cos(x)',    'input',    'cos'),
        Button('tan(x)',    'input',    'tan'),
        Button('π',         'input',    'pi'),        
    ],
    [
        Button('sin⁻¹(x)', 'input',     'asin'),
        Button('cos⁻¹(x)', 'input',     'acos'),
        Button('tan⁻¹(x)', 'input',     'atan'),
        Button('e',        'input',     'e'),          
    ],
    [
        Button('ans',       'ans',      'ans'),
        Button('int',       'input',    'int'),
        Button('!',         'input',    'fac'),
        Button('eˣ',        'input',    'exp'),        
    ],    
    [
        Button('abs(x)',        'input',    'abs'),
        Button('round(x,n)',    'input',    'round(x,n)'),
        Button('nPr',           'input',    'nPr'),
        Button('nCr',           'input',    'nCr'),        
    ],
    [             
        Button('(', 'input'),        
        Button(')', 'input'),    
        Button('<', 'system'),    
        Button('>', 'system'),                                 
    ],
    [
        Button('CLEAR',     'warning',   'clear',    _span   =2),    
        Button('DEL',       'warning',   'del',      col     =2),   
        Button('⌫',        'warning',   'backspace', col     =3)        
    ],
]

GRID2 = ButtonGrid(buttons_grid2, 7, 4)