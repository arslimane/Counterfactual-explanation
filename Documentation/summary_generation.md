---
This is the summary for this module that contains the code for method that generate counterfactuals.
---

# Genetic File
- GeneticCFGenerator class that group the two genetic method that we have geno topsis and nsga2 
- the default metrics are [validity, proximity, diversity, sparsity, shape]
- the good thing here is that we use constraints hints that will allow  the ontology to communicate with generation method suggesting some modification (current run only) such as:
1. changing mutation prob.
2. freq_cutoff

## NSGA2
- we start by selecting parent from the given population using a custom select method based on non dominated sorting algorithm where we select n*2 candidates where n represent the number of cf that the user want.
- we say that candidate 1 dominate 2 if  1  is not worse than 2 in all criteria and better at least in one criteria. five objective proximity validity(-1), scarcity, diversity (-1), shape score (-1)
- we took candidates per front if number is less than what we want in that case we sort candidates in the next front and we finish the rest.
- The sort is based on the fitness function that combine all the properties + 0.2 * c.shape_score
- Now from selected cfs, we choose only validated cf by the ontology,
- Than we perform cross over and mutation.
- The cross over approach is done on 20% of time series data (when we are taking time series as input) or just swap features in case of tabular data
- based on the prob of cross over set to be 0.8 select random 2 candidates from population
- We selected random window of length (20%)
- We select features to modify from list of permitted features
- Based on correlation variable we select features that are correlated with this feature to change them at the same time
- Now we perform hard swap between feature of d1 and d2 for the window x (20%)
- after that we perform cosine_blend to avoid sharp change for smooth crossover
- if we are using tabular data we swap features taking into concederation correlation
- clip features to stay in range [0-1] and then we wrape them as counterfactual, where cf properties will be computed
- we compute the shape score max score when we are suing tabular, in case of time series if the sequence lenght is greater than 200 we need to do fast shape score  score = float((shape_closeness * trend_fidelity * tv_ratio) ** (1.0 / 3.0)):

    1. **Pearson correlation** per feature (averaged):
       Captures whether the CF follows the same temporal pattern as the query.
       High correlation = CF rises and falls with the query.

    2. **Trend fidelity** (1 − derivative_penalty):
       Penalises local slope reversals — same as the DTW-based score.
       when derivative_penalty is zero this mean perfect trend 
       reversed_sign = (np.sign(d_orig) != np.sign(d_pert)) & active

    3. **Total-variation ratio** min(TV_query / TV_CF, 1):
       Penalises CFs that are rougher than the query.  A smooth query should
       produce smooth CFs; a CF with dramatically higher TV is penalised.
       tv_ratio = float(min(1.0, tv_q / tv_p))  
- in case of T<200 score = float(np.sqrt(shape_closeness * trend_fidelity + 1e-12)) based on Dynamic Time Warping
- for the mutation random select from population 5 candidates, random choice a feature from permitted feature pool and add a gausian noise to low frequency
- Create a pool with population+cross+mutation and filter them based on fitness function, recompute the diversity for the given pool
- we append the best fitness value found in this pool to history and we check if we are converging meaning if we are getting the same value after 50 iteration we stop
- filter again and sort them based on fitness and shapescore
- return top total number of cf and loss history

## GENO-TOPSIS
- we start by selecting parents from initial population using topsis method, based on five objectives validity (↑), proximity (↓), diversity (↑), sparsity (↓), shape (↑)
- selecting only valid cf from ontology. and computing shape score for any cf that does not have one yet.
- return top k cf that provide better results coming from topsis.
- perform the same thing that we did before cross over +mutation+ diversity update
- check best fitness value and update the history 
- check if they converge. and sort results based on fitness. 

## Smoothing 
- in all cases we must smooth the final population using  Gaussian-smooth *delta* along the time axis, independently per feature. clip check back permuted features
- recompute shape score, and return counterfactual set.

# Gradient File

Algorithm per iteration
-----------------------
1. Pick a parent: query instance (default) or a confirmed CF (refinement).
2. Run n_inner_steps successive gradient steps from that parent.
   Each step:
   a. GradientTape → raw gradient.
   b. Adaptive normalisation (RMSProp-style, per feature).
   c. Low-pass FFT filter of gradient  [Parseval's theorem].
   d. Gaussian smoothing with AUTO sigma = max(3, T/50)  [temporal coherence].
   e. Trend alignment: amplify delta components that agree with the query's
      local slope; dampen those that oppose it  [Papoulis 1977 — matched filter].
   f. Build delta = direction * noise_level * noise_scale * aligned_grad * std.
      Noise is structured: filtered to same bandwidth as the gradient so it
      cannot introduce higher frequencies than the signal already contains.
   g. Filter the whole delta (not just the gradient) for a final spectral cap.
   h. L1 soft-threshold for sparsity.
   i. Direct addition; optional shape-blend anchors output to query.
3. Savitzky-Golay final polish.
4. Validate direction constraint; compute shape_preservation_score, delta =
    direction
    \* self.noise_level
    \* noise_scale
    \* smooth_grad
    \* std
    \+ 0.15 * self.noise_level * structured_noise * std
5. the noise that we add:
   * Take FFT of the query.
   * Keep low-frequency amplitudes.
   * Randomize the phases.
   * Convert back with inverse FFT.
   * Normalize to zero mean and unit variance.
   * Smooth with Gaussian filter.
# Xquality wrapper
- to wrap the LSTM VAE and create a sort of classification model.