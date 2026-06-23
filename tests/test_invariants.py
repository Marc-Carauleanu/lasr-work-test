from __future__ import annotations

import numpy as np

from src.data import make_dataset
from src.experiment import held_out_template_split, permute_labels_within_template


def test_held_out_templates_are_disjoint() -> None:
    dataset = make_dataset(seed=0)
    train, test = held_out_template_split(dataset)
    assert set(dataset.template_id[train]).isdisjoint(set(dataset.template_id[test]))


def test_each_template_has_single_fingerprint_column() -> None:
    dataset = make_dataset(seed=0)
    fingerprint = dataset.X[:, 9:]
    assert np.allclose(fingerprint.sum(axis=1), 1.0)
    assert np.array_equal(fingerprint.argmax(axis=1), dataset.template_id)


def test_within_template_permutation_preserves_template_label_counts() -> None:
    dataset = make_dataset(seed=1)
    permuted = permute_labels_within_template(dataset, seed=123)
    for template in np.unique(dataset.template_id):
        rows = dataset.template_id == template
        assert int(dataset.y[rows].sum()) == int(permuted[rows].sum())
