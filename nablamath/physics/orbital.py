"""Orbital and reentry helper equations."""

import math
from typing import Dict

from ..constants import GAMMA_AIR, G0, M_AIR, MU_EARTH, R_AIR, R_EARTH


def standard_atmosphere(altitude_m: float) -> Dict[str, float]:
    h = max(0.0, float(altitude_m))
    if h < 11000:
        T = 288.15 - 0.0065 * h
        p = 101325.0 * (T / 288.15) ** (G0 / (R_AIR * 0.0065))
    elif h < 86000:
        T = 216.65 + 0.001 * (h - 11000.0)
        p = 22632.06 * math.exp(-G0 * (h - 11000) / (R_AIR * max(T, 1.0)))
    else:
        T = 186.0 + 0.0025 * (h - 86000.0)
        p = 0.3734 * math.exp(-(h - 86000.0) / 7200.0)

    rho = p / (R_AIR * T)
    a = math.sqrt(GAMMA_AIR * R_AIR * T)
    return {"T": T, "p": p, "rho": rho, "a": a}


def circular_orbit(altitude_m: float) -> Dict[str, float]:
    r = R_EARTH + altitude_m
    v = math.sqrt(MU_EARTH / r)
    period = 2 * math.pi * math.sqrt(r**3 / MU_EARTH)
    return {"r": r, "v": v, "period": period}


def deorbit_delta_v(orbit_altitude_m: float, perigee_altitude_m: float) -> Dict[str, float]:
    ra = R_EARTH + orbit_altitude_m
    rp = R_EARTH + perigee_altitude_m
    at = 0.5 * (ra + rp)
    vc = math.sqrt(MU_EARTH / ra)
    va = math.sqrt(MU_EARTH * (2 / ra - 1 / at))
    vp = math.sqrt(MU_EARTH * (2 / rp - 1 / at))
    return {"ra": ra, "rp": rp, "a_transfer": at, "v_circ": vc, "v_apogee": va, "delta_v": vc - va, "v_perigee": vp}


def sutton_graves(rho: float, v: float, rn: float) -> float:
    return 1.83e-4 * math.sqrt(max(rho, 1e-15) / max(rn, 1e-6)) * v**3 * 1e4


def plasma_frequency(ne_m3: float) -> float:
    return 8980.0 * math.sqrt(max(ne_m3, 0.0) / 1e6)


def electron_density_from_ionization(ion_fraction: float, rho: float) -> float:
    return max(0.0, ion_fraction) * max(0.0, rho) / M_AIR
