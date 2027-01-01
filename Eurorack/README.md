# Eurorack notes

Eurorack is a format for modular synthesizers. These notes describe the format and how it applies to the Workshop System.

## Notes

1. [Eurorack power](eurorack-power.md): power cables, and the cables that fit the Workshop System.
2. [Eurorack signal levels](eurorack-signal-levels.md): audio, CV, and gate levels, and how modular level compares with line level.

## What Eurorack is

Doepfer Musikelektronik specified the format in 1995. In 1996, Doepfer released the first Eurorack system, the A-100. Many manufacturers now make Eurorack modules, and you can mix them in one case.

These parts of the format are common to all modules:

- **Height**: 3U. The front panel is 128.5 mm high.
- **Width**: measured in HP. 1 HP is 5.08 mm (0.2 inches).
- **Power**: +12V and -12V from a shared supply in the case. Some modules also use +5V.
- **Patch cables**: mono, with 3.5 mm plugs. They carry audio, CV, and gate signals between modules.

More information:

- [Eurorack on Wikipedia](https://en.wikipedia.org/wiki/Eurorack): an overview of the format and its history.
- [Doepfer A-100 mechanical details](https://www.doepfer.de/a100_man/a100m_e.htm): the panel and case dimensions.

## Eurorack and the Workshop System

The Workshop System is a complete instrument with its own case and power supply. You do not need a Eurorack case or other modules to use it. It is also compatible with Eurorack:

- **Patch cables**: it uses the same mono 3.5 mm patch cables as Eurorack. The green sockets are stereo.
- **Case**: you can remove the power supply on the back panel, and put the system in a Eurorack case. It is 42 HP wide.
- **Power**: in its own case, the system uses USB-C PD power at 15V. In a Eurorack case, it uses about 250 mA from the power supply of the case. See [Cables that fit the Workshop System](eurorack-power.md#cables-that-fit-the-workshop-system).
- **Signals**: the `L` and `R` outputs of the [Mix submodule](../Modules/mix-mix-submodule.md) are at modular level. [Stereo In](../Modules/vco-stereo-in-submodule.md) boosts external audio to modular level. See [Eurorack signal levels](eurorack-signal-levels.md#workshop-system).

Sources:
- https://en.wikipedia.org/wiki/Eurorack
- https://www.doepfer.de/a100_man/a100m_e.htm
- https://www.doepfer.de/a100_man/a100t_e.htm
- https://www.musicthing.co.uk/workshopsystem/
- https://www.musicthing.co.uk/Workshop_Quick_Start/

To write or change a note, see the [Documentation guidelines](../doc-guidelines.md).
