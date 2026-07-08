"""
Genetic-algorithm counterfactual search (extracted from competitors/Testing_Comte.ipynb).

Multi-objective fitness combining prediction loss and input distortion, with
elitist crossover + Gaussian mutation. Originally hard-coded to ``(100, 3)``
SOC inputs and "greater" direction; this extraction parameterises both.

Notebook bug fix: cell 8 referenced the notebook global ``queryinstance1``
inside the GA's crossover step; we use ``original_input`` instead so the GA
works on arbitrary query instances.

API
---
``generate(query, X_train, model, direction, total_cf, ...) -> list[np.ndarray]``
"""

from __future__ import annotations

from typing import Callable, List, Optional

import numpy as np


def _predict_one(model: Callable, x: np.ndarray) -> np.ndarray:
    return np.asarray(model(np.expand_dims(x, axis=0)))[0]


def _direction_passes(direction: str, cf_pred: np.ndarray, ref_pred: np.ndarray) -> bool:
    cf = np.atleast_1d(np.squeeze(cf_pred)).astype(float)
    ref = np.atleast_1d(np.squeeze(ref_pred)).astype(float)
    if direction == "greater":
        return bool(np.all(cf > ref))
    return bool(np.all(cf < ref))


def _fitness(
    candidate: np.ndarray,
    original_input: np.ndarray,
    model: Callable,
    target_output: np.ndarray,
    alpha: float = 0.7,
) -> float:
    pred = _predict_one(model, candidate)
    pred_flat = np.asarray(pred).astype(np.float64).flatten()
    tgt_flat = np.asarray(target_output).astype(np.float64).flatten()
    n = min(pred_flat.shape[0], tgt_flat.shape[0])
    if n == 0:
        prediction_loss = float("inf")
    else:
        prediction_loss = float(np.mean((pred_flat[:n] - tgt_flat[:n]) ** 2))
    input_distortion = float(np.mean((candidate - original_input) ** 2))
    return alpha * prediction_loss + (1.0 - alpha) * input_distortion


def generate(
    query_instance: np.ndarray,
    X_train: np.ndarray,
    model: Callable,
    direction: str = "greater",
    total_cf: int = 10,
    target_output: Optional[np.ndarray] = None,
    population_size: int = 20,
    generations: int = 120,
    mutation_rate: float = 0.3,
    alpha: float = 0.85,
    distance_threshold: float = 0.1,
    pred_tol: float = 1e-3,
    max_threshold_retries: int = 3,
    target_overshoot: float = 2.0,
    mutation_sigma: float = 0.05,
) -> List[np.ndarray]:
    """
    Run the Comte GA and return up to ``total_cf`` counterfactuals.

    Parameters
    ----------
    query_instance : np.ndarray
        Shape (T, F). The instance to explain.
    X_train : np.ndarray
        Shape (N, T, F). Pool used to seed the initial population (candidates
        close to the query but with a different prediction).
    model : callable
        Maps (B, T, F) numpy -> (B, output_dim) numpy.
    direction : {"greater", "less"}
        Defines what "different prediction" means for seeding.
    total_cf : int
        Number of returned CFs (top ``total_cf`` of the final population).
    target_output : np.ndarray, optional
        Reference prediction the GA tries to approach. When omitted we derive
        it from the query prediction by amplifying it in the desired direction
        (×1.1 for "greater", ×0.9 for "less").
    population_size : int
        GA population size (must be <= filtered candidates after retries).
    generations : int
        GA outer iterations.
    mutation_rate : float
        Probability of injecting Gaussian noise per child.
    alpha : float
        Weight on prediction loss vs. input distortion in the fitness.
    distance_threshold : float
        Initial mean-abs distance ceiling for seeding candidates from X_train.
        Loosened by 1.5x each retry when too few candidates qualify.
    pred_tol : float
        Minimum mean-abs prediction difference from the query for a seed
        candidate to qualify.
    max_threshold_retries : int
        How many times to loosen ``distance_threshold`` before giving up.

    Returns
    -------
    list[np.ndarray]
        Best individuals from the final population (length <= ``total_cf``).
    """
    query = np.asarray(query_instance, dtype=np.float32)
    X_train = np.asarray(X_train, dtype=np.float32)
    input_shape = query.shape
    orig_pred = _predict_one(model, query)
    orig_flat = np.atleast_1d(np.squeeze(orig_pred)).astype(float)

    if target_output is None:
        if direction == "greater":
            target_output = orig_flat * 1.1 + 1e-3
        else:
            target_output = orig_flat * 0.9 - 1e-3
    target_output = np.asarray(target_output, dtype=np.float32)

    # Aim BEYOND the requested target. Under the MSE-to-target fitness the GA
    # converges to ~the target but lands slightly short, so a CF aimed exactly
    # at the validity bar (orig ± min_change) ends up just under it and counts
    # as invalid. Overshooting by ``target_overshoot`` (default 2x the requested
    # move relative to the query) makes the converged CF clear the bar.
    of = orig_flat.astype(np.float32)
    to = target_output.astype(np.float32).flatten()
    n_t = min(of.shape[0], to.shape[0])
    target_output = (of[:n_t] + np.float32(target_overshoot) * (to[:n_t] - of[:n_t])).astype(np.float32)

    threshold = float(distance_threshold)
    filtered: List[np.ndarray] = []

    for attempt in range(max_threshold_retries + 1):
        filtered = []
        for candidate in X_train:
            avg_distance = float(np.mean(np.abs(candidate - query)))
            if avg_distance >= threshold:
                continue
            cand_pred = _predict_one(model, candidate)
            cand_flat = np.atleast_1d(np.squeeze(cand_pred)).astype(float)
            n = min(cand_flat.shape[0], orig_flat.shape[0])
            if n == 0:
                continue
            if float(np.mean(np.abs(cand_flat[:n] - orig_flat[:n]))) > pred_tol:
                filtered.append(candidate)
        if len(filtered) >= population_size:
            break
        threshold *= 1.5

    if len(filtered) < population_size:
        # Fall back to filling with random samples from X_train so the GA can still run.
        if len(X_train) == 0:
            return []
        extra_needed = population_size - len(filtered)
        extra_idx = np.random.choice(len(X_train), size=extra_needed, replace=True)
        filtered.extend(list(X_train[extra_idx]))

    filtered_arr = np.asarray(filtered, dtype=np.float32)
    indices = np.random.choice(len(filtered_arr), size=population_size, replace=False)
    population = filtered_arr[indices].copy()

    for _gen in range(generations):
        fitness_scores = np.array([
            _fitness(population[i], query, model, target_output, alpha=alpha)
            for i in range(len(population))
        ])
        sorted_idx = np.argsort(fitness_scores)
        population = population[sorted_idx]

        next_gen: List[np.ndarray] = []
        while len(next_gen) < population_size:
            pick = np.random.choice(min(10, len(population)), 2, replace=False)
            parents = population[pick]
            crossover_point = int(np.random.randint(1, input_shape[0]))
            # Proper two-parent crossover (parents[0][:cp] + parents[1][cp:]).
            # The original notebook spliced the QUERY's head onto a parent,
            # which anchored every child to the query and prevented the GA from
            # exploring far enough to reach the target — so it never crossed the
            # validity bar. Mixing two parents lets the population actually move.
            child = np.concatenate(
                (parents[0][:crossover_point], parents[1][crossover_point:]),
                axis=0,
            ).astype(np.float32)
            if np.random.rand() < mutation_rate:
                child = child + np.random.normal(0, mutation_sigma, size=input_shape).astype(np.float32)
            next_gen.append(child)
        population = np.asarray(next_gen, dtype=np.float32)

    # Final ranking + return.
    fitness_scores = np.array([
        _fitness(population[i], query, model, target_output, alpha=alpha)
        for i in range(len(population))
    ])
    order = np.argsort(fitness_scores)
    population = population[order]
    return [population[i].copy() for i in range(min(total_cf, len(population)))]
