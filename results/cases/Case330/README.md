# Case330

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case329/) · [Next](../Case331/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 129.08 | 12,331 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 106.29 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 118.41 | 13,112 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 188.19 | 12,397 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 357.81 | 61,195 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 189.45 | 48,340 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 145.35 | 11,118 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 132.61 | 13,402 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 170.30 | 13,945 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 103.06 | 8,486 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 113.86 | 9,809 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 103.10 | 6,702 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 121.10 | 9,997 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 124.30 | 10,540 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 163.69 | 20,490 | — |
