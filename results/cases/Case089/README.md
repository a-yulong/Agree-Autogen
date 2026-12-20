# Case089

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case088/) · [Next](../Case090/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ATTITUDE_CALCULATION component shall define the implementation-level signal routing for ATTITUDE_CALCULATION.IMPL. In the implementation layer, ATTITUDE_CALCULATION.IMPL shall route data flow from acc_in_data_x to attitude_sub.acc_in_data_x through ACC_PC1 and data flow from acc_in_data_y to attitude_sub.acc_in_data_y through ACC_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 4 → 6 | 5 | 341.80 | 51,103 | 4.100 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.14 | 7,181 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 2 → 7 | 5 | 310.85 | 53,002 | 4.300 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 81.07 | 5,436 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 47.05 | 6,446 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 5 | 0 | 240.40 | 33,800 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 27 → 14 | 5 | 424.09 | 87,238 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 32 | 5 | 384.31 | 72,087 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 14 | 5 | 462.53 | 77,727 | — |
| [Without model analysis](no_model.txt) | Failed validation | 18 → 23 | 5 | 441.87 | 76,499 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 12 → 17 | 5 | 379.51 | 59,029 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 12 → 5 | 5 | 343.64 | 55,359 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 6 → 7 | 5 | 358.14 | 51,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 6 → 32 | 5 | 310.03 | 44,650 | — |
| [Full AADL context](full_context.txt) | Failed validation | 12 → 13 | 5 | 389.55 | 91,852 | — |
