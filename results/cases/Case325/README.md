# Case325

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case324/) · [Next](../Case326/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 136.66 | 12,421 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 107.12 | 7,422 | 2.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 113.96 | 13,356 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 198.32 | 12,489 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 218.57 | 23,548 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 1 | 0 | 479.46 | 49,178 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 134.71 | 11,250 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 130.39 | 13,573 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 81 | 0 | 139.24 | 13,787 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.82 | 8,541 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 114.89 | 10,073 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.69 | 6,731 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 101.20 | 9,989 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 121.03 | 10,673 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 272.25 | 20,599 | — |
