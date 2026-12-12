# Design decisions from collection A

The collection leans toward compact instruments and mobile flows. Use its hierarchy and interaction ideas across platforms. Scale density to the task. IDs refer to the [visual index](atlas.md). All geometry below is approximate. Screenshot pixels describe the supplied artwork. Suggested implementation sizes are starting points for an original product.

## Choose a composition

| User question | First read | Supporting structure | Examples |
| --- | --- | --- | --- |
| What is happening now? | A live value with its unit | One track or indicator, then controls that change this activity | A01, A06, A13, A79 |
| Where am I relative to a target? | Current value and the distance to the goal | A shared scale, labeled target, explanation and relevant next action | A22, A39–40, A41 |
| What changed? | A meaningful difference over a named period | Matched plots and precise aligned values, with detail on selection | A29–30, A54–57, A77 |
| What should I explore? | A recognizable cover, object or scene | Stable caption positions, a clear selection, nearby alternatives | A17, A20–21, A70, A78 |
| What will this adjustment do? | Preview and current setting | Direct manipulation plus precise input, consequences, then save or cancel | A07, A26, A51, A66 |
| What do I do next? | Task or benefit in plain language | One relevant illustration, short explanation, input and reachable action | A31, A49, A56, A67, A72 |

Choose the composition before the finish. For example, a flight search needs editable fields and a coherent itinerary (A73). During the flight the same product can reduce to destination, ETA and status (A65). A plane image earns space when identifying or anticipating the trip. It competes with the departure picker during editing.

## Proportion and rhythm

- **Compact to expanded.** In A01 the black recording surfaces are about 650 × 91 and 890 × 202. The width grows by 37% while height more than doubles. The status survives, the symbol gives way to controls, and the added space supports a ruler. In A06 the compact and expanded readings stay identical while progress changes shape. Keep one source of state across sizes. Choose the most useful subset for each available region.
- **Nesting.** A07 has a roughly 528-wide body and 482-wide inset rows. The side inset is about 4.4% per side. In A05 the score starts about 44 into an 820-wide panel. In A72 the buttons sit 48 inside a width of 1179. Start phone layouts with 16–24 logical units of gutter and tune to the text and native margins. Keep the leading edges of headings, values and actions related. Charts can bleed to the edge when labels remain safe.
- **Spacing.** Try 4–6 between value and caption, 8–12 between siblings, 16–20 inside groups and 24–36 between sections. Let one larger gap separate an illustration from the task. Use flexible space there so it collapses first under keyboard, zoom or short windows. Keep input, error and recovery together.
- **Shape.** A circle suits an isolated, familiar command. A capsule fits a short action or ongoing state. Use a softer rectangle for multiline content and a shared flat surface for rows. For parallel concentric curves, start the inner radius at outer radius minus inset. Compare the diagonal gap with the straight edge. In A32 the inner fill stays about 19 pixels from the outer shell in both states. Nested items that serve different functions can have independent shapes.
- **Alignment.** Fit a triangle, bolt or irregular glyph by its visual mass inside a stable target. Match glyph stroke to neighboring type. Keep numerical columns trailing-aligned, decimals stable, units close and quieter, and targets readable. Test transitions such as 9:59 to 10:00 and 99 to 100. Reserve enough space for localized currency and negative signs.

## Type and material

Start with system text styles. For a phone concept without an existing scale, try 15–17 for body and actions, 12–14 for supporting text, 22–32 for a section or page title and 40–64 for a singular reading. Adjust for the font's visible height, available space and user text settings. Use tabular figures for live changes. A large regular numeral can lead without heavy weight. A short bold heading works well when recovery or commitment needs emphasis.

Choose a distinct type treatment for a reason. A30 uses high-contrast serif numerals to slow down a daily reflection. A57 uses small monospaced labels to align telemetry. A41 builds both digits and gauge from dots. Give stylized readings an accessible text equivalent and switch to conventional figures if strokes merge at actual size. Keep body copy in a readable face. Test non-Latin shaping before changing tracking.

Representative JPEG colors sampled from this batch follow. Use semantic roles and check actual contrast after compositing.

| Use | Samples | Application |
| --- | --- | --- |
| Dark surface | #000000 A01, #141414 A05, #1A1A1A A07, #262628 A06 | Select the base, group and control levels the task needs. Separate adjacent rows with spacing or an inset hairline. |
| Light surface | #FFFFFF and #F2F2F2 A49 | Dark text, pale field wells and a raised white inline action. Preserve visible boundaries and focus. |
| Live signal | #FB403B A01, #FC9E1A A06, #40C761 A13 | Pair color with a shape, verb or unit. Preserve the same meaning across compact and full states. |
| Tinted instrument | #0CDCF8 on #184D6D A04, #51C5B8 with #1E1E1E A51 | Use a deeper relative of the signal for a track or invert a small display area. |
| Bright selection | #9AFE82 A38, #E9FD60 A71 | Use dark ink on the bright field and keep neighboring regions quiet. |

For a dark tool, start with opaque surfaces. Use a thin edge when adjacent tones merge. For atmospheric pages, place a single light source behind the subject and fade to a stable reading area (A25, A28, A44). For translucent overlays, check the most difficult frame underneath and provide an opaque equivalent. Confine bloom to an emitting part, cursor or endpoint. Keep a crisp core. A dim screenshot caption, blurred number or cropped label is a cue to improve legibility.

## Make the graphic tell the truth

- **Progress.** Use a perimeter when the center is occupied, a line for precise relative position, or segments for countable steps. Choose elapsed or remaining consistently. For a rounded path, measure its full centerline length and draw the fraction along it. At zero, hide the filled stroke so a round cap cannot create false progress. Close the seam at full. Keep overflow and unknown totals explicit.
- **Scales.** Decide whether the needle or scale moves. Map the entire range, including both endpoints, to the same value as the readout. Label major intervals and shorten minor ticks. Fade peripheral ticks only. At either extreme, clamp the label inside the plot while keeping the marker at its true position. Offer step or keyboard adjustment for precise values.
- **Comparison.** Give related series a common origin, interval and unit. Use line position for trends, aligned bars for magnitudes, a matrix for evenly sampled events, and a marked interval for a gap. Keep missing and zero distinct. If a matrix represents a fraction, define its denominator and rounding. A five-cell battery at 85% has four full cells and one quarter of the last cell. Keep the exact percentage visible.
- **Interpretation.** State the time window, current value and relevant benchmark. Distinguish stale, estimated and measured values. In A39–40 the displayed shortfall cannot be derived by simply subtracting current from target. Label any projected benchmark explicitly. In A58 a yearly choice has an ambiguous monthly suffix. Reconcile price, period and total before shipping. Treat all sample copy and numbers as illustrative.

## Build the interaction around the state

These behaviors are design recommendations inferred from stills. Timing and implementation are unspecified.

- **Live activity.** Show identity and status while compact. Expand to reveal the precise reading, a reversible action and a separated end action. On pause, freeze the relevant measure and change the action to Resume. On completion give a concise outcome. Keep controls reachable when the layout changes. Use system-provided regions for native live activities.
- **Adjustment.** During a drag, update the value, preview and consequence together. On cancel restore the prior value. For a device, distinguish a local preview from acknowledged hardware state. Keep a retry path for disconnects. Provide an alternative to hold, drag or motion-only commands.
- **Setup.** Keep one focal object across steps and vary its state. Let the title name the task. Explain why information is needed near the field. For codes, expose one logical input with paste, autofill, correction, resend and expired-code feedback even when the digits appear grouped. Keep the destination editable.
- **Collections.** Use aligned rows for comparison, a grid for independent visual objects and a rail for browsing siblings. Show a partial next item only where more items really exist. Preserve selection and scroll on return. Give meaningful alternatives to swiping. Keep an empty collection distinct from loading placeholders.
- **Feedback.** Use the smallest surface that explains a problem. Keep recoverable voice or network errors beside the affected action. Use a full screen when the entire task is blocked. Preserve progress, explain what remains available, and make retry safe. Keep permission deferral, cancellation and dismissal clear.

## Review at real size

Read the composition at thumbnail size, then inspect at normal size. Can someone identify the focal value or task, understand the unit and act? Check an extreme value, long label, large text, light and dark treatments where supported, reduced motion, and a failure path. For a custom chart compare the plotted result with known data at zero, midpoint and maximum. For an expressive screen remove the backdrop temporarily and check that labels and controls still explain the task. Fix the hierarchy before adding visual effects.
