# Finish a design against the reference

Use the section that addresses the largest visible difference. Match a supplied target before adding any new visual idea. For an original product, keep the same design logic across the whole flow.

## Draw the family before the individual symbol

B07, B09 and B11 share their control geometry. The distinctive part is the relationship between the filled selected mark, adjacent word, inactive outlines and detached command. B10 shows how much the silhouette can change inside a common well. B15 and B20 use an outer ring as a measuring surface. Keep these roles separate.

1. Choose three test symbols. Draw a round one, an angular one and the most complicated one required by the task. Place each beside the actual label and numeral in the lightest and heaviest states. Set one perspective, corner construction, end cap and stroke contrast. Prefer a coherent native family when it covers the task.
2. On a 24-unit canvas start a 1.8-unit round stroke around a centerline running from 3 to 21. Painted bounds reach 2.1 to 21.9. A 20-unit filled square occupies more area than a 20-unit circle. To match their area alone the square would be about 17.7 units wide. Use this as a first visual comparison, then tune the counters and perceived mass. Never make every outline mathematically equal at the expense of recognition.
3. Build the small size separately. At 16 units, remove a secondary interior detail if it leaves a gap smaller than the rendered stroke. Keep the essential opening in a lock, the gap in power and the axis in a compass. Check both pixel densities on a real background. A detailed 48-unit drawing often fails when reduced.
4. For a selected glyph, preserve the outer contour and the largest negative shape. If fill closes a counter, cut it back out. For a morph, match contour order, winding and path start. Use separate layers when silhouettes have different holes. Keep one stable accessible control through the transition.
5. Inspect in context. A triangle next to a square may need optical translation. A mark attached to a word can use different spacing on each side. Compare actual edge-to-ink gaps at both ends of a bar. Keep hit regions fixed while adjusting painted bounds. Verify meaning without the accent. On unfamiliar commands keep the label.

**Calibration pair.** In [Opal](lamp.html), inspect the two brightness glyphs. The small state drops diagonal rays and reduces the center. The large state increases the center and adds rays. Both share the same 24-unit canvas. The three mode icons use different structures, a horizon, an arch and a window. Labels identify the meaning. The outer controls keep a stable footprint while the ink inverts. Compare with B03 and A66.

## Build the object and its light

Choose the representation by the interaction. A67 needs a readable broken silhouette. B06 needs crisp eyes against a soft volume. A66 needs a credible device whose light actually responds. A75 needs a signal linked to voice state. A fixed camera can use layered vectors or a supplied image with independent light masks. For real rotation or inspection use geometry with consistent depth, hidden surfaces and normals.

- Start with a flat silhouette at thumbnail size. Set the viewing height by the visible top of the base. Keep ellipses, seams and center axes consistent. Fit the largest pose before placing controls. For a physical asset choose its pivot at the joint, use consistent scene units and check scale against a known detail.
- Separate diffuse body, occlusion, specular reflection, emission and environment. Matte material gets a broad highlight. Polished metal gets a narrow bright edge next to a dark reflection. On curved surfaces follow the surface with the highlight. Contact shadows should meet the support. A floating drop shadow alone makes a standing object look detached.
- Establish unlit form first. Then change emitter intensity, reflected light and the receiving surface together. Keep ambient form legible when off. Occlude spill behind opaque parts. Keep the bright core defined. For a renderer with lighting, evaluate illumination in linear light and inspect the tone-mapped result. Keep UI ink out of the scene's exposure and bloom.
- In Opal, the diffuser, indicator, stem reflection, base reflection, wall haze and pool each receive a different fraction of one brightness value. The dome remains matte. The illustration uses artistic SVG layers and approximate colors. It does not simulate physical output or control hardware. A connected product also needs requested, acknowledged, offline and failed states.
- For a live model, cache static geometry and materials, update uniforms during interaction, lower detail only where invisible and stop idle rendering. Check silhouette at the closest permitted zoom. Provide an accessible still and working controls while assets load or the renderer is unavailable.

## Resolve color in context

For palette construction start with [Craft](craft.md). Test three difficult pairings at actual scale. First check ink against the least favorable background. Then check the selected edge against both neighbors. Finally inspect the same hue at its largest area. A narrow bright mark can become overwhelming as a full panel. Preserve hierarchy by reducing field chroma and reserving the cleanest accent for the active mark.

For a gradient, compare beginning, middle, end and any local highlight. For two color modes, check disabled and selected symbols as well as text. For an animated shift, sample intermediate frames. Two readable endpoints can cross an unreadable middle. Switch ink before the failing range or isolate labels on a stable surface. If a white symbol disappears over a pale track, use a dark keyline or a contrasting backing with a sharp silhouette.

From the skill folder, run the [contrast tool](../scripts/contrast.py) on opaque sRGB ink. Use an opaque sRGB capture with the text hidden and its background already composited. The image option requires Pillow.

```sh
python3 scripts/contrast.py 151516 --background FFAF57
python3 scripts/contrast.py FFFFFF --image background.png --crop 24 48 160 24 --target 4.5
```

The crop uses original x, y, width and height in pixels. The output identifies the worst pixel and counts samples below the requested threshold. Exit 0 means the whole sampled area passes, 1 means at least one sample falls short and 2 means invalid input. A rectangle includes spaces between letters, so inspect the actual glyph footprint before concluding a failure. Convert wide-gamut inputs first. This tool cannot evaluate thin strokes, font size, perceived hierarchy or assistive semantics.

## Choose a motion model

| Source of change | Model | Inspect |
| --- | --- | --- |
| Finger, wheel or stylus | Map displacement directly to a bounded value. Keep full precision internally and quantize only the semantic step. | Start slowly, reverse before release, cancel and cross both endpoints. Check the index against the number. |
| A reversible command | Commit real state immediately. Animate visual properties from their current presentation values. For a simple ease-out, use 1 − (1 − t)³ for normalized time t. | At half time this reaches 87.5% of the distance. Use a gentler curve if a midpoint must remain legible. |
| Released physical object | Preserve current velocity. For a critically damped settle toward a fixed target, offset at time t is (x₀ + (v₀ + ωx₀)t) exp(−ωt). Use seconds, initial signed offset x₀, units per second v₀ and positive rate ω. | From rest, ω=20 leaves about 2% at 292 ms. A fast initial velocity can cross the target. Clamp real values and avoid springing measurements. |
| A real process | Drive the indicator from confirmed progress or an indeterminate state. Separate a repeatable waiting loop from the result. | Complete immediately, fail mid-cycle and navigate away. The visual loop cannot decide success. |
| An ambient decorative effect | Tie phase to elapsed time. Let an input wake it, then settle to a strong still. | Compare first and last frames, background resume and a reduced-motion static equivalent. |

Opal uses immediate direct tracking and a 230 ms light transition on a discrete choice. A second press restarts from current light values. A drag cancels the transition. Power restores the last positive level. Color choice while off never turns the lamp on. Test these separately. The cubic transition preserves position on interruption, but velocity can change abruptly. Use the velocity-aware model when momentum matters.

## Locate the meaningful frames

Run [motion.py](../scripts/motion.py) with Python, Pillow, ffmpeg and ffprobe. Use a local clip. The window uses seconds from the first decoded frame. For a component crop, add --crop X Y W H in displayed source pixels. The output file must be new.

```sh
python3 scripts/motion.py demo.mp4 --window 1.0 2.2 -o switch.png
```

The tool compares successive frames fitted into 288 × 240, subtracts ten levels from the maximum absolute RGB channel change per pixel and sums the positive remainder. The strip shows the first frame, the frames crossing 10%, 50% and 90% of cumulative change, then the end. Peaks include camera motion, edits and cursor movement. Use these times to find frames to inspect. They do not measure gesture latency, easing or exact animation duration. A crop changes the distribution. No visible change above the threshold is reported explicitly.

These full-frame windows complement the [motion boards](motion.md). Times are rounded to milliseconds in seconds from clip start.

| Clip | Window | 10% / 50% / 90% | What the middle reveals |
| --- | --- | --- | --- |
| V01 | 2.1–3.3 | 2.417 / 2.467 / 2.633 | Threshold flare precedes the quieter particle tail. |
| V02 | 1.2–2.1 | 1.390 / 1.525 / 1.644 | Digits blur during travel. Keep the index legible. |
| V03 | 2.2–3.9 | 2.400 / 2.667 / 3.017 | The silhouette joins while the letters are still unresolved. |
| V04 | 3.0–3.7 | 3.300 / 3.400 / 3.533 | Inspect the marker and active row together at the bend. |
| V05 | 14–15.4 | 14.915 / 14.915 / 14.915 | A single abrupt disappearance dominates. Check neighboring frames before interpreting a reset. |
| V06 | 1.5–2.4 | 1.867 / 1.933 / 1.967 | The empty shell lasts briefly. Retain confirmation through the handoff. |
| V07 | 1.7–2.6 | 1.783 / 2.083 / 2.350 | Tick fan and number change around a fixed axis. |
| V08 | 0–1.8 | 0.200 / 0.967 / 1.733 | Several motifs run at once. Crop one before evaluating its rhythm. |
| V09 | 9–10.5 | 9.343 / 9.543 / 10.010 | Panels are still narrowing at the midpoint. Check later frames for the handoff to the success mark. |
| V10 | 1–2.2 | 1.333 / 1.400 / 1.533 | Selector and price move during a short burst. Verify billing text after it. |
| V11 | 3–4 | 3.400 / 3.467 / 3.667 | Underlying artwork is visible while the outgoing card is still readable. |
| V12 | 0–1.7 | 0.400 / 0.667 / 1.033 | The framing corners separate from the collapsing code. |
| V13 | 3–4.6 | 3.267 / 3.883 / 4.183 | The summary frees space before the presentation zoom. |
| V14 | 3–7 | 3.800 / 5.067 / 6.900 | The face passes through neutral. Isolate the phone before timing it. |
| V15 | 0–1.4 | 0.180 / 0.660 / 1.230 | The collection keeps changing. Measure a single cell to find its loop. |
