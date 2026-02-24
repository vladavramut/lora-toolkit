# LoRa Toolkit

Physics-first utilities for LoRa / LPWAN systems analysis.

This toolkit provides small, auditable reference implementations for:

- LoRa Time-on-Air calculation  
- Link budget estimation  
- Regional duty-cycle constraints  
- Frequency plan sanity checks  

It is designed for engineers, not marketers.

---

## Features

- Time-on-Air calculator (Semtech reference formula)  
- Friis-based link budget model  
- EU868 / US915 / AU915 reference plans  
- CLI interface  
- Zero external dependencies  

---

## Install

```bash
pip install -e .
```

---

## Usage

### Time-on-Air

```bash
lora-toolkit airtime --sf 9 --bw 125 --payload 24
```

### Link Budget

```bash
lora-toolkit link-budget --tx-power 14 --distance-km 5
```

### Region Info

```bash
lora-toolkit plan --region EU868
```

---

## Example Output

```text
$ lora-toolkit airtime --sf 9 --bw 125 --payload 24
Time-on-Air: 123.45 ms

$ lora-toolkit link-budget --tx-power 14 --distance-km 5
Link Margin: 12.31 dB

$ lora-toolkit plan --region EU868
max_eirp_dbm: 14
duty_cycle: 0.01
uplink_channels_mhz: [868.1, 868.3, 868.5]
```

---

## Design Philosophy

This project is intentionally conservative and minimal.

- No optimistic propagation models  
- No marketing-driven assumptions  
- No hidden heuristics  
- Fully auditable formulas  

The goal is to provide first-order engineering intuition, not optimistic range claims.

---

## Roadmap

- Meshtastic route capacity modeling  
- Queueing congestion simulator  
- Real-world propagation profiles  
- Batch CSV calculators  
- Visualization outputs  

---

## Disclaimer

This software is for educational and analytical use only.  
It is not a regulatory compliance tool.  
Always verify with regional regulations and certified equipment.

---

## Author

Vlad Avramut  
https://vlad-avramut.com
