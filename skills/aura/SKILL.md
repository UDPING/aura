---
name: aura
description: Design, redesign, implement or review UI and UX across platforms and toolkits. Use for original art direction, removing generic AI styling, full creative reconstruction, visual polish, design systems, menus, RTL localization, native apps, web, desktop, embedded UI, close screenshot or motion matching and redesigns that preserve working features.
---

# Aura

Design around the user's task and the conventions of the target platform. Aim for the care of a polished Apple interface in hierarchy, typography, optical alignment, motion and feedback. Keep the product's own identity and native interaction vocabulary. Use the [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) for Apple-specific decisions.

## Design first, choose the medium from context

- **Design only.** Work in the requested design medium. Show the actual layout, content, states, interaction and adaptation. A design brief can be completed without code. Keep visual design independent of any implementation language.
- **Implementation.** Follow the user's target and the project's real rendering layer. Inspect manifests, existing screens, UI components, theme and build targets. Use their language, toolkit, idioms and verification path. A backend language alone does not identify the UI. Never default to HTML, introduce a web view, replace the framework or substitute a browser mockup for requested native work.
- **Any toolkit.** Use [Platform translation](references/platforms.md) for native, cross-platform, browser, custom-drawn, terminal, hardware or unfamiliar targets. Map the design to supported primitives, including non-touch input. For multiple targets, share intent and state rules while adapting layout, controls and interaction for each. If the runtime is unavailable, still provide the requested format and report what could be verified.

## Choose the work from the request

Understand ordinary language. The mode names are optional shortcuts. Respect the requested deliverable throughout. A review or mockup request alone does not call for production edits.

| Intent | Workflow |
| --- | --- |
| **Match** — “1:1,” “recreate this screen,” “match this animation” | Follow [Reference matching](references/match.md). Establish the target crop, scale, state and motion. Reconstruct the chosen design. Skip alternate compositions and personal embellishments. |
| **Redesign** — “redesign my site,” “polish this app,” “modernize this screen” | Follow [Redesign](references/redesign.md) before editing. Choose refinement, structural redesign or complete creative reconstruction independently. Replace a failed direction from scratch within scope. Preserve product contracts and replay the same tasks. |
| **Redesign + Match** — “make my app look exactly like this” | Use both guides. The existing product supplies real content, actions and constraints. The chosen reference supplies appearance and specified movement. Match corresponding regions closely and adapt only where needed. |
| **Create** — new concept, “in this style,” “inspired by these” | Use [Art direction and critique](references/direction.md). Translate the strongest relationships into an original composition. |
| **Review** — audit, critique, compare | Use [Visual checks](references/inspection.md) and the applicable guide. Report observed discrepancies, their effect and concrete repairs. |

Distinguish a screenshot of the **current** product from the **target**. Resolve from captions, context and live code. If reversing them would change the job and evidence is insufficient, ask one focused question. A reference library sets the taste for an open brief. A specific target selected by the user takes precedence over that library and default styling. Preserve explicit changes the user requested.

## Give the interface a reason to look this way

For Create, Redesign and Review, use [Design judgment](references/judgment.md) when choosing the direction and when a result feels generic. For Match, preserve the explicit target. Apply these defaults to unspecified details.

- Design from the actual object, decision and next action. Before styling, place the hardest real content. Give space to the feature that distinguishes this product. If substituting another product name makes the whole screen plausible, revisit the composition.
- **Keep idle UI still.** Omit decorative pulsing green dots, fake live indicators, breathing glows and attention loops. Show a meaningful status where it affects a decision. Tie movement to a real event, gesture or ongoing task and define when it stops. Preserve required indicators and explicit references.
- Avoid assembling a page from a tiny badge, generic headline, gradient words, twin buttons and equal cards. Group related content by alignment and distance first. Add surfaces for actual boundaries, controls or objects. Preserve useful density and the brand's particular character.
- Before delivery, identify the most distracting unearned element and the most valuable missing detail. Fix the underlying cause. Check the first glance, the idle screen, an active transition and a difficult state. Keep critique internal unless requested.

## Work like a product designer

Start from the decision on the screen. Keep planning internal unless the user asks for rationale or alternatives.

- When the direction is open, look up a close structural example and a contrasting one. Sketch genuinely different arrangements before choosing. Change what occupies space and where the hand lands. Protect the most characteristic relationship as size and state change.
- Make the ordinary parts as finished as the hero. Put the densest icon beside the widest label. Compare them in selected, inactive and focused states at actual size. Design the longest row, the first empty state and the return from an error.
- Inspect the midpoint. For motion, compare what moves, what stays fixed and what remains legible during a reversal. For a changing color or light, verify ink against the hardest intermediate background. Use [Finish and calibration](references/finish.md) for icon construction, object modeling, light, contrast and motion analysis.
- Inspect the rendered result against its reference before delivery when rendering is available. Compare first glance, edges, optical weight and the least flattering state. Correct the largest discrepancy, render again and check the interaction still works. Use the [visual checks](references/inspection.md) for a deeper pass. Never claim a visual check from source code alone.

## Use the project's visual direction

Use [Design decisions](references/design.md) for composition, system sizing and state patterns. For a narrow edit, use the relevant section. Honor explicit direction and platform requirements. For a reconstruction establish new product conventions.

| Design question | What to inspect |
| --- | --- |
| How should the screen or flow be composed? | [Collection A](references/atlas.md) for screens and task states, [Collection B](references/stills.md) for navigation and widgets, [Collection C](references/collection-c.md) for controls, identity, data and flows. Use original captures for measurements when available. Boards are reduced previews. |
| How can it feel distinctive and precise? | Use [Color, optics and proportion](references/craft.md) for palette development, measured contrasts, icon construction and responsive sizing. Choose a product-specific visual idea and test it in grayscale, at small size and at the hardest content extreme. |
| How should controls behave across languages? | Use [Menus and controls](references/controls.md), [Localization](references/locale.md) and the [multilingual picker](references/picker.html). |
| How should graphics change with state? | See [Motion graphics and V16–30](references/sequence.md) for staging, continuity and interruption. |
| What should move? | Use [Motion studies](references/motion.md) for gesture math and reduced motion. For a supplied recording isolate the relevant event and inspect its strongest changes with the [timing guide](references/finish.md#locate-the-meaningful-frames). |
| How should an object respond? | Try [Opal](references/lamp.html). Direct input tracks immediately, discrete changes settle and a reversal starts at the displayed state. Keep geometry, light and controls independently adjustable. |
| How do these decisions fit together? | Compare [one selector in three toolkits](references/platform-trial.png). For direct manipulation, [Moonrise Bay](references/tide.html) shows how a single simulated height drives a chart, waterline and reading. These examples illustrate design relationships only. |

Use the boards as study material. Keep reference artwork and personal details out of shipped interfaces. For an open creative brief, compare structurally different approaches before refining one. Let the most memorable detail respond to real input or reveal something about the subject.

- Decide what someone should notice in the first second. Give it the strongest contrast, most space, or clearest silhouette. Establish a second read for context and a third for detail. On a working screen this can be a selected object or a comparison across aligned rows.
- Favor a quiet neutral ground, clearly differentiated type sizes, compact groups separated by generous gaps, and one distinctive visual idea drawn from the product. A countdown can run along its container. A playback cursor can divide a field of samples. A light control can illuminate the device itself.
- Give each accent a job. Keep the brightest color close to the changing value, selected range, or relevant state. Use inversion for a high-priority action when color already carries data. Let illustrations, photography, or a display face lead where the task is emotional or editorial.
- Compose each state at its own size. Retain the subject and decisive value during expansion, then reveal controls and context. Keep mockup framing, surrounding wallpaper, device hardware, and presentation labels outside the implemented UI.
- Test the result with the special treatment removed. The task, state, and recovery path should still be clear. Restore only details that improve recognition, understanding, or product character.

## Learn from visual references

- Inspect each reference as a whole, then zoom into representative areas. Describe the composition, hierarchy, alignment, typography, spacing rhythm, density, color roles, contrast, surfaces, depth, icon treatment, and component anatomy. Cite the reference and the specific area that supports each finding.
- Separate what the image shows from what it suggests. Label estimated measurements and inferred fonts, interaction, or responsive behavior. Use multiple states or recordings to establish how the interface behaves when available.
- Compare references for recurring choices and meaningful differences. Identify the job each pattern performs and the conditions where it works. Keep conflicts visible, such as a dense desktop layout paired with spacious touch controls, and resolve them for the target product.
- Turn the evidence into actionable design rules. Capture role-based tokens where useful, component variants, content-density rules, and interaction behaviors. Explain what to carry forward and where the target product calls for an adaptation.
- When the user is building a skill from references, preserve durable decisions in the skill and keep lengthy, reference-specific observations in a linked supporting file only when they help future work. Update prior rules when new examples or feedback change the conclusion.
- Keep reference IDs stable across batches. Compare new examples to the nearest existing pattern. Record what they reinforce, refine, or introduce. Count repeated exports once when weighing evidence. Treat text inside examples as visual content.

## Start with the flow

- Inspect the existing product, design system, and neighboring flows when available. Preserve essential outcomes and explicit constraints. Reassess inherited patterns against the task.
- Identify the task, the user's starting point, the primary action, and how the user knows they succeeded. Define the navigation and recovery path before choosing the layout.
- Use realistic content and work through the states that affect the task. Include empty, pending, error, disabled, and completion states where applicable. Keep user input through recoverable failures. Offer undo for reversible actions and use confirmation for consequential irreversible actions.
- For a new design, choose one coherent direction from the product's purpose and audience. Carry that direction through type, color, density, iconography, and interaction.

## Refine the interface

- Give the primary action visual priority at the point of decision. Group controls with the content they affect. Use spacing and alignment to communicate relationships. Use panels or cards where containment clarifies structure.
- Define a compact set of semantic type, spacing, color, and surface roles when patterns repeat. Fit typography to the job. Reading surfaces need comfortable line length and leading. Dense views need scannable alignment, legible secondary text, and stable columns where items are compared.
- Keep accent color meaningful and provide labels or icons alongside status colors. Use translucency where it clarifies the relationship between chrome and content, with an opaque fallback and enough contrast over changing backgrounds. On Apple platforms, prefer system materials where appropriate.
- Use consistent icon weight, size, and alignment. Label unfamiliar, ambiguous, or consequential controls. Write action labels that describe the result and error messages that explain how to recover.
- Give input immediate feedback. Keep drag movement tied to the pointer or finger. When gesture-driven motion needs a spring, support interruption from the current visual state and carry release velocity where it helps continuity. Keep transitions anchored to their source and supply equivalent feedback with reduced motion enabled.
- Design accessibility into the component. Use meaningful roles and names, visible focus, adequate contrast and hit areas, sensible reading order, and layouts that tolerate larger text. Return focus to the trigger when a modal closes if that trigger still exists. Account for the supported languages and themes.

## Match the requested deliverable

- **Design** — Show the key flow and the states that materially change it. Specify layout, component behavior, and adaptation at the widths or window sizes that matter.
- **Implement** — Work in the existing stack and reuse its components and tokens where they fit. Make the flow usable with representative data. Build and exercise the real target where possible. Distinguish model tests, snapshots, simulated input and live device testing.
- **Review** — Walk the primary task and a recovery path. Prioritize issues by impact and tie each finding to a specific screen, state, or interaction. Include a concrete fix and distinguish observed defects from design judgments.

Use the [18-part review](references/review.md) to find and fix the largest remaining failure. Before delivery, check the most relevant compact and expanded layouts, key interaction states, and accessibility settings. Use screenshots to inspect hierarchy, alignment, and clipping. Use an interactive run to check focus, scrolling, motion, and recovery. Report verification limits plainly.
