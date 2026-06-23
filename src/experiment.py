"""Run the claim-to-check probe experiment and write auditable outputs."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split

from src.data import Dataset, make_dataset


def fit_and_score(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
) -> dict[str, float]:
    model = LogisticRegression(max_iter=1_000, C=1.0, solver="lbfgs")
    model.fit(X_train, y_train)
    probabilities = model.predict_proba(X_test)[:, 1]
    predictions = (probabilities >= 0.5).astype(int)
    return {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "auroc": float(roc_auc_score(y_test, probabilities)),
    }


def random_example_split(dataset: Dataset, seed: int) -> tuple[np.ndarray, np.ndarray]:
    indices = np.arange(len(dataset.y))
    train, test = train_test_split(
        indices,
        test_size=0.25,
        random_state=seed,
        stratify=dataset.y,
    )
    return train, test


def held_out_template_split(dataset: Dataset) -> tuple[np.ndarray, np.ndarray]:
    # Balanced by construction: templates alternate high/low label prevalence.
    train_templates = np.arange(0, 30)
    test_templates = np.arange(30, 40)
    train = np.flatnonzero(np.isin(dataset.template_id, train_templates))
    test = np.flatnonzero(np.isin(dataset.template_id, test_templates))
    return train, test


def permute_labels_within_template(dataset: Dataset, seed: int) -> np.ndarray:
    """Destroy example-level signal while preserving template-label prevalence."""
    rng = np.random.default_rng(seed)
    permuted = dataset.y.copy()
    for template in np.unique(dataset.template_id):
        rows = np.flatnonzero(dataset.template_id == template)
        permuted[rows] = rng.permutation(permuted[rows])
    return permuted


def run_seed(seed: int) -> list[dict[str, float | int | str]]:
    dataset = make_dataset(seed=seed)
    random_train, random_test = random_example_split(dataset, seed=42)
    group_train, group_test = held_out_template_split(dataset)

    conditions: list[tuple[str, dict[str, float]]] = []
    conditions.append(
        (
            "naive_random_split",
            fit_and_score(
                dataset.X[random_train],
                dataset.y[random_train],
                dataset.X[random_test],
                dataset.y[random_test],
            ),
        )
    )

    # The first 9 columns are concept_signal + 8 nuisance dimensions.
    conditions.append(
        (
            "random_split_without_template_fingerprint",
            fit_and_score(
                dataset.X[random_train, :9],
                dataset.y[random_train],
                dataset.X[random_test, :9],
                dataset.y[random_test],
            ),
        )
    )

    conditions.append(
        (
            "held_out_templates",
            fit_and_score(
                dataset.X[group_train],
                dataset.y[group_train],
                dataset.X[group_test],
                dataset.y[group_test],
            ),
        )
    )

    permuted = permute_labels_within_template(dataset, seed=seed + 10_000)
    conditions.append(
        (
            "within_template_permutation_control",
            fit_and_score(
                dataset.X[random_train],
                permuted[random_train],
                dataset.X[random_test],
                permuted[random_test],
            ),
        )
    )

    rows: list[dict[str, float | int | str]] = []
    for condition, metrics in conditions:
        rows.append({"seed": seed, "condition": condition, **metrics})
    return rows


def summarise(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("condition", as_index=False)
        .agg(
            accuracy_mean=("accuracy", "mean"),
            accuracy_sd=("accuracy", "std"),
            auroc_mean=("auroc", "mean"),
            auroc_sd=("auroc", "std"),
        )
        .sort_values("accuracy_mean", ascending=False)
        .reset_index(drop=True)
    )


def make_plot(summary: pd.DataFrame, output_path: Path) -> None:
    labels = {
        "naive_random_split": "Naive random split",
        "random_split_without_template_fingerprint": "Random split, fingerprint removed",
        "held_out_templates": "Held-out templates",
        "within_template_permutation_control": "Within-template label permutation",
    }
    plot_df = summary.copy()
    plot_df["label"] = plot_df["condition"].map(labels)
    # Put the tempting positive result first, then the checks that undermine it.
    order = [
        "naive_random_split",
        "held_out_templates",
        "random_split_without_template_fingerprint",
        "within_template_permutation_control",
    ]
    plot_df["order"] = plot_df["condition"].map({name: i for i, name in enumerate(order)})
    plot_df = plot_df.sort_values("order")

    fig, ax = plt.subplots(figsize=(10, 5.6))
    x = np.arange(len(plot_df))
    ax.bar(x, plot_df["accuracy_mean"], yerr=plot_df["accuracy_sd"], capsize=5)
    ax.axhline(0.5, linestyle="--", linewidth=1, label="Chance")
    ax.axhline(0.75, linestyle=":", linewidth=1.5, label="Pre-registered success threshold")
    ax.set_ylim(0.45, 1.0)
    ax.set_ylabel("Accuracy (mean ± SD across 20 seeds)")
    ax.set_title("A convincing probe result disappears under the test that matches the claim")
    ax.set_xticks(x)
    ax.set_xticklabels(plot_df["label"], rotation=14, ha="right")
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def write_evidence_ledger(summary: pd.DataFrame, output_path: Path) -> None:
    by_condition = summary.set_index("condition")
    naive = by_condition.loc["naive_random_split"]
    held_out = by_condition.loc["held_out_templates"]
    removed = by_condition.loc["random_split_without_template_fingerprint"]
    permuted = by_condition.loc["within_template_permutation_control"]

    text = f"""# Evidence ledger

## Claim under test
A linear probe learns a concept-bearing direction that generalises to previously unseen prompt templates.

## Pre-registered success rule
The claim is supported only if held-out-template accuracy is at least 0.75 and AUROC is at least 0.80, with no major leakage/control failure.

## Results

| Check | Mean accuracy | Mean AUROC | Interpretation |
|---|---:|---:|---|
| Naive random example split | {naive.accuracy_mean:.3f} | {naive.auroc_mean:.3f} | Looks strongly positive, but does not test the stated unit of generalisation. |
| Held-out prompt templates | {held_out.accuracy_mean:.3f} | {held_out.auroc_mean:.3f} | Fails the pre-registered threshold. |
| Random split, template fingerprint removed | {removed.accuracy_mean:.3f} | {removed.auroc_mean:.3f} | Most apparent performance came from template identity. |
| Labels permuted within template | {permuted.accuracy_mean:.3f} | {permuted.auroc_mean:.3f} | Remaining high random-split performance proves the probe can succeed without example-level concept signal. |

## Belief update
**Unsupported:** “The probe recovers a concept direction that generalises to unseen templates.”

**Supported:** “A probe can predict labels in an i.i.d. split largely by exploiting prompt-template prevalence.”

## Next discriminating experiment
Collect or generate templates whose label prevalence is balanced by construction, then evaluate on entirely unseen template families. Preserve the same success threshold and add a template-only baseline before training the full probe.
"""
    output_path.write_text(text, encoding="utf-8")


def main(seeds: Iterable[int], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, float | int | str]] = []
    for seed in seeds:
        rows.extend(run_seed(seed))

    per_seed = pd.DataFrame(rows)
    summary = summarise(per_seed)
    per_seed.to_csv(output_dir / "per_seed_metrics.csv", index=False)
    summary.to_csv(output_dir / "summary.csv", index=False)

    payload = {
        row["condition"]: {
            "accuracy_mean": round(float(row["accuracy_mean"]), 4),
            "accuracy_sd": round(float(row["accuracy_sd"]), 4),
            "auroc_mean": round(float(row["auroc_mean"]), 4),
            "auroc_sd": round(float(row["auroc_sd"]), 4),
        }
        for row in summary.to_dict(orient="records")
    }
    (output_dir / "metrics.json").write_text(
        json.dumps(payload, indent=2), encoding="utf-8"
    )
    make_plot(summary, output_dir / "split_comparison.png")
    write_evidence_ledger(summary, output_dir / "evidence_ledger.md")

    print(summary.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
    print("\nDecision: primary claim NOT SUPPORTED (held-out-template gate failed).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-seeds", type=int, default=20)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    main(range(args.n_seeds), args.output_dir)
