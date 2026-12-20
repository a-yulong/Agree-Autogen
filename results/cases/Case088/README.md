# Case088

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case087/) · [Next](../Case089/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ATTITUDE_CALCULATION component shall define the implementation-level signal routing for ATTITUDE_CALCULATION.IMPL. In the implementation layer, ATTITUDE_CALCULATION.IMPL shall route data flow from acc_in_data_x to attitude_sub.acc_in_data_x through ACC_PC1 and data flow from acc_in_data_y to attitude_sub.acc_in_data_y through ACC_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 6 → 32 | 5 | 399.52 | 86,168 | 4.100 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.47 | 7,181 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 4 → 11 | 5 | 356.13 | 76,286 | 4.300 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 12 → 17 | 5 | 448.06 | 70,600 | 3.900 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 234.56 | 6,376 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 5 | 0 | 252.74 | 35,837 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 6 → 14 | 5 | 456.27 | 78,010 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 6 | 5 | 402.69 | 62,132 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 11 | 5 | 359.89 | 64,664 | — |
| [Without model analysis](no_model.txt) | Failed validation | 6 → 32 | 5 | 446.21 | 69,489 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 12 → 5 | 5 | 349.33 | 56,970 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 12 → 5 | 5 | 479.41 | 66,569 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 6 → 32 | 5 | 385.30 | 68,605 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 6 → 32 | 5 | 319.24 | 45,327 | — |
| [Full AADL context](full_context.txt) | Failed validation | 12 → 32 | 5 | 400.26 | 92,727 | — |
