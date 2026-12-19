# Redesign an existing website, app or component

A redesign succeeds when the new experience solves the stated visual or usability problem and the user can still accomplish the intended tasks. Preserve the user's explicit constraints and any intentional changes. Follow this guide for an existing product even if the request also supplies a precise [visual target](match.md).

## Choose the intervention independently

Separate **scope** (which surfaces may change) from **depth** (how much of their design should survive). A single dropdown can need complete reconstruction. A whole app can need refinement. Honor an explicit level, retained brand, limited polish request or behavior constraint. For an exact target, [match it](match.md) and use the parity checks below. For inspiration, choose freely. A review ends with a recommendation. A design-only task ends with designs and interaction specifications.

Inspect first. For an open redesign, pick the level from the evidence without asking the user to classify it. State the main failure and what the intervention should improve. Test these questions in order.

| Level | Decision | Work |
| --- | --- | --- |
| **1 · Refinement** | Would fixing local defects leave a distinctive, usable design with the right reading and action order? | Retain the composition and identity. Correct type, spacing, optical alignment, palette, states, feedback and motion where they fail. |
| **2 · Structural redesign** | Does a recognizable identity still serve the audience while grouping, navigation, component boundaries or interaction obstruct the task? | Keep the useful identity. Reorganize information, replace layouts and components, and redesign the paths through them. |
| **3 · Complete creative reconstruction** | Would the rebuilt structure still look interchangeable, dated or incoherent? Is the visual premise itself wrong for this product? | Start from a blank composition and the product contract. Author a new direction, information architecture, visual system, component family and interaction language. Replace every inherited presentation decision that fails it. |

Look for causes. Strip away decoration and read the screen with real data. Equal cards hiding priorities, unrelated type scales, conflicting color meanings, elaborate menus for routine actions, repeated workarounds and expensive effects over weak content are evidence. One unfashionable color alone says little. When repeated edits leave the same failure, revisit the level immediately. Ignore time invested, including your own previous attempts. If the brief limits changes, complete the allowed work and explain any remaining structural problem.

### Decide which evidence wins

- **Excellent brand, unusable flow.** Keep the specific identity and rebuild the structure. If a fixed brand constrains a complete rebuild, treat its required assets as inputs to a new system.
- **Clear task, wrong visual premise.** A generic presentation can warrant level 3 even if the task already works. An explicit request to start over does not require proving a usability defect.
- **Strong screenshot, fragile behavior.** Try the open menu, long label, asynchronous refresh and keyboard path. Correct the broken interaction at its owner. A broad visual replacement may leave the actual fault intact.
- **Mixed brief.** Lock the named regions of an exact target. Diagnose the other regions independently. If the request is only to fix a bug or review the product, respect that boundary.

## Inspect before editing

1. Locate the real screen, layout shell, shared components, tokens, fonts, assets and state ownership. Check working changes, project instructions, available tests and representative adjacent screens. Work with the existing stack and preserve unrelated edits.
2. Run the existing experience when possible. Capture the same route, theme, viewport, locale, data and scroll position you will compare later. Use a safe fixture or preview for submissions, payments, destructive actions and external sends. Record pre-existing build or interaction failures.
3. Walk the primary task and a likely interruption. Trace each visible action to its actual handler and outcome. Check hidden paths such as keyboard shortcuts, overflow actions, context menus, permission states and direct links. Look for useful work already embodied in the interface.
4. Identify the specific problem and the visual change that addresses it. Example — identical containers make a dense order page hard to scan. Align item names, quantities and totals on a shared grid. Preserve the per-item menu and order-level actions. A mild color refresh alone would leave the scanning problem.

If only screenshots are available, separate observed behavior from assumptions. Deliver the requested design or prototype and identify integration points that need the live implementation. Keep production claims limited to what was tested.

### Map what must survive

For a complex surface keep a small internal table. Include the legacy control or entry, expected outcome, new location and how to verify it. Adjust to the product. A simple style fix needs only the affected rows.

| Existing behavior | Redesign choice | Parity check |
| --- | --- | --- |
| Direct URL opens filtered results | Replace the heavy filter panel with aligned fields and a compact mobile disclosure | Reload the same URL. Compare result IDs, sort, page, visible filter summary and Back behavior. |
| Row contains a detail link and a favorite action | Improve the row hierarchy and keep the two actions independent | Open the link in a new tab. Activate favorite with keyboard and touch. Verify exactly one change without navigation. |
| Form saves edited data with validation | Regroup fields. Retain the form, names, error associations and submit handler | Invalid input keeps values and exposes the error. Correcting it sends the same payload once. On failure retain edits and allow retry. |
| App sheet edits a selected item | Use the platform sheet and existing model binding | Cancel leaves the item unchanged. Save updates the selected item. Restore focus, selection and scroll on return. |
| A restricted action is hidden for viewers | Style the authorized action in its existing permission boundary | Check both account types with safe fixtures. The new view never invents or bypasses authorization. |

## Rebuild from the task

1. **Write the product contract.** Identify user, context, decision, success and interruption. Map entries to outcomes below the presentation layer. Include data relationships, business rules, integrations, platform support and accessibility. Separate mandatory constraints from accidents of the old layout.
2. **Design without the old shell.** For level 3, close the screenshot. Sketch two different ways to organize the hardest task with the same data. Change the dominant object, reading path and place of action. Draw the dense, empty and failed states too. Choose by task clarity, effort, identity and recovery. A new palette on the same generic arrangement fails this test.
3. **Build a system around the choice.** Set content order, responsive rails, type roles and script fallbacks, spacing rhythm, color meanings, icon family and material boundaries. Specify how repeated components compose and who owns each state. Revisit navigation, [menus and controls](controls.md), shortcuts, gestures and feedback. Give transitions a source, destination, interruption rule and reduced equivalent.
4. **Complete the requested surface.** Build a working slice first, then finish every affected route, variant, overlay and recovery path. Migrate callers before retiring obsolete presentation code. Keep existing services connected. Check the [delivery matrix](review.md) against the original. If the task remains buried or the new identity could belong to any product, replace the weak idea and compare again.

### One task at three depths

Open the [interactive comparison](dispatch.html) locally. A dispatcher must identify the largest actionable delay and review the effect of a detour. The English demo uses synthetic in-memory data, a schematic map and simulated permissions. The four versions share the same commands and fixture. Switch views during a comparison to retain the data. Reset between independent runs.

| Version | What changes | What it still costs |
| --- | --- | --- |
| Original | Three cards show due time, ETA and a general status. Open a job to see detours. | A dispatcher has to subtract two times in each card to rank the jobs. |
| 1 · Refinement | Retain the cards. Add signed delays, align the times and clarify states. | The user still scans in delivery order. Stop here if the purpose is checking one known job. |
| 2 · Structural redesign | Keep the blue identity. Order actionable jobs by delay, separate blocked jobs and align the comparison columns on wide windows. | The user opens a dialog for each route to inspect its alternatives. |
| 3 · Complete creative reconstruction | A deadline line aligns the bars. A hatched exception stays visible. Select a row to compare paths and arrival times before reviewing the change. On small screens move focus to the details and offer a return to the same job. | A permanent detail pane consumes space. Keep it only when comparing detours is central to the job. |

The original question concerns **time**. A map-first layout would make the operator search for delays among labels. Use the map for the second question, which streets change. If the real task were finding all stops affected by a closure, start with geography and test that decision with a different fixture.

**Replay the contract.** Use Market hall, R-205, due at 14:25 with ETA 14:51. Choose Canal Street to see 14:39. Cancel before committing. The board still shows 14:51. Enable **Fail next save** on the board. In the original and levels 1–2, reopen the Market hall dialog and choose South bridge. In level 3, choose South bridge in the detail pane and open **Review reroute**. Confirm the change. After failure, keep the chosen route and driver D-12. Retry once. Expect a single change to 14:29, still four minutes late. Check the Museum detour that crosses the deadline. Viewer access and the blocked West pier job allow no reroutes. In the reconstruction, inspection remains available even when commitment is unavailable.

These examples illustrate possible interventions on the same data. Choose the one that solves the actual problem. For an explicit level 3 request, carry the reconstruction through the full scope even if earlier levels also improve the baseline.

## Redesign the view

- Keep the data path intact. Prefer existing bindings, semantic controls and component variants. Preserve stable identities, route parameters, validation, loading and retry behavior, events, analytics hooks, test selectors and accessibility semantics. Beware changing component keys or view identity, which can reset drafts during resize, tab switches or state updates.
- For a **website**, inspect navigation and meaningful links, headings, content order, forms, CMS fields, search metadata, canonical paths and anchors where relevant. Check sticky headers against targets, touch menus, history and zoom. Keep keyboard and screen-reader order aligned with the visual composition. Avoid replacing a link with an inert styled container.
- For an **app**, inspect the navigation stack, tab history, safe areas, input focus, text scaling, gestures, keyboard insets, orientation and restoration. Keep native controls and feedback when they already solve the task. Exercise cancellation and returning from background on relevant flows.
- For a **shared component**, find callers first. Prefer a scoped variant or local token change when the request is local. For a system-wide redesign, verify contrasting consumers such as a dense table and a prominent action before propagating a change. Check overlay stacking, clipping and disabled, focus and selected styles.
- Work in a reversible slice. Finish one representative screen with real data, edge cases and interaction before carrying the design through the requested scope. Avoid incidental dependency migrations, global resets, destructive rewrites or replacing live connections with demo data. Do not silently hide a difficult feature to improve a screenshot.

## Resolve a collision with a beautiful reference

[Compare the original and redesigned booking test](redesign-trial.png). The same date, room, time zone, unavailable slot, session field, reservation action and history remain in the new design. The date mark summarizes a single day. Each time is still a radio choice. A screenshot cannot prove persistence. Replay a reservation, reload, attempt a duplicate and retry another time with the original session name retained.

Suppose an existing scheduling screen has a date selector, duration, time zone, a waitlist and a confirm action. B05 shows dates and times with an outline and status marks. It cannot establish the meaning of a check. For this example, use the outline for selection and checks for availability only if consistent with the product. Preserve the shared outside edges. Let the real data determine the count. With five dates use the five-column rhythm when it fits. With a single fixed date, show it as context and give the real time choices the interactive emphasis. Keep the time zone next to the times, the duration by the summary and the waitlist reachable when full. Derive checks from actual availability, with a legend or accessible label if needed. Test when the last time is taken. Keep the chosen date on retry. Let long time formats use fewer columns. Do not invent a booked state from the reference.

When space is tight, remove ornament first. Then reflow content, expand the screen or use an existing disclosure for secondary detail. Preserve discoverability and access. If the requested change truly conflicts with an essential workflow and neither interpretation is clear, explain the concrete conflict and ask about that decision only.

## Prove the result

- **Compare like with like.** Capture the same states as before. Inspect at the reference size, at the narrowest supported size and just around relevant breakpoints. Try long content and large text. Confirm the page still scrolls, important actions remain reachable and sticky chrome never covers the last field.
- **Replay mapped tasks.** Check actual state changes, payloads, counts and destinations. Test keyboard, touch or pointer as applicable. Include the most likely error and recovery. Confirm interactions still work during animation and with reduced motion. Check an untouched neighbor for shared-style leakage.
- **Use existing build and regression checks.** Investigate unexpected snapshot diffs. Update intended visual baselines only after inspecting them. Avoid weakening assertions to accept a redesign. For a styling-only change check that unrelated business code and generated files did not change.
- **Review the diff.** Correct regressions at their source. Preserve existing user work when undoing your own changes. If a necessary backend, device or account is unavailable, perform the remaining local checks and state exactly what is unverified.
- **Deliver evidence proportionate to the job.** Summarize the visual change, intentional behavior changes, verified paths and remaining limits. Include comparable captures when useful and safe. A shorter report is better than a long checklist of untested promises.
