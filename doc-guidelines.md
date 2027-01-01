# Documentation guidelines

These guidelines are for the Markdown notes in this repo.

## Contents

- [Structure rules](#structure-rules)
- [Submodule notes](#submodule-notes)
- [Images](#images)
- [Writing rules (STE)](#writing-rules-ste)
- [Facts and sources](#facts-and-sources)
- [Link rules](#link-rules)
- [Maintenance rules](#maintenance-rules)

## Structure rules

1. Give a short description of the topic first. Then give the details, or link to them.
2. Keep each note on one topic. Link between notes.
3. Use a Markdown heading for each section, so that other notes can link to it.
4. Add a "Contents" section to each note that has 4 or more `##` sections. A submodule note always has a "Contents" section.
   - Put it after the introduction, before the first `##` section.
   - Add one link for each `##` section. Use the heading text as the link text.
5. Keep notes concise. Use tables and lists, not long paragraphs.
6. Give each notes folder a `README.md` that has:
   - Links to the notes in the folder, in reading order
   - A link to the `README.md` of each immediate subfolder
   - A link to these guidelines
7. Write only about the subject of the note. Do not write about the note itself. For example, do not write about:
   - The layout or the structure of the note
   - These guidelines, or a variance from them
   - How you found, selected, or wrote the content
   - Which sources you examined, or what a source does not have

   The link to these guidelines in a folder `README.md` is the only exception.

## Submodule notes

A submodule note is a quick reference for one labeled section of the front panel. Keep it short. Move long content to a different note. See [Move content out of a submodule note](#move-content-out-of-a-submodule-note).

Submodules are very different. Use the parts below, but select the layout of each part to fit the submodule.

### Parts of a submodule note

Put the parts in this order:

1. The heading `# <Name> submodule`. Use the name from the panel label.
2. One line with a link to the module note and a link to the Quick Start section of the submodule.
3. The introduction. See [Introduction](#introduction).
4. An image of the submodule. See [Images](#images).
5. `## Contents`. A submodule note always has a "Contents" section, also when it has fewer than 4 `##` sections.
6. `## Components`. See [Components section](#components-section).
7. Additional sections, only if necessary. See [Additional sections](#additional-sections).
8. `## Sources`. List the source URLs of the full note. Write each URL one time.

Write each fact one time, in the part where the reader looks for it first.
Link to another submodule where a component or a patch first mentions it. Do not add a list of related submodules.

### Introduction

The introduction is the text between the link line and the image. It has no heading.

1. Write one to four short sentences.
2. Tell what the submodule does first.
3. Then give the background, if it is known: the circuit design, the designer, and links to articles.
4. Put a longer background in `Articles/`, and link to it.

### Components section

The "Components" section lists each component on the front panel and tells what it does.

1. Write each panel label exactly, in backticks, for example `FM`.
   - If you cannot confirm the panel labels, write descriptive names without backticks.
   - Then put the line "Panel labels and panel order: (unconfirmed)" at the start of the section.
2. Put the components into these groups, in this order. Use a bold line for each group name.
   - **Controls**: knobs, switches, buttons, and trimmers
   - **Inputs**
   - **Outputs**
   - **Other**: LEDs, connectors, and components under the panel or on the back
3. In each group, list the components in panel order, from top to bottom.
4. Write the name, the tags or the position, a colon, and the function on one line. For a socket, include the signal type: audio, CV, or pulse.
5. Put other facts in an indented list below the component:
   - Ranges and specs
   - The important positions of a knob or a switch, for example "12 o'clock: off". For a switch with three positions, write "up", "center", and "down", not "middle".
   - Normalled connections, for example "Normalled from the sine output of the other oscillator."
   - Notes about use
6. Add an indented item only if it gives a new fact. Keep each item to one line if possible.
7. If two or more components have the same function, list them on one line, for example "`3`, `4` inputs".
8. If the submodule has two or more identical units, list the components one time. Write "Each <unit> has:". Before that, give the position of each unit, for example "Oscillator One (top)".
9. Write "input" and "output". Do not use arrows.
10. If values are missing, list them one time at the end of the section, for example "Missing values: time range, output level."
11. Use a `###` heading for a component only if a different note must link to it.
12. Add a tag after the name of these components:

| Component | Tag |
|---|---|
| Has no panel label | `(no panel label)`. Give it a name that tells what it is. If no component has a label, write that one time at the start of the section. |
| Is under the panel | `(under the panel)` |
| Is on the back | `(on the back)` |
| Has a position that is not confirmed | `(position unconfirmed)` |

### Additional sections

Use only the sections that apply to the submodule. Do not add a section that has no facts, or that only tells that something does not apply.
Use these headings, in this order:

| Heading | Contents |
|---|---|
| `## Normalled connections` | Only connections that do not fit one component |
| `## Specs` | Only specs that do not fit one component |
| `## Alternate uses` | Other functions, for example the Ring Mod as a VCA |
| `## Example patches` | Two or three short patches. Link to the full patch note in `Patches/`, if it exists. |
| `## Calibration` | A short summary and a link to the build and test note of the module |

If a submodule needs a section that is not in the table, put it before `## Sources`.

### Move content out of a submodule note

Move content to a different note if it is one of these:

- A procedure with more than 5 steps
- An explanation of circuit theory, or a guess about circuit behavior
- Content that is longer than about 15 lines
- Content that two or more submodules use

Put the new note in one of these folders:

| Folder | Notes |
|---|---|
| `Articles/` | Deep dives, procedures, and circuit theory |
| `Patches/` | Full patch notes |
| `Modules/` | Build and test notes, in `<module>-module-tests.md` |

In the submodule note, write one sentence about the content and a link to the new note.
When you add the first note to a new folder, also add a `README.md` to the folder. See [Structure rules](#structure-rules), rule 6.

### Template

Copy this template to start a new submodule note. Remove the parts that do not apply.

```markdown
# <Name> submodule

Module: [<Module>](<module>-module.md) | [Quick Start](https://www.musicthing.co.uk/Workshop_Quick_Start/#<anchor>)

<Introduction: what the submodule does, then the background.>

![<Name> submodule, with callouts for <components>](../images/<module>-<submodule>-submodule.jpg)

## Contents

- [Components](#components)
- [<Additional section>](#<anchor>)
- [Sources](#sources)

## Components

**Controls**
- `<Label>` knob: <function>.
  - <Range, important position, or note>

**Inputs**
- `<Label>` input (<position>): <signal type and function>.
  - Normalled from <source>.

**Outputs**
- `<Label>` output: <signal type and function>.

**Other**
- <Name> (under the panel): <function>.

Missing values: <value>, <value>.

## <Additional section>

<Content>

## Sources

- <URL>
```

## Images

1. Put all images in `images/`, at the repo root. Use lowercase words with hyphens for the file name.
2. Give the image of a module or submodule the same file name as its note, for example `vco-ring-mod-submodule.jpg`.
3. Use Markdown image syntax and a relative link, for example `![<alt text>](../images/<name>.jpg)`.
4. Write alt text that tells what the image shows, and which components have callouts.
5. Add a callout only to a component that has no text label on the panel. Use the same name as in the note.
6. If an image has a background area around the photo, make it dark, with light text. Do not use a white background.
7. Do not show an unconfirmed fact in an image.
8. Keep the text complete. A reader who cannot see the image must get the same facts.
9. Do not put an original phone photo in the repo. It can contain a GPS position.

### Make or change an image

`full-panel.jpg`, `full-panel-no-knobs.jpg`, and `amplifier-close-up.jpg` are the base photos. A script makes the other images from them.
The script needs [uv](https://docs.astral.sh/uv/).

1. Change the crop or the callouts in [module-images.json](scripts/module-images.json). The start of [build-module-images.py](scripts/build-module-images.py) describes the data.
2. Build the image:

   ```bash
   uv run scripts/build-module-images.py vco-ring-mod-submodule
   ```

   Without a name, the script builds all images.
3. Open the image. Make sure that each callout is on the correct component.

### Remove metadata

Do this before you commit a new or changed image:

```bash
python scripts/strip-image-metadata.py
```

The [script](scripts/strip-image-metadata.py) removes GPS positions and other metadata from the JPEG and PNG images in the repo. It does not change the pixels.

## Writing rules (STE)

Use Simplified Technical English (STE). The [technical-english skill](.claude/skills/technical-english/SKILL.md) has the rules.
The skill comes from the [jsath/simplified-technical-english](https://github.com/jsath/simplified-technical-english) repo.

Do not change quotes, panel labels, specs, code, URLs, paths, commands, or error messages. Keep them exact.

## Facts and sources

1. Write facts in your own words. Do not copy long text from a source.
2. Put the source URLs in a `Source:` or `Sources:` line at the end of the section. In a submodule note, put them in the `## Sources` section.
3. Write `(unconfirmed)` after a fact or a guess that has no authoritative source.
   - A test or an observation by the repo owner on the hardware is an authoritative source. Do not write `(unconfirmed)` after a fact that it confirms.
4. Write `[value missing]` when a fact is missing. Do not guess. In a submodule note, use the "Missing values:" line of the [Components section](#components-section).

## Link rules

### Links to files in this repo

- Use relative links. From a note in `Modules/`, the repo root is `../`.
- Link to a heading with an anchor, for example `../doc-guidelines.md#link-rules`.
- Use link text that names the target, for example the note title or the file name.
- Link to a folder when the folder is the topic, for example `../Eurorack/`.

### Links to web pages

- Link to the section of the page if it has an anchor, for example `#ring-mod`.
- Do not put a token, a key, or another secret in a URL.

### Links to files in GitHub repos

Use a URL with the full 40-character commit SHA. Do not use a branch name.
A link with a SHA always shows the version that the note describes.

| Target | URL |
|---|---|
| File | `https://github.com/<org>/<repo>/blob/<sha>/<path>` |
| Folder | `https://github.com/<org>/<repo>/tree/<sha>/<path>` |

## Maintenance rules

1. Audit each changed note with the `technical-english` skill in audit mode.
2. Update the folder `README.md` when you add, rename, or remove a note.
3. Update the "Contents" section when you change a `##` heading.
4. Check the links after each change.
5. Run `python scripts/strip-image-metadata.py --check` before each commit that adds or changes an image.

### Check the links

Run this script from the repo root in Git Bash. It shows each relative link that has no target file.

```bash
git ls-files -co --exclude-standard '*.md' | while read -r f; do
  grep -oE '\]\([^)#<]+[)#]' "$f" | sed 's/^](//; s/.$//' | grep -v '^http' | sort -u |
    while read -r l; do [ -e "$(dirname "$f")/$l" ] || echo "$f -> $l"; done
done
```

The script does not check web URLs, heading anchors, or template placeholders such as `<module>-module.md`.
Open the web URLs that you changed. Compare each changed anchor with its target heading.
