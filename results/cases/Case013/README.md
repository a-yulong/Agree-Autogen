# Case013

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case012/) · [Next](../Case014/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_Monitor component must enforce the terrain clearance buffer logic (TCB) through guarantee statements. Specifically, when either vertDistance is less than or equal to 30.0 or horzDistance is less than or equal to 30.0, the component must transition into a collision avoidance state. It is assumed that the aircraft's roll rate remains within the range of 10.0 to 15.0. Additionally, the output ports outImpact and outRecovery must be initialized to 0.0 and must remain constant while the component is active.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 1 → 1 | 5 | 411.76 | 41,180 | 2.975 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 66.46 | 4,020 | 3.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 241.19 | 33,098 | 3.700 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 161.98 | 8,876 | 3.500 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 173.97 | 16,598 | 2.675 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 232.54 | 13,620 | 3.125 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 1 → 1 | 5 | 357.01 | 36,569 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 1 → 1 | 5 | 411.41 | 46,701 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 1 → 1 | 5 | 378.97 | 49,552 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 5 → 0 | 1 | 170.95 | 18,458 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 2 → 2 | 5 | 377.43 | 38,861 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 7 → 2 | 5 | 341.12 | 41,502 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 2 → 2 | 5 | 271.97 | 29,974 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 1 → 1 | 5 | 278.58 | 26,511 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 19 → 0 | 1 | 271.00 | 28,943 | — |
