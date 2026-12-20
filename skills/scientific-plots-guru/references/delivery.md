# Design, export and review

## Design at the size of use

| Destination | Priorities | Test |
| --- | --- | --- |
| Article or thesis | Set the final column dimensions first. Align panels and keep detail that readers can examine. Match the manuscript's symbols. | Insert the output at the intended width. Print or view the page at physical size. |
| Talk or teaching | Reduce simultaneous comparisons. Enlarge symbols, labels and strokes. Replace distant legends with direct labels. Explain unfamiliar symbols in place. | View at audience distance. Make the key contrast visible before the explanation. |
| Poster | Give a nearby heading the main finding and use a single clear comparison per group of panels. | Check what survives at a distance, then inspect labels up close. |
| Web or interactive display | Make the initial view interpretable. Label filters, scale changes and denominators. Provide keyboard access, a text equivalent and a static fallback. | Test a small viewport and a path without hover or color cues. Keep the same evidence in the export. |
| Graphical abstract | Fit the key comparison to the target template. | Check that labels and symbols remain distinct in the [thumbnail](graphical-abstracts.md#design-for-the-final-display-size). |

Recompose the plot for each medium when necessary. In a talk, selecting fewer traces can help if the selection is transparent and leaves the conclusion intact. In a paper, preserve access to all relevant traces. See [Rougier et al., Fig. 3](https://doi.org/10.1371/journal.pcbi.1003833).

## Scales and panel layout

- Use a zero baseline for ordinary bars and filled magnitudes. For a floating range, label both endpoints. To resolve small differences around a large value use aligned points or signed departures from a named reference. Focus a line or scatter axis on variation when justified. Keep essential limits and intervals visible. Label any zoom and connect it to an overview.
- On linear scales equal steps mean equal increments. On a log scale they mean equal ratios. State the transformation and show interpretable ticks. Plot only positive values on ordinary logs. Count zeros, negatives and below-detection observations separately. Avoid arbitrary offsets. For signed spans consider separate views or a clearly defined symmetric log scale with a labeled linear region.
- For y increasing from 10 to 20 and from 100 to 110 in equal times, the absolute changes match. The ratios are 2 and 1.1. The slope on a natural-log y axis measures the change in ln(y) per time unit. Choose the scale that answers the question. Check whether altering the aspect ratio changes the apparent steepness.
- Compare magnitudes on aligned axes with common limits, units and transformations. Use separate scales for within-group patterns only when clearly flagged. Prefer aligned panels for different quantities. A secondary axis should express a deterministic transformation of the same quantity, such as kelvin to Celsius.
- Align the plotting regions, ticks and panel letters. Preserve a meaningful order and one key per encoding. Match the caption's reading order. Use proximity and white space for grouping. Compare models and conditions in consistent positions. Provide a visual locator for an inset.
- Remove decoration that obscures the evidence. Retain guides that answer a question, such as a faint threshold, zero line, tolerance band or grid for lookup. Check ticks, precision, units, exponents, fonts and legend placement explicitly. Explain annotations and choose significant digits justified by measurement precision.

These decisions draw on [Kelleher & Wagener, Fig. 1 and sections 2.4–2.5 and 2.9, Midway, principle 6, and Rougier et al., Figs. 4–7](sources.md).

## Color and accessibility

| Meaning | Encode | Inspect |
| --- | --- | --- |
| Unordered groups | Small qualitative palette, distinct symbols, dashes or labels | Can a reader trace each series through crossings without relying on red versus green? |
| Ordered magnitude | Sequential palette with smoothly changing lightness, e.g. viridis or cividis | Do small increments look comparable across the scale? Are extremes legible on the background? |
| Signed deviation | Diverging palette centered on a meaningful reference, e.g. zero residual | Are equal absolute departures equally salient when they should be? Label asymmetric limits or clipping. |
| Periodic quantity | Cyclic palette with matching ends and a marked origin | Do phases just below and above the wrap point look adjacent? |
| Missing, censored or out of bounds | Separate symbol, pattern or labeled mask | Can readers distinguish each from a real zero or neutral midpoint? |

Avoid rainbow ramps for continuous ordered data. Uneven perceived steps can invent boundaries or hide gradients. See [Crameri, Shephard & Heron (2020), Figs. 3–4](https://www.nature.com/articles/s41467-020-19160-7). A single accent among neutral marks often suffices. Reserve it for a scientifically justified comparison. Test grayscale and, when available, simulated color-vision deficiencies. Distinguish these checks in the handoff. Grayscale alone cannot test all color perception.

For web content, the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA generally call for at least [4.5:1 for normal text and 3:1 for large text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [3:1 against adjacent colors for essential graphical features](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), subject to the stated exceptions. Check actual backgrounds and overlapping fills. [Avoid color as the sole cue](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html). These checks alone cannot establish conformance.

## Caption and text alternative

A caption should let a reader identify the system, comparison, result and conditions. Explain panels in order, units, symbols, transformations, how observations were grouped, independent sample sizes, missing cases, model support and interval method where relevant. Give important exact values or locate the source table. Use association language unless the design supports a causal interpretation.

Alt text should identify the figure and convey its central result, including an important exception. For complex figures, also supply a longer description or accessible table with axes, scale, values, relationships and uncertainty. Link to it in the surrounding document. Follow [W3C WAI, Complex Images](https://www.w3.org/WAI/tutorials/images/complex/).

**Synthetic example.** A caption could read “Temperature recorded at four scheduled times in a demonstration run. Dots show readings of 18, 20 and 24 °C at 0, 1 and 3 h. The instrument returned no reading at 2 h. The gap in the line marks the missing observation.” Short alternative text could read “Temperature rose from 18 to 24 °C over three hours, with no reading at hour two.” For the longer description, give each time and value, including the missing one. Avoid asserting that the rise was continuous.

## Export and inspect the actual file

1. Keep the user's plotting stack if it supports the task. For a script or notebook, specify input files, units, filters, package versions, fonts, random seeds and the regeneration command. For a manual composition, retain editable layers and document changes. Do not silently replace scientific marks while editing.
2. Follow the destination's current format, color space, physical dimensions, resolution and font rules. Prefer vector paths and text for lines, points and labels when accepted. Rasterize dense layers selectively. For photographs and grids, respect native resolution. Wrapping a bitmap in a PDF leaves its resolution unchanged.
3. For a raster image, multiply the width in millimeters by the required pixels per inch (ppi), divide by 25.4 and round up. An 85 mm image at 600 ppi needs at least 2008 pixels across. This is an example only. Check both dimensions after cropping. Changing a resolution tag cannot recover detail. In a layout, effective ppi equals pixel width divided by placed width in inches.
4. Reopen the exported file. For PDF, where available, use `pdfinfo` for page size, `pdffonts` for font embedding, `pdfimages -list` for raster layers and `pdftoppm -png -r 150 figure.pdf proof` for a visual proof. For SVG, check the viewBox, dimensions, fonts, missing external resources and clipping in the target viewer. For raster, read actual pixel dimensions and inspect fine lines and transparency on the target background.
5. Check the composed page or slide again. If an 8 pt source label at 170 mm width is shrunk to 85 mm it becomes 4 pt. Inspect minus signs, subscripts, superscripts, math symbols, colorbars, labels cut off by tight bounding boxes, overlapping legends and tiny error caps. If the renderer or source is unavailable, say which checks remain open.
6. Cross-check the data once more after export. Compare a reference value, an extreme and the headline contrast with the source table. Confirm panel letters and caption, count omissions, and check whether a fixed axis or clipped color scale hides an exception.

For a review, an actionable finding might read “Panel B connects 1 h and 3 h across a missed reading. That segment implies an observed path through the outage. Break the line and report the missing time in the caption.” Prioritize such issues over font preferences.
