# Case285

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case284/) · [Next](../Case286/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 170.54 | 12,340 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 132.27 | 7,422 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 142.12 | 13,228 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 203.43 | 12,537 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 266.58 | 23,666 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 200.27 | 14,573 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 137.82 | 11,156 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 142.74 | 13,216 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 124.22 | 13,927 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 107.72 | 8,629 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 146.23 | 9,779 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 101.51 | 6,699 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 183.51 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 111.42 | 10,566 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 206.59 | 20,684 | — |
