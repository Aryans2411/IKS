import math

# --- Classical constants (Siddhantic style approximations) ---

# Sun parameters (Surya Siddhanta style)
SUN_APOGEE = 77.0        # degrees
SUN_MANDA = 2.0          # mean anomaly equivalent (approx)

# Moon parameters (simplified siddhantic values)
MOON_APOGEE = 83.0       # degrees
MOON_MANDA = 6.0         # stronger epicycle (Moon moves faster)


# Normalize any angle to 0–360
def normalize(angle):
    return angle % 360


# Manda correction (equation of center)
def manda_correction(mean_lon, apogee, manda):
    """
    Classical manda correction:
        manda_arg = mean_longitude - apogee
        manda_eq  = asin( sin(manda_arg) * sin(manda) )

    Returns the correction (to be subtracted for true longitude)
    """

    # Argument of anomaly (radians)
    arg = math.radians(normalize(mean_lon - apogee))

    # Equation of center in degrees
    eq = math.degrees(
        math.asin(
            math.sin(arg) * math.sin(math.radians(manda))
        )
    )

    return eq


# Compute true longitude (after correction)
def true_longitude(mean_lon, apogee, manda):
    """
    True longitude = mean_longitude - manda_correction
    """
    corrected = mean_lon - manda_correction(mean_lon, apogee, manda)
    return normalize(corrected)
