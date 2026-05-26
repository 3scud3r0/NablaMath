"""High-level orchestration with lazy dependency loading."""

from pathlib import Path
from typing import Any, Dict


class NablaMathProfessionalAllModules:
    """Facade that lazily delegates to the legacy heavy engine."""

    def __init__(self, output_dir: Path):
        self.output_dir = Path(output_dir)

    def describe(self) -> Dict[str, Any]:
        return {
            "output_dir": str(self.output_dir),
            "backend": "nablamath.core.NablaMathProfessionalAllModules",
            "notes": "Heavy numerical/report dependencies are imported only at build time.",
        }

    def build_all(self, rel_pages: int, orb_pages: int, calc_pages: int) -> Dict[str, Any]:
        from .core import NablaMathProfessionalAllModules as _LegacyEngine

        return _LegacyEngine(self.output_dir).build_all(rel_pages, orb_pages, calc_pages)
