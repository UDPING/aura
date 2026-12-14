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

Open the [interactive comparison](dispatch.html) locally. Switch between Original and the three levels without resetting data. The fixture is in memory and English only. It illustrates the decision, simulated permissions and save behavior. It has no live dispatch integration.

Consider a dispatcher choosing which late delivery to reroute. Use the same fixture with two late jobs, one blocked job, an assigned driver and a failed save.

- **1** — The existing route list already answers who is late and why. Align ETA digits, disambiguate blocked and late icons, and retain focus on retry.
- **2** — The carrier's typography, map symbols and colors are recognizable, but separate driver cards hide conflicts. Group by departure, align promised and predicted times, and put reroute beside the selected stop. On narrow screens open detail with a return to that stop.
- **3** — A generic dashboard of scores and glass tiles makes the dispatcher calculate risk manually. Compare a geographic dispatch map with a deadline queue. If the key decision is time remaining, build the queue around a shared deadline line. Give each row a time span crossing that line, a signed delay and a reason. Use tabular numerals, quiet route labels and a distinct blocked pattern. Reuse the line in detail to preview the revised arrival. Replace the global action menu with scoped alternatives and a review step before committing. Keep a map available for geographic decisions. In reduced motion swap the preview in place.

Enable **Fail next save**, reroute Market hall and retry. Expect a single change to R-205 with driver D-12 and ETA 14:29. Try Viewer access and the blocked West pier job. Reset the fixture before each comparison.

Replay the same scenario. Can the dispatcher identify the correct job without opening every detail, tell a preview from a saved route and retry without losing the driver? Check the submitted job and driver IDs, permissions and the resulting dispatch event. Compare actual steps, errors, legibility and recognizable character. A prettier queue that silently changes assignments fails.

## Redesign the view

- Keep the data path intact. Prefer existing bindings, semantic controls and component variants. Preserve stable identities, route parameters, validation, loading and retry behavior, events, analytics hooks, test selectors and accessibility semantics. Beware changing component keys or view identity, which can reset drafts during resize, tab switches or state updates.
- For a **website**, inspect navigation and meaningful links, headings, content order, forms, CMS fields, search metadata, canonical paths and anchors where relevant. Check sticky headers against targets, touch menus, history and zoom. Keep keyboard and screen-reader order aligned with the visual composition. Avoid replacing a link with an inert styled container.
- For an **app**, inspect the navigation stack, tab history, safe areas, input focus, text scaling, gestures, keyboard insets, orientation and restoration. Keep native controls and feedback when they already solve the task. Exercise cancellation and returning from background on relevant flows.
- For a **shared component**, find callers first. Prefer a scoped variant or local token change when the request is local. For a system-wide redesign, verify contrasting consumers such as a dense table and a prominent action before propagating a change. Check overlay stacking, clipping and disabled, focus and selected styles.
- Work in a reversible slice. Finish one representative screen with real data, edge cases and interaction before carrying the design through the requested scope. Avoid incidental dependency migrations, global resets, destructive rewrites or replacing live connections with demo data. Do not silently hide a difficult feature to improve a screenshot.

## Resolve a collision with a beautiful reference

[Compare the original and redesigned booking test](redesign-trial.png). The same date, room, time zone, unavailable slot, session field, reservation action and history remain in the new design. The date mark summarizes a single day. Each time is still a radio choice. A screenshot cannot prove persistence. Replay a reservation, reload, attempt a duplicate and retry another time with the original session name retained.

Suppose an existing scheduling screen has a date selector, duration, time zone, a waitlist and a confirm action. B05 shows dates and available times only. Carry over its independent selection outline, availability marks and shared outside rails. Let the real data determine the count. With five dates use the five-column rhythm when it fits. With a single fixed date, show it as context and give the real time choices the interactive emphasis. Keep the time zone next to the times, the duration by the summary and the waitlist reachable when full. Derive checks from actual availability, with a legend or accessible label if needed. Test when the last time is taken. Keep the chosen date on retry. Let long time formats use fewer columns. Do not invent a booked state from the reference.

When space is tight, remove ornament first. Then reflow content, expand the screen or use an existing disclosure for secondary detail. Preserve discoverability and access. If the requested change truly conflicts with an essential workflow and neither interpretation is clear, explain the concrete conflict and ask about that decision only.

## Prove the result

- **Compare like with like.** Capture the same states as before. Inspect at the reference size, at the narrowest supported size and just around relevant breakpoints. Try long content and large text. Confirm the page still scrolls, important actions remain reachable and sticky chrome never covers the last field.
- **Replay mapped tasks.** Check actual state changes, payloads, counts and destinations. Test keyboard, touch or pointer as applicable. Include the most likely error and recovery. Confirm interactions still work during animation and with reduced motion. Check an untouched neighbor for shared-style leakage.
- **Use existing build and regression checks.** Investigate unexpected snapshot diffs. Update intended visual baselines only after inspecting them. Avoid weakening assertions to accept a redesign. For a styling-only change check that unrelated business code and generated files did not change.
- **Review the diff.** Correct regressions at their source. Preserve existing user work when undoing your own changes. If a necessary backend, device or account is unavailable, perform the remaining local checks and state exactly what is unverified.
- **Deliver evidence proportionate to the job.** Summarize the visual change, intentional behavior changes, verified paths and remaining limits. Include comparable captures when useful and safe. A shorter report is better than a long checklist of untested promises.
