# Fresh-context adversarial review prompt

You are reviewing this repository as a skeptical research engineer. Do not rely on the implementing agent's explanation.

Read `research_contract.md`, inspect the code and saved outputs, and run the test suite if possible. Look only for issues that could change the scientific conclusion or violate the stated contract.

Check, in this order:
1. Does the implemented estimand match the written claim?
2. Is the unit of generalisation respected by the split?
3. Can information leak across train and test through templates, groups, preprocessing, or seed reuse?
4. Do the negative controls actually remove the signal they claim to remove?
5. Are aggregate metrics hiding seed-level failures?
6. Is every sentence in the evidence ledger supported by a saved artifact?

Return:
- blocking findings;
- non-blocking findings;
- the strongest claim the evidence supports;
- one next experiment with the highest information value.

Do not edit the code and do not propose style refactors.
