# Computer program cards

Module: [Computer](../Modules/computer-module.md)

Program cards are the tiny memory cards that hold the Computer's programs. This note tells what a program card is and how to write a program to it.

## Program cards

A program is a `.uf2` firmware file.

> **Caution:** Program cards are NOT Micro SD cards. They are the same size, but they are electronically different.

- A program card stores 2 MB or 16 MB.
- The program card is the Computer's flash memory (unconfirmed). The 264 kB of RAM is inside the RP2040. See [Processor](../Modules/computer-module.md#processor).

Source: https://www.musicthing.co.uk/Computer_Program_Cards/

## Write a program to a program card

Source: https://www.musicthing.co.uk/workshopsystem/program-cards/install/

There are three methods. Methods 1 and 2 copy a `.uf2` file to the Computer. Method 3 uses a web editor and does not copy a file.

If the Computer does not connect to the laptop, see [Connection problems](computer-usb.md#connection-problems).

### Method 1: Copy the `.uf2` file with the under-knob button

This is the "traditional" method. You download the `.uf2` file and copy it to the Computer. You must pull off the main knob to get to the under-knob button.

![The Computer without the main knob, with a callout for the under-knob button](../images/computer-under-knob-button.jpg)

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
- In USB device boot, the RP2040 appears as a USB mass storage device. You can drag a UF2 file onto it. The `RPI-RP2` drive is this device.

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
