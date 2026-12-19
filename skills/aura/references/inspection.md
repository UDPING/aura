# Visual checks against the references

For a critique of generic styling, start with [Design judgment](judgment.md). Use the comparisons below to test individual visual decisions.

Use one appropriate sheet when choosing or checking a design. The left crop shows the source detail. The right crop removes color and softens detail to expose competing shapes. The captions are prompts for judgment. Narrow crops may exclude controls or captions. Check the original [A](atlas.md) or [B](stills.md) board before drawing conclusions about the whole screen. Grayscale blur is a composition aid. It cannot certify contrast, accessibility or how someone will perceive the product.

| Contact sheet | Compare |
| --- | --- |
| [A01–18](optics-1.jpg) | A04's pause ring and A06's perimeter. In A13 the bright tip can become a stronger focal point than the number. Decide whether activity or exact level deserves that emphasis. |
| [A19–36](optics-2.jpg) | A24's white voucher dominates a dark stack. A30's large score survives softening. A31's digit ornament recedes. Decide which element should remain identifiable at a glance. |
| [A37–54](optics-3.jpg) | A37's identity survives inversion. A41's dim dots lose separation. A54's fraction recedes before the currency symbol. Preserve meaningful precision in the normal view. |
| [A55–72](optics-4.jpg) | A61's light panel leads by area. In A68 two green regions compete. In A69 two large numbers need different roles. Identify one statistic as milestone and the other as measured time. |
| [A73–79 and B01–11](optics-5.jpg) | A74's ring frames a recording, A78's cursor interrupts a matrix. B07, B09 and B11 have related geometry but the apparent weight of the separate command changes across fills. |
| [B12–29](optics-6.jpg) | B14's stop command stays distinct by inversion. B16's light preview may draw attention away from the actual selected appearance. Check the selected boundary independently of preview brightness. |

### Three checks that catch polished mistakes

- **Compare the arithmetic to the picture.** A76's lower-right matrix appears to show 20 filled circles out of 24, or about 83.3%, beside 82%. Rounding to the nearest whole circle can explain it. If exactness matters show 19 full circles plus 68% of the next one or use a continuous bar. B24's storage figures do not reconcile. Define whether a segment is a count, a fraction or decorative texture before drawing it.
- **Test a rank reversal.** B29's dark backing series is easy to cover when the foreground value is larger. Try 1 versus 3, 3 versus 1, equal values and missing data. Compare A55. If one disappears, separate the series or add a clearly labeled reference marker.
- **Test legibility where motion crosses content.** Sample B08 at 0, 25, 50, 75 and 100 percent, including a split through a thin letter. For A66 compare the same label at both light extremes. For B07 and B11 select every tab with the longest translation. Inspect the moment when both old and new labels might appear.

## Where motion actually occurs

Pair these maps with the [timestamped strips](motion.md). The maps pick up redraws, camera shake, cursor movement, light, edits and compression as well as object motion. They do not measure gaze, velocity or how much animation an interface should contain.

- [V01–05](change-1.jpg) · V01's biggest shift occurs at the final threshold around 2.42 s, well before the clip ends. V02's central shaft is quieter than the ruler. V03's six changing letter positions remain apparent even once the wells merge. V04 concentrates around the path and active baselines. V05's most abrupt change is the ring disappearing near 14.91 s. Avoid interpreting disappearance as progress returning to zero.
- [V06–10](change-2.jpg) · V06 briefly leaves an almost blank contracting shell around 1.93 s. Preserve a state cue through that midpoint. V07's needle separates two moving fans. V08 has recurrent motion in a very small area. V09 has an extended wait and one large exit around 9.54 s. In V10 the CTA edge changes along with price and benefits. Keep the purchasing target from moving under a finger.
- [V11–15](change-3.jpg) · V11's second throw around 7.07 s reveals the image beneath before the new metadata is easy to read. Transfer focus after commitment. V12 shows significant movement after the earlier result, during reacquisition. Debounce duplicate recognition. V13 and V14 show broad changes from filming and zoom. Measure in device coordinates if precise travel is important. V15's silhouettes change rhythm across rows. Test a single loader in context.

**Reading the maps.** For all 6,767 decoded frames the selected UI crop was scaled to 240 pixels wide. For each adjacent pair take the largest absolute RGB channel change per pixel and subtract 10 levels, clamped at zero. The chart plots the mean of this residual at each frame time relative to that clip's peak. Three images bracket the peak by about 0.18 s. The heatmap sums spatially reduced residuals over the clip, using square-root brightness and a local maximum. The percentage counts crop pixels with a residual of at least 36 at least once. Crop sizes, clip duration and frame rate differ. Use within-clip patterns, never a percentage target or a cross-clip ranking.

## Review a new render

Use [proof.py](../scripts/proof.py) with Python 3 and Pillow when available. Run from the skill folder. It works offline and creates a new PNG. Use clean captures with identical viewport, scale and fonts for precise comparisons. Flatten transparent content onto its true background before comparing. For unrelated designs, crop to equivalent task regions and omit the difference flag.

```sh
python3 scripts/proof.py reference.png result.png --width 360 -o comparison.png
python3 scripts/proof.py before.png after.png --diff --ground black -o transition.png
python3 scripts/proof.py target.png render.png --diff --crop 48 292 984 168 --threshold 12 --width 984 -o ruler.png
```

Open the output. Each row has a color view, a gray view and a softened gray view. With two equal-sized inputs, the last column adds a half-opacity overlay above a map of absolute channel differences. Coincident edges look single. Doubled static labels indicate movement or metric changes. Bright changes outside the intended region merit inspection. Inspect actual-size captures for the final judgment. With no Pillow, compare screenshots directly at equal width and squint for broad shapes.

For close matches, use the crop command with your own x, y, width and height in original capture pixels. The example uses B03's ruler. With --diff the tool prints JSON measured before resizing, using the largest absolute RGB channel change at each pixel after flattening. The threshold affects counts and bounds only. Zero includes every difference. The right and bottom bounds are exclusive and use the original capture coordinates. Null bounds mean no pixels exceeded the threshold. Compare inputs in the same color space. A nonzero threshold can help isolate compression noise, but can also conceal small color differences. The percentage is an inspection aid, never a quality grade.

For [Moonrise Bay](tide.html), compare low and high. The waterline, reflection, number, cursor, status and selected button should change. The title, button bounds and chart axes should stay put. Drag through midnight and verify the time wraps without the cursor jumping. The moon leads at a glance, appropriate for an atmospheric study. A working tide table would instead lead with time and height and use less artwork.

Fix the most consequential discrepancy first. Repeat the same capture. A faithful implementation can have small pixel differences from type rasterization. A visually close implementation can still fail if a hit area, amount, unit or recovery path is wrong.

## Learn from a new batch

1. Inventory every supplied item by stable ID. Separate current state, explicit target, inspiration and presentation mockup. Keep existing IDs when adding studies. Flag repeated exports and missing or unreadable items. State which originals, reduced boards, sampled video frames or adjacent frames were actually inspected. A contact sheet establishes broad relationships. Reopen source crops for measurements.
2. For each distinct example, identify the user decision and trace the eye from the first salient element to the action. Locate the largest empty interval and the tightest related group. Check type, optical alignment, density, inset, silhouette, icon weight, color roles, contrast and material boundaries. Cite a specific region. Separate observation from estimates of fonts, dimensions, animation and behavior.
3. Compare with the nearest earlier example and a counterexample. Extract a rule conditional on the task, a failure case and a way to test it. A formula or a state relationship usually transfers more reliably than screenshot pixels. For time-based work isolate the event from camera movement and inspect the before, handoff and settled result.
4. Try the rule on a different product with a longer label, missing value, crowded state or reversed interaction. Revise it when it breaks. Record durable findings in the relevant guide when maintaining the skill. Keep source-specific detail in linked studies, omit private captures and identifiers, and avoid copying third-party art into an implementation.

## Check an area that must stay still

From the skill directory, use Python 3 with Pillow 9.1 or later. Compare the same data, dimensions, insets, text scale, scroll, color space and pointer position. Wait for fonts, remove unintended hover and freeze unrelated dynamic content in the fixture. Use new output names. These example capture-pixel bounds are for the 1320 × 936 dispatch demonstration with its default selection and a second detour preview. Measure your own before reuse.

```sh
python3 scripts/proof.py before.png preview.png --diff --fixed 0 0 1320 168 --fixed 68 332 735 390 -o stability.png
```

Each repeated `--fixed X Y W H` checks a full-capture region, incompatible with `--crop`. Exit 0 means no region exceeded the threshold. Exit 1 means at least one changed. Both write a proof and print JSON. Exit 2 indicates invalid arguments or unreadable inputs. A changed preview outside these regions is expected. A committed reroute should change the jobs region. Inspect the map rather than loosening the threshold to mask unexpected drift. Without Pillow, align screenshots on stationary anchors and alternate the views.
