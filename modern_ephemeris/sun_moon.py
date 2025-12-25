import swisseph as swe
from datetime import datetime
import pytz

def get_sun_moon_longitudes(dt, latitude, longitude):
    swe.set_sid_mode(swe.SIDM_LAHIRI)

    jd = swe.julday(
        dt.year, dt.month, dt.day,
        dt.hour + dt.minute / 60 + dt.second / 3600
    )

    sun = swe.calc_ut(jd, swe.SUN)[0][0]
    moon = swe.calc_ut(jd, swe.MOON)[0][0]

    return {
        "julian_day": jd,
        "sun_longitude": sun,
        "moon_longitude": moon
    }
