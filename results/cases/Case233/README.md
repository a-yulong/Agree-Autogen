# Case233

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case232/) · [Next](../Case234/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 132.58 | 8,980 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 38 → 38 | 0 | 147.36 | 7,121 | 3.975 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 110.24 | 9,612 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 221.54 | 9,340 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 130.00 | 5,303 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 164.53 | 45,374 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 128.45 | 8,065 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 129.52 | 10,335 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 165.94 | 10,658 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.60 | 7,240 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.83 | 8,051 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.26 | 6,041 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 98.11 | 6,864 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 124.63 | 7,598 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 282.69 | 21,933 | — |
