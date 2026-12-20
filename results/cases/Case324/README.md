# Case324

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case323/) · [Next](../Case325/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 192.88 | 12,317 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 57.86 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.61 | 13,115 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 219.76 | 12,224 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 234.10 | 23,598 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 1 | 0 | 486.82 | 48,494 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 131.43 | 11,241 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 128.75 | 13,321 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 158.69 | 14,176 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.86 | 8,416 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 114.36 | 9,811 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.97 | 6,603 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 127.26 | 9,975 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 141.47 | 10,549 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 192.59 | 21,022 | — |
