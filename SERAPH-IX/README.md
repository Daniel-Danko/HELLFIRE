# SERAPH-IX

RF, computing and communications platform. It runs from VOLT-IX in the field or from a mains supply indoors.

**Status:** Development, R0. Not yet validated by test.

## Main components

| Function | Part | State |
|---|---|---|
| Computer | Raspberry Pi 4B | Selected |
| Radio | HackRF One | Selected |
| Pi power board | Geekworm X735 V3.0 | Selected |
| Backup supply | UPS board L1-M-3P-D, 2 × 18650 in parallel | Bought; confirm it is the 5 V version |
| Power management module | Custom, with input fuse and 5 V overvoltage protection | Built, not tested |
| Main step-down | 12.5–18.25 V in, 5 V / 10 A out | Not selected |
| Enclosure | Pelican IM2300 | Selected |

## Power chain

```text
VOLT-IX or mains supply
        │ XT60, 12.5–18.25 V
        ▼
5 V step-down ──► display, audio, other peripherals (off during a power loss)
        │
        ▼
UPS board (2 × 18650)
        │ 5 V, 3 A maximum
        ▼
X735 V3.0, USB-C input
        │ 40-pin header
        ▼
Raspberry Pi 4B ──USB──► HackRF One
```

The UPS board keeps the Pi and HackRF running while the XT60 is moved between VOLT-IX and the mains supply. Estimated backup time is over 1.5 hours at 10 W.

### Rules

- Leave the X735 DC jack empty. It would bypass the UPS board, and the X735 must not be powered through two inputs at once.
- Leave the Pi's own USB-C port empty. The X735 powers the Pi through the header.
- Measure the UPS board output before first use. The 9 V and 12 V versions would destroy the Pi.
- Feed the UPS board through its 5V+ and 5V− pads, not micro USB.
- Use two 18650 cells of the same model, matched to within 0.05 V, and check their direction before fitting them.
- The X735 needs 4.75–5.25 V at its USB-C input under full load.
- The mains supply must output a voltage inside the 12.5–18.25 V range, for example 15 V at about 75 W.

## GPIO use

| GPIO | Use |
|---|---|
| 5, 12 | X735 shutdown and boot signals |
| 13, 16 | X735 fan control and speed |
| 20 | X735 software power-off |
| 26 | Main power sensing |

GPIO 20 is also the Pi's I2S audio input, so use a USB sound card for the microphone.

## Shutdown on power loss

The X735 does not shut the Pi down when main power fails. A small service does this after 45 minutes without main power. It has not been tested on the hardware yet.

**Sense wiring:** 5 V step-down output → 10 kΩ → GPIO 26 → 20 kΩ → GND.

**Install**, after the vendor's [X735 script](https://github.com/geekworm-com/x735-script), including its `xSoft.sh`:

```bash
cd SERAPH-IX/software/power-loss-shutdown
sudo cp power_loss_shutdown.py /usr/local/bin/
sudo cp power-loss-shutdown.service /etc/systemd/system/
sudo systemctl enable --now power-loss-shutdown
```

For a manual shutdown use `x735off`. The normal Linux command leaves the X735 powered. After a shutdown on battery, the X735 button may be needed to start again.

## Open items

- Select the 5 V step-down
- Document the power management module: position in the power chain, ratings and schematic
- Test the module, including its overvoltage cut-off, before connecting the Pi
- Reverse-polarity protection
- Test the switchover under full load; `vcgencmd get_throttled` should return `0x0`
- Shielding and filtering of the switching converters
- RF front-end, filtering and antenna system
- Display, controls and audio
