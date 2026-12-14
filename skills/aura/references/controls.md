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

## Try the contract

Open the [dispatch picker](picker.html#retry) locally. The example is in memory. The fragment simulates a failed first save. Search for D-12, press Down, then Escape. The current driver stays unchanged. Reopen, accept with Enter and assign. Retry with the same draft. Switch language and check the driver's identity. Try a missing ID, touch selection and doubled text. This isolates selection from commitment. A production version still needs real permissions, data, concurrency handling and device checks.
