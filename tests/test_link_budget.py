import unittest
from lora_toolkit.link_budget import LinkParams, link_margin_db

class TestLinkBudget(unittest.TestCase):
    def test_margin_calculation(self):
        params = LinkParams(
            tx_power_dbm=14,
            tx_gain_dbi=0,
            rx_gain_dbi=0,
            frequency_mhz=868,
            distance_km=5,
            rx_sensitivity_dbm=-137
        )
        margin = link_margin_db(params)
        self.assertIsInstance(margin, float)
