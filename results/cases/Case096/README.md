# Case096

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case095/) · [Next](../Case097/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The ADIRUp_process component shall define the implementation-level signal routing for ADIRUp_process.impl. In the implementation layer, ADIRUp_process.impl shall route data flow from acc1_input to HM_th.accData_in1 through C1 and data flow from acc2_input to HM_th.accData_in2 through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 2 → 2 | 5 | 365.39 | 90,963 | 4.750 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 143.50 | 18,653 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 331.16 | 56,543 | 4.625 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 10 → 10 | 5 | 448.71 | 65,902 | 4.150 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 277.73 | 8,782 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 2 → 2 | 5 | 1393.51 | 214,096 | 4.450 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 2 → 2 | 5 | 360.47 | 71,754 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 2 → 2 | 5 | 723.85 | 103,550 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 2 → 2 | 5 | 453.28 | 98,624 | — |
| [Without model analysis](no_model.txt) | Failed validation | 2 → 2 | 5 | 374.13 | 79,807 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 2 → 2 | 5 | 354.53 | 73,510 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 20 → 2 | 5 | 541.38 | 88,671 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 2 → 2 | 5 | 451.92 | 76,788 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 2 → 2 | 5 | 357.25 | 35,171 | — |
| [Full AADL context](full_context.txt) | Failed validation | 10 → 2 | 5 | 729.47 | 188,152 | — |
