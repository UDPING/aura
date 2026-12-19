# Prove the interface under load

Use with the project's [platform guide](platforms.md), [controls](controls.md) and [locale checks](locale.md). For prototypes name the simulated boundaries. These checks also define acceptance criteria for design handoff.

## One complete trace before multiplying screens

Locate the rendering entry, state owner, durable data, routing, services and existing tests. Start from a real trace. Write down what may change, what must stay stable and where success becomes true. Keep view-local focus and animation separate from the operation. Reuse project conventions. Change the smallest shared layer that explains repeated defects.

| Break the normal path | Expected evidence |
| --- | --- |
| Fresh, slow, genuinely empty, filtered empty, partially loaded, stale cache | Distinct states. Reserve known dimensions, label the subset and age, keep useful content reachable. Never substitute zero for unknown. |
| Search A, then B, deliver B first | Cancel obsolete reads if supported. Accept a response only for the current query, entity and generation, even after a locale switch. Retain committed selection by ID. |
| Rapid submission, timeout after write, retry | Guard duplicate activation at the state owner. Use the service's idempotency mechanism if available. Resolve unknown outcomes against authoritative state before repeating irreversible work. A canceled view may leave an accepted write. |
| Data changes while editing | Keep draft and committed snapshot separate. Reconcile version, permissions, stock and price when committing. Show changed terms for a new decision. Avoid rolling back a later successful edit with an old error. |
| Denied, partial permission or disconnected | Preserve valid alternatives. Explain the blocked operation in context. Test recovery without forcing the user through unrelated grants. |
| Leave, rotate, resume, go Back, deep-link | Restore route, draft and list anchor according to the product contract. Remove observers, pointer capture, timers and animation callbacks. Test revisit and listener counts. |
| Script, media or font arrives late | Keep server and client initial state consistent. Reserve bounds, handle load failure, avoid duplicate listeners on hydration. Check the console, visible fallback and first activation during startup. |

Trace one successful and one failed commit to the observable effect. Prefer fixtures or test environments for consequential writes. Test existing contracts at the boundary, including payload, status, refresh, persistence, authorization and shortcuts. Inspect the rendered consumer after a change to shared code.

## Access is visible in the design

Use the applicable platform standard. For web AA consult [WCAG 2.2](https://www.w3.org/TR/WCAG22/). The following checks cover frequent failures, not a full conformance audit.

- Inspect the accessibility tree alongside the screen. Use native landmarks, headings, links, buttons, labels and input types. A visual label should be part of the accessible name. Give a chart units, range, takeaway and equivalent data. Describe useful images in context and silence redundant ornament. Provide captions and other media alternatives as applicable.
- Traverse by keyboard, including backwards. Preserve visible focus through sticky regions, composites, validation and route changes. Match meaningful reading order after reflow. Provide a single-pointer alternative to dragging, plus keyboard operation. Check touch without hover. Web AA 2.5.8 generally expects a 24 by 24 CSS pixel target or qualifying spacing or another exception. Design for actual dexterity and the platform's targets. A visually small mark can have a larger unoccluded hit region.
- For a modal, move focus inside, confine traversal, remove background interaction, support dismissal where appropriate and restore a sensible target. For lengthy content focus a meaningful heading or start. Verify closed content is absent from focus and accessibility navigation. A nonmodal popover should allow leaving. Compare the [APG modal pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).
- Preserve permanent labels and associate errors with fields. For several failures, use a focused summary linked to the relevant fields and repeat consistent guidance inline. Announce meaningful asynchronous changes once without stealing focus. Test with a screen reader for order, names, values and silence on purely visual motion. Record when only automated checks were possible.
- Verify text over the worst actual backdrop and in transitional states. AA generally requires 4.5:1 for ordinary text, 3:1 for large text and 3:1 for required non-text cues against adjacent colors. Use redundant shape or language for meaning. Preserve a visible focus indicator in forced colors, including when shadows disappear. Supply opaque surfaces for reduced transparency. Test light, dark, increased contrast and real disabled states.
- Exercise 200% text and web reflow at 320 CSS pixels or equivalent zoom for vertical content, accounting for genuine two-dimensional exceptions. Test platform text scaling independently. Respect reduced motion, preserve direct manipulation, avoid flashing and provide pause or stop for persistent nonessential motion.

## Profile what the person experiences

One refresh interval is 1000 / Hz milliseconds. At 60, 90, 120 and 144 Hz that is about 16.67, 11.11, 8.33 and 6.94 ms for the **whole pipeline**. The app gets less. Variable refresh and recording cadence complicate inference. A recording's frame rate, a requestAnimationFrame count or a desktop emulation cannot certify device smoothness.

1. Record hardware, power mode, window, build, dataset and cache state. Capture cold load, a warm input, rapid reversal, long scroll and idle. Use platform traces or web performance tools. Separate input delay, handler time and delay to the next visible paint from total duration. A timely first response can precede a slow operation. Repeated consistent frames can still hold the user hostage.
2. Locate the expensive stage. Batch measurement before mutation. Coalesce pointer and scroll work with the presentation clock. Bound per-frame work to affected elements. Split long nonvisual work, move suitable computation off the main thread and compare again. A transform can avoid layout but a large filtered layer can still saturate compositing. Inspect paint regions, layer count, texture memory and upload cost. Remove temporary promotion after settling.
3. Size assets for actual display density. Reserve aspect ratios. Give early discovery to the critical image or font when justified. Defer offscreen work. Choose responsive sources, compatible formats and font subsets with needed glyphs. Inspect decode time and fallback layout before and after fonts resolve. For video, check poster, first frame, seeking, buffering and paused or background playback. Bound decoded textures and stop work when hidden.
4. Repeat open and close cycles, resize and return from background. Check retained objects, event duplication, idle CPU and energy. Degrade optional blur, oversampling or particle count before weakening input or legibility. Compare the same trace again and disclose tooling limits. See [rendering stages](https://web.dev/articles/rendering-performance) and [interaction latency](https://web.dev/articles/optimize-inp).
