# Case128

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case127/) · [Next](../Case129/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ATTITUDE component shall define the implementation-level signal routing for ATTITUDE.IMPL. In the implementation layer, ATTITUDE.IMPL shall route data flow from acc_in_data_x to accelero_thread.acc_in_data_x through ACC_INPUT_PC1 and data flow from acc_in_data_y to accelero_thread.acc_in_data_y through ACC_INPUT_PC2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 12 → 5 | 5 | 543.38 | 71,217 | 4.200 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 63.03 | 7,206 | 4.575 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 4 → 15 | 5 | 386.36 | 76,297 | 3.925 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 8 → 13 | 5 | 672.97 | 65,234 | 3.875 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 11 | 5 | 499.38 | 68,325 | 3.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 4 → 0 | 3 | 563.90 | 92,268 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 10 → 11 | 5 | 332.54 | 69,537 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 12 → 5 | 5 | 404.60 | 68,538 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 12 → 9 | 5 | 403.40 | 78,004 | — |
| [Without model analysis](no_model.txt) | Failed validation | 6 → 11 | 5 | 354.24 | 65,273 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 12 → 9 | 5 | 364.16 | 58,640 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 12 → 5 | 5 | 508.36 | 61,259 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 6 → 13 | 5 | 364.84 | 64,629 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 12 → 19 | 5 | 318.79 | 39,427 | — |
| [Full AADL context](full_context.txt) | Failed validation | 22 → 13 | 5 | 440.64 | 107,028 | — |
