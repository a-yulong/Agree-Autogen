# Case114

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case113/) · [Next](../Case115/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_HM component shall define the implementation-level signal routing for acc_HM.impl. In the implementation layer, acc_HM.impl shall route data flow from acc1_data_monitor to spg.in_para1 through C1 and data flow from acc2_data_monitor to spg.in_para2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 1 → 0 | 1 | 197.83 | 23,226 | 3.825 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 83.63 | 12,712 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 6 | 5 | 388.24 | 73,892 | 4.575 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 120.37 | 7,764 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 318.58 | 24,567 | 4.375 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 225.89 | 30,889 | 4.200 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 145.56 | 12,326 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 2 → 4 | 5 | 485.72 | 63,613 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 2 | 268.71 | 42,276 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.11 | 8,580 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 126.49 | 11,680 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 123.37 | 7,366 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.33 | 11,620 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 171.58 | 22,121 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 14 → 0 | 1 | 614.31 | 48,241 | — |
