# Case391

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case390/) · [Next](../Case392/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Computation_Th component shall bound the Data_Out output at every evaluation step. The Data_Out value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 125.13 | 6,905 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 40.57 | 5,227 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 102.09 | 7,234 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 56.37 | 3,338 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 346.40 | 30,447 | 4.950 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 143.78 | 43,774 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.00 | 6,023 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 118.25 | 8,521 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 103.52 | 9,618 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.54 | 6,297 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 100.62 | 6,135 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 86.25 | 5,525 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 84.37 | 4,815 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 88.04 | 5,619 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 132.72 | 15,131 | — |
