# Ring Mod submodule

Physical module: [VCO](vco-module.md)

https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod

The Ring Mod is a ring modulator. It multiplies an audio signal by a modulation signal.

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [Normalled connections](#normalled-connections)
- [Alternate uses](#alternate-uses)
- [Example patches](#example-patches)
- [Related submodules](#related-submodules)
- [Background](#background)

## Components

The sockets have no text labels. Only the input and output arrows identify them.

Inputs:
- Audio input (no panel label). Left column, top.
- Modulation input (no panel label). Left column, bottom.

Outputs:
- Output (no panel label). Right column, bottom.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-third-patch
- https://www.musicthing.co.uk/images/WS-vco-amp.jpg
- https://www.musicthing.co.uk/images/patch3-ringmod.jpg

## Component descriptions

| Component | Function | Range or notes |
|---|---|---|
| Audio input | Input for the audio signal | Level: [value missing] |
| Modulation input | Input for the modulation signal | Audio or CV. Level: [value missing] |
| Output | Output of the product of the two input signals | Level: [value missing] |

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod

## Normalled connections

The sine outputs of the top and bottom [SineSquare Oscillators](vco-sine-square-submodule.md) connect to the inputs.
- Which sine output connects to which input: [value missing]
- If a cable in an input replaces the sine signal: (unconfirmed)

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod

## Alternate uses

The Ring Mod can also operate as a simple VCA. Patch a unipolar control signal to the modulation input. Slopes is one source of a unipolar control signal.

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod

## Example patches

- Ring Mod sound: turn both oscillator `FM` knobs down. Move the cable on Mix input 1 from the sine output to the Ring Mod output.
- External source: patch a phone, a laptop, or a drum machine into the Ring Mod. [Stereo In](vco-stereo-in-submodule.md) can supply the source (unconfirmed).
- Bell sounds: use a small quantity of FM and the Ring Mod.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-third-patch
- https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators

## Related submodules

- [SineSquare Oscillators](vco-sine-square-submodule.md): the sine outputs connect to the inputs.
- [Stereo In](vco-stereo-in-submodule.md): a source of external audio.
- [Slopes](mix-slopes-submodule.md): a unipolar control signal for VCA operation.

## Background

The circuit is a four-quadrant multiplier. Sebastian Azevedo designed the circuit.

The Quick Start links to this background article about the circuit: https://www.edn.com/easy-four-quadrant-multiplier-using-a-quad-op-amp/

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod
