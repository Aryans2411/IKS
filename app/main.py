from fastapi import FastAPI
from datetime import datetime, timezone
import sys
import os

sys.path.append(os.path.abspath("app"))

from modern_ephemeris.sun_moon import get_sun_moon_longitudes
from modern_ephemeris.panchang import compute_tithi, compute_nakshatra

app = FastAPI(title="Digital Panchang Engine")

@app.get("/")
def root():
    return {"status": "Digital Panchang Engine running"}

@app.get("/panchang")
def get_panchang(lat: float = 12.97, lon: float = 77.59):
    dt = datetime.now(timezone.utc)

    data = get_sun_moon_longitudes(dt, lat, lon)

    return {
        "datetime_utc": dt.isoformat(),
        "sun_longitude": data["sun_longitude"],
        "moon_longitude": data["moon_longitude"],
        "tithi": compute_tithi(data["sun_longitude"], data["moon_longitude"]),
        "nakshatra": compute_nakshatra(data["moon_longitude"])
    }
