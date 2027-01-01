# Stereo In submodule

Module: [VCO](vco-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#stereo-in)

Stereo In connects an external 3.5mm stereo audio source to the system. It boosts the signal to [modular level](../Eurorack/eurorack-signal-levels.md) and splits it into left and right mono outputs.

![Stereo In submodule, with callouts for the stereo input, the right output, and the left output](../images/vco-stereo-in-submodule.jpg)

## Contents

- [Components](#components)
- [Example patches](#example-patches)
- [Sources](#sources)

## Components

The sockets have no text labels. Only the input and output arrows identify them.

**Inputs**
- Stereo input (top left): audio from a 3.5mm stereo source, for example a phone, a laptop, or a drum machine.
  - The only green (stereo) socket on the VCO module
  - If the signal is too loud, use the volume control of the source.

**Outputs** (right column)
- Right output (top): mono audio of the right channel.
- Left output (bottom): mono audio of the left channel.
  - With a mono (TS) plug in the input, the signal probably comes out of this output only (unconfirmed).

Missing values: gain, input impedance.

## Example patches

- Process external audio: patch an output to the [Ring Mod](vco-ring-mod-submodule.md), a [Humpback Filter](vcf-humpback-filters-submodule.md) `IN`, the [Stompbox](vco-stompbox-submodule.md), or a [Mix](mix-mix-submodule.md) input. Quick Start Patch 3 patches an external source into the Ring Mod. Stereo In can supply that source.
- Stereo filter (unconfirmed): patch one output to each Humpback Filter `IN`. Patch the two filter outputs to Mix channels 1 and 2. Pan one channel left and the other channel right.

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/
- https://www.musicthing.co.uk/Workshop_Quick_Start/#stereo-in
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#building-the-vco
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#understanding-sockets
- https://www.musicthing.co.uk/collateral/WhatWouldSomeoneLikeMeDoWithATinyModularSynth_book.pdf
- https://schneidersladen.de/en/music-thing-modular-workshop-system-assembled-goldfinger
- https://www.musicthing.co.uk/images/WS-vco-amp.jpg
- https://www.musicthing.co.uk/images/WS_VCO_Pot_Positions.jpg
- The printed labels on the back of the VCO PCB, Rev 1.0.1
