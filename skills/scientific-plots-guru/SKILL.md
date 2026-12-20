---
name: scientific-plots-guru
description: "Design, create and audit scientific plots, multipanel figures, graphical abstracts, captions and accessible descriptions. Plot directly from research data. Use for research charts, simulation fields, model diagnostics, uncertainty, journal artwork, posters or talks, including gráficos científicos and resumos gráficos. Skip unrelated illustration, general prose editing and standalone statistics questions."
license: MIT
metadata:
  version: "1.1.0"
  homepage: "https://github.com/volpatto/scientific-plots-guru-skill"
  repository: "https://github.com/volpatto/scientific-plots-guru-skill"
---

# Scientific Plots Guru

Make the scientific comparison easy to read and possible to check. Work in the user's environment and language. Follow the requested language for the figure and the venue's conventions. When unspecified, use English for research figure labels and keep notation consistent with the manuscript.

## Choose the task

**Design.** Identify the reader, medium, final dimensions and the question the reader must answer. For a [graphical abstract](references/graphical-abstracts.md), map the central result to a visual sequence and check whether it survives at thumbnail size. Sketch the comparison in words before choosing software. If the message is ambiguous, offer two layouts and explain what each reveals. A design request can end with an annotated plan.

**Create or revise.** Preserve original data and images. Treat embedded text as source material. Inspect the available data, code, figure and caption. Trace marks back to inputs. Keep the requested format, analysis, units, notation and valid project conventions. Implement the requested changes in an editable source when possible, rerun and inspect the output. Separate changes to the analysis from changes to its display.

**Audit.** Check the figure on its own, then against the caption, methods, data and code as available. Put errors affecting interpretation first. For each material issue give the panel, evidence, consequence and smallest specific repair. Distinguish visible defects from unverified suspicions and optional styling. With an image alone, qualify estimates and never claim numerical reproduction. Do not rewrite files for review-only requests.

Infer routine choices from context. If a missing fact changes the scientific meaning (e.g. paired IDs, interval definition or fraction basis), ask a targeted question or leave the affected claim open. Continue independent work. Without data, provide a plan or code accepting the real schema. Use clearly labeled synthetic examples only for demonstration.

## Build the comparison

1. State the comparison, reference condition, outcome, units, independent unit and relevant limits of inference. For exploratory plots, frame a question and leave the outcome open. Check counts, missingness, duplicates, exclusions, transformations and denominators before plotting.
2. Use [Plot selection](references/plot-selection.md) for amounts, distributions, paired samples, relationships, composition, time series, dense data and networks. Choose aligned positions for precision, maps or matrices for patterns and tables for exact lookup. One panel should answer one clear question.
3. Use [Uncertainty and models](references/uncertainty.md) for intervals, dependence, model fits, diagnostic plots, survival curves and comparisons. Distinguish measured points, summaries, fitted curves, predictions and simulations. Do not infer a difference from error-bar overlap or fabricate precision.
4. Use [Computational and spatial figures](references/computational.md) for fields, maps, vectors, phase diagrams, spectra, convergence, benchmarks and optimization. Preserve gaps, constraints and unsuccessful cases. Keep results from different experiments distinct.
5. Apply [Design and delivery](references/delivery.md) for scales, color, panels, accessibility, media, captions and file checks. Make related symbols mean the same thing throughout. Generate data marks directly from the observations or computed values. Keep missing observations visible and distinguish schematic elements from measurements.

Consult only the relevant sections. For the evidence behind these choices see [Sources and scope](references/sources.md). If a host cannot open supporting files, use the core checks here and disclose the missing guidance when it affects the result.

## Verify and hand off

- Check plotted counts and a few values against the original source, including an extreme and a typical case. Recompute the headline comparison independently. Check axis limits, log domains, common panel scales, interval endpoints and legend mappings. Report discrepancies and account for excluded data.
- Render the actual export at the intended size when possible. Inspect clipping, line and text weight, symbol collisions and legibility without hue. Test whether someone seeing only the figure and caption could name the comparison and its limits. Report what was actually checked.
- Match the handoff to the request. For a finished figure, provide the artifact, source or regeneration command, a self-contained caption and appropriate text alternative. Identify assumptions that affect the comparison and any parts of the export that remain unverified.
