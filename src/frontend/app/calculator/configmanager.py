import tkinter as tk
from typing import TYPE_CHECKING, Dict, Any
import yaml 
import os 

from .colorpalette import ColorPalette

if TYPE_CHECKING:
    from ....backend import PathManager


class ConfigManagerMixin:
    """
    Calculator Mixin-class Config - manager
    loads config file and sets attributes
    """

    root:           tk.Tk
    pathmanager:    'PathManager'
    theme: str

    def set_config(self):
        config              = self._load_config()

        for attr_name, attr_value in config.items():
            self.__setattr__(attr_name, attr_value)

    def set_theme(self):
        theme_vars              = self._load_theme()
        self.color_palette      = ColorPalette(**theme_vars[self.theme])

    def _load_config(self) -> Dict[str, Any]:
        filepath = self.pathmanager.config
        with open(filepath, "r") as f:
            return yaml.safe_load(f)        
        
    def _load_theme(self) -> Dict[str, str]:
        filepath = os.path.join(self.pathmanager.assets, 'themes.yaml')
        with open(filepath, "r") as f:
            return yaml.safe_load(f)