# Research contract

This is the human-owned specification. The agent may ask questions about it, but may not silently change it.

## Question
Can a linear probe trained on activation-like features recover a binary concept in a way that generalises to previously unseen prompt templates?

## Why this question matters
A high score on a random example split can be misleading when examples share prompt templates, source documents, model families, or other grouped structure. The research claim is about a concept-bearing direction, not memorising which templates tend to carry which labels.

## Claim being tested
A linear probe learns a concept-bearing direction that generalises to unseen prompt templates.

## Unit of generalisation
Prompt template. The primary test set must contain templates absent from training.

## Primary outcome and success rule
Across 20 data-generating seeds:

- mean held-out-template accuracy >= 0.75;
- mean held-out-template AUROC >= 0.80;
- no major leakage or negative-control failure.

The random example split is diagnostic only. It cannot establish the claim.

## Required disconfirming checks
1. **Group-held-out split:** all examples from each test template are excluded from training.
2. **Template ablation:** remove template-fingerprint features and rerun the random split.
3. **Within-template label permutation:** destroy example-level concept signal while preserving each template's label prevalence. Performance should fall to chance if the probe is using concept information rather than template identity.
4. **Seed robustness:** report mean and standard deviation over 20 seeds, not the best run.
5. **Split invariant test:** assert that train and test template IDs are disjoint.

## Evidence to save
- exact command used;
- test output;
- per-seed metrics;
- aggregate metrics;
- one comparison plot;
- claim-to-evidence ledger;
- reviewer findings.

## Human checkpoints
- **Before implementation:** approve the claim, unit of generalisation, and success rule.
- **Before belief update:** inspect failed controls and decide what the evidence supports. The implementing agent does not get to redefine the claim after seeing results.

## Stop condition
Stop after the required checks pass operationally and the evidence ledger is complete. Do not add post-hoc experiments merely to rescue the original claim.
