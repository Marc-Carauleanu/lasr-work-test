# Process log for the work test

This is an honest, compressed log of how the submission was produced. Replace bracketed timing with your actual timing before submitting.

## Tools
- ChatGPT (GPT-5.5 Thinking): option generation, critique, drafting, code scaffolding, and fresh-context-style review prompts.
- Python 3 with NumPy, pandas, scikit-learn, matplotlib, and pytest: construction and execution of the worked example.
- Official LASR Labs and Claude Code documentation: quick calibration against the programme and current tool guidance.
- Microsoft Word / Google Docs: final assembly and light editing.

## Log

### 1. Read and constrain the task — [__ minutes]
I read Part 3 before designing the example and decided the process log needed to distinguish AI-produced scaffolding from my own decisions. I extracted four constraints: one teachable habit, a 30-minute session, a real artifact, and a cohort that already uses AI fluently.

**My call:** optimise for research reliability and calibration, not basic tool fluency or a catalogue of tricks.

### 2. Generate and reject candidate interventions — [__ minutes]
I asked ChatGPT to propose high-uplift interventions for technically strong, daily AI users. Candidate ideas included codebase navigation, paper-reading pipelines, prompt libraries, multi-agent parallelism, persistent project context, and verification-first research workflows.

**Where AI helped:** breadth and fast comparison.

**My call:** reject interventions that mostly increase throughput. The cohort already gets throughput gains. Choose the claim-to-check loop because it targets silent invalidity, creates a repeatable team artifact, and transfers across coding, experiments, and literature work.

### 3. Choose a worked example and define the failure — [__ minutes]
I wanted an example where the first result is genuinely persuasive, not a toy syntax error. ChatGPT suggested several empirical failure modes; I selected group leakage in a probe experiment because it is legible in minutes and close to LASR-style interpretability/evaluation work.

**My call:** the scientific claim should be “generalises to unseen prompt templates,” so the unit of generalisation is load-bearing. The example would be weak if the contract merely caught a coding bug.

### 4. Build and run the repository — [__ minutes]
AI drafted the initial repository structure and Python implementation. I inspected the data-generating process, changed the signal strength and template-label imbalance, added a within-template permutation control, required 20 seeds, and wrote invariant tests for disjoint groups and preserved label counts.

**Where AI helped:** boilerplate, initial tests, documentation structure.

**My additions:** the pre-registered thresholds; the template-level estimand; the permutation control; the distinction between operational correctness and scientific validity; and the evidence-ledger conclusion.

I ran the full workflow. The naïve random split reached about 0.92 accuracy, while held-out templates reached about 0.59. The within-template permutation control also reached about 0.92, demonstrating that high i.i.d. performance did not require example-level concept signal.

### 5. Adversarial pass and drafting — [__ minutes]
I used a separate critique prompt that was only given the contract and artifacts, not the rationale for the design. I then tightened the workshop to one loop: Contract -> Execute -> Verify independently -> Update.

**My call:** keep the workshop narrowly behavioural. I removed optional material on hooks, subagents, context management, and prompt syntax because those would dilute the one habit I want fellows to use the next day.

## What I did not delegate
- deciding the cohort's actual bottleneck;
- choosing the scientific estimand and unit of generalisation;
- setting the success criteria;
- deciding which failed control changes the conclusion;
- deciding what to omit from a 30-minute session.

## Caveat
The transcript in `session/annotated_session.md` is a compressed reconstruction for teaching. The repository outputs and commands are real; the dialogue is not presented as a verbatim model log.
