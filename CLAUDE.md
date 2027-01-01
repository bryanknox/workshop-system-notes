# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A Markdown knowledge base of notes about the **Music Thing Modular Workshop System**, a DIY modular audio synthesizer designed by Tom Whitwell. There is no application code, build, lint, or test tooling. The only code is two image scripts in `scripts/` (see [Images](#images)). The work here is finding information about the system, understanding it, and writing it up as notes.

## Where information comes from

Prefer these sources, roughly in this order (URLs are in [README.md](README.md)):

1. **Workshop Quick Start** (`musicthing.co.uk/Workshop_Quick_Start/`). This is the main per-submodule reference. Each submodule has an anchor, for example `#ring-mod` or `#stompbox`.
2. **Workshop System Build Guide** (`musicthing.co.uk/Workshop_System_Build_Guide/`).
3. Tom Whitwell's GitHub org (`github.com/tomwhitwell`) for schematics, firmware, and hardware sources.
4. The Workshop Notes newsletter (Substack), the Music Thing Discord, and videos (Mylar Melodies, DivKit).
5. The browser-based virtual Workshop System at `vincentmaurer.de/patch-notes/` for trying out patches.

These are personal notes that may help others. Being helpful, easy to read, and quick to reference come first. So:

- Put source URLs in a `Source:` or `Sources:` line at the end of a section. In submodule notes and the Computer note, use one `## Sources` section at the end instead. Don't attribute facts inline (for example, "Music Thing says…").
- Mark a fact or guess that has no authoritative source with `(unconfirmed)`. The repo owner's own hardware tests and observations count as an authoritative source. Don't say which sources were checked or what they lack.
- Don't present guesses about circuit behavior as fact.

## Note structure

Before you write or change a note, read [doc-guidelines.md](doc-guidelines.md).

The notes follow the physical hardware: a **module** is one of the DIY kit's four PCBs, and a **submodule** is a labeled section on the front panel. [Modules/README.md](Modules/README.md) is the index of modules and their submodules, listed left to right as they sit in the case: Computer, VCO, VCF, Mix. The VCF module holds the Amplifier, 4 Voltages, and Humpback Filters submodules. The Mix module holds the Slopes and Mix submodules.

The 4 Voltages and Humpback Filters submodules have no notes yet. Files:

- `Modules/<module>-module.md`: names the submodules as labeled on the front panel and lists each submodule's note file.
- `Modules/<module>-<submodule>-submodule.md`, for example `vco-ring-mod-submodule.md`. Follow the layout and template in [doc-guidelines.md#submodule-notes](doc-guidelines.md#submodule-notes).
- When you add a module or submodule note, update [Modules/README.md](Modules/README.md) and the parent `<module>-module.md`.

Long or complex content (procedures, circuit theory, full patches) goes in `Articles/` or `Patches/`, and the submodule note links to it. Create a folder and its `README.md` when it gets its first note.

General notes about the Eurorack format (power, sizes, and so on) go in `Eurorack/`, not in `Modules/`. [README.md](README.md) links to each one.

The Computer module is a separate, programmable product that has its own ecosystem (see the DivKit video in the README). Keep its notes clearly separated from the analog modules. It has no submodules, so `Modules/computer-module.md` uses the submodule layout for the whole panel. Name its articles `Articles/computer-<topic>.md`.

## Images

Images for the notes are in `images/`, at the repo root. Follow the image rules in [doc-guidelines.md#images](doc-guidelines.md#images).

- `uv run scripts/build-module-images.py [name ...]` makes the annotated images from the base photos. The crops and callouts are in `scripts/module-images.json`. Change that file and build again; don't edit a generated image.
- `python scripts/strip-image-metadata.py` removes metadata from the images in the repo. The repo is public, and phone photos contain GPS positions, so run it with `--check` before each commit that adds or changes an image.
- After each build, open the changed images and make sure that each callout is on the correct component.

## Writing style

Write notes in Simplified Technical English. The project skill [.claude/skills/technical-english/SKILL.md](.claude/skills/technical-english/SKILL.md) has the rules; run it in rewrite mode on each new or changed note. In short: one meaning per word, no more than 25 words in a description sentence, active voice, present tense, and no filler. Keep URLs, quotes, panel labels, and specs exact. When a fact is missing, write `[value missing]` instead of guessing. In submodule notes and the Computer note, list missing values once, on the "Missing values:" line of the Components section.

## Formatting

These rules come from `.editorconfig` and `.gitattributes`:

- LF line endings, UTF-8 without a BOM, and a final newline at the end of each file.
- Markdown files indent with 2 spaces. Don't use tabs.
- Trailing whitespace is trimmed, so use `<br>` for a hard line break instead of trailing spaces.
- `.vscode/settings.json` holds the cSpell word list. Add proper nouns there (for example, Whitwell) when a new one is flagged.
