# Review and rebuild

Use these 18 dimensions as diagnostic questions. Check the relevant ones throughout a task and all applicable ones before delivering a full redesign. Keep a short internal record of screen, evidence, consequence, change and retest. Label blocked checks and inferred behavior. Avoid averaging away a broken workflow with a high style score.

| Dimension | Test against the brief and the original |
| --- | --- |
| 1 Purpose | Can someone tell what object they are acting on, the next action and what success means? |
| 2 Product integrity | Replay permissions, routes, shortcuts, integrations, persistence and business rules. Compare actual payloads and resulting state. |
| 3 Information architecture | Find a secondary task, deep link into it and return without losing context. |
| 4 Composition | Blur or shrink the screen. Does its dominant shape represent the real task? Check balance and unused space. |
| 5 Hierarchy | Read in order at actual size. Can someone distinguish primary, secondary, current and destructive actions? |
| 6 Identity | Swap the brand name and remove effects. Identify what still belongs to this product. |
| 7 Typography | Compare actual font loading, baseline, weights, wrapping, numerals and line length using the hardest script. |
| 8 Spacing and alignment | Trace outer rails, nested insets, optical centers, tap areas and the densest row. |
| 9 Color and materials | Check themes, contrast, status without hue, translucency over extremes and intermediate animation frames. |
| 10 Icons, imagery and graphics | Inspect silhouette, stroke, crop, lighting, source rights and fallbacks. Test missing media. |
| 11 Component system | Compare two contrasting consumers and all states of shared controls. Resolve arbitrary variants. |
| 12 Interaction | Exercise pointer, keyboard, touch and other supported inputs. Open a menu near an edge, cancel and reopen. |
| 13 Content and data | Check copy, totals, units, time, provenance, stale data and consequences. Never invent performance or urgency. |
| 14 State and recovery | Test empty, slow, partial, offline, denied, duplicate, failed, retry and successful paths where relevant. |
| 15 Motion and feedback | Inspect onset, midpoint, interruption, reversal, reduced motion and rest. Check that feedback reflects real state. |
| 16 Responsive and platform fit | Resize both ways, rotate, open the keyboard and check safe areas, system navigation, scroll and restoration. |
| 17 Accessibility and localization | Test focus, names, roles, reading order, screen reader, zoom, enlarged type, RTL, long strings and mixed identifiers. |
| 18 Engineering quality | Run the target build, regression checks and performance traces. Inspect idle work, clipping, shared side effects and the final diff. |

For web work use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) with the applicable conformance target. Check text contrast against actual backgrounds (AA generally 4.5:1 for normal and 3:1 for large text), required graphical cues and control boundaries (generally 3:1), visible unobscured focus, reflow and alternatives to dragging. Check target size including spacing and exceptions in 2.5.8. Use platform guidance such as [Apple accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) for native work. A screenshot or automated pass alone cannot establish accessibility.

## Close the loop

1. Compare like states with identical data, size, locale, theme and input. For a match, measure deviations from the target. For open work, compare the quality and effort of the same task. For design-only work, inspect boards and walk prototype states. Mark runtime checks pending.
2. Fix lost behavior and inaccessible paths first. Then tackle the largest visual or interaction failure at its source. Change the system when the same defect appears in several places. Re-render and retest the changed state and a neighboring one.
3. If the same problem survives polishing, revisit the [intervention level](redesign.md). A generic layout with nicer shadows still needs a composition. If a replacement loses a required outcome, reconnect it or revise the replacement.
4. Finish when the scoped work is complete, observed material failures have been addressed and remaining limits are explicit. Report the decision, representative evidence and what still needs verification.
