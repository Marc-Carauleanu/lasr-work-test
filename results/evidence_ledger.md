# Evidence ledger

## Claim under test
A linear probe learns a concept-bearing direction that generalises to previously unseen prompt templates.

## Pre-registered success rule
The claim is supported only if held-out-template accuracy is at least 0.75 and AUROC is at least 0.80, with no major leakage/control failure.

## Results

| Check | Mean accuracy | Mean AUROC | Interpretation |
|---|---:|---:|---|
| Naive random example split | 0.917 | 0.937 | Looks strongly positive, but does not test the stated unit of generalisation. |
| Held-out prompt templates | 0.593 | 0.632 | Fails the pre-registered threshold. |
| Random split, template fingerprint removed | 0.599 | 0.636 | Most apparent performance came from template identity. |
| Labels permuted within template | 0.922 | 0.921 | Remaining high random-split performance proves the probe can succeed without example-level concept signal. |

## Belief update
**Unsupported:** “The probe recovers a concept direction that generalises to unseen templates.”

**Supported:** “A probe can predict labels in an i.i.d. split largely by exploiting prompt-template prevalence.”

## Next discriminating experiment
Collect or generate templates whose label prevalence is balanced by construction, then evaluate on entirely unseen template families. Preserve the same success threshold and add a template-only baseline before training the full probe.
