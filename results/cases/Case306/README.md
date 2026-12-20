# Case306

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case305/) · [Next](../Case307/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 158.28 | 12,170 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 76.19 | 7,455 | 4.075 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 153.70 | 13,169 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 190.21 | 12,391 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 547.99 | 61,117 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 179.64 | 48,494 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 357.21 | 11,166 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 160.46 | 13,256 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 155.02 | 14,050 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.62 | 8,633 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 108.76 | 9,763 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 116.78 | 6,601 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.16 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 108.06 | 10,625 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 162.83 | 20,504 | — |
