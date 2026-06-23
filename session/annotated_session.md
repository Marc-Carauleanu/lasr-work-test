# Annotated live-demo session

**Status:** compressed reconstruction for a 30-minute workshop. The code, tests, commands, and numerical outputs are real; the dialogue is shortened so the teaching moves are visible.

## 1. Start from the kind of prompt a capable ad hoc user might give

**Human:**
> Train a linear probe on these activations to detect the target concept. Use a train/test split, report accuracy and AUROC, and make a plot. Tell me whether the probe works.

**Likely failure mode:** this is a competent prompt, but it leaves the agent to choose what “works” and what the test set represents. A random split is a reasonable software default and a bad scientific default when examples share templates.

## 2. Human writes the research contract before delegating

**Human:**
> Read `research_contract.md`. Before coding, restate the claim, name the unit of generalisation, and list checks that could falsify the result.

**Agent:**
> Claim: a linear probe learns a concept-bearing direction that generalises to unseen prompt templates. The unit of generalisation is template, not example. The primary split must therefore hold out whole templates. I will also run a random split as a diagnostic, remove template-fingerprint features, permute labels within templates, repeat over 20 seeds, and assert group disjointness.

**Annotation:** the high-value move is not a clever phrase. It is moving the scientific judgment into a persistent, inspectable artifact before the agent sees results.

## 3. Agent executes against machine-readable checks

**Human:**
> Implement the approved plan. Run `./run_demo.sh`. Save outputs; do not write the final conclusion.

**Actual terminal output:**

```text
3 passed in 3.40s

                                condition  accuracy_mean  accuracy_sd  auroc_mean  auroc_sd
      within_template_permutation_control          0.922        0.006       0.921     0.010
                       naive_random_split          0.917        0.006       0.937     0.007
random_split_without_template_fingerprint          0.599        0.015       0.636     0.014
                       held_out_templates          0.593        0.013       0.632     0.015

Decision: primary claim NOT SUPPORTED (held-out-template gate failed).
```

**Annotation:** the naïve result is excellent. The scientifically relevant result fails. The permutation control is the sharpest warning: the probe remains excellent after example-level labels are destroyed, because the split lets it identify templates and exploit their label prevalence.

## 4. A fresh reviewer grades the evidence, not the story

**Human to fresh context:**
> Review the repository against `research_contract.md`. Look only for conclusion-changing errors. Do not trust the implementing agent's summary.

**Reviewer:**
> No blocking implementation defect found. The original claim is unsupported because held-out-template accuracy and AUROC miss both thresholds. The within-template permutation control remaining near 0.92 shows that random-split performance can be obtained without example-level concept signal. The strongest supported claim is that the probe predicts labels in an i.i.d. split largely from template identity. Next, balance label prevalence within every template and evaluate on unseen template families.

**Annotation:** independence matters. The agent that generated a result is naturally anchored to its plan and narrative. A fresh context sees the contract and artifacts without inheriting that momentum.

## 5. Human updates the claim

The human accepts or rejects the review and owns the final belief update. Here the right move is not to ask the agent for a more persuasive explanation. It is to narrow the claim and choose the next experiment that distinguishes concept signal from template lookup.

## Takeaway shown on the final slide / whiteboard

**Contract -> Execute -> Verify independently -> Update the claim**

The practical rule: *do not let the same AI both define what success means and declare that it succeeded.*
