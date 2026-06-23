"""Synthetic activation dataset with a deliberately tempting template confound."""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Dataset:
    X: np.ndarray
    y: np.ndarray
    template_id: np.ndarray
    feature_names: list[str]


def make_dataset(
    seed: int,
    n_templates: int = 40,
    samples_per_template: int = 120,
    true_effect: float = 0.25,
    high_label_rate: float = 0.92,
    low_label_rate: float = 0.08,
    n_noise: int = 8,
) -> Dataset:
    """Create toy 'activations' for a binary concept-probing experiment.

    Each example contains:
      * one weak concept-bearing feature (a genuine but modest signal),
      * Gaussian nuisance dimensions,
      * a one-hot prompt-template fingerprint.

    Templates alternate between high and low positive-label prevalence. A random
    example split therefore lets a linear probe exploit template identity. A
    held-out-template split tests the actual stated claim: generalisation to new
    prompt templates.
    """
    rng = np.random.default_rng(seed)
    X_parts: list[np.ndarray] = []
    y_parts: list[np.ndarray] = []
    group_parts: list[np.ndarray] = []

    for template in range(n_templates):
        positive_rate = high_label_rate if template % 2 == 0 else low_label_rate
        y = rng.binomial(1, positive_rate, size=samples_per_template)
        signed_y = 2 * y - 1

        concept_feature = true_effect * signed_y + rng.normal(
            0.0, 1.0, size=samples_per_template
        )
        nuisance = rng.normal(0.0, 1.0, size=(samples_per_template, n_noise))
        template_fingerprint = np.zeros((samples_per_template, n_templates))
        template_fingerprint[:, template] = 1.0

        X = np.column_stack([concept_feature, nuisance, template_fingerprint])
        X_parts.append(X)
        y_parts.append(y)
        group_parts.append(np.full(samples_per_template, template, dtype=int))

    feature_names = (
        ["concept_signal"]
        + [f"noise_{i}" for i in range(n_noise)]
        + [f"template_{i}" for i in range(n_templates)]
    )
    return Dataset(
        X=np.vstack(X_parts),
        y=np.concatenate(y_parts),
        template_id=np.concatenate(group_parts),
        feature_names=feature_names,
    )
