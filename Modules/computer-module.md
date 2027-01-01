# Computer module

[Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#computer)

The Computer is a programmable module that makes and changes audio, CV, and pulses. It runs a program from a program card. Each program sets the function of the controls, the sockets, and the LEDs. The Computer has no submodules.

![Computer module, with callouts for the Main knob, the USB C socket, the LEDs, the program card socket, and the program card button](../images/computer-module.jpg)

## Contents

- [Components](#components)
- [Specs](#specs)
- [Cable detection](#cable-detection)
- [More about the Computer](#more-about-the-computer)
- [Sources](#sources)

## Components

The sockets are in three rows of four. In each row, the two left sockets are inputs and the two right sockets are outputs. The output numbers 1 and 2 go from left to right. The input numbers probably use the same order (unconfirmed).

**Controls**
- Main knob (no panel label), the large knob at the top: the program sets the function.
  - A program reads a value from 0 to 4095.
  - Pull off the knob to get to the under-knob button.
- Under-knob button (no panel label), under the Main knob: makes the Computer start in USB device boot, to write a program (unconfirmed).
  - See [Write a program to a program card](../Articles/computer-program-cards.md#write-a-program-to-a-program-card).
- `X` knob, `Y` knob: the program sets the function.
  - A program reads a value from 0 to 4095.
- `Z` switch: the program sets the function.
  - Up and center: the switch stays in position.
  - Down: momentary
- Program card button (no panel label): restarts the Computer (unconfirmed).
  - Some methods to write a program use it.

**Inputs**
- `CV / Audio` inputs 1 and 2: audio or CV.
  - About ±6V, 12-bit values
- `CV` inputs 1 and 2: CV.
  - About ±6V, 12-bit values
- `Pulses` inputs 1 and 2: pulse, on or off.

**Outputs**
- `CV / Audio` outputs 1 and 2: audio or CV.
  - About ±6V, 12-bit DAC (MCP4822)
- `CV` outputs 1 and 2: CV.
  - About ±6V, PWM with 19-bit precision
  - A program can use calibrated output voltages.
- `Pulses` outputs 1 and 2: pulse, on or off.
  - About 5V when on

**Other**
- USB C socket: data socket for a laptop or a USB device. See [Computer USB](../Articles/computer-usb.md).
  - It does not supply power to the Computer.
- LEDs, six in two columns of three: the program sets the function. See [Computer LEDs](../Articles/computer-leds.md).
  - Brightness from 0 to 4095
- Program card socket: holds the program card. See [Computer program cards](../Articles/computer-program-cards.md).
  - Program cards are NOT Micro SD cards.

Missing values: `Pulses` input threshold.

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

### Signals

- Sample rate: 48 kHz, with the ComputerCard library
- Effective resolution of the inputs: about 9 bits, because of an error in the RP2040 ADC (errata E11)

## Cable detection

A program can detect a cable in each of the six inputs. The Computer sends a signal on a "normalisation probe" pin and looks for it on the inputs. It cannot detect a cable in an output.

## More about the Computer

- [Computer program cards](../Articles/computer-program-cards.md): program cards, and how to write a program to a card
- [Computer USB](../Articles/computer-usb.md): power, USB device and USB host programs, and connection problems
- [Computer LEDs](../Articles/computer-leds.md): LED index numbers, brightness, and examples
- [Computer module tests](computer-module-tests.md): build and test notes
- The list of programs: https://computer.musicthing.co.uk/

## Sources

- https://www.musicthing.co.uk/Computer_Program_Cards/
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/AI/WORKSHOP_COMPUTER_AI_DIRECTIVE.md
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard/README.md
- Raspberry Pi RP2040 datasheet, release 13, build date 2026-11-19: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
- https://www.musicthing.co.uk/images/900-full-nocase.jpg
- https://www.musicthing.co.uk/images/WS-vco-stomp.jpg
- The printed labels on the back of the Computer PCB, Rev 1.1.0
