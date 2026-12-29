# HELLFIRE — Project Status

**Project:** HELLFIRE  
**Program Status:** Development  
**Current Phase:** System architecture and prototype development

---

## System Overview

HELLFIRE is a modular field engineering platform composed of
interconnected hardware and software systems.

| System | Function | Status |
|---|---|---|
| SERAPH-IX | RF / computing / communications platform | 🟡 Development |
| VOLT-IX | Independent power platform | 🟡 Development |
| Antenna system (name TBD) | Adjustable multi-band antenna set | ⚪ Planned |

---

# SERAPH-IX

### Core Computing
- [x] Raspberry Pi 4B selected
- [ ] Operating system configuration
- [ ] Software architecture
- [ ] Application environment
- [ ] Network configuration

### RF / SDR
- [x] HackRF One selected
- [ ] APRS receiver — RTL-SDR Blog V4 proposed
- [ ] Two-way RoIP — handheld radio with USB audio and PTT interface
- [ ] Receiver protection during transmit
- [ ] RF architecture finalized
- [ ] Antenna architecture
- [ ] RF front-end
- [ ] Filtering
- [ ] RF measurement and validation

### Operator Interface
- [x] Display — in hand, model to be added
- [x] Keyboard — in hand, with integrated touchpad
- [ ] PTT control
- [ ] Volume control
- [ ] Rotary encoder
- [ ] Audio interface

### Audio
- [ ] Speaker
- [ ] Microphone
- [ ] Amplification
- [ ] Audio routing
- [ ] PTT integration

### Power
- [x] Power input architecture — 5 V mains supply on grid, VOLT-IX over XT60 off grid
- [x] Power management module — custom, built, not yet tested
- [ ] Protection — input fuse and 5 V overvoltage built; reverse polarity open
- [ ] DC distribution — 5 V / 10 A step-down for VOLT-IX input
- [ ] Source selection — ideal diode on each 5 V source
- [x] Pi power board — Geekworm X735 V3.0
- [x] Backup supply selection — UPS board L1-M-3P-D, 2 × 18650
- [ ] Backup supply switchover test
- [ ] Shutdown on power loss — script written, not tested on hardware
- [ ] SERAPH-IX ↔ VOLT-IX interface

### Mechanical
- [x] Pelican IM2300 selected
- [ ] Internal mounting architecture
- [ ] Electronics mounting plate
- [ ] Connector panel
- [ ] Thermal management
- [ ] Cable management
- [ ] Final enclosure layout

---

# VOLT-IX

### Energy Storage
- [x] LiFePO4 chemistry selected
- [x] Cell selection — EVE LF50K, 3.2 V, 50 Ah
- [x] Cell arrangement — 5S1P, 16 V nominal
- [x] Capacity calculation — 800 Wh nominal

### Battery Management
Designed, BMS on order. Ticked items are design decisions, not yet built or tested.

- [x] BMS selection — JK B1A8S10PR (4S–8S), 5S pack
- [x] Cell protection
- [x] Balancing
- [x] Over-current protection
- [x] Temperature monitoring
- [ ] Wired data link to SERAPH-IX — isolated RS485
- [ ] Own battery monitor to replace the JK app

### Charging
Designed, waiting for the BMS. Ticked items are design decisions, not yet built or tested.

- [x] Charger architecture — HOTA T8 Ultra
- [x] Charging connector — same XT60 as the output
- [x] Charge protection
- [x] Charge-state indication

### Power Distribution
- [x] Main output connector — one XT60, pack voltage
- [ ] Fuse / protection architecture
- [ ] DC output stage — fused pack voltage to SERAPH-IX or PD module, one at a time
- [ ] USB-C PD module, fed over XT60 — candidate: Coolgear CG-PD110DS-PCBA (65 W + 45 W)
- [ ] SERAPH-IX interface

### Mechanical
- [x] Pelican 1300 selected
- [x] Cell mounting — 3D-printed cell holder
- [ ] BMS mounting
- [x] Internal wiring — nickel-plated copper busbars; BMS still to be connected
- [ ] Service access
- [ ] Final enclosure layout

---

# Program-Level Tasks

- [ ] Define HELLFIRE system architecture
- [ ] Define subsystem interfaces
- [ ] Establish engineering naming convention
- [ ] Establish revision-control convention
- [ ] Establish BOM convention
- [ ] Establish electrical documentation standard
- [ ] Establish mechanical drawing standard
- [ ] Establish software architecture
- [ ] Establish test procedures
- [ ] Establish safety documentation

---

# Revision Status

| System | Current Revision | Status |
|---|---|---|
| HELLFIRE | R0 | Architecture |
| SERAPH-IX | R0 | Prototype development |
| VOLT-IX | R0 | Prototype development |

---

# Status Legend

- 🟢 **Operational** — tested and functioning
- 🔵 **Validated** — design completed and experimentally validated
- 🟡 **Development** — actively being designed or built
- 🟠 **Prototype** — physical prototype exists but requires validation
- 🔴 **Blocked** — development currently blocked
- ⚪ **Planned** — not yet started
