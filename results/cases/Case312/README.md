# Case312

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case311/) · [Next](../Case313/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 192.28 | 12,741 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 53.03 | 7,420 | 2.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 4 | 253.74 | 48,393 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 203.93 | 12,391 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 239.68 | 23,655 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 181.28 | 48,591 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 121.07 | 11,215 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 126.80 | 13,325 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 131.59 | 13,980 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.07 | 8,593 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.55 | 9,903 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 107.16 | 6,653 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 111.09 | 9,975 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 175.05 | 10,535 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 349.81 | 20,594 | — |
