# Slopes submodule

Physical module: [Mix](mix-module.md)

https://www.musicthing.co.uk/Workshop_Quick_Start/#slopes

Slopes has two voltage-controlled slopes. Use them as envelopes, LFOs, or glides.

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [Specs](#specs)
- [Alternate uses](#alternate-uses)
- [Example patches](#example-patches)
- [Calibration](#calibration)
- [Related submodules](#related-submodules)
- [Troubleshooting](#troubleshooting)
- [Background](#background)

## Components

The submodule has two slopes. Their components are in mirror positions:
- Top slope: the knob is at the top of the submodule.
- Bottom slope: the knob is at the bottom of the submodule.
- The input and output sockets of the two slopes are in a block of four at the center. The top row is the top slope (unconfirmed).

Each slope has:

Controls:
- Time knob (no panel label). The large knob.
- Shape switch (no panel label). The left switch. Each position has a shape symbol.
- `Loop` / `Blip` switch. The right switch.

Inputs:
- `CV` input
- Input (no panel label). Left column of the center block.

Outputs:
- Output (no panel label). Right column of the center block.

Other:
- LEDs (no panel label): two, between the switches
- Response traces (on the back)

Sources:
- https://www.musicthing.co.uk/images/WS-filt-slope.jpg
- https://www.musicthing.co.uk/images/slopes-looping.jpg
- https://www.musicthing.co.uk/images/WS_build_mix.jpg

## Component descriptions

| Component | Function | Range or notes |
|---|---|---|
| Time knob | Sets the time of the slope. In Falling mode, it sets the decay time. | Range: [value missing] |
| Shape switch | Selects the mode: Rise, Up/Down, or Falling | Which position selects which mode: (unconfirmed). The symbols of the top slope are straight lines. The symbols of the bottom slope are curves. |
| `Loop` / `Blip` switch | At `Loop` (up), the slope repeats and operates as an LFO. Out of `Loop`, the slope operates as an envelope generator. | `Blip` is the down position. It is possibly momentary and starts one slope (unconfirmed). |
| `CV` input | CV input that changes the time of the slope (unconfirmed) | Level: [value missing] |
| Input | Input for a pulse or a changing voltage | A short pulse starts a full slope only in Falling mode. In Rise and Up/Down, the output rises only while the pulse is on. |
| Output | CV output of the slope | Unipolar. Level: [value missing] |
| LEDs | Show the activity of the slope (unconfirmed) | The LEDs can flicker when you touch the switch. |
| Response traces | Change the response of the slope | Cut or close the traces on the back of the board. See [Background](#background). |

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#slopes
- https://www.musicthing.co.uk/Workshop_Quick_Start/#turning-it-on
- https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#understanding-switches

## Specs

- Time range: [value missing]
- Output level: [value missing]
- `CV` input range: [value missing]

## Alternate uses

- Glide or portamento: patch a changing voltage to the input. The output moves slowly to each new voltage.
- Envelope follower: Slopes can operate as a simple envelope follower.
- VCA control: patch the output to the bottom input of the [Ring Mod](vco-ring-mod-submodule.md). The Ring Mod then operates as a simple VCA.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#slopes
- https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod

## Example patches

- Envelope: patch a pulse output of the [Computer](computer-module.md) to the input. Set the shape switch to Falling. Use the Time knob to set the decay time.
- LFO: set the `Loop` / `Blip` switch to `Loop`. Use the shape switch to set the shape of the LFO.
- Modulate the time: patch a voltage from 4 Voltages to the `CV` input (unconfirmed).

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#slopes
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system

## Calibration

Slopes needs no calibration. The calibration page lists only the Computer and the SineSquare Oscillators.

Source: https://www.musicthing.co.uk/Workshop_System_Calibration/#what-do-i-need-to-calibrate

## Related submodules

- [Computer](computer-module.md): a source of pulses to start the slopes.
- [Ring Mod](vco-ring-mod-submodule.md): a Slopes output makes it operate as a VCA.
- 4 Voltages (VCF module): a source of voltages for Slopes.

## Troubleshooting

Power check. Do these steps on the top slope and on the bottom slope:
1. Set the `Loop` / `Blip` switch to `Loop`.
2. Set the Time knob to 12 o'clock.
3. Make sure that the slope loops.

| Symptom | Cause or action |
|---|---|
| Neither slope loops | The USB-C power supply gives 5V or 9V, not 15V. Try a different power supply. |
| The LEDs flicker when you touch the switch | This is normal. |
| Slopes operates very strangely | An LED is possibly installed in the wrong direction. |

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#turning-it-on
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#troubleshooting

## Background

The circuit is loosely based on the Serge VCS (Voltage Controlled Slopes). The top slope is linear. The bottom slope is exponential, so it responds faster. Cut or close the traces on the back of the board to change these responses.

Background article about the Serge VCS: https://www.timstinchcombe.co.uk/index.php?pge=vcs

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#slopes
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system
