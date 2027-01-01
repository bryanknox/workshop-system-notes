# Amplifier submodule

Module: [VCF](vcf-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#amplifier)

Amplifier is a preamp with a built-in contact microphone. It also operates as a distortion circuit for modular signals. It has two amplifier circuits: one from [Mikrophonie](https://www.musicthing.co.uk/Mikrophonie/) and one from [Mini Drive](https://www.musicthing.co.uk/Mini-Drive/).

![Amplifier submodule, with callouts for the Gain knob, the four LEDs, the input, and the output](../images/vcf-amplifier-submodule.jpg)

## Contents

- [Components](#components)
- [Alternate uses](#alternate-uses)
- [Sources](#sources)

## Components

**Controls**
- Gain knob (no panel label), the large knob: sets the gain.
- `Lofi` / `Mic` switch: selects the amplifier circuit.
  - `Lofi` (left): the simple transistor circuit from Mini Drive. It sounds good when you overdrive it.
  - `Mic` (right): the clean op-amp circuit from Mikrophonie, made for the contact microphone. It is often brighter.

**Inputs**
- Input (no panel label) (left): audio, for example from a dynamic microphone or from the patch.
  - Normalled from the contact microphone.
  - To connect a dynamic microphone, use a cable with a male XLR plug and a 3.5mm mono plug.

**Outputs**
- Output (no panel label) (right): the amplified audio signal.

**Other**
- LEDs (no panel label), four around the Gain knob: show the signal level.
- Contact microphone (under the panel): a piezo disk that is soldered to the back of the front panel.

Missing values: gain range, input level, output level.

## Alternate uses

- Distortion, fuzz, or overdrive: patch a signal at [modular level](../Eurorack/eurorack-signal-levels.md) to the input. Both circuits distort at this level.

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#amplifier
- https://www.musicthing.co.uk/Workshop_Quick_Start/#patch-cables
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#prepare-the-front-panel
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#understanding-switches
- The printed labels `Amp In` and `Amp Out` on the back of the VCF PCB, Rev 1.0.0
