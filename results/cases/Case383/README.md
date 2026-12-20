# Case383

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case382/) · [Next](../Case384/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Computation_Th component shall bound the Data_Out output at every evaluation step. The Data_Out value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 1 → 1 | 5 | 379.01 | 31,148 | 4.850 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 44.41 | 5,181 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 139.11 | 12,078 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 168.73 | 7,426 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 147.99 | 14,787 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 121.14 | 43,025 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 115.73 | 6,225 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 111.20 | 8,672 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 128.19 | 9,384 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.10 | 6,439 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.87 | 6,286 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.31 | 5,459 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 89.64 | 4,815 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 90.49 | 5,651 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 164.51 | 13,828 | — |
