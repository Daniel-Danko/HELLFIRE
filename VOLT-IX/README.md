# VOLT-IX

Portable LiFePO4 power unit for SERAPH-IX. It also charges laptops, phones and other USB-C equipment through a PD module.

**Status:** Development, R0. The cells are mounted and the internal wiring is done. The BMS is on order, so nothing has been tested yet.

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
| BMS | JK B1A8S10PR, 4S–8S, 100 A class, 1 A active balancing, RS485 | On order |
| Cell connections | Nickel-plated copper busbars | Installed |
| Cell holder | 3D-printed | Installed |
| Charger | HOTA T8 Ultra | Selected |
| USB-C PD module, fed over XT60 | Coolgear CG-PD110DS-PCBA, 65 W + 45 W | Candidate |
| Output connector | 1 × XT60, pack voltage, 12.5–18.25 V | Selected; fuse open |
| Enclosure | Pelican 1300 | Selected |

## XT60 interface

VOLT-IX has one XT60 output. It feeds either the PD module or SERAPH-IX, one at a time. It carries protected pack voltage (12.5–18.25 V), taken after the BMS. The pack also charges through this connector, so it cannot charge and supply power at the same time.

| Path | Connection |
|---|---|
| USB-C equipment | VOLT-IX → XT60 → PD module → USB-C → device |
| SERAPH-IX | VOLT-IX → XT60 → SERAPH-IX → internal step-down → 5 V |

SERAPH-IX makes its own 5 V rail (10 A target) with an internal step-down module. VOLT-IX has no 5 V output for SERAPH-IX.

## Data link to SERAPH-IX

SERAPH-IX reads the battery state over a cable, so no wireless link is needed in use.

```text
BMS RS485 ─► 4-pin connector ─► shielded twisted pair ─► isolated USB-RS485 adapter ─► Raspberry Pi
```

- BMS connector P7: A on pin 3, B on pin 4, according to the JK-B1A8S-10P specification. Confirm this on the delivered board.
- The case connector is separate from the XT60 and carries A, B, signal ground and shield.
- The adapter must be galvanically isolated. The BMS disconnects the negative side of the pack, and a non-isolated data ground would bypass it.
- Fit a small fuse in the signal ground inside VOLT-IX.
- Fallback: the BMS UART port with an RS485 converter. Never connect pin 4 of that port, which carries close to pack voltage.
- The link is read-only at first. Protection stays in the BMS and does not depend on SERAPH-IX.

The BMS also has Bluetooth. Whether it can be switched off on this model is still open.

## Open items

- Connect the BMS and check every sense wire voltage before plugging it in
- Record the busbar cross-section, terminal torque and holder material
- Confirm the RS485 port, pinout and protocol on the delivered BMS
- Find out how to switch off or shield the BMS Bluetooth
- Write a battery monitor to replace the JK app
- Check the BMS settings: 5S LiFePO4, with limits from the datasheet of the delivered cells
- Test the BMS cut-offs: low voltage, over-current and temperature
- Test a full charge with the 5S LiFePO4 profile, ending at 18.25 V or below
- Choose the fuse for the XT60 output
- Keep the charge current below the rating of the XT60 fuse
- Main fuse, wiring and reverse-polarity protection
- Load tests with temperatures logged: SERAPH-IX alone, then the PD module with both USB-C ports loaded
