# Case403

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case402/) · [Next](../Case404/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Computation_Th component shall bound the Data_Out output at every evaluation step. The Data_Out value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 122.05 | 7,198 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 43.78 | 5,221 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 104.01 | 7,479 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 175.43 | 7,453 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 162.30 | 12,895 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.32 | 45,233 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 100.80 | 5,927 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 109.32 | 8,574 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 120.36 | 9,572 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.99 | 6,324 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 96.40 | 6,285 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.00 | 5,530 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 87.63 | 4,915 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 90.41 | 5,663 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 131.94 | 14,294 | — |
