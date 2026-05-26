from nablamath.modules.orbital import OrbitalQuickSimulator
from nablamath.modules.relativity import RelativityBasics


def test_orbital_quick_simulator_estimate_keys() -> None:
    result = OrbitalQuickSimulator().estimate()
    assert "orbit_velocity" in result
    assert result["deorbit_delta_v"] > 0


def test_relativity_basics_gamma() -> None:
    gamma = RelativityBasics.lorentz_gamma(0.5)
    assert 1.15 < gamma < 1.16
