# Counterfactual Explanation Framework — Detailed Function Report

A per-module, per-function walkthrough of how the framework works. Organised by
layer (core → generation → ontology) so the data flow is easy to follow. File
paths use markdown links — click to jump to the source.

---

## 1. Core layer — CF data model and problem definition

The core layer defines **what a counterfactual is** and **what the task is**.
Everything downstream (generators, validators, refiners) consumes these
objects.

### 1.1 [core/problem.py](core/problem.py) — `ProblemConfig`

Encapsulates the ML task description so generators stay task-agnostic.

| Function | Purpose |
|---|---|
| `ProblemType` (enum) | `REGRESSION`, `BINARY_CLASSIFICATION`, `MULTI_CLASSIFICATION`. |
| `__init__(problem_type, direction, threshold)` | Stores the task type + the desired direction of change (`"greater"` / `"less"`) + binary-decision cutoff. Rejects any other `direction`. |
| `predict_class(pred)` | Maps a raw model output to a discrete label — `int(pred >= threshold)` for binary, `argmax` for multi-class, scalar for regression. |
| `has_flipped(orig, cf)` | Returns `True` when the CF prediction represents the *desired* change direction. For binary, it checks `cf_class > orig_class` when `direction="greater"` (and `<` when `"less"`). For multi-class, any class change is considered flipped. For regression, compares the floats. |
| `compute_validity(orig, cf)` | **Fitness ingredient**. Classification: `L2(orig_probs, cf_probs) + 1.0 if flipped else 0.0`. Regression: `L2` if the CF moved in the desired direction, else `0.0` (invalid). A CF with `validity == 0` is by definition useless and gets infinite fitness. |

### 1.2 [core/counterfactual.py](core/counterfactual.py) — `Counterfactual` and `CounterfactualSet`

#### `Counterfactual`
The single-candidate dataclass. Supports both `(T, F)` time-series and `(1, F)`
tabular shapes.

| Function | What it does |
|---|---|
| `__init__(data, query_instance, model, problem_config, population)` | Stores inputs as `float32`, runs one forward pass to cache `self.prediction`, initialises all metrics to zero, then immediately calls `compute_metrics(population)`. The `shape_score` defaults to `1.0` (perfect for tabular) — it's overridden by the generator when the CF is time-series. The `realistic` flag defaults to `True` so non-ontology runs aren't affected. |
| `_predict(data)` | `model(np.expand_dims(data, 0))` then `squeeze` — internal convenience. |
| `_compute_proximity()` | `‖q − cf‖₂ / √(T·F)`. **Normalised** L2 so the scale doesn't blow up for long sequences. |
| `_compute_diversity(population)` | Minimum L2 distance from `self` to any other member of `population`. Returns `3.0` as a large default when the population is empty (first generation). This is later fed to TOPSIS/Pareto as "maximise" so isolated candidates get rewarded. |
| `_compute_sparsity()` | Counts features whose **max-over-time** absolute deviation exceeds `1e-3`. Gives one integer in `[0, F]`. For tabular, the per-feature value is just `|q-cf|`. |
| `compute_metrics(population)` | Full recompute of proximity / validity / diversity / sparsity and derived `fitness = proximity / validity` (or `inf` if invalid). Called in `__init__` and every time the population changes (after crossover / mutation). |
| `update_diversity(population)` | Cheaper partial recompute — only `diversity` and `fitness`. Used when only the population composition changes and the underlying data didn't. |
| `is_valid()` | `np.isfinite(self.fitness)` — convenient boolean predicate. |
| `to_dict()` | Plain-Python serialisation for ontology injection and UI. |
| `__eq__` / `__repr__` | Equality is `np.allclose(data, other.data, atol=1e-6)` — lets dedup sets of CFs in `np.ndarray` space. |

Fitness formula: `fitness = proximity / validity`. Lower is better. The code
always sorts by `fitness - 0.2 * shape_score` (time-series only) so a slightly
less-valid CF with much better shape can still win.

#### `CounterfactualSet`
Ordered collection with filtering and table-export helpers.

| Function | What it does |
|---|---|
| `filter_valid()` | Returns a new set containing only CFs where `is_valid()`. Does **not** mutate. |
| `get_best(n)` | Sorts valid CFs by fitness ascending, returns the top `n`. |
| `to_dataframe(feature_names, denorm_fn, change_threshold, show_all)` | Builds the comparison table. Row 0 is the query instance with all values + its prediction. Subsequent rows are each valid CF with unchanged features shown as `"-"`. **Change detection is done in normalised space** (scale-independent) but display values are in original scale when `denorm_fn` is provided. Dedup uses `tuple(np.round(cf_norm, 4))` as key. |

---

## 2. Metrics layer — [core/metrics.py](core/metrics.py)

### 2.1 `CFMetrics` (stateless helpers)

All methods read values that were already computed on the `Counterfactual`
object — they don't recompute. Keeps the API flat and avoids double work.

| Method | Returns |
|---|---|
| `proximity(cf)`, `validity(cf)`, `diversity(cf)`, `sparsity(cf)`, `fitness(cf)` | Pass-through accessors. |
| `actionability(cf, permitted_features)` | `True` iff every feature that changed (abs deviation > `1e-6`) has its index in `permitted_features`. Empty permitted list → always `True`. |

### 2.2 `CFEvaluator` (aggregates over a set)

| Method | What it does |
|---|---|
| `get_metrics(cf_set)` | `distance = mean(proximity)/n`, `implausibility = mean(diversity)`, `actionability = count of CFs that only change permitted features`. Returns `{inf, inf, 0}` for empty sets. |
| `instability(query_instance_2, cf_set_1, cf_set_2)` | Stability check: given two near-identical queries, pair CFs by index, compute average pairwise CF distance, and normalise by the query distance. Values near 0 = stable generator; values much larger than the query distance = unstable. |

---

## 3. Generation base — [generation/base.py](generation/base.py)

`CFGenerator` (ABC) defines the contract every generator obeys.

| Member | What it provides |
|---|---|
| `generate(query_instance, initial_population, **kwargs)` (abstract) | The concrete algorithm. Each subclass must produce a `CounterfactualSet`. |
| `_validate_batch(candidates, query_instance)` | If a validator is attached (ontology), delegates to `validator.validate(...)`. Otherwise returns all valid CFs. **Selected CFs are used both as output AND as seeds for the next iteration.** |
| `_enforce_permitted_features(cand, query, feature_bounds)` | Two jobs: (1) for any feature not in `permitted_features`, overwrite with the query's values (prevents the generator from touching forbidden features); (2) clamp permitted features to `(lo, hi)` when `feature_bounds` is given. Without hints or permitted list, returns the input untouched. |
| `_apply_hints(hints)` (context manager) | Temporarily multiplies generator knobs (`noise_level`, `mutation_prob`, ...) by the hint multipliers and exposes `hints.feature_bounds` via `self._active_feature_bounds`. All restored on exit. Subclasses opt in by setting `_HINT_KNOB_MAP = {local_attr: hint_mult_attr}`. |
| `_wrap_counterfactual(data, query, population)` | Convenience constructor for a `Counterfactual`. |

---

## 4. Shape utilities — [generation/shape_utils.py](generation/shape_utils.py)

Pure NumPy/SciPy. Each function documents the theorem it implements.

| Function | One-line role |
|---|---|
| `dtw_distance(x, y, band)` | Sakoe-Chiba constrained DTW on 1-D signals. Band defaults to `max(5, T//5)` — trades accuracy for O(T·band). Returns `sqrt(D[T-1, T-1])/T` (path-normalised). Falls back to RMS if the band is too narrow for a valid warping path. |
| `multivariate_dtw(original, perturbed, band)` | Average DTW per feature across a `(T, F)` array. Returns 0 for tabular. |
| `derivative_penalty(original, perturbed)` | Fraction of `(t, f)` timesteps where the CF's local slope has the *opposite* sign to the query's (flat regions ignored). Range `[0, 1]`. |
| `total_variation(signal)` | Normalised total variation `Σ|x[t+1]-x[t]|/T`. Used as a smoothness diagnostic. |
| `soft_threshold(delta, lam)` | L1 proximal operator: `sign(δ)·max(|δ|−λ, 0)`. Zero-outs anything below λ → *structural* sparsity rather than just small values. Identity when `lam ≤ 0`. |
| `frequency_filter_gradient(grad, cutoff_ratio)` | `rfft` along time, zero bins above `cutoff × Nyquist`, `irfft` back. A **spectral low-pass** on the gradient. For `T=1` returns the input unchanged. |
| `apply_frequency_perturbation(data, delta, cutoff_ratio)` | Adds `delta` in the spectral domain, but only within the low-frequency band — so high-frequency artifacts in `delta` never reach the output. |
| `smooth_delta_gaussian(delta, sigma)` | Gaussian smoothing along time axis per feature. Uses `scipy.ndimage.gaussian_filter1d`; falls back to Savitzky-Golay if SciPy is missing; returns input when `T ≤ 2`. |
| `cosine_blend(arr, other, t_start, window, overlap)` | Hann-window boundary blend used after a hard crossover. The blend ramp `α(t) = ½(1 − cos(πt/overlap))` is C¹-continuous, so the transition has no jump. Smooths both boundaries: `arr → other` at `t_start`, and `other → arr` at `t_start + window`. |
| `_fast_shape_score(original, perturbed)` | For T > 200: geometric mean of (a) Pearson correlation per feature, (b) `1 − derivative_penalty`, (c) `min(TV_query / TV_CF, 1)`. O(T·F) — avoids the O(T·band·F) DTW cost. |
| `shape_preservation_score(original, perturbed, band)` | Auto-selects: for short sequences uses `sqrt(exp(-DTW) · (1 − derivative_penalty))`; for long ones uses `_fast_shape_score`. Returns `1.0` for tabular. |

Take-away: the generators **only ever multiply these primitives together** to
keep CFs smooth, spectrally close to the query, and sparse.

---

## 5. Genetic generator — [generation/genetic.py](generation/genetic.py)

Shape-aware genetic algorithm with two interchangeable selection strategies.

### 5.1 `GeneticCFGenerator.__init__`
Stores the 5-element TOPSIS weight vector `[validity, proximity, diversity,
sparsity, shape]` (defaults `[0.5, 0.5, 0.1, 0.5, 0.3]`) and three
shape-aware flags: `use_smooth_crossover`, `use_frequency_mutation`,
`smooth_output`. `_HINT_KNOB_MAP = {"mutation_prob": "mutation_prob_mult",
"freq_cutoff": "freq_cutoff_mult"}` enables ontology-driven knob rescaling.

### 5.2 `generate(query_instance, initial_population, constraint_hints)`
1. Enters `_apply_hints(constraint_hints)`.
2. Initial population: either the caller's array, or a `(size × T × F)` uniform-random array of size `max(50, total_cfs*5)`.
3. Each seed is passed through `_enforce_permitted_features` and wrapped as a `Counterfactual`.
4. Dispatches to `_nsga2` or `_geno_topsis` based on `selection_method`.
5. If `smooth_output`, runs `_smooth_population` on the final result.
6. Returns a `CounterfactualSet`.

### 5.3 Selection loops

Both loops share the same outer skeleton — **select → validate → crossover →
mutate → filter → recompute diversity → convergence check**.

#### `_geno_topsis(population, query)`
Per iteration:
1. `_selection_topsis` picks the top-`total_cfs` by TOPSIS.
2. `_validate_batch` filters through the ontology (or just keeps valid CFs).
3. Validated CFs accumulate into `confirmed_pool` (dedup by identity). Early exit when the pool reaches `total_cfs`.
4. Parents for crossover = `validated` if any, else the `selected` set (so the population still evolves when Pellet rejects everything).
5. `_crossover` + `_mutation` produce children and mutants.
6. New population = `selected + children + mutants`, filtered to valid only.
7. `update_diversity` on every survivor.
8. `_is_convergent` checks the last `convergence_window` best-fitness values.

Final sort key: `fitness - 0.2 * shape_score` — *lower is better, but
high shape score earns a discount*.

#### `_nsga2(population, query)`
Identical skeleton; replaces `_selection_topsis` with `_custom_select_nsga2`,
which uses non-dominated sorting on the same 5 objectives.

### 5.4 TOPSIS selection — `_selection_topsis`
1. Keep only valid CFs.
2. For any CF whose `shape_score == 1.0` and `T > 1`, compute it now (deferred scoring saves DTW calls for rejected candidates).
3. Build `(N, 5)` matrix of `[validity, proximity, diversity, sparsity, shape_score]`.
4. Signs: `[+1, -1, +1, -1, +1]` (max, min, max, min, max).
5. Normalise weights; call `topsispy.topsis(...)`.
6. If the import / call fails, fall back to sorting by `fitness - 0.2*shape_score`.
7. Return the top-k as the selected parents.

### 5.5 NSGA-II — `_custom_select_nsga2`, `_dominates`, `_sort_nondominated`
- `_dominates(d1, d2)` converts the 5 objectives to "lower is better" (negate the maximise ones) and returns `True` when `d1 ≤ d2` on all 5 and strictly `<` on at least one.
- `_sort_nondominated` is textbook Deb 2002: compute `domination_count` and `dominated_by` lists; the first front = everyone with count 0; peel off successive fronts.
- `_custom_select_nsga2(k)` fills fronts top-down; partial front is tie-broken by `fitness - 0.2*shape_score`.

### 5.6 Crossover — `_crossover`
For each parent pair (probability `crossover_prob`):

- **Time series (T > 1)**:
  1. Pick a random contiguous window of length `max(1, int(T*0.2))`.
  2. Choose features via `_pick_features` (respects `correlated_features` groups).
  3. Hard-swap the chosen window between `d1` and `d2`.
  4. If `use_smooth_crossover`: apply `cosine_blend` on an `overlap = max(2, window//4)` region at each boundary so the cut becomes C¹-continuous.

- **Tabular (T = 1)**: swap random feature values between the two parents.

Each child goes through `_enforce_permitted_features`, is clipped to `[0, 1]`,
wrapped as a `Counterfactual`, assigned a fresh `shape_score`, and appended.

### 5.7 Mutation — `_mutation`
Fires with probability `mutation_prob`.

- **Time series + `use_frequency_mutation`**:
  1. `rfft` the chosen feature column.
  2. Inject complex Gaussian noise (`σ = 0.1`) into the **lowest** `floor(T·freq_cutoff)` bins.
  3. `irfft` back.
  4. Compute `delta = mutated − original`, soft-threshold with `λ = 0.05`, clip into `[0, 1]`. This keeps mutations smooth (no new high-frequency content) and sparse (sub-λ deltas zeroed).

- **Tabular / fallback**: uniform noise in `[-0.2, 0.2]`, soft-threshold, clip.

### 5.8 Convergence — `_is_convergent`
Returns `True` when the last `convergence_window` best-fitness values span less
than `convergence_tol` *and* are all above 0.5 (prevents premature stop during
very-low-fitness plateaus).

### 5.9 Output smoothing — `_smooth_population`
For each CF: compute `delta = cf − query`, smooth it with `smooth_delta_gaussian`
(auto `σ = max(2.0, T/50)`), re-wrap, and *only accept* the smoothed version if
it stays valid. Otherwise keep the raw one. This post-processing step makes CFs
more visually interpretable without ever sacrificing validity.

---

## 6. Gradient generator — [generation/gradient.py](generation/gradient.py)

Gradient-descent-based search with a heavy shape-aware pipeline.

### 6.1 Overview of one outer iteration

```
parent_selection → n_inner × gradient_step_enhanced → final Savitzky-Golay
                 → clip → enforce_permitted → Counterfactual
                 → validate_batch → if accepted: add to confirmed_pool
```

### 6.2 `generate(...)` and `_generate_core`
- Applies hints, then:
- `is_timeseries = T > 1` → all FFT/smoothing ops auto-disabled for tabular.
- `n_inner = n_inner_steps if T <= 5000 else 1` — for 37 500-step SOH windows, each extra inner step is 2×F numerical forward passes, so it's capped.
- Seeds a uniform-random `max(10, total_cfs*2)` initial pool (when none supplied).
- Initialises `_grad_sq_accum` (RMSProp accumulator) to `1e-4`.
- Computes per-feature `noise_scale` via `_compute_noise_scale`.

Per outer iteration:
1. **Parent selection**: default start = query instance. With 35% chance (and only if a confirmed pool exists) → refine an existing CF. With 30% chance (and no confirmed CFs, after iter 10) → pick from the initial pool. This keeps most starts anchored to the query (smooth) with occasional diversification.
2. **Inner loop**: `n_inner` successive `_gradient_step_enhanced` calls starting from the chosen parent. Multiple tiny coherent steps > one noisy big step.
3. **Final Savitzky-Golay polish** via `_smooth` (time-series only).
4. Clip to `[0, 1]`, enforce permitted features, wrap as a `Counterfactual`, append to `all_candidates`.
5. Skip if `validity < validity_threshold`.
6. Compute `shape_score`.
7. `_validate_batch` → any accepted go into `confirmed_pool`, `update_diversity` on the pool.
8. Early exit when `len(confirmed_pool) >= total_cfs`.

Final ranking uses `fitness - 0.2 * shape_score` (same as genetic).

### 6.3 The 10-step `_gradient_step_enhanced`

This is the algorithmic heart.

1. **Gradient** via `_compute_gradient(data)`.
2. **Adaptive normalisation**: `_grad_sq_accum = 0.9*acc + 0.1*grad²` → `adapted = grad / sqrt(acc + 1e-8)`; then min-max normalise into `[0, 1]`. For T=1 falls back to pure min-max.
3. **Low-pass FFT filter** (`frequency_filter_gradient`) — first spectral cap.
4. **Gaussian smoothing** — `sigma = smooth_sigma if >0 else max(3, T/50)`.
5. **Trend alignment** (when `trend_align_beta > 0`):
   - `q_slope = np.diff(query, prepend=query[:1])`
   - `trend_dir = sign(q_slope)`
   - `effective_sign = sign(direction * smooth_grad)`
   - `agrees = (effective_sign == trend_dir)`
   - `trend_factor = 1 + beta·(2·agrees - 1)` — i.e. `1+β` when aligned, `1-β` when opposed.
   - `smooth_grad *= trend_factor` — amplifies components that move the signal in the same direction as the query's local slope; dampens the ones that fight it.
6. **Delta construction**:
   - `std = std(query, axis=0) + 1e-8`
   - `direction = +1` if `"greater"` else `-1`
   - `structured_noise` via `_query_matched_noise` (time-series) or plain Gaussian (fallback).
   - `delta = direction · noise_level · noise_scale · smooth_grad · std + 0.15 · noise_level · structured_noise · std`
7. **Delta-level FFT cap** — second spectral pass on the whole delta to kill residuals introduced by the `grad × noise_scale × std` products.
8. **L1 soft-threshold** with `lam = sparsity_lambda · noise_level`.
9. **Apply**: `perturbed = data + delta`.
10. **Shape blend**: `perturbed = (1 - shape_blend) * perturbed + shape_blend * query` — soft anchor that prevents the CF from drifting into implausible spectral territory.

### 6.4 `_query_matched_noise(query, T, cutoff, sigma)`
Per feature:
1. `rfft(query[:, f])` → complex spectrum `Q`.
2. Zero amplitudes above `cutoff × Nyquist` (bandlimit).
3. **Randomise the phases** only of low-frequency bins (keeps amplitudes = keeps the query's peaks, troughs, periodicity).
4. `irfft` → time-domain noise whose *amplitude spectrum matches the query's*.
5. Normalise to zero mean, unit std per feature.
6. Apply the same Gaussian σ as the gradient — guarantees identical bandwidth.

Result: noise that "looks like" the query rather than generic white wiggles.
Crucial for not polluting the CF with spectral content the signal never has.

### 6.5 `_compute_gradient(data)` — analytic → numerical fallback
1. Try `tf.GradientTape` for `∂pred/∂input`. If the gradient is finite, return it.
2. Otherwise (e.g. `TFSMLayer` SavedModel that doesn't support backprop): central-difference per feature with `eps = std(data)·0.01 + 1e-5`. Costs `2·F` forward passes. The resulting per-feature gradient is **broadcast uniformly across all timesteps** — the downstream Gaussian + FFT + trend-align pipeline then shapes it temporally, so the CF still follows the signal structure.

### 6.6 Utilities
- `_smooth(data)` — Savitzky-Golay along time per feature (`window`, `poly`); returns input unchanged when SciPy missing or `window < 3`.
- `_compute_noise_scale(query)` — `|query − mean(query)|` min-max normalised. Feeds step 6 so timesteps far from the feature mean get more latitude to change.

---

## 7. Ontology pipeline

Two-stage contract: **validate** CFs against SWRL rules, then **refine**
generators by feeding the violation pattern back as hints.

### 7.1 [ontology/code/ontology_validator.py](ontology/code/ontology_validator.py)

**`OntologyValidator`** injects CF candidates, runs Pellet, keeps only those
classified `RealisticCounterfactual`.

- `_ensure_loaded()` — loads the OWL file once into owlready2's default world (SWRL classification is unreliable against fresh `World` objects). Attaches the cell spec as a `BatteryCellSpecification` individual.
- `_scores_from_cf(cf)` — maps the 5 CF metrics to the 7-key scoring dict used by Family-A SWRL rules. `actionability` and `physical_consistency` are hard-coded to `1.0` because those are enforced elsewhere.
- `filter_realistic(candidates, query_instance, original_pred)`:
  1. Injects each CF as a `Counterfactual` individual + a `TimeSeriesInput` with aggregate data properties (`hasMaxVoltage`, `hasMeanTemperature`, ...). `detailed=False` skips per-timestep measurements — essential for T=37500 windows.
  2. Each CF gets a globally-unique name (`CF_cand_{counter:07d}`) to avoid IRI collisions in the shared world.
  3. Runs Pellet once for the whole batch (`run_reasoner_and_tag_realistic`).
  4. For every injected individual, walks `is_a` for the three unrealistic subclasses (`NotRespectingCFProperties` / `NotConformToDatasheet` / `ViolatesPhysicalLaw`), and walks every `is*Respected` flag to extract the numeric `cf_value` vs `limit_value`.
  5. Tags each CF's `.realistic` boolean so downstream code can filter without re-running Pellet.
  6. Records timings and per-rule counts into `self.last_metrics` (a `ValidationMetrics`).
  7. Destroys the injected ABox so the next call starts clean.
- `validate(candidates, query_instance)` — one-arg shim that recomputes `original_pred` from the first candidate's model, then calls `filter_realistic`.

#### The three violation families
- **`_FAIL_A`** — Family A, CF-quality thresholds. Each flag maps to a quality property (validity, proximity, ...) and its score/threshold data properties.
- **`_FAIL_B`** — Family B, datasheet limits. Each flag pairs a CF aggregate (`hasMaxVoltage`) with a spec limit (`hasChargeCutoffVoltage`).
- **`_FAIL_C`** — Family C, physical laws. Compares the CF aggregate against the *query* aggregate (same property).
- `_collect_violations(ind, spec)` walks every flag and produces one structured dict per fired rule, carrying rule name, family, description, and values — used for logging and hint derivation.

### 7.2 [ontology/code/constraint_feedback.py](ontology/code/constraint_feedback.py)

**`ConstraintHints`** — the "teaching signal" dataclass. Fields:
- `noise_scale_mult`, `sparsity_lambda_mult`, `shape_blend_mult`, `trend_align_mult`, `freq_cutoff_mult`, `mutation_prob_mult` — all default `1.0` (no-op).
- `feature_bounds: Dict[int, (lo, hi)]` — per-feature clamps.
- `refine_seeds`, `reason` — audit trail and priority seeds.
- `is_identity()`, `approx_equal(other)`, `to_dict()` — helpers for stall detection and RunMetrics.

**`hints_from_metrics(metrics, refine_seed_limit)`** — pure translator:
- Identity hints when nothing failed.
- **Family A**: for each violated rule, look up `_A_BASE[rule]` (e.g. `isProximityRespected → {noise_scale: 0.7, sparsity_lambda: 1.5}`) and apply it *graded by failure fraction*:
  ```
  applied = 1 + (base - 1) * fraction
  ```
  So base=0.7 with 80% failure → 0.76, with 20% → 0.94. Smooth teaching, no oscillation.
- **Family B**: count fraction of CFs with at least one B-violation, shrink `noise_scale_mult` via `_B_NOISE_SHRINK = 0.5`. `_bounds_from_family_b` is a hook (currently returns `{}` by default; use-cases can post-process to add clamps).
- **Family C**: one lump via `_C_BASE` (`shape_blend × 1.2`, `trend_align × 1.5`, `freq_cutoff × 0.85`).
- Combination rule: shrinking multipliers take the *minimum*, growing ones the *maximum*, so opposing rules can't cancel out.

### 7.3 [ontology/code/ontology_refiner.py](ontology/code/ontology_refiner.py)

**`OntologyRefiner.refine(query, initial_population, original_pred)`** — outer teaching loop.

Per iteration:
1. `self.generator.generate(query, population, constraint_hints=current_hints)`.
2. Filter through `validator.filter_realistic` → `realistic`.
3. For each realistic CF, dedup by `data.tobytes()` and add to `pool`.
4. Record an `IterationMetrics` (generator time, Pellet time, hints applied, counts).
5. If `len(pool) >= target` → stop with `reached_target`.
6. Build next-iteration hints: `hints_from_metrics(val_metrics)` when `teach=True`, else identity.
7. **Stall check**: increment `stall_count` only when the hints converged (`approx_equal` to the previous iteration's) *and* no new CFs were added. After `stall_patience` iterations → `stop_reason = "stalled"` (or `"no_realistic"` if the pool is empty).
8. **Re-seed** the next population:
   - Genetic: `concat(initial_population, pool_stack)` if both available; else whichever exists.
   - Gradient: `pool_stack` replaces the initial population (gradient generator wants good seeds more than diversity).

Final: sort pool by fitness, truncate to `target`. **Empty pool returns empty set** — never leaks unrealistic CFs downstream when ontology mode is active.

---

## 8. End-to-end data flow (ontology mode, battery SOH)

```
1.  Load cell H5 → slice into (N, 37500, 3) windows
2.  Load model  → FixedWindowSOHModel wrapper
3.  Score windows, pick top-N lowest-SOH queries
4.  For each query:
      OntologyRefiner.refine(query, initial_pop, original_pred)
        ├── loop (max 50 iterations):
        │     ├── Generator.generate(query, pop, hints)  # genetic or gradient
        │     │     ├── seed population
        │     │     ├── evolve / descend
        │     │     └── return CounterfactualSet
        │     ├── filter_valid
        │     ├── OntologyValidator.filter_realistic
        │     │     ├── inject CFs + TimeSeriesInput
        │     │     ├── run Pellet (~1.2s)
        │     │     ├── tag is_a classifications
        │     │     └── collect violations
        │     ├── add new to pool
        │     ├── build hints_from_metrics
        │     ├── stall / target check
        │     └── re-seed population
        └── return top-K realistic CFs
5.  Visualize + save
```

---

## 9. Key design invariants

- **Smooth defaults for tabular (T=1)**: every FFT, Gaussian, DTW, and Hann operation auto-disables for `T=1` so tabular use cases (`adult`) use the original simple algorithm without code changes.
- **Lazy shape scoring**: `shape_score` is only computed when a candidate enters TOPSIS ranking or is added to the confirmed pool — not on every CF at construction time. Saves DTW calls on candidates that get filtered out early.
- **Two forms of sparsity**: (1) `soft_threshold(delta, λ)` prevents small wobbles from accumulating into many-feature changes; (2) `permitted_features` hard-constrains which features can ever change.
- **Two forms of trend preservation**: (1) `trend_align` (gradient) amplifies aligned gradient components; (2) `shape_blend` (gradient) mixes query back in; (3) `_smooth_population` (genetic) smooths the delta post-hoc. All are conservative — they only replace a CF with its smoothed version when validity survives.
- **Separation of concerns**: core has no dependency on ontology; generation has no dependency on ontology (it uses `validator.validate` polymorphically); ontology imports generation for the concrete `GeneticCFGenerator` / `GradientCFGenerator` type-checks during re-seeding.
