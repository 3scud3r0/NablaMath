"""Configuration dataclasses for top-level execution."""

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class BuildTargets:
    """Target page sizes per generated report."""

    relativity_pages: int = 80
    orbital_pages: int = 70
    calculator_pages: int = 35


@dataclass
class AppConfig:
    """Main app-level configuration."""

    output_dir: Path = Path("nabla_outputs")
    targets: BuildTargets = field(default_factory=BuildTargets)
