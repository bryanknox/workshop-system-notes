# Humpback Filters submodule

Module: [VCF](vcf-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#humpback-filters)

Humpback Filters has two analog filters in the style of the 1970s. Each filter has a lowpass output and an output that you switch between bandpass and highpass. Philip Goulding of God's Box designed the circuit. God's Box also makes the [Humpback](https://godsbox.co.uk/humpback.html) Eurorack module, a 2-pole state variable filter.

![Humpback Filters submodule, with callouts for the Cutoff knobs, the Mode switches, the bandpass/highpass outputs, and the lowpass outputs](../images/vcf-humpback-filters-submodule.jpg)

## Contents

- [Components](#components)
- [Example patches](#example-patches)
- [Sources](#sources)

## Components

The two filters are in mirror positions:
- Top filter: the Cutoff knob is at the top of the panel.
- Bottom filter: the Cutoff knob is at the bottom of the panel.
- The sockets are in two rows at the center. The top row is the top filter, and the bottom row is the bottom filter.

Each filter has:

**Controls**
- Cutoff knob (no panel label), the large knob: sets the cutoff frequency.
- `FM` knob: sets the quantity of cutoff modulation from the `FM` input.
  - Fully down: no FM
- Mode switch (no panel label): selects the signal at the bandpass/highpass output.
  - Up: bandpass
  - Down: highpass
- `Res` knob: sets the resonance. More resonance makes the effect of the filter more extreme.
  - At high resonance, the filter distorts.
  - The filter can self-oscillate (unconfirmed).

**Inputs**
- `IN` input: audio.
  - Bottom filter: normalled from the bandpass/highpass output of the top filter. A cable replaces the normalled signal.
  - To mix two signals into one filter, use stackable cables or a mult.
- `FM` input: CV or audio that changes the cutoff frequency.

**Outputs**
- Bandpass/highpass output (bandpass and highpass symbols): audio. The Mode switch selects the type.
- Lowpass output (lowpass symbol): audio. It is always lowpass.

**Other**
- `TURBO RES` jumper (on the back): close it with solder to get more resonance.
- `EXTRA GRIT` jumper (on the back): close it with solder to get a more extreme sound.

The two filters share one more jumper, `VCF1-VCF2 Link` (on the back). Cut it to disconnect the top filter from the bottom filter.

On the back of the PCB, the label of the bottom lowpass output is `VCF 2 BP`.

Missing values: cutoff range, `FM` input range, input and output levels.

## Example patches

- First filter patch:
  1. Patch the top square output of the [SineSquare Oscillators](vco-sine-square-submodule.md) to the top `IN` input.
  2. Patch the top lowpass output to [Mix](mix-mix-submodule.md) input 1.
  3. Turn the top `FM` and `Res` knobs fully down.
  4. Turn the Cutoff knob and the Frequency knob. Then slowly turn up `Res`.
- Filter FM: from the first filter patch, patch a sine output to the top `FM` input. Slowly turn up the top `FM` knob.
- MS20 dual filter: patch a signal to the top `IN` input. Set the top Mode switch to highpass (down). Patch the bottom lowpass output to Mix.

For a stereo filter patch, see [Mix](mix-mix-submodule.md#example-patches).

## Sources

- https://www.musicthing.co.uk/Workshop_Quick_Start/#humpback-filters
- https://www.musicthing.co.uk/Workshop_Quick_Start/#patching-rules
- https://www.musicthing.co.uk/Workshop_Quick_Start/#modifying-and-personalising-your-system
- https://www.musicthing.co.uk/collateral/WhatWouldSomeoneLikeMeDoWithATinyModularSynth_book.pdf
- https://www.musicthing.co.uk/images/VCF_back.JPG
- https://www.soundonsound.com/reviews/music-thing-modular-workshop-system
- https://godsbox.co.uk/humpback.html
