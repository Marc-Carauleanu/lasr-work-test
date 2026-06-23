# Claim-to-Check: a verification-first AI research workflow

This repository is the worked example for a 30-minute LASR Labs workshop aimed at already-fluent AI users.

## The single habit
Before delegating a non-trivial research task, write a small **research contract** that fixes:

1. the claim;
2. the unit of generalisation;
3. the success rule;
4. the disconfirming checks;
5. the evidence that must be saved.

Let AI execute against that contract, then use a fresh context to review the artifacts before the human updates the claim.

**Loop:** Contract -> Execute -> Verify independently -> Update.

## What the example demonstrates
A linear probe appears to work extremely well on a random example split. That result is scientifically misleading because examples share prompt templates and template identity is correlated with the label.

The repository runs four conditions over 20 seeds:

- naïve random example split;
- held-out prompt templates;
- random split with the template fingerprint removed;
- labels permuted within each template.

The last control is deliberately sharp: it destroys example-level concept signal while preserving each template's label prevalence. If the random-split probe still performs well, the apparent success can be explained by template lookup.

## Run

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
./run_demo.sh
```

Expected aggregate result:

```text
naive_random_split                         accuracy ~0.92
held_out_templates                         accuracy ~0.59
random_split_without_template_fingerprint  accuracy ~0.60
within_template_permutation_control        accuracy ~0.92
```

The exact saved outputs are already in `results/`.

## Files to open first
- `research_contract.md` — the human-owned scientific specification.
- `worked_example.ipynb` — a readable walkthrough with real outputs.
- `results/split_comparison.png` — the visual reveal used in the workshop.
- `results/evidence_ledger.md` — the claim-to-evidence mapping.
- `prompts/` — execution, fresh review, and belief-update prompts.
- `session/annotated_session.md` — the compressed live-demo script.

## Why this is not just “write tests”
Software tests establish that the code behaves as specified. The research contract asks whether the specification tests the claim we care about. In this example, all code can be correct while the random-split conclusion is still wrong.
