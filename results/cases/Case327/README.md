# Case327

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case326/) · [Next](../Case328/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 167.83 | 12,376 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 57.73 | 7,422 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 115.29 | 13,162 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 143.19 | 12,486 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 183.96 | 23,559 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 428.21 | 48,249 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 151.84 | 11,245 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 131.75 | 13,360 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.74 | 14,080 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 104.13 | 8,585 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 152.79 | 9,888 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.58 | 6,562 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 126.39 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 124.87 | 10,556 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 344.31 | 20,775 | — |
