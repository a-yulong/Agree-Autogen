# Case303

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case302/) · [Next](../Case304/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 229.21 | 12,424 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 97.18 | 7,422 | 2.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 172.64 | 13,110 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 186.10 | 12,594 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 380.89 | 23,578 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 170.25 | 48,476 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 143.58 | 11,210 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.81 | 13,423 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 134.12 | 14,043 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.85 | 8,578 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 173.13 | 9,851 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.45 | 6,586 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 193.55 | 10,013 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 121.13 | 10,602 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 159.33 | 20,763 | — |
