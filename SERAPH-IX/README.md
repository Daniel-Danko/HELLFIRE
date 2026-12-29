# SERAPH-IX

RF, computing and communications platform. It scans and receives radio signals, decodes APRS and links a two-way radio to a network (RoIP). It runs from a 5 V mains supply on grid and from VOLT-IX off grid.

**Status:** Development, R0. Not yet validated by test.

## Main components

| Function | Part | State |
|---|---|---|
| Computer | Raspberry Pi 4B | Selected |
| Scanning receiver | HackRF One | Selected |
| APRS and monitoring receiver | RTL-SDR Blog V4 | Proposed |
| RoIP radio | 5 W dual-band handheld, 2 m / 70 cm, own battery | Proposed; model open |
| RoIP interface | USB audio and PTT adapter, CM119 type | Proposed; model open |
| Receiver protection | Coax relay switched by PTT, plus limiter | Proposed |
| Display | Model to be added | In hand |
| Keyboard | With integrated touchpad | In hand |
| Pi power board | Geekworm X735 V3.0 | Selected |
| Backup supply | UPS board L1-M-3P-D, 2 × 18650 in parallel | Bought; confirm it is the 5 V version |
| Power management module | Custom, with input fuse and 5 V overvoltage protection | Built, not tested |
| Mains supply | 5 V, 10 A | Selected |
| Source selection | Ideal-diode module on each 5 V source, 15 A or more | Proposed |
| Main step-down | 12.5–18.25 V in, 5 V / 10 A out | Not selected |
| Enclosure | Pelican IM2300 | Selected |

## Radio functions

| Function | Hardware | Transmits |
|---|---|---|
| Wideband scan and receive, 1 MHz to 6 GHz | HackRF One | No |
| APRS receive, 144.800 MHz, 1200 baud | RTL-SDR and Dire Wolf | No |
| Two-way RoIP | Handheld radio and USB interface | Yes |
| Test signals, shielded lab only | HackRF One, removed from the case | Yes |

A 5 W radio 1 m away puts about 20 dBm into the receiver antennas. The HackRF One limit is -5 dBm. The coax relay must disconnect both receivers before the radio starts to transmit.

## Power chain

```text
Mains supply, 5 V 10 A ───────────────────► ideal diode ─┐
                                                         ├─► 5 V bus
VOLT-IX ─XT60, 12.5–18.25 V─► step-down ──► ideal diode ─┘
 
5 V bus ─┬─► display, speaker, other peripherals (off during a power loss)
         │
         └─► UPS board (2 × 18650), 5 V, 3 A maximum
                 └─► X735 V3.0, USB-C input
                         └─► Raspberry Pi 4B
                                 └─USB─► HackRF One, RTL-SDR, RoIP interface, VOLT-IX data
```

When the mains supply is switched off, the UPS board keeps the Pi and its USB devices running until VOLT-IX is connected. Estimated backup time is over 1.5 hours at 10 W.

### Rules

- Leave the X735 DC jack empty. It would bypass the UPS board, and the X735 must not be powered through two inputs at once.
- Leave the Pi's own USB-C port empty. The X735 powers the Pi through the header.
- Measure the UPS board output before first use. The 9 V and 12 V versions would destroy the Pi.
- Feed the UPS board through its 5V+ and 5V− pads, not micro USB.
- Use two 18650 cells of the same model, matched to within 0.05 V, and check their direction before fitting them.
- The X735 needs 4.75–5.25 V at its USB-C input under full load.
- Never fit an XT60 to the 5 V mains supply. XT60 is reserved for VOLT-IX pack voltage.
- Never join the two 5 V sources directly. Each one needs its own ideal diode.

## Data link to VOLT-IX

The Pi reads the VOLT-IX battery state over RS485, through a galvanically isolated USB adapter. See the [VOLT-IX README](../VOLT-IX/README.md#data-link-to-seraph-ix) for the wiring.

To keep the Pi's own radios off, add these lines to `/boot/firmware/config.txt`. RoIP then uses Ethernet.

```text
dtoverlay=disable-wifi
dtoverlay=disable-bt
```

## GPIO use

| GPIO | Use |
|---|---|
| 5, 12 | X735 shutdown and boot signals |
| 13, 16 | X735 fan control and speed |
| 20 | X735 software power-off |
| 26 | Main power sensing |

GPIO 20 is also the Pi's I2S audio input, so all audio goes through USB.

## Shutdown on power loss

The X735 does not shut the Pi down when main power fails. A small service does this after 45 minutes without main power. It has not been tested on the hardware yet.

**Sense wiring:** 5 V bus → 10 kΩ → GPIO 26 → 20 kΩ → GND.

**Install**, after the vendor's [X735 script](https://github.com/geekworm-com/x735-script), including its `xSoft.sh`:

```bash
cd SERAPH-IX/software/power-loss-shutdown
sudo cp power_loss_shutdown.py /usr/local/bin/
sudo cp power-loss-shutdown.service /etc/systemd/system/
sudo systemctl enable --now power-loss-shutdown
```

For a manual shutdown use `x735off`. The normal Linux command leaves the X735 powered. After a shutdown on battery, the X735 button may be needed to start again.

## Open items

- Select the 5 V step-down and ideal-diode modules
- Select the RoIP radio, USB interface and software
- Design the receiver protection and its timing against PTT
- Document the power management module: position in the power chain, ratings and schematic
- Test the module, including its overvoltage cut-off, before connecting the Pi
- Reverse-polarity protection
- Test the switchover under full load; `vcgencmd get_throttled` should return `0x0`
- Shielding and filtering of the switching converters
- FM broadcast filter (88–108 MHz), band filters and dual-band 2 m / 70 cm antenna
- Display power and connection, once the model is recorded
- Controls and audio
