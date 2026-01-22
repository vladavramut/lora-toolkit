import unittest
from lora_toolkit.airtime import LoRaParams, lora_time_on_air_ms

class TestAirtime(unittest.TestCase):
    def test_positive_airtime(self):
        params = LoRaParams(sf=9, bw_khz=125, payload_bytes=24)
        toa = lora_time_on_air_ms(params)
        self.assertGreater(toa, 0)
