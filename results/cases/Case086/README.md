# Case086

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case085/) · [Next](../Case087/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ATTITUDE_CALCULATION component shall define the implementation-level signal routing for ATTITUDE_CALCULATION.IMPL. In the implementation layer, ATTITUDE_CALCULATION.IMPL shall route data flow from acc_in_data_x to attitude_sub.acc_in_data_x through ACC_PC1 and data flow from acc_in_data_y to attitude_sub.acc_in_data_y through ACC_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 6 → 11 | 5 | 384.26 | 59,992 | 4.275 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 102.41 | 7,181 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 2 → 7 | 5 | 333.13 | 52,803 | 3.925 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 16 → 14 | 5 | 380.27 | 69,982 | 3.950 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 104.97 | 6,337 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 5 | 0 | 231.20 | 33,640 | 3.650 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 6 → 11 | 5 | 377.79 | 50,563 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 6 → 32 | 5 | 397.05 | 70,346 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 32 | 5 | 592.99 | 92,405 | — |
| [Without model analysis](no_model.txt) | Failed validation | 6 → 32 | 5 | 569.53 | 92,712 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 12 → 14 | 5 | 394.92 | 62,290 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 6 → 32 | 5 | 435.45 | 74,461 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 6 → 5 | 5 | 387.84 | 54,120 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 6 → 32 | 5 | 356.64 | 45,374 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 12 → 0 | 3 | 396.41 | 62,437 | — |
