# Translate a design across platforms

Use the product, its users and its rendering surface to choose the interaction. The examples below are starting points for investigation. The same method applies to toolkits absent from the table. Use the user's installed versions and repository conventions.

## Define the experience independently of code

For a design-only brief, deliver the requested visual artifact at the intended size. A useful handoff can be a set of frames, a component with variants, a storyboard or a measured specification. Use the requested format. Avoid making a developer choose a framework just to receive a design.

For an implementation, inspect the target module and a comparable working screen. Follow the path from an input event through state change to the rendered update. Determine which layer owns the view, what a logical unit means, how text scales, how components receive focus and how the product handles time and cancellation. Look for an existing preview, simulator, sample dataset and test commands. In a multi-target repository locate the requested client before editing shared code.

Capture the following design decisions for the affected surface. Keep them internal when the user only needs a finished result.

| Decision | Example for a booking selector |
| --- | --- |
| Task and identity | Choose one time on an available date. Use stable date and slot identifiers including the relevant time zone. |
| Visual hierarchy | Selected date has a high-contrast contour. Availability has a distinct glyph. The selected time inverts. Keep keyboard focus distinguishable from both. |
| Geometry | Both rows share outer rails. The date strip and time grid have independent spacing. Define minimum usable widths and the order in which the layout adapts. |
| State | Selecting a different date invalidates the old time. Reselecting the current date preserves it. A response for an obsolete date cannot replace the active slots. |
| Input and feedback | Keep selection visible while scrolling. Provide a clear name, state and outcome to assistive technology. Do not rely on a swipe, hover, motion or color to convey availability. |
| Motion | Update the selected value immediately. Keep the date row in place during the time refresh. Suppress optional effects for reduced motion. |
| Recovery | When a chosen time becomes unavailable, preserve the date and other form values, explain the change and move attention to remaining choices. |

The geometry and event rules can transfer. A font size, shadow radius, material recipe, easing constant or interaction target may need a different implementation on each device. Match the rendered outcome.

## Find the actual UI layer

A .swift file may belong to a service. A Cargo manifest may describe a native renderer, a terminal tool or the backend of a Tauri app. A package manifest may describe a mobile app or a build pipeline. Inspect the active view and its call sites. Prefer a local precedent with the same behavior over a generic implementation. If no target is specified for implementation, use project evidence. Clarify only consequential ambiguities that would otherwise produce a different product.

| Target examples | Translate through | Inspect in the result |
| --- | --- | --- |
| Swift or Objective-C · SwiftUI, UIKit, AppKit | Existing view identity, state bindings, text styles, system symbols, platform navigation and accessibility actions. Keep system chrome where the host uses it. | iOS safe areas, Dynamic Type, keyboard and sheet dismissal. iPad resizing, split view and pointer. macOS menus, shortcuts, toolbar placement, focus and window restoration. |
| Kotlin or Java · Compose or Views | Existing theme roles, resources, state ownership, density-aware layout, scalable text, native back behavior and semantics. | System bars, font scale, gesture back, activity recreation, compact and expanded windows. |
| Rust · egui, iced, Slint, GTK, Dioxus, Leptos, Tauri | Identify immediate mode, retained widgets, declarative components or a separate frontend. Keep state outside repeatable paint calls. Use stable widget IDs or messages and the host's redraw model. For Tauri preserve command and event contracts. | Repaint while active, idle cost, keyboard traversal, scale factor changes, window resizing, stale asynchronous updates and focus restoration. |
| C, C++, Python, C# or JVM · Qt, GTK, Tk, wx, WPF, WinUI, Avalonia, Swing, JavaFX | Use the native layout manager, action system, style resources, model bindings and UI thread. Keep selection independent of row position during sorting. | High DPI, native menus, accelerators, large datasets, resize constraints, theme changes and screen-reader labels. |
| Dart, Kotlin, JavaScript or TypeScript · Flutter, Compose Multiplatform, React Native | Reuse the host's primitives for constraints, gestures, text, lists and navigation. Adapt shared components at platform boundaries. | Keyboard avoidance, back behavior, real font scaling, list recycling, cancellation and nested scrolling on each supported target. |
| Web · Next.js, React, Vue, Svelte, server templates or other clients | Preserve native document semantics, navigation, browser history and progressive form behavior. In Next.js inspect the router in use. Keep existing server data boundaries and localize client-side interaction. Avoid converting the whole route for a single control. | Server and client agreement, font and image loading, keyboard, zoom, touch, Back, deep links, network errors and production build. |
| Custom drawing · Canvas, Skia, Metal, GPU scenes, game engines | Derive drawing bounds, hit testing and semantic regions from one coordinate system. Separate scene transforms from UI layout. Give custom controls accessible equivalents and input handling. | Multiple aspect ratios, safe regions, text rasterization, focus, clipping, controller input, frame pacing and idle rendering. |
| Terminal, embedded, wearables, TV, kiosks, spatial interfaces | Identify actual display limits, viewing distance and input. For terminals use cells and grapheme widths. For low-refresh displays use stable states. For remote, rotary, controller or gaze input define selection and escape explicitly. | Narrowest display, sparse color, focus path, traversal traps, timeout recovery, occlusion and alternatives to fine pointer or gesture input. |
| Design tools and non-code handoff | Work in editable layers, shared styles, component variants, content-aware constraints and meaningful layer names. Describe transitions by trigger, anchor, changing property and cancellation. | Resize the component, swap long content, inspect focus and error variants, walk the prototype and verify the exported artifact at intended scale. |

For an unfamiliar target, locate its equivalent of layout, type, drawing, events, navigation, state, accessibility and verification. Use supported primitives and the host's idioms. If blur is unavailable, reproduce separation with an opaque surface and controlled edge. If spring motion is unavailable, keep the direct feedback and final state. Do not add a renderer or dependency solely for decorative parity.

## Compare rendered outcomes

[See the selector study in SwiftUI, Rust egui and Next.js](platform-trial.png). The first row shows a 390-wide selector at rest. The second selects 9:00 AM. The third uses 320 width after moving to another date and clearing the slot. This is an adaptation of B05. It assigns availability to checks and selection to the outline. The still alone cannot establish their meanings. The selected-time treatment is a proposed extension. For reference proportions see [the source and preview comparison](craft.md#measure-relationships-then-recompose).

- At 390 logical units, 20 side insets leave 350. Four gaps of 14 leave 294 for five date targets, or 58.8 each. Two gaps of 12 leave 326 for three time targets, or about 108.7 each. At 320, using 12-unit date gaps leaves 46.4 each. Calculate from total available width. Round actual edges at device scale to keep the last rail aligned.
- Match the baseline and visible digit mass in the final rendering. In the trial, the default egui proportional face made dates and times appear substantially lighter. Selecting a stronger face and retuning the sizes brought the hierarchy closer. A nominal weight number alone cannot guarantee perceived parity.
- Keep a visible independent cue for unavailable, selected and focused. Test a date with no available times. At large text sizes reflow the grid or use a date strip with discoverable navigation. For a watch, consider showing one day and a short list with rotary selection. For a desktop calendar, consider a keyboard-navigable date grid plus a persistent time column.
- Check time changes during slow refresh, a duplicate action and loss of focus. Keep a draft separate from committed data. For immediate-mode drawing emit a change once per activation. In a reactive view avoid triggering side effects during rendering. In all cases key selection by the underlying object.

**Evidence limits.** These are isolated visual and state studies with sample data. SwiftUI used macOS ImageRenderer and model assertions. Rust used egui input tests plus a software preview of the generated meshes. Next.js used a production TypeScript build and Chrome interaction checks. These establish example layouts and transitions. They do not establish device, assistive technology, localization or full application coverage.

## Verify at the right level

Run the project's existing validation and build paths where available. Unit tests check state rules. A native preview or rendered screenshot checks layout. Simulated input checks interactions under that environment. Physical hardware may still be necessary for haptics, touch reach, performance, sensors and display behavior. Name which levels actually ran.

For a visual redesign, use equal-state before and after captures from the target renderer. For a precise match, use the [fidelity process](match.md). For multiple platforms compare at equivalent states and apparent scale. Preserve task outcomes and native behavior even where window controls, navigation, text metrics and input differ.

## Apple platform decisions

Start with the target OS version, native component and actual input device. Inspect system behavior before adding custom styling. Keep these decisions local to Apple platforms.

- **Hierarchy and space.** Use [layout guides and safe areas](https://developer.apple.com/design/human-interface-guidelines/layout) for content and interaction. Let a background continue under chrome, keep the subject and actionable content clear. Resize a window with both sidebar and inspector present. When space narrows, preserve selection as a detail pane becomes a destination. On [macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos), expose frequent commands through menus and keyboard equivalents. Restore focus in the correct window.
- **Touch, pointer and focus.** The [accessibility guide](https://developer.apple.com/design/human-interface-guidelines/accessibility) distinguishes default control sizes from minimums. Start from the platform defaults, including 44 × 44 pt on iOS, iPadOS and watchOS, 28 × 28 pt on macOS, 66 × 66 pt on tvOS and 60 × 60 pt on visionOS. Test actual activation regions, spacing, keyboard access, focus order and VoiceOver actions independently of the drawn glyph. Keep a direct alternative to gestures.
- **Type and color.** Use [text styles](https://developer.apple.com/design/human-interface-guidelines/typography) and [semantic color roles](https://developer.apple.com/design/human-interface-guidelines/color). At large accessibility sizes, stack the time and destination, wrap the reason, and leave the decision and its consequence together. Check light, dark and increased contrast. Retain an independent status cue in Differentiate Without Color.
- **Material.** On supported systems use [Liquid Glass](https://developer.apple.com/design/human-interface-guidelines/materials) for the functional navigation and control layer. Let scrolling content reveal the separation. Keep reading surfaces and nested rows stable. Prefer standard materials within content. Check edges against light, dark and photographically busy backgrounds, Reduce Transparency and earlier supported OS versions.
- **Feedback.** Prefer system [motion](https://developer.apple.com/design/human-interface-guidelines/motion). Test interruption, Reduce Motion, return from background and changing input between touch and pointer. If dismissal changes the underlying task, place focus at the result. For cancellation restore the initiating context.

### Test the same change through different renderers

A selected delivery is identified by route ID. Reordering rows after a save must never retarget a pending edit. Test a failed save followed by a retry and a second selection while the first response is delayed.

| Rendering model | Implementation choice | Regression to exercise |
| --- | --- | --- |
| Declarative component tree | Own the draft above the transient pane, key rows by route ID and attach request identity to completion. | Switch between one and two panes mid-edit. Verify draft, focus and scroll restoration. |
| Immediate mode | Keep model and popup identity stable between frames. Consume the activation once. Request repaint while changing. | Hold a key through multiple paints. Count the intended mutation once and verify idle rendering settles. |
| Retained widgets or recycled cells | Bind events to model identity. Clear stale state during reuse and update on the UI thread. | Sort with a menu open. Confirm the original object or invalidate the menu if it disappeared. |
| Custom drawing or constrained hardware | Derive paint, hit and accessibility bounds from one measured layout. Provide next, previous, accept and back without touch. | Change scale or rotate. Hit the first and last target, reverse the selection and confirm the spoken value. |
| Design artifact | Show the same named instance in the list, preview, failed save and receipt. Specify how selection follows reordering. | Trace the ID, ETA and driver across every variant. Flag runtime behavior for verification. |
