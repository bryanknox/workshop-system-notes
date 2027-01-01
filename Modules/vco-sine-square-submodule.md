# SineSquare Oscillators submodule

Module: [VCO](vco-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators)

The SineSquare Oscillators submodule has two analog 1 volt-per-octave oscillators. Each oscillator has a sine output and a square output. The circuit is a triangle-core oscillator, based on synth circuits from the 1970s. It is temperature compensated and good for FM.

![SineSquare Oscillators submodule, with callouts for the Frequency knobs, the calibration trimmers, and the symbols of the square and sine outputs](../images/vco-sine-square-submodule.jpg)

## Contents

- [Components](#components)
- [Example patches](#example-patches)
- [Calibration](#calibration)
- [Sources](#sources)

## Components

The two oscillators are in mirror positions:
- Oscillator One (top): the knobs are at the top of the panel.
- Oscillator Two (bottom): the knobs are at the bottom of the panel.
- The sockets are in two rows at the center. The top row is Oscillator One, and the bottom row is Oscillator Two.

Each oscillator has:

**Controls**
- Frequency knob (no panel label), the large knob: sets the pitch.
- `Fine` knob: makes small changes to the pitch.
- `FM` knob: sets the quantity of frequency modulation from the `FM` input.
  - Fully down: no FM
- Calibration trimmer (no panel label): sets the 1 volt-per-octave tracking. See [Calibration](#calibration).
  - A multi-turn trimmer with a small gold screw, in a small hole between `Fine` and `FM`

**Inputs**
- `Pitch` input: CV that controls the pitch, 1 volt per octave.
- `FM` input: the modulation signal.
  - Normalled from the sine output of the other oscillator. A cable replaces the normalled signal.

**Outputs**
- Square output (square wave symbol): audio.
- Sine output (sine wave symbol): audio.
  - Also normalled to an input of the [Ring Mod](vco-ring-mod-submodule.md).

Missing values: Frequency knob range, `Fine` knob range, output levels.

## Example patches

- First sound: patch the top sine output to [Mix](mix-mix-submodule.md) input 1. Turn the top `FM` knob fully down. Set the top Frequency knob to 12 o'clock.
- FM: from the first patch, turn up the top `FM` knob. The bottom oscillator then modulates the top oscillator.
- Bell sounds: use a small quantity of FM and the Ring Mod.

## Calibration

Calibrate the oscillators only for precise 1 volt-per-octave tuning, for example with the MIDI card, an external keyboard, or a sequencer.

- You need a tuner and a small flat head screwdriver.
- Calibrate the oscillators before you calibrate the Computer.
- The calibration page says that it is out of date for the October 2026 MIDI card.

> From https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators<br>
"These aren’t ultra-precise oscillators but they are temperature compensated and can be calibrated for 3-4 octaves if you have the patience."

For the build and test notes, see [VCO module tests](vco-module-tests.md#calibration).

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#sinesquare-oscillators
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-first-patch
- https://www.musicthing.co.uk/Workshop_Quick_Start/#your-second-patch
- https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system
- https://www.musicthing.co.uk/Workshop_Quick_Start/#calibration
- https://www.musicthing.co.uk/Workshop_System_Calibration/#how-to-calibrate-the-sinesquare-oscillators
- https://www.musicthing.co.uk/images/WS-vco-amp.jpg
- https://www.musicthing.co.uk/images/WS-vco-stomp.jpg
- https://www.musicthing.co.uk/images/WS_VCO_Pot_Positions.jpg
- The printed labels on the back of the VCO PCB, Rev 1.0.1
