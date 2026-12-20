# Case090

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case089/) · [Next](../Case091/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ACCELERO component shall define the implementation-level signal routing for ACCELERO.IMPL. In the implementation layer, ACCELERO.IMPL shall route data flow from accelero_sub.acc_out_data_x to acc_out_data_x through ACC_PC1 and data flow from accelero_sub.acc_out_data_y to acc_out_data_y through ACC_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 4 → 6 | 5 | 337.32 | 56,482 | 4.250 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.84 | 7,179 | 4.675 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 5 | 0 | 109.53 | 9,220 | 3.975 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 8 → 11 | 5 | 358.56 | 47,592 | 4.150 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 89.89 | 5,361 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 7 | 5 | 819.72 | 95,932 | 3.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 5 → 11 | 5 | 580.26 | 87,362 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 4 → 14 | 5 | 420.66 | 80,726 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 23 | 5 | 540.83 | 96,376 | — |
| [Without model analysis](no_model.txt) | Failed validation | 3 → 14 | 5 | 455.39 | 79,536 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 8 → 5 | 5 | 444.30 | 68,598 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 6 → 5 | 5 | 341.84 | 62,566 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 18 → 14 | 5 | 364.03 | 65,698 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 3 → 14 | 5 | 293.86 | 33,417 | — |
| [Full AADL context](full_context.txt) | Failed validation | 6 → 11 | 5 | 405.23 | 105,992 | — |
