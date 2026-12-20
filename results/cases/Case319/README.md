# Case319

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case318/) · [Next](../Case320/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 136.01 | 12,074 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 64.98 | 7,422 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 108.61 | 13,215 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 208.01 | 12,371 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 237.69 | 23,697 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 155.62 | 16,089 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 125.72 | 11,179 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 127.54 | 13,385 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 129.06 | 14,008 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 103.21 | 8,429 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 119.34 | 9,846 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.02 | 6,634 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 103.90 | 9,989 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 112.28 | 10,741 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 166.74 | 20,580 | — |
