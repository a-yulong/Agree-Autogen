# Case332

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case331/) · [Next](../Case333/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 143.78 | 12,241 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 55.26 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 126.06 | 13,033 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 186.31 | 12,493 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 185.62 | 23,612 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 196.77 | 28,937 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 133.95 | 11,231 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 155.35 | 13,372 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 132.78 | 13,956 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.02 | 8,429 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 124.01 | 9,886 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 86.20 | 6,514 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 146.20 | 10,010 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 135.29 | 10,642 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 178.86 | 21,038 | — |
