# Still studies · A01–A79 and B01–B29

Find a candidate in the [decision index](index.md), [A catalog](atlas.md) or [B catalog](stills.md). Search here for a heading such as `### A07`. The linked sheets are the visual evidence. The **first paragraph** describes the image. The **second** explains where its approach transfers and what to test. Reuse the relationship in a new design. For an explicit match, compare with the supplied target before changing any observed detail.

**Scope.** 108 labeled presentation crops, including two repeated compositions. Each A sheet is 1500×1560 with three columns of 500×520 cells. Each B sheet is 2000×1100 with four columns of 500×550 cells. Read across then down. Trailing blank cells have no IDs. The six 1410×1128 optics sheets compare details in color and softened grayscale. These are derived views. Phone bezels, backdrops, montage offsets and cast shadows may sit entirely outside the product.

**Measurement.** Each entry gives source image size followed by fitted size on the linked sheet. To locate a crop, center the fitted image in a 484×470 area for A or 484×500 for B. The area starts 8 pixels from the left and 40 from the top of its cell. For each matched region, the mean absolute difference between the resized JPEG and the decoded sheet was under 4 on a 0–255 scale, averaged across pixels and RGB channels. Other lengths are approximate sheet pixels within that crop, unless marked as source pixels. Hex values are samples or representative tones from decoded pixels, subject to compression, antialiasing and compositing. To resample a flat fill, take a median inside it and compare with the nearest supporting plane. Check real contrast on the final background.

**Confidence.** Individual JPEGs matched all 108 entries. Full-image pixel comparisons, native-resolution detail crops and inspection of the sheets informed the observations. For **B27**, comparison used only non-sensitive areas of the redacted crop. The source footer and private values were excluded. A05 and A48 share one design with nearly identical exports. A09 and B13 share identical decoded pixels. This leaves 106 distinct A and B compositions including B27. A64 and C81 share a source file. The crops establish relative size, layering, content and visible states. Font files, actual device size, density, tap area, animation timing, state order, true data semantics and unseen breakpoints remain unknown. Proposed behaviors and tests below are design recommendations. Never infer a transition from adjacent stills.

## A01–A09 · [Board 1](board-1.jpg) · [Optical comparisons](optics-1.jpg)

### A01 Recording controls

1200×675 → 484×272. A 262×36 black recording strip pairs a red dot with a camera. The 359×81 version repeats the dot beside elapsed time. Two mirrored scales bracket speed. Their red center ticks are twice the length of the others. Separate circular pause and stop wells follow. The square stop center (#FB403F) shares the indicator's hue but gains area and a dark red surround.

For live capture, hold the timer's leading edge stable within each state and reserve the longest duration. Verify that pause and end remain distinguishable in grayscale and after an interruption. Compare the two-state charging strip A13.

### A02 Local clock

1200×1200 → 470×470. A 313×313 slate face (#33363B) carries a low-contrast map. A bright point (#FD325F) sits left of center on a vertical rule that continues through the bottom time scale. The rule passes between the separator and the 4. Block numerals occupy the lower left. The small place label balances them diagonally.

For a world clock, register point and scale to the same coordinates, let the map disappear at low contrast and keep the time readable without it. Test a long place and midnight rollover. Compare A30 for a slower typographic rhythm.

### A03 Activity summary

1200×900 → 484×363. The black 336×145 surface has roughly 18 pixels of left inset. The date and two icons share that edge, with short readings beside the icons. Three thick arcs rise from the cut lower right with tiny endpoint numerals, including green #5CE14A. The arc endpoints are lighter discs carrying dark numbers. A white circular total dominates even with color removed.

Use this crop to prioritize a composite score. Precise comparison needs labeled values outside the arcs. Try equal endpoints and a three-digit total without obscuring either. See A05 for aligned comparisons.

### A04 Preset timer

1200×900 → 484×363. Three small presets sit above a 336×168 black timer. The selected preset repeats the blue of a nearly square inset. Its saturated cyan stroke (#0BDEF9) surrounds pause. A quieter rectangular stop sits under the time, across the center seam.

Use the inset when one hand frequently pauses a countdown. The remaining 16 min 15 s represents about 81% of the selected 20 minutes, close to the visible arc. Derive the ring and time from one timer. Test a changed preset during pause and a last sliver near zero. A06 gives cancel much more weight.

### A05 Training score

1199×1102 → 484×445. A 330×194 panel (#141414) gives the large score and dot field roughly two fifths of the width. Four right-aligned measures share fine dividers and muted circular pictograms. Only six dots in an 11×8 field light up in yellow. The figure reads 13. In the source, dot centers are about 20 apart and the icon circles about 55 across.

Treat the dots as illustrative unless their mapping is known. Separate unit widths from numeric alignment and test a four-digit measurement or missing reading. Compare A03 for an aggregate first read. A48 repeats this composition.

### A06 Countdown perimeter

1199×815 → 484×329. An orange line (#FE9D19) turns around a roughly 358×154 black panel inside its rim. A dark run turns the upper left corner and a separate gap interrupts the top center. A dim bell time sits over the much brighter countdown. The centered digits sit between equally sized pause and cancel circles. Above, the small version moves progress into a ring.

Use a normalized closed path with inset rounded corners. Check the start seam, cap overlap at completion and remaining time under large type. Keep cancel spatially distinct from pause. A12 strips the same idea down to a reading.

### A07 Split payment

960×1200 → 376×470. A compact black panel about 207 wide groups the amount and ruler, percentage choices, party count, two computed lines and a broad action. Light fill shows selection. Green marks the tip and the check on the paid receipt (#14E49A). The arithmetic shown is 40 plus 8 split into two shares of 24. The receipt emphasizes 8, making the charged amount ambiguous.

For allocation, recompute all three displays together and show who absorbs rounding. Test an indivisible total, one payer, failure and a second press during submission. Compare A32 for an action without monetary stakes.

### A08 Radio dial

1199×823 → 484×332. The left edge cuts across a gold band (#FAA800) about 47 wide at its horizontal index. Paired pointers and a second fine tick arc meet the level of the large frequency. A ghost leading zero keeps the digits in place. The station label and gold FM agree, yet a tiny AM sits on the inner index. This needs clarification before implementation.

Use a shared angle function for ticks and fill with an independent numeric readout. Provide step input for exact tuning. Check the last station, a band switch and lost contrast on minor labels. B03 straightens the scale.

### A09 Finance widgets

1200×900 → 484×363. On gray #C6CBCF, two columns hold examples about 146 pixels wide. The tallest cards add a sparkline or weekday bars. Smaller strips trade that area for identity and a trailing button, change indicator or alert. The pale strips include surrounding system chrome. Two nearly identical currency strips appear within the montage. The chart price uses a decimal comma while the gain uses a point.

Define which value survives each width. A green gain and a green purchase affordance need explicit signs and verbs. Test a loss, stale timestamp, long currency and alert-only mode. B13 repeats this board. Compare A10 for audio.

## A10–A18 · [Board 2](board-2.jpg) · [Optical comparisons](optics-1.jpg)

### A10 Audio controls

1200×900 → 484×363. Black modules on #C8CBD0 range from a three-icon vertical stack to a 157-pixel-wide paired-device display. Thin vertical preference bars use the same colors as the horizontal genre tracks in favorites. The plot orientation and labels change. Two earbud images face inward, so charge sits on their shared axis. White inversion picks one transport group out of the darker rail.

Use consistent genre keys across views and keep playback state independent of navigation. Try unequal battery levels and a long track in the narrow transport. Compare B08 for a horizontal player with more title space.

### A11 Live activities

1199×669 → 484×270. Three staggered columns repeat widths around 130. A track bends beside lap times, a blue (#344B7C) orbit arches over a cone, a cable exits a car and a waveform rises over playback controls. Near-black panels share rounded ends, but the data governs each silhouette. Cropped top and bottom modules suggest a gallery.

For compact status, choose a path whose shape actually encodes route, range or progress. A generic waveform could imply nonexistent measurements. The miniature brew example puts the drink on the left and 16s at right. A14 reverses these and shows 15s. Test which users need to see first.

### A12 Minimal interval

600×846 → 333×470. The upper dark region contains a roughly 196×76 outline timer. The lower 210 pixels are blank white. A red stroke (#E9313C) ends below the small gray unit and resumes near the left midpoint. Bright 20 and the much smaller unit share a horizontal center of gravity.

Recreate the path on one track. Test short and long intervals and whether the unit survives dim display settings. Exclude the white presentation area from a component extraction. See A06 for the actionable version.

### A13 Charge estimate

1200×675 → 484×272. The smaller pill separates a lightning glyph from the number. A wider 359×81 strip puts #40C75E along a narrow track. Its illuminated head widens just enough to hold glyph and value while an estimate stays outside the track at right. The gray remainder is still visible.

For device status, clamp the label inside its lane at both extremes and keep charge separate from time remaining. Test 0, 100 and an unknown estimate with glow disabled. A01 uses the same mounting geometry.

### A14 Brew timer

1199×668 → 484×270. The 356×168 black timer fades vertical ticks at both ends. Orange bars near #E35E17 meet gray near center. Marks at 10 and 20 sit above. Below them, a bright square in a circular stop button separates the time from the muted drink label. Only the 5 in 15s is blurred.

Use an edge mask on the ruler alone. Keep the current reading crisp when stationary. Test if the active boundary remains clear without hue and if stopping mid-cycle has a visible result. See A11's miniature.

### A15 Pool pass

1200×1200 → 470×470. A blue face (#788BF1) sits near the top of a dark 313×313 backing. An upright white rule starts the session block. At right a second rule and faded partial title hint at another entry. The QR button starts flush with the first rule and extends under both entries. Four dots sit below the face, with the second bright.

For a sequence of passes, expose selected position and an alternative to swiping. Test one session, long translated times and the unavailable-code state. Keep the QR action clear of clipped neighboring content. Compare A17.

### A16 Morning check-in

1200×1500 → 376×470. A phone about 260 wide holds a nearly empty gradient from pale blue to white. The greeting sits low between cut blue and pink faces. A yellow face (#F6D890) rises through the bottom. Soft outer edges contrast with sharp eyes, including two star highlights. Black expressions point inward and carry more contrast than the supporting question.

For a gentle prompt, reserve a live text rectangle before positioning edge art. Test a two-line greeting and visible top controls on the pale sky. Leave dense forms outside this treatment. Compare the single face at A35.

### A17 Cover browser

1200×1333 → 423×470. A dark 350×160 window contains a frontal illustrated square about 140 wide with a pink (#EB8EA1) flower at its center. At least three partially visible neighbors on each side angle inward, lose width and darken toward the floor. The title and paler artist line overlap flowers. Both lose contrast before the cover silhouette does.

Anchor perspective, stacking and selection to the same index. Provide previous and next actions with a stable text alternative. Test a white cover, first item and reduced motion. A15 communicates adjacency with a much smaller reveal.

### A18 Sensor setup and readings

1200×1500 → 376×470. Three screens about 103 pixels wide step upward. The first uses concentric marks for alignment. The middle encloses a dotted digit in a magenta halo. The last gives a dotted reading clear space above a line and several luminous data tiles. A tiny yellow index and a central white knob repeat on the alignment and reminder controls. The pink surround approaches #C09EB6.

For guided setup, reuse the alignment center across steps. Keep units and status in solid type and distinguish an absent reading from zero. Too many independent glow centers compete in a monitoring grid. Compare A29.

## A19–A27 · [Board 3](board-3.jpg) · [Optical comparisons](optics-2.jpg)

### A19 Meditation journey

1200×1666 → 339×470. Three phones overlap along a descending diagonal over fine vertical stripes. Orange (#FF8032) concentrates at the calendar's horizon, recedes behind the figure in playback, then sharpens into a score arc. The orange bottom control changes its pictogram. Playback also separates hold-to-finish from a brighter break action.

For a guided session, carry one accent from atmosphere into controls and data. Verify the playback title on the brightest scene and the score when background imagery is unavailable. Keep the overlap in presentation only. Compare A25.

### A20 Film discovery and profile

1199×966 → 484×390. Two phones about 152 wide sit level on black. In one, artwork extends behind a tall condensed title. In the other, olive (#243507) surrounds a square avatar. Pale action pills interrupt both dark fades before short rows of colorful covers. The profile's serif name changes the voice. The second small avatar on the left repeats in the enlarged profile frame.

Tie the background sample to selected artwork but cap its influence before controls. Check an all-white poster, missing avatar and a long name. Use A21 to compare a detail view with more prose.

### A21 Game catalog

1200×1500 → 376×470. Two screens about 143 wide float above dim controller and music imagery. A bright vertical game cover dominates the left screen. The detail view expands its landscape across the top, then brings a green-tinted information panel (#424F35 near its title) up over it. A white play action precedes smaller related covers. The description names a different game from the title, a content error easy to miss at sheet scale.

Keep the selected subject recognizable across aspect ratios with two focal crops. Test a cover with no safe title area and keyboard or controller focus on the raised central action. Compare A20.

### A22 Step tracker

1200×1200 → 470×470. A cropped 306-pixel-wide black screen leaves a large gap under the profile line. The count is about twice the height of the goal. The main count, small goal denominator, secondary chips and white scan action share a leading inset of about 22 pixels. Two equal #1A1A1A measurement tiles below each carry a small colored mark.

Use baseline alignment for actual and goal. Check a five-digit total, absent connection and whether scan deserves priority over start in this workflow. Compare A28 for progress embedded in scenery.

### A23 First question, thread and saved items

1200×900 → 484×363. Three black views about 121 pixels wide sit evenly on #181818. A sparse first prompt draws attention to the composer. Color appears mainly in a product shortlist inside the denser conversation. The speech-bubble mark in the empty view repeats as the active tab. The thread replaces tabs with a bottom answer bar. The last view uses a three-column dark grid and a small white save action. Blank slots alone leave loading ambiguous.

For an assistant, keep the composer reachable above the keyboard and distinguish an empty collection from a failed response. Test a multiline draft, retry and a final row with one item. Compare A22's deliberate opening gap.

### A24 Referral code

1200×1200 → 470×470. A centered phone about 185 wide uses a left-aligned two-line invitation. A slightly tilted pale ticket with a grainy left edge (#EEEFF1 near its edge) introduces a spaced code and small copy control. A quieter three-step explanation separates the ticket from a full-width white invite action.

For sharing, keep the code selectable, separate copy feedback from sending and avoid tilting the hit region into its neighbors. Check longer codes, duplicate taps and a cancelled share. Compare A07's explicit completion strip.

### A25 Sunset forecast

1200×1499 → 376×470. Inside a 178-pixel-wide phone, a dotted arc crosses orange #F18D3B below a blue sky. A translucent information area begins near the horizon. The large event time sits below the brightest highlight. Two-column details and a small spectrum lead to a row of three related times. The middle repeats the sunset time under a quality label, weakening the mapping.

Use the horizon to divide illustration from reading. Anchor the marker to the represented interval and provide explicit times for every color. Test absent location, no event and a longer time format. Compare A19.

### A26 Inventory planning

1179×1168 → 474×470. Two scales of a scheduler show a #2F3034 summary above a darker editor. The stock bar has white, hatched and gray segments. The last takes about one eighth of the width despite a displayed count of 2 against 399 and 100. Below the quantity row, a lime interval between two pin labels stands out. The smaller view reveals the bottom commit action.

For planning, draw bars and labels from the same quantities. Check whether tiny segments require minimum visible widths and disclose any distortion. Test zero stock, crossed time handles and footer clearance. See A29 for a continuous trend.

### A27 Training challenges

1200×1200 → 470×470. A 266-pixel-wide device cuts off at the bottom. A stippled hand and star sit on a grainy dark background over a centered title. The lower half switches to a left-aligned recommendation and paired #1E1E1E cards. A short five-part indicator and a longer three-part indicator sit at different heights above aligned starts. The right card is clipped.

Use the illustration to establish a chapter boundary, then align task names and starts across the pair. Try three-line titles and enlarged text in a single column. Repeated hero art would compete with recurring tasks. Compare A31.

## A28–A36 · [Board 4](board-4.jpg) · [Optical comparisons](optics-2.jpg)

### A28 Activity landscape

1200×1200 → 470×470. A 190-pixel-wide phone puts four small scores in #4D6585 sky. A thin trajectory bows above the ridge, with endpoints 0 and 13,000. The current number, 8,336, sits below a thicker highlight spanning about two thirds of the arc. A serif encouragement line bridges the photograph and a dark lower panel.

Choose a photo with a quiet crest and a natural shadow for type. Calculate progress on the actual arc length. Test a new photograph and the last scroll position where floating navigation covers some prose. Compare A25.

### A29 Monthly body report

1080×1080 → 470×470. On two 190-pixel-wide devices, a white target and thin 92% appear at the bottom of one frame and top of the next. A radial plot maps two dimensions with curved text. A simpler yellow-green line below the repeated result stops before the grid ends. Teal icons (#00BC9B) mark advice.

Use the repeated result as a landmark in a long report. Name both axes and explain empty dates. Reserve the radial view for meaningful spatial relationships. The left header obscures part of a title. Check scroll and focus clearance. Compare A18.

### A30 Sleep comparison in Cyrillic

1200×1080 → 484×436. Two 164-pixel-wide screens put slender serif numerals above supporting sans text. Weekly mode shows seven stacked bars including #1999F0 blue and #FFD37A yellow. Daily mode enlarges the score until it overlaps a lunar horizon. The 01:06–09:35 range spans 8 h 29 min, while the adjacent duration reads 8 h 35 min.

Match script coverage as carefully as stroke contrast. Check date arithmetic, seven translated day labels, the hatched legend and a three-digit score. The daily curve provides context without another stack. Compare A28.

### A31 Verification code in progress

480×600 → 376×470. A centered #181818 card uses a ball of fine numerals as an illustration. Below the instruction and two-line explanation, four equal input cells about 44 wide stand apart from that texture. Three show large solid numbers. The fourth has both a light outline and a caret.

Give the decorative cloud no reading order. A single logical field can present four cells. Test paste, correction, invalid submission and keyboard height before reserving space for the illustration. Compare A56 for six digits.

### A32 Call booking hover

680×673 → 475×470. The states labeled default and hover share a black 307×82 outline with a thin top highlight. An inset about 9 pixels deep surrounds a lime gradient (#82FF43 to #9CFF2D). Its width grows from roughly 106 to 281. A dotted chevron and sentence give way to a centered phone glyph.

Keep a constant target, name and intent despite the graphic change. A handset alone may suggest immediate calling. In a redesign retain visible booking language, support focus and touch, and verify the result opens the promised flow. Compare A52.

### A33 Watch setup

600×600 → 470×470. Twin narrow screens on #2C272B keep the same dial center and hand angles. Twelve white marks dominate darker minor ticks. In the second, the case and strap disappear and three position dots lead to a two-by-two grid of preview complications. Small underlined actions share a baseline.

For a configuration preview, hold the reference dial steady as options change. Give preview cells explicit names and adequate targets. Test the difference between proceeding and skipping, including without swipe. Compare A15.

### A34 Adaptive counters

1200×917 → 484×370. Three black badges on #E3E0E9 are roughly 142, 113 and 92 wide but all 49 high. Faceted ends echo small white burst faces. Eye shapes differ between badges. A mono-style count includes a comma in the longest specimen and slashed zeros elsewhere.

Use fixed optical padding around the face and variable space for text. Test a locale with a narrow grouping space and a rollover across a digit boundary. A wink alone cannot convey status. Compare A53.

### A35 Phone sign-in

386×772 → 235×470. A vertical face capsule takes up much of the cool blue upper half (#1D3D63 toward the edge). Its short white strokes repeat the ends of the curved brand lettering. The lower black field fits a two-line heading, explanation, split country and number row, muted verification action and privacy link.

Keep prefix, input and validation visible when a keyboard opens. Reduce the decorative area first. A blank field and muted button do not explain a rejected format. Compare the warm provider sign-in at A44.

### A36 Pulse ranges

1200×900 → 484×363. A 190×190 dark module (#232323) has opposing luminous corner strokes outside a finer inner border. A bold current reading precedes two monospaced extrema. Tiny purple and orange marks recur at the low and high ends of vertical gray ranges. Green picks out the final reading.

For a compact report, retain explicit extrema and use the color link as reinforcement. The outer highlights dominate the chart in blur. Test at actual size with them removed and distinguish missing samples from zero. Compare A03.

## A37–A45 · [Board 5](board-5.jpg) · [Optical comparisons](optics-3.jpg)

### A37 Chat emblem

1080×1350 → 376×470. A small speech bubble repeats in three equal-height bands, black on #DAFF98, white on black and black on pale gray. Two vertical rounded cutouts balance a fine plus high on the left. A low pointed tail offsets their weight. All internal details use the background.

Build one silhouette with transparent counters, then test inversion, tiny sizes and low-resolution export. The plus resembles a command at toolbar scale. Avoid placing it beside a real add control without distinction. Compare A34.

### A38 Wallet summary

736×736 → 470×470. A 294×294 block has a lime top plate (#9AFE82) occupying about two thirds of its height, with four dark corner dots. Overlapping coin badges sit above a bold dark green balance. Smaller cents and a signed change leave the total dominant. A short vertical rule divides two equal black action regions.

Keep the total readable with a long currency code, negative change and hidden balance. Separate review from commitment when an action moves money. Compare A54 for another treatment of precision.

### A39 Savings trajectory, light crop

1200×853 → 484×344. A 212-pixel-wide partial phone places black text on #DDDDDD. A wide arc extends past both sides. The gap between a white arrow endpoint and a darker circular marker is picked out in #E32A31. One dashed and one solid guide project toward a centered shortfall statement and blue action.

Label current position, expected position and final goal independently. A schedule shortfall may differ from the total still required. Test equality, surplus and no forecast. A40 reveals the rest of the workflow.

### A40 Savings trajectory, dark full view

1199×853 → 484×344. The same values and construction as A39 appear on a 132-pixel-wide device. The arrow disc turns dark, the remaining arc shifts toward #262626 and the red bridge softens to #DA3D44. Two investment rows and bright bottom actions now compete with the smaller resolution link.

Use separate contrast checks for the red interval, dark marker and blue action in each theme. Confirm the bottom bar does not obscure the last row at large type. Avoid treating the extra rows as a theme difference.

### A41 Dot-matrix step goal

1200×1200 → 470×470. A reddish 178×178 face floats in black. Five-dot radial strokes in #E45433 and muted brown wrap around the current count and target. A small walking figure occupies the break below. Slashed zeros keep the number shapes distinct in a coarse grid.

For glanceable progress, choose the smallest spacing that stays open at device scale. Keep a readable solid equivalent for dense values and test 9,999 to 10,000. Compare A43, where dots carry illustration alone.

### A42 Continuous charging

752×752 → 470×470. A black 290×290 face with a narrow silver outline sits over a dark lake. At source size, the #02FF68 fill spans roughly 247 of 346 track pixels, consistent with the 72% label. A thin vertical marker aligns near the middle. The luminous fill draws attention away from the muted charging heading.

Use a clipped fill with a separate soft light layer behind it. Check 1%, 50%, 100%, charging paused and an unavailable estimate. The digits must remain clear with the light disabled. Compare A47's segmented battery.

### A43 Weather in halftone

1000×750 → 484×363. A near-black (#020202) 205×205 tile puts a thin large temperature opposite a short two-line forecast. Bold duration ends the sentence. A cloud resolves from sparse dots on the left into a bright mass at upper right. Below it four time and temperature pairs share aligned vertical separators. The fourth fades near the edge.

Vary dot radius on a fixed lattice and inspect for moiré at output size. Keep essential forecast text separate from any edge fade. Compare A41 and B06.

### A44 Provider sign-in

600×1200 → 235×470. The curved identity line, translucent face and dark lower region echo A35. Here red #740304 is concentrated above the face. A generous gap separates it from a single-line title and white provider button. A smaller privacy line sits clear of the home indicator.

For an account choice, let the actual sign-in method dominate. Keep the friendly face distinct from any verified biometric state. Check cancellation, unavailability and text expansion without displacing the privacy link. Compare A59.

### A45 Discount announcement

735×775 → 446×470. A black stepped ticket spans about four fifths of the white poster. Large modular percentage marks use tiny screen dots and contrasting gray blocks. The central wordmark and headline yield to the ticket, then a left-aligned explanation and smaller centered #0B24FB action. The copy repeats the discount.

For a promotion, keep the offer in live text. The coarse digit can be hard to distinguish at reduced scale. Test with imagery blocked and confirm the same offer appears at redemption. A50 treats the edge as an identity system.

## A46–A54 · [Board 6](board-6.jpg) · [Optical comparisons](optics-3.jpg)

### A46 Loan adjustment

1200×925 → 484×373. A centered 146-pixel-wide phone devotes over half its height to a translucent smiling form in green light (#54AB65), an angled speech bubble, condensed heading and five page marks. The amount, narrow white slider thumb and subdued continue button are below.

For consequential choices, put the amount, payment schedule and effect of adjustment ahead of reassurance. Provide exact entry and test extreme values, the selected option and the next review screen. A49 uses a related face with lower stakes.

### A47 Segmented charging

1080×1080 → 470×470. A roughly 282×282 black widget puts gray status above the estimate and an outlined battery. Four cells glow #00FF1F and the fifth is about half full. With equally weighted cells this would read about 90% against the stated 85%.

Treat each cell as a clipped fraction of total progress. At 85% the last fifth would be one quarter full. Test each boundary with the halo off and the percentage legible. A42 uses a continuous scale.

### A48 Training score repeat

1199×1102 → 484×445. Same composition, dimensions, score, six bright dots and four rows as A05. Two encodings differ in about 0.31% of decoded channel samples with mean absolute error below 0.006 on a 0–255 scale. No visible state change. The muted blue (#76ADBA) and purple (#8C76BB) discs use dark cutout icons.

Count the design once. For a theme adaptation compare icon interiors, dividers and aligned units at small size. Treat the negligible pixel variation as encoding noise. See A05 for the scoring ambiguity.

### A49 Invitation progress

1100×1375 → 376×470. A 178-pixel-wide white screen frames a blue (#63CEFE) smiling capsule between nested pale shapes. An avatar and check peek out at right. The task title precedes a link with a copy action, a divider and a search field. Two joined badges near the bottom express one of three people and 100 of 300 points.

Keep copy and contact selection separate. Explain what earns progress and check long links, denied contact access and duplicate invitations. The pale search hint needs its own contrast check. Compare A24.

### A50 Member tickets

1200×675 → 484×272. Three roughly 100-pixel-wide passes share a numbered top seal, curved member line, large emblem and curved date. The blue (#93D4FE) plate has angular notches, the black version outward scallops and the pale one inward perforations. The central emblems change while the text anchors hold.

For collectible passes, parameterize path, ink and emblem around a common text area. Check a long name and the pale silhouette against white. Keep any machine-readable area straight. A45 uses similar edge rhythm in a promotion.

### A51 Tuner with linear scale

1200×1200 → 470×470. A 313×313 instrument pairs a teal (#4CC2B4) pixel display with a dark ruler. The centered white needle sits four of ten subdivisions past 101, matching 101.4. The panel pairs an FM mark with a kHz-style unit. B19 labels a similar scale in MHz. Verify the band and unit together before reuse.

Use one step definition for readout, ticks and accessible controls. Align thin ticks to output pixels. Test stepping through an integer and switching bands. A08 spends more area on the sweep.

### A52 Community landing page

1080×1080 → 470×470. A wide 400×224 black page uses an underlying square lattice. Two uneven stepped shapes follow that pitch. The #E4FF40 left shape and charcoal right shape invert their ink. Detached squares and paired pixel chevrons repeat the construction. A centered menu sits between wordmark and contact.

For two distinct destinations, bound live headings inside the largest unbroken region. Test a line wrap, focus outlines and stacking. The dark option can look disabled. The image alone cannot establish a hover state. Compare A32's explicitly labeled hover.

### A53 Posting milestone

1200×1200 → 470×470. A white 312×312 reward card repeats a heavy 100 in a dark (#222222) 261×118 inset. Fine rules separate a short dash and three columns of tall slashed digits. Different vertical offsets, clipped adjacent figures and edge darkening suggest mechanical reels. The still gives no speed or direction.

For an occasional milestone, keep one clear text result and treat the reels as a decorative version. Verify a carry across all columns and an immediate reduced-motion finish. Compare A34 for a persistent count.

### A54 Earnings snapshot

1200×1200 → 470×470. A 276×276 #121212 module emphasizes the integer portion and dims three trailing digits. A green line (#5CFC8A) spans the width without axes. Yellow links the time window and a dot roughly 24% across the dashed rate line. The stated rate lies about 30% between the shown bounds on a linear scale.

Keep the amount, locale and precision unambiguous. Derive position from the actual range and distinguish a passive marker from a draggable control. Test a decline and a zero-width range. Compare A38.

## A55–A63 · [Board 7](board-7.jpg) · [Optical comparisons](optics-4.jpg)

### A55 Spending comparison

1199×1344 → 419×470. A dark 194-pixel-wide screen leaves open space above a rising staircase of orange squares (#FE652C near the peak). A second gray staircase extends farther right. Current and comparison month labels sit beside the respective heights. A centered daily amount and a bottom caption frame the cumulative view.

Use a common time origin and distinguish month-to-date from a completed month. An upward shape and a claim of spending less can coexist only with a clear comparator. Test a shorter month, refunds and crossover. Compare A63.

### A56 Six-digit entry

1080×1080 → 470×470. A pale paper plane and blue focus stroke (#53B3E4) connect delivery to input. A short title and two explanatory lines lead to two groups of three zeros. The first zero is darker. Resend sits centrally beneath. Placeholders and a real leading zero can be confused.

Support a single paste or autofill into both groups. Test a leading zero, deletion across the gap, invalid code, resend delay and clear focus at zoom. Compare A31's individual cells.

### A57 Network telemetry

1200×900 → 484×363. A 264×198 inset on a larger gridded page aligns two large metrics, smaller green changes, and two 25-column by four-row matrices. Bright rectangles (#1BED2D) punctuate dim cells. Tight monospaced period labels align opposite totals. No key shows what a cell counts.

Use this density for scanning only after defining bin size, unit and intensity. A rise in latency and a rise in count may mean different things. Test missing intervals, color-independent status and an equivalent table. Compare A55.

### A58 Subscription comparison

1036×1200 → 406×470. A roughly 190-pixel-wide phone fades from saturated blue (#244DCD) to near black before three benefit rows. The monthly card has a bright outline, while the yearly card carries a green savings tag. Both prices use a monthly suffix, contradicting the annual heading. A white subscription action leads to a quieter restore option.

Use separate indicators for selection and savings. Derive price, period and renewal terms together. Verify both plans, dismissed checkout, restore and a wrapping local currency. Compare B25.

### A59 Account welcome

1200×1200 → 470×470. A black 180-pixel-wide screen holds a small emblem and loose square of white dashes high above the title. A white phone action and quieter #312F32 provider action have equal dimensions. Terms sit underneath. The graphic remains isolated from controls even when blurred.

Use the upper space to make a first visit distinctive. Collapse it before hiding alternatives or consent text on short screens. Check return from a cancelled provider prompt and a static rendering without particles. Compare A44.

### A60 Journal composer

1200×1200 → 470×470. In a narrow black dashboard, green (#1CDC35) marks a streak, amber a checklist and violet a recent entry. A white new-entry action stays visible behind a sheet occupying roughly the lower two fifths. A handle, three wrapped suggestions and a fixed-looking composer fit inside the sheet.

Separate suggestions from committed writing. Define whether the covered dashboard can still receive focus. Check keyboard height, draft retention, sheet dismissal and a very long prompt. Compare A23.

### A61 Multi-reading widget

1199×1202 → 469×470. A 389×182 black frame gives the left half to a pale blue (#A5C1CD) weather surface. The right half stacks a fine analog clock and orange sunset time above a large unlabeled number. Narrow black gutters unify the round dial and softened rectangles.

For simultaneous readings, assign the largest area to the highest priority and label the lower number and its unit. Test a longer place, unavailable sunset and an alternate clock format. A05 uses rows for comparable measures.

### A62 Timed bundle offer

1200×1200 → 470×470. An orange (#FF8B45) outline encloses two slightly tilted price areas. A four-part angular countdown crosses their upper edges. The larger pack sits on #EBFF00, with a crossed-out price and a new amount. The smaller pack's price falls to almost white on white.

Reserve this energy for playful offers with a real end time. Keep price contrast independent of package emphasis. Test expiration mid-selection, a longer currency and focus order without following the tilt. Compare A45.

### A63 Weekly account balance

1200×1500 → 376×470. A glowing brown-black square about 197 wide repeats the dot construction of a large balance in seven weekly bars. Seven orange dots (#F44A24) span each bar. The dark tracks behind the dots vary in height. A separate crossed-eye control sits opposite the balance.

Keep labels legible in the intended script and explain the second series before comparing heights. Test whether hiding the balance also suppresses sensitive chart values and announcements. Compare B29's smoother bars.

## A64–A72 · [Board 8](board-8.jpg) · [Optical comparisons](optics-4.jpg)

### A64 Shared-content welcome

1200×1533 → 368×470. A dark 208-pixel-wide phone sets a bright name against a #0E151C upper field. A horizontal strip of sample objects separates two centered lines from a black sign-in button. A clipped map, muted checklist, high-contrast photograph and miniature web page tilt independently, yet their labels sit near one baseline.

Use actual content types to explain a tool. Treat inert previews as illustration and avoid implying that the partly visible map must be swiped before sign-in. Check a light photo and a long product name. Compare A17 and the repeated composition C81.

### A65 Flight status family

1199×948 → 484×383. A wide 286×134 card above two 134×134 variants uses the same flight identifier on all three. In the wide view the airport codes bracket a green trail (#08D469 near origin), plane and short dotted remainder. A globe rises from below. The squares choose either arrival beside a side-view plane or altitude above a separate speed dial.

For a travel widget, decide whether the immediate need is arrival or telemetry. Hold the identifier stable and label both time zones and units. Check delays, route reversal and long cities. Compare B12.

### A66 Connected helmet light

1002×1859 → 253×470. On a 177-pixel-wide monochrome phone a soft pool of light grounds a frontal helmet against gray #4B4B4C. The bright strip is repeated by a white slider fill. Runtime and three of four visibility dots sit between them. The selected steady mode inverts its icon. Save stays separate from the two light selectors.

Let the preview respond to the pending settings while making applied device state explicit. Test off, a failed save, disconnected equipment and a longer mode list. Keep a static equivalent for flashing modes. Compare A79.

### A67 Offline recovery

1080×2400 → 212×470. A broken cable in two blues (#57A9F3 and #2365BC) extends to both screen edges above a large gap. A two-line title, explanation and controls share a left inset around 16. Filled retry and outlined contact have equal widths. A quieter home link sits below.

Bundle the illustration locally. Test a second failure, reconnect with unfinished work and a contact route with no network. Shorten the gap before shrinking actions on a short screen. Compare the embedded failure at A75.

### A68 Mini player

1200×1200 → 470×470. A dark 178-pixel-wide panel wraps a black brand tab around a neighboring green time tab. A raised release strip carries art and low-contrast lyrics. Below, the title and artist sit over a progress line and three transport symbols. The #00FF73 pause disc competes with the much wider time tab.

Keep elapsed time and system time distinct. The line appears about 31% filled while 1 min 14 s of 3 min 22 s is about 37%. Check whether the right time is total or remaining. Compare B08.

### A69 Focus milestone

852×1590 → 252×470. A pale blue (#8DADF3) orbital badge celebrates ten hours above a ruler from 10 to 11. Its fill is roughly 40%, consistent with the 10 h 24 min total in a bottom panel. Two compact counters sit up top. The gesture instruction between badge and panel is much dimmer.

For a habit tracker, derive badge, remainder and selected period from the same total. Provide a labeled alternative to flipping the device and test the moment a threshold is crossed. Compare A53.

### A70 Feature grid

1200×1500 → 376×470. A 170-pixel-wide screen sets six visible tiles in two columns on a fine dot lattice. Large rounded squares, edge lighting and a shared bottom title line unify counters, avatars, rings and horizon imagery. Violet (#56419E) fills one tile almost entirely. The selected filter uses a lighter inset.

Keep selection separate from decorative color. Test six translated titles at large type, a single favorite and a no-effects view. Preserve bottom clearance for the clipped third row. Compare A18.

### A71 Region connection

1200×900 → 484×363. Three nearly 130-pixel-wide phones show a dark map with a bright location pin, a luminous orb around a connection timer and a list with one #E9FD60 checked row. The bottom thumb changes sides between connect and disconnect. The text, chevrons and city label support the state.

Separate a chosen location from a confirmed connection. Give drag controls a tap and keyboard path. Test pending, retry, lost connection and a region name wrapping over the timer. Compare A66.

### A72 Notification rationale

1179×2358 → 235×470. A white bell sits in open black space above a balanced two-line heading. A compact centered paragraph names concrete uses. At the bottom, two controls about 216 wide and 31 high use white and #333333 fills. Both have readable labels.

Preserve space for the choice when the paragraph grows. Trigger any system request only from the affirmative action. Test deferral, prior denial and return without a repeated prompt. Compare A59's method choices.

## A73–A79 · [Board 9](board-9.jpg) · [Optical comparisons](optics-5.jpg)

### A73 Flight booking and seat selection

1200×900 → 484×363. Three roughly 130-pixel-wide phones step upward. A pale #C9D7F1 booking action below a diagonal plane becomes the selected trip type, search action, seat mark and continuation. The seat sheet clips the highlighted seat. The same route shows differing durations and dates, with a fare different from the displayed cost.

Keep search, seat and price details tied to one itinerary. Verify every displayed duration, total and date. Test the lowest seat with the summary expanded, keyboard focus and a route swap. Compare A65.

### A74 Heart recording concept

1200×900 → 484×363. A black recording screen sits between two white reports. White dotted numerals sit inside a red particle ring, with a separate progress track and #FF0A0A stop control. Dotted red columns occupy one strip at left and three consecutive eight-second strips at right.

Use the inversion to distinguish capture from review. Treat these traces and result labels as concept art. A real recording needs actual signal, units and a clear quality state. Check lost contact, early stop and empty results without fabricated readings. Compare A36.

### A75 Assistant launch and voice error

1200×1200 → 470×470. Two devices about 168 wide repeat a left-aligned prompt. Four notched tiles on #262626 each pair a small colored mark with an oversized faint version. The voice view replaces this grid with a fine blue-violet mesh. A low panel contains a lost-connection notice, controls and two fallback actions.

Let the error outrank decorative activity. Stop implying active listening when disconnected, preserve available text and show an actual retry if the prompt calls for it. Test without motion, microphone access or connectivity. Compare A67.

### A76 Chart specimens

1080×1350 → 376×470. Four 119×119 designs share hot orange #FE4910. One uses a dotted area under a line, another a layered bar and hatched remainder. An open ring uses two unequal wedges. The fourth shows 20 filled circles out of 24, about 83.3%, beside 82%.

For approximate pictograms, retain an exact text value and disclose rounding. Use partial cells or a continuous track if a single unit matters. Check whether hatching, radius and length imply the same quantity. Compare A47.

### A77 Dense trading views

736×1308 → 264×470. Four phones in a two-by-two arrangement use #131416 panels, monospaced figures and fine rules. Candles, paired hatched and solid bars, a block allocation, heatmap and a pinned detail tooltip occupy three screens. The fourth exchanges chart density for light chat bubbles with miniature plots.

For analysis, keep axes and selected scope visible while inspecting data. Provide a table or text summary. Check a tooltip at the last date, narrow columns, negative values and the faint inactive tabs. Compare B24.

### A78 Guided listening

966×1666 → 273×470. A 212-pixel-wide phone places equal blue (#1C3C63) and amber (#94431C) practice cards under a session description. Hearts occupy the upper corners. Composer rows share a baseline despite one title wrapping. Seven rows of dots cross an orange playhead near an explicit time. Hold-to-finish and break sit above three circular navigation controls.

Keep favorite, playback and session exit separate. Provide an alternative to sustained press. Test interrupted playback, accidental release and two long titles. A19 also separates finishing from taking a break. The visible dot window alone gives no total duration.

### A79 Solar accessory status

1200×1261 → 447×470. Over bright panels and flowers, two translucent strips about 218 wide flank a 320-pixel-wide opaque black module. The upper strip reports connection against a #445C6D surface. The middle repeats the device name and 75% in a ring and gives stop its own #232325 row. The lower strip isolates an environmental estimate.

Use a solid surface for critical control over changing imagery. Confirm connection, active charging and stopped states separately. Test stale data and failure to stop, including a bright photo and reduced transparency. Compare A42.

## B01–B08 · [Stills 1](stills-1.jpg) · [Optical comparisons](optics-5.jpg)

### B01 Desktop usage popover

236×236 → 236×236. The source itself is only 236 pixels square. A dark strip about 22 wide follows the right edge of a blue desktop (#589CAD near the left). Three small circles with percentages stack vertically. A roughly 79-pixel-wide usage panel points toward the upper circle. The bright wallpaper behind it makes the dark boundary useful.

Anchor a popover to its invoking control and test it against the screen edge. Keep focus and pointer travel continuous. The small type cannot establish exact wording or hit sizes. Compare B17.

### B02 Direction prompt

736×736 → 484×484. A 322×322 dark face puts a turn arrow and bright distance over a muted street label. Two stacked speed-like discs touch at upper right, with #FD0D15 over white. Below, a glowing white pointer sits on a tapering blue #0296FE lane between converging lines.

Use perspective for orientation while keeping the actual instruction flat and explicit. Check a longer street and two similar numeric values. Name the roles of the discs before relying on red. Compare A65.

### B03 Tone ruler

1080×759 → 484×340. A 441-pixel-wide #1F1E23 control sits under three parameter names. The middle name, central hairline, numeric value and Done share pale #ADC6FF. The left ticks intensify toward the index. Shorter marks continue beyond it. Reset occupies the opposite end from the number.

Keep a stable index, accessible numeric entry and predictable steps. Test reset after changing parameters, values near both ends and keyboard increments. Compare A51's moving scale suggestion and B10's simpler thumb.

### B04 Discovery filters

1200×1200 → 484×484. Across a #0D0D0D canvas, four named groups cover theme, colors, style and device. Three saturated discs stand out among monochrome choices. The style label truncates. Apply sits outside the groups but shares white fill with two selected values. A count and face appear on a second line.

Separate pending filters from applied results. Expose the full style, selected color names and count in text. Test zero matches, a long option and a narrow wrap that keeps Apply reachable. Compare B05.

### B05 Appointment picker

821×821 → 484×484. Five vertical date capsules about 60 wide sit above six times in two rows of three. Each day has a label, numeral and circle. Three green (#02F2A1) checks coexist with one white perimeter and lighter fill. The afternoon hour format varies across slots.

Store day selection, check meaning and time selection separately. Verify the status definition before adopting it. Test an unavailable day, a chosen appointment becoming unavailable and consistent time formatting. Compare B04.

### B06 Weather onboarding

1200×900 → 484×363. A phone about 120 wide carries a sky from #9AC4FF to #0177FF. A short progress bar precedes rounded, slightly irregular headline letters. A cloud breaks the left edge. Its sharp black pupils sit in a skewed white surround. Continue and skip remain low and separate.

For a friendly introduction, let the face occupy spare space. Preserve readable text on the palest patch and avoid making a skip path depend on a gesture. Check enlarged text and short heights. Compare A16.

### B07 Finance navigation

1200×1500 → 400×500. On a pale rail about 222 wide, a filled house and visible label occupy a white inner capsule. Three outline symbols follow. A #543AFD circular plus about 50 across stands about 7 away. Soft shadow under both shapes gives them the same visual plane.

Use separate semantics for switching destinations and creating an item. Test long selected labels at both ends and verify the detached action remains anchored. Compare B09, B11 and [navigation measurements](relationships.md).

### B08 Desktop audio player

1200×703 → 484×284. The long 418×22 strip uses more than half its width for a progress field. A #FDDB22 fill runs behind the track title and the text polarity changes at the fill boundary. Compact light and dark versions move title above controls. The narrower versions omit shuffle and repeat.

Render aligned text layers with one shared progress mask or put text outside the fill. Keep one accessible title. Test the boundary crossing a glyph, a long track, muted playback and access to omitted commands. Compare A10.

## B09–B16 · [Stills 2](stills-2.jpg) · [Early details](optics-5.jpg) · [Later details](optics-6.jpg)

### B09 Video navigation

1200×1500 → 400×500. The rail and detached 50-pixel-wide circle follow B07, but the selected home surface is darker than its surround. The plus turns #FF3A3B. All three unselected symbols contain a play triangle. The outline changes between a framed video, a stack and a folder.

For similar destinations, add visible labels if silhouettes fail a rapid recognition test. Check whether red implies recording or creation and give the action an explicit name. Compare B11's different terminal behavior.

### B10 Image adjustment controls

1200×1200 → 484×484. Nine #242424 strips in three columns are each about 137×32. Continuous values use a white thumb, gradients use a hollow ring, rotation uses alternating ticks with a center dot, and discrete choices use stops or inset segments. Regenerate, sample and export occupy the trailing edge.

Standardize the outer row while preserving different control semantics. Check keyboard increments, selection at low contrast, labels for swatches and whether changing format accidentally invokes export. Compare B03.

### B11 Marketplace navigation

1200×1500 → 400×500. A thin light rim follows the pale 222-pixel-wide bar. Here the final item expands into a gray capsule around a filled gear and settings label. Three unselected outlines are muted. A separate blue (#2B74FD) search circle remains roughly the rail's height.

Reserve command space before allocating tab labels. Decide whether search opens a temporary dialog or changes destinations. Check the longest final label, reversed reading order and return focus. Compare B07 and B09.

### B12 Mixed status widgets

675×1200 → 281×500. Two wide panels frame a pair of squares, with gaps near 13. A luminous yellow segment describes a time window. A green contour carries steps, blue #085CB3 waves meet a humidity marker and a muted violet field supports a route. The city code differs from A73's spelling.

Use a consistent time source for duration and remaining fraction. Verify route identifiers against actual itinerary data, label the temperature unit and avoid inferring precise trends from decorative waves. Compare A25 and A65.

### B13 Finance widget repeat

1200×900 → 484×363. Identical source pixels to A09. At native scale the two larger charts have equal footprints, roughly 362×198 source pixels. A dashed baseline supports a thin green sparkline in one. The other uses narrow weekday tracks with two illuminated bars. A small #59D66C purchase button and an icon-only cart illustrate two densities.

Test the compact cart's accessible name and confirmation path. Do not count the duplicate sheet as a second vote for a financial visual style. See A09 for locale and timing issues.

### B14 Audio recorder

1200×1200 → 484×484. A near-black 322×322 enclosure pairs a white reel with a subtly gridded teal (#3CBDAE) elapsed-time panel. Thin vertical waveform bars vary symmetrically about a centerline. A thicker white position mark precedes a short empty run. Inverted stop sits between back and bookmark in equally sized wells.

Use the recording state to drive the text and waveform. A steady line must remain distinguishable from a stopped session. Test interruption, accidental back and saving after stop. Compare A51 for the display material and A01 for compact capture.

### B15 Circular readouts

1080×1080 → 484×484. Sixteen small compositions on black occupy four equal columns. An open arc leaves room for a temperature unit. A speed pair splits blue dots above and green below. A red octagon separates a warning from the circular status family. A calendar instead uses a red header (#EB5546) on white.

Choose an opening for the unit or icon before placing radial data. Check a long numeral, a monochrome mode and whether any passive badge looks like a command. B20 explores additional silhouettes.

### B16 Appearance and capture settings

872×1536 → 284×500. A roughly 224-pixel-wide device uses miniature system, light and dark screens. System splits light and dark vertically and adds a violet #5733ED check and outline. A separate group uses one switch and two trailing values with chevrons. The translucent bottom bar overlays lower settings.

Keep single choice, immediate toggle and navigation distinct in focus and announcements. Check a system theme change while open and the last row scrolled fully above navigation. Compare B11.

## B17–B24 · [Stills 3](stills-3.jpg) · [Optical comparisons](optics-6.jpg)

### B17 Compact indicators

1200×900 → 484×363. A four-by-four array of short strips uses roughly 87×37 per example. Paired clock discs invert day and night. Precipitation hangs downward, UV falls in colored dots and the tide follows two humps with a time cursor. Amber #6C5301 behind the preparation stage connects a label and active icon.

For live status, choose a path with meaningful direction and put the exact value above it. Preserve time bounds, missing observations and any time zone difference in text. B19 puts more emphasis on thresholds.

### B18 Monochrome control family

1199×851 → 484×344. On white, eleven black (#101010) modules share narrow gutters. Two vertical clocks repeat the same time. A dot vocabulary spans a sleep strip, digits, compass, music progress and charge. Two tall volume tracks use bright continuous fills beneath dotted remainders. A red clock hand and compass mark are rare exceptions.

Maintain common optical pitch while allowing larger dots for touch or emphasis. Keep navigation, playback and passive data roles separate. Test stereo values independently and check dotted numerals when reduced. Compare B14.

### B19 Threshold instruments

1200×900 → 484×363. Sixteen strips share a black field. A tapered pressure band uses a light marker with dark edges. A colored air-quality ramp uses an inset pointer. The water strip shows five full cells and part of a sixth. A #34D3C5 appointment overlaps another event beneath a time line.

Use double-contrast pointers across changing fills. Verify each denominator. One example pairs 4 of 12 hours with 25%, which would be about 33% on that scale. Check missing data and tabular alternatives for complex bands. Compare B17.

### B20 Glanceable circles

1200×900 → 484×363. Twenty-three examples alternate rows of five and four. A yellow note shape (#FBED92) uses a folded corner, a direction dial rotates labels around the value and a water measure breaks its rim into six segments. Some units tuck below a shortened arc. Others float on top of a small illustration.

Pick one dominant symbol or reading per small destination. Allow enough room for the unit before adding context around it. Check the minimum rendered size and ambiguous decorative arcs. Compare B15.

### B21 Diagonal strip montage

720×720 → 484×484. Rounded black strips run diagonally across pale gray #DBDBDB. Within individual strips, content stays aligned to the strip axis. A large analog face leads smaller clocks and date. A selected white fitness shortcut interrupts neighboring dark controls. Another strip uses a brighter song title amid dim siblings.

Use rotation to present a collection. For a working control recover the horizontal arrangement and test clipping at both ends. Watch for ghost numerals interfering with a live clock. B08 demonstrates compact horizontal alternatives.

### B22 Square widget gallery

736×873 → 422×500. Thirty square specimens in five columns and six rows sit on #DFE2E7. Each measures roughly 109×109 in the source. The first echoes A43's weather image in miniature. Other families use a giant value and short support line, a single object and command, or a compact paragraph. The same square permits very different density.

Choose one specimen by reading task. Test music controls, a translated label or a quote independently at final size. A good silhouette at gallery scale cannot validate tiny copy. Compare B23.

### B23 Expressive control collection

1200×675 → 484×272. A wide pastel montage combines pale pink #F5C1FF and deep plum #32133F. The same 72-degree symbol and number appear tilted, vertical and horizontal. A scalloped clock returns on three greetings. A keypad, four round watch faces, three message rows and several music treatments use different densities.

Reuse one component family and preserve the high-contrast ink. Keep key positions predictable, check digits on their lightest and darkest backgrounds and verify playback text over different art. Compare B18's monochrome family.

### B24 Operational dashboard

1200×1200 → 484×484. Three equal upper squares and a one-plus-two lower row sit on dark #1C1C1E surfaces. A striped red warning contrasts with cyan study intervals and a storage matrix. Below, a calendar cursor crosses overlapping blocks. A green heatmap shares a panel with a four-axis radar. The storage legend sums to 10.64 GB while the headline shows 5.31 of 16 GB and 28%.

Define used, available and total explicitly. Derive legend, grid and headline from one model. Test a clipped calendar event, a zero axis and a second warning. Compare A77 and [capacity examples](relationships.md).

## B25–B29 · [Stills 4](stills-4.jpg) · [Optical comparisons](optics-6.jpg)

### B25 Trial offer

1108×2048 → 271×500. A phone about 220 pixels wide uses a #131313 field and centers one locked bot in a translucent upright card. Two dimmer cards sit at opposite angles. Two bright eyes reappear in a letter of the headline. The price sits on its own row above a broad cream-to-blue trial action. Skip occupies the upper right and terms follow below.

Use the stack for a product preview, with explicit renewal cost, timing and dismissal. Check short devices, trial ineligibility and cancellation. Do not let the hero displace the price. Compare A58.

### B26 Pixel calendar

1199×1602 → 374×500. A full #064DDD calendar square about 235 wide sits between partial purple and pink variants. The left side stacks a Latin month, segmented day digits and Chinese weekday. A narrow right matrix of dark squares forms a white figure. Differences in type density balance the two sides.

Reserve stable width for the numeral and use locale-appropriate month and weekday formats. Test a single digit, a long month and a screen reader's full date. Keep the mosaic decorative. Compare A41.

### B27 Receipt seam

981×1779 → 327×500. The public crop covers the upper 981×1500 source pixels, with transaction fields masked and the remaining footer omitted. Only the header, labels and non-sensitive construction were compared at source resolution. A #2E2D32 summary meets black detail behind a circular seal about 48 wide. Two opposing edge cuts and a dashed rule separate the merchant row from details.

Build a flexible key-value layout. The long category label already wraps. Test a long synthetic value, a missing field and an export with redactions intact. The gray masks are privacy edits. They reveal nothing about original value typography. Compare A24.

### B28 Games storefront

1080×1440 → 375×500. A 166-pixel-wide device places an event image behind the upper title bar. The bottom of the image darkens before the event title and play action. Pagination leads into a row with four complete icons and a sliver of a fifth. A translucent four-item rail (#014E53 over blue artwork) and separate search circle overlay the next shelf.

Use art with quiet upper corners and a protected text zone. Test a pale replacement image, shelf focus and the last item behind navigation. The surrounding poster does not establish platform behavior. Compare A21 and B11.

### B29 Weekly consumption

1200×1600 → 375×500. A black 239×221 panel gives seven slim pale blue (#B3D4F2) bars equal spacing on one baseline. Each sits over a taller #1F1F1F bar of varying height. The blue legend names last week. The dark series lacks a clear key. The final day alone receives bright type below the rule.

Name both series and units. Show exact values on demand. Test a crossover where the front bar hides the rear, a missing day and a locale where the week starts on Monday. Compare A63.
