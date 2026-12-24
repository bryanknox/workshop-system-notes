# Mix submodule

Physical module: [Mix](mix-module.md)

https://www.musicthing.co.uk/Workshop_Quick_Start/#mix

Mix is a four-channel stereo mixer with two headphone amplifiers. Channels 1 and 2 have pan controls. Channels 3 and 4 are mono.

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [Specs](#specs)
- [Alternate uses](#alternate-uses)
- [Example patches](#example-patches)
- [Related submodules](#related-submodules)

## Components

The knobs are in two columns. The left column has the `1`, `2`, and `3` knobs. The right column has the `Pan 1`, `Pan 2`, and `4` knobs.

Controls:
- `1` knob. Left column, top.
- `Pan 1` knob. Right column, top.
- `2` knob. Left column, middle.
- `Pan 2` knob. Right column, middle.
- `3` knob. Left column, bottom.
- `4` knob. Right column, bottom.
- Volume knob (no panel label). The large knob at the bottom (position unconfirmed).

Inputs:
- `1` input and `2` input. Top row.
- `3` input and `4` input. Bottom row.

Outputs:
- `L` output. Top row, right.
- `R` output. Bottom row, right.
- `Phones` outputs: two, under the input and output sockets

Sources:
- https://www.musicthing.co.uk/images/WS-filt-slope.jpg
- https://www.musicthing.co.uk/images/slopes-looping.jpg
- https://www.musicthing.co.uk/images/WS_build_mix.jpg

## Component descriptions

| Component | Function | Range or notes |
|---|---|---|
| `1`, `2`, `3`, `4` knobs | Set the level of each channel | Range: [value missing] |
| `Pan 1`, `Pan 2` knobs | Set the position of channel 1 or channel 2 between left and right | At 12 o'clock, the channel is at the center (unconfirmed). |
| Volume knob | Sets the volume of the `Phones` outputs | It does not change the `L` and `R` outputs. Turn it down before you put on headphones. |
| `1`, `2` inputs | Audio inputs of the stereo channels | The `Pan 1` and `Pan 2` knobs set their positions. |
| `3`, `4` inputs | Audio inputs of the mono channels | The signal comes out of both headphone speakers. |
| `L`, `R` outputs | [Modular-level](../Eurorack/eurorack-signal-levels.md) outputs of the stereo mix | Level: [value missing]. Do not connect them directly to an amplifier or speakers (unconfirmed). |
| `Phones` outputs | Outputs for headphones or a speaker | The two green (stereo) sockets are identical. Turn the volume knob down before you connect them. Then turn it up slowly. |

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#mix
- https://www.musicthing.co.uk/Workshop_Quick_Start/#making-a-sound
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#understanding-sockets

## Specs

- Input level: [value missing]
- `L` and `R` output level: [value missing]
- Headphone output power and impedance: [value missing]

## Alternate uses

The volume knob does not change the `L` and `R` outputs. Connect them back into the system to make feedback and chaos patches.

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#mix

## Example patches

- First sound: patch the top sine output of the [SineSquare Oscillators](vco-sine-square-submodule.md) to the `1` input. Set the `1` knob and the `Pan 1` knob to 12 o'clock. Slowly turn up the volume knob.
- Dual filter: patch the bottom output of the Humpback Filters to a Mix input. This gives the MS20 dual filter setup.
- Stereo filter (unconfirmed): patch each [Stereo In](vco-stereo-in-submodule.md) output to a Humpback Filter `IN`. Patch the filter outputs to the `1` and `2` inputs. Turn `Pan 1` left and `Pan 2` right.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#making-a-sound
- https://www.musicthing.co.uk/Workshop_Quick_Start/#humpback-filters

## Related submodules

- [SineSquare Oscillators](vco-sine-square-submodule.md): the first patch sends a sine output to the `1` input.
- Humpback Filters (VCF module): the filter outputs go to the Mix inputs.
- [Stereo In](vco-stereo-in-submodule.md): a source of external stereo audio.
