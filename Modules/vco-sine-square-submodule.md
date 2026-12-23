# SineSquare Oscillators submodule

Physical module: [VCO](vco-module.md)

https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators

The SineSquare Oscillators submodule has two analog 1 volt-per-octave triangle-core oscillators. Each oscillator has a sine output and a square output.

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [Normalled connections](#normalled-connections)
- [Example patches](#example-patches)
- [Calibration](#calibration)
- [Related submodules](#related-submodules)
- [Background](#background)

## Components

The submodule has two oscillators. Their components are in mirror positions:
- Oscillator One (top): the knobs are at the top of the panel.
- Oscillator Two (bottom): the knobs are at the bottom of the panel.
- The sockets are in two rows at the center. The top row is Oscillator One (unconfirmed).

Each oscillator has:

Controls:
- Frequency knob (no panel label). The large knob.
- `Fine` knob
- `FM` knob
- Calibration trimmer (no panel label). It is in a small hole between `Fine` and `FM`.

Inputs:
- `Pitch` input
- `FM` input (normalled from the sine output of the other oscillator)

Outputs:
- Square output. The label is a square wave symbol.
- Sine output. The label is a sine wave symbol.

Sources:
- https://www.musicthing.co.uk/images/WS-vco-amp.jpg
- https://www.musicthing.co.uk/images/WS-vco-stomp.jpg
- https://www.musicthing.co.uk/images/WS_VCO_Pot_Positions.jpg

## Component descriptions

| Component | Function | Range or notes |
|---|---|---|
| Frequency knob | Sets the pitch of the oscillator | [value missing] |
| `Fine` knob | Makes small changes to the pitch (unconfirmed) | [value missing] |
| `FM` knob | Sets the quantity of frequency modulation from the `FM` input | Fully down: no FM |
| Calibration trimmer | Sets the 1 volt-per-octave tracking | A multi-turn trimmer with a small gold screw. See [Calibration](#calibration). |
| `Pitch` input | CV input that controls the pitch | 1 volt per octave |
| `FM` input | Input for the modulation signal. The `FM` knob sets its level. | Normalled. See [Normalled connections](#normalled-connections). |
| Square output | Audio output, square wave | Level: [value missing] |
| Sine output | Audio output, sine wave | Level: [value missing] |

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-first-patch

## Normalled connections

- The sine output of each oscillator connects to the `FM` input of the other oscillator.
- A cable in an `FM` input replaces the normalled signal.
- The two sine outputs also connect to the inputs of the [Ring Mod](vco-ring-mod-submodule.md). It is not known if this is a normalled connection (unconfirmed).

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system
- https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod

## Example patches

- First sound: patch the top sine output to Mix input 1. Turn the top `FM` knob fully down. Set the top Frequency knob to 12 o'clock.
- FM: from the first patch, turn up the top `FM` knob. The bottom oscillator then modulates the top oscillator.
- Bell sounds: use a small quantity of FM and the Ring Mod.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-first-patch
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-second-patch
- https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators

## Calibration

Calibrate the oscillators only for precise 1 volt-per-octave tuning, for example with the MIDI card, an external keyboard, or a sequencer.

- You need a tuner and a small flat head screwdriver.
- Calibrate the oscillators before you calibrate the Computer.
- The calibration page says that it is out of date for the October 2026 MIDI card.

> From https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators<br>
"These aren’t ultra-precise oscillators but they are temperature compensated and can be calibrated for 3-4 octaves if you have the patience."

For the build and test notes, see [VCO module tests](vco-module-tests.md#calibration).

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/#calibration
- https://www.musicthing.co.uk/Workshop_System_Calibration/#how-to-calibrate-the-sinesquare-oscillators

## Related submodules

- [Ring Mod](vco-ring-mod-submodule.md): the sine outputs connect to its inputs.
- [Mix](mix-mix-submodule.md): the first patch sends a sine output to Mix input 1.

## Background

The circuit is a triangle-core oscillator, based on synth circuits from the 1970s. The oscillators are temperature compensated. The circuit is good for FM.

Source: https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators
