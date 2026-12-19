# Review from evidence

For a small change inspect the affected dimensions and likely regressions. For a substantial implementation inspect the real running result before delivery. Record the state, evidence, consequence, correction and repeat result. A critique ends with prioritized findings. An implementation requires acting on them.

**Grade only what can be supported.** Failing means wrong goal, serious mismatch or broken behavior. Acceptable means the ordinary case works but a visible compromise or untested risk matters. Strong means coherent design that survives the relevant stress cases with only minor defects. Exceptional requires comparison with a demanding relevant alternative, clear improvement or close fidelity, deliberate detail and verified adverse states. Identify the strongest remaining objection. Leave missing evidence unverified, with the reason. Mark irrelevant dimensions inapplicable. A completed list never warrants a perfect score.

**Block delivery as complete** for a lost workflow or data, fabricated behavior, broken primary control or asset, runtime error, inaccessible essential path, unusable viewport, severe performance problem, material mismatch or an interchangeable template when distinctive work was requested. No average cancels a blocker. If blocked externally, deliver what works, describe the failure precisely and avoid claiming full success.

## Review passes

Start with the whole at a glance, then inspect actual-size details. Follow the journey through motion, constraints and recovery. End with the whole again. Use evidence appropriate to the requested medium.

| Dimension | Challenge the result |
| --- | --- |
| 01 Intent | Does the delivered artifact answer the user's exact request, including scope limits? |
| 02 Relevance | Explain which relationship from the reference actually fit. Identify misleading chrome or a counterexample. |
| 03 Fidelity | Register target and render. Compare rails, baselines, crops, tone, overlaps, states and event ordering. Record substitutions. |
| 04 Direction | Compare alternatives on the same hard case. Why does this arrangement deserve to survive? |
| 05 Originality | In open work, find a specific invention beyond a familiar template with a new finish. |
| 06 Brand | Hide the logo. Identify the same product in its least glamorous state. |
| 07 Composition | Shrink or blur. Check mass, balance, unused space, connected sections and density. |
| 08 Hierarchy | Read in order. Which object wins, what follows and what does it cost to find the primary action? |
| 09 Type | Check loaded face, fallback, measure, weight, baselines, numerals, wrapping and difficult scripts. |
| 10 Color | Measure real foregrounds over extremes. Check status without hue and across themes. |
| 11 Spacing | Compare the closest related pair and the largest pause. Follow rails across rows. |
| 12 Geometry | Inspect corner tangencies, clipped strokes, one-pixel gaps, optical centers and hit areas. |
| 13 Materials | Test light direction, contact, occlusion and the opaque fallback. Remove redundant edge cues. |
| 14 Imagery | Verify subject, crop, resolution, rights, absence, slow loading and replacement media. |
| 15 Icons | Compare silhouettes and stroke weight in context. Can similar commands be distinguished? |
| 16 Components | Compare shared controls in different consumers through pending, focus and failure. |
| 17 Interaction | Exercise supported inputs, cancellation, focus return, alternatives and edge placement. |
| 18 Motion | Watch at speed and freeze the crossover. Interrupt, reverse, reduce and check rest. |
| 19 UX | Enter through a deep link, complete a secondary task and return without losing context. |
| 20 Completeness | Check each affordance against a real outcome or an identified simulation. Compare original contracts. |
| 21 Content | Verify claims, labels, dates, totals, units, provenance, grammar and consequences. |
| 22 Adaptation | Resize through failure widths, rotate and open the keyboard. Check safe areas and sticky edges. |
| 23 Access | Test names, focus, order, contrast, screen reader, zoom, text scaling and alternatives. See [access](runtime.md). |
| 24 Performance | Compare cold and warm traces for input, paint, pacing, memory and idle work. |
| 25 Reliability | Build, inspect errors, test persistence and back navigation. Check subscriptions after reentry. |
| 26 Consistency | Compare adjacent screens, locales, themes and component states. Explain intentional exceptions. |
| 27 Edge cases | Try empty, partial, stale, denied, offline, out-of-order, rapid and retry paths. |
| 28 Detail | Magnify the least clean seam, then verify the fix at normal density in a neighboring state. |
| 29 Generic patterns | Swap the product name, remove effects and substitute hard content. What still earns attention? |
| 30 Perceived quality | Compare the entire experience with the strongest relevant example. Name the most distracting compromise and address it. |

## Close the loop

1. Compare like states with identical data, size, locale, theme and input. For a match, measure deviations from the target. For open work, compare the quality and effort of the same task. For design-only work, inspect boards and walk prototype states. Mark runtime checks pending.
2. Fix lost behavior and inaccessible paths first. Then tackle the largest visual or interaction failure at its source. Change the system when the same defect appears in several places. Re-render and retest the changed state and a neighboring one.
3. If the same problem survives polishing, revisit the [intervention level](redesign.md). A generic layout with nicer shadows still needs a composition. If a replacement loses a required outcome, reconnect it or revise the replacement.
4. Finish when the scoped work is complete, observed material failures have been addressed and remaining limits are explicit. Report the decision, representative evidence and what still needs verification.

### Record a meaningful comparison

Use this form for a substantial change. Keep it internal unless the user asks for an audit.

| Question | Example evidence from the dispatch fixture |
| --- | --- |
| What did the original require? | Read two arrival pairs and calculate both differences. One blocked job remains visible. |
| What did the alternative remove? | Delays are explicit. The largest actionable delay is first. The proposed ETA and current board can be seen together. |
| What could have regressed? | Sorting could send a change to the wrong driver. Moving a detail pane could lose focus or commit a preview. |
| What would disprove success? | A cancellation changes an ETA, a retry creates two events, a viewer can apply a detour, or a blocked stop disappears. |
| What does this evidence establish? | These fixtures can prove state changes and rendered relationships. Faster dispatch, fewer errors and user preference need separate observation. |

Capture an observed failure at its smallest reproducing state, make the correction and run the same case again. Record what remains untested. For example, if doubling the text pushes a delay past its column, measure the actual container, reflow the row at that constraint and test both sides of the transition. A device-name breakpoint alone can miss this failure.
