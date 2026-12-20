# Case288

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case287/) · [Next](../Case289/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 139.64 | 12,135 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 21 → 21 | 0 | 55.33 | 7,454 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 159.19 | 13,069 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 159.70 | 12,518 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 650.05 | 51,754 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 243.91 | 41,028 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 147.60 | 11,204 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 128.92 | 13,283 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 123.93 | 14,055 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 105.68 | 8,567 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 122.38 | 9,791 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.37 | 6,534 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 111.30 | 9,960 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 109.95 | 10,575 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 243.29 | 20,452 | — |
