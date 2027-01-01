# Stompbox submodule

Module: [VCO](vco-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#stompbox)

Stompbox is a send-and-return loop for guitar pedals. It puts a pedal or an effects unit into a patch.

![Stompbox submodule, with callouts for the input and the output](../images/vco-stompbox-submodule.jpg)

## Contents

- [Components](#components)
- [Feedback with different pedals](#feedback-with-different-pedals)
- [Sources](#sources)

## Components

**Controls**
- `Blend` knob: sets the mix of the dry signal and the wet signal.
  - If the pedal has a mix control, set it to fully wet.
- `Feedback` knob: an attenuverter that sends the pedal output back into the pedal input.
  - 12 o'clock: off
  - 5 o'clock and 7 o'clock: maximum

**Inputs**
- Input (no panel label) (top left): audio from the patch.
- `Return` input (bottom left, in the `Pedal` group): audio from the pedal output.

**Outputs**
- Output (no panel label) (top right): audio to the patch. The `Blend` knob sets the mix (unconfirmed).
- `Send` output (bottom right, in the `Pedal` group): audio to the pedal input.

**Other**
- Pedal power output (under the panel): supplies power to the pedal.
  - 9V, centre negative, 2.1mm connector, up to 300mA

Use 3.5mm to 6.5mm cables for `Send` and `Return`. The PCB says that pedals "flow R to L", because the output of a guitar is on the right for right-handed players.

Missing values: input and output levels.

## Feedback with different pedals

The results of feedback are unpredictable. Some examples:
- Distortion and fuzz pedals get louder and can oscillate.
- Phaser and chorus pedals can get more extreme.
- Delay pedals can self-oscillate.
- Reverb pedals can sound strange.

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#stompbox
- https://www.musicthing.co.uk/images/WS-vco-stomp.jpg
- https://www.musicthing.co.uk/images/WS_VCO_Pot_Positions.jpg
