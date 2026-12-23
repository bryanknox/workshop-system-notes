# Computer module

https://www.musicthing.co.uk/Workshop_Quick_Start/#computer

The Computer is a programmable module that makes and changes audio, CV, and pulses. It runs a program from a program card. Each program sets the function of the controls, the sockets, and the LEDs.

The Computer has no submodules.

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [Specs](#specs)
- [Cable detection](#cable-detection)
- [More about the Computer](#more-about-the-computer)

## Components

Controls:
- Main knob (no panel label). The large knob at the top.
- Under-knob button (no panel label). It is under the Main knob.
- `X` knob
- `Y` knob
- `Z` switch
- Program card button (no panel label)

Inputs:
- `CV / Audio` inputs 1 and 2
- `CV` inputs 1 and 2
- `Pulses` inputs 1 and 2

Outputs:
- `CV / Audio` outputs 1 and 2
- `CV` outputs 1 and 2
- `Pulses` outputs 1 and 2

Other:
- USB C socket
- LEDs: six, in two columns of three
- Program card socket

The sockets are in three rows of four. In each row, the two left sockets are inputs and the two right sockets are outputs. The numbers 1 and 2 go from left to right (unconfirmed).

Sources:
- https://www.musicthing.co.uk/images/900-full-nocase.jpg
- https://www.musicthing.co.uk/images/WS-vco-stomp.jpg
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/AI/WORKSHOP_COMPUTER_AI_DIRECTIVE.md

## Component descriptions

| Component | Function | Range or notes |
|---|---|---|
| Main knob | The program sets the function. | A program reads a value from 0 to 4095. Pull off the knob to get to the under-knob button. |
| Under-knob button | Makes the Computer start in USB device boot, to write a program (unconfirmed) | See [Write a program to a program card](../Articles/computer-program-cards.md#write-a-program-to-a-program-card). |
| `X` knob, `Y` knob | The program sets the function. | A program reads a value from 0 to 4095. |
| `Z` switch | Three positions: up, middle, and down. The program sets the function. | Down is momentary. The switch stays in the up and middle positions. |
| Program card button | Restarts the Computer (unconfirmed) | Some methods to write a program use it. |
| `CV / Audio` inputs | Audio or CV input | About ±6V. 12-bit values. |
| `CV / Audio` outputs | Audio or CV output | About ±6V. 12-bit DAC (MCP4822). |
| `CV` inputs | CV input | About ±6V. 12-bit values. |
| `CV` outputs | CV output | About ±6V. PWM with 19-bit precision. A program can use calibrated output voltages. |
| `Pulses` inputs | Pulse input: on or off | Threshold: [value missing] |
| `Pulses` outputs | Pulse output: on or off | About 5V when on |
| USB C socket | Data socket for a laptop or a USB device. It does not supply power to the Computer. | See [Computer USB](../Articles/computer-usb.md). |
| LEDs | The program sets the function. | Brightness from 0 to 4095. See [Computer LEDs](../Articles/computer-leds.md). |
| Program card socket | Holds the program card | Program cards are NOT Micro SD cards. See [Computer program cards](../Articles/computer-program-cards.md). |

Sources:
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/AI/WORKSHOP_COMPUTER_AI_DIRECTIVE.md
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard/README.md
- https://www.musicthing.co.uk/Computer_Program_Cards/

## Specs

### Processor

The Computer's processor is a Raspberry Pi RP2040.

- Cores: 2 ARM Cortex-M0+ cores
- Bit width: 32-bit
- Architecture: ARMv6-M
- Maximum clock speed: 133 MHz at the default core voltage, or 200 MHz with a 1.15 V core voltage (VREG VSEL)
- Clock speed in the Computer: the program sets it. The default is 125 MHz. The ComputerCard library recommends 144 MHz, or another multiple of 48 MHz, to decrease ADC noise.
- RAM: 264 kB of SRAM inside the chip, in six independent banks
- Flash memory: up to 16 MB of external flash memory, through a QSPI bus. Program cards store 2 MB or 16 MB.

Sources:
- https://www.musicthing.co.uk/Computer_Program_Cards/
- Raspberry Pi RP2040 datasheet, release 13, build date 2026-11-19: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard/README.md

### Signals

- Sample rate: 48 kHz, with the ComputerCard library
- Audio and CV range: about ±6V
- Effective resolution of the inputs: about 9 bits, because of an error in the RP2040 ADC (errata E11)
- Pulse outputs: about 5V when on

Sources:
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard/README.md
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/AI/WORKSHOP_COMPUTER_AI_DIRECTIVE.md

## Cable detection

A program can detect a cable in each of the six inputs. The Computer sends a signal on a "normalisation probe" pin and looks for it on the inputs. It cannot detect a cable in an output.

Sources:
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard/README.md
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/AI/WORKSHOP_COMPUTER_AI_DIRECTIVE.md

## More about the Computer

- [Computer program cards](../Articles/computer-program-cards.md): program cards, and how to write a program to a card
- [Computer USB](../Articles/computer-usb.md): power, USB device and USB host programs, and connection problems
- [Computer LEDs](../Articles/computer-leds.md): LED index numbers, brightness, and examples
- [Computer module tests](computer-module-tests.md): build and test notes
- The list of programs: https://computer.musicthing.co.uk/
