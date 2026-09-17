from dataclasses import dataclass

@dataclass 
class ColorPalette:
  """
  Simple dataclass that stores the theme - colors from
  ``asssets/themes.yaml``.
  """
  green1 : str
  green2 : str
  red1 : str
  red2 : str
  highlight : str
  
  main: str 
  button_text: str
  expression_text: str
  background : str 