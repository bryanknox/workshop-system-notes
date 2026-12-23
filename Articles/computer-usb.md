# Computer USB

Module: [Computer](../Modules/computer-module.md)

The USB C socket on the front panel of the Computer is a data socket. It connects the Computer to a laptop or to other USB devices.

## Contents

- [Power](#power)
- [The Computer as a USB device](#the-computer-as-a-usb-device)
- [The Computer as a USB host](#the-computer-as-a-usb-host)
- [Connection problems](#connection-problems)

## Power

The Computer cannot get power from the front USB C socket. The Workshop System gets power from the USB C PD socket on the back of the case.

The front USB C socket can supply power to USB devices, but only about 100 mA to 150 mA.

Sources:
- https://www.musicthing.co.uk/Workshop_Quick_Start/
- https://www.musicthing.co.uk/Computer_Program_Cards/
- https://github.com/TomWhitwell/Workshop_Computer/blob/54adbe5742e3d291930fb004ef953cddb921637a/Demonstrations%2BHelloWorlds/AI/WORKSHOP_COMPUTER_AI_DIRECTIVE.md

## The Computer as a USB device

Some programs make the Computer a USB device for a laptop:

- 00 Simple MIDI: "USB MIDI interface and Computer calibrator."
- 06 USB Audio & MIDI: "6-channel USB audio interface and USB MIDI device with configurable CV/gate mapping."

Some programs have a web editor that runs in a browser. These web editors use WebUSB, Web MIDI, or Web Serial.

Sources:
- https://computer.musicthing.co.uk/
- https://tomwhitwell.github.io/Workshop_Computer/programs/00-simple-midi/index.html
- https://tomwhitwell.github.io/Workshop_Computer/programs/06-usb-audio/index.html

## The Computer as a USB host

Some programs let you connect USB devices to the Computer:

- 15 MLRws: a grid controller (optional).
- 80 Blocks: a Novation Launchpad.
- 85 PlantHolder: any USB MIDI device.
- 505 Dot Dash: a USB keyboard. The program sends the typed text as Morse code.
- 538 Bootleg Radio: a USB stick with WAV files.

Read the page for each program to get the details.

Source: https://computer.musicthing.co.uk/

## Connection problems

- Use a USB C data cable. Some USB C cables supply only power and cannot send data.
- When you connect to a laptop, turn the power off and on. Do not only push the program card button. This makes sure that the Computer connects to the laptop.

Source: https://www.musicthing.co.uk/Computer_Program_Cards/
