# Computer module tests

Physical Module: Computer

This note answers one question: how can a builder test the Computer module without the other modules?

## Contents

- [Summary](#summary)
- [Warnings](#warnings)
- [Basic test: LEDs](#basic-test-leds)
- [Test the controls with the Turing Machine card](#test-the-controls-with-the-turing-machine-card)
- [Test the sockets with patch cables (unconfirmed)](#test-the-sockets-with-patch-cables-unconfirmed)
- [Limits](#limits)
- [Missing data](#missing-data)

## Summary

The official pages give no full test for the Computer.
The Build Guide gives one basic test. The test uses the Turing Machine card and the LEDs.
The Turing Machine card also lets you test the knobs, the switch, and some sockets.
See [Test the controls with the Turing Machine card](#test-the-controls-with-the-turing-machine-card).

## Warnings

- Do not touch a powered board with metal or with multimeter probes.
- Program cards are NOT Micro SD cards. Do not put a Micro SD card in the program card socket.

Sources:
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#troubleshooting
- https://www.musicthing.co.uk/Computer_Program_Cards/

## Basic test: LEDs

The Computer does nothing until a program card is in the socket.
The Build Guide says: "Computer doesn't do anything - no LEDs - until you put in one of the program cards. Turing card will immediately produce a pattern of LEDs".

1. Turn the Workshop System off.
2. Put the 03 Turing Machine card into the program card socket. The card comes with the kit.
3. Turn the Workshop System on. The power comes from the USB C PD socket on the back of the case.
4. Make sure that the LEDs show a pattern.

If the LEDs stay off, push the program card button (unconfirmed).

The front USB C socket does not supply power to the Computer.
See [Power](../Articles/computer-usb.md#power).

This test shows that the processor, the program card socket, and the LEDs operate (unconfirmed).

Sources:
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#troubleshooting
- https://www.musicthing.co.uk/Workshop_Quick_Start/

## Test the controls with the Turing Machine card

The Turing Machine card gives each LED a function:

| LED | Function |
|---|---|
| 1 | Channel 1 CV level |
| 2 | Channel 2 CV level |
| 3 | Channel 1 note level |
| 4 | Channel 2 note level |
| 5 | Pulse 1 activity |
| 6 | Pulse 2 activity |

The card page does not give the position of each LED.
The Reverb+ page gives the LEDs the numbers 1 to 6, from top left to bottom right, row by row.
If the Turing Machine card uses the same numbers, LEDs 5 and 6 are the bottom row (unconfirmed).

Do these steps with the Turing Machine card in the socket and no cables connected:

1. Tap the switch down several times to set a tempo.
   - Expected: LEDs 5 and 6 flash at your tempo (unconfirmed).
2. Turn the X knob. The X knob sets the loop length: 2, 3, 4, 5, 6, 8, 12, or 16 steps.
   - Expected: "The LEDs briefly indicate the selected length."
3. Turn the main knob to about 12 o'clock. This position is "Fully random".
   - Expected: LEDs 1 to 4 change at each step (unconfirmed).
4. Turn the main knob to about 5 o'clock. This position is "Locked repeating loop".
   - Expected: LEDs 1 to 4 show the same pattern again and again (unconfirmed).
5. Turn the Y knob. The Y knob sets the clock division or multiplication for Channel 2.
   - Expected: LED 6 flashes faster or slower than LED 5 (unconfirmed).

Source: https://computer.musicthing.co.uk/programs/03-turing-machine/

## Test the sockets with patch cables (unconfirmed)

The Turing Machine page does not give this procedure.
It comes from the socket functions on that page.
No test confirms it.

1. Connect a patch cable from Pulse Out 1 to Pulse In 1.
   - Pulse In 1 "replaces tap tempo and drives the main clock".
   - Expected: The card continues to run from its own clock. Tap tempo has no effect.
2. Remove the cable.
3. Connect a patch cable from CV Out 1 to CV In 1.
   - CV In 1 is "Diviply CV". It changes the divide or multiply rate for Channel 2.
   - Expected: LED 6 flashes at a different rate.

Source: https://computer.musicthing.co.uk/programs/03-turing-machine/

## Limits

These tests do not show these items:

- The signal on the Audio/CV outputs.
- The operation of the Audio/CV inputs.
- The operation of CV In 2, Pulse In 2, CV Out 2, and Pulse Out 2.
- The calibration of the inputs and outputs.

The Build Guide says "Reverb+ card is fun for testing sound in and out."
This test needs a sound source and headphones or an amplifier.
The procedure is [value missing].

The 00 Simple MIDI card is the "Computer calibrator". The calibration needs a laptop (unconfirmed).

Sources:
- https://www.musicthing.co.uk/Workshop_System_Build_Guide/#troubleshooting
- https://computer.musicthing.co.uk/

## Missing data

- Official test procedure for the Computer: [value missing]
- Default tempo of the Turing Machine card before you tap a tempo: [value missing]
- LED pattern of the Turing Machine card at start: [value missing]
- Position of each Turing Machine LED on the panel: [value missing]
- Procedure for the Reverb+ sound test: [value missing]
