# Computer LEDs

Module: [Computer](../Modules/computer-module.md)

The Computer has six LEDs in two columns of three. The LEDs have no fixed function. Each program sets the function of each LED.

## Contents

- [Index numbers](#index-numbers)
- [Brightness](#brightness)
- [Examples in the ComputerCard library](#examples-in-the-computercard-library)
- [Example: Reverb+](#example-reverb)

## Index numbers

The ComputerCard library gives each LED an index number from 0 to 5:

```
0 1
2 3
4 5
```

![The six LEDs of the Computer, with the index number on each LED](../images/computer-leds.jpg)

Source: https://github.com/TomWhitwell/Workshop_Computer/tree/a4e52be01b57a4e3fc36015c7c3637f43aabdd87/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard

## Brightness

A program can set the brightness of an LED from 0 (off) to 4095 (full brightness). The library uses PWM to control the brightness. A program can also turn an LED fully on or off.

Source: https://github.com/TomWhitwell/Workshop_Computer/tree/a4e52be01b57a4e3fc36015c7c3637f43aabdd87/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard

## Examples in the ComputerCard library

Some example programs in the library use the LEDs like this:

- `card_info`: The top four LEDs show eight bits of the card ID, as four 2-bit brightness levels. The bottom two LEDs show if the card stores more than 2 MB.
- `calibrated_input`: The LED with index 5 comes on if the inputs are not calibrated.
- `normalisation_probe`: An LED comes on when a cable is in the related socket.

Source: https://github.com/TomWhitwell/Workshop_Computer/tree/a4e52be01b57a4e3fc36015c7c3637f43aabdd87/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard

## Example: Reverb+

Reverb+ (card 20) is one example of how a program can use the LEDs. Reverb+ gives each LED a fixed function. The Reverb+ page numbers the LEDs from 1 to 6.

| LED | Position | Function |
|---|---|---|
| 1 | Top left | Wet level high: the upper segment of the VU meter for the wet output |
| 2 | Top right | Input clip: shows clipping on the reverb input |
| 3 | Middle left | Wet level mid: the middle segment of the VU meter for the wet output |
| 4 | Middle right (unconfirmed) | Pulse Out 1 state: copies the activity of Pulse Out 1 |
| 5 | Bottom left | Wet level low: the lower segment of the VU meter for the wet output |
| 6 | Bottom right (unconfirmed) | Pulse Out 2 state: copies the activity of Pulse Out 2 |

The left column is a VU meter for the wet output. When the top left LED stays on, the reverb output is clipping.

Source: http://computer.musicthing.co.uk/programs/20-reverb/
