import argparse
from .airtime import LoRaParams, lora_time_on_air_ms
from .link_budget import LinkParams, link_margin_db
from .plans import PLANS

def main():
    parser = argparse.ArgumentParser(prog="lora-toolkit")
    sub = parser.add_subparsers(dest="cmd")

    at = sub.add_parser("airtime")
    at.add_argument("--sf", type=int, required=True)
    at.add_argument("--bw", type=int, default=125)
    at.add_argument("--payload", type=int, required=True)
    at.add_argument("--cr", type=int, default=1)
    at.add_argument("--preamble", type=int, default=8)

    lb = sub.add_parser("link-budget")
    lb.add_argument("--tx-power", type=float, required=True)
    lb.add_argument("--tx-gain", type=float, default=0)
    lb.add_argument("--rx-gain", type=float, default=0)
    lb.add_argument("--freq", type=float, default=868)
    lb.add_argument("--distance-km", type=float, required=True)
    lb.add_argument("--sensitivity", type=float, default=-137)

    rp = sub.add_parser("plan")
    rp.add_argument("--region", type=str, required=True)

    args = parser.parse_args()

    if args.cmd == "airtime":
        params = LoRaParams(
            sf=args.sf,
            bw_khz=args.bw,
            payload_bytes=args.payload,
            cr=args.cr,
            preamble_len=args.preamble
        )
        toa = lora_time_on_air_ms(params)
        print(f"Time-on-Air: {toa:.2f} ms")

    elif args.cmd == "link-budget":
        params = LinkParams(
            tx_power_dbm=args.tx_power,
            tx_gain_dbi=args.tx_gain,
            rx_gain_dbi=args.rx_gain,
            frequency_mhz=args.freq,
            distance_km=args.distance_km,
            rx_sensitivity_dbm=args.sensitivity
        )
        margin = link_margin_db(params)
        print(f"Link Margin: {margin:.2f} dB")

    elif args.cmd == "plan":
        region = args.region.upper()
        plan = PLANS.get(region)
        if not plan:
            print("Unknown region")
            return
        for k, v in plan.items():
            print(f"{k}: {v}")

    else:
        parser.print_help()
