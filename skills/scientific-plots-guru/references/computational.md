# Computational, physical and spatial figures

Start from the quantity, domain and constraints of the problem. These are practical checks for applying the [general design principles](sources.md) to engineering and scientific data. Use the actual model documentation to settle domain-specific conventions.

## Scalar, vector and spatial data

| Data | Display | Verify against the source |
| --- | --- | --- |
| Scalar field on a regular grid | Heatmap, labeled isolines or both | Verify axis order, origin, cell centers versus edges, coordinate spacing and units. Check a known corner to catch a transpose or vertical flip. |
| Irregular samples or unstructured mesh | Points, cell polygons or contours on the actual triangulation | Show sampling support. Mask holes, solid regions and disconnected components. Do not let interpolation bridge boundaries. Report the interpolation rule. |
| Time evolution or different conditions | Matched slices at stated coordinates and times | Fix extents, color limits, contour levels and camera across panels. If changes are small, add a signed difference with its own scale and state the subtraction order. |
| Velocity, flux or displacement | Arrows with a scale key, streamlines or components beside magnitude | Name coordinates, component basis, arrow scaling, thinning and streamline seeds. Unit arrows discard magnitude. Color by speed if needed. Streamlines in an unsteady field need not be particle paths. |
| 3D geometry or volumetric data | Orthogonal slices and a locator, with a surface view when depth is essential | State isovalue, viewpoint, cut plane and vertical exaggeration. Test occlusion from another view. Provide a quantitative section for comparisons. |
| Geographic measurements | Points for sites, areas for rates or an equal-area grid for summaries | Check coordinate reference system, projection, boundaries, time frame and exposure denominator. Distinguish missing regions from zero. Use a scale bar where meaningful and protect exact locations when required. |
| Calibrated images | Matched views with embedded scale bars and labels | Check scale from acquisition metadata, preserve originals, record crop and display mapping and mark joins. Compare like channels under consistent processing. Consult [publisher rules](graphical-abstracts.md#publisher-checks). |

With spatial coordinates in the same physical units, use equal axis units unless distortion is explicit. For vector overlays, verify one known direction and length in the rendered file. In Matplotlib, distinguish screen angles from data angles and set a shared scale for comparisons. See [Axes.quiver, angles and scale](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.quiver.html).

For a difference map, first check registration, common domain, units and interpolation error. A blank cell might mean missing data, a masked solid, an out-of-domain coordinate or a failed solve. Give these states distinct keys. A log color scale cannot represent zero. Count and explain clipped cells. A shared colorbar requires a shared mapping from values to colors.

## Phase equilibria, mixtures and constrained paths

- **Binary equilibrium.** For pressure–composition curves at fixed temperature, identify the component, pressure units, fixed temperature and mole or mass basis. For temperature–composition curves state the fixed pressure. Distinguish liquid composition x, vapor composition y and overall composition z. Label branches and phases directly. Plot measurements as symbols, model calculations as separate paths.
- **Tie lines.** Join only coexisting states at the same intensive conditions. In a two-phase molar balance, verify z = (1 − β)x + βy with vapor mole fraction β. A synthetic example with x = 0.2, y = 0.8 and β = 0.25 gives z = 0.35. Do not recover β by division when x = y. For context see the [LearnChemE lever-rule module](https://learncheme.com/quiz-yourself/interactive-self-study-modules/lever-rule/lever-rule-simulations/).
- **Ternary mixtures.** Label all vertices and tick directions. Verify component order by locating each pure vertex and a known binary point. Check nonnegativity and closure to 1 or 100% within the justified tolerance. Investigate violations before renormalizing. Report normalization and any omitted components.
- **Continuation paths and hysteresis.** Preserve branch and sweep order, especially at folds. Mark direction and initial state. Break unsupported segments at failures. Do not infer global stability from a converged solution or label an endpoint critical without independent criteria.

## Convergence and error

1. Define what converges. For an iterative solve, show the named residual norm against iteration or work, give its normalization and mark the stopping criterion. A small residual alone cannot establish discretization accuracy, conservation or physical validity. Plot these separately if available.
2. For mesh or time-step refinement, use positive error E versus characteristic spacing h on log–log axes. Specify the norm, reference solution, domain and how fields on different grids were compared. Label sample points and the direction of refinement. Keep other errors small enough to interpret the trend or state the limitation.
3. For E ≈ C hᵖ, the two-point slope is log(E₂/E₁) / log(h₂/h₁). A synthetic change from h = 0.1 to 0.05 and E = 0.04 to 0.01 gives p = 2 over that pair only. A reference slope guide is distinct from a fitted slope. Check more levels, the fitting range and any plateau before claiming asymptotic order. See [NASA, Examining Spatial (Grid) Convergence](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html).
4. If the horizontal axis is degrees of freedom N, the expected slope is −p/d only when N scales as h^(−d) in dimension d. Check refinement strategy and polynomial order. Mark exact zeros separately, report failed refinements and avoid fabricated positive floors.

## Performance, optimization and sensitivity

- **Runtime and scaling.** Give hardware, precision, workload, data split, batch size, concurrency, warm-up, synchronization, repetitions and timing boundaries as relevant. State whether preprocessing, training and transfers count. Plot latency and throughput with separate units. For strong scaling hold total work fixed. For weak scaling hold work per worker fixed and label the ideal trend.
- **Speedup.** Name the baseline and plot T₀/T with unity marked. Show paired ratios when comparing matched instances and explain the aggregation. For synthetic times A = [2, 8, 100] ms and B = [1, 4, 10] ms, median(A/B) = 2, while sum(A)/sum(B) = 110/15 ≈ 7.33. The latter answers a total-time question. Report failed or timed-out pairs separately.
- **Error versus cost.** Use one point per actual configuration on common cases. State whether lower or higher is better on each axis. Mark nondominated points only among the configurations compared. Never combine the lowest error from one run with the fastest time from another.
- **Stochastic optimization.** Separate current objective from best feasible value so far. Compare common evaluation budgets or elapsed time. Report whether failed trials count. Show variation across independent seeds, number still running and success fraction. Avoid silently extending stopped trajectories or summarizing survivors alone.
- **Sensitivity and uncertainty.** Label the base case, parameter range, units and which inputs vary together. Distinguish local perturbations from global indices and first-order from total effects. For posterior plots report the conditioning data and how contours were defined. A pairwise projection can hide higher-dimensional dependence.

## Signals and spectra

For spectra, state sampling rate, frequency units, record length, window, overlap, detrending, normalization and one- or two-sided convention as applicable. Distinguish amplitude, power and power spectral density. For a voltage signal, units may be V, V² or V²/Hz respectively. State the reference and convention for decibels. For a spectrogram, label window duration and hop. Check whether a peak persists across reasonable processing choices. See [SciPy, Welch's method and scaling](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.welch.html).

For experimental spectra, state any baseline correction, normalization, smoothing or vertical offsets. Retain access to raw traces. Preserve conventional axis direction when the field expects it and label it. Do not compare absolute peak heights after per-trace normalization.
