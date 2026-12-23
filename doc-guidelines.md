# Documentation guidelines

These guidelines are for the Markdown notes in this repo.

## Contents

- [Structure rules](#structure-rules)
- [Submodule notes](#submodule-notes)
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
2. The module line `Physical module: [<Module>](<module>-module.md)`.
3. The Quick Start URL with the submodule anchor, for example `https://www.musicthing.co.uk/Workshop_Quick_Start/#ring-mod`.
4. A brief description of one or two sentences. Tell what the submodule does, not how the circuit operates.
5. `## Contents`. A submodule note always has a "Contents" section, also when it has fewer than 4 `##` sections.
6. `## Components`. See [Components section](#components-section).
7. `## Component descriptions`. See [Component descriptions section](#component-descriptions-section).
8. Additional sections, only if necessary. See [Additional sections](#additional-sections).

### Components section

The "Components" section is a list of the components on the front panel. It is a quick reference, so it has only names and short tags.

1. Write each panel label exactly, in backticks, for example `FM`.
   - If you cannot confirm the panel labels, write descriptive names without backticks.
   - Then put the line "Panel labels and panel order: (unconfirmed)" at the start of the section.
2. Put the components into these groups, in this order:
   - Controls: knobs, switches, buttons, and trimmers
   - Inputs
   - Outputs
   - Other: LEDs, connectors, and components under the panel or on the back
3. In each group, list the components in panel order, from top to bottom.
4. If the descriptions have `###` headings, make each item a link to its heading.
5. If the submodule has two or more identical units, list the components one time. Write "Each <unit> has:". Then give the position of each unit, for example "Oscillator One (top)".
6. Write "input" and "output". Do not use arrows.
7. Add a tag after the name of these components:

| Component | Tag |
|---|---|
| Has no panel label | `(no panel label)`. Give it a name that tells what it is. |
| Is under the panel | `(under the panel)` |
| Is on the back | `(on the back)` |
| Is an input with a normalled connection | `(normalled from <source>)` |
| Has a position that is not confirmed | `(position unconfirmed)` |

### Component descriptions section

1. Give each component one to three sentences.
2. Tell what the component does, its signal type, and its range.
   - The signal types are audio, CV, and pulse.
   - For a knob, tell what it does at the important positions, for example "At 12 o'clock, the feedback is off."
3. Use the layout that fits the submodule:
   - A table with the columns "Component", "Function", and "Range or notes". Use a table when each description fits on one line.
   - A `###` heading for each component. Use headings when a description needs more than one line, or when other notes link to it.
4. In a `###` heading, write the kind of component after the label, for example "`FM` knob" and "`FM` input". This makes each heading and its anchor unique.
5. Describe identical components one time, for example "`FM` input (both oscillators)".

### Additional sections

Use only the sections that apply to the submodule. Use these headings, in this order:

| Heading | Contents |
|---|---|
| `## Normalled connections` | Internal connections that operate without a patch cable |
| `## Specs` | Gain, impedance, voltage ranges, and power. Write `[value missing]` for a value that you cannot find. |
| `## Alternate uses` | Other functions, for example the Ring Mod as a VCA |
| `## Example patches` | Two or three short patches. Link to the full patch note in `Patches/`, if it exists. |
| `## Calibration` | A short summary and a link to the build and test note of the module |
| `## Related submodules` | Links to the submodules that you frequently patch with this submodule |
| `## Background` | The circuit design, the designer, and links to articles |

If a submodule needs a section that is not in the table, put it before `## Background`.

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

Physical module: [<Module>](<module>-module.md)

https://www.musicthing.co.uk/Workshop_Quick_Start/#<anchor>

<One or two sentences: what the submodule does.>

## Contents

- [Components](#components)
- [Component descriptions](#component-descriptions)
- [<Additional section>](#<anchor>)

## Components

Controls:
- [`<Label>` knob](#<anchor>)

Inputs:
- [`<Label>` input](#<anchor>) (normalled from <source>)

Outputs:
- [`<Label>` output](#<anchor>)

Other:
- [<Name> connector](#<anchor>) (under the panel)

## Component descriptions

### `<Label>` knob

<One to three sentences: function, signal type, and range.>

Source: <URL>

## <Additional section>

<Content>

Source: <URL>
```

## Writing rules (STE)

Use Simplified Technical English (STE). The [technical-english skill](.claude/skills/technical-english/SKILL.md) has the rules.
The skill comes from the [jsath/simplified-technical-english](https://github.com/jsath/simplified-technical-english) repo.

Do not change quotes, panel labels, specs, code, URLs, paths, commands, or error messages. Keep them exact.

## Facts and sources

1. Write facts in your own words. Do not copy long text from a source.
2. Put the source URLs in a `Source:` or `Sources:` line at the end of the section.
3. Write `(unconfirmed)` after a fact or a guess that has no authoritative source.
4. Write `[value missing]` when a fact is missing. Do not guess.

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

### Check the links

Run this script from the repo root in Git Bash. It shows each relative link that has no target file.

```bash
git ls-files -co --exclude-standard '*.md' | while read -r f; do
  grep -oE '\]\([^)#<]+' "$f" | cut -c3- | grep -v '^http' | sort -u |
    while read -r l; do [ -e "$(dirname "$f")/$l" ] || echo "$f -> $l"; done
done
```

The script does not check web URLs, heading anchors, or template placeholders such as `<module>-module.md`.
Open the web URLs that you changed. Compare each changed anchor with its target heading.
