# Case305

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case304/) · [Next](../Case306/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 190.95 | 12,368 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 54.48 | 7,453 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 164.37 | 13,105 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 207.15 | 12,488 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 189.92 | 23,622 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.00 | 48,540 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 132.68 | 11,135 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 173.79 | 13,338 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.61 | 14,153 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.60 | 8,624 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 133.21 | 9,911 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.45 | 6,571 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 107.58 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 126.74 | 10,726 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 199.54 | 20,360 | — |
