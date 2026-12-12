# Redesign an existing website, app or component

A redesign succeeds when the new experience solves the stated visual or usability problem and the user can still accomplish the intended tasks. Preserve the user's explicit constraints and any intentional changes. Follow this guide for an existing product even if the request also supplies a precise [visual target](match.md).

## Establish the scope

| Request | Change | Keep unless explicitly in scope |
| --- | --- | --- |
| Polish or refresh | Typography, optical alignment, contrast, surfaces, responsive spacing, icon treatment, feedback | Information architecture, reading sequence, feature visibility, identity and interaction model |
| Redesign | Hierarchy, composition, grouping, layout and controls within the requested surface. Make a meaningful visual change. | Content, routes, outcomes, supported capabilities, brand assets and familiar entry points |
| Rethink a flow | Reorder or combine steps where the brief authorizes it. Map old entry, exit and recovery paths to new ones. | Data integrity, permissions, existing commitments and ways to complete every retained task |
| Redesign to a target | Match equivalent regions closely. Use the user's existing data throughout. | Product behavior and required content missing from the example |

Use the narrowest interpretation that satisfies the actual request. A request to change layout permits structural changes to the view. A request to improve a single screen need not affect a shared component everywhere. Respect explicit removal or rebranding instructions. Diagnose existing defects separately so they are not silently carried over as intentional behavior.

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
