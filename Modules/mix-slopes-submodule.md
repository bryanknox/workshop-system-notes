# Slopes submodule

Module: [Mix](mix-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#slopes)

Slopes has two voltage-controlled slopes. Use them as envelopes, LFOs, or glides. The circuit is loosely based on the [Serge VCS](https://www.timstinchcombe.co.uk/index.php?pge=vcs) (Voltage Controlled Slopes).

## Contents

- [Components](#components)
- [Alternate uses](#alternate-uses)
- [Example patches](#example-patches)
- [Troubleshooting](#troubleshooting)
- [Sources](#sources)

## Components

The two slopes are in mirror positions:
- Top slope: the knob is at the top of the submodule. The response is linear.
- Bottom slope: the knob is at the bottom of the submodule. The response is exponential, so it is faster.
- The input and output sockets are in a block of four at the center. The top row is the top slope (unconfirmed).

Each slope has:

**Controls**
- Time knob (no panel label), the large knob: sets the time of the slope.
  - In Falling mode, it sets the decay time.
- Shape switch (no panel label), the left switch: selects Rise, Up/Down, or Falling mode.
  - Each position has a shape symbol: straight lines on the top slope, curves on the bottom slope.
  - Which position selects which mode: (unconfirmed)
- `Loop` / `Blip` switch, the right switch: selects how the slope operates.
  - `Loop` (up): the slope repeats and operates as an LFO.
  - Out of `Loop`: the slope operates as an envelope generator.
  - `Blip` (down): possibly momentary, and starts one slope (unconfirmed).

**Inputs**
- `CV` input: CV that changes the time of the slope (unconfirmed).
- Input (no panel label) (center block, left column): a pulse or a changing voltage.
  - Falling: a short pulse starts a full slope.
  - Rise and Up/Down: the output rises only while the pulse is on.

**Outputs**
- Output (no panel label) (center block, right column): unipolar CV.

**Other**
- LEDs (no panel label), two between the switches: show the activity of the slope (unconfirmed).
- Response traces (on the back): cut or close them to change the linear or exponential response.

Missing values: time range, `CV` input range, output level.

## Alternate uses

- Glide or portamento: patch a changing voltage to the input. The output moves slowly to each new voltage.
- Envelope follower: Slopes can operate as a simple envelope follower.
- VCA control: patch the output to the bottom input of the [Ring Mod](vco-ring-mod-submodule.md). The Ring Mod then operates as a simple VCA.

## Example patches

- Envelope: patch a pulse output of the [Computer](computer-module.md) to the input. Set the shape switch to Falling. Use the Time knob to set the decay time.
- LFO: set the `Loop` / `Blip` switch to `Loop`. Use the shape switch to set the shape of the LFO.
- Modulate the time: patch a voltage from 4 Voltages (VCF module) to the `CV` input (unconfirmed).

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

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#slopes
- https://www.musicthing.co.uk/Workshop_Quick_Start/#turning-it-on
- https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#understanding-switches
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#troubleshooting
- https://www.musicthing.co.uk/images/WS-filt-slope.jpg
- https://www.musicthing.co.uk/images/slopes-looping.jpg
- https://www.musicthing.co.uk/images/WS_build_mix.jpg
