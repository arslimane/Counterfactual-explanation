"""
Data loading, preprocessing, and model-training utilities.

``DataProcessor`` is a single object that handles:
* Loading CSV / JSON datasets.
* Encoding categorical features with ``sklearn.LabelEncoder``.
* Min-max normalisation of inputs and outputs.
* Building sliding-window sequences for time-series models.
* Train / test splitting.
* Providing denormalisation callables for the visualiser.

It replaces ``Data_preparing/Generate_models.py`` and unifies the scattered
normalisation helpers that existed in multiple generation files.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, List, Optional, Tuple

import numpy as np
import pandas as pd

from core.problem import ProblemConfig, ProblemType


class DataProcessor:
    """
    End-to-end data pipeline for counterfactual explanation experiments.

    Parameters
    ----------
    data : pd.DataFrame | str | Path
        Raw data as a DataFrame, or a path to a ``.csv`` / ``.json`` file.
    input_features : list[str]
        Column names to use as model inputs.
    output_feature : str
        Column name to use as the model target.
    problem_config : ProblemConfig
        Describes the task type so that target encoding is handled correctly.
    n_steps_in : int
        Number of consecutive time steps per input window (1 for tabular).
    n_steps_out : int
        Number of consecutive time steps to predict (1 for tabular/regression).
    normalize_method : str
        ``"minmax"`` (default) — only MinMax scaling is currently supported.
    """

    def __init__(
        self,
        data,
        input_features: List[str],
        output_feature: str,
        problem_config: ProblemConfig,
        n_steps_in: int = 1,
        n_steps_out: int = 1,
        normalize_method: str = "minmax",
    ):
        self.input_features = input_features
        self.output_feature = output_feature
        self.problem_config = problem_config
        self.n_steps_in = n_steps_in
        self.n_steps_out = n_steps_out
        self.normalize_method = normalize_method

        # Populated by fit()
        self._x_min: Optional[np.ndarray] = None
        self._x_max: Optional[np.ndarray] = None
        self._y_min: Optional[float] = None
        self._y_max: Optional[float] = None
        self._encoders: dict = {}          # column → LabelEncoder
        self._categorical_columns: List[str] = []
        self._df: Optional[pd.DataFrame] = None

        self._load(data)

    # ------------------------------------------------------------------
    # Loading
    # ------------------------------------------------------------------

    def _load(self, data) -> None:
        if isinstance(data, pd.DataFrame):
            self._df = data.copy()
        else:
            path = Path(data)
            if path.suffix == ".csv":
                self._df = pd.read_csv(path)
            elif path.suffix == ".json":
                with open(path, "r") as fh:
                    raw = json.load(fh)
                self._df = pd.DataFrame(raw)
            else:
                raise ValueError(f"Unsupported file type: {path.suffix}")
        # Replace sentinel missing-value marker used in legacy datasets
        self._df.replace("?", np.nan, inplace=True)
        self._df.dropna(inplace=True)
        self._df.reset_index(drop=True, inplace=True)

    # ------------------------------------------------------------------
    # Fitting (encode + normalise)
    # ------------------------------------------------------------------

    def fit(self) -> "DataProcessor":
        """
        Fit encoders and scalers on the full dataset.

        Must be called before ``transform()``, ``build_sequences()``, or
        ``train_test_split()``.
        """
        from sklearn.preprocessing import LabelEncoder  # type: ignore

        df = self._df.copy()

        # --- Encode categoricals ----------------------------------------
        for col in self.input_features:
            if df[col].dtype == object:
                enc = LabelEncoder()
                df[col] = enc.fit_transform(df[col].astype(str))
                self._encoders[col] = enc
                self._categorical_columns.append(col)

        X_raw = df[self.input_features].values.astype(float)

        # --- Normalise inputs -------------------------------------------
        self._x_min = X_raw.min(axis=0)
        self._x_max = X_raw.max(axis=0)
        # Avoid division by zero for constant features
        _x_range = np.where(self._x_max - self._x_min == 0, 1.0, self._x_max - self._x_min)

        # --- Normalise target ------------------------------------------
        y_raw = df[self.output_feature].values.astype(float)
        self._y_min = float(y_raw.min())
        self._y_max = float(y_raw.max())

        return self

    # ------------------------------------------------------------------
    # Transform / inverse-transform
    # ------------------------------------------------------------------

    def transform_X(self, X: np.ndarray) -> np.ndarray:
        """Min-max normalise input features to [0, 1]."""
        _range = np.where(self._x_max - self._x_min == 0, 1.0, self._x_max - self._x_min)
        return ((X - self._x_min) / _range).astype(np.float32)

    def inverse_transform_X(self, X_norm: np.ndarray) -> np.ndarray:
        """Invert min-max normalisation on input features."""
        _range = self._x_max - self._x_min
        return (X_norm * _range + self._x_min).astype(np.float32)

    def transform_y(self, y: np.ndarray) -> np.ndarray:
        """Min-max normalise targets to [0, 1]."""
        _range = self._y_max - self._y_min if self._y_max != self._y_min else 1.0
        return ((y - self._y_min) / _range).astype(np.float32)

    def inverse_transform_y(self, y_norm: np.ndarray) -> np.ndarray:
        """Invert min-max normalisation on targets."""
        _range = self._y_max - self._y_min if self._y_max != self._y_min else 1.0
        return (y_norm * _range + self._y_min).astype(np.float32)

    def get_denorm_fn(self) -> Callable[[np.ndarray], np.ndarray]:
        """
        Return a callable that denormalises a CF data array.

        Suitable for passing to ``CounterfactualSet.to_dataframe(denorm_fn=…)``
        and ``CFVisualizer(denorm_fn=…)``.
        """
        return self.inverse_transform_X

    # ------------------------------------------------------------------
    # Sequence building (time-series)
    # ------------------------------------------------------------------

    def build_sequences(self) -> Tuple[np.ndarray, np.ndarray]:
        """
        Build sliding-window sequences from the dataset.

        Returns
        -------
        X : np.ndarray, shape ``(N, n_steps_in, n_features)``
        y : np.ndarray, shape ``(N, n_steps_out)`` or ``(N,)`` for tabular
        """
        from sklearn.preprocessing import LabelEncoder  # type: ignore

        df = self._df.copy()
        for col, enc in self._encoders.items():
            df[col] = enc.transform(df[col].astype(str))

        X_raw = df[self.input_features].values.astype(float)
        y_raw = df[self.output_feature].values.astype(float)

        X_norm = self.transform_X(X_raw)
        y_norm = self.transform_y(y_raw)

        if self.n_steps_in == 1:
            # Tabular: shape (N, 1, F)
            X_seq = X_norm.reshape(len(X_norm), 1, X_norm.shape[1])
            y_seq = y_norm.reshape(-1, 1)
        else:
            X_seq, y_seq = self._sliding_window(X_norm, y_norm)

        return X_seq.astype(np.float32), y_seq.astype(np.float32)

    def _sliding_window(
        self, X: np.ndarray, y: np.ndarray
    ) -> Tuple[np.ndarray, np.ndarray]:
        X_list, y_list = [], []
        N = len(X)
        for i in range(N - self.n_steps_in - self.n_steps_out + 1):
            X_list.append(X[i : i + self.n_steps_in])
            if self.n_steps_out == 1:
                y_list.append(y[i + self.n_steps_in])
            else:
                y_list.append(y[i + self.n_steps_in : i + self.n_steps_in + self.n_steps_out])
        return np.array(X_list), np.array(y_list)

    # ------------------------------------------------------------------
    # Train / test split
    # ------------------------------------------------------------------

    def train_test_split(
        self, test_size: float = 0.2
    ) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        Build sequences then split into train and test sets.

        Returns
        -------
        x_train, x_test, y_train, y_test : np.ndarray
        """
        X, y = self.build_sequences()
        n = len(X)
        split = int(n * (1 - test_size))
        return X[:split], X[split:], y[:split], y[split:]

    # ------------------------------------------------------------------
    # Query instance extraction
    # ------------------------------------------------------------------

    def get_query_instance(self, idx: int) -> np.ndarray:
        """
        Return a single normalised sample at *idx* suitable for CF generation.

        Shape: ``(n_steps_in, n_features)`` (or ``(1, n_features)`` for tabular).
        """
        X, _ = self.build_sequences()
        if idx < 0 or idx >= len(X):
            raise IndexError(f"Index {idx} out of range [0, {len(X) - 1}].")
        return X[idx]  # shape (T, F)

    # ------------------------------------------------------------------
    # Metadata helpers
    # ------------------------------------------------------------------

    def get_feature_names(self) -> List[str]:
        """Return the list of input feature names."""
        return list(self.input_features)

    def get_raw_dataframe(self) -> pd.DataFrame:
        """Return the (cleaned) raw DataFrame."""
        return self._df.copy()

    def get_normalised_dataframe(self) -> pd.DataFrame:
        """Return a normalised version of the input features as a DataFrame."""
        from sklearn.preprocessing import LabelEncoder  # type: ignore

        df = self._df.copy()
        for col, enc in self._encoders.items():
            df[col] = enc.transform(df[col].astype(str))
        X_raw = df[self.input_features].values.astype(float)
        X_norm = self.transform_X(X_raw)
        return pd.DataFrame(X_norm, columns=self.input_features)

    @property
    def n_features(self) -> int:
        return len(self.input_features)

    @property
    def categorical_columns(self) -> List[str]:
        return list(self._categorical_columns)

    @property
    def encoders(self) -> dict:
        return self._encoders
