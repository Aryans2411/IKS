import swisseph as swe
from app.config import KALI_YUGA_EPOCH_JD

def compute_ahargana(dt):
    """
    Ahargana = number of civil days elapsed from the Kali Yuga epoch
    """

    jd = swe.julday(
        dt.year,
        dt.month,
        dt.day,
        dt.hour + dt.minute / 60 + dt.second / 3600
    )

    return jd - KALI_YUGA_EPOCH_JD
 