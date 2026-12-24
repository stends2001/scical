from typing import Any

from ..colorpalette import ColorPalette

class ButtonAppearanceMixin:
    """
    Simple class that stores the appearance of the buttons.
    """
    color_palette : ColorPalette

    def set_base_appearance(self):
        self.base_appearance : dict[str, str | int] = {
            'bg'                    : self.color_palette.main,
            'fg'                    : self.color_palette.button_text,
            'activeforeground'      : self.color_palette.background,
            'highlightbackground'   : self.color_palette.background,
            'bd'                    : 2,
            'relief'                : "solid",
            'highlightthickness'    : 1,            
            }

    def make_button(self, arguments: dict[str, Any]) -> dict[str, Any]:
        """use base arguments for the button appearance, and add or replace any arguments filled in."""
        return {
            **self.base_appearance,
            **arguments
        }

    def set_button_appearances(self):
        """
        Set apearance dictionaries per button type.
        """
        self.set_base_appearance()

        self.button_appearances = {
            'input' :
                self.make_button({
                        'activebackground': 'lightgrey'
                        }), 
            'system':           
                self.make_button({
                    'activebackground': 'darkgrey'
                    }),
            'warning':
                self.make_button({
                    'activebackground': self.color_palette.red1, 
                    'bg'              : self.color_palette.red2
                    }),
            'notimplemented':
                self.make_button({
                    'activebackground': self.color_palette.highlight, 
                    'bg'              : self.color_palette.highlight
                    }),
            'ans'   :
                self.make_button({
                    'activebackground': self.color_palette.green1, 
                    'bg'              : self.color_palette.green2
                    }) 
        }