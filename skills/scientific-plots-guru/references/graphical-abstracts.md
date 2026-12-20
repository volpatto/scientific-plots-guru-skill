# Graphical abstracts and visual summaries

Start with the comparison that a reader should understand from the image alone.

## Decide what the reader should see

1. **Identify the audience and display.** A search thumbnail, an in-article plot and a conference slide may need different compositions. Match the target aspect ratio, file format, text limits and final display size.
2. **State one finding with its scope.** Identify the system, comparison, endpoint, direction and magnitude. Include the condition or uncertainty that changes the interpretation. For a methods paper, show the task, the key step and how the authors tested performance. If the authors did no such test, end with the method’s output.
3. **Trace every claim.** Map each number, arrow, symbol and label to a result, method, table cell or figure panel. Distinguish observation, simulation and hypothesis. If only a title or proposal is available, suggest a concept or ask for the key result. Never draw an expected trend as an observed one.
4. **Compare layouts if the emphasis is unclear.** Sketch two alternatives in words. Choose the one that preserves the decisive comparison and requires less background knowledge. A single well-chosen plot can suffice.

For guidance on sketching, visual grouping, consistency and clarity, see [Princeton University Library, *Best Practices* (2025)](https://libguides.princeton.edu/c.php?g=1308009&p=9613825) and [Catherine Zettel Nalen, *5 Tips for Creating a Graphical Abstract*, Springer Nature Research Solutions (2023)](https://solutions.springernature.com/blogs/visibility/5-tips-for-creating-a-graphical-abstract).

## Choose a structure

Use a pictorial summary when the process or spatial relationship matters most. A structured visual abstract with aligned numerical results may work better when readers need to compare outcomes. Follow the journal’s terminology and template.

| Main question | Composition | Check for a misleading inference |
| --- | --- | --- |
| How do alternatives compare? | Align labeled rows or dots against one axis. Show the baseline, estimates and any reported intervals. | Do all estimates refer to the same cohort, time, denominator and analysis? |
| How does the method work? | Show a representative input, the essential operation and a recognizable output. Label the operation on the connector. | Does the last step imply validation outside the test conditions? |
| Where does the effect occur? | Place a locator next to a detail view with a scale bar, orientation and shared color key. | Are compared regions at the same magnification and mapped to the same scale? |
| What mechanism is proposed? | Group related components and label links. Distinguish a proposed link with a dashed line and a key. | Does an arrow imply a causal effect or time order that the study cannot establish? |
| What trade-off matters? | Pair a cost–performance plot with a labeled operating point and baseline. | Are the best values on both axes achievable under the same settings? |

Guide the eye from left to right or top to bottom. Give the result the most space. Use consistent shapes for related objects, separate groups with space and retain the paper’s symbols, group colors and units. Label each object directly. Define what each arrow represents. Spell out unfamiliar abbreviations or remove them.

## Test the summary

- Preview the actual export at its smallest display size. Hide the caption. Can a reader recover the comparison and its limits? If a necessary qualifier disappears, cut secondary material first.
- Check contrast and grayscale. Pair color with text, shape or line style. Supply alt text that conveys the finding and its scope in reading order. See [Princeton University Library, *Accessibility* (2025)](https://libguides.princeton.edu/c.php?g=1308009&p=9613919).
- Suggest a reader check. Can someone unfamiliar with the study restate the result and its scope? Report feedback only if available.
- Reconcile the final labels and values with the manuscript. Retain editable labels, source data and a record of any transformations. Check that the displayed values and units survive rounding and resizing.

## Worked example with synthetic data

Suppose a benchmark reports median runtimes of 12 ms for A and 8 ms for B over the same 40 test cases on one CPU. A separate experiment reports prediction errors on a different test set.

Place both points on a horizontal axis labeled “Median runtime (ms)” and label each with its method and value. Add “40 cases, same CPU” above the plot. Keep the prediction errors separate. The timing experiment alone cannot establish equal accuracy.

The ratio of medians (A/B) is 12/8 = 1.5. Computing the median of case-by-case speedups would require the paired runtimes. The two medians alone give no uncertainty interval.

Suggested alt text for the example is “In this synthetic CPU benchmark of 40 cases, median runtime was 12 ms for A and 8 ms for B.”

## Design for the final display size

Use the target template when supplied. For a wide summary, reserve space for the result before placing secondary steps. The [Elsevier graphical abstract guide](https://www.elsevier.com/researcher/author/tools-and-resources/graphical-abstract) illustrates a separate image intended for a small display.

For example, reducing a 1500 × 600 pixel image to 500 × 200 pixels shrinks a 24-pixel label to 8 pixels. Check the reduced export. If labels merge or the key comparison disappears, simplify the sequence, enlarge the result and label it directly. Keep the same axis scales, baseline and uncertainty in both views.
