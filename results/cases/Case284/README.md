# Case284

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case283/) · [Next](../Case285/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 228.23 | 12,033 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 106.32 | 7,420 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 168.25 | 13,198 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 229.05 | 12,422 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 483.60 | 61,134 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 195.65 | 14,629 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 141.90 | 11,126 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 145.12 | 13,447 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 135.16 | 14,142 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.57 | 8,517 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 136.99 | 9,822 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.63 | 6,558 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 118.01 | 9,975 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 121.85 | 10,548 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 209.80 | 20,531 | — |
