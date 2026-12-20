# Case322

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case321/) · [Next](../Case323/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 135.26 | 12,250 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.21 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 104.11 | 13,295 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 193.34 | 12,452 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 454.71 | 23,486 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 170.13 | 48,540 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 131.53 | 11,204 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 131.53 | 13,284 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 152.82 | 13,766 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.27 | 8,368 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 146.37 | 9,658 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 100.99 | 6,730 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 116.49 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 133.43 | 10,559 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 170.43 | 20,695 | — |
