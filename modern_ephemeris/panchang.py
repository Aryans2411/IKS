from app.config import TITHI_ARC, NAKSHATRA_ARC


def compute_tithi(sun_lon, moon_lon):
    """
    Drik tithi based on ephemeris longitudes
    """
    diff = (moon_lon - sun_lon) % 360
    return int(diff // TITHI_ARC) + 1


def compute_nakshatra(moon_lon):
    """
    Drik Nakshatra based on sidereal Moon longitude
    """
    return int(moon_lon // NAKSHATRA_ARC) + 1
