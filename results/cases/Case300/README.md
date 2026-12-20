# Case300

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case299/) · [Next](../Case301/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 157.82 | 12,311 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 63.36 | 7,420 | 3.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 129.61 | 13,081 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 156.31 | 12,350 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 326.86 | 23,446 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 200.86 | 48,925 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 137.60 | 11,227 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 131.16 | 13,432 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 139.03 | 13,914 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.52 | 8,620 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 118.92 | 9,690 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.33 | 6,829 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 112.53 | 9,960 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 132.53 | 10,526 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 157.56 | 21,140 | — |
