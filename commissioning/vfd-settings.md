# VFD settings — how this drive is programmed

The drive is a Huanyang HY02D223B on the 2.2 kW 80 mm water-cooled spindle — the same drive and
spindle as the MegaV, and the MegaV's settings were copied over at the panel, so the two machines
are programmed alike. Everything below marked factory was left at its default; the set values are
as keyed in at this machine's panel.

The programming procedure (entering a PD number, viewing and changing its value) is on pages
16–17 of the manual: manufacturer-assets/Huanyang-HY02D223B-VFD-Manual.pdf.

| Parameter | Name | Factory default | Set to |
|---|---|---|---|
| PD000 | Parameter lock | 0 | factory |
| PD001 | Source of run commands | 0 (operator) | **1** (external terminal) |
| PD002 | Source of operating frequency | 0 (operator) | **1** (external terminal) |
| PD003 | Main frequency | 0.00 Hz | **400** |
| PD004 | Base frequency | 50.00 Hz | **400** |
| PD005 | Max operating frequency | 50.00 Hz | **400** = 24,000 rpm |
| PD006 | Intermediate frequency | 2.50 (50 Hz) / 3.0 (60 Hz) | factory |
| PD007 | Min frequency | 0.50 Hz | factory |
| PD008 | Max voltage | 220 V | factory |
| PD009 | Intermediate voltage | 13.0 V (model) | factory |
| PD010 | Min voltage | 6.5 V (model) | factory |
| PD011 | Frequency lower limit | 0.00 Hz | factory |
| PD014 | Accel time 1 | 10 s (model) | **6** |
| PD015 | Decel time 1 | 10 s (model) | **6** |
| PD023 | Reverse rotation select | 1 (enabled) | **0** (forbidden) |
| PD024 | STOP key select | 1 (valid) | factory |
| PD025 | Starting mode | 0 (from starting frequency) | factory |
| PD026 | Stopping mode | 0 (decelerating stop) | factory |
| PD027 | Starting frequency | 0.5 Hz | factory |
| PD028 | Stopping frequency | 0.5 Hz | factory |
| PD041 | Carrier frequency | 8 = 8 kHz (model) | factory |
| PD042 | Jogging frequency | 5.00 Hz | factory |
| PD044 | Multi-input 1 (FOR terminal) | 02 (forward run) | factory |
| PD045 | Multi-input 2 (REV terminal) | 03 (reverse run) | factory |
| PD046 | Multi-input 3 (RST terminal) | 10 (reset) | **14** (external timer 2 start) |
| PD047 | Multi-input 4 (SPH terminal) | 17 (high speed) | **22** (multi-speed 3) |
| PD048 | Multi-input 5 (SPM terminal) | 18 (middle speed) | **24** (ramp time 2) |
| PD049 | Multi-input 6 (SPL terminal) | 19 (low speed) | **23** (ramp time 1) |
| PD050 | Multi-output 1 (DRV) | 01 (in run) | factory |
| PD051 | Multi-output 2 (UPF) | 05 (set frequency reach) | factory |
| PD052 | Multi-output 3 (FA/FB/FC relay) | 02 (fault indication) | **01** (in run) — pump contactor |
| PD053 | Multi-output 4 (KA/KB) | 00 (invalid) | factory |
| PD070 | Analog input | 0 (0–10 V) | factory |
| PD071 | Analog filtering constant | 20 | factory |
| PD072 | Higher analog frequency | 50.00 Hz | factory |
| PD073 | Lower analog frequency | 0.00 Hz | factory |
| PD074 | Bias direction at higher frequency | 0 (positive) | factory |
| PD075 | Bias direction at lower frequency | 0 (positive) | factory |
| PD076 | Analog negative bias reverse | 0 (not allowed) | factory |
| PD141 | Rated motor voltage | 220 V | factory |
| PD142 | Rated motor current | set from nameplate | **8** A |
| PD143 | Motor pole number | 04 | **2** |
| PD144 | Rated motor revolution (at 50 Hz) | 1440 | **3000** |
| PD145 | Auto torque compensation | 2.0% | factory |
| PD146 | Motor no-load current | 40% | factory |
| PD147 | Motor slip compensation | 0.0 | factory |
| PD150 | Auto voltage regulation | 1 (on) | factory |
| PD151 | Auto energy saving | 0 (off) | factory |

Defaults marked (model) come from the model table on manual page 22, row A02D223B — the
2.2 kW 220 V frame. The others come from each parameter's own description.

The groups not in the table are at factory values: accel/decel times 2–4 (PD016–PD021),
DC braking (PD029–PD031), skip frequencies (PD056–PD059), timers and counters (PD060–PD066),
PLC operation (PD080–PD117), protection levels (PD118–PD125), and the RS485 group
(PD163–PD165) — speed control here is the 0–10 V analog input, not the communication port.

## The control scheme these settings serve

Run/stop is the controller closing FOR to DCM; speed is 0–10 V on VI against ACM; the coolant
pump contactor coil is switched by the drive's FA/FC relay with PD052 = 01. Terminal wiring is
in wiring/cabinet-power-and-grounding.md.
