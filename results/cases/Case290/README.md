# Case290

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case289/) · [Next](../Case291/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 151.78 | 12,331 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 58.31 | 7,420 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 150.83 | 13,090 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 199.93 | 12,434 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 233.40 | 23,544 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 193.35 | 48,845 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 137.88 | 11,128 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 152.23 | 13,318 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 142.12 | 14,053 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.24 | 8,622 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 140.40 | 9,759 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.28 | 6,603 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 109.92 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 114.26 | 10,492 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 156.34 | 21,240 | — |
