# Case331

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case330/) · [Next](../Case332/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 137.73 | 12,450 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 92.57 | 7,422 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 125.61 | 13,199 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 180.01 | 12,520 | 4.900 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 225.79 | 23,573 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 187.73 | 48,833 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 150.75 | 11,147 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 153.94 | 13,294 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 149.03 | 14,121 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.09 | 8,357 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 162.07 | 9,990 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.85 | 6,781 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 139.71 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 113.55 | 10,564 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 261.97 | 20,666 | — |
