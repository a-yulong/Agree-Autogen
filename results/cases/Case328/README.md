# Case328

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case327/) · [Next](../Case329/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 177.99 | 12,308 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 55.13 | 7,420 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 108.51 | 13,112 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 194.02 | 12,465 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 446.00 | 61,176 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 218.92 | 50,305 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 143.22 | 11,127 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 140.56 | 13,361 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 160.11 | 13,958 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 104.76 | 8,546 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 147.00 | 9,769 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.65 | 6,474 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 130.07 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 153.77 | 10,551 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 173.42 | 21,486 | — |
