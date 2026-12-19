# Aura

A UI and UX design skill for coding agents. Design a new interface, match a screenshot or motion reference, redesign an existing product, or critique a working screen.

Start with an actual task, a target surface and the scope of change. Aura can deliver a design specification, working prototype, critique or implementation in the project's existing toolkit. [Browse the decision index](skills/aura/references/index.md) to find relevant examples without loading the entire collection.

![One date selector rendered with SwiftUI, Rust egui and Next.js in three states](skills/aura/references/platform-trial.png)

## Install

With Node.js and npx available, run this in the project where you want Aura. Choose one command.

**From a local checkout**

Use the checkout path to install the exact local revision into a separate project. Run the first command at the repository root. The remote commands below install the published revision.

```sh
source_dir="$PWD"
cd /path/to/your/project
npx skills add "$source_dir" --skill aura -a codex claude-code
```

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

In Codex, use the built-in installer.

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
| Original | Create a ceramics product page. Show both capacities, actual prices, remaining stock and a working cart preview. |
| Inspiration | Use the way the attached photographs frame the headline. Create a new composition for a field guide. |
| Design only | Specify a compact watch recorder. Show recording, pause and interrupted save. |
| Focused fix | Refine only the menu trigger. Check the translated label, press, keyboard focus and unchanged neighbors. |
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

The [reference collection](skills/aura/references/collection-c.md) adds 94 studies. [Motion graphics](skills/aura/references/sequence.md) continues the recordings through V30. The [control guide](skills/aura/references/controls.md) includes a [local picker](skills/aura/references/picker.html) in English, Turkish, Persian and Arabic. Open the HTML file locally with `#retry` to simulate a failed save. See [localization](skills/aura/references/locale.md) and the [30-dimension review](skills/aura/references/review.md) for test cases.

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
python3 scripts/proof.py before.png preview.png --diff --fixed 0 0 320 56 -o stable-header.png
python3 scripts/contrast.py 151516 --background FFAF57
python3 scripts/motion.py demo.mp4 --window 1.0 2.2 -o switch.png
```

Use equal-sized captures for the overlay and difference map. For a fixed header, adjust the sample bounds to your capture. A changed designated region returns 1 and invalid inputs return 2. Choose a new output path on each run. See [visual inspection](skills/aura/references/inspection.md) for crops, thresholds and interpreting differences.

The [calibration guide](skills/aura/references/finish.md) includes timing studies, icon geometry, lighting, and contrast checks over variable backgrounds. Open [Opal](skills/aura/references/lamp.html) locally to try the controls, interrupt a transition or change the light color.

![Opal light preview](skills/aura/references/lamp-preview.png)

## Reference material

The [catalog](skills/aura/references/index.md) covers 202 still entries and 30 design recordings. Read [A and B studies](skills/aura/references/board-study.md), [C source samples](skills/aura/references/samples.md) and [motion evidence](skills/aura/references/timeline.md) by ID. Three pairs repeat compositions. A and B have reduced boards, V01–15 have selected frame strips and other entries have text studies. Original videos are excluded. See [external research](skills/aura/references/fieldwork.md) for live comparisons and evidence limits.

Third-party designs, marks and artwork belong to their respective owners. Study boards do not grant rights to ship the underlying artwork. For new sources follow [intake and comparison](skills/aura/references/inspection.md#learn-from-a-new-batch), keep the private source inventory outside the package and preserve prior IDs. Extend the expected ID ranges and paired records in [the catalog check](tests/check.py) when adding studies. Update the counts here and in the index. Check the new records against the source before relying on the automated checks.

## Verify a checkout

Run these commands from the repository root. The first check uses Python 3.9+ without additional dependencies. The proof regression tests use Pillow. Run browser checks with Playwright, axe-core and both browser engines available to Node. These dependencies are for maintainers only.

```sh
npx skills add . --skill aura --list
python3 tests/check.py
python3 tests/proof.py
npm install --no-save --package-lock=false playwright axe-core
npx playwright install chromium webkit
node tests/examples.cjs
```

For a separate project installation, pass its installed skill directory to `python3 tests/check.py` and `node tests/examples.cjs`. Set `CHROME` to an installed Chromium channel such as `chrome` or `WEBKIT` to a matching Playwright WebKit executable when necessary. The browser checks exercise four dispatch layouts, four picker languages, keyboard and simulated touch, retry, chart alignment, lighting interruption and automated accessibility checks. They cannot establish device performance or screen-reader usability. See [evaluation scenarios](tests/scenarios.md) for design and behavior trials.
