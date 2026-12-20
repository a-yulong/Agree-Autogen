# Case304

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case303/) · [Next](../Case305/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 134.29 | 12,263 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 57.55 | 7,420 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 221.87 | 21,940 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 172.38 | 12,436 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 320.31 | 23,662 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 188.18 | 49,075 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 132.67 | 11,199 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 143.00 | 13,523 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 143.32 | 13,705 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.95 | 8,528 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 133.97 | 9,819 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.34 | 6,546 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.37 | 9,968 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 114.65 | 10,627 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 343.14 | 20,539 | — |
