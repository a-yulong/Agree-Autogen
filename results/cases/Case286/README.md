# Case286

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case285/) · [Next](../Case287/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 150.40 | 12,275 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 96.35 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 138.39 | 13,275 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 175.80 | 12,466 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 355.80 | 23,553 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 207.46 | 14,870 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 123.32 | 11,175 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 178.55 | 13,345 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 126.65 | 14,053 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.47 | 8,627 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 155.71 | 9,760 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.09 | 6,692 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 120.36 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 121.53 | 10,649 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 215.67 | 20,502 | — |
