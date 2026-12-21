# doc-guidelines.md

These are guideline for writing user-facing markdown files in this repo.

## Structure rules

1. Use progressive disclosure. Give a short description of a topic first. Then link to the details.
2. Keep each file on one topic. Link between files.
3. Link to the source files. Do not copy their content.
4. Use markdown headings for each section, so that other files can link to them.
5. Add a "Contents" section before the first heading section in a complex file. A complex file has 4 or more sections. Each item is a link to one heading. The link text is the heading text.
6. Keep the documentation concise. Use tables and lists, not long paragraphs.
7. Give each doc folder a `README.md`. The README gives the reading order, links to the other files in the folder, links to the `README.md` files of each immediate subfolder, and links to these guidelines.

## Writing rules (STE)

Use Simplified Technical English (STE) by using the `technical-english` skill in `.claude/skills/technical-english/`. The source of the skill is the
[jsath/simplified-technical-english](https://github.com/jsath/simplified-technical-english) GitHub repo.

Do not change code, URLs, header names, paths, commands, or error messages. Keep them exact.

## Link rules

### Links to files in this repo

- Use relative links. The repo root is `../` from `APIs/`. Add one `../` for each subfolder level.
  For example, the repo root is `../../` from `APIs/v2-api/`.
- Link to a heading with an anchor: `../../doc-guidelines.md#link-rules`.
- Link to these guidelines from a doc folder with a relative link, for example `../../doc-guidelines.md`.
- Use the file name or document title as the link text.
- Link to a folder when the folder is the topic (for example, `../v1-api/`).

### Links to web pages

- Do not put a token, a key, or other secret in a URL.

### Links to files in other repos

Use a URL that is pinned to one commit SHA. Do not use a branch name. A pinned link always shows the code that the doc describes.

| Host | File or folder URL |
|---|---|
| GitHub file | `https://github.com/<org>/<repo>/blob/<sha>/<path>` |
| GitHub folder | `https://github.com/<org>/<repo>/tree/<sha>/<path>` |
| Azure DevOps file or folder | `https://dev.azure.com/<org>/<project>/_git/<repo>?path=/<path>&version=GC<sha>` |

Use the full 40-character SHA.


## Maintenance rules

1. Do an STE audit of each changed file. Use the `technical-english` skill in audit mode.
2. Check all links after a change. Use the link-check script in [Check the links](#check-the-links).

### Check the links

Run this from the repo root in Git Bash. Set `DOC_DIR` to the folder that you changed.
The script shows each relative link that has no target file.

```bash
DOC_DIR=APIs/v2-api
cd "$DOC_DIR"
grep -Ho '](\([^)#]*\)' *.md | sed 's/](//' | grep -v ':http' | sort -u |
  while IFS=: read -r f l; do [ -z "$l" ] || [ -e "$l" ] || echo "$f -> $l"; done
```

If you run the script in the repo root, it shows one line for its own pattern in `doc-guidelines.md`. Ignore that line.

The script does not check web URLs or heading anchors. Open a sample of the URLs. Compare anchors with the target headings manually.



## Read It and Write It lines

Two lines near the top of a doc tell the reader when the doc is useful.

| Line | Content |
|---|---|
| `**Read It:**` | One sentence that tells when to read the doc. |
| `**Write It:**` | One sentence that tells when to change the doc. |

1. Put the two lines after the title, before the first paragraph or section.
2. Make each line its own paragraph, with an empty line before it and after it. Markdown then does not join it to the other line or to the text near it.
3. Put the `Read It` line first.

Example:

```markdown
# Local stack

**Read It:** Read this before you start, stop, or examine the local stack.

**Write It:** Change this when a change to the AppHost or to the stack scripts changes a step.

The local stack runs the database, the BFF, and the web app on your computer.
```
