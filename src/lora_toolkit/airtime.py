import math
from dataclasses import dataclass

@dataclass
class LoRaParams:
    sf: int
    bw_khz: int
    cr: int = 1
    preamble_len: int = 8
    payload_bytes: int = 0
    crc: bool = True
    implicit_header: bool = False
    low_data_rate_opt: bool = False

def lora_time_on_air_ms(params: LoRaParams) -> float:
    sf = params.sf
    bw = params.bw_khz * 1000
    cr = params.cr
    pl = params.payload_bytes
    crc = 1 if params.crc else 0
    ih = 1 if params.implicit_header else 0
    de = 1 if params.low_data_rate_opt else 0

    tsym = (2 ** sf) / bw
    tpreamble = (params.preamble_len + 4.25) * tsym

    payload_symb_nb = 8 + max(
        math.ceil(
            (8 * pl - 4 * sf + 28 + 16 * crc - 20 * ih) /
            (4 * (sf - 2 * de))
        ) * (cr + 4),
        0
    )

    tpayload = payload_symb_nb * tsym
    return (tpreamble + tpayload) * 1000
