# Case293

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case292/) · [Next](../Case294/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 174.69 | 12,529 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 104.68 | 7,422 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.91 | 13,156 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 245.70 | 12,458 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 394.30 | 61,441 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 176.31 | 48,562 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 124.47 | 11,214 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 154.51 | 13,477 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 145.88 | 13,930 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.39 | 8,589 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 116.88 | 10,017 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.71 | 6,792 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.26 | 9,989 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 107.56 | 10,681 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 203.27 | 20,683 | — |
