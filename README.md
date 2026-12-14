# Aura

A UI and UX design skill for coding agents. Design a new interface, match a screenshot or motion reference, redesign an existing product, or critique a working screen.

Aura starts with the user's task and the target device. It can deliver a design without code or implement it in the project's existing toolkit.

![One date selector rendered with SwiftUI, Rust egui and Next.js in three states](skills/aura/references/platform-trial.png)

## Install

With Node.js and npx available, run this in the project where you want Aura. Choose one command.

**Codex and Claude Code**

```sh
npx skills add UDPING/aura --skill aura -a codex claude-code
```

**Codex only**

```sh
npx skills add UDPING/aura --skill aura -a codex
```

**Claude Code only**

```sh
npx skills add UDPING/aura --skill aura -a claude-code
```

**Other agents**

Run the interactive installer to select agents such as Cursor, Gemini CLI or GitHub Copilot. The second command selects every agent supported by the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add UDPING/aura --skill aura
npx skills add UDPING/aura --skill aura -a '*'
```

For a personal installation across projects, append `-g`. Append `-y` to accept the selected installation without prompts. Use `--copy` if symlinks are unavailable. Review the [skill instructions](skills/aura/SKILL.md) and [optional script](skills/aura/scripts/proof.py) before use.

### Install without Node.js

In Codex, ask the built-in installer:

```text
$skill-installer install https://github.com/UDPING/aura/tree/main/skills/aura
```

Alternatively, [download the repository](https://github.com/UDPING/aura/archive/refs/heads/main.zip) and copy the entire extracted `skills/aura` folder into the appropriate location. Keep its references and scripts together. Back up any local customizations before replacing an existing copy.

| Agent | Project folder | Personal folder |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/aura/` | `~/.agents/skills/aura/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/aura/` | `~/.claude/skills/aura/` |
| Other Agent Skills clients | Use the client's skills directory | Keep `aura/SKILL.md` at the discovery path |

Start a fresh agent session if the skill does not appear. For CLI installations, check `npx skills list` or `npx skills list -g`.

## Use Aura

Invoke `$aura` in Codex or `/aura` in Claude Code. Describe what you want in ordinary language. The mode names are optional.

| Mode | Example request |
| --- | --- |
| Create | Design a compact field recorder for a watch. Show recording, pause and interrupted save. Design only. |
| Match | Match the attached screenshot in SwiftUI at 390 pt. Compare a render with the target and explain remaining differences. |
| Redesign | Redesign this Rust desktop app. Keep shortcuts, selection, saved filters and navigation working. |
| Redesign + Match | Bring the attached reference's typography and spacing to my Next.js booking flow. Keep the real data and prove retry still works. |
| Review | Inspect this checkout on mobile and desktop. Rank the issues by impact. Leave the code unchanged. |

For a close match, provide the original capture, target dimensions and state when available. For a redesign, identify the current product and the target separately.

[Reference matching example](skills/aura/references/match-trial.png) · [Redesign example](skills/aura/references/redesign-trial.png) · [Platform guide](skills/aura/references/platforms.md) · [Motion studies](skills/aura/references/motion.md)

## How far should a redesign go?

Aura chooses the [depth of a redesign](skills/aura/references/redesign.md) from the brief and the existing experience. Refinement fixes details in a strong design. Structural redesign rebuilds the layout and interactions around a useful identity. Complete creative reconstruction starts from the product requirements and creates a new visual system from scratch. Each level preserves essential behavior. An explicit match follows the supplied target.

Open the [interactive comparison](skills/aura/references/dispatch.html) locally to reroute the same delivery in all four versions.

Try “Rebuild this dashboard from scratch. Keep deep links, permissions, keyboard shortcuts and retry behavior. Compare the same task before and after.”

The [reference collection](skills/aura/references/collection-c.md) adds 94 studies. [Motion graphics](skills/aura/references/sequence.md) continues the recordings through V30. The [control guide](skills/aura/references/controls.md) includes a [local picker](skills/aura/references/picker.html) in English, Turkish, Persian and Arabic. Open the HTML file locally with `#retry` to simulate a failed save. See [localization](skills/aura/references/locale.md) and the [18-part review](skills/aura/references/review.md) for test cases.

## Editing a generic design

Aura checks whether the most prominent element helps someone use or recognize the product. It avoids decorative pulsing status dots, preserves meaningful recording and progress indicators, and checks whether the interface is still honest offline.

The [design judgment guide](skills/aura/references/judgment.md) explains three different edits. A traveler needs the destination and arrival time. A file browser benefits from comparison. A recording deserves distinctive cover art.

![Before and after studies for travel, files and music](skills/aura/references/edits.png)

## Update

For installations managed by the Skills CLI, run the matching command.

```sh
npx skills update aura -p
npx skills update aura -g
```

The first command updates a project installation and the second updates a personal one. Manual installations can replace the skill folder from the latest download.

## Optional design tools

The skill works without these tools. For local analysis, use Python 3 and Pillow from the installed skill directory. Video analysis also requires ffmpeg and ffprobe on your PATH.

```sh
python3 -m pip install "Pillow>=9.1"
python3 scripts/proof.py target.png render.png --diff -o comparison.png
python3 scripts/contrast.py 151516 --background FFAF57
python3 scripts/motion.py demo.mp4 --window 1.0 2.2 -o switch.png
```

Use equal-sized captures for the overlay and difference map. See [visual inspection](skills/aura/references/inspection.md) for crops, thresholds and interpreting differences.

The [calibration guide](skills/aura/references/finish.md) includes timing studies, icon geometry, lighting, and contrast checks over variable backgrounds. Open [Opal](skills/aura/references/lamp.html) locally to try the controls, interrupt a transition or change the light color.

![Opal light preview](skills/aura/references/lamp-preview.png)

## Reference material

Aura indexes 202 still-image entries and 30 recordings, including repeated designs. The first 108 stills and 15 recordings have study boards. The next 94 stills and 15 recordings have text studies. Original videos are excluded. Third-party designs, marks and artwork belong to their respective owners. Use the boards for study. No rights to reuse third-party artwork in shipped products are granted here.
