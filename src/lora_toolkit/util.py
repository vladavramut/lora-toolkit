import math

def dbm_to_mw(dbm: float) -> float:
    return 10 ** (dbm / 10.0)

def mw_to_dbm(mw: float) -> float:
    return 10 * math.log10(mw)

def fspl_db(distance_km: float, frequency_mhz: float) -> float:
    return 32.44 + 20 * math.log10(distance_km) + 20 * math.log10(frequency_mhz)
