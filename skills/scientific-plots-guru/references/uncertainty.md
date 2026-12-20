# Uncertainty, models and diagnostics

## Decide what varies

Identify the quantity to estimate, population, independent unit, pairing, clusters, repeated measurements, sample weights, selection and missingness. Distinguish the number of units from the number of rows. For example, 12 specimens measured five times each give 60 readings on 12 specimens. Which variation matters depends on whether the task concerns repeatability within a specimen or differences among specimens.

Before drawing an interval, find its definition in the method, code or source table. If the source says only “error”, retain that ambiguity in the review. Ask for the definition before naming it. With only central estimates, show those and state the limitation. Never invent a sample size, distribution, significance marker or band.

| Reader wants to see | Display | Caption needs |
| --- | --- | --- |
| Spread of observations | Raw points, quantiles, range, interquartile range (IQR) or standard deviation (SD) | Sample, grouping, units, quantiles or multiplier. SD describes spread around a mean. |
| Sampling precision | Estimate and standard error (SE) or confidence interval (CI) | Estimator, sampling design, method, level for a CI and unit of replication. The SE describes how much the estimate varies across repeated samples. |
| Posterior uncertainty | Posterior draws, quantiles or credible intervals | Model, conditioning information, level and construction, e.g. equal-tailed or highest-density. |
| A future observation | Prediction interval or posterior predictive distribution | Future unit, horizon, conditions, level and sources of variation included. |
| Instrument uncertainty | Uncertainty bars or ellipses, possibly on both axes | Calibration, standard or expanded uncertainty, coverage factor if used and any shared systematic component. |
| Variation across simulations | Ensemble traces, quantile bands or empirical distributions | What varied, how members were selected or weighted, number of runs, failed runs and fixed inputs. |
| Numerical error | Comparison with a stated reference or refinement estimate | Norm, reference, grid, tolerance and error source. See [computational figures](computational.md). |

These choices build on [Midway, principles 5 and 7](sources.md) and [Cumming, Fidler & Vaux (2007), Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC2064100/). For independent identically distributed observations with finite variance, the usual estimated SE of the unweighted sample mean is the sample SD divided by √n. Clustering, serial dependence and weights may require a different calculation. A frequentist 95% CI refers to coverage across repetitions of the procedure under its assumptions. A 95% credible interval contains 95% posterior probability under the stated model. Neither generally encloses 95% of individual observations.

## Show the contrast directly

- Define direction explicitly, e.g. treatment minus control, or baseline time divided by new time. Draw a reference at 0 for differences and 1 for ratios. For positive ratios, a log axis gives reciprocal effects equal space. Label tick values on the original scale.
- For paired outcomes, compute within-unit contrasts before summarizing. Consider pairs (before, after) of (1, 5), (4, 3), (7, 4) in a synthetic example. Changes are 4, −1 and −3. The median change is −1, while both group medians equal 4. Subtracting those medians would give 0. See [Weissgerber et al. (2015), Fig. 2 and Box 1](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128).
- Preserve paired or clustered units when resampling. Record the statistic, resampling scheme, number of resamples, interval method and seed. Do not create an interval for a difference by subtracting marginal interval endpoints. The covariance matters.
- Check whether the plotting function expects limits or lengths. For a point at 8 with bounds [5, 10], the lower and upper lengths are 3 and 2. Verify their rendered locations, especially after transforming or back-transforming. Exponentiating a fitted mean on a log scale does not generally recover the arithmetic mean.
- Avoid inferring significance, equivalence or absence of effect from interval overlap. For a claim about a difference, report its estimate and supported interval or test. Give the test, adjustment for multiple comparisons if used and prespecified equivalence margin where relevant. Do not add a test just to decorate a plot.
- For estimates over a curve, state whether the band covers one location at a time or the entire curve simultaneously. Label nested bands explicitly. For many overlapping ribbons, facet by group or show the contrast with its own interval.

## Match the diagnostic to the question

**What was fitted?** Separate observations, summaries, model predictions and intervals with distinct marks and a key. Name the model and reference its specification, training sample, fixed covariates and averaging or conditioning choices. Show data support along the predictor. Mark extrapolation, discontinuities and validity boundaries. A smoother needs its method and parameters. Do not add a regression that changes the scientific claim.

**How close are predictions?** For predicted versus measured values, use matching units, limits, transformations and equal physical scale per unit with an identity line. A fitted line answers another question. Identify training, tuning and held-out cases. Check for reused subjects, conditions or time points across splits. Report the metric, aggregation, sample size and denominator. Relative errors are undefined at zero reference and unstable near it.

**Where does the model fail?** Plot signed residuals (define the sign) against fitted value, key inputs or run order. Add a zero line and inspect curvature, changing spread, clusters, drift and extremes. Choose residuals suited to the model. Inspect a Q–Q plot if a distributional assumption matters. These patterns motivate checks. They rarely identify a unique mechanism. See [NIST/SEMATECH, §4.4.4](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd44.htm).

**Do two measurement methods agree?** For paired methods, consider difference versus pair mean. Define the sign and show bias. For approximately normal, independent pair differences with stable spread, conventional estimated limits of agreement are the mean difference ± 1.96 SD of differences. Distinguish them from confidence limits for the bias and from acceptable tolerances. Repeated measurements or magnitude-dependent spread need additional modeling. [Bland & Altman (1986)](https://www-users.york.ac.uk/~mb55/meas/ba.htm) explain why correlation alone is insufficient.

**Does a classifier rank or calibrate well?** Define the positive class, prevalence, split and operating threshold. Show counts with a confusion matrix and identify the normalization axis. A receiver operating characteristic (ROC) curve plots the true positive rate against the false positive rate across thresholds. Add precision versus recall when false positives among rare positives matter, with the positive fraction as a no-skill reference. Compare methods on the same test cases. Report how area was calculated. For calibration, show observed frequency versus mean forecast per bin with identity line, binning rule and counts or a marginal histogram. See [Saito & Rehmsmeier (2015)](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432) and the [scikit-learn calibration guide, §1.16.1](https://scikit-learn.org/stable/modules/calibration.html).

**How long until an event?** For right-censored time to a defined event, show a Kaplan–Meier step curve when censoring is independent of event time within the relevant groups and other assumptions hold. Label time origin, unit, event, censor marks, group sizes, numbers at risk and interval method. Changes occur at events. Censoring reduces later risk sets. Flag sparse tails and dependent censoring. If competing events preclude the event of interest, check the estimand before plotting cumulative incidence. See [NIST/SEMATECH, §8.2.1.5](https://www.itl.nist.gov/div898/handbook/apr/section2/apr215.htm).
