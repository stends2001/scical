import os 
from pathlib import Path

class PathManager:

    """ 
    Class that manages paths.

    Project root is resolved by looking for ``pyproject.toml``.

    Attributes
    ----------
    ``project_dir``
    ``assets``
    ``config``
    """

    def __init__(self):
        self.project_root = self._resolve_project_root()
        self.assets       = os.path.join(self.project_root, 'assets')
        self.config       = os.path.join(self.project_root, 'config', 'config.yaml')
        
    def _resolve_project_root(self) -> str:
        current_path = Path(__file__).resolve()

        for parent in current_path.parents:
            if (parent / "pyproject.toml").exists():
                return str(parent)

        raise RuntimeError("Could not find project root (looking for pyproject.toml)")