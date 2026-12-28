# VOLT-IX

Portable LiFePO4 power unit for SERAPH-IX. It also charges laptops, phones and other USB-C equipment through a PD module.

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
| USB-C PD module, fed over XT60 | Coolgear CG-PD110DS-PCBA, 65 W + 45 W | Candidate |
| Output connector | 1 × XT60, pack voltage, 12.5–18.25 V | Selected; fuse open |
| Enclosure | Pelican 1300 | Selected |

## Output interface

VOLT-IX has one XT60 output. It feeds either the PD module or SERAPH-IX, one at a time. It carries protected pack voltage (12.5–18.25 V), taken after the BMS.

| Path | Connection |
|---|---|
| USB-C equipment | VOLT-IX → XT60 → PD module → USB-C → device |
| SERAPH-IX | VOLT-IX → XT60 → SERAPH-IX → internal step-down → 5 V |

SERAPH-IX makes its own 5 V rail (10 A target) with an internal step-down module. VOLT-IX has no 5 V output for SERAPH-IX.

## Open items

- Set the BMS for 5S LiFePO4, with limits taken from the datasheet of the delivered cells
- Set and test the charger's 5S LiFePO4 profile
- Choose the fuse for the XT60 output
- Decide how the pack is charged: through the XT60 output or a separate connector
- Main fuse, wiring and reverse-polarity protection
- Load tests with temperatures logged: SERAPH-IX alone, then the PD module with both USB-C ports loaded
