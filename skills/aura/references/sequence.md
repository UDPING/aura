# Motion graphics and interaction · V16–V30

Find full timelines and measured examples by ID in [motion evidence](timeline.md).

Continue [V01–V15](motion.md) in submission order. Use V17–18 and V24 for panel transitions, V19–23 for selection and feedback, V16 and V25–30 for authored graphics. C numbers refer to [still studies](collection-c.md).

## Inspect the handoff

Each row isolates one event in the original recording. The first column gives a full-frame window in seconds. The next gives the source timestamps crossing **10%, 50% and 90% of cumulative visual change** within that window, rounded to milliseconds. Reproduce with [the frame sampler](finish.md#locate-the-meaningful-frames) and the indicated window. Treat the times as inspection points. They depend on framing, cursor, contrast and edits. Actual temporal precision is limited by the source frames. V22 samples are 62.5 ms apart.

| Clip and window | Change landmarks | Visible evidence | Design decision |
| --- | --- | --- | --- |
| V16 · Mark · 0–1.7 | .317 / .767 / 1.433 | The radial mark breaks into bright and sparse dot clusters above stationary sign-in. Gaps fill again near 5.2. | Animate the density mask independently of the wordmark. Check the smallest rendered dots for shimmer. Keep login operable. |
| V17 · Health · 5–6.5 | 5.350 / 5.700 / 5.833 | Sleep expands out of the grid. The duration arrives before the stepped trace draws in. The grid returns by 8.1 with the focus timer still counting. | Keep the same metric, units and period. Preserve the clock across view changes. A partial reveal of a historical chart needs a clear end time. |
| V18 · Wallet · 0–1.4 | .467 / .600 / .733 | The balance rises while the action crosses the rows to the lower left. At 4.4 a different card is selected. At 5.8 the panel is still closing. | Separate opening, draft selection and confirmation. Inspect the overlap before deciding which controls can accept a press. Compare C82. |
| V19 · Ring · 5–6 | 5.500 / 5.571 / 5.643 | A purple arc brightens while the orange one fades. Both legends briefly show. | Keep arc lengths fixed. Drive one accessible value and emphasized segment from one category. Add focus and tap equivalents for hover. |
| V20 · Streak · 0–2.2 | .400 / .500 / 1.167 | The black capsule widens before the flame and digits resolve. The reading is 08 at 2.2 and 09 at 7.3. | Reveal text after space opens. Update the actual count once. Keep a textual summary available when compact. |
| V21 · Lesson · .7–1.7 | .883 / 1.050 / 1.383 | The green backdrop is visible at .983 and gone by 1.050. The smaller character persists as the result appears. One reward tile is visible by 2.3 and three by 3.8. | Carry the character into the receipt. Let people continue during the flourish. Grant rewards independently of playback. |
| V22 · Duration · 6.9–8.2 | 7.375 / 7.438 / 7.563 | The stepper and secondary option recede. The five-minute reading moves left to make room for ticks. Start stays still. | Keep the pointer attached to the value through the layout change. Restore precise alternatives on release. Compare V02 and C62. |
| V23 · Mood · 1.1–1.8 | 1.267 / 1.367 / 1.500 | Red becomes blue through violet. The eyes flatten, the mouth straightens and the label travels beneath a stationary face frame. Green follows in a separate step. | Drive expression, thumb and background from one input. Test contrast between stops. Announce the selected name once. Compare V14. |
| V24 · Desktop edge · 3.4–4.4 | 4.233 / 4.317 / 4.383 | The camera zooms around 2.1. Later, with framing steady, the top ring travels left and a timer opens from the edge. Media occupies another height at 13.2. | Attach the panel to the chosen row. Keep a pointer path to the panel and provide keyboard entry and Escape. |
| V25 · Feature reel · 2.4–3.8 | 2.840 / 3.080 / 3.400 | The example scrolls upward as the dot moves to follow-ups. The label settles by 3.4. Bookings appear by 6 and the schedule by 7.6. | Couple caption and example to one stage index. Allow pause and direct selection. Keep the reel independent of live account settings. |
| V26 · Landscape · 1.1–2.2 | 1.467 / 1.650 / 1.833 | Terrain grows around a central opening. Foliage frames the new scene as the old title fades. Page content enters below by 4.8. | Hide the cut behind foreground detail. Check contrast as the opening grows. Offer ordinary scrolling with static scenes. |
| V27 · Cover · 13.55–14.1 | 13.867 / 13.942 / 14.042 | The back narrows to a visible spine and the front swings into view. The title and mode control hold still. | Model the pivot, thickness, perspective and distinct faces. Keep metadata outside the rotation. Offer direct front and back choices. |
| V28 · Event · 7–8 | 7.133 / 7.517 / 7.667 | Dots disperse, then a four-lobed mark expands to black. Type appears by 10 and footage by 15. | Derive the mask from the mark. Preserve navigation, reading order and media controls through the wipe. |
| V29 · Check-in · 1–1.9 | 1.317 / 1.400 / 1.583 | Four colored circles become packed labeled regions and then separate into choices. The field recurs at 39.2. Frequency appears by 49 and a completion sheet by 58.8. | Preserve category ownership as density increases. Provide a searchable or linear route and retain selection on Back. |
| V30 · Product film · 11.7–12.8 | 11.833 / 12.267 / 12.733 | A small shape between photos grows into concentric, rotating color fields. Later beats show feature type, UI, metrics and a closing mark. | Storyboard a promise, demonstration and result. Allocate a reading hold for real UI. Keep editorial cuts out of task navigation. |

## Measure one object separately

In V18 the 50% change landmark is .600 s. That says little about where the action is. In the 684 × 450 source, the dark action's approximate center moves through these positions. Coordinates use the upper-left origin. The last column projects each center onto the segment between the first and last listed centers.

| Time in seconds | Center in source pixels | Projected travel |
| --- | --- | --- |
| .333 | 432, 223 | 0% |
| .500 | 376, 266 | 31% |
| .533 | 318, 310 | 63% |
| .600 | 288, 334 | 80% |
| .800 | 252, 360 | 100% |

Calculate travel as `dot(current − start, end − start) / squaredLength(end − start)`. For fixed endpoints measure another property such as opacity. For curved motion inspect the actual path and sample its arc length. Track width, mask, text visibility and shadow separately. A single eased progress value can hide a bad handoff.

- **Match.** Measure rendered centers at the same times and scale. Compare the first moving frame, crossing, settle and hold. Report errors in target units. Inspect adjacent frames before fitting an easing curve. The abrupt jump around .533 could reflect the recording cadence or authored movement.
- **Redesign.** Keep the balance and action identifiable. Try a stable action row with payment choices revealed above, then compare it against the traveling button. Test a second tap at the crossing. An opening gesture must never double as payment confirmation.

## Direct a sequence

1. **Choose the clock.** Gesture distance drives manipulation. A confirmed state change triggers feedback. A timeline drives a film. Map a scrubbed sequence to normalized progress and make every pose reconstructible after seeking in either direction. Keep analytics, rewards and other side effects outside pose evaluation.
2. **Plan the layers.** Draw the readable start, point of greatest ambiguity, reveal and end hold. Name each layer's anchor, visibility interval, transform, occlusion and exit. In V26 the opening can grow while the title fades. In V27 rotate the object in perspective and update the visible spine, shadow and highlights together. Avoid stretching a flat screenshot to suggest depth.
3. **Design the cut.** For a wipe like V28, block a static destination beneath the outgoing scene. Grow the mask until the farthest corner is covered at every target aspect ratio. Switch the active reading surface once. Preserve the logical destination on interruption. A repeated input resumes from the displayed geometry.
4. **Finish at delivery size.** Inspect frame pacing, text at rest, thin strokes, particles, banding, image crops, first and last frames, seams, captions and audio sync. Compare a short and a long translation. Leave time to read the essential message after movement stops.
5. **Provide an equivalent.** For reduced motion, replace travel and rotation with direct state changes or short dissolves. Keep outcome, navigation and recovery visible. For design-only work show the still alternative and handoff rules. For implementation profile overdraw, memory and idle work on target hardware. See [Apple motion guidance](https://developer.apple.com/design/human-interface-guidelines/motion) and [interruptible controls](motion.md#author-an-interruptible-transition).
