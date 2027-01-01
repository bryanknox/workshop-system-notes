# 4 Voltages submodule

Module: [VCF](vcf-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#4-voltages)

4 Voltages is a "Minimum Viable Keyboard": a very simple keyboard that controls other modules. It supplies four different voltages at the same time. The buttons and the knob feed a network of resistors, which makes the voltages. The voltages are not random, but they are difficult to predict.

![4 Voltages submodule, with callouts for the four outputs, the Voltage knob, and the four buttons](../images/vcf-4-voltages-submodule.jpg)

## Contents

- [Components](#components)
- [Example patches](#example-patches)
- [Sources](#sources)

## Components

The components have no text labels.

**Controls**
- Voltage knob: changes all four voltages. Some go up, and some go down.
  - Turn the knob back to get the previous voltages again.
- Buttons (four, below the knob): each button selects a different set of four voltages.
  - The last button that you press stays on (latches).
  - Press the previous button to get the previous voltages again.
  - Two or more buttons together give different voltages, but they do not latch.
  - When you turn on the power, all four buttons light up. This is normal. Press one button to latch it.
  - If no button lights up, the system has no power.

**Outputs**
- Outputs (four, above the knob): CV.
  - A voltage changes only when you turn the knob or press a button.
  - Some outputs have a wider range, or change in smaller steps, than other outputs.

**Other**
- `KEY PRESS` solder point (on the back): high when you press a button.
  - It can possibly start a slope in [Slopes](mix-slopes-submodule.md) (unconfirmed).

Missing values: output range, which outputs have the wider range, `KEY PRESS` voltage.

## Example patches

- Keyboard (unconfirmed): patch an output to the `Pitch` input of a [SineSquare Oscillator](vco-sine-square-submodule.md). Press the buttons to change the pitch. Use the knob to change all the notes.
- Change many settings with one button (unconfirmed): start with the keyboard patch. Patch two more outputs to the `FM` input of a [Humpback Filter](vcf-humpback-filters-submodule.md) and to a Slopes `CV` input.

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#4-voltages
- https://www.musicthing.co.uk/Workshop_Quick_Start/#turning-it-on
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system
- https://www.musicthing.co.uk/images/VCF_back.JPG
