# Case315

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case314/) · [Next](../Case316/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 192.21 | 12,455 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.27 | 7,422 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 110.50 | 13,232 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 208.76 | 12,466 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 392.63 | 23,547 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.17 | 17,331 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 124.40 | 11,105 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.92 | 13,295 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 123.31 | 14,118 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.80 | 8,540 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 120.67 | 9,839 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.97 | 6,590 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 124.34 | 9,989 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.68 | 10,689 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 196.06 | 20,498 | — |
