# Design in the user's language

Use the project's supported locales. For a multilingual brief exercise English, Turkish, Persian and Arabic when relevant. Use [Apple RTL guidance](https://developer.apple.com/design/human-interface-guidelines/right-to-left), [typography](https://developer.apple.com/design/human-interface-guidelines/typography) and [W3C directionality guidance](https://www.w3.org/International/questions/qa-html-dir). Validate the actual fonts, resources and formatting in the target runtime.

| Locale | Test copy | Inspect |
| --- | --- | --- |
| en | Assign a driver · No drivers available | Keep the action specific. Test narrow widths and singular, plural and zero. |
| tr | Sürücü seç · Değişiklikleri kaydet | Allow expansion. Check İ/i and I/ı in case conversion, typeahead and search. Keep marks on Ğ and Ş inside bounds. |
| fa | انتخاب راننده · تغییرات ذخیره نمی‌شوند | Preserve joining and the half-space in نمی‌شوند. Check Persian ی and ک, localized digits and line height for marks. |
| ar | اختيار السائق · تعذّر حفظ التغييرات | Check connected glyphs and diacritics, mixed Latin codes and plural categories including dual. |

## Write and typeset

- Translate whole contextual messages with named arguments and locale plural rules. Keep accessible names, hints, shortcuts, dates, empty results, errors, live updates and undo in the same language. Give translators screenshots and the action's consequence. Check tone and terminology with a fluent reviewer before claiming language approval.
- Select type by script coverage and apparent size at the working weight. Compare baseline, dot clearance, counters and numerals together. Allow independent leading and weight by script. Avoid tracking joined scripts, synthetic slant, forced uppercase and fixed line heights that cut marks. Test fallback loading, emoji and real multiline rows.
- Use locale formatters for currency, signs, compact numbers, grouping, units, time and dates. Keep currency, time zone, calendar, week start and numeral preferences explicit where product settings differ from locale. Store canonical amounts, timestamps and IDs. Validate localized input, including pasted separators and digits, without reformatting under the caret. Never silently change a financial amount.
- Keep original display strings. Normalize only search keys as appropriate. Test Persian and Arabic letter variants and half-spaces under the product's matching policy. Preserve significant characters in identifiers. Keep input method composition intact and avoid submitting on the key that confirms a composition.

## Mirror by meaning

Set language and direction at the correct root. Prefer leading/trailing constraints, logical padding and native layout direction. Avoid a second flip of automatically mirrored controls. Mirror reading order, navigation arrows, disclosure edges and directional transitions together. Retain geographic coordinates, logos, literal artwork and physical directions. Check media transport, timelines, charts and number scales against platform and domain conventions. Ensure labels, hit tests and drag values agree at both ends.

Isolate unknown text runs. In HTML use a language and direction on the document, bdi for embedded names, explicit LTR isolation for known codes and auto direction for unknown free text as appropriate. Use native bidi formatters elsewhere. Test a line like «مسیر R-204 (14:30)» with trailing punctuation, a negative amount, email and slash-separated ID. Verify copy, selection and spoken order. Keep the distinguishing part of similar IDs visible.

## Exercise mixed-script search

Open the [local dispatch picker](picker.html). Try the same queries before and after switching language. The fixture searches a name using that name’s language. It accepts localized digits for these dispatch codes and specific keyboard variants in names. Use product-specific equivalences for each field. Broad character folding is inappropriate when two identifiers must stay distinct.

| Type | Expected result | Check |
| --- | --- | --- |
| `ipek` or `İPEK` | İpek · D-12 | Turkish dotted I still works in an Arabic shell. |
| `IŞIK` or `ışık` | Işık · D-14 | Dotless ı remains distinct from i. |
| `مالک` or `مالك` | مالك · D-13 | Match both keyboard variants of kaf while retaining the original name. |
| `D-۱۲`, `D-١٢` or `d-12` | İpek · D-12 | Keep the accepted dispatch ID in its original left-to-right form. |

## Stress the whole flow

Switch language with a menu open, unsaved text and an active selection. Preserve route, draft, IDs and logical focus. Remeasure anchors and update any cached layout, sorting and labels. Try long German-like expansion, joined scripts, short heights, text enlargement and keyboard overlap. Reflow price and action onto separate lines before truncating either. In the picker, compare a narrow viewport with doubled text. The route switches from a horizontal path to a vertical one when the labels would fragment. Keep the code and fixed 24-hour dispatch time intact. Check that the long Arabic retry label can move to its own row without squeezing the name or splitting its ID.
