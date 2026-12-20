# Case301

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case300/) · [Next](../Case302/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 187.73 | 12,284 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 87.65 | 7,422 | 3.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.96 | 13,162 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 204.38 | 12,547 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 383.52 | 61,242 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 184.75 | 48,499 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 144.94 | 11,241 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 220.61 | 13,418 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 365.01 | 14,081 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.07 | 8,636 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 143.58 | 9,908 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.77 | 6,523 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 148.50 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 132.67 | 10,546 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 155.04 | 20,469 | — |
