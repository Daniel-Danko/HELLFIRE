# VOLT-IX

Portable LiFePO4 power unit for SERAPH-IX, with USB-C PD outputs for other equipment.

**Status:** Development, R0. Not yet validated by test.

## Battery pack

| Parameter | Value |
|---|---|
| Cells | 5 × EVE LF50K, 3.2 V, 50 Ah |
| Arrangement | 5S1P |
| Nominal voltage | 16.0 V |
| Voltage range | 12.5 V (2.5 V/cell) to 18.25 V (3.65 V/cell) |
| Nominal energy | 800 Wh |

This replaces the earlier 4S1P baseline (12.8 V, 640 Wh).

## Main components

| Function | Part | State |
|---|---|---|
| BMS | JK B1A8S10PR, 4S–8S, 100 A class, 1 A active balancing | Selected |
| Charger | HOTA T8 Ultra | Ordered |
| USB-C PD output | Coolgear CG-PD110DS-PCBA, 65 W + 45 W | Candidate |
| SERAPH-IX rail | 5 V, 10 A target | Converter not selected |
| Enclosure | Pelican 1300 | Selected |

## Open items

- Set the BMS for 5S LiFePO4, with limits taken from the datasheet of the delivered cells
- Set and test the charger's 5S LiFePO4 profile
- Decide where the 5 V conversion happens: in VOLT-IX or in SERAPH-IX
- Choose connectors so that charge, pack-voltage and 5 V ports cannot be cross-connected
- Main fuse, wiring and reverse-polarity protection
- Combined load test: SERAPH-IX rail and both USB-C ports, with temperatures logged
