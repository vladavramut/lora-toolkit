PLANS = {
    "EU868": {
        "max_eirp_dbm": 14,
        "duty_cycle": 0.01,
        "uplink_channels_mhz": [868.1, 868.3, 868.5]
    },
    "US915": {
        "max_eirp_dbm": 30,
        "duty_cycle": None,
        "uplink_channels_mhz": list(range(902, 928))
    },
    "AU915": {
        "max_eirp_dbm": 30,
        "duty_cycle": None,
        "uplink_channels_mhz": list(range(915, 928))
    }
}
