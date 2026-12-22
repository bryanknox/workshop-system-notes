# Computer module

The computer module has a computer that can be used to create and change audio, CV, and pulses.

The processor is a Raspberry Pi RP2040. See [Processor](#processor).

Runs software stored on program cards.

https://www.musicthing.co.uk/Workshop_Quick_Start/#computer

Controls:
- Main knob
- X knob
- Y knob
- X switch (center: off, up: momentary on, down: on)
- Program card button
- Under-knob button (behind the main knob)

Patch sockets:
- CV/Audio 1 input
- CV/Audio 2 input
- CV/Audio 1 output
- CV/Audio 2 output
- CV 1 input
- CV 2 input
- CV 1 output
- CV 2 output
- Pulse 1 input
- Pulse 2 input
- Pulse 1 output
- Pulse 2 output

Other:
- USB C socket
- Program card socket
- LEDs (see [LEDs](#leds))

Build and test notes for the module: [computer-module-tests.md](computer-module-tests.md)

## Contents

- [Program cards and the program card socket](#program-cards-and-the-program-card-socket)
- [USB C socket](#usb-c-socket)
- [Write a program to a program card](#write-a-program-to-a-program-card)
- [LEDs](#leds)
- [Processor](#processor)

## Program cards and the program card socket

Program cards are the tiny memory cards that hold the Computer's programs. A program is a `.uf2` firmware file.

> **Caution:** Program cards are NOT Micro SD cards. They are the same size, but they are electronically different.

- A program card stores 2 MB or 16 MB.
- The program card is the Computer's flash memory (unconfirmed). The 264 kB of RAM is inside the RP2040. See [Processor](#processor).

Source: https://www.musicthing.co.uk/Computer_Program_Cards/

## USB C socket

The USB C socket on the front panel is a data socket. It connects the Computer to a laptop or to other USB devices.

### Power

The Computer cannot get power from the front USB C socket. The Workshop System gets power from the USB C PD socket on the back of the case.

The front USB C socket can supply power to USB devices, but only about 100 mA.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/
- https://www.musicthing.co.uk/Computer_Program_Cards/

### The Computer as a USB device

Some programs make the Computer a USB device for a laptop:

- 00 Simple MIDI: "USB MIDI interface and Computer calibrator."
- 06 USB Audio & MIDI: "6-channel USB audio interface and USB MIDI device with configurable CV/gate mapping."

Some programs have a web editor that runs in a browser. These web editors use WebUSB, Web MIDI, or Web Serial.

Sources:
- https://computer.musicthing.co.uk/
- https://tomwhitwell.github.io/Workshop_Computer/programs/00-simple-midi/index.html
- https://tomwhitwell.github.io/Workshop_Computer/programs/06-usb-audio/index.html

### The Computer as a USB host

Some programs let you connect USB devices to the Computer:

- 15 MLRws: a grid controller (optional).
- 80 Blocks: a Novation Launchpad.
- 85 PlantHolder: any USB MIDI device.
- 505 Dot Dash: a USB keyboard. The program sends the typed text as Morse code.
- 538 Bootleg Radio: a USB stick with WAV files.

> These examples come from the short descriptions in the program list. Read the page for each program to get the details.

Source: https://computer.musicthing.co.uk/

### Connection problems

- Use a USB C data cable. Some USB C cables supply only power and cannot send data.
- When you connect to a laptop, turn the power off and on. Do not only push the program card button. This makes sure that the Computer connects to the laptop.

Source: https://www.musicthing.co.uk/Computer_Program_Cards/

## Write a program to a program card

Source: https://www.musicthing.co.uk/workshopsystem/program-cards/install/

There are three methods. Methods 1 and 2 copy a `.uf2` file to the Computer. Method 3 uses a web editor and does not copy a file.

### Method 1: Copy the `.uf2` file with the under-knob button

This is the "traditional" method. You download the `.uf2` file and copy it to the Computer. You must pull off the main knob to get to the under-knob button.

1. Download the `.uf2` file for the program.
2. Pull off the main knob. The under-knob button is behind it.
3. Put a program card into the program card socket.
4. Connect a USB C data cable from the front USB C socket to the laptop.
5. Turn the Workshop System off, then on.
6. Hold the under-knob button. Then push and release the program card button.
7. Make sure that a drive with the name `RPI-RP2` appears on the laptop.
8. Drag the `.uf2` file onto the `RPI-RP2` drive.

The drive closes, and the Computer has the new program.

If the drive does not appear, turn the Workshop System off and on. Then do step 6 again.

On a Mac, you can ignore a "Disk Not Ejected Properly" message.

### Method 2: Copy the `.uf2` file without the under-knob button

This method also copies a `.uf2` file, but you do not pull off the main knob. Use this method if you do not want to remove the main knob.

1. Connect a USB C data cable from the front USB C socket to the laptop.
2. Remove the program card.
3. With the socket empty, push the program card button, or turn the power off and on.
4. Put the program card in the socket. Do not push the program card button.
5. Drag the `.uf2` file onto the `RPI-RP2` drive.

### Method 3: Use the web editor

This is the "quick" method. You do not download or copy a file. The web editor writes the program to the card, and the Computer loads the program immediately.

1. Connect the front USB C socket to the laptop.
2. Open https://computer.musicthing.co.uk/ in a browser.
3. Select "Connect Workshop Computer". Then select the USB connection "RP Boot".
4. Push the program card button.
5. Put the program card in the socket. Do not push the program card button.
6. Select the green PROGRAM button.

### Method 1 or Method 2?

How the RP2040 starts (RP2040 datasheet, section 2.8.1):

- When the RP2040 starts, it tries to load a program from flash memory.
- If the SPI CS pin is held low (the "bootrom button"), the RP2040 does not load a program from flash memory.
- If the RP2040 finds no valid program after 0.5 seconds, it goes to USB device boot.
- In USB device boot, the RP2040 appears as a USB mass storage device. You can drag a UF2 file onto it.

Source: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf

Why the methods work (unconfirmed):

- Method 2 works because of the 0.5 second rule. With the socket empty, the RP2040 finds no program, so it goes to USB device boot.
- The under-knob button is the "bootrom button". In Method 1, it makes the RP2040 ignore the program card and go to USB device boot.

Possible reasons to choose Method 1 (unconfirmed):

- The program card stays in the socket. Method 2 puts a card into a Computer that is on. This is possibly not always safe.
- The under-knob button selects USB device boot on purpose. Method 2 depends on an empty socket.
- Method 1 is the usual procedure for RP2040 boards, for example the Raspberry Pi Pico.
- The [install page](https://www.musicthing.co.uk/workshopsystem/program-cards/install/) lists Method 1 first and calls it "traditional".

Possible reason to choose Method 2 (unconfirmed):

- You do not remove the main knob. The [install page](https://www.musicthing.co.uk/workshopsystem/program-cards/install/) says the knob is stiff: "it's stiff at first, gets easier quickly".

## LEDs

The Computer has six LEDs in two columns of three. The LEDs have no fixed function. Each program sets the function of each LED.

The ComputerCard library gives each LED an index number from 0 to 5:

```
0 1
2 3
4 5
```

A program can set the brightness of an LED from 0 (off) to 4095 (full brightness). The library uses PWM to control the brightness. A program can also turn an LED fully on or off.

Some example programs in the library use the LEDs like this:

- `card_info`: The top four LEDs show eight bits of the card ID, as four 2-bit brightness levels. The bottom two LEDs show if the card stores more than 2 MB.
- `calibrated_input`: The LED with index 5 comes on if the inputs are not calibrated.
- `normalisation_probe`: An LED comes on when a cable is in the related socket.

Source: https://github.com/TomWhitwell/Workshop_Computer/tree/a4e52be01b57a4e3fc36015c7c3637f43aabdd87/Demonstrations%2BHelloWorlds/PicoSDK/ComputerCard

### Example: Reverb+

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

## Processor

The Computer's processor is a Raspberry Pi RP2040.

- Cores: 2 ARM Cortex-M0+ cores
- Bit width: 32-bit
- Architecture: ARMv6-M
- Maximum clock speed: 133 MHz at the default core voltage, or 200 MHz with a 1.15 V core voltage (VREG VSEL)
- Clock speed in the Computer: [value missing]
- RAM: 264 kB of SRAM inside the chip, in six independent banks
- Flash memory: up to 16 MB of external flash memory, through a QSPI bus. Program cards store 2 MB or 16 MB.

The `RPI-RP2` drive that appears in [Method 1](#method-1-copy-the-uf2-file-with-the-under-knob-button) comes from the RP2040.

Sources:
- https://www.musicthing.co.uk/Computer_Program_Cards/
- Raspberry Pi RP2040 datasheet, release 13, build date 2026-11-19: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
