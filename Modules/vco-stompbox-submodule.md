# Stompbox submodule

Physical module: [VCO](vco-module.md)

https://www.musicthing.co.uk/Workshop_Quick_Start/#stompbox

Stompbox is a send-and-return loop for guitar pedals. It puts a pedal or an effects unit into a patch.

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [Specs](#specs)
- [Feedback with different pedals](#feedback-with-different-pedals)

## Components

Controls:
- `Blend` knob
- `Feedback` knob

Inputs:
- Input (no panel label). Top left.
- `Return` input. Bottom left, in the `Pedal` group.

Outputs:
- Output (no panel label). Top right.
- `Send` output. Bottom right, in the `Pedal` group.

Other:
- Pedal power output (under the panel)

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#stompbox
- https://www.musicthing.co.uk/images/WS-vco-stomp.jpg

## Component descriptions

| Component | Function | Range or notes |
|---|---|---|
| Input | Audio input from the patch | Level: [value missing] |
| Output | Audio output to the patch. The `Blend` knob sets the mix (unconfirmed). | Level: [value missing] |
| `Blend` knob | Sets the mix of the dry signal and the wet signal | If the pedal has a mix control, set it to fully wet. |
| `Feedback` knob | An attenuverter. It sends the pedal output back into the pedal input. | 12 o'clock: off. 5 o'clock and 7 o'clock: maximum. |
| `Return` input | Audio input from the pedal output | Use a 3.5mm to 6.5mm cable. |
| `Send` output | Audio output to the pedal input | Use a 3.5mm to 6.5mm cable. |
| Pedal power output | Supplies power to the pedal | See [Specs](#specs). |

The signal goes out to the pedal from `Send` on the right, and comes back to `Return` on the left. The PCB says that pedals "flow R to L", because the output of a guitar is on the right for right-handed players.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#stompbox
- https://www.musicthing.co.uk/images/WS_VCO_Pot_Positions.jpg

## Specs

Pedal power output:
- Voltage: 9V
- Polarity: centre negative
- Connector: 2.1mm
- Current: up to 300mA

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#stompbox

## Feedback with different pedals

The results of feedback are unpredictable. Some examples:
- Distortion and fuzz pedals get louder and can oscillate.
- Phaser and chorus pedals can get more extreme.
- Delay pedals can self-oscillate.
- Reverb pedals can sound strange.

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#stompbox
