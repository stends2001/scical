from .buttons import Button
from .buttongrid import ButtonGrid

buttons_grid1 = [
    [
        Button('1', 'input'),
        Button('2', 'input'),
        Button('3', 'input'),
        Button('/', 'input'),
    ],
    [
        Button('4', 'input'),
        Button('5', 'input'),
        Button('6', 'input'),
        Button('*', 'input'),
    ],
    [
        Button('7', 'input'),
        Button('8', 'input'),
        Button('9', 'input'),
        Button('-', 'input'),
    ],
    [  
        Button('ANS',   'ans',   'ans'),           
        Button('0',     'input'),
        Button('.',     'input'),
        Button('+',     'input'),
    ],
    [             
        Button('(', 'input'),        
        Button(')', 'input'),    
        Button('<', 'system'),    
        Button('>', 'system'),                                 
    ],
    [
        Button('CLEAR', 'warning',   'clear',    _span   =2),    
        Button('DEL',   'warning',   'del',      col     =2),   
        Button('⌫',   'warning',   'backspace', col     =3)           
    ],
]

GRID1 = ButtonGrid(buttons_grid1, 6, 4)