# Graphical abstracts and visual summaries

For an article figure, go directly to [publisher checks](#publisher-checks). For a standalone summary, first identify the destination and the intended reader.

## Decide what the reader should see

1. **Identify the audience and display.** A search thumbnail, an in-article plot and a conference slide may need different compositions. Record the journal’s template, file requirements, text limits and permission rules. Check [publisher rules](#publisher-checks) before choosing tools.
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
- Reconcile the final labels and values with the manuscript. Keep the editable source, input data, asset credits and publication permissions. Report which checks remain open. Avoid claims of editorial approval or improved citation rates.

## Worked example with synthetic data

Suppose a benchmark reports median runtimes of 12 ms for A and 8 ms for B over the same 40 test cases on one CPU. A separate experiment reports prediction errors on a different test set.

Place both points on a horizontal axis labeled “Median runtime (ms)” and label each with its method and value. Add “40 cases, same CPU” above the plot. Keep the prediction errors separate. The timing experiment alone cannot establish equal accuracy.

The ratio of medians (A/B) is 12/8 = 1.5. Computing the median of case-by-case speedups would require the paired runtimes. The two medians alone give no uncertainty interval.

Suggested alt text for the example is “In this synthetic CPU benchmark of 40 cases, median runtime was 12 ms for A and 8 ms for B.”

## Publisher checks

These examples reflect pages consulted on 19 December 2026. Reopen the target journal’s current guide and the publisher’s policy for the specific artifact. Record the links and date. If they conflict or a source is inaccessible, name the unresolved point and continue with a qualified plan or review. For each AI-assisted step, record the model, version if known, developer, task, extent of assistance and checks actually performed. Disclosure alone never grants permission.

### Elsevier

The general [graphical abstract instructions](https://www.elsevier.com/researcher/author/tools-and-resources/graphical-abstract) call for an original, separate file. For raster content, check for at least 1328 × 531 pixels (width × height) and 300 dpi. Maintain a 5:2 ratio at larger sizes, for example 1500 × 600. Preview at 500 × 200 pixels. At that reduction, a 24-pixel label becomes just 8 pixels high. Use legible Times, Arial, Courier or Symbol. Preferred formats include TIFF, EPS, PDF and Microsoft Office. Place essential labels inside the image, omit a “Graphical abstract” heading and avoid an extra synopsis. If the submission form lacks a field for a required tool credit, flag the placement question for the editor.

Check both the artwork section and the author FAQ in Elsevier’s [Generative AI policies for journals](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals).

| Artifact | Action |
| --- | --- |
| Graphical abstract | Do not create the artwork with general-purpose generative AI. Offer a written review of claims and a checklist for the author to use with a scientific or professional illustration tool. Verify publication rights for the specific plan and credit the tool in the caption. |
| Data plot in the article | Derive each mark reproducibly from the underlying data. Report the workflow in Methods, including any AI tool or model, its version and developer. |
| Explanatory diagram in the article | For AI assistance, identify the tool, version and use in the caption and include a general AI declaration. |
| Primary research image | Preserve the original. Do not generate or retouch primary observations with AI. Distinguish any AI research method from editorial image preparation and document the method reproducibly. |

For AI-assisted manuscript preparation, include a declaration naming the tools, purposes and extent of human oversight. Converting a generated illustration to another format or embedding a valid plot does not settle permission for the whole abstract.

### Springer Nature

The [journal guidance on AI and visuals](https://www.springernature.com/gp/policies/editorial-policies/ai-manuscript-preparation) allows some uses with traceable inputs, rights checks and human validation. Disclose AI assistance in the manuscript declaration and figure legend. The [group FAQ](https://group.springernature.com/gp/group/ai/ai-guidance-for-researchers-editors-reviewers) cautions against generated illustrations and distinguishes simple numerical plots. Check the journal’s own rules and flag any ambiguity for its editors.
