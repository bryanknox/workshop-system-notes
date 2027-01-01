# Eurorack signal levels

This note describes the voltage levels of Eurorack signals and how they compare with line level.
"Modular level" is the level that modules send to each other. It is much higher than line level.
The reference for Eurorack levels is the Doepfer A-100 technical page.
The Doepfer pages use the name "A-100", not "Eurorack".

Doepfer technical details: https://www.doepfer.de/a100_man/a100t_e.htm

## Contents

- [Signal types](#signal-types)
- [Modular level and line level](#modular-level-and-line-level)
- [Connect external equipment](#connect-external-equipment)
- [Workshop System](#workshop-system)
- [Sources](#sources)

## Signal types

These levels are typical values, not fixed limits.
If a module has different levels, its own description gives them.

| Signal | Typical level | Notes |
| --- | --- | --- |
| Audio | 10Vpp (-5V to +5V) | Doepfer calls this level the A-100's "operating level". |
| CV from an LFO | 5Vpp (-2.5V to +2.5V) | Bipolar: it goes above and below 0V. |
| CV from an envelope (ADSR) | 0V to +8V | Unipolar: it stays above 0V. |
| Pitch CV | 1V/oct | An increase of 1V raises the pitch by one octave. Some VCO inputs do not use 1V/oct. |
| Gate, trigger, and clock | 0V and +5V | Rectangle-shaped pulses. |

Gate inputs read the voltage as "high" or "low":

- A voltage above about +3V is "high". For example, +5V, +8V, +10V, and +12V all work.
- A voltage below 1V is "low".
- All A-100 modules accept gate, trigger, and clock signals up to +12V.
- A signal with slow edges, for example a sine wave, does not trigger a gate input correctly.

Source: https://www.doepfer.de/a100_man/a100t_e.htm (the "Signals in the A-100" and "The Principles of Voltage Control" sections)

## Modular level and line level

Line level is the signal level between audio equipment, for example a phone, a mixer, or an audio interface.
There are two line levels: consumer and professional.

| Level | Nominal level | Peak-to-peak voltage | Used by |
| --- | --- | --- | --- |
| Consumer line level | -10 dBV | 0.894Vpp | Phones, laptops, hi-fi equipment |
| Professional line level | +4 dBu | 3.472Vpp | Mixers, audio interfaces, studio equipment |
| Modular level (audio) | [value missing] | 10Vpp | Eurorack modules |

The modular audio level is about 3 times the professional line level.
It is about 11 times the consumer line level.

Sources:
- https://en.wikipedia.org/wiki/Line_level#Nominal_levels
- https://www.doepfer.de/a100_man/a100t_e.htm

## Connect external equipment

From line level into the modular:

- Boost a line-level signal before you send it to modules.
- Doepfer says that external audio signals must be "brought up to the A-100’s operating level".
- A signal that is too quiet does not drive filters and other modules fully (unconfirmed).

From the modular into line-level equipment:

- A modular-level output can clip a line input (unconfirmed).
- Turn down the input gain of the equipment, or use an attenuator (unconfirmed).
- Do not connect a modular-level output directly to headphones (unconfirmed).

Source: https://www.doepfer.de/a100_man/a100t_e.htm (the "Signals in the A-100" section)

## Workshop System

The Workshop System has parts that change the level between line level and modular level:

| Part | Function |
| --- | --- |
| [Stereo In submodule](../Modules/vco-stereo-in-submodule.md) | Boosts an external stereo signal to modular level. If the signal is too loud, use the volume control of the source. |
| [Mix submodule](../Modules/mix-mix-submodule.md) `L`, `R` outputs | Modular-level outputs. The big volume knob does not change them. |
| [Mix submodule](../Modules/mix-mix-submodule.md) `Phones` outputs | Headphone outputs. The big volume knob sets their level. |

At modular levels, both circuits of the [Amplifier submodule](../Modules/vcf-amplifier-submodule.md) operate as distortion, fuzz, or overdrive.

The output levels of the Workshop System are [value missing].
The CV ranges of 4 Voltages and Slopes are [value missing].

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#stereo-in
- https://www.musicthing.co.uk/Workshop_Quick_Start/#mix
- https://www.musicthing.co.uk/Workshop_Quick_Start/#amplifier

## Sources

- Doepfer A-100 technical details: https://www.doepfer.de/a100_man/a100t_e.htm
- Wikipedia, "Line level" (not official Music Thing): https://en.wikipedia.org/wiki/Line_level
- Workshop Quick Start: https://www.musicthing.co.uk/Workshop_Quick_Start/
