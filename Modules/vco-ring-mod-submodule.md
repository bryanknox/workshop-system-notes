# Ring Mod submodule

Module: [VCO](vco-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod)

The Ring Mod is a ring modulator. It multiplies an audio signal by a modulation signal. The circuit is a [four-quadrant multiplier](https://www.edn.com/easy-four-quadrant-multiplier-using-a-quad-op-amp/). Sebastian Azevedo designed the circuit.

![Ring Mod submodule, with callouts for the audio input, the modulation input, and the output](../images/vco-ring-mod-submodule.jpg)

## Contents

- [Components](#components)
- [Alternate uses](#alternate-uses)
- [Example patches](#example-patches)
- [Sources](#sources)

## Components

The sockets have no text labels. Only the input and output arrows identify them.

**Inputs**
- Audio input (left column, top): the audio signal.
- Modulation input (left column, bottom): the modulation signal, audio or CV.

The two inputs are normalled from the sine outputs of the top and bottom [SineSquare Oscillators](vco-sine-square-submodule.md). A cable in an input replaces the sine signal.

**Outputs**
- Output (right column, bottom): the product of the two input signals.

Missing values: input and output levels, which sine output connects to which input.

## Alternate uses

- VCA: patch a unipolar control signal to the modulation input, for example from [Slopes](mix-slopes-submodule.md). The Ring Mod then operates as a simple VCA.

## Example patches

- Ring Mod sound: turn both oscillator `FM` knobs down. Move the cable on Mix input 1 from the sine output to the Ring Mod output.
- External source: patch a phone, a laptop, or a drum machine into the Ring Mod. [Stereo In](vco-stereo-in-submodule.md) can supply the source.
- Bell sounds: use a small quantity of FM and the Ring Mod.

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-third-patch
- https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators
- https://www.musicthing.co.uk/images/WS-vco-amp.jpg
- https://www.musicthing.co.uk/images/patch3-ringmod.jpg
- The printed labels on the back of the VCO PCB, Rev 1.0.1
