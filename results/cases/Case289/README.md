# Case289

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case288/) · [Next](../Case290/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 144.91 | 12,332 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 68.88 | 7,422 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 131.55 | 13,194 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 207.85 | 12,495 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 454.63 | 23,554 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 217.08 | 39,537 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 176.82 | 11,236 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 162.43 | 13,397 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 142.16 | 13,939 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.20 | 8,760 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 119.98 | 9,969 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.92 | 6,693 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 112.98 | 9,989 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 115.80 | 10,667 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 155.17 | 20,749 | — |
