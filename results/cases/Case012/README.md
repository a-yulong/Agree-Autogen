# Case012

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case011/) · [Next](../Case013/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_Monitor component must establish a terrain clearance buffer logic (TCB) through guarantee statements. Specifically, when the verticalDistance input is less than or equal to 30.0 or the horizontalDistance input is less than or equal to 30.0, the component must transition into a collision avoidance state. It is assumed that the aircraft's roll rate remains within the range of 10.0 to 15.0. Additionally, the output ports outImpact and outRecovery must be initialized to 0.0 and must remain constant while the component is active.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 121.49 | 8,540 | 2.775 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 7 → 7 | 0 | 63.03 | 3,964 | 3.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 199.52 | 24,593 | 2.675 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 166.83 | 8,826 | 3.125 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 214.39 | 25,227 | 2.850 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 216.29 | 17,670 | 3.475 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 1 → 1 | 5 | 367.62 | 36,281 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 130.30 | 9,858 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 142.96 | 11,090 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 4 → 0 | 1 | 194.11 | 15,905 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 1 → 1 | 5 | 385.77 | 36,740 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 10 → 2 | 5 | 387.85 | 42,186 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 1 → 1 | 5 | 270.71 | 28,971 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.35 | 6,733 | — |
| [Full AADL context](full_context.txt) | Failed validation | 14 → 1 | 5 | 415.19 | 64,402 | — |
