# Case005

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case004/) · [Next](../Case006/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_singleton component shall declare a height variable and invoke the kinematicLinearization function from the gcas_nodes library to compute its value. The component shall set the recovery time to 8.7 and the failure time to 16.0. Additionally, the component shall guarantee that once the simulation time exceeds the recovery time of 8.7, the height value must always remain greater than the minimum allowed height of 200.0, and the current height must be strictly greater than the height value from the previous time step to indicate a continuous pull-up trend.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 123.23 | 8,513 | 3.450 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 41.38 | 3,596 | 3.200 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 130.26 | 8,414 | 3.275 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 53.65 | 3,743 | 2.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 42.64 | 7,177 | 2.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 138.53 | 45,114 | 3.475 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 170.58 | 13,858 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 113.39 | 9,829 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 115.50 | 11,071 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 1 | 163.75 | 14,861 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 124.15 | 6,354 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 11 → 0 | 2 | 233.79 | 21,335 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.50 | 5,623 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 99.70 | 7,029 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 148.52 | 12,383 | — |
