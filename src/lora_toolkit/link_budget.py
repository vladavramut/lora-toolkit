from dataclasses import dataclass
from .util import fspl_db

@dataclass
class LinkParams:
    tx_power_dbm: float
    tx_gain_dbi: float
    rx_gain_dbi: float
    frequency_mhz: float
    distance_km: float
    rx_sensitivity_dbm: float

def link_margin_db(params: LinkParams) -> float:
    path_loss = fspl_db(params.distance_km, params.frequency_mhz)
    rx_power = params.tx_power_dbm + params.tx_gain_dbi + params.rx_gain_dbi - path_loss
    return rx_power - params.rx_sensitivity_dbm
