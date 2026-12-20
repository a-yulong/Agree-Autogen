# Case087

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case086/) · [Next](../Case088/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ATTITUDE_CALCULATION component shall define the implementation-level signal routing for ATTITUDE_CALCULATION.IMPL. In the implementation layer, ATTITUDE_CALCULATION.IMPL shall route data flow from acc_in_data_x to attitude_sub.acc_in_data_x through ACC_PC1 and data flow from acc_in_data_y to attitude_sub.acc_in_data_y through ACC_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 6 → 32 | 5 | 402.17 | 81,091 | 3.775 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 61.92 | 7,181 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 11 | 5 | 312.62 | 61,882 | 4.200 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 63.38 | 5,445 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 70.05 | 6,456 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 5 | 5 | 835.22 | 125,341 | 4.325 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 6 → 11 | 5 | 399.45 | 50,498 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 32 | 5 | 509.78 | 70,094 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 32 | 5 | 455.04 | 87,762 | — |
| [Without model analysis](no_model.txt) | Failed validation | 6 → 11 | 5 | 434.91 | 59,206 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 6 → 14 | 5 | 391.49 | 78,000 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 14 → 65 | 5 | 575.55 | 107,427 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 6 → 32 | 5 | 403.44 | 61,224 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 6 → 14 | 5 | 314.85 | 40,968 | — |
| [Full AADL context](full_context.txt) | Failed validation | 54 → 6 | 5 | 575.40 | 122,225 | — |
