# Case329

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case328/) · [Next](../Case330/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 163.51 | 12,241 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 56.09 | 7,422 | 3.700 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.00 | 13,154 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 172.92 | 12,535 | 4.900 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 250.51 | 23,537 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 184.03 | 49,330 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 143.98 | 11,227 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 165.43 | 13,366 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 132.64 | 13,899 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.87 | 8,576 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 136.09 | 9,768 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.63 | 6,600 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 132.95 | 9,989 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 116.92 | 10,548 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 262.83 | 20,521 | — |
