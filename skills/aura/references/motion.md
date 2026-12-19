# Motion studies · V01–V15

Find full timelines and measured examples by ID in [motion evidence](timeline.md).

Continue with [V16–V30 and motion graphics](sequence.md). For measured event windows, a local frame sampler and interruption models, see [Finish and calibration](finish.md).

Each row shows five selected frames, read left to right. Times are seconds relative to the first decoded frame. Crops emphasize the UI. Samples bracket changes, so they cannot establish exact duration, easing, input latency or code. V numbers follow upload order. A and B refer to [earlier stills](atlas.md) and [additional stills](stills.md). Ignore filmed camera movement, editorial zooms and demo resets when specifying product behavior.

## Scales, verification and progress

[View V01–05](motion-1.jpg)

| Clip | Observed sequence | Design translation |
| --- | --- | --- |
| V01 · Effort | Low at 0, Medium at .70, High at 1.30. A pink trail accumulates behind the brain. At 2.43 a bright flare accompanies Max, violet particles remain at Galaxy by 3.30. | Tie trail length to the selected interval. Emit a single short accent on crossing a meaningful boundary. Re-arm only after leaving it. Keep the text value immediate. |
| V02 · Ruler | The black index and number bulb stay centered. Ticks pass beneath, 01 to 17 by 1.10, rolling back around 1.59 to 01 at 2.20. | Align a tick with the index at rest. Reserve digit cells. Stop rolling during rapid input if it obscures the value. Compare B03 and A07. |
| V03 · Code | Five digits at 2.10. Six wells soften at 2.40 and merge into a green strip with changing letters at 3.22. Passed by 4.20. Second run shows failed at 8.57. | Preserve the field footprint. Transition only after verification. Announce the final message once. On error restore correction and resend. Avoid scrambling important text or replaying the demo reset. |
| V04 · Contents | The plane descends a dotted path from the opening row through configuration at 1.73, bends near Usage at 2.63, enters a nested row by 3.50 and returns left by 5.23. | Derive waypoints from actual row baselines and indentation. Follow scroll position. For a distant jump highlight the destination directly. Do not announce every crossed heading. |
| V05 · Laundry | An irregular white ring grows around steady time typography. Near full at 14.01, absent at 15.92, a smooth new arc appears at 17.88. | Name the phase separately from total time. Draw progress from one measured fraction. Keep any wave displacement perpendicular to the track and ease it to zero at the seam. |

## Decisions, dials and waiting

[View V06–10](motion-2.jpg)

| Clip | Observed sequence | Design translation |
| --- | --- | --- |
| V06 · Consent | A full panel contracts to Essentials only by 2.40. On a later accept path the cookie loses bites around 6, breaks into crumbs around 7, and finishes as a checked pill by 8. | Make both choices equally reachable and acknowledge each promptly. Let optional illustration follow the saved choice. Retain a path to preferences. |
| V07 · Dial | A fixed white index bisects a moving fan of tinted ticks. The reading rises from 0 to 95 by 3.90 and returns through 68 to 49. | Use one numeric source for angle, label and threshold tint. Shortest-path wrapping suits a compass. Clamp a bounded control. Never overshoot a real measured value. |
| V08 · Loaders | Within 1.73 seconds orange pixels gather, a bat flaps inside a changing ring and a ghost shifts in three reserved icon slots. The text stays aligned while punctuation changes. | Pick a single metaphor. Reserve its maximum extent and keep one stable spoken waiting label. Stop the loop immediately on result. |
| V09 · Setup | Objects tumble between upright forms at 1–8.51. The gap narrows from 9.54 through 9.81. A green disc appears by 9.94 and a check by 10.41 while setup copy remains. | Separate a repeatable waiting middle from a short exit. Replace copy and symbol together. Let a fast result skip the loop. Never infer completion from elapsed animation time. |
| V10 · Billing | Monthly at 0, selector and price moving at 1.40, yearly by 2. A return rolls digits at 3.97 and settles by 4.60. Benefits and savings change too. | Commit plan, price, billing total and accessible text atomically. Keep the purchasing target steady. Use a short crossfade over a fixed price region if rolling implies a false price. |

## Gestures, recognition and character

[View V11–15](motion-3.jpg)

| Clip | Observed sequence | Design translation |
| --- | --- | --- |
| V11 · Deck | Front card centered at 3.20, tilted and leaving right with green feedback at 3.47, next landscape exposed by 3.70. | Attach rotation to drag distance. Reveal the next item beneath. Cancel below threshold, commit once above it, offer explicit buttons and undo. Keep focus on the new item. |
| V12 · Scan | Brackets frame the code at 0. A checked destination pill occupies the same center by 1.40. Framing returns around 5.40 as the code moves. | Preserve the center and transform corners into the result boundary. Stabilize recognition across frames. Present a readable destination and a separate explicit open action. |
| V13 · Thread | Blue project summary expands at 3.27, then recedes at 3.88, exposing messages by 4.42. Later footage enlarges the composer. | Collapse summary with scroll distance. Keep the reading anchor and composer safe above the keyboard. Treat the later camera crop as presentation. |
| V14 · Rating | Green face at 0, yellow narrowed eyes at 4, red frown by 8. The gesture reverses to green at 13 then red at 18.60. | Drive eyes, mouth, hue and word with one normalized value. Give every step a name. Keep submission separate and check ink contrast at intermediate colors. |
| V15 · Loop sheet | At .24, .51, .75 and .99 the same small cells show shifted dots, changing ring coverage, expanding balls and stepped symbols. | Choose one changing property per small loader. Offset equal elements by a fraction of a cycle. Compare the last and first frames for a jump or doubled hold. |

## Author an interruptible transition

These are proposed tuning values. Use platform defaults where appropriate. For a close match measure the selected reference first. Compare [object travel with whole-frame change](sequence.md#measure-one-object-separately).

1. Write down trigger, source object, property that stays fixed, changing property, completion condition, cancellation and reduced-motion state. Draw first, midpoint and last frames. A good midpoint still identifies the object and the action.
2. On input, reflect press or selection on the next paint. Try 70–110 ms for local feedback, 140–210 ms for a selector, 220–340 ms for spatial expansion. Try cubic-bezier(.2,.8,.2,1) for settling into place. A departure can accelerate over 120–180 ms. Fit speed to distance. Avoid delaying input for a sequence.
3. For an expanding surface, measure source and destination after layout. Translate and scale a separate background from the first bounds to the last. Keep text at final scale, transition its opacity after space opens and preserve the source icon's center. Reverse from the currently displayed position on interruption. Recompute bounds on resize. Keep focus and hit regions consistent.
4. During direct manipulation use raw displacement, without easing. For a moving ruler use positive tick pitch and step. Let direction be +1 if values increase to the right or −1 if they increase to the left. Clamp `startValue − direction × horizontalDelta / tickPitch × step` to the domain. Draw each tick at `center + direction × (tickValue − value) / step × tickPitch`. Reverse the displacement sign for a moving thumb. Round relative to the minimum on snap and preserve explicit endpoints. Handle pointer cancellation, keys, taps and exact endpoints. Use a spring for a returning card, never for a reported quantity.
5. For a deck try rotation up to 6° over one card width. For release estimate projected displacement = displacement + velocity in px/s × 0.12 s. Test roughly 0.35 card widths for commit, with a minimum intentional movement and direction check. Ignore vertical scroll gestures. Cancel returns to rest. A new drag takes over from the presentation position.
6. For repeating art derive phase from elapsed time modulo period. Offset dot i by i/count. Pause hidden loops. Use one clock for coupled layers. Cache static paths, prefer opacity and transforms, avoid layout reads after writes per frame. Profile on target hardware at 60 and 120 Hz where supported (16.7 and 8.3 ms total frame budgets).
7. With reduced motion, preserve values, focus, end geometry and textual feedback. Remove rotation, parallax, particle bursts, count rolls and perpetual decorative movement. Keep user-directed tracking. Use instant state changes or a brief opacity change. Respect changes to the setting while running.

### Keep state correct during interruption

Separate the requested outcome, the confirmed model and the displayed pose. Drive semantics from the actual state. Give each pending request and each transition its own identity.

| Event | Model and feedback | Visual response |
| --- | --- | --- |
| Release a slider or accept a choice | Validate the draft and submit once if required. Preserve the last confirmed value. | Settle from the displayed position. Show pending status only while pending. |
| Reverse before settle | Update the target. Invalidate the previous animation completion. | Sample current position and velocity, then retarget. A user taking direct control overrides momentum. |
| A late response arrives | Match entity and request revision. Reconcile with authoritative data before changing a newer draft. | Prevent an obsolete success or failure animation from replacing the latest state. |
| Save fails | Keep recoverable input and explain retry. Show the actual saved value separately when needed. | Stop pending motion immediately. Return focus to the useful recovery action. |
| Motion preference changes or view disappears | Preserve the operation independently of playback. Recheck status on return. | Cancel decorative work, show a stable state and release abandoned layers. |

For a prototype, replay the success and failure branches with the same gesture. For implementation also verify the payload count and final selected ID. Animation completion can clean up temporary visuals. It must never decide whether a payment, consent choice or verification succeeded.

## Infer motion from a still

These are hypotheses to prototype, independent of the recorded clips.

| Stills | Anchor | One change worth testing | Failure or reduced motion |
| --- | --- | --- | --- |
| A01, B14 | Recording identity and time | Unfold a waveform beneath the time. Freeze on pause. | Show an explicit paused state and preserve elapsed time. |
| A65, B02, B12 | Destination and remaining distance | Move one marker along a true route. Update the turn arrow only when the instruction changes. | Show stale status and last known position. |
| A66, B10 | Product silhouette | Bind brightness and reflected light to the same slider. | Restore last confirmed state after a failed save. |
| A70, B25, B28 | Selected subject | Bring the selected cover forward while neighbors recede slightly. | Swap emphasis in place and preserve scroll. |
| A67, B06 | Recovery or continue button | Let the disconnected ends meet on confirmed reconnection, or let the cloud glance once toward Continue. | Replace status directly. Keep retry usable. |
| A74, A78, B18 | Time cursor | Advance a field of real samples beneath it. | Show current time and a static recent window. |

Test at normal speed and quarter speed. Reverse at 30% and 80%, repeat input rapidly, resize during transition, leave and return, resolve immediately and fail late. Check for ghost labels, duplicate submission, jumping targets, stuck focus and loops that outlive the task.
