"""NablaMath package public API with lazy imports."""

from importlib import import_module

from .version import __version__

__all__ = [
    "__version__",
    "CalculationStep",
    "ExhaustiveCalculatorModule",
    "NablaMathProfessionalAllModules",
    "OrbitalMissionConfig",
    "OrbitalModule",
    "OrbitalQuickSimulator",
    "RelativityBasics",
    "RelativityModule",
]


def __getattr__(name: str):
    if name == "NablaMathProfessionalAllModules":
        return import_module(".engine", __name__).NablaMathProfessionalAllModules
    if name in {"CalculationStep", "ExhaustiveCalculatorModule"}:
        mod = import_module(".modules.calculator", __name__)
        return getattr(mod, name)
    if name in {"OrbitalMissionConfig", "OrbitalModule", "OrbitalQuickSimulator"}:
        mod = import_module(".modules.orbital", __name__)
        return getattr(mod, name)
    if name in {"RelativityModule", "RelativityBasics"}:
        mod = import_module(".modules.relativity", __name__)
        return getattr(mod, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
