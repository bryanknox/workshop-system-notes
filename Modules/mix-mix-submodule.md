# Mix submodule

Module: [Mix](mix-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#mix)

Mix is a four-channel stereo mixer with two headphone amplifiers. Channels 1 and 2 have pan controls. Channels 3 and 4 are mono.

![Mix submodule, with a callout for the Volume knob](../images/mix-mix-submodule.jpg)

## Contents

- [Components](#components)
- [Alternate uses](#alternate-uses)
- [Example patches](#example-patches)
- [Sources](#sources)

## Components

**Controls**
- `1`, `2`, `3` knobs (left column, top to bottom) and `4` knob (right column, bottom): set the level of each channel.
- `Pan 1`, `Pan 2` knobs (right column, top and middle): set the position of channel 1 or 2 between left and right.
  - 12 o'clock: center
- Volume knob (no panel label), the large knob at the bottom: sets the volume of the `Phones` outputs.
  - It does not change the `L` and `R` outputs.
  - Turn it down before you put on headphones.

**Inputs**
- `1`, `2` inputs (top row): audio for the channels with pan controls.
- `3`, `4` inputs (bottom row): audio for the mono channels.
  - The signal comes out of both headphone speakers.

**Outputs**
- `L` output (top row, right) and `R` output (bottom row, right): the stereo mix at [modular level](../Eurorack/eurorack-signal-levels.md).
  - Do not connect them directly to an amplifier or speakers (unconfirmed).
- `Phones` outputs (two, under the other sockets): stereo audio for headphones or a speaker.
  - The two green (stereo) sockets are identical.
  - Turn the volume knob down before you connect them. Then turn it up slowly.

Missing values: knob range, input level, `L` and `R` output level, headphone output power and impedance.

## Alternate uses

- Feedback and chaos patches: connect the `L` and `R` outputs back into the system. The volume knob does not change these outputs.

## Example patches

- First sound: patch the top sine output of the [SineSquare Oscillators](vco-sine-square-submodule.md) to the `1` input. Set the `1` knob and the `Pan 1` knob to 12 o'clock. Slowly turn up the volume knob.
- Dual filter: set the top switch of the [Humpback Filters](vcf-humpback-filters-submodule.md) to highpass. Patch the bottom lowpass output to a Mix input. This gives the MS20 dual filter setup.
- Stereo filter (unconfirmed): patch each [Stereo In](vco-stereo-in-submodule.md) output to a Humpback Filter `IN`. Patch the filter outputs to the `1` and `2` inputs. Turn `Pan 1` left and `Pan 2` right.

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#mix
- https://www.musicthing.co.uk/Workshop_Quick_Start/#making-a-sound
- https://www.musicthing.co.uk/Workshop_Quick_Start/#humpback-filters
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#understanding-sockets
- https://www.musicthing.co.uk/images/WS-filt-slope.jpg
- https://www.musicthing.co.uk/images/slopes-looping.jpg
- https://www.musicthing.co.uk/images/WS_build_mix.jpg
