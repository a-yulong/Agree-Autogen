# Case100

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case099/) · [Next](../Case101/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc_HM component shall define the implementation-level signal routing for acc_HM.impl. In the implementation layer, acc_HM.impl shall route data flow from acc1_data_monitor to spg.in_para1 through C1 and data flow from acc2_data_monitor to spg.in_para2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 173.03 | 14,009 | 4.075 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 51.18 | 8,519 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 169.26 | 22,804 | 4.150 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 142.38 | 7,786 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 263.62 | 24,622 | 4.400 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 217.73 | 43,179 | 4.200 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 127.74 | 12,644 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 1 | 162.45 | 25,109 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 10 → 0 | 1 | 169.21 | 26,961 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.23 | 8,565 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 137.07 | 11,417 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 107.73 | 7,395 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 26 → 0 | 2 | 240.68 | 45,180 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 8 → 0 | 1 | 157.39 | 16,331 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 1 | 271.25 | 45,536 | — |
