# Menus, selection and input

Begin with the effect of a choice. Use the host's standard component when it meets the need. Follow [Apple menus](https://developer.apple.com/design/human-interface-guidelines/menus) on Apple platforms. On the web compare the WAI patterns for [menu buttons](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/), [listboxes](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/) and [comboboxes](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/). Adding roles alone supplies no interaction.

## Choose the behavior

| Intent | Surface | Contract |
| --- | --- | --- |
| Visit a destination | Links, tabs for peer views, sidebar, navigation drawer or disclosure | Preserve deep links, back, selection and scroll. Keep ordinary site links in the tab sequence. Collapse C26 only when destinations remain identifiable. |
| Execute a command | Named button, overflow menu, context menu or command palette | Bind to the object that opened it. Keep repeated primary commands visible. Offer keyboard and visible alternatives to right click or long press. |
| Pick one value | Radios or segments for comparable choices, select or picker for longer sets | Keep current value visible. Distinguish no choice from a default. Use stable IDs through sorting. |
| Find a value | Editable combobox, searchable sheet for small screens or complex results | Separate query, active suggestion, accepted draft and saved value. Clarify whether free text is allowed. |
| Pick several | Checkboxes or a multiselect list with explicit behavior | Show count, clear, scope of select all and partial group state. For batch edits keep pending changes on failure and let Cancel discard them. |
| Set a condition | Switch for immediate effect, checkbox for a submitted setting | Use a stable noun label. Explain dependencies. Revert or mark unsaved on failure. |
| Adjust a quantity | Stepper, slider, numeric field or paired controls | Define bounds, increments, units and rounding. Offer a precise alternative to drag. Synchronize label, thumb, estimate and commit from one value as in C82. |
| Inspect or edit details | Disclosure, popover, inspector, modal sheet or dialog | Choose modality from whether work behind it remains valid. A tooltip supplements an accessible label. Keep interactive content in a focusable surface. |

## Compose and operate a popup

1. **Trigger.** Display a verb for a command, a value for a picker and the current destination for navigation. Show expanded state programmatically. Reserve space for the longest translated value and a persistent indicator. A sorting arrow needs an identified field and direction.
2. **Rows.** Align check, optional pictogram, label, secondary detail, shortcut and submenu indicator on shared logical rails. Omit unused columns. Match optical centers across icon shapes. Group by task with short headings or gaps. Separate destructive commands. Keep order stable while pointing. Use a check for persistent choice, a surface for hover, an outline for focus and immediate pressed feedback. C03 shows why a single blue treatment is ambiguous.
3. **Placement.** Measure available space after keyboard, safe areas, zoom and window clipping. Prefer the trigger's logical start edge, flip near a boundary, then constrain height with internal scrolling. Preserve a visible anchor and expose the active row. Reposition on resize. Close safely if the owner disappears. Switch to a searchable sheet when the available region cannot show meaningful choices.
4. **Command menu.** Enter or Space opens and focuses the first eligible command. Support arrows, typeahead, Home/End where appropriate, activation and Escape. Tab leaves the composite. A submenu opens toward available space. Follow platform directional keys and close one level at a time. Allow diagonal pointer travel into a child. Cancel delayed opens when the pointer leaves. A touch must work without hover.
5. **Editing.** Preserve native text navigation, selection, paste, clear and composition. In a web list autocomplete, keep focus in the input and expose the active option by ID. Arrow keys explore, Enter accepts, Escape closes without committing, Tab moves on. Keep the active DOM node mounted during virtualization. Avoid nested controls inside options. Use a dialog or grid for independently actionable cells.
6. **Dismissal.** Outside activation, Back, scrolling and focus loss follow the host contract. Avoid removing a row before its click arrives. Restore focus to the invoking control on cancel or to the resulting task after activation. Respect a deliberate outside focus move. Trap focus only in a modal. Prevent click-through during dismissal.
7. **Updates.** Show cached, busy, empty, filtered-empty, offline, failed and retry states distinctly where relevant. Reject stale responses by request and scope. Keep selection by ID across pages. Revalidate if the selected item disappears. Announce meaningful result changes once. Retain drafts and prevent duplicate commits. Let disabled controls explain a resolvable prerequisite nearby.
8. **Motion.** Anchor the reveal at the trigger and keep hit regions in sync. Reverse immediately on repeat input. Limit travel for reduced motion. Never wait for an animation before accepting the next key.

## Build a picker that survives interruption

Start with a concrete object such as R-204. Keep the editing state separate from what the server has accepted. The following is a manual selection model. Use the behavior promised by the real control when it differs.

| Event | Immediate response | Invariant |
| --- | --- | --- |
| Edit the query | Invalidate any choice the text no longer represents. Search after text composition settles. | A typed name alone cannot send an ID. |
| Highlight with arrows | Keep typing focus and scroll the active suggestion into view. | Exploring a row changes neither the accepted choice nor the saved driver. |
| Accept a result | Close the list, return to the field and display the chosen name and ID. | Distinguish duplicate names. Only the explicit save action commits. |
| Tab away or press Escape | Leave the query in place. Clear the active suggestion when the list closes. | No hidden option stays active. Tab continues through natural focus order. |
| Change the language | Translate pending, empty and error states. Remeasure open surfaces or close the old popup. | Keep the current route, selected ID and unsaved text. |
| Save fails | Keep the draft intact. Explain whether retry is possible and keep the action in reach. | Preserve the previous saved value until confirmation. |
| Save succeeds | Update the current assignment, announce the outcome and restore useful focus. | Protect against repeat submissions. |

**Test a moving target.** Press the primary action while suggestions are visible. If blur collapses the list between pointer down and click, the action may move away from the release point. Anchor the action beside the input or outside the collapsing region. Check a short viewport where scroll clamping can also move the target. Never submit on pointer down as a workaround.

**Test stale results.** Request a broad query, then a specific one. Resolve them in reverse order. Ignore an old response even if the text has since returned to the same spelling. Scope each request to the editing session, owner, permissions, query generation and any server-side locale filter. If the chosen driver becomes unavailable, keep the name visible, explain the conflict and require a new valid choice. A timed-out write may have succeeded. Reconcile the authoritative assignment before retrying an operation that could run twice.

## Try the contract

Open the [dispatch picker](picker.html#retry) locally. The fragment makes the first save fail. Use **D-12**, Down and Enter. Open the field again, highlight another driver and press Tab. The proposed driver remains D-12 and the current driver stays D-11. Click the field, then click Assign with the list open. Change language after the failure. The error and retry action should translate together. Retry and check that D-12 becomes current.

The demo uses local data and one simulated failure. Production work still needs real permissions, service integration, concurrent update handling, assistive technology and device checks.

## Tune one button without redesigning its neighbors

Use the action with the longest truthful label in the actual row. Decide whether comparisons require equal bounds or individual widths. Measure ink, line box and tap area separately. Compare the apparent upper and lower space at cap height, then check descenders and other scripts. Center a leading mark and text together for a self-contained action. Reserve a mirrored slot when several labels should have a common center. Compare C36 with C49. A triangle's mass and a circle's mass differ at equal bounds. Adjust the drawing inside the icon box. Keep the hit area fixed.

A working primary button can be the only solid shape in the decision area. An irreversible action may warrant a clear consequence and extra separation. A secondary action should remain discoverable on a dim display. Explain why an unavailable action is unavailable. Choose a cursor consistent with the platform and operation. Make focus visible independently of selection and press.

Try **Review route → Apply detour → Applying… → Retry**. Keep the chosen destination visible. Reserve the busy indicator's place or retain the label while a trailing icon changes. Do not let a width change put a neighboring command under the pointer. Reflect pending state in semantics, prevent duplicate activation, retain focus through failure and announce the outcome once. For a focused hover edit, change the surface or inner mark locally. Compare identical captures with the pointer outside, then enter, leave, press, drag out, cancel, tab, activate and try touch. Inspect the middle of a color inversion. Two accessible endpoint colors can pass through an unreadable intermediate. Switch ink and fill atomically if necessary. Keep other consumers unchanged unless their shared rule is also wrong.
