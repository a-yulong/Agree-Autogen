# Case122

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case121/) · [Next](../Case123/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ACCELERO_SUB_wrapper component shall define the implementation-level signal routing for ACCELERO_SUB_wrapper.i. In the implementation layer, ACCELERO_SUB_wrapper.i shall route data flow from Spg.acc_out_data_x to Acc_Out_Data_X through P1 and data flow from Spg.acc_out_data_Y to Acc_Out_Data_Y through P2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 3 → 8 | 5 | 435.18 | 49,515 | 4.375 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 66.84 | 7,209 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 7 | 5 | 330.63 | 49,411 | 3.925 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 69.46 | 6,825 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 8 | 5 | 342.79 | 54,723 | 4.050 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 3 → 5 | 5 | 708.53 | 117,846 | 3.450 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 3 → 8 | 5 | 328.41 | 47,699 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 3 → 6 | 5 | 341.57 | 48,317 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 5 → 5 | 5 | 365.98 | 59,874 | — |
| [Without model analysis](no_model.txt) | Failed validation | 3 → 17 | 5 | 388.42 | 70,001 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 9 → 5 | 5 | 320.26 | 52,387 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 3 → 6 | 5 | 338.05 | 51,623 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 3 → 5 | 5 | 315.01 | 40,722 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 3 → 8 | 5 | 275.17 | 29,417 | — |
| [Full AADL context](full_context.txt) | Failed validation | 22 → 11 | 5 | 570.65 | 105,063 | — |
