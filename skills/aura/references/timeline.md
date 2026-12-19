# Motion evidence by task

Pick a row by behavior and read just that section. The first paragraph or timeline records visible events. The last paragraph proposes an adaptation and a reason to change it. For an explicit match, first preserve what is visible. For a redesign, test the proposal against product constraints. Pair the study with [control behavior](motion.md), [object travel](sequence.md#measure-one-object-separately) or [frame inspection](finish.md).

- **Precise input** · V01, V02, V07, V22. Compare the moving layer, the reading and what must remain fixed.
- **Reaction and recovery** · V03, V06, V10, V11, V12, V14, V20, V21, V23. Compare fast reversals, uneven feedback and delayed outcomes.
- **Orientation in a working surface** · V04, V13, V17, V18, V19, V24. Track the source control, hidden state and return route.
- **Waiting and ambient identity** · V05, V08, V09, V15, V16. Separate known progress, an indefinite middle and the transition out.
- **Spatial and editorial motion** · V25–V30. Separate direct manipulation, a staged product demo, a camera move and a film cut before borrowing timing.

## Source index

The 30 supplied MP4 design references retain submission order. All 30 were readable and distinct by file digest. V06 and V10–12 reuse a showcase frame. V14 and V23 explore related rating behavior with different faces, input evidence and endings. V25 and V30 are edited explainers. These observations describe the supplied versions only.

| Study | Frame in px | Seconds | Mean fps | Frames | Peak at s |
| --- | ---: | ---: | ---: | ---: | ---: |
| [V01 · Discrete effort](#v01) | 726 × 396 | 5.550 | 56.757 | 315 | 2.417 |
| [V02 · Fixed needle, moving ruler](#v02) | 720 × 720 | 6.610 | 57.487 | 380 | 1.424 |
| [V03 · Verification outcomes](#v03) | 720 × 720 | 9.650 | 60 | 579 | 7.083 |
| [V04 · Nested section tracker](#v04) | 720 × 560 | 7.900 | 30 | 237 | 3.300 |
| [V05 · Two clocks on one appliance](#v05) | 720 × 720 | 17.951 | 29.97 | 538 | 14.915 |
| [V06 · Two consent paths](#v06) | 720 × 1080 | 9.033 | 30 | 271 | 7.067 |
| [V07 · Curved precision dial](#v07) | 720 × 450 | 17.567 | 60 | 1,054 | 2.183 |
| [V08 · Three waiting rhythms](#v08) | 720 × 720 | 20.000 | 30 | 600 | 15.333 |
| [V09 · Account setup to confirmation](#v09) | 720 × 720 | 11.011 | 29.97 | 330 | 9.543 |
| [V10 · Billing interval](#v10) | 720 × 1080 | 9.000 | 30 | 270 | 6.567 |
| [V11 · Swipe to save](#v11) | 720 × 1080 | 9.067 | 30 | 272 | 3.467 |
| [V12 · Scan to destination](#v12) | 720 × 1080 | 9.033 | 30 | 271 | 5.400 |
| [V13 · Collapsing overview and suggestion rail](#v13) | 720 × 720 | 9.967 | 60 | 598 | 8.283 |
| [V14 · Handheld rating and note](#v14) | 348 × 636 | 24.000 | 30 | 720 | 22.400 |
| [V15 · Loader comparison grid](#v15) | 702 × 884 | 9.960 | 33.333 | 332 | 5.820 |
| [V16 · Dotted identity on sign-in](#v16) | 720 × 720 | 6.400 | 60 | 384 | 2.000 |
| [V17 · Dashboard with concurrent states](#v17) | 736 × 414 | 12.000 | 60 | 720 | 7.783 |
| [V18 · Expanding wallet](#v18) | 684 × 450 | 8.767 | 30 | 263 | 0.533 |
| [V19 · Hovered share chart](#v19) | 720 × 720 | 6.982 | 56 | 391 | 5.554 |
| [V20 · Streak disclosure and replay](#v20) | 728 × 448 | 13.033 | 30 | 391 | 10.333 |
| [V21 · Lesson completion and score](#v21) | 720 × 720 | 4.567 | 60 | 274 | 1.050 |
| [V22 · Timer switches input mode](#v22) | 960 × 604 | 14.125 | 16 | 226 | 7.438 |
| [V23 · Face as continuous feedback](#v23) | 720 × 1280 | 7.700 | 30 | 231 | 2.367 |
| [V24 · Screen-edge tools](#v24) | 736 × 414 | 26.500 | 60 | 1,590 | 25.067 |
| [V25 · Automation reel](#v25) | 736 × 414 | 9.200 | 25 | 230 | 6.840 |
| [V26 · Environmental narrative](#v26) | 740 × 460 | 5.850 | 60 | 351 | 1.617 |
| [V27 · Rotatable archive object](#v27) | 684 × 1134 | 14.250 | 57.333 | 817 | 13.358 |
| [V28 · Conference site in a phone](#v28) | 720 × 720 | 30.000 | 60 | 1,800 | 0.017 |
| [V29 · Journal onboarding and emotion map](#v29) | 720 × 720 | 58.916 | 60 | 3,535 | 35.150 |
| [V30 · Workplace software film](#v30) | 736 × 414 | 67.000 | 30 | 2,010 | 51.200 |

**How to read the evidence.** The reported video streams total 461.589 seconds. All 19,980 frames were decoded, preserving presentation timestamps. For each adjacent pair the measurement is the mean absolute change in 8-bit grayscale across the original frame. The peak column gives the timestamp of the greatest change, rounded to milliseconds. This differs from the noise-filtered RGB method used to locate cumulative change in [the frame sampler](../scripts/motion.py). It can pick up a hand, an edit, a camera move or a blackout. For instance V24's largest change is the camera return, far from the timer expansion. Use the section's event windows to assess individual objects.

**Sampling.** Full-frame differences were supplemented by local changes on a 24 × 24 grid and mean RGB change on smaller previews. Visual inspection used the opening and last frames, change-weighted selections across successive intervals of roughly 0.4–0.6 seconds and denser strips, adjacent frames and original-size region measurements around handoffs. The visual pass used those selected frames. Audio was outside scope. Source recordings do not establish implementation, input latency, physical constants or exact easing curves. When no gesture or pointer is visible, read timings as screen changes only.

**Time base.** Times below are seconds from the first video frame, with approximate event boundaries. The initial video offsets are about 0.161 s for V10–12, V20 and V21 and 0.206 s for V15. V01, V02 and V27 have uneven frame spacing. In V02 the last decoded timestamp equals the reported stream duration. In V27 it reaches 14.267 s, slightly beyond that duration. Keep the last frames when measuring. The slowest clip, V22, only resolves events every 62.5 ms.

## Compare motion curves

Use these observed positions as checkpoints. They come from thresholding contrasting regions in source pixels with the origin at top left. A highlight, antialiasing or compression can shift the apparent edge by a few pixels.

| Subject and measurement | Samples as seconds → pixels | What to verify |
| --- | --- | --- |
| V01 · Handle center x, bright red pixels across the track | 0.300 → 224, 0.350 → 250, 0.400 → 266, 0.450 → 274, 0.533 → 278 | About three quarters of the step occurs in the first tenth of a second. A constant-speed slide misses the soft stop. |
| V09 · Green disk center y, midpoint of the visible green span | 9.877 → 391, 10.010 → 328, 10.210 → 305, 10.477 → 323, 10.811 → 323 | The disk passes above its resting point and drops back about 18 px. Track the check drawing separately. |
| V10 · Purchase button center y, midpoint of broad white rows | 1.200 → 475, 1.333 → 481, 1.400 → 489, 1.467 → 493 | A card centered during growth can move a downstream action about 18 px. Check the hit region as well as the price. |
| V20 · Black capsule width across y=180 | 0.333 → 109, 0.433 → 216, 0.533 → 313, 0.633 → 338, 0.900 → 325 | It starts slowly, accelerates, exceeds final width by 4% and settles. Keep the text at its normal scale. |
| V23 · Pale knob center x in the slider strip | 1.233 → 196, 1.333 → 275, 1.467 → 359, 1.633 → 394, 1.967 → 373 | The visible position passes the middle stop by about 21 px before returning. The recording cannot identify finger travel or a spring as the cause. |

## V01

**Discrete effort**

A glowing pink brain is both handle and fill endpoint on a dark track. No pointer is visible. The recommendation stays at the same tick. Low → Medium → High → Extra → Max steps begin near 0.31, 0.83, 1.38 and 1.90. The bright center travels from x≈224 to 278 px, reaching 262 by 0.38 before easing to rest near 0.53. The soft label swap trails the thumb. At 2.42 the last step blooms white, the bar breaks into violet pixels, and Galaxy resolves by 2.58. The thumb holds through the end while the particles keep changing.

Use a single snapped value for position, accessible name and text. Ease out from the current position on retarget. Keep the fixed recommendation readable. This makes an optional extreme memorable, but the flash also glamorizes a costly choice. In routine settings prefer a still endpoint and explicit cost. Compare V02 for the opposite moving layer.

## V02

**Fixed needle, moving ruler**

The black stem, two-digit badge and soft offset shadow stay centered. Pale ticks peak in height by the stem and fade toward the edges. As the pointer sweeps left at 0.36–0.61, ticks enter from the left boundary of the range and numerals roll through blur. 17 reads sharply by 0.68. The rightward return around 1.4–1.7 exposes the start and resolves to 01. Repeated sweeps at 2.6–4.4 and 4.9–6.3 reverse while digits are changing, with brief holds around 18.

For scrubbing, translate a clipped graduated strip with the drag and derive tick height from distance to the needle. Update the actual value immediately. Retarget unfinished rolls and clamp endpoints before formatting. The numeral is hard to verify during a fling. Keep precise entry and keyboard steps available, especially for amounts. Compare V01 and V07.

## V03

**Verification outcomes**

On black, the pointer becomes an I-beam in the first of six separate wells around 1.15. A caret advances and numbers populate through 2.28. By 2.40 gaps narrow, digits blur and positions merge into one bar. Random symbols spin before the first letter fixes near 2.8. Green spreads under a left-to-right lock ending in PASSED around 3.25. The hold gives way to six wells at 4.75 and a fresh caret at 4.80. Another entry around 6.1–7.1 follows the same start, turns red by 7.65, reads FAILED by 8.00 and clears near 9.5.

One geometry can tell both outcomes because count and character positions match. Use one pasteable field, decorative segments and an independent result announcement. The six-letter coincidence breaks in translation. Retain a useful error and retry path, avoid auto-erasure or fabricated waiting, and let late responses expire when the code changes. Compare V06.

## V04

**Nested section tracker**

A small white airplane starts on Installation against a thin branching rail with dim hollow stops. It starts moving by 0.10. It descends through two child rows, reaches Configuration near 1.17 and holds. Around 2.60–2.87 the label highlight jumps ahead to Customizing Content while the plane follows the parent bend past Usage. It moves one level deeper at 3.30–3.50, then back out to Features near 4.97. At 6.27–6.67 it retraces several levels and eventually stops at Installation Steps around 7.30. The glyph remains upright. No page or scroll input is shown.

For documentation, highlight the current heading immediately and trim a path through measured row centers. Sample its endpoint for the marker, including reversals. Recalculate after wrapping. Deep zigzags and dim labels impair scanning. Keep the full list operable and a clear static current indicator. Compare V02.

## V05

**Two clocks on one appliance**

An outlined phone on white frames a black wash cycle screen. A thick white wave advances counterclockwise from the upper edge while its ripples shift. The small countdown falls from 14 seconds to zero. The central multi-hour estimate changes independently near 4.0. The wave nearly closes around 13.5, smooths near 14.2 and becomes a plain complete ring by 14.85. Around 14.92 it disappears. A quiet phase message replaces the countdown, then a short smooth arc reappears by 17.4. The controls below never move.

Map arc length to phase completion and taper ripple amplitude separately as the phase ends. Keep total time and phase text independently labeled. The near-empty handoff could read as lost progress. Preserve the phase name and offer a static determinate arc. Compare V08 for continuous motion around a stable center.

## V06

**Two consent paths**

Inside a fixed dark showcase, the cookie exits left through the card edge around 1.13–1.47. Copy stays aligned with its empty slot. The controls fade as the shell contracts around its center. A blank rounded rectangle at 1.93 carries the words “Essentials only” by 2.10 before its check finishes. At 4.0–4.2 the demo reopens. From 5.77 to 6.83 repeated bites remove the cookie. Crumbs overlap the controls, coast downward and vanish. Around 7.07–7.30 the same shell becomes a dark receipt with a green indicator. No activating cursor is visible.

A common center and status shape link both endings to their source. Clip the exiting icon separately from the particle layer. Keep decoration noninteractive, commit once and provide a settings route. Stronger button contrast and a more elaborate animation can bias a sensitive decision. Give both choices equal clarity, with immediate text for reduced motion. Compare V03 and V10.

## V07

**Curved precision dial**

A central white needle divides a cool-to-warm arc in a black inset. A tiny cursor crosses the ticks. Zero holds until roughly 1.60, then digits spin vertically, pass through the 90s and settle at 95 around 3.43. Subsequent adjustments settle at 83 around 5.65 and 68 by 8.52. The dial holds, dips to 61, rises toward 65 around 12.17, returns to 57, then 52 and eventually 49 around 16.42. Ticks shift under a steady pointer. Rapid reversals are visible, but the recording cannot separate input correction from spring overshoot.

For instrument controls, mask a rotating scale around a pivot below the aperture. Clip each numeral independently, keep the index in front, and stop interpolating when the real value is needed. The arc gives local texture but little absolute context. Add units, limits and direct steps. Compare V02.

## V08

**Three waiting rhythms**

Three fixed dark pills share a pale field. In the top one, orange squares accumulate from the upper left, outline a pumpkin near 1.50, fill near 1.83 and empty back toward the corner near 3.33. Further builds peak near 5.1, 8.5, 11.9, 15.3 and 18.7. The middle bat folds and spreads several times within a single build as a brighter arc circles it. The lower ghost bobs and tilts with short speed lines. Trailing dots pulse beside the stable label.

Pick one rhythm for a playful indeterminate wait. Reserve icon and ellipsis width, animate decorative sublayers on separate phases and announce waiting once. No completion or error appears. Stop at either outcome, even mid-cycle. Repeating a fill can falsely imply progress, especially for a long task. Compare V05 and V09.

## V09

**Account setup to confirmation**

A fixed phone and circular keyhole stage frame an orbit of coins, card, note and patterned tile between blue doors. Objects pass behind jambs and reappear on opposite sides, with comparable poses near 0, 2.8, 5.7 and 8.7. At 0.37–0.77 words rise into a two-line heading. A duration hint follows by 1.27. Around 9.37 the keyhole turns green. Doors turn edge-on by 9.77, hiding the orbit. A green disk grows as it rises from the slit. It passes its resting position near 10.2 and settles back by 10.48 while a check draws in.

For a branded wait, couple orbit depth and visibility to one angle. Use actual depth or authored occlusion masks and switch to a separate completion sequence on confirmation. The old setup message remains visible beneath the check. Replace it with clear status and a next action. Compare V08.

## V10

**Billing interval**

In the fixed demo surround shared with V06, a charcoal price card expands around its center. At 1.30–1.43 the selected surface stretches right, billing copy changes, savings appear and an extra benefit enters above the purchase action. Price columns roll in a short vertical mask. A temporary 14 passes before the final 16 per month around 1.60. The green check swells then shrinks. The reverse around 3.93–4.20 restores 20, shortening the card. Annual repeats around 6.53–6.93 and holds.

Group the price, billing total, period and benefits under one selection. The staging directs attention but the transient numbers and moving button invite mistakes. At 20 per month, 192 per year saves 48 against 240. That is 20% but exceeds two months at the monthly price. Keep the action fixed for rapid comparison, show actual prices at all times and verify savings copy against the totals. Compare V07.

## V11

**Swipe to save**

A green landscape card with a title, price and tags sits above offset dark edges. At 3.33–3.40 the face moves right and tilts counterclockwise. A green save stamp fades in on the moving image. The cloud card behind is visible before the first leaves the right clip edge around 3.70. At 7.00–7.27 the cloud exits in the same way to expose a third landscape. The frame and lower caption stay fixed. No finger, partial return or opposite outcome is shown.

Move the card as one rigid unit, promote the next in place and bind the stamp to displacement. For gesture use, constrain rotation, allow cancellation below the commit threshold and offer named actions plus undo. This works for reversible browsing. Avoid committing consequential choices on an ambiguous flick. Compare V06 and V12 for the same presentation shell.

## V12

**Scan to destination**

A square of code dots starts within four white corners. Around 0.4–0.73 the corners widen and flatten as upper rows of dots disperse. The dark link capsule emerges through the center by 0.90. The arrow appears before the last dots dissolve and the green check resolves near 1.27. At 4.53–4.70 the label clips inward, dots reform from the bottom by 5.27, and a drifting code and offset brackets converge by about 8.4. A second conversion starts near 8.73 and ends incomplete.

A shared center links detection to review. Separate the decorative dissolve from the readable source and switch to a stable, fully inspectable destination with an explicit open action. The green tick risks implying approval. Label what actually succeeded and handle failed reads, long destinations and cancellation without replaying the reveal. Compare V03.

## V13

**Collapsing overview and suggestion rail**

A blue summary sits above a dark conversation pane, a mode switch and an anchored composer. A gray touch cue near the lower lip moves as the summary contracts and recovers in stages. In the upper 360 source rows, the number with at least one blue channel value above 160 between x=312 and x=380 drops from about 331 at 1.28 to 278 at 1.58, then reaches 314 at 2.28, 220 at 2.88 and 281 at 3.48. Around 3.8–4.4 summary text clips away and blue retreats past persistent navigation. A presentation zoom toward the phone bottom at 5.4–5.7 precedes a left swipe through suggestions around 5.8–6.2. The cue lands on a toggle near 7.2, its knob goes right and its track lights blue by 7.63. The camera pulls back around 8.2–8.8.

Clamp header height to the current drag, fading secondary copy before clipping it. Keep the composer anchored, distinguish rail drag from tap and preserve the chosen state through resize. Partial lines can become unreadable at intermediate heights. Provide explicit expand and collapse. Compare V24.

## V14

**Handheld rating and note**

A thumb moves along a low three-stop rail. Near 1.30–1.70 lime changes to amber, round eyes compress to slits, a smile curls downward and the rating word slides away. The thumb returns right near 2.5–3.3, then goes back through amber and left to coral around 5.4–5.8. Eyes rotate before settling into smaller shapes. Further reversals around 8–12 pass through intermediate expressions. A note field and keyboard replace the rating area at 13.7–14.0 and retract around 15–16. The rating changes again near 18, the keyboard reopens around 18.8 and submit near 21.1 removes it. By 21.5 a thank-you appears under the retained sad face. The handset itself moves out and back after 22.4.

Use a single range value for expression, word and background. Keep endpoints named above thumb occlusion and retain drafts across keyboard dismissal. Expressive feedback suits informal ratings, though a sad face after submission may suggest failure. Separate response content from save status. Compare V23.

## V15

**Loader comparison grid**

Seven rows of eight black tiles show ring strokes, dots, fading circles, bouncing balls, time symbols, signal waves and object icons. At 0–0.45 dots regroup and arcs lengthen while several circular pulses peak. Through 0.60–1.05 balls squash at impact or rebound, hourglasses tip and signals gain bands from their stems. Some tiny icons move only one part, such as an arrow over a baseline. Despite the contrasting speeds, each row nearly repeats after 1.80 seconds. On the preview grid, subtracting each pixel’s mean red value across time gives a row autocorrelation of about 0.99 or higher at a lag of 60 frames. The capture ends mid-repeat.

Test candidate loops side by side at final size. Keep the tile fixed, pivot hands at their hubs, stagger by radius for propagation and reserve squash for apparent contact. In a product, choose a single legible cue with named status. A grid of competing rhythms is fatiguing. Compare V08.

## V16

**Dotted identity on sign-in**

A white asterisk built of small dots sits above a bold wordmark on a black phone. At 0.4–1.6 a thinning band moves diagonally through its center. By 2.4–2.8 the right arms are mostly dark and a faint shifting mesh joins separated bright tips. The horizontal arm reappears around 3.6–4.4, then the diagonals return around 4.8–6.3. Phone shadow, name and login options stay still. The ending recalls the start without proving a seamless join.

For a short identity loop, keep the outline and dot lattice fixed while changing local intensity or radius along a traveling field. Test the smallest dark gap at display scale. Repeated high contrast can draw attention away from sign-in. Pause while users interact and provide a complete still mark immediately. Compare V12.

## V17

**Dashboard with concurrent states**

The dark panel has four tiles. Around 1.52–2.0 the pointer moves to Week. The selection slides, energy rolls from 78% to 64% and corresponding bars resize. A focus menu appears at 2.68–3.0, the middle option highlights around 4.1, and by 4.9 the timer reads 45 minutes with a growing arc and active sound waveform. At 5.4–5.8 sleep detail expands from the upper right over adjacent tiles. Totals appear before a stepped line traces left to right through 6.62. Closing around 7.7–8.1 reveals a continuing timer. Today returns near 9.3, stopping near 10 restores 25 minutes and the waveform later quiets.

Keep date filtering, running processes and detail presentation independent. Maintain the source tile bounds for return and derive the clock from elapsed time across occlusion. For frequent analysis, skip replaying a chart draw that hides later data. Compare V24.

## V18

**Expanding wallet**

A compact white balance strip opens beneath the pointer at about 0.43. The wallet summary goes up and left while its black Add Cash button travels down and left over incoming payment rows, reaching the lower edge by 0.8. The top-right close collapses the fields around 1.8–2.0. It reopens near 2.7–3.0. Selection switches around 3.8 and back near 4.7, with a black outline traveling vertically between steady masked rows. Further close, open and close occur near 5.7, 7.0 and 8.2. No transaction completes.

Measure compact and expanded bounds and animate an overlay for the traveling control. The button briefly obscures amounts, so avoid a live moving purchase target. Separate disclosure from confirmation, update the selected radio immediately and restore focus on collapse. Compare V10.

## V19

**Hovered share chart**

On black, a foreshortened segmented ring and its dark reflection sit above fixed explanatory text. The pointer reaches the right arc around 0.21. By 0.45 orange replaces cyan and a matching leader rises to the amount. Moving over the top arc at 1.39 brings up purple around 1.46 and fades the old orange by 1.75. Cyan near 2.3, lime near 3.0 and orange near 3.8 follow the cursor. The final pass through purple and cyan leaves cyan lit even with the cursor off the ring.

Keep segment geometry and hit regions stable as highlight, leader and text transfer. Neighboring labels briefly collide, particularly around 2.39. Reserve callout space and expose persistent values via focus, tap and a list. Perspective and thin slivers make this weak for exact comparisons. Compare V17.

## V20

**Streak disclosure and replay**

At 0.33–0.63 the pointer meets a compact black capsule. Its shell expands symmetrically, then pale text and day markers brighten. Around 1.1–1.5 the count rolls 07 → 08, the day strip shifts and tiny sparks precede a flame. Hovering the lower right control near 2.73 exposes a tooltip. The fire dies down to embers at 3.3, a white star blooms around 3.83 and shrinks before fire returns near 4.2. The count stays 08. The plus control changes it to 09 around 6.53–7.07 with another burst near 7.4. At 10.23 content dims before the shell closes by 10.5.

Replay the ornamental track independently of the stored streak. Keep the trigger anchored and render a complete, quiet status if interrupted. A long flare can delay recognition of a small count change. Compare V21.

## V21

**Lesson completion and score**

The empty phone gains a slanted green banner, celebratory figure, yellow text and small square sparks at 0.12–0.53. A large image still fills the width at 1.033. The very next frame at 1.050 shows a smaller related pose on charcoal above a new title. No interpolated pose is visible across that cut. Supporting text is present by 1.10, the blue action and first spark cluster by 1.95. Yellow, green and blue results build left to right around 2.1, 2.8 and 3.4. Numbers advance inside expanding outlines, headers pop above and the last counter settles by about 3.8.

For a learning recap, keep the action available through the tally. Overlap the preceding card's finish with the next entrance. Provide final values immediately for reading and skip the sequence on repeat visits. Three independent count-ups otherwise compete with the explanation. Compare V20.

## V22

**Timer switches input mode**

On black, minus, 20 minutes, plus and a blocking option share a row. At 1.19–1.38 the value moves left while siblings fade underneath a sliding tick scale. The white fill grows from the left, digits roll past an hour and reach 1 h 20 by 3.06. The fill reverses toward 5 minutes by 4.88. At 6.12–6.25 compact controls return with 5 retained. An additional expansion around 7.38 allows 25 near 8.75, corrected to 20 before another collapse around 11.5. The start action and lower navigation stay in place. No hand is shown.

Drive numeric readout and fill from one quantized duration. Reserve room for hours and maintain focus on the value through mode changes. At 16 fps the fast swaps have only a few samples. Keep explicit stepping and a visible way to leave adjustment. Compare V02.

## V23

**Face as continuous feedback**

The framed prototype opens on a red low rating. At 1.20–1.53 the knob travels toward center, the background passes through mauve into blue, the label track moves right, and square eyes flatten as the mouth straightens. At 2.37–2.67 mint turns chartreuse and the face smiles. Motion back toward neutral around 3.7–4.1 reverses to green by 4.4. Another return reaches blue near 5 and red around 6.4. Only the inner features move within the fixed head. No submission or touch is visible.

For lively short surveys, interpolate path points and a controlled palette with the current value, fading the outgoing word at the clip edge. Intermediate hues and simultaneous labels can obscure meaning. Keep one readable selected label and named stops at every position. V14 shows a related idea under actual thumb occlusion.

## V24

**Screen-edge tools**

The pointer approaches a small right-edge tab. At 1.48–2.5 a black rail grows vertically with three colored indicators as the presentation camera moves closer. The top timer extends left around 4.23–4.47, its ring leading the controls. Pause grays the ring near 6.2. Five extra minutes roll in around 7.47–8.4 before orange resumes. The detail retracts around 10.1. From 10.83–11.3 the middle row opens with art, title, transport and scrubber. Next around 12.4–12.6 crossfades the cover and resets progress. Pause and collapse follow by 15.2. A separate circular microphone control stretches left near 17.7–18.1 with elapsed time and waveform. Stop near 21 folds it back, briefly showing a receipt near 22. The rail retracts as the view widens around 23.8–25.2.

Anchor each disclosure to its edge control with an uninterrupted pointer path. Reveal controls after enough width exists. Preserve running tasks on dismissal and show active recording even while compact. A hidden edge is hard to discover and can collide with system gestures. Provide a labeled keyboard and touch route. Compare V17 and V20.

## V25

**Automation reel**

A large hand on a gray switch moves right around 0.24–0.48. Blue floods the track under a stretched translucent knob. Around 1.04 the switch expands into a gradient demo window as four capability labels appear to its left. A small colored marker and stronger text move down while successive examples move up. Replies resolve into a translucent conversation around 1.56, follow-up replaces it around 3.00–3.44, the booking list arrives at 4.92–5.32 and the schedule takes over at 6.72–7.24. Rows accumulate over a gradient and time ruler before the camera pushes in around 8.7–9.2.

For a product film, maintain one reading axis while the switch becomes the stage. Offset each incoming example just enough to show succession. In live software, people need explicit selection, pause and time to inspect details. A switch alone should never silently trigger the full reel or imply work has completed. Compare V30.

## V26

**Environmental narrative**

On forest green, mossy rocks rotate at differing scales. Around 0.40–0.80 the left-aligned title leaves upward and a centered title appears over the nearer rock. Side boulders pass the edges faster than the central subject. Around 1.52–1.95 the camera rushes into a foliage-edged opening while the title fades. A low moss landscape with luminous markers becomes legible. At 2.70–3.20 mist and overlapping vegetation blend into an outdoor instrument scene. A translucent readout and supporting text appear over it. Around 4.8 a flat white content section rises from below. The framing resembles a scroll sequence. The recording does not establish how scroll distance maps to playback time.

Reserve this depth change for a real shift in scale or chapter. Use a 3D scene or prepared film. Keep type on a separate layer and test contrast over the brightest intermediate frame. Drive chapters by explicit progress if interactive. Supply static scenes with normal reading order when motion or graphics are constrained. Compare V28.

## V27

**Rotatable archive object**

Inside a phone on a blue patterned field, a game case pitches away near 1.8–2.5, sweeps laterally at oblique angles and returns toward front by 5.24. At 5.70–6.40 the front narrows, the dark edge becomes nearly all that is visible around 5.92, then a distinct back appears. Rear pitch is strongest around 9.17. Faster turns cross a dark edge at 12.93 and the printed spine near 13.39. The back pauses near 13.6–13.83 before the spine passes again at 13.9–13.96 and the front returns. Ratings and surrounding type stay still. There is no visible gesture trace.

For an inspectable product, use a shallow solid with separate front, back, spine and edge surfaces. Rotate about its center with consistent perspective. Constrain pitch and stop momentum on new contact. Edge-on poses obscure information. Offer direct face selectors and a flat readable image at rest. Compare V26 for camera travel.

## V28

**Conference site in a phone**

- **0–5.6.** A single opening image gives way to black at 0.017 before the cream screen starts to return around 0.35. The title leaves while scattered dots orbit a four-part mark on a faint grid. Near 2.77–3.22 the dots settle into a dense circular lattice. A white ticket panel, form and orange action follow. The upper menu and lower circular seal frame the sequence.
- **5.6–12.3.** The dots disperse radially, the center mark expands past the viewport at 7.35–7.83 and the menu inverts over black. A faint paragraph rises. Its lines progressively brighten around 10.8–12.0, with three key nouns in saturated colors.
- **12.38–17.63.** Individual letters scatter around a growing aperture, curling off the edges by 13.2. Footage appears through the four lobes before filling the frame around 14.4. Audience and stage cuts near 15.1, 16.03 and 16.8 precede a cream panel entering from the right around 16.9.
- **18–30.** A values heading sharpens. Purple, yellow, orange and black panels pass horizontally from 19.6–23.7. The last takes full width, then rises vertically. An archive heading resolves near 26.0. A photo-led violet event page enters around 27.5 and blurs into yellow around 29.6.

Use a single graphic motif as particle attractor, transition mask and navigation landmark. For a scroll version, give each chapter a reversible progress interval with stable reading stops. Keep paragraph text accessible as a whole, avoid trapping horizontal input and reserve clear space beneath the floating seal. The initial blackout is a capture observation, unsuitable as an entrance delay. Compare V26 and V30.

## V29

**Journal onboarding and emotion map**

- **0–6.9.** Four illustrated shapes collapse to colored circles by 0.85. At 1.33 the circles label themselves and the quadrants grow outward. By 1.53 a vocabulary grid fills the screen. It then dims beneath a serif caption and low white action. Around 4.35–5.33 it dissolves to a portrait clip with the action in the same location. The clip fades around 6.65.
- **6.9–12.4.** A vertical string of dots becomes distinct silhouettes top to bottom. Labels extend to their right around 8.2–8.5. A lone green heart replaces the list by 10.0 and an outlined hand enters from the left around 10.77–11.0.
- **12.4–19.1.** The next page pushes in from the right. After the acceptance button dims around 14.32, the text enlarges and fades behind a multicolor emblem. At 16.2–16.9 the emblem unwinds to a white dot. A new heading, illustration and action occupy the empty space by 17.67. A separate skip is visible.
- **19.1–29.6.** Horizontal pushes change steps near 19.18, 24.65 and 27.28. A counter stays near the upper right. Headings precede staggered rows and a low action. Selecting an option near 23.85 brightens the action immediately. The first check-in reuses the four colors, now with category labels.
- **29.6–41.4.** The earlier quadrant reveal repeats in roughly 0.35 seconds. The field reframes toward red. Across red, blue, yellow and green, near-center words grow and change silhouette while neighbors yield space. Outer limits expose black at 34.3, 37.15 and 38.0. Movement reverses through regions before settling on a yellow word. A bottom definition and forward arrow are readable by 40.93. Finger velocity and release are unseen.
- **41.4–47.55.** A yellow silhouette lifts and enlarges while the field dims beneath it. It anchors the detail heading by 41.65. A vertical move at 42.78–43.5 exposes journal options while completion stays low. After the next push around 44.8 a partial yellow arc rotates into place and the action reappears.
- **47.55–58.92.** Four frequency options arrive. One fills white near 49.57. A time page follows by 50.3. Saving and a system permission prompt occupy 52.23–53.57. The chosen permission is unclear. The widget preview slides in around 53.63. By 56.47 the home check-in point appears, then an arc draws around it. Near 57.8 a sheet rises above a dimmed home view. The recording ends on Finish.

The preview teaches the later interaction. Maintain stable IDs for each word, equivalent text search or list access, a separate focused selection and a pinned confirmation area. Stop camera movement on fresh input and preserve the current draft across navigation, keyboard and permission outcomes. A long exploration can become tiring when repeated daily. Let returning users bypass it. Compare V14, V21 and V23.

## V30

**Workplace software film**

- **0–6.7.** Oversized words enter in beats, narrow into a centered question and release a cluster of portraits and tiles near 3.17. Concentric yellow shapes rotate around a centered label by 4.03. Blue sweeps across near 4.97, revealing another title framed by cropped colored forms.
- **6.7–13.1.** Red blocks rise under scattered letters that settle into a heading. A bank of cards fans toward the camera around 8.77–9.80, then recedes to expose portraits around 11.03. A tiny rounded square takes over at 11.93. Rapid nested color wipes around 12.23–13.0 leave a small central wordmark.
- **13.1–24.4.** Blue frames rotate and recede. Photos replace the rings from outside inward near 16.6–16.93. A blue iris becomes a type wheel around 18.77. Entries brighten in turn near a cursor before flying outward at 22.53. An icon row assembles in their place and shrinks into a desktop frame.
- **24.4–33.5.** Dark modules settle above the icons on a blue field. Soft light moves across the desktop, panels change width and additional charts fill gaps around 28.37–32.0. A photo replaces the wallpaper around 32.8–33.3 while the modules keep their arrangement.
- **33.5–42.6.** The view pushes toward a white assistant panel entering from the right. A short exchange appears, then the small face becomes a focus point among question bubbles near 37.0. Colored cards wipe into a yellow prompt composition around 39.27. A nested shape expands from below at 41.5–42.53, revealing a workflow list.
- **42.6–51.2.** A row highlight leads into a tilted form editor by 44.53. Focus bands and colored fields populate downward. Around 49.4 the canvas exits over geometric tiles. A compact notification stays centered through tile movement and a sharp switch back to the desktop near 51.2.
- **51.2–61.7.** A metric card advances toward the viewer as the dashboard blurs near 53.27. Counts and dots build, the row opens to three cards near 55.2 and the center one grows into a plan by 58.4. Its lower action expands into nested blue forms around 60.5. They contract to a small confirmation by 61.67.
- **61.7–67.** The confirmation contracts into another portrait-and-tile cluster around 63.23. Shapes cross the lettering and leave the final mark on white by 64.6, followed by a still hold.

For an edited explainer, storyboard the repeated silhouette, direction and reading pause on either side of every cut. Use overlapping exits to bridge scale changes and keep the most important words level. Rapid color changes and brief reading time make this poor evidence for live software timing. In a working dashboard, adapt the persistent module positions and focus transfer, keep values truthful, and let users control navigation. Compare V25 and V28.
