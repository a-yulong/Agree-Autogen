# Case298

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case297/) · [Next](../Case299/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 183.17 | 12,210 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 128.77 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 113.61 | 13,017 | 4.900 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 193.19 | 12,357 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 285.07 | 23,541 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 188.24 | 49,331 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 142.97 | 11,161 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 154.97 | 13,279 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 170.58 | 14,097 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.26 | 8,552 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 194.02 | 9,918 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.13 | 6,565 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 107.33 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 115.41 | 10,600 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 160.24 | 21,123 | — |
