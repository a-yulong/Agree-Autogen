# Case127

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case126/) · [Next](../Case128/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ATTITUDE_CALCULATION component shall define the implementation-level signal routing for ATTITUDE_CALCULATION.IMPL. In the implementation layer, ATTITUDE_CALCULATION.IMPL shall route data flow from acc_in_data_x to attitude_sub.acc_in_data_x through ACC_PC1 and data flow from acc_in_data_y to attitude_sub.acc_in_data_y through ACC_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 6 → 32 | 5 | 503.64 | 81,854 | 3.725 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.58 | 7,210 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 11 | 5 | 384.17 | 61,430 | 4.050 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 14 → 14 | 5 | 605.75 | 77,747 | 3.700 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 53.81 | 6,360 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 7 | 5 | 981.83 | 144,255 | 4.375 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 18 → 23 | 5 | 419.90 | 89,905 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 11 | 5 | 285.86 | 21,318 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 50 | 5 | 433.48 | 93,668 | — |
| [Without model analysis](no_model.txt) | Failed validation | 6 → 32 | 5 | 367.88 | 76,800 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 12 → 9 | 5 | 373.68 | 56,059 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 14 → 68 | 5 | 441.17 | 112,433 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 6 → 11 | 5 | 302.61 | 43,129 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 12 → 23 | 5 | 341.72 | 49,365 | — |
| [Full AADL context](full_context.txt) | Failed validation | 12 → 11 | 5 | 414.41 | 96,487 | — |
