from app.config import TITHI_ARC, NAKSHATRA_ARC

from classical.ahargana import compute_ahargana
from classical.mean_longitudes import (
    mean_longitude, SUN_REV, MOON_REV
)
from classical.corrections import (
    true_longitude, SUN_APOGEE, SUN_MANDA,
    MOON_APOGEE, MOON_MANDA
)


def classical_positions(dt):
    D = compute_ahargana(dt)

    Ls_mean = mean_longitude(SUN_REV, D)
    Lm_mean = mean_longitude(MOON_REV, D)

    Ls_true = true_longitude(Ls_mean, SUN_APOGEE, SUN_MANDA)
    Lm_true = true_longitude(Lm_mean, MOON_APOGEE, MOON_MANDA)

    return Ls_true, Lm_true


def classical_tithi_fraction(dt):
    sun, moon = classical_positions(dt)
    diff = (moon - sun) % 360
    return diff / TITHI_ARC


def classical_tithi(dt):
    sun, moon = classical_positions(dt)
    diff = (moon - sun) % 360
    return int(diff // TITHI_ARC) + 1


def classical_nakshatra(dt):
    _, moon = classical_positions(dt)
    return int(moon // NAKSHATRA_ARC) + 1
