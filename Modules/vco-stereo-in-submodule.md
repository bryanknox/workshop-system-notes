# Stereo In submodule

Physical module: [VCO](vco-module.md)

https://www.musicthing.co.uk/Workshop_Quick_Start/#stereo-in

Stereo In connects an external 3.5mm stereo audio source to the system. It boosts the signal to [modular level](../Eurorack/eurorack-signal-levels.md) and splits it into left and right mono outputs.

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [Specs](#specs)
- [Example patches](#example-patches)
- [Related submodules](#related-submodules)

## Components

The sockets have no text labels. Only the input and output arrows identify them.

Inputs:
- Stereo input (no panel label). Top left.

Outputs:
- Left output (no panel label) (position unconfirmed)
- Right output (no panel label) (position unconfirmed)

The two outputs are in the right column, at the top and the bottom.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#stereo-in
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#building-the-vco
- https://www.musicthing.co.uk/images/WS-vco-amp.jpg
- https://www.musicthing.co.uk/images/WS_VCO_Pot_Positions.jpg

## Component descriptions

| Component | Function | Range or notes |
|---|---|---|
| Stereo input | Input for a 3.5mm stereo audio source, for example a phone, a laptop, or a drum machine | The only green (stereo) socket on the VCO module. If the signal is too loud, use the volume control of the source. |
| Left output | Mono audio output of the left channel | With a mono (TS) plug in the input, the signal probably comes out of this output only (unconfirmed). |
| Right output | Mono audio output of the right channel | |

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#stereo-in
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#understanding-sockets
- https://www.musicthing.co.uk/collateral/WhatWouldSomeoneLikeMeDoWithATinyModularSynth_book.pdf
- https://schneidersladen.de/en/music-thing-modular-workshop-system-assembled-goldfinger

## Specs

Gain: [value missing].<br>
Input impedance: [value missing].

Source: https://www.musicthing.co.uk/Workshop_System_Build_Guide/

## Example patches

- Process external audio: patch an output to the Ring Mod, a Humpback Filter `IN`, the Stompbox, or a Mix input. Quick Start Patch 3 patches an external source into the Ring Mod. Stereo In can supply that source (unconfirmed).
- Stereo filter (unconfirmed): patch one output to each Humpback Filter `IN`. Patch the two filter outputs to Mix channels 1 and 2. Pan one channel left and the other channel right.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/
- https://www.musicthing.co.uk/collateral/WhatWouldSomeoneLikeMeDoWithATinyModularSynth_book.pdf

## Related submodules

- [Ring Mod](vco-ring-mod-submodule.md)
- [Stompbox](vco-stompbox-submodule.md)
- Humpback Filters (VCF module)
- [Mix](mix-mix-submodule.md)
