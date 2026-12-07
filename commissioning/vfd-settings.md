# VFD settings — copy the MegaV's setup to this machine

Both machines run the same drive, a Huanyang HY02D223B, on the same 2.2 kW 80 mm water-cooled
spindle. The MegaV's drive is already programmed; the drive has no export or keypad-copy
function, so the way to move the settings is to read the MegaV's panel against the factory
defaults below and key whatever differs into this machine's drive.

The programming procedure (entering a PD number, viewing and changing its value) is on pages
16–17 of the manual: manufacturer-assets/Huanyang-HY02D223B-VFD-Manual.pdf.

## The walk

At the MegaV panel, bring up each parameter below and write its value in the MegaV column.
Anything that differs from the factory default is a setting that was changed. Then key those
values into this machine's drive and record them in the last column — once that column is
filled, this file is the record of how this machine's drive is programmed.

Defaults marked (model) come from the model table on manual page 22, row A02D223B — the
2.2 kW 220 V frame. The others come from each parameter's own description.

| Parameter | Name | Factory default | MegaV | This machine |
|---|---|---|---|---|
| PD000 | Parameter lock | 0 | | |
| PD001 | Source of run commands | 0 (operator) | | |
| PD002 | Source of operating frequency | 0 (operator) | | |
| PD003 | Main frequency | 0.00 Hz | | |
| PD004 | Base frequency | 50.00 Hz | | |
| PD005 | Max operating frequency | 50.00 Hz | | |
| PD006 | Intermediate frequency | 2.50 (50 Hz) / 3.0 (60 Hz) | | |
| PD007 | Min frequency | 0.50 Hz | | |
| PD008 | Max voltage | 220 V | | |
| PD009 | Intermediate voltage | 13.0 V (model) | | |
| PD010 | Min voltage | 6.5 V (model) | | |
| PD011 | Frequency lower limit | 0.00 Hz | | |
| PD014 | Accel time 1 | 10 s (model) | | |
| PD015 | Decel time 1 | 10 s (model) | | |
| PD023 | Reverse rotation select | 1 (enabled) | | |
| PD024 | STOP key select | 1 (valid) | | |
| PD025 | Starting mode | 0 (from starting frequency) | | |
| PD026 | Stopping mode | 0 (decelerating stop) | | |
| PD027 | Starting frequency | 0.5 Hz | | |
| PD028 | Stopping frequency | 0.5 Hz | | |
| PD041 | Carrier frequency | 8 = 8 kHz (model) | | |
| PD042 | Jogging frequency | 5.00 Hz | | |
| PD044 | Multi-input 1 (FOR terminal) | 02 (forward run) | | |
| PD045 | Multi-input 2 (REV terminal) | 03 (reverse run) | | |
| PD046 | Multi-input 3 (RST terminal) | 10 | | |
| PD047 | Multi-input 4 (SPH terminal) | 17 | | |
| PD048 | Multi-input 5 (SPM terminal) | 18 | | |
| PD049 | Multi-input 6 (SPL terminal) | 19 | | |
| PD050 | Multi-output 1 (DRV) | 01 (in run) | | |
| PD051 | Multi-output 2 (UPF) | 05 (set frequency reach) | | |
| PD052 | Multi-output 3 (FA/FB/FC relay) | 02 (fault indication) | | 01 (in run) — pump contactor, already settled in wiring/cabinet-power-and-grounding.md |
| PD053 | Multi-output 4 (KA/KB) | 00 (invalid) | | |
| PD070 | Analog input | 0 (0–10 V) | | |
| PD071 | Analog filtering constant | 20 | | |
| PD072 | Higher analog frequency | 50.00 Hz | | |
| PD073 | Lower analog frequency | 0.00 Hz | | |
| PD074 | Bias direction at higher frequency | 0 (positive) | | |
| PD075 | Bias direction at lower frequency | 0 (positive) | | |
| PD076 | Analog negative bias reverse | 0 (not allowed) | | |
| PD141 | Rated motor voltage | 220 V | | |
| PD142 | Rated motor current | set from nameplate | | |
| PD143 | Motor pole number | 04 | | |
| PD144 | Rated motor revolution (at 50 Hz) | 1440 | | |
| PD145 | Auto torque compensation | 2.0% | | |
| PD146 | Motor no-load current | 40% | | |
| PD147 | Motor slip compensation | 0.0 | | |
| PD150 | Auto voltage regulation | 1 (on) | | |
| PD151 | Auto energy saving | 0 (off) | | |

The groups left off the list stay at factory values unless you remember touching them on the
MegaV: accel/decel times 2–4 (PD016–PD021), DC braking (PD029–PD031), skip frequencies
(PD056–PD059), timers and counters (PD060–PD066), PLC operation (PD080–PD117), protection
levels (PD118–PD125), and the RS485 group (PD163–PD165) — speed control here is the 0–10 V
analog input, not the communication port.

## This machine's control scheme, for reference while programming

Run/stop is the controller closing FOR to DCM; speed is 0–10 V on VI against ACM; the coolant
pump contactor coil is switched by the drive's FA/FC relay with PD052 = 01. Terminal wiring is
in wiring/cabinet-power-and-grounding.md.
