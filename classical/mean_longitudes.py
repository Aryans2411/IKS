SUN_REV = 4320000
MOON_REV = 57753336
CIVIL_DAYS = 1577917828

def mean_longitude(revolutions, ahargana):
    lon = (revolutions * ahargana * 360.0) / CIVIL_DAYS
    return lon % 360
