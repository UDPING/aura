# Color, optics and proportion

Use [A](atlas.md) and [B](stills.md) to compare the same job at different sizes. Measurements below describe the exported JPEGs approximately. Logical sizes are proposed starting points. Adapt them to native controls, the actual typeface and input method.

## Art direction from the task

Sketch the same brief three ways before committing on an exploratory task. Change the structure each time. For a tide forecast try a shore silhouette with the next high water time, a precisely labeled time series, and a circular complication with rising or falling and height. Choose by the decision someone needs to make. A photographer planning a shoot needs the time series. A glance at the wrist needs direction and time to the next turn.

Take one structural idea, one material and one behavior from different sources. For example combine the interrupted columns of A78, the pale reflected light of B29 and the fixed index of V02. Make the interruption occur at the selected time. Make the reflection terminate at the measured waterline. The image now explains the interaction. Remove anything that would look equally plausible on an unrelated product.

- At 10% scale, look for one identifiable silhouette, a clear weight distribution and a resting area. Flip the composition horizontally to catch accidental imbalance, then restore reading direction.
- At actual size, follow the path from the decisive reading to its unit, evidence and next action. Cut any ornament that attracts attention earlier without helping that path.
- At 200%, compare corner gaps, clipping masks, baseline drift, stroke joins, gradient seams and the endpoints of tracks. Return to actual size before judging weight.

## Build a palette by role

1. Compose in grays first. Separate ground, surface, raised control, body ink, secondary ink and focus. A05 uses a barely raised field because row alignment does the grouping. B05 needs a much brighter edge because it carries selection.
2. Choose a harmony. For a single physical quantity, let a darker relative of the same hue carry the track (A04). For atmosphere, drift through neighboring hues like blue to violet (A75). For a decisive event, pair a cool field with a small warm cursor (A78). For a playful family, tint the ink toward the shadow hue and use lighter, lower-chroma relatives for large fields (B23). For ordered severity retain named thresholds and position (B19).
3. In OKLCH, adjust lightness L for hierarchy, chroma C for intensity and hue h for identity. As a starting experiment, hold hue steady, reduce neutral C below 0.02 and step surfaces by 0.04–0.08 L. Raise C on the active mark. For a quieter background, reduce C before darkening. Compare on both actual grounds since adjacent colors change apparent brightness. Equal L says little about a tiny line's visibility.
4. For a gradient, set the two ends and inspect the midpoint. Opposing hues can turn muddy through gray. Choose an intentional neutral midpoint for diverging data or route through a neighboring hue for luminous artwork. For sequential data, check that lightness remains ordered in grayscale. Reduce chroma until in gamut at each lightness. Test the shipped sRGB fallback too.
5. Assign distinct tokens to action fill, ink on action, selection, live signal, warning, error, success and focus even when values coincide. B09 uses red for creation. If red also means delete, give creation a different hue or invert it. A71's bright lime can occupy an entire selected row because nearby rows are subdued. Multiple full-strength fields need a common quiet ground.
6. Build light and dark variants independently. In light mode use pale surfaces, darken colored text and refine borders. In dark mode raise surfaces slightly and lighten small colored marks. A glow adds apparent area. Reduce its opacity or radius before weakening the sharp core. Keep a solid fallback for transparency and high-contrast settings.

### Contrast bench

Representative flat color samples, rounded ratios for pure white and black against each swatch. These are calculated pairings, not whole-screen accessibility results.

| Reference and swatch | White | Black | Useful decision |
| --- | ---: | ---: | --- |
| A01 coral #FB403B | 3.56 | 5.90 | Black label on coral, or a coral recording symbol on black |
| A06 orange #FC9E1A | 2.09 | 10.04 | Dark pause glyph or orange progress on dark |
| A13 green #40C761 | 2.20 | 9.56 | Dark check with a text status alongside |
| A71 lime #E9FD60 | 1.12 | 18.68 | Invert all selected-row ink including the trailing icon |
| B03 ice #ADC6FF | 1.71 | 12.30 | Dark ink on Done, blue active ticks on charcoal |
| B05 mint #01F2A1 | 1.48 | 14.22 | Black check inside a mint disc |
| B07 violet #543AFD | 6.18 | 3.40 | White icon and label |
| B09 red #FF3A3B | 3.55 | 5.92 | White plus can work, switch small labels to black |
| B11 blue #1A5EFD | 5.17 | 4.06 | White ink, recheck any lighter rim behind it |
| B14 teal #3DBDAE | 2.31 | 9.09 | #1E1E1E instrument digits yield 7.22 |
| B23 orchid #F5C1FF | 1.50 | 13.95 | Try deep aubergine ink |
| B26 cobalt #064DDD | 6.75 | 3.11 | White weekday |
| B26 violet #5A3EC7 | 7.12 | 2.95 | White weekday |
| B26 pink #F43F8E | 3.53 | 5.95 | Swap to black or darken this edition |
| B29 sky #A5D2FB | 1.59 | 13.21 | Strong on black, needs a darker variant on white |

For web AA use 4.5:1 for normal text, 3:1 for large text (18 pt regular or 14 pt bold and above) and 3:1 for essential graphical marks and control indicators against adjacent colors. Compare unrounded results. Small fine type benefits from headroom. Never encode a required distinction by color alone.

Compute from final sRGB backgrounds and foregrounds. Normalize each channel to 0–1. Linearize c as c/12.92 up to 0.04045, otherwise ((c+0.055)/1.055)^2.4. Relative luminance Y = 0.2126R + 0.7152G + 0.0722B. Ratio = (lighter Y + 0.05)/(darker Y + 0.05). Use the solid intended stroke color, avoiding antialiased edge pixels. For glass, alpha or images, capture the background with the foreground hidden and compare across the full glyph footprint at each extreme. Check hover, focus, selection, scroll and transition midpoints.

**Two repairs.** B08's moving yellow fill can bisect a word. Render two precisely coincident ink layers clipped at the same progress coordinate, expose one accessible name, and put the label above the track at narrow widths. A66's white lamp can erase a white label. Keep the lamp on its own plane and settle labels onto a predictable darker shelf. Adding a shadow alone leaves the underlying contrast variable.

## Icon drawing and optical weight

| Role | Visible size to try | Treatment |
| --- | --- | --- |
| Inline status or unit | 12–16 | Simplify counters, align to cap height, keep 4–6 to the value |
| Desktop toolbar | 16–20 | Start at 1.5 stroke on a 20 grid, group related tools 6–8 apart |
| Touch row or tab | 20–24 | Try 1.75–2 on a 24 grid, center in an independent hit area |
| Standalone command | 22–26 | Clear silhouette on a 48–56 field, one action per target |
| Illustration or state emblem | 64–112 | Redraw for the space, preserve the recognizable contour |

Use the host symbol family and its optical sizes first. When drawing a family, set a common view box, live area, cap, join, corner logic and perspective. On a 24 grid try a 20 diameter circle, 18 square and 20 × 16 landscape shape. Compare the actual ink together at 1× and 2×. A square fills its corners and can feel heavier. A triangle may need a small shift toward its point. Adjust the drawing by 0.5–1 units while leaving target centers fixed. Snap straight edges at the final raster scale. Keep round curves smooth.

- Compare filled and outline states side by side. Retain the same centroid and recognizable negative spaces. Cut internal detail before thinning strokes. Test search against zoom, bookmark against receipt, pause against stop, and each of B09's three play outlines without labels. Add persistent text where guessing remains.
- Mirror back and forward with reading direction. Consider the actual coordinate system for media, compass, charts and hardware. Keep logos and literal objects faithful. Pair each icon-only command with an accessible action name. Hide duplicate decorative art. Expose selection separately from the name.
- Aim for at least 44 × 44 pt on iOS, 48 × 48 dp on Android and a generous 44 CSS px touch target on web where space allows. Preserve native desktop density for precise pointers. Hit rectangles must never overlap. Make focus visible outside the silhouette and inside any clipping parent.

## Measure relationships, then recompose

- **Navigation B07/09/11.** Rail roughly 667 × 150, selected capsule 217 × 124, detached button 150, gap 22, glyphs 42–48. Scaling the rail to 60 high gives a 267-wide rail, 87 × 50 selection, 9 gap and 60 button. Total 336 fits 390 with 27 per side. At 320 with 16 gutters only 288 remain. Try four equal 56 slots, 8 gap and 56 command. Use persistent labels below icons if ambiguous and increase height to fit. Never shrink every target proportionally.
- **Calendar B05.** In the original export, a 635 px span holds five dates around 103 px wide with 30 px gaps and three slots around 196 px wide with 23 px gaps. The [reduced B05 board](stills-1.jpg) shows the same span at about 375 px. For a match use the ratios against the actual strip width. The following is an adaptation. At 358 available, five columns with 12 gaps give 62 each. Three slots with 8 gaps give 114 each. At large type, measure the widest localized time plus padding and drop to two columns as soon as it fails. Keep chronological reading order.
- **Instrument B03/10.** In B03 the 984 × 168 well has 24 tick pitch and roughly 54/27 major/minor heights. In a 328 × 56 version try 8 pitch, 18/9 heights. Reserve equal end zones for the value and reset to keep the index centered. B10's 29 thumb in a 78 well becomes about 21 at 56 high. Expand the invisible drag area. At narrow widths show fewer ticks with the same step.
- **Settings B16.** A roughly 574 panel across a 636 screen leaves 31 per side. At 390 this suggests 19 gutters, 52 rows and 20 icons. Start labels on one vertical rail, run separators from that rail, align accessories to the other edge. Grow rows for wrapped content and move long values below labels.
- **Plot B29.** Bar width 36 over pitch 96 occupies 37.5% of each interval. For seven days in 336, pitch is 48 and bar width 18. Center labels under the bars. Preserve exact baseline and magnitude even for values shorter than the end radius. Reduce radius to half the actual height. Zero has no cap.

For type, test a phone set of 13/18 supporting, 16/22 body, 22/28 section, 32/36 title and 52/56 reading (size/line height). Adjust to metrics and native text scaling. Match baselines across numbers and units. Use tabular figures for frequent changes, proportional text for prose. Reserve the widest formatted value including sign, separators and unit. Try 100%, 200%, a two-line translation, Arabic or Persian plus Latin units and CJK weekdays. Preserve joining and bidi isolation. Collapse optional art, then reflow, then scroll before truncating a decision.
