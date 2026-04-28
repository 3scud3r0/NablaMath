from nablamath.physics import circular_orbit, standard_atmosphere


def test_standard_atmosphere_sea_level_density_positive() -> None:
    atm = standard_atmosphere(0)
    assert atm["rho"] > 1.0


def test_circular_orbit_velocity_reasonable() -> None:
    orb = circular_orbit(400_000)
    assert 7000 < orb["v"] < 8000
