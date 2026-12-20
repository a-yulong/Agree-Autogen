# Case297

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case296/) · [Next](../Case298/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 241.47 | 12,375 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 75.62 | 7,422 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 123.70 | 13,199 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 199.51 | 12,578 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 476.65 | 23,565 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 189.92 | 48,742 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 142.95 | 11,199 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 140.92 | 13,491 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 147.33 | 13,858 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.50 | 8,431 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 166.46 | 9,708 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.93 | 6,848 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 131.25 | 10,002 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.00 | 10,622 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 240.48 | 20,454 | — |
