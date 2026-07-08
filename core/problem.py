"""
Problem configuration for counterfactual explanation tasks.
Defines the problem type (regression, binary classification, or multi-classification) and the desired direction of change in the model output.
it will check if the counterfactual prediction has flipped in the desired direction compared to the original prediction, and compute a validity score based on the magnitude of change.
for classification, the validity score is the L2 distance between probability vectors plus a bonus if the class flipped in the desired direction.
For regression, it is the absolute difference in output values.
In regresion flipping is determined by checking if every component of the output moved in the desired direction (greater or less) compared to the original prediction.
In classification, flipping if we changed the class
"""

from enum import Enum
from typing import Optional

import numpy as np


class ProblemType(Enum):
    REGRESSION = "regression"
    BINARY_CLASSIFICATION = "binary-classification"
    MULTI_CLASSIFICATION = "multi-classification"
    


class ProblemConfig:
    """
    Encapsulates the problem type and decision rules for a given ML task.

    Parameters
    ----------
    problem_type : ProblemType
        The kind of supervised learning task.
    direction : str
        Desired direction of change in the model output.
        ``"greater"`` means the CF should produce a higher output value
        (or switch to a higher class). ``"less"`` is the opposite.
    threshold : float
        Decision boundary for binary classification (default 0.5).
    target : float, optional
        Regression only. An absolute value the CF prediction must *cross* to be
        considered valid: ``direction="greater"`` requires ``cf > target`` and
        ``direction="less"`` requires ``cf < target``. Use this for tasks with a
        decision threshold on a continuous output (e.g. an anomaly score that
        must drop below the model's anomaly threshold to flip ANOMALY→NORMAL).
        When ``None`` (default) validity falls back to the relative check below.
    min_change : float, optional
        Regression only, used when ``target`` is ``None``. Minimum *signed*
        movement in the desired direction required for validity: a CF is valid
        only when it moves the prediction by at least ``min_change``
        (``cf - orig`` for "greater", ``orig - cf`` for "less"). Use this to
        reject CFs that only nudge the prediction by a trivial amount. When both
        ``target`` and ``min_change`` are ``None`` (default) any directional
        movement is valid (the original behaviour).
    """

    def __init__(
        self,
        problem_type: ProblemType,
        direction: str = "greater",
        threshold: float = 0.5,
        target: Optional[float] = None,
        min_change: Optional[float] = None,
    ):
        if direction not in ("greater", "less"):
            raise ValueError("direction must be 'greater' or 'less'")
        self.problem_type = problem_type
        self.direction = direction
        self.threshold = threshold
        self.target = target
        self.min_change = min_change

    # ------------------------------------------------------------------
    # Prediction helpers
    # ------------------------------------------------------------------

    def predict_class(self, prediction: np.ndarray):
        """Return the discrete class label for a raw model output."""
        pred = np.squeeze(prediction)
        if self.problem_type == ProblemType.BINARY_CLASSIFICATION:
            return int(pred >= self.threshold)
        if self.problem_type == ProblemType.MULTI_CLASSIFICATION:
            return int(np.argmax(pred))
        # regression — scalar stays scalar, array stays array
        if pred.ndim == 0:
            return float(pred)
        return pred.astype(float)

    def has_flipped(
        self, original_pred: np.ndarray, cf_pred: np.ndarray
    ) -> bool:
        """
        Return True when the CF prediction represents the desired directional
        change compared to the original prediction.
        """
        orig = np.squeeze(original_pred)
        cf = np.squeeze(cf_pred)

        if self.problem_type == ProblemType.BINARY_CLASSIFICATION:
            orig_class = int(orig >= self.threshold)
            cf_class = int(cf >= self.threshold)
            return cf_class != orig_class

        if self.problem_type == ProblemType.MULTI_CLASSIFICATION:
            orig_class = int(np.argmax(orig))
            cf_class = int(np.argmax(cf))
            return cf_class != orig_class

        # regression — works for scalar or multi-output arrays.
        # For arrays every component must satisfy the criterion.
        orig_arr = np.atleast_1d(orig).astype(float)
        cf_arr = np.atleast_1d(cf).astype(float)

        # 1. Absolute target crossing (highest precedence).
        if self.target is not None:
            if self.direction == "greater":
                return bool(np.all(cf_arr > self.target))
            return bool(np.all(cf_arr < self.target))

        # 2. Minimum signed movement in the desired direction.
        if self.min_change is not None:
            signed = (cf_arr - orig_arr) if self.direction == "greater" \
                else (orig_arr - cf_arr)
            return bool(np.all(signed >= self.min_change))

        # 3. Any directional movement (default).
        if self.direction == "greater":
            return bool(np.all(cf_arr > orig_arr))
        return bool(np.all(cf_arr < orig_arr))

    def compute_validity(
        self, original_pred: np.ndarray, cf_pred: np.ndarray
    ) -> float:
        """
        Compute the validity score for a single counterfactual.

        For classification the score is the L2 distance between probability
        vectors plus a bonus if the class flipped in the desired direction.
        For regression it is the absolute difference in output values.

        A higher value means the CF changed the prediction more in the desired
        direction.  Returns ``0.0`` (invalid) when no desired change occurred.
        """
        orig = np.squeeze(original_pred).astype(float)
        cf = np.squeeze(cf_pred).astype(float)

        flipped = self.has_flipped(original_pred, cf_pred)
        dist = float(np.linalg.norm(orig - cf))

        if self.problem_type in (
            ProblemType.BINARY_CLASSIFICATION,
            ProblemType.MULTI_CLASSIFICATION,
        ):
            # A classification CF is only valid when the class actually flips.
            # Returning 0.0 otherwise lets the generator's validity gate reject
            # non-flipping candidates (mirrors the regression contract below).
            return dist + 1.0 if flipped else 0.0

        # regression — reuse has_flipped so scalar and array outputs
        # share the same element-wise direction check.
        if flipped:
            return dist
        return 0.0

    def __repr__(self) -> str:
        return (
            f"ProblemConfig(type={self.problem_type.value}, "
            f"direction={self.direction!r}, threshold={self.threshold}, "
            f"target={self.target}, min_change={self.min_change})"
        )
