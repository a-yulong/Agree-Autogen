# Case101

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case100/) · [Next](../Case102/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_HM component shall define the implementation-level signal routing for acc_HM.impl. In the implementation layer, acc_HM.impl shall route data flow from acc1_data_monitor to spg.in_para1 through C1 and data flow from acc2_data_monitor to spg.in_para2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 147.23 | 13,543 | 3.875 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 80.14 | 12,763 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 316.51 | 53,581 | 4.400 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 126.24 | 7,796 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 202.43 | 24,518 | 4.250 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 188.51 | 49,355 | 4.125 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 5 | 646.84 | 104,961 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 126.39 | 14,306 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 1 | 180.44 | 31,227 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 103.67 | 8,585 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 192.67 | 11,515 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 110.41 | 7,308 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 257.31 | 21,634 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 10 → 0 | 1 | 166.88 | 17,820 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 16 → 0 | 1 | 449.53 | 47,637 | — |
