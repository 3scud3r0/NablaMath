"""Orbital APIs: lightweight simulator + legacy full report module."""

from __future__ import annotations

import math
from dataclasses import dataclass
from importlib import import_module
from typing import Any

from ..constants import G0
from ..physics.orbital import circular_orbit, deorbit_delta_v, plasma_frequency, standard_atmosphere, sutton_graves


@dataclass
class OrbitalMissionConfig:
    mission_name: str = "Asteria-Professional"
    orbit_altitude_m: float = 420_000.0
    perigee_target_m: float = 42_000.0
    landing_isp_s: float = 330.0


class OrbitalQuickSimulator:
    """Fast estimator without heavy dependencies."""

    def __init__(self, config: OrbitalMissionConfig | None = None):
        self.config = config or OrbitalMissionConfig()

    def estimate(self) -> dict[str, Any]:
        orb = circular_orbit(self.config.orbit_altitude_m)
        deorb = deorbit_delta_v(self.config.orbit_altitude_m, self.config.perigee_target_m)
        landing_dv = deorb["delta_v"] + 35.0
        prop_fraction = 1 - math.exp(-landing_dv / (self.config.landing_isp_s * G0))
        return {
            "orbit_velocity": orb["v"],
            "orbit_period": orb["period"],
            "deorbit_delta_v": deorb["delta_v"],
            "landing_propellant_fraction": prop_fraction,
        }


__all__ = [
    "OrbitalMissionConfig",
    "OrbitalQuickSimulator",
    "OrbitalModule",
    "standard_atmosphere",
    "circular_orbit",
    "deorbit_delta_v",
    "sutton_graves",
    "plasma_frequency",
]


def __getattr__(name: str):
    if name == "OrbitalModule":
        mod = import_module("..core", __name__)
        return mod.OrbitalModule
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
