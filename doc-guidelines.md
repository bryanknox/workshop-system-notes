# Documentation guidelines

These guidelines are for the Markdown notes in this repo.

## Contents

- [Structure rules](#structure-rules)
- [Writing rules (STE)](#writing-rules-ste)
- [Facts and sources](#facts-and-sources)
- [Link rules](#link-rules)
- [Maintenance rules](#maintenance-rules)

## Structure rules

1. Give a short description of the topic first. Then give the details, or link to them.
2. Keep each note on one topic. Link between notes.
3. Use a Markdown heading for each section, so that other notes can link to it.
4. Add a "Contents" section to each note that has 4 or more `##` sections.
   - Put it after the introduction, before the first `##` section.
   - Add one link for each `##` section. Use the heading text as the link text.
5. Keep notes concise. Use tables and lists, not long paragraphs.
6. Give each notes folder a `README.md` that has:
   - Links to the notes in the folder, in reading order
   - A link to the `README.md` of each immediate subfolder
   - A link to these guidelines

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
  grep -oE '\]\([^)#]+' "$f" | cut -c3- | grep -v '^http' | sort -u |
    while read -r l; do [ -e "$(dirname "$f")/$l" ] || echo "$f -> $l"; done
done
```

The script does not check web URLs or heading anchors.
Open the web URLs that you changed. Compare each changed anchor with its target heading.
