# Case262

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case261/) · [Next](../Case263/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 172.25 | 14,272 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 21 → 21 | 0 | 161.08 | 7,086 | 3.250 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 133.64 | 15,407 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 265.25 | 14,504 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 156.89 | 12,497 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 207.44 | 15,885 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 171.19 | 13,428 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 169.04 | 15,498 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 146.59 | 15,786 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.99 | 7,954 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 126.34 | 11,975 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.05 | 6,487 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 157.28 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 114.74 | 13,493 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 165.27 | 22,461 | — |
