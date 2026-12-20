# Case238

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case237/) · [Next](../Case239/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 232.38 | 14,395 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 130.24 | 7,054 | 3.800 |
| Codestral-2508 · Full | Stage error | — | — | 51.94 | 0 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 194.07 | 14,472 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 128.51 | 11,269 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 155.47 | 17,178 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 178.90 | 13,313 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 178.95 | 15,594 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 163.21 | 15,731 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.63 | 8,101 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 116.16 | 12,072 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.13 | 6,503 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 131.03 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 134.44 | 12,855 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 251.47 | 22,451 | — |
