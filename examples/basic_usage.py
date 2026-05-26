from pathlib import Path

from nablamath.engine import NablaMathProfessionalAllModules
from nablamath.modules.orbital import OrbitalQuickSimulator


if __name__ == "__main__":
    engine = NablaMathProfessionalAllModules(Path("outputs"))
    print(engine.describe())
    print(OrbitalQuickSimulator().estimate())
