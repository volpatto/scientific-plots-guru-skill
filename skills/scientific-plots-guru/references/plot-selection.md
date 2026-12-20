# Choose the display by the reader's task

Start with a sentence the reader should be able to verify. “Which sample has the largest peak?” and “Where do peaks recur?” can use the same data and need different figures. For the first, align peaks on a quantitative axis. For the second, use a time-by-sample heatmap, then show selected traces on a common scale. Keep a table when readers need the values themselves.

The decisions below extend [Midway, principles 1–4 and 6, Kelleher & Wagener, sections 2.1–2.9, and Rougier et al., rules 1–3 and 7–9](sources.md). Treat them as starting points. Respect a field convention when it serves the comparison.

## Amount, rank and composition

| Reader's task | First choice | Check before plotting |
| --- | --- | --- |
| Compare totals or counts | Bars with a common zero baseline, horizontal for long names | Does exposure differ? A rate may answer a different question. Give denominator, period and units. |
| Rank estimates | Ordered dots with intervals, with a column of values if needed | Give ties equal standing. Keep natural, spatial or experimental order where it matters. Uncertain ranks need qualification. |
| Compare several treatments at each site | Grouped dots or aligned panels | Use a stable treatment order. A line connecting treatments implies a relation. Only connect matched observations or a meaningful sequence. |
| Compare differences, ratios or coefficients | Forest plot with one labeled contrast per row | Mark zero for differences and one for ratios. Separate incompatible units or adjustment sets. See [intervals](uncertainty.md). |
| Show a whole with a few distinct parts | Stacked bar for amounts, 100% stacked bar for shares | State the total and whether categories overlap. An interior segment lacks a common baseline. Align the focal part or use dots by part for close differences. |
| Show two categorical variables | Contingency heatmap, mosaic or conditional proportions | Distinguish joint counts from row or column fractions. For mosaics explain which margin sets width and what area represents. |
| Show a hierarchy | Indented dot plot for exact comparisons, treemap for an overview | Label parent totals, ensure children partition parents and disclose any aggregation into “Other”. |
| Compare ordered responses | Diverging stacked bars or ordered category frequencies | Explain where neutral responses go. Keep missing responses separate and display group sizes. |

If a pie or donut is requested, use a single complete whole with a few labeled shares, no perspective or exploded slices. Offer aligned bars when the task is to resolve close differences across groups. For a change from 20% to 25%, label the increase as 5 percentage points or 25% relative to the original share. Verify the denominator before choosing either.

## Variation and individual observations

- **Small independent groups.** Display every permissible observation. Offset equal values on the category axis only, with reproducible jitter or a swarm. Keep the measured coordinate exact. Mark the chosen summary distinctly. Do not reconstruct individuals from published aggregates.
- **Pairs and repeated measurements.** Join by stable unit ID and condition. Show matched lines or paired dots with within-unit changes alongside. For many crossings, use a difference distribution or a unit-by-time matrix. Count incomplete pairs. Never match rows by sort order. See [Weissgerber et al., Figs. 1–2](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128).
- **Histogram.** Use common bin edges for comparisons. Keep a zero frequency baseline. If bin widths vary, encode frequency per unit width so area gives count, or probability density so total area is one. Identify weight, range and denominator. Check whether moving the bin origin or changing width alters the apparent modes.
- **Empirical cumulative distribution (ECDF).** Use steps for the fraction at or below a threshold. Include ties in one jump. Read off quantiles on a common scale. For censored observations consult [survival plots](uncertainty.md).
- **Box plot.** Name the median, quartiles and actual whisker convention. Under the 1.5 × interquartile range (IQR) rule, whiskers typically stop at the most extreme observations inside the fences. Show observations beyond them unless privacy prevents this. They are not automatically errors.
- **Violin, density or ridgeline.** Report bandwidth and how widths scale across groups. Check boundary leakage at zero or physical limits, sensitivity to smoothing and spurious peaks with sparse or discrete data. Add a rug or dots where useful. Avoid inferring sample size from normalized density heights.
- **Quantile–quantile plot.** Label theoretical or reference quantiles and sample quantiles. State the reference distribution, how its parameters were set and the line convention. Inspect both tails before interpreting apparent agreement.

## Relationships and dense data

| Condition | Design move | Potential misreading |
| --- | --- | --- |
| Two measurements on each unit | Scatterplot with units and the scientifically relevant reference | A fitted line can hide clusters. Mark or facet prespecified groups and check [model support](uncertainty.md). |
| Many coincident measurements | Open or smaller marks, transparency, then hexagonal or rectangular counts | Alpha saturates. State bin dimensions, count or density, color transform and handling of empty cells. Preserve sparse extremes. |
| A third positive amount | Map **area** to the amount and show example sizes | For circles, radius is proportional to the square root of the amount. Check the library's size argument. For signed values use another encoding. |
| Several continuous variables | Scatterplot matrix for shapes, correlation matrix for a summary | Name the coefficient, pairwise sample sizes and treatment of missing data. Check nonlinear patterns and influential points in the raw pairs. |
| Two factors and a response | Interaction plot or conditional panels | Avoid joining unordered groups without explanation. Crossing sample means alone do not establish an interaction. |
| Many variables on different scales | Ordered heatmap or small multiples | Explain centering by row or column, clustering method and ordering. A row z-score removes between-row level differences. Flag constant rows. |
| High-dimensional projection | Label axes with method and, for principal component analysis, explained variance | Record scaling, fit population and parameters. Check sensitivity to initialization where relevant. Do not infer discrete classes or physical distances solely from a projection. |

For density and scatter layers, test reversed drawing order. If the apparent ranking changes, separate panels or show counts. Disclose subsampling, its selection rule and the full sample size. For confidential data, use authorized aggregation and check whether rare combinations still identify individuals.

## Time, sequences and cycles

1. Parse actual timestamps, units, time zone and expected sampling schedule. Sort **within** series. Distinguish gaps from genuinely irregular sampling. Check duplicate times before collapsing them.
2. Use points for isolated samples, a step for a held value or cumulative events, a line for a defensible path. Show the observed times. Break a line at a known outage, including when the missing row is absent from the file. Distinguish interpolated or forecast segments and their support.
3. When summarizing, state bin width and alignment, reducer, weights, coverage and treatment of partial periods. An unweighted sample mean can differ from a time average. Show extrema or an inset if averaging conceals events.
4. For seasonality, group by month or cycle phase and plot years within each group, retaining chronological context in a companion plot. For many parallel signals, compare aligned traces or use a heatmap with actual time spacing. Reserve folded horizon plots for readers who know the band convention.
5. Label a moving window's width, position and edge treatment. A centered window uses future observations. Distinguish retrospective smoothing from real-time forecasts. Mark the forecast origin and separate successive forecast horizons.
6. For angular observations, mark zero direction, rotation and wraparound. A polar histogram should explain whether radius or sector area encodes frequency. Check the discontinuity at the wrap point.

## Connections, flows and events

For a sparse network, define nodes, edge direction, weight, threshold and omissions. Fix layout across conditions and explain what distance means. For dense connectivity, use an adjacency matrix with the same ordering on both axes when appropriate. For a flow diagram, check totals entering and leaving each node, explain losses or sources and distinguish recurring people from unique counts. For overlapping sets, a matrix of membership with aligned intersection counts can preserve exact combinations more clearly than areas. For event timelines, align by a defined origin, show censoring and separate duration from date.

If the main comparison vanishes when the legend is hidden, try direct labels or repeat one highlighted series per panel with the others in light gray. Keep sufficient contrast for essential context. See [Rougier et al., Fig. 7](https://doi.org/10.1371/journal.pcbi.1003833).
