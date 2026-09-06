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
- [ ] RF architecture finalized
- [ ] Antenna architecture
- [ ] RF front-end
- [ ] Filtering
- [ ] RF measurement and validation

### Operator Interface
- [ ] Display
- [ ] Keyboard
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
- [ ] Power input architecture
- [ ] Protection
- [ ] DC distribution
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
- [ ] Cell selection
- [ ] Cell arrangement
- [ ] Capacity calculation

### Battery Management
- [ ] 4S BMS selection
- [ ] Cell protection
- [ ] Balancing
- [ ] Over-current protection
- [ ] Temperature monitoring

### Charging
- [ ] Charger architecture
- [ ] Charging connector
- [ ] Charge protection
- [ ] Charge-state indication

### Power Distribution
- [ ] Main output connector
- [ ] Fuse / protection architecture
- [ ] DC output stage
- [ ] SERAPH-IX interface

### Mechanical
- [x] Pelican 1300 selected
- [ ] Cell mounting
- [ ] BMS mounting
- [ ] Internal wiring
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
