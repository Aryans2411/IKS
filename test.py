from datetime import datetime, timezone
import sys
import os

sys.path.append(os.path.abspath("app"))

from modern_ephemeris.sun_moon import get_sun_moon_longitudes
from modern_ephemeris.panchang import compute_tithi, compute_nakshatra

# Known date (IST midnight example)
dt = datetime(2024, 1, 1, 0, 0, tzinfo=timezone.utc)

data = get_sun_moon_longitudes(dt, 12.97, 77.59)

tithi = compute_tithi(data["sun_longitude"], data["moon_longitude"])
nakshatra = compute_nakshatra(data["moon_longitude"])

print("Tithi:", tithi)
print("Nakshatra:", nakshatra)
