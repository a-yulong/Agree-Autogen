# Case099

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case098/) · [Next](../Case100/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_HM component shall define the implementation-level signal routing for acc_HM.impl. In the implementation layer, acc_HM.impl shall route data flow from acc1_data_monitor to spg.in_para1 through C1 and data flow from acc2_data_monitor to spg.in_para2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 124.35 | 12,877 | 4.075 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 69.73 | 12,167 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 224.77 | 43,106 | 4.350 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 80.21 | 7,800 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 257.23 | 4,804 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 167.70 | 49,304 | 4.150 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 126.28 | 12,439 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 126.09 | 14,948 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 5 | 366.87 | 91,725 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 102.09 | 8,716 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 195.72 | 21,546 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 123.80 | 7,136 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 1 | 164.66 | 24,151 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 174.53 | 22,026 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 243.43 | 28,728 | — |
